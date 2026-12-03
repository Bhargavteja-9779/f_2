# Amendment A6 decision (from results/a6/statistics_a6.json, 2026-12-03; TRAIN only)

Families with >= 50% of carriers right-censored; unit = task; species-cluster bootstrap + species sign-flip.
- T1 logistic residuals (43 tasks, 6 species): |collapse err| - |interval err| = +1.34 [+0.98, +1.76], sp p 0.031 -> interval more accurate (SUPPORTED). Interval bias +0.24 [+0.11, +0.43]; collapse bias -1.78.
- T1 t3 residuals (43 tasks, 6 species): +0.91 [+0.58, +1.12], sp p 0.031 -> SUPPORTED. Interval bias +0.61 [+0.17, +1.22]; collapse -1.69.
- T2 real exact MICs re-censored (22-26 tasks, 6 species): right25 +0.14 [-0.48, +0.76]; right40 +0.02; both25 +0.42 [-0.31, +0.96] -> INCONCLUSIVE in all scenarios. Both estimators biased low (interval -0.63 to -0.79, collapse -1.41 to -1.70); reproduces reviewer R26's -0.78.

Decision (as registered): the claim "interval likelihood unbiased" is withdrawn. New wording: collapse understates shifts by ~2 dilutions in every simulation; the interval likelihood is more accurate in simulations but biased under misspecification, and its advantage is not shown on re-censored real MICs. Applied to Abstract, 3.4, Discussion, Conclusion.
