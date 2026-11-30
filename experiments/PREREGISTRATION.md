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
(none yet)
