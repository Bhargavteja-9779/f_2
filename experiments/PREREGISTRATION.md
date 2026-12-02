# Pre-registration v1 — censoring-aware genome-to-MIC prediction from heterogeneous public data

Registered by Git commit (timestamp = proof) before any locked-test or external evaluation. Tag `prereg-v1` (recorded in `STATE/TAGS.md`; tag pushes are blocked by the environment). Results used so far: descriptive data audit (`scripts/empirical_check.py`, censoring counts) and a quick-mode smoke test on 2 tasks with inner-CV on TRAIN only (`results/runs_quick`, 2 configs × 2 folds) used to debug code. No locked-test or external data have been evaluated (`results/test_access_log.csv` does not exist at registration).

## 1. Hypothesis
Public genome–MIC data pooled from many laboratories are mostly censored and interpreted under heterogeneous breakpoint editions. A gradient-boosted model of log2 MIC trained with an interval-censored likelihood (XGBoost accelerated-failure-time objective; "AFT") uses censored observations correctly, and its predicted MIC distributions can be re-interpreted under any breakpoint edition without retraining.

## 2. Research questions and experiments
- **RQ1 (audit, descriptive):** How censored, panel-heterogeneous and breakpoint-inconsistent are public NCBI genome–MIC data? → Proportion censored, number of distinct panel limits per species × drug, share of deposited calls that disagree with CLSI 2026 / EUCAST 2026 re-interpretation (all 8 species; bootstrap 95% CIs over isolates).
- **RQ2 (censoring):** Does the censored likelihood improve prediction over treating censored MICs as exact or discarding them? → AFT vs `reg_exact_xgb`, `abl_aft_exactified`, `abl_aft_drop_censored`.
- **RQ3 (portability across breakpoint editions):** After a breakpoint change, does re-thresholding the AFT predictions beat binary classifiers trained under the previous/other edition? → AFT vs `binary_clsi2020` evaluated against CLSI 2026 truth; AFT vs `binary_harmonised` (CLSI 2026-trained) and vs `binary_eucast2026` evaluated against the other standard.
- **RQ4 (comparison with standard practice):** How does AFT compare with the AMRFinderPlus class rule, a binary classifier trained on deposited labels, an edition-specific binary classifier, MIC multiclass (Nguyen-style), linear interval regression (Lancet Microbe 2025-style) and a majority baseline?
- **RQ5 (generalisation and robustness):** Do conclusions hold on unseen laboratories (locked test), on later submissions (external temporal set), on cluster-disjoint subsets, per species, and under reduced training data?

## 3. Data and splits (frozen)
- Dataset `data/frozen/mic_long_v1.parquet` (SHA-256 in `data/SHA256SUMS`): 419,410 isolate × drug MIC records, 30,475 isolates, 8 species (NCBI BioSample antibiograms linked to NCBI Pathogen Detection AMRFinderPlus genotypes).
- Splits `data/splits/isolate_splits.csv` (seed 20261130): `external_temporal` = submission date ≥ 2025-01-01 (3,135 isolates); `locked_test` = submitter groups held out within each species from the pre-2025 pool (~20%; 7,926 isolates); `train` = rest (19,414). Inner validation: GroupKFold by submitter on train (k = min(5, #submitters)).
- Tasks `data/splits/task_selection.csv`: 53 species × drug tasks (rule in DATASETS.md, decided on train data only).

## 4. Features and outputs
Binary presence of AMRFinderPlus determinants (genes and point mutations, tags kept; vocabulary = tokens seen ≥5 times in the task's training rows) + number of determinants. No phenotype, submitter, panel, platform or date features.

## 5. Methods (all with identical splits, features and tuning budget)
Proposed: `aft_xgb` (XGBoost `survival:aft`; latent MIC interval (2^(k−1), 2^k] for an exact reading k, (0, x] for ≤x, (x, ∞) for >x; distribution ∈ {normal, logistic}, scale ∈ {0.5, 1, 1.5} tuned).
Baselines: `reg_exact_xgb`, `multiclass_xgb`, `linear_interval`, `binary_deposited`, `binary_harmonised` (CLSI 2026 labels), `amrfinder_rule` (class-level rule, AMRFinderPlus DB 2026-10-29.1), `majority`.
Ablations: `abl_aft_drop_censored`, `abl_aft_exactified` (same AFT loss, censored readings collapsed to exact values), `abl_aft_genes_only` (point mutations removed).
Portability baselines: `binary_clsi2020`, `binary_eucast2026` (trained on that edition's labels, never retrained).
Methods whose label edition is unavailable for a task are skipped for that task (logged).

## 6. Tuning budget
Random search, 12 configurations per method per task from the spaces in `src/bpdrift/experiment.py` (sampling seed derived from method/species/drug), 5-fold submitter-grouped inner CV on TRAIN; selection criterion for every method = mean inner-CV balanced accuracy (S vs non-S, CLSI 2026). `linear_interval`: 5 L2 values (all evaluated). Rule and majority: no tuning.

## 7. Seeds
Final models refit on full TRAIN with seeds 0–9 (fixed list). Metrics are averaged over seeds per task; all seeds are reported.

## 8. Metrics
- **Primary:** balanced accuracy of non-susceptible (I/R) vs susceptible under **CLSI 2026** on the **locked test**, records with a determinable category (indeterminate censored records excluded and counted).
- Secondary: sensitivity (1 − VME-like rate), specificity (1 − ME-like rate), Brier score, ECE (10 bins), the same metrics under EUCAST 2026 and CLSI 2020; essential agreement (predicted step within ±1 dilution; interval-aware for censored truth, and exact-only subset) for MIC-level methods; all metrics on external_temporal and cluster-disjoint subsets.

## 9. Statistical analysis
- Unit of analysis for cross-task claims: task (seed-averaged metric). Paired two-sided Wilcoxon signed-rank tests of AFT vs each comparator across tasks; Holm correction within each RQ family (RQ2: 3 comparisons; RQ3: up to 3; RQ4: 7). Effect size: median paired difference with 95% bootstrap CI (10,000 resamples of tasks); also matched-pairs rank-biserial correlation.
- Per-task uncertainty: 95% CIs by bootstrap over isolates (2,000 resamples, seed-averaged predictions).
- RQ3 restricted to tasks where the two editions' breakpoints differ (decided from the breakpoint table, not results).
- RQ3 non-inferiority analysis vs `binary_harmonised` on CLSI 2026: margin −0.02 balanced accuracy, one-sided 97.5% bootstrap CI of the median difference.
- Significance threshold α = 0.05 after Holm correction.

## 10. Decision rules / what counts as failure
- RQ2 supported if AFT beats `reg_exact_xgb` and `abl_aft_exactified` (Holm-adjusted p < 0.05, positive median difference) on the primary metric or on interval-aware EA.
- RQ3 supported if AFT beats the stale-edition binary classifiers in the restricted task sets.
- **Failure:** if neither RQ2 nor RQ3 is supported, the method claim fails; the paper will then report the audit and the negative modelling result honestly, and the project returns to E.6.5.
- Non-significant differences will be reported as such, never as improvements.

## 11. Stopping rules
Single release run of the pre-registered study (`run_all.py --mode full --release --reason "prereg-v1 release"`). Any later method change is tuned on inner CV only, recorded in the Deviations section, and its release evaluation is labelled as additional (with the number of test-set evaluations reported).

## 12. Planned additional analyses (pre-specified)
Per-species breakdown; learning curve (25/50/100% of training submitters, seeds 0–4) for AFT and the two strongest comparators; error analysis by mechanism class (determinant classes driving false calls), by MIC distance to breakpoint, and by submitter; determinant effect estimates (SHAP values of the AFT model on log2 MIC) compared with published single-site interval-regression effects; computational cost (fit time, prediction time, memory) on the same hardware.

## Deviations
D1 (v1 release). The "single release run" was executed in three invocations of the same command after worker restarts (resumable; DONE markers skip finished seeds), and four units were logged twice in results/test_access_log.csv; every access is logged (see amendment A2 for the full count).
D2 (v1 statistics). scripts/statistics.py (v1) applied Holm within each breakpoint scenario instead of within the pre-registered RQ3 family; corrected in A2 (all v1 RQ3 results are superseded).
D3. The censoring-mechanism analysis (gain vs right-censored fraction) was not pre-registered and is exploratory.
D4. Pre-registered analyses not reported in v1 (error analysis by submitter, SHAP comparison with published effects, prediction time/memory, abl_aft_hier which was identical to aft_hier) are addressed in A2 or listed as not done.

D5 (2026-12-02, after the A2 re-run, reported in the manuscript). The pre-registered learning curve (section 12) was run once on v1 data with comparators that were not the registered "two strongest" and is not repeated after the A2 corrections; its v1 output stays in results/learning_curve.csv and is not reported.
D6 (2026-12-02). The planned comparison of SHAP values with published single-site interval-regression effects was not done; SHAP is reported only as the share of attribution on drug-relevant determinants (results/shap_top10_aft_hier_v2.csv).
D7 (2026-12-02, post hoc, labelled as such). Two descriptive comparison families computed from stored A2 predictions without new test access: PH1 (each learner with hierarchical vs allele-level features) and PH2 (hierarchical learners vs the AMRFinderPlus rule on balanced accuracy and standard VME); scripts/posthoc_v2.py, results/posthoc_v2.json, Holm within each family.
D8 (2026-12-02). Fresh A1 task Staphylococcus aureus–linezolid has no non-susceptible isolates in either test set under CLSI 2026, so categorical metrics are undefined; A1 statistics use 15 tasks.

D9 (2026-12-02). The RQ1 audit confidence intervals (scripts/audit_rq1.py) bootstrap over records rather than over isolates or submitters; they therefore understate uncertainty for clustered records and are reported as descriptive.
D10 (2026-12-02). The pre-registered matched-pairs rank-biserial correlation is not reported; the A2 statistics report mean and median paired differences, wins/losses/ties, sign-test p and species-cluster bootstrap intervals instead (scripts/statistics_v2.py).

### Amendment A1 (2026-11-30) — novelty iteration 1 (registered before any evaluation of the changes below)
**What was seen.** The pre-registered release run (v1) was completed and analysed (results/statistics.json). RQ2 was not supported on the primary locked test (AFT vs censored-as-exact regression: median Δ balanced accuracy +0.000, Holm p = 0.0625) but was supported on the external temporal set; RQ3 was supported only for EUCAST 2026 → CLSI 2026; AFT was non-inferior to the edition-specific classifier. All v1 results will be reported unchanged.
**Diagnosis (pre-specified error analysis).** (i) Large AFT gains concentrate in right-censored tasks where censored-as-exact regression collapses; (ii) a second failure mode affects all ML models in some held-out laboratories: 15–38% of test isolates carrying a drug-relevant determinant carry ≥1 relevant allele absent from the training vocabulary, while the catalogue rule recognises them; (iii) 71% of AFT errors lie within one dilution of the breakpoint.
**Upgrade chosen on TRAIN inner CV only** (results/dev/iteration1_inner_cv.csv, scripts/dev_iteration.py): catalogue-hierarchical features (allele → gene family → AMRFinderPlus subclass → class, plus a drug-relevant-determinant indicator). Inner-CV mean balanced accuracy: AFT 0.8607 → 0.8702 (34/16 tasks improved, Wilcoxon p = 0.008). Monotone constraints added no gain (−0.0019, p = 0.55) and are dropped from the method (kept as ablation `aft_hier_mono`). Comparators receive the same features (`binary_harmonised_hier`, `reg_exact_hier`).
**Confirmation design.** Because the v1 locked test and external sets have been seen, the primary confirmation uses a FRESH task set never evaluated by any method: all species–drug pairs not among the 53 v1 tasks with ≥200 training records, ≥50 locked-test records, ≥3 training submitters and minority share ≥5% (16 tasks, incl. 6 Pseudomonas aeruginosa tasks; data/splits/task_selection_fresh.csv; same isolate splits). All methods (the v1 set plus `aft_hier`, `aft_hier_mono`, `abl_aft_hier`, `binary_harmonised_hier`, `reg_exact_hier`) are tuned with the same budget and evaluated once on the fresh tasks' locked-test and external portions.
**Hypotheses A1.** A1-H1: `aft_hier` > `aft_xgb` (primary metric, fresh locked test). A1-H2: `aft_hier` > `reg_exact_hier` and > `binary_harmonised_hier`; non-inferiority vs `binary_harmonised_hier` with margin −0.02. Wilcoxon over tasks, Holm within family; with 16 tasks power is limited and the result will be reported as such. Secondary (labelled post hoc, test previously seen): the same comparisons on the 53 v1 tasks.

### Amendment A2 (2026-12-01) — error corrections after independent review (registered before any v2 evaluation)
**Why.** Fourteen independent review rounds (REVIEW/review_R00..R13.md) found errors in data, code and analysis that affect the v1 and A1 results. All v1/A1 outputs are kept unchanged in results/runs/ and results/statistics*.json for transparency; the corrected v2 analysis below replaces them as the reported results. No error correction was chosen by looking at its effect on results: each fixes a definition that contradicts the protocol, the manuscript or the clinical standard.
**Corrections.** (1) Data QC: MIC values off the doubling-dilution series (|log2 MIC − nearest integer| > 0.15) are removed (1,515 of 419,410 records, 0.36%; scripts/make_qc_v2.py, data/QC_V2.md), which removes WRAIR-MRSN records with a lost decimal point ('≤25' for '≤0.25'). (2) Censored-as-exact comparators (`reg_exact_xgb`, `reg_exact_hier`, `abl_aft_exactified`) code '>x' as 2x as the protocol states (v1 coded it as 4x). (3) EUCAST 'I' (susceptible, increased exposure) is counted on the susceptible side; the EUCAST positive class is R (MIC > R breakpoint). CLSI I/SDD remain non-susceptible as pre-registered. (4) EUCAST systemic breakpoints stored with site 'Non-meningitis'/'Intravenous' are used (v1 discarded them). (5) Rule baseline: chromosomal/intrinsic determinants (blaEC, blaADC, blaPDC, OXA-51-family, OXA-50-family, oqxAB) are not counted, and kanamycin, oxacillin and linezolid receive drug keys; the hierarchical `R:rule_hit` column uses the same logic. (6) Hyperparameter sampling is seeded deterministically (CRC32 of method|species|drug) instead of Python's salted hash(). (7) `abl_aft_hier` = `aft_hier` without the `R:rule_hit` column (as intended).
**Added controls (reviewer R07).** `linear_interval_hier` (linear interval-censored regression) and `logistic_hier` (L2 logistic regression on CLSI 2026 labels), both with the hierarchical features and the same tuning protocol. `aft_hier_mono` (exploratory, unreported) is not re-run.
**Runs.** All other methods on the 53 main tasks and the 16 A1 tasks, same splits, seeds 0–9, same tuning budget, output results/runs_v2/, one command per task set with reason "A2 corrected re-analysis". Both test sets have been evaluated before (v1, A1), so v2 is a corrected re-analysis, not an untouched confirmation; the A1 task set is no longer independent (67% of its test isolates are in the main locked test). Every access is logged.
**Statistics (scripts/statistics_v2.py).** Unit = task (seed-averaged). Holm within the pre-registered families: RQ2 = {reg_exact_xgb, abl_aft_exactified, abl_aft_drop_censored}; RQ3 = all stale-edition comparisons (scenarios × comparators) in one family; RQ4 = the 7 comparators; A1 = {aft_xgb, reg_exact_hier, binary_harmonised_hier} for aft_hier. Reported for every comparison: mean and median paired difference, Wilcoxon p, sign-test p, wins/losses/ties, species-cluster bootstrap 95% CI of the mean difference (resampling species, then tasks), and leave-one-species-out sensitivity. Also: exact-only and interval-aware EA, ECE, standard VME/ME (R called S / S called R, three-category truth), human-source-only subgroup, per-held-out-submitter spread, and the Holm-adjusted RQ3 non-inferiority. Decision rules of section 10 apply unchanged.

