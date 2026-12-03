# Review R25 — Data and generalisation reviewer

Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy), kit v3.

Materials used: REVIEW/kit/manuscript.md, kit tables 1–7 and S1–S8, REVIEW/real_reviewer_patterns.md, data/frozen/mic_long_v2.parquet, data/splits/*.csv, data/derived/pd_genotypes.csv.gz, config/submitter_map.yaml, src/bpdrift/*.py, scripts/a3_traincv.py, scripts/extra_analyses.py, results/*.csv|json, results/a3/*, and stored per-record test predictions in results/runs_v2/*/seed_*/predictions.parquet (re-scored only; no model was refitted and no release evaluation was run). Re-analysis scripts are in my scratchpad (load.py, a1–a5.py); every number below that is not quoted from the manuscript was produced by them or by the one-line commands given.

## Summary of claims

1. Public NCBI genome–MIC data are mostly censored (58% of 417,895 records) and deposited categories partly disagree with current breakpoints (2.8%).
2. Discarding censored training records costs 0.187 bAcc on held-out submitters (0.178 on later submissions); a size-matched control attributes 74% of that to sample size and 0.055 to the censored labels ("selective removal of high MICs").
3. An interval-censored likelihood (XGBoost AFT) does not change bAcc relative to collapsing censored values (+0.019, CI −0.002 to +0.043); in controlled re-censoring it helps bAcc under right/two-sided censoring but hurts exact-MIC agreement; on exact test MICs no MIC model reliably beats the training mode.
4. Collapsing censored MICs biases estimated determinant MIC shifts towards zero by about 2.8 dilutions (3.6 where most carriers are right-censored).
5. A corrected AMRFinderPlus class rule matches every learner on bAcc; MIC re-interpretation under new breakpoints does not beat per-edition classifiers; hierarchical features are unconfirmed.
6. These hold "across laboratories" (held-out submitter groups) and on later submissions, and are robust to leakage (twins, SNP clusters, multi-submitter species).

## Overall assessment

This is an unusually transparent, heavily amended re-analysis, and several central bAcc conclusions survived my attempts to break them: re-scoring the stored predictions on test isolates whose exact genotype never occurs in training (34% of locked-test records) leaves the discard penalty (+0.190, CI +0.106 to +0.252), the AFT-vs-collapse null (+0.026) and the rule parity (−0.019) essentially unchanged, and so does removing submitter aliases (see R25-1). I therefore do not think the bAcc results are leakage artefacts.

However, the data reviewer's job is to ask whether the data and the derived quantities mean what the text says, and here I found problems the previous rounds did not raise:

- The "held-out submitter / laboratory" design is weaker than reported, not only because of shared BioProjects (disclosed) but because the submitter normalisation (8 regex rules) leaves the same organisations under different names on both sides of the split: 39.6% of locked-test isolates (67% of Salmonella, 48% of C. coli, 23% of K. pneumoniae) are from groups that are the same institution as a training group (R25-1). The E7 "multi-submitter species" check keeps exactly these species.
- The determinant-shift "bias" (claim 4, in the abstract and conclusion) is benchmarked against interval-likelihood estimates that are unidentified under heavy right-censoring: 31 of 155 interval shifts exceed 8 log2 dilutions (max 18.7, a ~400,000-fold MIC shift for tet(B)), and the dose–response with right-censoring is carried entirely by the ≥75% bucket (R25-2). There is no ground truth anywhere in the paper for the bias claim.
- The controlled re-censoring experiment (claim 3, Figure 3A) censors at a single global limit per fold, whereas the paper's own motivation is lab-specific panel limits (median 5 lower limits per task). The experiment does not reproduce the mechanism it is used to explain (R25-6).
- The prespecified human-source subgroup is mislabelled: 36% of locked-test "human" isolates are dogs/cats (urine/wound samples) (R25-3).
- Large, unmodelled phenotyping-platform and AMRFinderPlus-database shifts between train and test (R25-4, R25-8), a recommendation that is contradicted by the paper's own exact-MIC endpoint (R25-5), and degenerate test strata included in task means (R25-9).

The conclusions that remain solid are narrower than the abstract: keeping censored records helps categorical calls; the interval likelihood neither helps nor hurts bAcc on these data; a corrected rule is a hard baseline. The determinant-effect claim, the "across laboratories" framing, and the mechanistic explanation from E1 are not adequately supported.

## Issues
