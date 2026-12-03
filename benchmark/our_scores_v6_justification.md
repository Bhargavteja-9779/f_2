# Fresh scoring of manuscript-v5 (A5): kit only

Scorer: fresh agent, read only REVIEW/kit plus result files and code listing for verification. Calibrated against benchmark/rubric_scores.csv (B01–B20). The closest reference articles are B12 (lineage-aware IncC benchmark, 4/4/4/5/5/5/5/4/5/3/4) and B07 (MIC-entropy, 5/5/5/3/5/5/5/5/2/4/4).

Spot checks against result files: discard penalty, median bAcc 0.655 and rule mean bAcc 0.889 (results/statistics_v2.json, method_summary/main_locked_test); independent-subset size 3,334 (results/a4/rescore_subsets.json); S2 determinate-cell equivalence −0.001 [−0.014, +0.006] and S1 simulation errors (interval +0.008, collapse −1.69, exact-only −2.32; results/a4/statistics_a4.json); A5 outcome (results/A5_DECISION.md); Table 4 rows match. Minor mismatch: rescore_subsets.json reports n_locked = 7,926 against 7,924 in Section 2.5.

**1 Novelty: 3.** The contribution is findings, not method: XGBoost AFT (Barnwal et al., 2022) and linear interval regression (Lipworth et al., 2025) are existing tools, and the paper itself credits Hammel et al. (2003) with showing that excluding censored MICs biases analyses, and Shuaibu (2026) with comparing the same censoring treatments on K. pneumoniae. New pieces are the size/submitter/within-submitter decomposition of the discard penalty (Section 3.2, Table 4 E2/S3), the breakpoint-straddling account from controlled re-censoring (Section 3.3, Figure 3A) and the known-truth simulation of determinant-shift bias (Section 3.4, S1). That is more than B01/B02/B16 (2) but below B12 (4), which gave a sharper new evaluation design with a clear headline result. Section 2.11 also says the title analyses were added after RQ2 (bAcc) and RQ3 failed, partly to raise a novelty benchmark score. That makes the contribution read as retrofitted.

**2 Gap: 3.** The Introduction (paragraph 3) states the gap precisely: when a censored likelihood helps categories, exact MICs and determinant effects, across species, with censoring separated from size and laboratory, and against a known truth. It also cites the closest prior work honestly. But the gap was framed after the registered hypotheses had not been supported (Section 2.11, Conclusion), and its practical stakes are not argued. Nobody is shown to be currently discarding censored MICs in genome-to-MIC prediction, so the "keep censored records" message answers a weakly motivated question. Typical journal level (B01, B03, B16 = 3), not B12's level.

**3 Datasets: 4.** The analysis uses 30,444 isolates, 417,895 MICs, 115 submitter groups, 53 tasks in 7 species, plus 16 fresh tasks (Table 1, Sections 2.2 and 2.5). It has a locked held-out-submitter test, a post-2025 external set and submitter/BioProject/SNP-independent subsets (3,334 locked and 3,135 external isolates; Section 3.5). All data come from one archive (NCBI). The locked test overlaps training heavily: 64% share a BioProject and 52% a SNP cluster (Section 2.5). Several species have one dominant test submitter, and Enterobacter contributed nothing. There is no independent cohort from another resource (BV-BRC/PATRIC, CRyPTIC, a clinical laboratory). That puts it at B12/B13 (4), below B07/B09/B15 (5).

**4 Baselines: 4.** All methods got equal tuning budgets, and search spaces are given in Table S1. Comparators are: AFT, AFT on collapsed values, censored-dropped AFT, censored-as-exact XGBoost regression, multiclass MIC, L2 linear interval regression, binary classifiers on deposited, CLSI 2026, CLSI 2020 and EUCAST 2026 labels, edition-tuned classifiers (E6), logistic regression, a corrected AMRFinderPlus rule and a constant/majority predictor (E3) (Table 5, Section 2.7). All are released in code. Missing are the strongest published genome-to-MIC/AST baselines: k-mer or pangenome MIC models (Nguyen et al. 2018/2019 style), ResFinder/PointFinder, and Shuaibu's (2026) pipeline as released. The rule was also revised after test results were seen (Section 2.11). Strong but not B12-complete, so 4.

**5 Ablation: 5.** The ablations cover:
- censoring treatment (interval, collapse with two codings, drop, size-matched, size+class-matched, size+submitter-matched, size+submitter+class-matched; Table 4, E1/E2/S3)
- censoring side and fraction (9 scenarios, Figure 3A)
- the AFT scale σ (E5)
- shared versus separately tuned configurations (S4)
- feature representation (allele versus hierarchical for every learner, Figure 5A)
- rule indicator removal (+0.001)
- rule coding (S6)
- operating point (E4)
- edition tuning (E6)

This matches B07/B12 (5). The losses are minor: the registered learning curve is not reported (D5) and the matched-ME VME comparison was not run (D11).

**6 Statistics: 4.** Inference is careful. Ten seeds are averaged, and the paired per-task differences carry a two-stage species-then-task bootstrap (10,000 resamples), equivalence bounds, Holm-corrected registered families and species-level sign-flip tests (Sections 2.8 and 2.10). Each analysis has a registered protocol with amendments and deviations. Weaknesses:
- There are only 7 species, so the sign-flip floor is about 0.016. Key mechanistic claims sit at species-level p 0.062 (S2 straddling, S4), and the external discard penalty is "supported at task level only" (statistics_a4.json S7).
- Multiplicity across five amendments, dozens of contrasts and test subsets is not controlled globally.
- The test sets were accessed 2,730 times, and re-scoring before A4 was unlogged.

That is below B12/B15/B07 (5).

**7 Robustness and error analysis: 5.** The paper is extensive here:
- genotype–antibiogram twins removed (13%)
- multi-submitter species only
- fully independent isolates
- novel genotypes
- human host only
- broth microdilution only (Section 3.8, Table 4 E7, S7)
- per-submitter spread (median range 0.11, max 0.52; Table S7)
- errors by distance to the breakpoint (72% within ±1 dilution; Figure 7A)
- VME in isolates without catalogued determinants (47%)
- acceptance-limit counts (5/53 tasks)
- a lineage-thinned refit for determinant shifts

The learner-versus-rule reversal on independent isolates (−0.056) is reported openly. This equals B12/B07/B15.

**8 Interpretability / mechanistic insight: 4.** The paper gives a mechanistic account of why the likelihood helps: censored readings that straddle the breakpoint, plus "> x → 2x" mislabelling (Section 3.3, Figure 3A). It also explains why exact EA falls (one-sided constraints, σ). The discard penalty is decomposed into within-laboratory selection of beyond-panel isolates, and simulation-checked determinant-shift bias adds insight (Figure 3C). SHAP shows reliance on non-drug-relevant determinants: 42% median drug-relevant share without the rule indicator (Section 3.8). But the central mechanism was not confirmed on real breakpoint editions (A5: no eligible straddling cells; 3 E. coli cells only; Section 3.3). Real-data interval shifts reach 18.7 dilutions and are explicitly not interpretable as point values. So 4, not 5.

**9 Reproducibility: 4.** The repository is complete: run_all.py, Makefile, src/, scripts/, a frozen SHA-256-checksummed dataset, split files, per-seed results, a test-access log, deterministic seeds and a registered protocol. Numbers are inserted by script, and spot checks matched the result files. However, the manuscript's Data Availability still reads "[REPOSITORY URL]" and "[Zenodo DOI]". A reader of the submitted paper has no public link, unlike B09, B10, B12 and B14, which give GitHub URLs. Some intermediate analyses (pre-A4 re-scoring) were not logged. Score 4; it becomes 5 once a public URL and DOI exist.

**10 Significance: 3.** The practical messages are:
- Keep censored records. This is largely expected, though well quantified (−0.187 bAcc).
- The interval likelihood barely matters for susceptibility calls on real public data (+0.019, CI includes 0; the median task has 0.1% indeterminate records).
- No model beats the training mode on exact MICs.
- No learner beats a test-informed rule.
- Use interval models for determinant effect sizes (about 2 dilutions of bias).

These are useful cautions for the field, but they do not deliver a better predictor or a clinically actionable change, and RQ3 and A1 were not supported. That matches most references (3), below B07/B09/B13/B14 (4).

**11 Clarity and figure quality: 3.** The figures are clean and informative (Figures 3 and 4 have clear CI forest plots). The text is hard to read:
- The abstract is 369 words (Frontiers limit 350) and dense.
- The Methods and Results are saturated with amendment and deviation codes (A1–A5, D1–D14, E1–E9, S1–S8) and access counts.
- Most Results paragraphs pack 5–10 contrasts with CIs.
- The back matter is stale: the Supplementary Material paragraph lists "deviations D1–D13 and amendments A1, A2, A3 and A4", while the text and supplement contain D14 and A5.
- Author Contributions, Funding, the repository URL and the Generative-AI verification sentence are placeholders.
- The kit README still says "manuscript v3".

This is comparable to B12's "dense multi-analysis presentation" but with more housekeeping defects, so 3.
