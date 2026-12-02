# Review R20 (final rejector), manuscript v2: "Retaining censored MICs matters more than modelling them as intervals"

Reviewer stance: independent attempt to reject. I followed the kit README access rules. I did not read STATE/, benchmark/, earlier reviews, responses or issue files. I read the manuscript, all tables, Figures 3 and 5, experiments/PREREGISTRATION.md, src/bpdrift/*.py, run_all.py, data/splits/*, results/manuscript_values.json and results/task_level_v2.csv. Every recomputation below uses committed results only. I ran no test-set evaluation.

## 1. Summary of claims
The authors linked 417,895 NCBI MIC records (30,444 isolates, 58% censored) to AMRFinderPlus genotypes and compared censoring treatments, learners and feature sets on 53 tasks. They tested on held-out submitter groups (the "locked test") and on isolates submitted from 2025 (the "external set"). Their claims:
- (a) Discarding censored records costs 0.187 bAcc.
- (b) The interval-censored AFT likelihood does not improve bAcc over collapsing censored values to exact numbers (+0.019, Holm p = 0.19).
- (c) The ranking of MIC models depends on how essential agreement (EA) is defined.
- (d) Catalogue-hierarchical features help every learner (+0.027 to +0.035, post hoc). This is presented as "mattering more than the censoring model".
- (e) No learner beats a corrected AMRFinderPlus class rule on bAcc, and the rule has the lowest very-major-error (VME) rate.
- (f) One MIC model re-read under a new breakpoint edition is non-inferior to retrained classifiers and no better than stale ones.

The paper is transparent about its history: 2,628 logged test-set accesses, the amendments, and the post hoc labels. That transparency is a real strength. It does not, however, remove the problems below.

## 2. Single strongest reason for rejection
**No affirmative, actionable conclusion of the paper rests on clean confirmatory evidence. The MIC-level framing that motivates the study is contradicted by the authors' own committed results.**

1. **The preregistered method hypothesis (RQ2b) is null, and no equivalence analysis supports reading it as "no benefit".**
2. **The only large positive result (keep censored records, +0.187) is expected by construction.** It compares the full data against a model trained on the ~23% of records that are exact (median 77% censored per task). There is no size-matched or selection-matched control (R20-6).
3. **The second positive result, hierarchical features, is circular and unconfirmed.**
   - It was motivated by an error analysis of the first locked-test run. PREREGISTRATION A1, "Diagnosis (ii)", describes test isolates in held-out laboratories carrying alleles absent from the training vocabulary.
   - It is then "shown" on that same locked test.
   - It failed its own registered confirmation (+0.013, Holm p = 0.83).
   - Its species-cluster CIs include zero.

   Even so, the abstract's last sentence recommends it as the practical take-home ("catalogue-aware features matter more than the censoring model").
4. **The interval-likelihood MIC models do not predict MICs better than a constant predictor.** From results/task_level_v2.csv (locked test, exact-EA, 53 main tasks):

   | Model | Exact-EA vs majority predictor (modal training MIC) |
   |---|---|
   | AFT | 26 wins / 26 losses, mean −0.048 |
   | Hierarchical AFT | 20/32, mean −0.066 |
   | Linear interval regression | 23/28, mean −0.093 |
   | Censored-as-exact regression | 36/16, mean +0.098 |

   Table 2 shows the same in its medians: AFT 0.613, hierarchical AFT 0.516 and linear interval 0.505, against 0.649 for the majority predictor. On the external set the figures are 0.560 and 0.487 against 0.667. The manuscript never states this, although the numbers sit in its own Table 2.

   The Introduction and RQ3 rest on the premise that "an MIC prediction can be interpreted under any breakpoint". If the MIC predictions carry less information about exact MICs than a constant, that premise fails.

**Do I judge this FATAL? Yes, for the manuscript as framed.** The data audit and the honest null on RQ2b could support a short descriptive or negative-results paper. But the headline recommendation (catalogue-aware features) and the MIC-model framing cannot be repaired by rewriting. Repairing them needs an independent confirmation set, which means new data or new laboratories.

## 3. Numbered issues

### R20-1. Interval-likelihood MIC models are no better than a constant predictor on exact MICs; not reported (MAJOR)
- **Location:** Sections 3.3 and 3.6, Discussion paragraphs 2 and 4, Table 2.
- **Evidence:** See section 2, point 4. Exact-EA medians are AFT 0.613, hierarchical AFT 0.516 and linear interval 0.505, against 0.649 for the majority predictor (locked test). The per-task win/loss counts against the majority are tied or negative. The external set gives the same picture. Only censored-as-exact regression beats the majority predictor clearly.
- **Why it matters:**
  - The paper calls the exact-EA loss "partly a property of the metric". It is actually a failure of the model to estimate MICs.
  - It undermines the claim that a single MIC model can serve several breakpoint editions: good bAcc after re-thresholding shows only that the predicted side of a breakpoint is right, not that the MIC is.
  - The explanation offered in 3.3 (predictions pushed beyond censoring limits) is explicitly untested, even though results/error_records_* contain what is needed to test it.
- **Fix:**
  - Report exact-EA against the majority predictor in the text and abstract.
  - Test the explanation directly: give the distribution of the signed error (predicted step minus observed step) on exact records, stratified by whether the predicted step lies beyond the task's modal censoring limit.
  - Drop or qualify the "genome-to-MIC" framing.
- **New experiment:** No (uses stored predictions).

### R20-2. Hierarchical-feature effect is test-informed, post hoc and failed its registered confirmation, yet it drives the abstract's recommendation (MAJOR)
- **Location:** Abstract (last sentence), Sections 2.11, 3.5 and 4, Conclusion.
- **Evidence:**
  - PREREGISTRATION A1 says the upgrade followed a diagnosis from the v1 release run, and diagnosis (ii) concerns test isolates in held-out laboratories.
  - The manuscript says only "chosen on training-set cross-validation after the error analysis of the first run". It does not say that the error analysis was of test-set errors.
  - Results: PH1 effects on the same locked test have species-cluster CIs of [−0.003, +0.047] (AFT) and [−0.007, +0.044] (binary). Fresh-task confirmation: +0.013 (CI −0.055 to +0.059, Holm p = 0.83). On the external set, the gain for linear interval regression is not significant (Holm p = 0.101), so "improved every learner" fails there.
- **Why it matters:** A hypothesis generated from test-set errors and then evaluated on the same test set is circular. The one fair test was negative.
- **Fix:**
  - State explicitly that A1 was motivated by test-set error analysis.
  - Remove the recommendation from the abstract and conclusion, or present it only as a hypothesis.
  - Write "improved on the locked test" rather than "improved every learner".
- **New experiment:** Yes, if the claim is kept. It needs independent laboratories (for example BV-BRC or PATRIC-only submitters not in NCBI antibiograms).

### R20-3. The RQ3 portability design is confounded: all classifiers are tuned on CLSI 2026 bAcc, and a "stale" EUCAST classifier beats the matched CLSI classifier (MAJOR)
- **Location:** Sections 2.8 and 3.6, Table 5, Figure 5. Code: src/bpdrift/experiment.py `tune()` uses `PRIMARY_EDITION` for every method, including binary_clsi2020 and binary_eucast2026.
- **Evidence:**
  - The hyperparameters of the "stale" CLSI 2020 and EUCAST 2026 classifiers were selected by how well they predict CLSI 2026 labels, which is the target edition in two of the three RQ3 scenarios. The "retrained" EUCAST reference was selected on the wrong edition.
  - Recomputed from task_level_v2.csv on the 33 EUCAST tasks (locked test):

    | Classifier | Mean bAcc under CLSI 2026 | Mean bAcc under EUCAST 2026 |
    |---|---|---|
    | Trained on EUCAST labels | 0.879 | 0.877 |
    | Trained on CLSI 2026 labels | 0.856 | 0.850 |

  - So a classifier trained on the "wrong" edition scored 0.023 higher than the matched one. Staleness cost 0.027 in one direction and gained 0.023 in the other.
- **Why it matters:**
  - Section 3.6 concludes that "stale classifiers lost little accuracy" and that portability is "of little practical value". These results instead show that the comparison mostly measures which label threshold gives an easier problem: the EUCAST R breakpoint lies further from the wild-type mode, and the CLSI non-susceptible class includes I. It does not measure edition staleness.
  - The tuning choice further tilts the comparison towards the stale classifiers.
- **Fix:**
  - Tune each classifier on its own training-label edition.
  - Report matched-versus-mismatched classifiers for both directions on the same task sets.
  - Discuss label separability (distance of the breakpoint from the ECOFF) as a confounder.
  - Restate the RQ3 conclusions.
- **New experiment:** Yes. Re-tuning means re-running on test sets, which requires a registered amendment and another test access.

### R20-4. The catalogue-based rule and the hierarchical features are not independent of the test labels or of the test period (MAJOR)
- **Location:** Sections 2.1, 2.6, 2.7 and 4 (limitations paragraph). Code: src/bpdrift/rules.py.
- **Evidence:**
  - The rule and the subclass, family and class features use AMRFinderPlus database 2026-10-29.1, curated after every external-set isolate (submitted from 2025) was deposited.
  - AMRFinderPlus was validated and curated against NARMS isolates with AST (Feldgarden et al., 2019, cited). Those isolates (FDA-CVM, CDC, USDA-FSIS) make up most of the Salmonella, Campylobacter and E. coli locked tests (for example Salmonella locked test: FDA-CVM 2,655 and CDC 1,099 of 3,937).
  - Section 4 concedes in one clause that the genotype "is informed by phenotype". The consequence for the headline result, that the rule "set the bar" and has the lowest VME, is never drawn.
- **Why it matters:** The rule's strength and the hierarchical gain may partly reflect curation on these very phenotypes and on later knowledge, which is label and temporal leakage. The external set is therefore not prospective for catalogue-based methods.
- **Fix:**
  - Rerun the rule and features with a catalogue version frozen before 1 January 2025 for the external set.
  - Report rule performance separately for submitters whose data were used in AMRFinderPlus validation.
  - Qualify the rule conclusion accordingly.
- **New experiment:** Yes (rule: cheap; features: needs a re-run).

### R20-5. Inconsistent evidentiary standard across claims; Holm p-values contradict the "more conservative" cluster intervals (MAJOR)
- **Location:** Abstract, Sections 2.10 and 3.2 to 3.5, Tables 3, 4, 6 and S8.
- **Evidence:**
  - Section 2.10 calls the species-cluster interval the more conservative description of uncertainty. Yet the abstract cites only Holm p for the interval-aware EA gain (p = 0.002), whose CI is [−0.004, +0.057] and whose leave-one-species-out (LOSO) max p is 0.058.
  - The exact-EA loss is called "worse" with CI [−0.252, +0.006].
  - The hierarchical gains are "Holm p < 0.001" with CIs that include zero.
  - The external-set exactified contrast favouring the interval likelihood (+0.018, Holm p = 0.033) is dismissed because its CI includes zero.
  - So the same evidence pattern is called a gain when it supports the narrative and dismissed when it does not.
  - The Wilcoxon tests treat 53 tasks as independent, although tasks share isolates (the same isolates across drugs) and E. coli plus K. pneumoniae make up 35 of the 53. A cluster bootstrap over only 7 species is itself unreliable.
- **Fix:**
  - Choose one inferential standard, preferably a cluster-aware one (for example a mixed model with species and isolate-set random effects, or a permutation test at species level), and apply it uniformly.
  - Report CIs next to every p in the abstract.
  - State that with 7 clusters the bootstrap CI undercovers.
- **New experiment:** No.

### R20-6. "Discarding censored records" is a straw-man without a size- or selection-matched control (MODERATE)
- **Location:** Abstract, Section 3.2, title.
- **Evidence:**
  - `abl_aft_drop_censored` keeps only `lo == hi` records, about 23% of training data in the median task, and these are concentrated in the panel interior near the breakpoint.
  - The 0.187 loss therefore mixes three things: lost sample size, truncation of the MIC range (selection bias), and lab-panel selection.
  - Exact-EA for this model is the best of all (0.825), which confirms it is a different estimand rather than a worse learner.
- **Why it matters:** The study's most emphasised "finding" is close to a tautology. It does not show that censored records carry information beyond their count.
- **Fix:** Add controls on training data only:
  - the full-data AFT trained on a random subsample of the same size;
  - a model trained on censored records only.

  Report the result as "range truncation" rather than "censoring".
- **New experiment:** Yes (small).

### R20-7. "Did not improve" is inferred from non-significance; no equivalence test or power analysis (MODERATE)
- **Location:** Abstract, Sections 3.2 and 4, Conclusion.
- **Evidence:** The CI for AFT versus regression is [−0.002, +0.043]. Its upper bound is larger than the hierarchical-feature effect the paper calls important (+0.027). The discussion's "about 0.01, not distinguishable from zero" picks the smaller of the two contrasts.
- **Fix:** Pre-specify a smallest effect of interest (for example 0.02, the paper's own non-inferiority margin) and run TOST. If equivalence is not shown, say the result is inconclusive.
- **New experiment:** No.

### R20-8. Abstract claim "No learner beat a corrected AMRFinderPlus class rule" contradicts Section 3.5 and Table S8 (MODERATE)
- **Location:** Abstract, Section 3.5, Table S8 (PH2).
- **Evidence:** On the external set, hierarchical AFT exceeds the rule by +0.036 (Holm p = 0.018) and the hierarchical binary classifier by +0.019 (Holm p = 0.037). The Discussion restricts the claim to "allele-level features"; the abstract does not.
- **Fix:** Make the abstract consistent ("with allele-level features, on the locked test"), or report both results together with their caveats.
- **New experiment:** No.

### R20-9. Abstract and Discussion report the rule's VME advantage but hide its error-rate trade-off on the external set and in the clinically relevant subgroup (MODERATE)
- **Location:** Abstract, Sections 3.4, 3.7 and 4, Table 2.
- **Evidence:**
  - Pooled ME on the external set: rule 0.231 versus AFT 0.098 (Table 2), so roughly one in four susceptible isolates would be called resistant.
  - Human-source isolates are the only population to which the human breakpoints legitimately apply. There the rule beats every allele-level learner by 0.037 to 0.07 median bAcc (manuscript_values "human": rule 0.890, AFT 0.853, binary CLSI 0.832, binary deposited 0.817).
  - Conversely, a large share of the data (NARMS food and animal surveillance makes up most of the Salmonella, Campylobacter and E. coli records) is scored against human clinical breakpoints. The manuscript does not report that share.
- **Fix:**
  - Give VME and ME for both test sets in the abstract.
  - Make the human-source subgroup a main-text analysis, with ECOFF-based labels for non-human isolates as a sensitivity analysis.
- **New experiment:** Yes, for the ECOFF sensitivity analysis.

### R20-10. "Held-out laboratories" are weaker than stated: submitter normalisation leaves one organisation on both sides of the split (MODERATE)
- **Location:** Sections 2.2, 2.5 and 4, Table 1. Data: data/splits/isolate_splits.csv.
- **Evidence:**
  - Salmonella: training contains "FDA (unspecified centre)" (2,192), "FDA-CFSAN" and "us food and drug administration", while the locked test contains "FDA-CVM" (2,655). C. coli and C. jejuni also have FDA groups on both sides.
  - The Salmonella locked test is 39.7% of the species, not "about a fifth" as Section 2.5 states, because one group (FDA-CVM) carried it past the threshold.
  - The S. aureus locked test is a single submitter (Queensland Health).
  - 15% of external isolates share a SNP cluster with training isolates (manuscript_values "overlap"). The paper reports only the 1.8% BioProject overlap for the external set.
  - 59% of S. aureus external isolates come from training submitters, so the external set is not uniformly "new laboratories".
- **Fix:**
  - Merge ambiguous FDA groups, or hold out whole programmes (NARMS) as units.
  - Report per-species test fractions, the number of test submitter groups, and SNP-cluster overlap for the external set.
  - Correct "about a fifth".
  - Remove "multi-laboratory" from the title, or qualify it.
- **New experiment:** Yes, if the split is redone. Otherwise a disclosure fix.

### R20-11. The preregistered decision rule is reinterpreted post hoc (MODERATE)
- **Location:** Sections 3.3 and 4. PREREGISTRATION section 10.
- **Evidence:** Under the registered rule, RQ2 is supported (interval-aware EA, Holm p = 0.002, positive medians), and Section 3.3 says so in one sentence. The title, abstract and conclusion then argue the opposite because the registered metric is now judged to be partly an artefact. The authors chose this metric and decision rule themselves.
- **Why it matters:** Readers of a preregistered study need the registered verdict up front, followed by the post hoc reinterpretation clearly labelled as such.
- **Fix:** State in the abstract that "by the registered decision rule RQ2 was supported on interval-aware EA", and label the reinterpretation as post hoc.
- **New experiment:** No.

### R20-12. Test-set reuse and analysis-by-review: the "corrected" analysis is shaped by reviewers who had seen test results (MODERATE)
- **Location:** Section 2.11, Table S3.
- **Evidence:**
  - There were 2,628 test-set accesses. Fourteen review rounds that had seen the v1 and A1 test results specified the corrections in A2: the rule's intrinsic-gene list, the EUCAST "I" coding, the new drug keys and the added controls.
  - Each correction is defensible, but the selection of which definitions to revisit was made with test results in view.
  - The claim that "corrections reduced rather than created the advantages of the censoring model" covers only the AFT comparisons. The rule correction raised the comparator from 0.845 to 0.889 and turned "AFT ≥ rule" into "rule ≥ AFT", which is a headline result.
- **Fix:**
  - Present every v2 conclusion as exploratory.
  - Add a v1 to v2 sensitivity column for every headline claim, including rule versus learners and the VME conclusion.
- **New experiment:** No.

### R20-13. "Independent review rounds" were simulated AI reviews (MODERATE)
- **Location:** Section 2.11 and PREREGISTRATION A2, compared with the Generative AI statement ("ran simulated peer-review rounds").
- **Evidence:** The methods describe "Fourteen independent review rounds". Readers will take this to mean human peer review.
- **Fix:** Describe them accurately as automated, AI-simulated internal reviews.
- **New experiment:** No.

### R20-14. The manuscript is not submission-ready; no human has taken accountability (MAJOR, administrative)
- **Location:** Back matter.
- **Evidence:** "[REPOSITORY URL]", "[Zenodo DOI]", placeholder author contributions and funding, "[AUTHORS: insert exact model name and version]", and "[AUTHORS: before submission, state here that you have verified…]".
- **Why it matters:** Frontiers requires human authors to take responsibility for AI-generated content, and requires data availability at submission. As written this is a desk-reject.
- **Fix:** Complete all fields, have named authors verify the content, and deposit the data and code with a DOI.
- **New experiment:** No.

### R20-15. Hand-curated drug-to-subclass mapping for the "AMRFinderPlus class rule" is undocumented in the paper (MODERATE)
- **Location:** Section 2.7. Code: src/bpdrift/rules.py `DRUG_KEYS`.
- **Evidence:**
  - AMRFinderPlus makes no drug calls. The rule depends on a hand-written mapping, for example:
    - trimethoprim-sulfamethoxazole uses only the TRIMETHOPRIM subclass, so sul genes are ignored;
    - amoxicillin-clavulanate excludes broad-spectrum β-lactamases;
    - quinolone drugs fire on any single QUINOLONE determinant.
  - The mapping was amended after test access (A2 added kanamycin, oxacillin and linezolid keys).
  - The name "AMRFinderPlus class rule" suggests it is an official tool output.
- **Fix:**
  - Publish the mapping as a supplementary table.
  - Rename the comparator (for example "catalogue-subclass rule, authors' mapping").
  - Run a sensitivity analysis with an independent mapping (for example ResFinder phenotype tables).
- **New experiment:** Yes (light).

### R20-16. Motivating claim rests on a non-peer-reviewed data deposit (MINOR)
- **Location:** Introduction paragraph 3 and Discussion paragraph 2 (Shuaibu, 2026, Zenodo).
- **Evidence:** The RQ2b hypothesis is framed as a test of a Zenodo data/code deposit. Batisti Biffignandi et al. (2024) is the peer-reviewed precedent and is treated only briefly.
- **Fix:** Anchor the hypothesis in the peer-reviewed censored-MIC literature, and keep the deposit as secondary.
- **New experiment:** No.

### R20-17. Error-analysis overstatement (MINOR)
- **Location:** Section 3.7.
- **Evidence:** "a failure no determinant-based method can avoid". Learners do use non-drug determinants (41% of SHAP mass, Section 3.7), and uncatalogued mechanisms (porins, efflux, novel mutations) are learnable in principle.
- **Fix:** Soften to "that the catalogue rule cannot avoid".
- **New experiment:** No.

### R20-18. Species bookkeeping (MINOR)
- **Location:** Section 2.1, Table 1, Abstract.
- **Evidence:** Methods list 8 taxonomic groups including Enterobacter and "E. coli/Shigella". Table 1 has no Enterobacter, splits Campylobacter into two species, and has 0 P. aeruginosa tasks. The abstract's "eight species" therefore refers to a different eight. The handling of Shigella is not stated.
- **Fix:** Reconcile the lists and give exclusion counts.
- **New experiment:** No.

### R20-19. Code defect: MIC multiclass ignores the EUCAST R breakpoint (MINOR)
- **Location:** src/bpdrift/models.py `MultiClass.predict` → `p_ns` uses only `bS`, whatever the standard.
- **Evidence:** For EUCAST the positive class is MIC > R, but multiclass computes P(MIC > S). Its mean EUCAST bAcc is 0.782, against 0.847 under CLSI. The other MIC models show no such drop.
- **Why it matters:** Only secondary EUCAST metrics are affected, but they are claimed to have been computed for all methods (Section 2.9).
- **Fix:** Use `bR` for EUCAST, re-score from stored predictions (the stored p_ns values are wrong, so re-scoring needs the stored class probabilities or a re-run), or drop the multiclass EUCAST metrics.
- **New experiment:** No or minor.

### R20-20. Audit reporting is selective (MINOR)
- **Location:** Section 3.1, Figure 2C.
- **Evidence:** The text says disagreement "reach[es] 42% for K. pneumoniae and polymyxin B". The audit includes higher values (P. aeruginosa polymyxin B 100%, colistin 88%, E. coli polymyxin B 76%, C. coli ciprofloxacin 51%), which are excluded only by the n ≥ 200 display filter that is stated in the figure legend.
- **Fix:** State the filter in the text, or report the maximum across all pairs.
- **New experiment:** No.

### R20-21. Exploratory result omitted (MINOR)
- **Location:** Section 3.2, Table S7.
- **Evidence:** For the hierarchical pair, the gain correlates with right-censoring (ρ = 0.305, p = 0.026). The text reports only the null for the allele-level pair.
- **Fix:** Report both, labelled exploratory.
- **New experiment:** No.

### R20-22. Figure 5 labelling (MINOR)
- **Evidence:** The "CLSI 2026: vs classifier retrained" row uses only the 11 CLSI 2020 tasks, and the legend calls it "descriptive", yet the row shows Holm-adjusted p.
- **Fix:** Label the task counts per row and drop p from the descriptive rows.
- **New experiment:** No.

### Coverage against real_reviewer_patterns.md
- **Covered adequately by the manuscript:** A1 (breakpoint editions), C1, C3, D1, D2, G2 (database version pinned).
- **Not adequately covered:**
  - B1/F3: lineage. The SHAP analysis shows 41% of signal is non-mechanistic, yet the locked test shares SNP clusters for 52% of isolates.
  - B2: leakage through the catalogue and submitter aliasing (R20-4, R20-10).
  - A2/A4: no main-text per-task table of R/S/I counts. Table S2 gives only the test n.
  - E1/E2: dominance of US NARMS data is not quantified by country or source.
  - H2: practical recommendations on scant confirmatory evidence (R20-2).
  - D3: no head-to-head with a published MIC predictor (for example Nguyen-style XGBoost on k-mers), which is acknowledged only implicitly.

## 4. Scores (1–10)
| Criterion | Score | Reason |
|---|---|---|
| Novelty | 4 | Benchmarking censoring treatments is useful. The main affirmative message (keep censored data) is expected, and the new feature idea is unconfirmed. |
| Rigour | 4 | Test reuse; a test-informed amendment; a confounded RQ3; catalogue leakage; no size-matched control. |
| Statistics | 4 | Inconsistent standard; non-independence of tasks; 7-cluster bootstrap; no equivalence test. |
| Reproducibility | 7 | Excellent logging and code, but repository and DOI are placeholders. |
| Clarity | 6 | Well written and honest about its history, but the abstract is selective and contradicts Section 3.5. |
| Journal fit | 6 | In scope for the Antimicrobials, Resistance and Chemotherapy section. |

**Recommendation: Reject** (a re-scoped resubmission is encouraged).

A resubmission could be a descriptive or negative-results paper on the audit plus the RQ2 null, with an equivalence analysis. Alternatively, the authors could evaluate the hierarchical features and the rule on genuinely independent, catalogue-naive laboratories, with RQ3 re-tuned per edition.

## 5. Issue count
- FATAL: 0 as separate items. The combined rejection reason in section 2 is judged fatal to the paper as framed.
- MAJOR: 6 (R20-1, R20-2, R20-3, R20-4, R20-5, R20-14)
- MODERATE: 9 (R20-6 to R20-13, R20-15)
- MINOR: 7 (R20-16 to R20-22)
