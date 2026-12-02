# Benchmark report v4 (manuscript-v3 (A3))
Generated 2026-12-02T09:32:54+00:00 by scripts/benchmark_compare.py. Reference set: 20 Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: fresh agent, kit manuscript+figures+tables+supplement+README only.

| item             |   ours |   ref_median |   ref_q75 |   ref_max | ge_median   | ge_q75   |
|:-----------------|-------:|-------------:|----------:|----------:|:------------|:---------|
| novelty          |      3 |          3   |      3.25 |         5 | True        | False    |
| gap              |      3 |          3   |      3    |         5 | True        | True     |
| datasets         |      3 |          3   |      4    |         5 | True        | False    |
| baselines        |      3 |          2   |      3    |         5 | True        | True     |
| ablation         |      4 |          2.5 |      3    |         5 | True        | True     |
| statistics       |      4 |          3   |      3    |         5 | True        | True     |
| robustness_error |      4 |          3   |      3    |         5 | True        | True     |
| interpretability |      3 |          3.5 |      4    |         5 | False       | False    |
| reproducibility  |      4 |          2   |      4    |         5 | True        | True     |
| significance     |      3 |          3   |      3    |         4 | True        | True     |
| clarity          |      3 |          3   |      4    |         4 | True        | False    |

Total: ours 37 vs reference median 31.0 (max 48); ours exceeds 80% of reference papers.

- Condition 1 (every item ≥ reference median): FAIL
- Condition 2 (novelty ≥ 75th percentile AND ≥2 other items ≥ 75th percentile): FAIL
- Condition 3 (no reference paper with the same task makes the contribution redundant): assessed manually below.

**Automatic verdict: FAIL** (conditions 1–2).

## Diagnosis (author, after the fresh scoring)
- Total rose from 36 (v3) to 37; interpretability 2 -> 3 (A3/E9 determinant shifts) but still below the reference median 3.5; novelty 3 below q75 3.25; clarity fell 4 -> 3 (number- and history-dense text, Figure 1 text overflow, placeholders).
- Condition 3: no reference paper addresses censored-MIC handling across laboratories; not redundant.
- Next iteration (E.6.5 iteration 3) candidates: interpretability -> compare E9 determinant shifts with published expected effects / EUCAST expected-phenotype tables and show which determinants are under-estimated by collapse (mechanism-level table + figure); clarity -> shorten Methods history into a Supplementary section, simplify Results; novelty -> a recommendation-grade re-censoring simulation over real panel layouts (panel limits from observed laboratories rather than quantiles), addressing reviewer design concerns. Decide after cycle-2 reviews.
