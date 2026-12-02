# Review R18 — competing-researcher review (fairness of comparisons, tuning, baselines, metrics)

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy).

Materials read: REVIEW/kit/manuscript.md, Tables 1–6 and S1/S8, experiments/PREREGISTRATION.md, src/bpdrift/*.py, run_all.py, the committed tuning histories (results/runs_v2/*/tuning.json) and the stored predictions (results/runs_v2/*/seed_*/predictions.parquet), plus REVIEW/real_reviewer_patterns.md. I did not run `run_all.py --release`. My own controls were (a) refits inside the submitter-grouped inner CV on the TRAINING split only, using the committed selected configurations, and (b) re-scoring of committed locked-test and external predictions with a threshold computed from training labels only. No model was fitted on, or tuned with, test data. Scripts and outputs are in the reviewer's scratchpad. None of them are in the repository.

## 1. Summary of the claims
1. Of 417,895 public NCBI MIC records, 58% are censored and panels are heterogeneous (audit).
2. Discarding censored records lowers balanced accuracy (bAcc) by 0.187. This is the lead quantitative result in the abstract.
3. An interval-censored gradient-boosted AFT likelihood does not improve bAcc over collapsing censored values to exact numbers (+0.019, Holm p = 0.19). It raises interval-aware essential agreement (EA) but lowers exact-MIC EA (−0.146), so method rankings depend on how EA is defined.
4. Catalogue-hierarchical features improve every learner by 0.027–0.035. This is "more than any choice of loss" (post hoc).
5. No learner beats a corrected AMRFinderPlus class rule on bAcc, and every learner has a higher very-major-error (VME) rate than the rule.
6. The AFT model is non-inferior to the CLSI 2026 binary classifier (margin −0.02). Re-reading MIC predictions under a new breakpoint edition matches retrained classifiers but does not beat stale ones.

## 2. Overall assessment
The study has a public, versioned pipeline, a preregistration with logged amendments and a complete record of test-set accesses. It reports its negative results honestly, and the core RQ2b null held up under my controls. Run on identical hyperparameter configurations in training CV, the AFT and the exactified AFT differed by only +0.011 bAcc (27/24 tasks, p = 0.33).

However, several of the comparative conclusions in the abstract and Discussion depend on how the comparators were configured, not on the methods themselves.

- **Binary classifiers are handicapped.** They are trained without class weighting and scored on bAcc at a fixed 0.5 probability threshold. The MIC models instead decide at the breakpoint. I set the classifiers' threshold to the training prevalence, a choice that uses no test information. With that single change:
  - the AFT model's significant win over the deposited-label classifier disappears;
  - the CLSI 2026 classifier beats the AFT model on the locked test;
  - the AFT model's non-inferiority to that classifier is no longer shown;
  - the hierarchical binary classifier beats the "corrected rule" by +0.028 bAcc (34/15 tasks) and nearly matches its VME at half its major-error rate.

  These are post hoc re-scorings of committed predictions and need prespecified confirmation. Still, they show that the "no learner beat the rule" headline and the RQ4/RQ3 conclusions are not robust to a standard, test-free baseline adjustment.
- **The discard-censored arm is a strawman.** It confounds the amount of data with a label shift.
- **The exact-EA penalty is sensitive to an untuned nuisance parameter.** It depends heavily on the AFT scale σ, a fixed hyperparameter that was selected for bAcc and never estimated.
- **Tuning noise matches the effect sizes.** Variation from the random configuration draw is as large as most reported effects, but it is not included in any uncertainty estimate.

Default stance: not acceptable in its current form. These problems can be fixed with experiments the authors can run on their existing infrastructure (section 3). For that reason I recommend major revision rather than outright rejection. If the threshold and discard-arm controls are not run, I would recommend rejection.

## 3. Issues

### R18-1 (MAJOR) — Binary-classifier baselines are handicapped by an untuned 0.5 threshold under class imbalance; the RQ4, RQ3 and non-inferiority conclusions flip when it is corrected
- **Location:** Methods 2.7–2.9; src/bpdrift/metrics.py `binary_metrics(thr=0.5)`; src/bpdrift/models.py `BinaryXGB` and `LogisticL2` (no `scale_pos_weight` or `class_weight`); Table S1 (no class-weight hyperparameter); Results 3.4–3.6; Abstract; Tables 2, 4, 5, 6 and S8.
- **Evidence:**
  - The task filter admits training prevalences of 0.05–0.93 (16 of 53 tasks have prevalence <0.15 or >0.85).
  - Binary XGBoost and logistic models are fitted unweighted and called non-susceptible at p ≥ 0.5. The MIC-level models call non-susceptible when the predicted median exceeds the breakpoint, which does not depend on the class prior in the same way. The primary metric, bAcc, rewards exactly the prior correction that the classifiers are denied.
  - Training-CV control (all 53 tasks, selected configurations, seed 0, inner GroupKFold by submitter):

    | Classifier change | Classifier gain | AFT minus classifier, before | AFT minus classifier, after |
    |---|---|---|---|
    | Threshold = training prevalence | +0.027 (38/8 tasks, p = 8e-6) | +0.024 (34/12) | −0.003 (20/27, p = 0.19) |
    | Class-weighted training | +0.019 | +0.024 (34/12) | +0.006 (23/24) |

  - Committed locked-test predictions, 10-seed mean, threshold = training prevalence. The 0.5-threshold column reproduces Tables 4 and 6 exactly.

    | Comparison (locked test) | At 0.5 (paper) | At training-prevalence threshold |
    |---|---|---|
    | AFT − CLSI 2026 classifier | +0.015 | −0.017 (17/30 tasks, Wilcoxon p = 0.008; species-cluster 95% CI −0.031 to −0.003) |
    | AFT − deposited-label classifier | +0.020 (Holm p = 0.023) | +0.001 (20/26) |
    | Hierarchical AFT − hierarchical binary classifier | +0.016 | −0.016 (16/33, p = 0.003) |
    | Hierarchical binary classifier − rule | not reported | +0.028 (34/15, p < 0.001) |
    | Hierarchical logistic − rule | not reported | +0.021 (30/21, p = 0.02) |

  - The CI lower bound of −0.031 in the first row crosses the −0.02 margin, so non-inferiority is no longer shown.
  - At the prevalence threshold, the mean bAcc of the hierarchical binary classifier rises from 0.885 to 0.917, above both the hierarchical AFT (0.901) and the rule (0.889).
- **Why it matters:** The abstract's "No learner beat a corrected AMRFinderPlus class rule", the RQ4 ranking, the non-inferiority statement and the RQ3 comparisons against stale classifiers all compare MIC models at their natural decision point with classifiers at a prior-dependent, untuned point. Class imbalance is pattern A2 in real_reviewer_patterns.md.
- **Fix:**
  1. Give every probabilistic classifier a prior-aware decision rule chosen on training data only. Either tune `scale_pos_weight` ∈ {1, n_neg/n_pos} in Table S1, or set the threshold to the training prevalence, or tune the threshold in the same inner CV that selects hyperparameters.
  2. Apply the same rule to the stale-edition classifiers used for RQ3.
  3. Rerun RQ3, RQ4, A1, PH2 and the non-inferiority test.
  4. Report threshold-free AUROC alongside bAcc.
  5. Until then, remove "no learner beat the rule" and the non-inferiority claim from the Abstract and Conclusion.
- **Needs experiment:** Yes (re-tuning and re-evaluation; the re-thresholding alone uses stored predictions).

### R18-2 (MAJOR) — "All learners made more very major errors than the rule" compares different operating points, against a rule that was hand-curated after test exposure
- **Location:** Abstract; Results 3.4 and 3.5; Figure 6B; Table S8 (PH2); src/bpdrift/rules.py (`DRUG_KEYS`, `INTRINSIC_FAMILIES`); amendment A2 correction (5).
- **Evidence:**
  - The rule runs at a high-sensitivity operating point (locked test: pooled ME 0.064, VME 0.036). The learners run at the 0.5 / breakpoint point (ME about 0.017–0.020).
  - With the training-prevalence threshold from R18-1 (seed 0, locked test), the hierarchical binary classifier has pooled VME 0.040 and ME 0.033, against 0.036 and 0.064 for the rule: nearly the same VME at half the major-error rate. The plain binary classifier moves from VME 0.086 to 0.071.
  - The rule's drug keys and intrinsic-gene exclusions were edited in amendment A2, after the first test release and its error analysis. Keys for kanamycin, oxacillin and linezolid were added, and blaEC, blaADC, blaPDC, OXA-51/OXA-50 and oqxAB were excluded. The learners got no comparable expert curation beyond the hierarchical features.
  - In fairness to the authors: in my training-CV control, the allele-level AFT tuned to the rule's ME still had a higher VME than the rule (+0.077, 40/8 tasks). The VME disadvantage of allele-level AFT is therefore probably real. The statement about "all learners", however, is not shown.
- **Why it matters:** A VME comparison between methods at different ME levels compares operating points, not methods. Clinical acceptance (Humphries et al., 2018) is judged on the VME/ME pair.
- **Fix:**
  1. Report VME at matched ME, and ME at matched VME, with thresholds set in inner CV for every learner, or show VME–ME curves with the rule as a point.
  2. Freeze the rule from an external, prespecified source, for example the AMRFinderPlus subclass mapping taken as-is, or ResFinder's phenotype table.
  3. Report how sensitive the conclusions are to each A2 edit of `DRUG_KEYS` and `INTRINSIC_FAMILIES`.
- **Needs experiment:** Yes.

### R18-3 (MAJOR) — The "discard censored records" arm confounds the amount of data with a label and selection shift, and is not a practice anyone uses
- **Location:** Abstract (−0.187, the lead quantitative result); Results 3.2; Table 3; models.py `AFTBoost(drop_censored=True)`.
- **Evidence (training split, CLSI 2026 labels, my computation):**
  - The median task keeps only 23% of its records as exact MICs; four tasks keep under 4%.
  - Ten tasks have fewer than 10 exact records of the minority class, and 21 have fewer than 30. For example, Acinetobacter ciprofloxacin has 23 exact records and 4 in the minority class; E. coli trimethoprim-sulfamethoxazole has 3.
  - Non-susceptible prevalence among exact records differs from prevalence among all records by a median of 0.16 (exact records are disproportionately non-wild-type, from labs whose panels span the breakpoint).
  - The dropped model is still scored at the breakpoint without any prior correction.
- **Why it matters:** A loss of 0.187 is the expected result of removing about three quarters of the data and shifting the label distribution. It does not isolate "censoring information". Published genome-to-MIC work uses censored-as-exact (the paper's own comparator), not discarding, so the headline contrast is against a strawman.
- **Fix:** Add two controls under the same tuning budget:
  1. a quantity-matched control: per task, a random subsample of all records (censoring kept) of the same size as the exact-only set;
  2. a selection-corrected control: exact-only training with inverse-prevalence weights or a prior-shift-corrected decision rule.

  Then report the decomposition: full − subsample (the information in censored records at equal n) and subsample − exact-only (the selection effect). Exclude, or flag, tasks with fewer than 30 minority-class exact training records. Rewrite the abstract's first result accordingly.
- **Needs experiment:** Yes.

### R18-4 (MAJOR) — The exact-EA penalty and the "metric artefact" explanation depend on a fixed, bAcc-selected AFT scale σ that is never estimated
- **Location:** Results 3.3; Abstract (−0.146); Discussion paragraph 2; models.py `AFTBoost` (`aft_loss_distribution_scale` is a fixed hyperparameter, and `PredBundle(dist=(mu, scale, ...))` reuses it for probabilities and steps); Table S1 (`scale` ∈ {0.5, 1, 1.5}); experiment.py `tune()` (selection by bAcc only).
- **Evidence (training CV, 53 tasks, selected configurations with only σ varied):**

  | σ | Mean exact EA | Mean interval EA | Mean bAcc |
  |---|---|---|---|
  | 0.1 | 0.622 | 0.765 | 0.814 |
  | 0.25 | 0.646 | 0.799 | 0.831 |
  | 0.5 | 0.647 | 0.828 | 0.845 |
  | 1.0 | 0.544 | 0.818 | 0.841 |
  | 1.5 | 0.475 | 0.803 | 0.830 |
  | 2.0 | 0.412 | 0.786 | 0.798 |
  | 3.0 | 0.194 | 0.654 | 0.763 |

  - Selection by bAcc chose σ = 0.5 / 1.0 / 1.5 in 23 / 17 / 13 tasks. With those σ values, exact EA was 0.581 against 0.760 for censored-as-exact regression (a gap of −0.18). Taking the best σ per task, the gap is −0.10, so roughly 40% of the reported penalty comes from tuning.
  - On the locked test, AFT exact EA (median 0.613, Table 2) is below the majority predictor (0.649). The authors should explain this anomaly, not attribute it to the metric.
  - In my CV runs XGBoost returned predicted medians of exactly 0, so `np.log` hit divide-by-zero (models.py line 63). Seven tasks had predictions at the grid floor (2^-12 mg/L), up to 4% of records. This indicates unbounded downward extrapolation in leaves dominated by left-censored records.
- **Why it matters:** The paper turns the exact-EA loss into a general methodological recommendation ("EA definition must be reported"; the interval-aware gain is "partly a property of the metric"). An equally consistent explanation is a misspecified, untuned dispersion parameter. A real AFT fit estimates σ by maximum likelihood, as the authors' own LinearInterval does. The mechanism is described as "which we did not test directly"; it can be tested.
- **Fix:**
  1. Estimate σ by maximum likelihood, either by profiling σ over a fine grid on inner-CV interval log-likelihood, or by tuning σ (including 0.1–0.4) on inner-CV interval NLL, not bAcc.
  2. Report exact and interval EA as functions of σ (a supplementary figure).
  3. Report exact EA for each MIC model tuned on EA (exact-EA-optimal configuration) next to the bAcc-tuned one.
  4. Clip or flag predictions beyond the training panel range and report how many there are.
  5. State the AFT-versus-majority exact-EA comparison explicitly.
- **Needs experiment:** Yes.

### R18-5 (MAJOR) — Variation from the 12-configuration random search is as large as the effects; paired methods get different configurations; reported uncertainty ignores tuning
- **Location:** Methods 2.8 ("Every method received the same budget"); experiment.py `sample_configs` and `tune` (configurations drawn independently per method by CRC32(method|species|drug)); Table S1; Section 2.10; Figure 4.
- **Evidence (committed tuning.json histories, inner CV on TRAIN):**
  - Across the 12 AFT configurations within a task, inner-CV bAcc has a median range of 0.077 (SD 0.024). For every method, the best configuration beats the median configuration by 0.019–0.030. These are the same size as the reported AFT–regression (+0.019), AFT–multiclass (+0.027) and hierarchical (+0.027) effects.
  - AFT minus censored-as-exact regression in inner CV, by configuration rank:

    | Configuration compared | Mean difference | Wins/losses |
    |---|---|---|
    | Best vs best | +0.016 | 26/21 |
    | Median vs median | +0.007 | 20/29 |
    | Worst vs worst | −0.016 | 20/30 |

    The sign depends on which configuration is compared.
  - AFT versus exactified AFT, my rerun on identical configurations (the AFT's 12 draws):

    | Configuration compared | Mean difference | Wins/losses | p |
    |---|---|---|---|
    | Mean over all 12 shared configurations | +0.011 | 27/24 | 0.33 |
    | At the AFT-selected configuration | +0.028 | 37/10 | 6e-6 |

    The comparison at the selected configuration shows winner's-curse selection bias.
  - The AFT search space has 11,664 combinations against 1,944 for the other XGBoost learners, but the same 12 draws, so coverage is not equal even though the budget nominally is.
  - The 10 refit seeds vary only subsampling. The configuration draw, the largest source of variance, is fixed once per method and task and does not enter any CI.
- **Why it matters:** Small positive effects can come from luck of the draw, for example AFT > multiclass (Holm p = 0.017), external-set AFT > exactified AFT (Holm p = 0.033) and the 0.027–0.035 hierarchical gains. So can the comparative claim "features matter more than the loss". A competing method with a luckier draw would "win" by the same margins.
- **Fix:**
  1. Repeat the full tuning with at least 5 independent configuration-sampling seeds per method and task, or use a full or shared grid (common random numbers) for paired comparisons (AFT vs exactified AFT, AFT vs regression, allele vs hierarchical features).
  2. Report the between-draw SD of each paired difference and propagate it into the bootstrap. A nested-CV estimate on training data alone would show this without further test access.
  3. Scale the number of draws to the size of the search space, or give all XGBoost learners the same dimensionality.
- **Needs experiment:** Yes.

### R18-6 (MODERATE) — The linear and logistic tuning budget is misreported and smaller than stated
- **Location:** Methods 2.8 ("five penalty values for linear interval regression"); PREREGISTRATION §6 ("5 L2 values (all evaluated)"); run_all.py (`n_configs=12` passed to every method); experiment.py `sample_configs` (independent `rng.choice` per draw, with replacement).
- **Evidence:** In the committed histories, linear_interval evaluated a mean of 4.6 distinct penalties per task (minimum 2), logistic_hier 4.7 (minimum 3) and linear_interval_hier 4.8 (minimum 4). Several tasks never tried the penalty that wins elsewhere. The L2 penalty is not scaled by n, and features are not standardised: `N:n_tokens` is a count, while the other columns are binary or small counts.
- **Why it matters:** This is an unreported protocol deviation, and it weakens the only non-tree comparators used to argue that "features, not learners" drive accuracy.
- **Fix:** Evaluate all penalties, and a wider log grid (for example 10^-3 to 10^3, 13 values). Standardise features and scale the penalty by n. Report the deviation. Rerun linear_interval, linear_interval_hier and logistic_hier.
- **Needs experiment:** Yes.

### R18-7 (MODERATE) — The multiclass MIC comparator is fragmented by censoring sign, and it is the only learner the AFT model significantly beats
- **Location:** models.py `MultiClass` (class labels `f"{lo}|{hi}"`); Results 3.4 (+0.027, Holm p = 0.017).
- **Evidence:** In the training data, the median task has 13 signed classes against 9 harmonised dilution steps. In the median task, 5 classes have fewer than 10 records. "≤0.25", "≤0.5" and "0.25" are separate unordered classes. Nguyen-style models harmonise panels first. Straddling classes count half towards non-susceptible.
- **Why it matters:** The one significant RQ4 learner win may reflect label fragmentation, not the interval likelihood.
- **Fix:** Add (a) multiclass over harmonised steps (censored values collapsed as for regression) and (b) an ordinal (cumulative-logit or ordinal-XGBoost) model that can take interval targets. Use the same budget and replace the current comparator in RQ4.
- **Needs experiment:** Yes.

### R18-8 (MODERATE) — "Features matter more than the learner/loss" is never tested, and its scope is limited to two AMRFinderPlus encodings
- **Location:** Abstract ("more than any choice of loss"); Results 3.5 title; Discussion paragraph 3; Figure 4.
- **Evidence:**
  - The claim rests on comparing the size of separate effects (hierarchical gain 0.027–0.035 against AFT–regression 0.019 or AFT–multiclass 0.027) without any test of their difference. R18-5 shows that both lie within configuration-draw noise. R18-1 shows that the decision threshold alone moves the hierarchical binary classifier by +0.032, as much as the feature effect.
  - The hierarchical gain itself confounds three things: the family, subclass and class levels; a change of vocabulary threshold (allele tokens need ≥5 occurrences, while family, subclass and class features are kept regardless); and count- versus presence-encoding.
  - No encoding outside AMRFinderPlus calls (k-mers, unitigs, pan-genome genes) is considered.
- **Fix:**
  1. Test the per-task paired contrast (hierarchical gain) − (loss gain) with cluster-robust inference.
  2. Add ablations: allele-level with min_count = 1; allele + family only; allele + rule_hit only.
  3. Restrict the wording to "among AMRFinderPlus-based encodings".
- **Needs experiment:** Yes (ablations on the existing pipeline).

### R18-9 (MODERATE) — Significance claims use task-level Wilcoxon tests while the authors' own cluster-robust intervals include zero
- **Location:** Abstract (interval EA "+0.030, Holm p = 0.002"; hierarchical gains); Results 3.3 and 3.5; Tables 3, 4 and S8.
- **Evidence:** Several results reported as significant have species-cluster 95% intervals that include zero:
  - interval EA: +0.030, CI [−0.004, +0.057], Holm p = 0.002;
  - hierarchical gain for AFT: [−0.003, +0.047], Holm p < 0.001;
  - hierarchical gain for regression: [−0.004, +0.053];
  - AFT vs deposited-label classifier: [−0.005, +0.050], Holm p = 0.023.

  The 53 tasks share isolates, laboratories and species. Section 2.10 itself calls the cluster interval "the more conservative description", yet the Abstract quotes only the Wilcoxon p-values.
- **Fix:** Make a cluster-aware test primary: a mixed model with species and submitter-group random effects, or a species-level permutation or sign-flip test. Quote it in the Abstract. Wherever the cluster interval includes zero, describe the effect as "consistent across tasks but not established across species".
- **Needs experiment:** No (re-analysis of stored results).

### R18-10 (MODERATE) — The portability comparison (RQ3) inherits the threshold handicap and mixes positive-class definitions with breakpoint changes
- **Location:** Results 3.6; Table 5; experiment.py `truth_ns` (CLSI positive class = I+R; EUCAST positive class = R only); `labels_for` (indeterminate records dropped per edition, so the training sets differ by edition).
- **Evidence:**
  - Stale classifiers are scored at 0.5 (R18-1).
  - In the "CLSI 2026 → EUCAST 2026" scenarios, the target changes from non-susceptible to resistant as well as changing breakpoint values, so these scenarios do not isolate a breakpoint change.
  - The CLSI 2020 scenario has only 11 tasks.
- **Fix:**
  1. Rerun RQ3 with prior-aware thresholds.
  2. Separate the scenarios into same-definition breakpoint-value changes and category-definition changes.
  3. Add a positive control: tasks with large breakpoint revisions (Figure 2C, for example K. pneumoniae amikacin and polymyxins), where portability should matter.
- **Needs experiment:** Yes.

### R18-11 (MINOR) — The RQ2 decision rule lets a secondary, admittedly metric-dependent endpoint declare success
- **Location:** Results 3.3 ("By the preregistered decision rule … RQ2 was therefore supported"); PREREGISTRATION §10.
- **Evidence:** RQ2 counts as supported if either bAcc or interval-aware EA improves. Interval-aware EA credits any prediction beyond a censoring limit; the authors themselves call it "partly a property of the metric". Combined with R18-4, the "supported" verdict rests on an endpoint whose value depends on an untuned σ.
- **Fix:** Report RQ2 as not supported on the primary endpoint, and present the EA result as secondary and definition-dependent in the Abstract and Conclusion.
- **Needs experiment:** No.

### R18-12 (MINOR) — ECE values cannot be compared across methods
- **Location:** Table 2 (ECE_median); models.py: the AFT probabilities use the fixed σ hyperparameter; `RegExact` uses the in-sample residual SD (optimistic); binary models use native logistic probabilities.
- **Fix:** Estimate dispersion on held-out inner folds, or recalibrate every model on inner CV (isotonic or Platt) before computing ECE. Otherwise drop ECE from the comparison.
- **Needs experiment:** No (inner-CV only).

### R18-13 (MINOR) — Search spaces omit standard controls for the competing learners, and some learner families are missing
- **Location:** Table S1.
- **Evidence:**
  - There is no early stopping, no `scale_pos_weight` and no `max_delta_step` (recommended for imbalanced logistic boosting).
  - L2 logistic regression appears only with hierarchical features, so there is no allele-level logistic baseline.
  - No random forest or LightGBM baseline is included, although random forests are the most common learner in the AMR-prediction literature the paper cites (Kim et al., 2022; Hu et al., 2024).
- **Fix:** Add `scale_pos_weight` and early stopping on an inner fold to the XGBoost spaces. Add allele-level logistic regression and a random-forest classifier with the same budget.
- **Needs experiment:** Yes.

### R18-14 (MINOR) — The AFT predicts degenerate MICs
- **Location:** models.py line 63 (`np.log(self.m.predict(...))`).
- **Evidence:** In my training-CV refits, XGBoost returned a predicted median of 0, so the log gave −inf. Predicted steps sat at the 2^-12 mg/L grid floor in 7 tasks, for up to 4% of records. This is not reported, and it affects EA and step predictions.
- **Fix:** Clip predictions to the observed panel range ± 2 dilutions, count clipped records, and report a sensitivity analysis.
- **Needs experiment:** No (inner-CV only).

### R18-15 (MINOR) — The back matter still contains placeholders
- **Location:** Data Availability ("[REPOSITORY URL]", "[Zenodo DOI]"), Author Contributions, Funding, and the Generative AI statement ("[AUTHORS: insert exact model name and version]", unverified checklist).
- **Why it matters:** These are reproducibility items (patterns G1/G2 in real_reviewer_patterns.md) and journal requirements. They cannot be assessed while they are placeholders.
- **Fix:** Complete them before resubmission.
- **Needs experiment:** No.

### Coverage of real_reviewer_patterns.md
| Pattern | How it is covered |
|---|---|
| A1 (censoring and breakpoint editions) | Handled well, apart from R18-10 |
| A2 (class imbalance) | **Not handled**: R18-1 and R18-2 |
| A3 (heterogeneous phenotypes) | Acknowledged as a limitation |
| A4 (per-class counts) | Table 1 and Table S2 |
| B1 and B2 (lineage and leakage) | Partly handled: cluster-disjoint analysis, but 52% of locked-test isolates share a SNP cluster with training, which is acknowledged |
| C2 (metrics beyond accuracy) | VME/ME reported, but at an unmatched operating point (R18-2) |
| C3 (uncertainty) | Excludes tuning variance (R18-5) |
| C4 (hyperparameter documentation) | Documented, but the documentation is inaccurate (R18-6) |
| D1 (rule baseline) | Present, but the comparison is unfair in both directions (R18-1, R18-2) |
| D3 (prior methods) | No random forest or ordinal baselines (R18-7, R18-13) |
| G1 and G2 (data and code availability) | Placeholders (R18-15) |
| H2 (clinical claims) | Appropriately cautious |

### Claims I tried to break and could not (for balance)
- The RQ2b null on bAcc survives identical configurations (AFT vs exactified AFT +0.011, p = 0.33, in training CV). I see no tuning artefact hiding an AFT advantage on bAcc.
- In training CV, the allele-level AFT's higher VME relative to the rule also holds at matched ME.
- Interval-aware EA favours the AFT at every σ ≤ 1.5 (at σ = 0.5: 0.828 against 0.793 for regression).

## 4. Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 5 |
| Reproducibility | 7 |
| Clarity | 7 |
| Journal fit | 7 |

## 5. Recommendation
**Major revision.** This is close to reject: if the R18-1 and R18-3 controls are not run, and the abstract's rule, non-inferiority and discard-censored claims are not revised accordingly, I would recommend rejection.

Issue counts: FATAL 0, MAJOR 5, MODERATE 5, MINOR 5.
