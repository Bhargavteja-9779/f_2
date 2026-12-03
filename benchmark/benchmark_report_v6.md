# Benchmark report v6 (manuscript-v5 (A5))
Generated 2026-12-03T06:40:04+00:00 by scripts/benchmark_compare.py. Reference set: 20 Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: fresh agent, kit only.

| item             |   ours |   ref_median |   ref_q75 |   ref_max | ge_median   | ge_q75   |
|:-----------------|-------:|-------------:|----------:|----------:|:------------|:---------|
| novelty          |      3 |          3   |      3.25 |         5 | True        | False    |
| gap              |      3 |          3   |      3    |         5 | True        | True     |
| datasets         |      4 |          3   |      4    |         5 | True        | True     |
| baselines        |      4 |          2   |      3    |         5 | True        | True     |
| ablation         |      5 |          2.5 |      3    |         5 | True        | True     |
| statistics       |      4 |          3   |      3    |         5 | True        | True     |
| robustness_error |      5 |          3   |      3    |         5 | True        | True     |
| interpretability |      4 |          3.5 |      4    |         5 | True        | True     |
| reproducibility  |      4 |          2   |      4    |         5 | True        | True     |
| significance     |      3 |          3   |      3    |         4 | True        | True     |
| clarity          |      3 |          3   |      4    |         4 | True        | False    |

Total: ours 42 vs reference median 31.0 (max 48); ours exceeds 90% of reference papers.

- Condition 1 (every item ≥ reference median): PASS
- Condition 2 (novelty ≥ 75th percentile AND ≥2 other items ≥ 75th percentile): FAIL
- Condition 3 (no reference paper with the same task makes the contribution redundant): assessed manually below.

**Automatic verdict: FAIL** (conditions 1–2).
