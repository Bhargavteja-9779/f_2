# Review R25 (data and generalisation)

In progress. Preliminary finding (verified): the E2 "size explains 74%" decomposition is inverted. From results/a3/e2_task_level.csv (52 tasks): all − exact-only = 0.209; all − size-matched = 0.055 (pure size effect, same composition); size-matched − exact-only = 0.154 (composition effect, same n). Size therefore explains 0.055/0.209 = 26%, composition 74%. scripts/a3_statistics.py line 87 computes share_size = 1 − (all−size)/(all−exact), contradicting its own comment on line 81.
