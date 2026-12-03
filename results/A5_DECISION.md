# Amendment A5 decision (generated from results/a5/statistics_a5.json, 2026-12-03)

Design: 53 main tasks x 5 submitter-grouped inner folds (TRAIN only, no test access); interval likelihood vs collapse with the tuned aft_xgb configuration; validation bAcc scored under every CLSI/EUCAST edition 2011-2026 with a breakpoint. 127 cells (task, standard, breakpoint pair); 99 task-standard pairs.

Registered (confirmatory):
- A5-H1 (straddling cells, indeterminate share >= 5%): NOT TESTABLE. 9 of 127 cells straddle, all 9 excluded by the registered rule (>= 10 records of each class in every fold): with submitter-grouped folds, at least one fold held fewer than 10 records of one class.
- A5-H2 (cells with share < 1%): EQUIVALENT. 22 tasks, 3 species; mean +0.002, 90% species-cluster CI -0.006 to +0.007 (margin +-0.02).
- A5-H3 (Spearman share vs difference, 48 included cells): NOT SUPPORTED. rho 0.25, 95% species-cluster CI -0.16 to 0.72.
- Only 48 of 127 cells met the inclusion rule; inference therefore rests on 3 species.

Exploratory (Deviation D14, >= 3 of 5 folds eligible; decided after seeing cell counts, not differences):
- H1: 3 tasks, all Escherichia coli (amikacin CLSI, ciprofloxacin CLSI, trimethoprim-sulfamethoxazole EUCAST); gains +0.007, +0.018, +0.236 (mean +0.087); no species-level replication possible -> not supported.
- H2: not shown equivalent (90% CI -0.000 to +0.025); H3: rho 0.33 (CI 0.07 to 0.75).

Descriptive: 9 of 99 task-standard pairs (9%) have at least one 2011-2026 edition leaving >= 5% of training records indeterminate; breakpoints were revised within 2011-2026 in 27% of pairs.

Decision: The real-edition natural experiment does not confirm the A4 straddling mechanism on real censoring. It confirms the null side (no difference when readings are determinate) and shows that straddling configurations are uncommon in these public data and, where they occur, leave too few categorised validation records per laboratory fold for a registered test. The mechanism remains supported only by synthetic re-censoring (A4/S2). Manuscript must state this; no claim of real-data confirmation.
