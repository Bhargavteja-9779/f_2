# Fresh scoring of manuscript v7 (A7) against the 20-paper reference set

Scorer: fresh agent, kit only. Inputs read: REVIEW/kit/ (manuscript.md, tables, README), benchmark/rubric_scores.csv, benchmark/reference_set.csv, plus spot-checks of results/a7/statistics_a7.json, results/a4/statistics_a4.json, results/audit_rq1.json and the kit tables. I did not read STATE/, earlier scores, justifications or benchmark reports.

Reference totals used for calibration (sum of the 11 items): B07 48, B12 48, B05 38, B09 40, B15 39, B04 32, B10 36, B13 34, B14 33. Most of the reference set falls between 22 and 34.

| Item | Score | Calibrated against |
|---|---|---|
| novelty | 3 | B05 (3), B13 (3), B15 (3); below B12/B10/B09 (4) and B07 (5) |
| gap | 4 | B09, B12, B15 (4) |
| datasets | 5 | B07, B09, B15 (5); above B05/B13/B12 (4) |
| baselines | 4 | below B12 (5); above B05/B09/B13 (3) |
| ablation | 5 | B07, B12 (5) |
| statistics | 5 | B07, B12, B15 (5) |
| robustness_error | 5 | B07, B12, B15 (5) |
| interpretability | 4 | B05, B09, B12 (4); below B07 (5) |
| reproducibility | 4 | B09, B10, B14 (4); below B12 (5) |
| significance | 3 | B12, B15, B05 (3); below B07, B09, B13 (4) |
| clarity | 3 | B01, B04, B16 (3); below B12 (4, "dense and hard to follow") |
| **Total** | **45 / 55** | |

## Per-item justification

**Novelty: 3.** The question (how to treat censored MICs in genome-to-phenotype models) has been asked before. The manuscript cites Batisti Biffignandi 2024 (encodings of censored MICs in K. pneumoniae), Lipworth 2025 (interval regression of determinant effects in E. coli), Kulkarni 2026 (interval loss for M. tuberculosis) and Shuaibu 2026 (bound substitution vs discard vs interval-censored XGBoost-AFT on K. pneumoniae) (Introduction, paragraph 3). What is new is the scope (multiple species, categorical and EA metrics, held-out laboratories), the decomposition of the discard penalty (Section 3.2, Table 4: size 26%, within-submitter selection 0.155) and the determinant-shift bias quantified against a non-model truth (Section 3.4). The method itself, XGBoost AFT, is off the shelf. The positive novel claims are mostly "not established", and the only supported contrast is a simulation. This is comparable to B05 (a known MALDI-ML approach with better validation, 3) and below B12, whose lineage-aware benchmark reframes the problem (4).

**Gap: 4.** The Introduction states precisely what has not been tested: when the censored likelihood helps practical quantities across species, with censoring separated from size and laboratory, and against a known truth. Breakpoint drift and leakage motivate the design (paragraph 4). This matches B09, B12 and B15 (4). It falls short of 5 because the gap is partly closed by Shuaibu 2026, and the paper had to reframe its gap after the registered hypotheses failed (Section 2.11).

**Datasets: 5.** The study uses 30,444 isolates, 417,895 isolate–drug MICs, 53 tasks, 7 species in 6 genera and 115 submitter groups (Section 2.2, Table 1). It has a locked test of held-out submitter groups, an external set of later submissions (3,126 isolates, 23% USA, 1.8% BioProject overlap), a fresh 16-task confirmation set, and independent subsets (948 and 2,290 isolates). Scale and external structure are comparable to B09 (>70k genomes, 5) and B07/B15 (5), and clearly above B13 and B05 (4). Caveats: everything comes from one archive (NCBI), the data are 78% USA, and the locked test overlaps training in BioProject (64%) and SNP cluster (52%). The authors acknowledge this.

**Baselines: 4.** The comparators are an AMRFinderPlus class rule, binary classifiers trained on deposited, CLSI 2026, CLSI 2020 and EUCAST 2026 labels, a multiclass MIC model, censored-as-exact regression, linear interval regression (Lipworth-style), L2 logistic regression and a majority/constant predictor (Section 2.7, Table 5). That is broader than B05, B09 and B13 (3). It is not a 5 because the rule is an in-house, test-informed mapping (revised after test results were seen, Section 2.11), and no published external tool (ResFinder phenotype tables, the PATRIC/Nguyen MIC models or the Shuaibu pipeline) is run head to head. B12 (5) included a database-proximity baseline that directly tested its claim.

**Ablation: 5.** The discard, collapse (two variants), size-matched, size+class-matched, submitter-matched and within-submitter class-matched controls (E2/S3) are all reported, along with σ sensitivity (E5), hierarchical versus allele features, removal of the rule indicator (Table 5, +0.001), genes-only features, controlled re-censoring at 3×3 settings (E1), shared versus own-tuned configurations (S4/W2) and nested tuning. This is as thorough as B07 and B12 (5).

**Statistics: 5.** The genus is the unit of inference, with t-intervals over six genus means. Holm correction runs over a fixed, prespecified family of eight contrasts. A "supported" verdict requires both Holm p < 0.05 and an interval excluding zero (Section 2.10). Sign-flip, wild cluster bootstrap and lab-clustered two-stage bootstrap are reported as sensitivity analyses, together with non-inferiority and equivalence margins, and test-set accesses are logged. This is at the level of B12, B07 and B15 (5). The design is honest but has very low power with six genera, and the paper says so.

**Robustness / error analysis: 5.** The paper removes genotype–antibiogram twins (E7), restricts to multi-submitter species, and evaluates independent subsets (institution, BioProject and SNP cluster), novel genotypes, broth microdilution only and human only (S7). It also uses misspecified residuals (T1), re-censored real exact MICs (T2), a non-model-truth simulation (W3), errors by distance from the breakpoint (Figure 7A), per-submitter spread (Table S7) and a natural experiment with breakpoint editions (A5). This matches B12, B07 and B15 (5).

**Interpretability: 4.** The mechanism of the discard penalty is analysed (category imbalance, Section 3.2, W1). So are the location of the synthetic gain (breakpoint-straddling readings, S2), determinant MIC shifts (Section 3.4), SHAP shares showing lineage and co-resistance features (Section 3.8, Figure 7C), and VMEs without any catalogue determinant (47%). There is no biological or experimental validation, the straddling mechanism is not confirmed on real censoring (A5-H1 untestable), and interval shift estimates beyond the panel (up to 18.7 dilutions) are not interpretable as point values. This is comparable to B05, B09 and B12 (4) and below B07 (5).

**Reproducibility: 4.** The paper reports a frozen dataset with SHA-256, deterministic seeds (20261130, 0–9), configuration hashes, per-seed results, Makefile/run_all.py and an automatic test-access log. All the headline numbers I spot-checked trace to committed JSON. However, the Data Availability Statement still has "[REPOSITORY URL]" and "[Zenodo DOI]" placeholders, the Generative AI statement admits that no human verification has yet taken place, and the 2026-11-29 NCBI snapshot cannot be re-queried identically. B12 (5) had a live GitHub link. B09, B10 and B14 (4) had code links but less provenance. On the manuscript as submitted this is a 4.

**Significance: 3.** The practical messages are modest: keep censored records, which is largely expected (Hammel 2003 is cited); read collapsed determinant effects as lower bounds, supported only in simulation and not reproduced on re-censored real MICs; and report both EA forms. The headline discard effect is not established after correction (Holm p 0.087 and 0.125). No learner beats the rule, and no deployable improvement results. The value is mostly as a careful negative or cautionary benchmark, which is the same kind of value as B12 (3) and B15 (3).

**Clarity: 3.** The abstract and section headings are informative and the claims are carefully hedged. But the text is overloaded with procedural history: amendments A1–A7, experiments E1–E9, S1–S8, T1–T2, W-labels, deviations D1–D14, and a 2,838-access breakdown in Section 2.11. Section order does not follow amendment order (A6 before A7 before A5 in Section 2.12). Within one paragraph the paper switches between species-cluster bootstrap, genus-level t, Wilcoxon and sign-flip results. Reported effects mix aggregation levels: Table 3 says 0.187 for discard while the text says 0.170. Figure legends (Figures 3–6) still describe species-cluster or two-stage bootstraps that the Methods call anti-conservative. B12 received 4 while being criticised for density, and this manuscript is denser, so 3.

## Number spot-checks (manuscript vs result files)

These **matched** exactly:

- **Audit** (results/audit_rq1.json): 417,895 records; 30,444 isolates; 58.0% censored (39.0% left, 18.9% right); 254,803 compared calls; 2.8% disagreement, CI 2.7–2.8%; 1.9% crossing the S boundary; median 5 and maximum 11 lower limits.
- **The eight Holm contrasts** (results/a7/statistics_a7.json, key F):
  - F1: 0.170 [0.056, 0.285], Holm 0.087
  - F2: 0.153 [0.035, 0.272], Holm 0.125
  - F3: −0.002 [−0.030, 0.026]
  - F4: +0.020 [−0.004, 0.045], Holm 0.346
  - F5: +0.015 [−0.008, 0.038]
  - F6: −0.083 [−0.228, 0.061]
  - F7: 1.46 [0.88, 2.03], Holm 0.010
  - F8: −0.243 [−0.446, −0.040], Holm 0.138
- **W3 simulation**, rc≥0.5, 208 families: collapse bias −2.44 [−3.25, −1.64]; interval +0.10 [−0.54, 0.75]; exact-only −3.40; MAE 1.10 / 2.69 / 3.48.
- **W1 discard direction**: 24 / 8 / 21 tasks carrying 50% / 26% / 25% of the penalty; Spearman 0.42 / 0.19.
- **W2_sym** (training CV): all − exact-only 0.154 [0.071, 0.236]; exact EA −0.130 [−0.222, −0.039]; interval − collapse exact EA −0.139 [−0.223, −0.054].
- **Lab-clustered bootstrap**: F1 0.081–0.243; F3 −0.025 to 0.033; F4 0.001 to 0.047.
- **Independent subsets**: 948 and 2,290 isolates; 66% of locked-test isolates from a training institution; AFT − rule on the independent locked subset −0.046 [−0.080, −0.011], median −0.020; external −0.036 [−0.102, 0.029]; discard on the independent subset 0.152 [0.033, 0.270].
- **S3 decomposition**: total 0.209; size 0.055 (26%); submitter composition −0.001 [−0.011, 0.011]; within-submitter 0.155 [0.109, 0.197]; after class matching 0.094.
- **A5 under the corrected truth**: H2 +0.002, 90% CI −0.006 to 0.007, 22 tasks / 3 species; H3 ρ = 0.27 [−0.24, 0.75].
- **Table 5 RQ4 values**: multiclass +0.027, Holm 0.017; deposited labels +0.020, Holm 0.023; rule −0.015, 22/30, Holm 0.487.
- **USA share**: 78% overall; 86% training vs 23% external.

These are **inconsistencies, or numbers whose aggregation does not match the sentence they appear in**:

1. **Section 3.8 mixes analyses from different amendments in one sentence.** "Corrected truth, genus level: 0.152, CI 0.033 to 0.270" for independent isolates comes from A7. The next two figures, "0.179" for novel genotypes and "0.174" for broth microdilution only, are A4 S7 species-cluster task means under the pre-A7 truth (results/a4/statistics_a4.json S7: locked_test novel_genotype 0.179, bmd_only 0.174, 43 tasks). The A7 genus-level value for broth microdilution only is 0.211, CI −0.008 to 0.430, so its interval includes zero, and this is not reported. The interval − collapse values "+0.022, +0.015, +0.011" are also A4 S7 numbers. There, "independent" was a 47-task subset defined by the earlier alias rule, not the A7 948-isolate subset. These are not wrong numbers, but the sentence implies one consistent analysis.
2. **Section 3.2 and the Abstract give 0.170** (A7 genus mean) while Table 3 gives 0.187 (species-cluster task mean, pre-A7) for the same discard contrast. Both are correct for their aggregation, but a reader comparing text with table sees two values for one effect.
3. **Figure legends for Figures 3–6** describe species-cluster or two-stage bootstrap intervals and Wilcoxon Holm p-values. The Methods (Section 2.10) declare those anti-conservative and secondary. The figures therefore do not display the primary inference.

I found no outright numerical error in the claims I checked.

## Redundancy check against same-task references

No reference paper (B01–B20) addresses handling of censored MICs or interval-censored modelling. The closest in spirit is B12: a rigorous, honest-negative, lineage-aware benchmark, but on a different task (IncC plasmid host range). B07 uses MIC distributions for population entropy, not censoring in prediction. B01, B02, B03, B13, B14 and B20 are binary AMR predictors without censoring treatment. Nothing in the reference set makes the main contribution redundant.

The real redundancy risk lies outside the reference set. Shuaibu (2026, Zenodo, non-peer-reviewed) compares the same censoring treatments with the same XGBoost-AFT learner on K. pneumoniae genomes. Lipworth (2025) already uses interval regression for determinant effects. The manuscript separates itself through multiple species, categorical and EA endpoints, the discard decomposition and the non-model-truth simulation. That distinction is real but incremental, which is why novelty is scored 3.
