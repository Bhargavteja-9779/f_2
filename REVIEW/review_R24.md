# Review R24 — statistical review of "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (manuscript v3)

Reviewer role: statistician (units of analysis, clustering, CIs, tests, multiplicity versus the registered protocol, effect sizes, power, consistency of text with committed results).
Materials used: REVIEW/kit/* (manuscript, tables), experiments/PREREGISTRATION.md (incl. deviations D1–D11, amendments A1–A3), results/statistics_v2.json, results/posthoc_v2.json, results/task_level_v2.csv, results/a3/* (statistics_a3.json, e2_task_level.csv, e1_contrasts.csv, e9_family_level.csv, e9/*.csv, rescore_task_level.csv), results/per_submitter_v2.csv, results/subgroup_human_v2.csv, scripts/a3_statistics.py, scripts/a3_traincv.py, scripts/a3_determinants.py, scripts/statistics_v2.py, src/bpdrift/models.py. No test-set evaluation was run; all recomputation used committed results. Forbidden files were not read.

## 1. Summary of claims
1. Discarding censored training MICs lowers locked-test balanced accuracy (bAcc) by 0.187 (species-cluster CI 0.113–0.245); in a size-matched control "sample size explained 74% of this loss and the censored labels themselves 0.055".
2. An interval-censored likelihood (XGBoost AFT) "did not change" bAcc relative to collapsing censored values (+0.019, CI −0.002 to +0.043).
3. In controlled re-censoring of exact training MICs the interval likelihood improved bAcc under right and two-sided censoring (up to +0.109) but lowered exact essential agreement (EA) in 8 of 9 scenarios.
4. On exact test MICs no MIC model reliably beat the training mode; interval models were worse than it on the external set (−0.158).
5. Collapsing censored values biases estimated determinant MIC shifts towards zero (mean −2.8 dilutions; −3.6 where most carriers are right-censored).
6. A corrected AMRFinderPlus class rule "matched every learner" on bAcc; re-reading MIC predictions under a new breakpoint edition "did not outperform" edition-specific classifiers.
7. Primary inference (fixed by amendment A3): two-stage species-cluster percentile bootstrap of the mean paired task difference; Holm-adjusted Wilcoxon tests secondary.

## 2. Overall assessment
The project is unusually transparent (registered protocol, logged test accesses, every per-seed result released), and that transparency is what allowed me to check it. The checks do not support several headline statements.

(a) **The size-versus-information decomposition is inverted (FATAL, R24-1).** In E2 the gap between all records and a random subsample of the same size as the exact-only set (0.055) is the pure sample-size effect: both arms come from the same population and differ only in n. The gap between that subsample and the exact-only set (0.154) is the composition effect, at equal n. The registered A3 formula ("share explained by size = (all − size-matched)/(all − exact-only)") gives **26%**. The code (scripts/a3_statistics.py, line 87: `share_size = 1 - s.a.mean() / s.b.mean()`) and the manuscript compute 1 minus this, report **74%**, and call 0.055 the contribution of "the censored labels themselves". The abstract, Section 3.2, Discussion and Conclusion ("mostly through the loss of training records") therefore state the reverse of what the data and the registered definition show. This is an undeclared deviation from the registered formula, and it reverses a headline mechanistic claim.

(b) **The primary inference is anti-conservative.** It is a percentile bootstrap over 7 clusters (4–6 in several analyses), with a task-weighted estimand in which E. coli and K. pneumoniae make up 35 of 53 tasks (R24-2).

(c) **Two decision standards are used selectively.** Holm-Wilcoxon p-values, which the manuscript itself calls anti-conservative, are used to claim effects whose primary CI includes zero (R24-3).

(d) **Inconclusive results are written up as null effects** in the abstract and conclusion (R24-4).

(e) **The determinant-shift "bias" is measured against estimates that are not identified.** The interval-likelihood estimates suffer near-separation: shifts reach 18.7 log2 dilutions, and bootstrap CI widths reach 37 dilutions (R24-5).

Several of these problems can be fixed without new test-set access. As submitted, however, the paper's central explanatory claims are not supported.

## 3. Issues

### R24-1 — FATAL — The "74% explained by sample size" decomposition is inverted and contradicts the registered A3 formula
- **Location:** Abstract ("sample size explained 74% of this loss and the censored labels themselves 0.055"); Section 2.12 (E2 formula); Section 3.2 paragraph 2 ("Most of this loss is a loss of sample size … size accounted for 74% (64%–86%)", "censored records matter mostly by their number"); Discussion paragraph 1 ("roughly three quarters was explained by the smaller training set; the remaining 0.055 reflects the selective removal of high MICs"); Conclusion; Table 4 (E2 rows); Figure 3B.
- **Evidence:** results/a3/statistics_a3.json E2 bAcc: all − exact_only = 0.2088 [0.147, 0.253]; all − size_matched = 0.0550 [0.026, 0.076]; size_matched − exact_only = 0.1538 [0.106, 0.199]; size_class_matched − exact_only = 0.0979. Median n_fit: all 827, exact_only 186, size_matched 186 (results/a3/e2_task_level.csv). The size_matched arm is `rng.choice(len(A), nE, replace=False)`, a random subsample of *all* records (scripts/a3_traincv.py, e2()). PREREGISTRATION.md A3/E2: "The share of the discard penalty explained by size = (all − size-matched)/(all − exact-only)" = 0.055/0.209 = **0.263** (my recomputation from e2_task_level.csv: 0.2633). The code comment says the same, but the code computes `1 - s.a.mean()/s.b.mean()` = 0.737. Manuscript Section 2.12 gives a third, inverted formula, "(all − exact only − (all − size-matched))/(all − exact only)". E1 points the same way: "size-matched subsample − drop" (+0.102 at 25% right, +0.113 at 25% two-sided) is an equal-n composition effect, and the registered E1-H2 itself calls it "information in censored labels beyond size". Species-level means (my recomputation): size effect 0.040 (t-CI 0.006–0.075); composition effect 0.136 (0.077–0.195).
- **Why it matters:** This is one of four advertised contributions (Introduction: "a size-matched control that separates the information in censored labels from their number"), and its direction is reversed. The correct reading is that about three quarters of the discard penalty comes from *what* is discarded (selective loss of high MICs plus the information in censored labels), not from how many records are lost. The class-matched arm splits this further: at equal n and equal S/NS ratio, exact-only still loses 0.098 (47% of the penalty). The manuscript says the opposite in the abstract, results, discussion and conclusion.
- **Exact fix:** Use the registered formula. Report size share = 0.26 (bootstrap CI ≈ 0.14–0.36, i.e. 1 minus the reported bounds) and composition share = 0.74. Rewrite Abstract, Section 3.2, Discussion and Conclusion accordingly. Correct the code to match its own comment and the protocol. Record the error as a deviation, and redraw Figure 3B labels. Present the class-matched arm as the decomposition: size 0.055, class balance 0.056, residual label information 0.098.
- **New experiment needed:** No (re-analysis of committed E2 output).

### R24-2 — MAJOR — Species-cluster percentile bootstrap with 4–7 clusters gives falsely narrow intervals; the estimand is task-weighted and dominated by two species
- **Location:** Section 2.10; every "species-cluster CI" in the Abstract, Sections 3.2–3.8, Tables 3–7 and S6; PREREGISTRATION A3 "Primary inference".
- **Evidence:** cluster_boot in scripts/a3_statistics.py and species_boot_mean in scripts/statistics_v2.py resample k = 7 species (4 for E6 CLSI 2020, 5 for E7 multi-submitter, 6 for E1) and take percentile limits of a task-weighted mean. Tasks per species: E. coli 20, K. pneumoniae 15, Salmonella 6, A. baumannii 5, C. coli 3, C. jejuni 2, S. aureus 2. In E9, 128 of 155 families come from E. coli and K. pneumoniae, and S. aureus contributes a single family. My recomputations (species means, t with k−1 df; exact species-level sign-flip randomisation):
  - Discard penalty, locked test: paper 0.187 [0.113, 0.245] → species-mean 0.144, t-CI [0.033, 0.254], sign-flip p = 0.031.
  - E3 external, AFT − majority exact EA: paper −0.158 [−0.328, −0.020] "supported" → t-CI [−0.346, +0.009], sign-flip p = 0.109 (**not supported**). This sentence is in the abstract.
  - E6 AFT − CLSI 2020 edition-tuned classifier, 11 tasks / 4 species: paper +0.042 [0.012, 0.070] "supported" → sign-flip p = 0.125, the smallest p achievable with 4 clusters, so no species-level test can reject.
  - E2 pure size effect (all − size-matched): sign-flip p = 0.062.
  - E4 binary_hier − rule at prevalence threshold: paper +0.028 [0.006, 0.056] "supported" → t-CI [−0.003, +0.044].
  - E9 collapse − interval: paper −2.78 [−4.52, −2.13] → species-mean −3.34, t-CI [−5.95, −0.74] (more than twice as wide).
  - With 7 clusters the smallest two-sided randomisation p is 2/128 = 0.016. The bootstrap intervals imply far more precision than the design can give.
- **Why it matters:** Few-cluster percentile/pairs bootstraps are known to under-cover (Cameron, Gelbach and Miller 2008; MacKinnon and Webb 2017). Several "supported" verdicts, including one in the abstract (E3 external) and the only positive RQ3 result (E6), do not survive an appropriate few-cluster method. The task-weighted estimand answers a question about E. coli and K. pneumoniae, not "across species".
- **Exact fix:** Define the estimand explicitly, either species-weighted or task-weighted, and justify it. Use a few-cluster method for inference: t-intervals on species means with k−1 df, wild cluster bootstrap with Webb six-point weights, or exact sign-flip randomisation p-values; or fit a linear mixed model (task difference ~ 1 + (1|species)) with Kenward–Roger df. Report verdicts under that method, and state for each analysis the smallest p the design can achieve. Do not report "supported" verdicts for analyses with ≤ 5 species.
- **New experiment needed:** No.

### R24-3 — MAJOR — Holm-Wilcoxon p-values, declared secondary and anti-conservative, are used to claim effects that the declared primary CI does not support
- **Location:** Section 3.5 paragraph 1 ("better than … the classifier trained on deposited labels (+0.020, Holm p = 0.023)"); Section 3.5 paragraph 2 ("its per-task VME exceeded the rule's by 0.052 (Holm p = 0.002)"); Section 3.3 paragraph 4 ("with exact EA the difference was −0.146 (8/44 tasks; Holm p < 0.001)", "opposite rankings"); Discussion paragraphs 2 and 4.
- **Evidence:** statistics_v2.json RQ4_locked_test, binary_deposited: mean +0.0203, species CI [−0.005, +0.050], LOSO p_max 0.16. posthoc_v2.json PH2_locked_test_vme, AFT vs rule: +0.0519, CI [−0.009, +0.110]. RQ2EA_locked_test, ea_exact vs reg_exact: −0.1461, CI [−0.252, +0.006]; my species-level t-CI is [−0.312, +0.040], sign-flip p = 0.125. Section 2.10 says a difference "is called supported only when this interval excludes zero" and that Wilcoxon tests "are anti-conservative". For interval-aware EA (CI [−0.004, +0.057]) the manuscript correctly declines to read the Holm result as support. For exact EA (CI also including zero) it states a firm direction, and the Discussion claims lower exact accuracy "on held-out laboratories". On the locked test this is not supported by the primary rule; only the external set supports it (−0.152 [−0.285, −0.057]).
- **Why it matters:** Choosing whichever standard supports the narrative is a form of selective inference. The "operating point" argument in Section 3.5 and the Discussion ("the learners' VME excess over the rule was no longer shown") compares a Wilcoxon-significant result at a threshold of 0.5 with a CI-inconclusive result at the prevalence threshold. Under the primary rule the excess was not shown at 0.5 either (E4 rescore: +0.052 [−0.010, +0.111], inconclusive), so the contrast between thresholds is an artefact of switching standards.
- **Exact fix:** Apply one primary standard throughout. Report RQ4 deposited-label and PH2 VME results as inconclusive, and the locked-test exact-EA difference as inconclusive (supported only on the external set). Delete or rewrite the "operating point removes the VME excess" argument. Add a single verdict table listing each comparison with its primary verdict, with the secondary Holm result beside it.
- **New experiment needed:** No.

### R24-4 — MAJOR — Inconclusive or contradicted results are reported as null effects or as equivalence in the Abstract and Conclusion; no power or minimum-detectable-effect analysis
- **Location:** Abstract ("did not change balanced accuracy", "A corrected AMRFinderPlus class rule matched every learner", "re-reading MIC predictions under new breakpoints did not outperform", "no MIC model reliably beat predicting the training mode"); Conclusion ("did not change categorical accuracy on real data", "A corrected AMRFinderPlus rule matched the learners"); Discussion paragraph 1.
- **Evidence:**
  - AFT − reg_exact bAcc: +0.019, 95% CI [−0.002, +0.043]. The 90% CI is [+0.001, +0.039] (Section 3.3 and statistics_a3 E7 "all" row), which excludes zero one-sidedly and is not inside ±0.02, so "no change" is not shown.
  - AFT − rule: 90% CI [−0.039, +0.013], so equivalence within ±0.02 fails. "Matched" means "inconclusive", and E4 found the hierarchical binary classifier *better* than the rule (+0.028, "supported" by the authors' rule).
  - RQ3: E6 CLSI 2020 is "supported" (+0.042) on the locked test by the authors' own rule.
  - E3: collapsed-value models beat the constant on the locked test (+0.098 [+0.003, +0.223]; +0.099 [+0.003, +0.219]), "supported".
  - No power analysis or MDE is reported for any registered comparison, although an equivalence margin of ±0.02 bAcc is unreachable with 7 species (90% CI widths ≈ 0.04–0.07).
- **Why it matters:** Absence of evidence is presented as evidence of absence in the parts of the paper most readers will read. With this design a 4-point bAcc gain from the interval likelihood is compatible with the data.
- **Exact fix:** Replace "did not change" with "was not shown to change (mean +0.019; 95% CI −0.002 to +0.043; equivalence within ±0.02 not shown)". Replace "matched" with "was not shown to differ from; equivalence not shown". State the E6 and E3 locked-test results that go against the summary sentence. Report for each primary comparison the MDE at 80% power given the observed between-species SD.
- **New experiment needed:** No.

### R24-5 — MAJOR — The determinant-shift "bias" (E9) is measured against interval-likelihood estimates that are not identified under near-separation, with no convergence check and no known-truth validation
- **Location:** Abstract ("by a mean difference of −2.8 dilutions, and of −3.6 where most carriers were right-censored"); Section 3.4; Discussion paragraph 3; Conclusion; Table 4 (E9 rows); Figure 3C.
- **Evidence:** results/a3/e9_family_level.csv: interval-likelihood shifts reach 18.70 log2 dilutions (Salmonella tetracycline tet(B), 98.4% of carriers right-censored), 17.5 (tet(A)) and 15.2 (K. pneumoniae ceftriaxone blaCTX-M). 31 of 155 are > 8 dilutions and 18 are > 10, which implies MICs of the order of 10^4–10^6 mg/L. Submitter-bootstrap CI widths have median 5.4 and maximum 37.3 dilutions (results/a3/e9/*.csv). The fit is `LinearInterval(l2=1e-3)` minimised with L-BFGS-B (maxiter = 500). `r.success` is neither stored nor checked, and "estimable" only requires ≥ 5 carriers. When nearly all carriers are right-censored the likelihood is monotone in the coefficient (quasi-separation), so the estimate is set by the optimiser and the tiny penalty, not by the data. The mean attenuation is driven by these values: −2.78 mean versus −2.10 median; capping the interval estimate at +8 gives −2.17; in the ≥ 50% right-censored stratum the median is −2.58 against the reported mean −3.59. E9-H1 is "confirmed" against an estimator with no known truth, although E1's synthetic censoring of exact MICs provides exactly that.
- **Why it matters:** "Collapsing biases shifts towards zero by 2.8 dilutions" is presented as the paper's clearest benefit of the censored likelihood. Part of that number is an artefact of divergent MLEs. The text's own caveat ("read as at least several dilutions above the panel") is not carried into the headline numbers or the CI.
- **Exact fix:**
  1. Validate E9 with known truth: apply the three estimators to the E1 re-censored exact training data, where the uncensored shift is known, and report the bias of each relative to truth.
  2. Record optimiser convergence, and detect separation (e.g. share of carriers above the panel ≥ 0.9), flagging those families as lower bounds.
  3. Report medians or a truncated/Winsorised summary, and profile-likelihood lower bounds instead of point means.
  4. Report the E9 statistics with the few-cluster inference of R24-2.
- **New experiment needed:** Yes (training data only; no test access).

### R24-6 — MODERATE — No multiplicity control across the A3 analyses; a few "supported" contrasts are picked out of about 200, and some of them rest on test-informed features
- **Location:** Sections 2.12, 3.3, 3.5 and 3.6; Table 4; Discussion paragraph 4.
- **Evidence:** statistics_a3.json contains 54 E1 contrasts per metric set (9 scenarios × 5 pairs × 3 metrics, plus reference contrasts), and about 96 E4 contrasts (8 pairs × 6 metric/threshold combinations × 2 sets). It also contains 8 E6 contrasts, 24 E7 contrasts and 6 E9 subsets. Each is called "supported" if its 95% CI excludes 0, with no family-wise or false-discovery control; A3 registered none. In E4 locked-test bAcc, 2 of 16 contrasts are "supported": binary_harmonised_hier − rule (+0.028) and aft_hier − binary_harmonised_hier (−0.019). These are the two featured in Section 3.5 and the Discussion. Both involve hierarchical features, which Section 2.6 says were "designed after an error analysis of the first release run that used locked-test predictions"; this caveat is not repeated where they are used to claim a learner beat the rule.
- **Why it matters:** About 5% of null contrasts will be "supported" by chance, and more than that given R24-2. The paper's main positive learner-versus-rule finding is a chance-sized, unadjusted, test-informed contrast.
- **Exact fix:** Define A3 families (per experiment × metric) and apply Holm or Benjamini–Hochberg across them. Report the number of supported contrasts against the number expected under the null. Mark every comparison involving hierarchical features as test-informed wherever it is cited, including Section 3.5 and the Discussion.
- **New experiment needed:** No.

### R24-7 — MODERATE — The primary inference and decision rules were changed after results were seen, and two registered frameworks now coexist
- **Location:** Sections 2.10, 2.11 and 3.3 ("RQ2b was formally met … we do not read it as support"); PREREGISTRATION §9–10, A2 ("Decision rules of section 10 apply unchanged") and A3 ("replaces task-level Wilcoxon as primary"); Deviation D10.
- **Evidence:**
  - A3 (dated 2026-12-02) replaced the registered primary test after v1, A1 and v2 test results had been seen.
  - The registered RQ3 non-inferiority test (one-sided 97.5% bootstrap of the *median*) is replaced in the text by the species-cluster CI of the *mean*. In statistics_v2.json the registered median bound is 0.000 for both NI tests; it is not reported.
  - The registered rank-biserial effect size is dropped (D10).
  - The RQ2 decision rule is disjunctive (bAcc *or* interval-aware EA) with no adjustment across the two metrics.
  - The RQ4 Holm family contains reg_exact_xgb, which is already in RQ2, and the trivial majority comparison (p = 3.5×10⁻¹⁰). Including the trivial comparison makes Holm easier to pass for the other six.
  - The paper never lists the verdict on each registered hypothesis (RQ2, RQ3, RQ4-NI, A1-H1, A1-H2, E1-H1, E1-H2, E9-H1).
- **Why it matters:** Readers cannot tell which claims are confirmatory. The changes are mostly conservative, but switching frameworks lets results that fail the registered rule be presented by the other (see R24-3).
- **Exact fix:** Add a table of registered hypotheses, each with its registered test, registered verdict and A3 verdict. Report the registered median-based NI. Remove majority and the duplicated reg_exact from the RQ4 Holm family, or justify them and show the effect on adjusted p. Declare the A3 change of primary inference as a deviation made after results were seen.
- **New experiment needed:** No.

### R24-8 — MODERATE — Registered E1 hypotheses are not reported as such; the abstract overstates the right-censoring result; the dose–response test pseudo-replicates
- **Location:** Abstract ("improved susceptibility calls under right and two-sided censoring (up to +0.109)"); Section 3.3 paragraph 2; Table 4.
- **Evidence:** results/a3/e1_contrasts.csv, interval − collapse bAcc: right 10% +0.035 [−0.004, +0.091] inconclusive; right 25% +0.063 supported; right 40% +0.078 [−0.002, +0.200] inconclusive; two-sided 10% +0.032 [−0.018, +0.085] inconclusive. Only 1 of 3 right-censoring scenarios is supported. E1-H1 (registered: the interval advantage grows with f and is larger for right than for left censoring) is contradicted on exact EA and MAE, where the interval model is worse, and this verdict is never stated. The dose–response Spearman ρ (−0.29 right, −0.30 left; p = 0.004 and 0.003) uses n = 96 = 32 tasks × 3 fractions as if independent.
- **Why it matters:** The abstract generalises from a single supported scenario, and the p-values for the dose–response claim are too small.
- **Exact fix:** State the verdicts on E1-H1 and E1-H2 explicitly. Rephrase the abstract to "under 25% right censoring and 25–40% two-sided censoring". Test dose–response with a task-level random-slope model, or with species-cluster inference on per-task slopes.
- **New experiment needed:** No.

### R24-9 — MODERATE — The exact-EA conclusions depend on σ, and the likelihood-selected σ lies at the edge of the grid
- **Location:** Sections 3.3 (paragraphs 2–3), 2.12 (E5) and the Discussion.
- **Evidence:** statistics_a3.json E5: exact EA 0.622 (σ = 0.5) → 0.410 (σ = 2.0); bAcc 0.838 → 0.802. The NLL-selected σ is 2.0, the largest grid value, in 24 of 53 tasks, so the likelihood optimum for those tasks lies outside the grid. E1 fixes σ at the v2 value tuned on bAcc on real data for both the interval and collapse arms. Its "interval loses exact EA in 8 of 9 scenarios" result is therefore conditional on a σ chosen for a different objective and different data.
- **Why it matters:** "Choosing σ by likelihood makes this worse" is partly an artefact of the truncated grid. A likelihood preferring σ ≥ 2 on log MIC suggests that the Gaussian/logistic AFT is misspecified for pooled multi-laboratory data (heteroscedastic across laboratories), which also bears on E9's tail extrapolation.
- **Exact fix:** Extend the σ grid (e.g. up to 4) or estimate σ by maximum likelihood. Repeat E1 with σ tuned within each arm on exact EA and on bAcc. Report a calibration or PIT check of the AFT predictive distribution on exact validation MICs.
- **New experiment needed:** Yes (training data only).

### R24-10 — MODERATE — E1, E2 and E5 reuse the folds and hyperparameters tuned on the full censored training data, which favours the "all records / interval" arms
- **Location:** Sections 2.12 and 3.2–3.3; scripts/a3_traincv.py (`best(task, "aft_xgb")` used for all arms; `E.inner_folds` are the tuning folds).
- **Evidence:** In E2 the AFT configuration was selected on the same submitter-grouped folds with all records, then applied unchanged to exact-only and to subsamples one fifth the size (median n 186 versus 827). In E1 a configuration tuned on real censored data is applied to synthetic exact-only data. There is no nested re-tuning per arm.
- **Why it matters:** Part of the all − exact-only (0.209) and all − subsample (0.055) gaps may reflect hyperparameters fitted to the "all" arm on these very folds; smaller training sets usually need different depth and regularisation. Because the size effect is small, this bias matters for the decomposition in R24-1.
- **Exact fix:** Re-tune each arm within the training folds (nested), or at minimum tune exact-only and subsample arms separately, and report how sensitive the decomposition is.
- **New experiment needed:** Yes (training data only).

### R24-11 — MODERATE — Task-level means ignore within-task sampling error; acceptance-limit counts use point estimates from tasks with as few as 6 resistant isolates
- **Location:** Sections 2.10, 3.5 ("Only 5 of 53 tasks met … VME ≤ 1.5% and ME ≤ 3%") and 3.8; Table 2.
- **Evidence:** task_level_v2.csv, locked test, aft_xgb: S. aureus clindamycin n_R = 6 (VME 0.667), S. aureus gentamicin n_R = 6. On the external set 11 tasks have n_R < 20, 4 have n_R < 10, and one task has a single non-susceptible isolate. Every task gets equal weight in the paired means, and the cluster bootstrap does not propagate isolate-level uncertainty, even though per-task isolate-bootstrap CIs exist (Table S2). VME ≤ 1.5% cannot be shown with n_R = 6: the upper 95% bound for 0 of 6 is 39%.
- **Why it matters:** Precision differs by orders of magnitude between tasks. The acceptance counts (5 against 8 tasks) are noise-dominated, and the paper's appeal to clinical acceptance standards (Humphries et al., 2018) requires confidence bounds and minimum resistant counts.
- **Exact fix:** Add a random-effects meta-analysis of per-task differences using their isolate-bootstrap SEs, with species as a higher level. Report acceptance using upper 95% confidence bounds and a minimum n_R. Flag tasks below a minimum minority count.
- **New experiment needed:** No.

### R24-12 — MODERATE — "Performance varied more between held-out laboratories than between methods" is asserted without a test, and the between-submitter range is inflated by sampling noise
- **Location:** Section 3.8 paragraph 2; Table S7; section title.
- **Evidence:** results/per_submitter_v2.csv: submitter units have n from 31 isolates (median 97). My recomputation confirms a median within-task range of 0.114 and a maximum of 0.519 for aft_xgb (44 tasks). The range of k binomial estimates grows with k and shrinks with n, and no comparison with the range expected under a common bAcc is made.
- **Why it matters:** The laboratory-heterogeneity claim, which also bears on the B3/E2 patterns, cannot be separated from small-sample noise.
- **Exact fix:** Fit a mixed model of isolate-level correctness (or per-submitter bAcc with known SEs) with submitter and method terms. Report variance components with CIs, or compare the observed spread with a parametric bootstrap under a common bAcc.
- **New experiment needed:** No (stored predictions).

### R24-13 — MINOR — The "74% of this loss" sentence attaches a training-CV ratio to the locked-test loss
- **Location:** Abstract; Discussion paragraph 1.
- **Evidence:** 0.187 is the locked-test loss; the decomposition comes from training CV, where the loss is 0.209 (Table 4). The abstract says "sample size explained 74% of this loss", meaning 0.187.
- **Why it matters:** It mixes estimands, in addition to the inversion in R24-1.
- **Exact fix:** State that the decomposition is from training cross-validation (penalty 0.209).
- **New experiment needed:** No.

### R24-14 — MINOR — The human versus non-human comparison uses different task sets
- **Location:** Section 3.8 paragraph 2.
- **Evidence:** results/subgroup_human_v2.csv: the human medians come from 40 tasks; the non-human 0.930 comes from 47 tasks. Paired within the 40 tasks, the non-human medians are 0.912 (AFT) and 0.911 (rule), so the gaps are 0.06 and 0.02, not 0.08 and 0.04.
- **Why it matters:** The comparison is confounded by task composition, and the gap is overstated.
- **Exact fix:** Report paired within-task differences, with species-cluster inference.
- **New experiment needed:** No.

### R24-15 — MINOR — E9 summary statistics use a different denominator from the analysed families
- **Location:** Section 3.4 ("79% of family shifts had submitter-bootstrap intervals excluding zero"; "Spearman 0.92", "1.4 dilutions").
- **Evidence:** statistics_a3.json E9 interval_vs_one_per_cluster has n = 221, and interval_ci_excludes_0_share is computed over the same 221 interval rows. The text's denominator is 155 families with all three treatments.
- **Why it matters:** The numbers are not comparable with the 155-family analysis.
- **Exact fix:** Recompute on the 155 families, or state n = 221.
- **New experiment needed:** No.

### R24-16 — MINOR — Hierarchical-feature gains are reported only where they are inconclusive
- **Location:** Section 3.7 paragraph 1; Discussion paragraph 5.
- **Evidence:** posthoc_v2.json PH1_external_temporal: AFT +0.040 [0.013, 0.087], reg_exact +0.029 [0.003, 0.058] ("supported"), binary +0.026 [−0.000, 0.051]. The text reports only the locked-test intervals, which include zero.
- **Why it matters:** This is not misleading in a pro-method direction, but it is selective: the external set is the less leaky evaluation (1.8% BioProject overlap).
- **Exact fix:** Report both sets, and the few-cluster inference (R24-2).
- **New experiment needed:** No.

### R24-17 — MINOR — The abstract's "no MIC model reliably beat predicting the training mode" understates supported locked-test results
- **Location:** Abstract; Section 3.3 paragraph 4; Conclusion.
- **Evidence:** E3 locked test: abl_aft_exactified − majority +0.099 [0.003, 0.219] and reg_exact − majority +0.098 [0.003, 0.223], both "supported" by the authors' rule (Table 4). "Reliably" is undefined.
- **Why it matters:** The abstract's statement conflicts with the paper's own decision rule.
- **Exact fix:** State "collapsed-value models beat the constant on the locked test but not on the external set; interval-likelihood models did not beat it on either".
- **New experiment needed:** No.

### Headline numbers I recomputed from committed results
| Claim | Manuscript | Recomputed | Status |
|---|---|---|---|
| Discard penalty, locked test | 0.187 [0.113, 0.245], 46/4 | 0.1874; my cluster bootstrap [0.111, 0.244]; species-t [0.033, 0.254] | Point estimate correct; CI too narrow |
| Discard penalty, external set | 0.178 | 0.1777 | Correct |
| AFT − reg_exact bAcc | +0.019 [−0.002, +0.043], 30/19, Holm 0.19 | +0.0194, 30/19, Wilcoxon 0.094 (Holm 0.187) | Correct |
| AFT − rule bAcc | −0.015, 22/30 | −0.0154, 22/30 | Correct |
| Size share (E2) | 74% | **26%** under the registered formula | **Inverted** |
| E9 collapse − interval | −2.78 [−4.52, −2.13] | −2.782 mean; median −2.10; species-t [−5.95, −0.74] | Driven by outliers |
| Per-submitter range | median 0.11, maximum 0.52, 44 tasks | 0.114, 0.519, 44 | Correct |
| Human vs non-human | 0.853/0.890 vs 0.930/0.930 | Non-human 0.930 is from 47 tasks; paired 0.912/0.911 | Unpaired |
| E5 exact EA by σ | 0.62 → 0.41 | 0.622 → 0.410 | Correct |
| Test-access count | 2,675 | Log has 2,675 data rows; components sum to 2,675 | Correct |

## 4. Checklist against real_reviewer_patterns.md
- **A1 (censoring, breakpoint edition):** Addressed. Interval coding, editions and indeterminate handling are specified, and portability is tested. The statistical problems are in R24-4 (RQ3 wording) and R24-2 (E6 has 4 clusters).
- **A2 (class imbalance, minority recall):** Partly addressed. bAcc, VME and ME are reported. Per-task VME uses tiny n_R, and acceptance counts lack confidence bounds (R24-11).
- **A3 (reference heterogeneity across labs):** Partly addressed. Platform shares are reported, but method is not modelled, and the submitter variance is untested (R24-12).
- **A4 (per-class sample sizes):** Partly addressed. Table 1 is per species. Per-task R/S counts are not in the main text, and the minimum n_R (6) is not discussed (R24-11).
- **B1 (lineage confounding):** Partly addressed. Cluster-disjoint and twin-removal sensitivity analyses are reported. 52% of the locked test shares a SNP cluster with training. The E9 one-per-cluster refit changes magnitudes by 1.4 dilutions and is computed on a mismatched denominator (R24-15).
- **B2 (leakage, duplicates):** Addressed by E7. A3 tuning reuses folds (R24-10).
- **B3 (site confounding):** Held-out submitters are used, but 64% BioProject overlap remains (acknowledged). The heterogeneity claim is untested (R24-12).
- **C1 (external validation):** Present (later submissions). Several locked-test claims are not replicated externally (R24-3, R24-4).
- **C2 (metrics beyond accuracy):** Addressed (VME, ME, ECE, EA). No precision–recall or MCC.
- **C3 (uncertainty):** CIs are reported everywhere, but they are anti-conservative with few clusters (R24-2), and isolate-level uncertainty is not propagated (R24-11).
- **C4 (split/CV/tuning documented):** Documented. Tuning-fold reuse in A3 (R24-10).
- **C5 (overfitting, p ≫ n):** Not a major concern for trees with a ≥ 5-count vocabulary. E9 has near-separation in a nearly unpenalised MLE (R24-5).
- **C6 (multiple testing in feature/association statistics):** Fails for A3 and E9 (R24-6). The 79% "CI excludes zero" figure for E9 is unadjusted.
- **D1 (rule-based baseline):** Present, and the rule matches or beats the learners. The "matched" wording overstates equivalence (R24-4).
- **D2 (trivial/null baseline):** Present (majority; E3 constant). The E3 external verdict is not robust (R24-2).
- **D3 (prior methods):** Partly addressed (linear interval regression in the style of Lipworth; multiclass in the style of Nguyen). No head-to-head comparison on published benchmarks.
- **E1 (representativeness):** Acknowledged (dominated by E. coli and Salmonella). The task-weighted estimand hides this (R24-2).
- **E2 (sampling bias):** Acknowledged qualitatively.
- **E3 (temporal drift):** The external set is defined by submission date, not collection date (acknowledged).
- **F1 (interpretability):** SHAP and E9 are provided. E9's validity is in question (R24-5).
- **F2 (overstated mechanistic claims):** Fails. The size-versus-information mechanism is inverted (R24-1), and the determinant "bias" rests on non-identified estimates (R24-5).
- **F3 (lineage/species markers):** Partly addressed (SHAP share on drug-relevant determinants; 17/53 tasks below 50%).
- **G1–G3 (data, code, environment):** Strong: frozen data with checksums, code, a test-access log and pinned versions. The repository and DOI placeholders are unfilled.
- **H1 (TRIPOD-style reporting):** Mostly addressed. A verdict table for registered hypotheses is missing (R24-7).
- **H2 (clinical overstatement):** Mostly restrained.
- **H3 (literature/novelty):** Adequate.
- **H4 (clarity):** The dense prose mixes two inference frameworks (R24-3, R24-7).
- **H5 (figures):** Not assessed in depth. Figure 3B carries the inverted decomposition (R24-1).

## 5. Scores (1–10)
- Novelty: 4
- Rigour: 3
- Statistics: 3
- Reproducibility: 7
- Clarity: 5
- Journal fit: 5

## 6. Recommendation
**Reject** (resubmission could be considered). The registered size-share formula, applied to the authors' own data, reverses a headline mechanistic claim (R24-1). Inference with 7 species is anti-conservative, and several "supported" results, including one in the abstract, do not survive a few-cluster method (R24-2). Two decision standards are used selectively (R24-3). Inconclusive comparisons are reported as null or as equivalence (R24-4). The determinant-bias estimate rests on non-identified MLEs (R24-5). R24-1 to R24-4 need only re-analysis of committed results; R24-5, R24-9 and R24-10 need new training-data-only experiments.

Issue counts: FATAL 1, MAJOR 4, MODERATE 7, MINOR 5.
