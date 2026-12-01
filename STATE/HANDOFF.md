# HANDOFF
## Done
- Phases 0-6 done (journal Frontiers in Microbiology; data frozen; prereg-v1; v1 release + A1 runs; manuscript v1; DOCX).
- Session 2: review rounds R00-R13 done by independent subagents (REVIEW/review_R*.md); 174 issues in REVIEW/issues.csv (12 FATAL).
- Amendment A2 (experiments/PREREGISTRATION.md) written BEFORE any v2 evaluation: data QC (data/QC_V2.md, mic_long_v2.parquet), comparator '>x'->2x fix, EUCAST I/site fixes, intrinsic genes excluded from rule, deterministic tuning seed, abl_aft_hier without rule column, new controls linear_interval_hier and logistic_hier. tests/test_a2_fixes.py.
## Running
- A2 corrected release run -> results/runs_v2 (resumable). If the session dies rerun exactly:
  `python3 run_all.py --mode full --release --reason "A2 corrected re-analysis" --workers 4 --methods <A2 list>` then the same with `--taskset fresh`.
## Next three actions
1. Finish runs_v2 (main + fresh); summarise to results/raw_results_v2.csv.
2. scripts/statistics_v2.py (prereg Holm families, mean+median, sign test, species bootstrap, LOSO, exact EA, standard VME/ME, human subgroup).
3. Rewrite manuscript to v2 results (honest claims; title/abstract), fix desk items (R00), rebuild DOCX; responses; verifier closes issues.
## Known problems
- git push 403: GitHub account not linked for this session; commits are local on claude/continue-reviews (bundle sent to user).
## HUMAN BLOCKERS
- Push access (link GitHub to Claude) to sync commits.
