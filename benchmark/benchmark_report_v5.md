# Benchmark report v5 (manuscript-v4 (A4))
Generated 2026-12-03T06:03:10+00:00 by scripts/benchmark_compare.py. Reference set: 20 Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: fresh agent, kit only.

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

## Condition 3 and diagnosis (author, 2026-12-03)
- Condition 3: no reference paper addresses censored-MIC handling on public genome–MIC data; Toussaint et al. 2026 (Bayesian ordered-interval GWAS) and CRyPTIC 2022/2024 (M. tuberculosis censored-effect GWAS) use censored likelihoods for effect estimation but do not quantify the bias of collapse/discard on heterogeneous multi-laboratory data against a known truth, nor separate size, laboratory and selection effects; not redundant (cited in Discussion).
- Total 42 (v4 37, +5): real improvement, stall_counter reset. Gate fails only on novelty (3 < q75 3.25) and novelty+2 items at q75 (clarity 3 < 4 also below q75).
- Scorer's novelty reasoning: method is known; contribution is measurement of when it matters; key analyses added post hoc. Candidate upgrades for novelty iteration 4 (E.6.5): (1) a prospective, pre-registered confirmation of the A4 mechanism on data not yet seen (e.g. NCBI antibiograms deposited after the freeze date, or a different public source such as PATRIC/BV-BRC MICs) — would convert post hoc findings into confirmed ones; (2) a practical tool: a censoring-aware determinant-effect table (per family MIC shifts with interval likelihood, bias-corrected) released as a resource; (3) breakpoint-revision scenario: re-censoring at real historical panel limits vs revised breakpoints (where indeterminate readings occur in practice); (4) clarity: move amendment history to Supplement, shorten Results to 5 subsections.
