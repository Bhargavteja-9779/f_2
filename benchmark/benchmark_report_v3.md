# Benchmark report v3 (manuscript-v2 (A2 corrected))
Generated 2026-12-02T03:51:29+00:00 by scripts/benchmark_compare.py. Reference set: 20 Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: fresh agent, manuscript+figures+tables+README only (scores delivered; agent stopped before finishing its written justification).

| item             |   ours |   ref_median |   ref_q75 |   ref_max | ge_median   | ge_q75   |
|:-----------------|-------:|-------------:|----------:|----------:|:------------|:---------|
| novelty          |      3 |          3   |      3.25 |         5 | True        | False    |
| gap              |      3 |          3   |      3    |         5 | True        | True     |
| datasets         |      3 |          3   |      4    |         5 | True        | False    |
| baselines        |      3 |          2   |      3    |         5 | True        | True     |
| ablation         |      3 |          2.5 |      3    |         5 | True        | True     |
| statistics       |      4 |          3   |      3    |         5 | True        | True     |
| robustness_error |      4 |          3   |      3    |         5 | True        | True     |
| interpretability |      2 |          3.5 |      4    |         5 | False       | False    |
| reproducibility  |      4 |          2   |      4    |         5 | True        | True     |
| significance     |      3 |          3   |      3    |         4 | True        | True     |
| clarity          |      4 |          3   |      4    |         4 | True        | True     |

Total: ours 36 vs reference median 31.0 (max 48); ours exceeds 70% of reference papers.

- Condition 1 (every item ≥ reference median): FAIL
- Condition 2 (novelty ≥ 75th percentile AND ≥2 other items ≥ 75th percentile): FAIL
- Condition 3 (no reference paper with the same task makes the contribution redundant): assessed manually below.

**Automatic verdict: FAIL** (conditions 1–2).
