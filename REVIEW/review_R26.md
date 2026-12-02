# Review R26 (competing researcher: tuning, metric choice, comparator coding, baselines)
Status: IN PROGRESS. Sections will be filled as checks complete.

## Early finding (verified)
R26-1: The E2 "share of discard penalty explained by size" (74%) is computed as (size_matched - exact_only)/(all - exact_only) in scripts/a3_statistics.py line 87, which is the composition effect at fixed n, not the size effect. Size effect = all - size_matched = 0.055 (26%). Recomputed from results/a3/e2_task_level.csv: all-exact 0.209, all-size 0.055, size-exact 0.154. Headline claim is inverted.
