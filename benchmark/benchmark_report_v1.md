# Benchmark report v1 (planned)
Generated 2026-11-30T04:55:04+00:00 by scripts/benchmark_compare.py. Reference set: 20 Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: author (harsh self-score; fresh-agent scoring scheduled after experiments-v1).

| item             |   ours |   ref_median |   ref_q75 |   ref_max | ge_median   | ge_q75   |
|:-----------------|-------:|-------------:|----------:|----------:|:------------|:---------|
| novelty          |      4 |          3   |      3.25 |         5 | True        | True     |
| gap              |      4 |          3   |      3    |         5 | True        | True     |
| datasets         |      5 |          3   |      4    |         5 | True        | True     |
| baselines        |      4 |          2   |      3    |         5 | True        | True     |
| ablation         |      4 |          2.5 |      3    |         5 | True        | True     |
| statistics       |      4 |          3   |      3    |         5 | True        | True     |
| robustness_error |      4 |          3   |      3    |         5 | True        | True     |
| interpretability |      4 |          3.5 |      4    |         5 | True        | True     |
| reproducibility  |      5 |          2   |      4    |         5 | True        | True     |
| significance     |      4 |          3   |      3    |         4 | True        | True     |
| clarity          |      3 |          3   |      4    |         4 | True        | False    |

Total: ours 45 vs reference median 31.0 (max 48); ours exceeds 90% of reference papers.

- Condition 1 (every item ≥ reference median): PASS
- Condition 2 (novelty ≥ 75th percentile AND ≥2 other items ≥ 75th percentile): PASS
- Condition 3 (no reference paper with the same task makes the contribution redundant): assessed manually below.

**Automatic verdict: PASS** (conditions 1–2).

## Condition 3 — redundancy check (manual)
Closest reference papers: B01 (WGS ML for E. coli binary resistance; single dataset, no censoring), B12 (lineage-aware ML evaluation for IncC plasmid occurrence; different task), B07 (population-level MIC-distribution entropy; no isolate-level prediction), B13 (ESBL confirmation from routine AST MICs; phenotype-only features). None predicts MIC from genotype with censored likelihood or evaluates portability across laboratories and breakpoint editions. **Condition 3: PASS.**

## Verdict on the planned study (gate a)
PASS, conditional on delivering the planned interpretability analysis (score 4 assumed; the reference median is 3.5) and on the empirical gain of the censored model being real. Re-scored by a fresh agent after `experiments-v1`.
