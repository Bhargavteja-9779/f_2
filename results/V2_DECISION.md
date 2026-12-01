# A2 corrected re-analysis: outcome under the pre-registered decision rules (section 10)
Source: results/statistics_v2.json (scripts/statistics_v2.py), task = unit, Holm within prereg families, main task set (53 tasks, 7 species), locked test unless stated.

## RQ2 (censoring-aware AFT vs censored-as-exact): FORMALLY SUPPORTED, but only on interval-aware EA
- Primary metric (balanced accuracy, CLSI 2026): aft_xgb vs reg_exact_xgb +0.019 mean / +0.002 median, Holm p = 0.19; vs abl_aft_exactified +0.012 / 0.000, Holm p = 0.26. **Not supported on the primary metric.**
- Interval-aware EA: vs reg_exact_xgb +0.030 / +0.019, Holm p = 0.002; vs abl_aft_exactified +0.028 / +0.012, Holm p = 0.002 (external temporal: Holm p = 0.0009 and 8e-5). Decision rule satisfied.
- Caveats that must be reported: (a) exact-only EA is much worse for AFT (-0.146 mean, 8/44 W/L, Holm p = 1e-5), so the interval-aware EA gain may partly reflect AFT predicting toward panel limits where interval agreement is easy; (b) species-cluster bootstrap CIs of the mean EA difference include 0 ([-0.004, 0.057]); (c) LOSO max p = 0.06–0.09.
- Dropping censored records is clearly worse (+0.19 bAcc for AFT, Holm p = 1e-8): the robust finding is "do not discard censored MICs", not "AFT beats exactification".

## RQ3 (portability across breakpoint editions): NOT SUPPORTED
- CLSI 2020 -> 2026: +0.031, Holm p = 0.29 (11 tasks). CLSI -> EUCAST 2026: +0.023, Holm p = 0.10. EUCAST -> CLSI: -0.008, p = 0.87.
- Non-inferiority (margin -0.02) of AFT vs the binary classifier retrained on harmonised labels holds (median lower 97.5% bound 0.0; species CI [-0.002, 0.032]).

## RQ4 (vs all comparators, bAcc)
- Significant only vs multiclass_xgb (+0.027, Holm 0.017), binary_deposited (+0.020, Holm 0.023) and majority. Not vs linear_interval, binary_harmonised, reg_exact_xgb. Numerically below the corrected AMRFinderPlus rule (-0.015, p = 0.49).

## A1 hierarchical features
- aft_hier vs aft_xgb on main set +0.027, Holm p = 1e-4 (feature engineering helps), but vs reg_exact_hier (+0.012, p = 0.18), binary_harmonised_hier (p = 0.16), linear_interval_hier and logistic_hier: n.s.
- Fresh task set (15 tasks): no comparison significant; aft_hier is numerically below binary_harmonised_hier (-0.032).
- Rule column contributes nothing (aft_hier vs abl_aft_hier +0.001).

## Consequence
Section 10 failure clause is NOT triggered (RQ2 met on interval-aware EA), but the v1 headline (censoring-aware boosting improves categorical prediction and portability) is not supported after corrections. The manuscript must be reframed honestly: a corrected, pre-registered benchmark showing (1) censored MICs must be retained, (2) how they are retained (AFT vs exactified at 2x) changes interval-aware MIC agreement but not categorical accuracy, with an exact-vs-interval EA trade-off, (3) a single MIC model is non-inferior to per-edition retrained classifiers and can be re-read under any breakpoint edition, (4) a strong corrected rule baseline is hard to beat. No claim of superiority on bAcc or portability.
