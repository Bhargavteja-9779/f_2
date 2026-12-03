# Amendment A3: outcome under the registered rules
Source: results/a3/statistics_a3.json (scripts/a3_statistics.py). Primary inference = mean paired task-level difference with a two-stage species-cluster bootstrap 95% CI (10,000 resamples, seed 20261202); "supported" iff the CI excludes 0; "equivalent" iff the 90% CI lies within the registered margin (±0.02 bAcc, ±0.05 EA, ±0.25 steps MAE); otherwise "inconclusive". E1/E2/E5/E9 use TRAIN-only cross-validation (no test access). E3/E4/E7 re-score stored v2 predictions (logged accesses "A3 re-scoring"; the run was interrupted and restarted, so three such rows exist; see Deviation D11). E6 is a logged release evaluation of two re-tuned classifiers.

## E1 controlled re-censoring (32 tasks, 6 species; the registered task rule excludes one species)
- **E1-H1 (interval likelihood's advantage over collapse-to-exact grows with f, larger for right than left censoring): SPLIT.**
  - Balanced accuracy (CLSI 2026): the advantage grows with f under two-sided censoring (+0.032 inconclusive at f=0.1, +0.067 [0.016, 0.121] at 0.25, +0.109 [0.054, 0.216] at 0.4) and is supported for right censoring at f=0.25 (+0.063 [0.014, 0.124]); under left censoring the two are equivalent (f=0.1, 0.25) or inconclusive (f=0.4). Direction and side as hypothesised.
  - Exact EA: the opposite. The interval likelihood is worse than collapse in 8 of 9 scenarios (CI excludes 0), from -0.021 (left, f=0.1) to -0.126 (left, f=0.4); task-level Spearman between realised censored fraction and the EA gain is negative on all sides (rho -0.24 to -0.30). MAE is also worse for the interval likelihood wherever the CI excludes 0.
  - Conclusion: under controlled censoring, the interval likelihood recovers categorical (breakpoint-side) information that collapse loses, but its point predictions of exact MICs are less accurate. This is a trade-off, not a dominance result.
- **E1-H2 (drop loses more than a size-matched subsample): SUPPORTED for bAcc under right and two-sided censoring** (size_matched - drop: +0.065 to +0.135, all six CIs exclude 0); inconclusive under left censoring. On exact EA, no supported advantage (one scenario favours drop).
- Collapse ≤x→x/2 vs ≤x→x (left/both): equal bAcc, worse exact EA and MAE (supported in 4 of 6 scenarios). The v2 collapse convention is not a weak strawman.

## E2 size-matched discard control on real censoring (52 tasks, 7 species)
- all - exact_only bAcc +0.209 [0.147, 0.253]; all - size_matched +0.055 [0.026, 0.076] (supported); share of the discard penalty explained by training-set size 0.26 [0.14, 0.36] (interval EA: 0.21 [0.12, 0.34]). CORRECTED 2026-12-03 (Deviation D12): the first version of this file reported 0.74 [0.64, 0.86], which is 1 minus the registered share (scripts/a3_statistics.py computed the complement); size-matched subsample - exact only = +0.154 [0.106, 0.199].
- Size + class-ratio matched subsample still beats exact-only by +0.098 [0.030, 0.131].
- Conclusion (corrected 2026-12-03, D12): only about a quarter of the discard penalty is a sample-size effect (all - size_matched +0.055); the larger part (size_matched - exact_only +0.154) comes from which records are discarded. That remainder mixes the selective loss of high MICs with the loss of the submitters/panels that report censored values (R26-2), so it bounds, not isolates, the information in censored labels. The first version of this conclusion ("most of the penalty is a sample-size effect") was based on the inverted share and is withdrawn.

## E5 AFT scale (53 tasks)
- Exact EA falls monotonically with scale (0.62 at 0.25-0.5 to 0.41 at 2.0); bAcc peaks at 0.5. The scale chosen by validation NLL (most often 2.0) is worse than the bAcc-tuned scale on bAcc (-0.032), interval EA (-0.017) and exact EA (-0.101), all supported; ECE inconclusive.
- Conclusion: the poor exact EA of AFT models is partly a hyperparameter consequence (wide predictive distribution), and likelihood-based selection worsens it. Report as a mechanism for E1/E3.

## E3 constant predictor on exact MICs
- Locked test, exact EA vs training-mode constant: aft_xgb -0.048 [-0.231, 0.194], aft_hier -0.066, linear_interval -0.093 (all inconclusive); collapse/exact-trained models +0.094 to +0.107 (CIs just exclude 0).
- External temporal, exact EA: aft_xgb -0.158 [-0.328, -0.020], aft_hier -0.172, linear_interval(_hier) -0.165 (supported: WORSE than the constant predictor); collapse/exact-trained models inconclusive (-0.022 to +0.004).
- Interval EA: every MIC model beats the constant by +0.14 to +0.48 (all supported).
- Conclusion (must be in the abstract-level message): on exactly measured MICs no MIC model reliably beats predicting the training mode, and interval-likelihood models are worse than it on the external set. MIC-level claims must be limited to interval agreement and categorical calls.

## E4 operating points (training-prevalence threshold)
- At 0.5: no learner differs from the corrected rule on bAcc (all inconclusive). aft_xgb has lower ME than reg_exact_xgb (-0.048) and abl_aft_exactified (-0.037), supported on both test sets; higher VME than abl_aft_exactified (+0.014, locked).
- At the training-prevalence threshold: binary_harmonised_hier beats the rule on bAcc (+0.028 [0.006, 0.056], locked; external inconclusive +0.030) with lower ME (-0.049, locked); aft_hier is below binary_harmonised_hier (-0.019 [-0.051, -0.001], locked). VME of learners vs rule: inconclusive everywhere.
- Registered RQ4 sub-analysis "VME at the threshold matching the rule's training ME" was NOT run (needs training out-of-fold predictions not stored in v2) -> Deviation D11.
- Conclusion: the v2 statement "no learner beat the corrected rule" holds at 0.5; at a tuned threshold a hierarchical classifier beats the rule on the locked test only (not confirmed externally). The interval model has no operating-point advantage over the classifier.

## E6 edition-specific tuning (RQ3; 11 CLSI 2020 tasks / 33 EUCAST tasks)
- CLSI 2020 -> 2026: aft_xgb re-read vs edition-tuned stale classifier +0.042 [0.012, 0.070] at 0.5 and +0.043 [0.009, 0.077] at the prevalence threshold (locked, 4 species; supported); external temporal +0.036 [-0.005, 0.086] and +0.020 (inconclusive).
- EUCAST 2026 -> CLSI 2026 and the NS->R positive-class change: inconclusive on both sets.
- Conclusion: with fairer (edition-specific) tuning, the re-read MIC model beats a stale CLSI 2020 classifier on the locked test, but in only 11 tasks / 4 species and not confirmed on the external set. RQ3 remains "not supported as a general portability claim"; report the CLSI 2020 result as a locked-test-only, small-sample finding.

## E7 twin and single-submitter sensitivity
- 1,031 of 7,926 locked-test isolates (13.0%) are species+genotype+antibiogram twins of TRAIN isolates. Removing them changes no contrast (e.g. aft_xgb - abl_aft_drop_censored +0.187 -> +0.186; aft_xgb - amrfinder_rule -0.015 -> -0.014).
- Restricting to the 5 multi-submitter species (46 tasks): same pattern (drop-censored +0.178 supported; all others inconclusive/equivalent).
- Conclusion: the leakage concern of R17-2/R17-3 does not change any conclusion.

## E9 determinant MIC shifts under censoring treatments (155 determinant families, 46 tasks, 7 species)
- **E9-H1 SUPPORTED.** Collapse-to-exact attenuates determinant shifts relative to the interval likelihood by -2.78 dilutions [-4.52, -2.13] overall; -3.59 [-5.87, -2.85] when >=50% of carriers are right-censored; inconclusive when <25%. Spearman with the right-censored share rho = -0.42 (p = 5e-8). Exact-only fits attenuate more (-3.65 overall, -4.71 when >=50%).
- 79% of interval-likelihood shifts have bootstrap-over-submitter CIs excluding 0. One-isolate-per-SNP-cluster refit: Spearman 0.92 with the full fit, mean absolute difference 1.38 dilutions (lineage adjustment matters for magnitude, not ranking).
- Conclusion: the main scientific value of the interval likelihood is in effect estimation (determinant MIC shifts), not prediction. This is the interpretability upgrade for the benchmark gate.

## Consequence for manuscript v3
Reframe around: (1) discarding censored MICs costs mainly through which records are removed (74% of the E2 penalty not explained by size; E1-H2), only 26% through sample size; (2) interval likelihood vs collapse is a trade-off: better categorical calls under right/two-sided censoring, worse exact-MIC point predictions (E1, E5), and on real exact MICs no MIC model reliably beats a constant predictor (E3); (3) for estimating what determinants do, collapse/discarding bias shifts toward zero by about 3 dilutions where carriers are right-censored (E9); (4) operating points, edition tuning and twin removal do not rescue any v2 superiority claim (E4, E6, E7), with the CLSI 2020 locked-only exception reported. Primary inference throughout = species-cluster CIs; task-level Wilcoxon secondary.
