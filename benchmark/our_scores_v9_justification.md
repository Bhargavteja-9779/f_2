# Fresh-agent scoring of manuscript v10

Scorer: fresh agent, review kit only (REVIEW/kit/manuscript.md, supplementary.md, tables, figures), with spot-checks of results/a8/statistics_a8.json, results/a9/statistics_a9.json and results/a10/prevalence.json (EBI discard penalty 0.155, CI 0.036-0.274, Holm p 0.104; D_min rho -0.33/-0.28/-0.41 with Holm p 0.0012/0.0025/0.0009; 35% of 130 NCBI pairs at risk; all match the text).

## Reference distribution (benchmark/rubric_scores.csv, B01-B20)

| Item | Median | 75th pct | Max |
|---|---|---|---|
| novelty | 3.0 | 3.25 | 5 |
| gap | 3.0 | 3.0 | 5 |
| datasets | 3.0 | 4.0 | 5 |
| baselines | 2.0 | 3.0 | 5 |
| ablation | 2.5 | 3.0 | 5 |
| statistics | 3.0 | 3.0 | 5 |
| robustness_error | 3.0 | 3.0 | 5 |
| interpretability | 3.5 | 4.0 | 5 |
| reproducibility | 2.0 | 4.0 | 5 |
| significance | 3.0 | 3.0 | 4 |
| clarity | 3.0 | 4.0 | 4 |
| **total** | 31.0 | 36.0 | 48 (B07, B12) |

Closest anchors: B12 (lineage-aware IncC benchmark, honest negative result; 48) and B15 (dual-scale CRPA, lineage-weighted contrasts; 39).

## Scores

| novelty | gap | datasets | baselines | ablation | statistics | robustness_error | interpretability | reproducibility | significance | clarity | total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 4 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 3 | 3 | **44** |

## Justification

- **Novelty 3.** Systematic study of censored-MIC handling in public genome-MIC data across six genera, a training-only diagnostic (D_min, Sections 2.12, 3.7) and a cross-archive replication are new in combination, but censored/interval models for MICs are established (Intro paragraph 3: Hammel 2003, Lipworth 2025, Kulkarni 2026, Batisti Biffignandi 2024, Shuaibu 2026), the simulation result restates known attenuation theory (Section 3.4 states this itself), and the replicated finding (dropping ~78% of training labels hurts) is close to expected. Below B12/B07 (4-5), at the reference median.
- **Gap 4.** The Introduction states an explicit, specific gap ("What has not been tested is when the censored likelihood helps ... across species, with the effect of censoring separated from sample size and laboratory, and against a known truth", Section 1 para 3) and relates it to breakpoint drift and leakage (para 4). Not 5 because the paper's eventual contribution (discard penalty/diagnostic) differs from the motivating question (likelihood vs collapse), which was null.
- **Datasets 5.** 30,444 NCBI isolates/417,895 records/53 tasks/7 species, plus an independent EBI archive (31,072 isolates, overlap removed by BioSample and source, Section 2.12), a date-defined external set and an institution/BioProject/SNP-independent subset (Section 2.5). Matches B07/B09/B15 (5). Caveats acknowledged: 78-86% USA, mixed AMRFinderPlus versions (Section 4 limitations).
- **Baselines 4.** AMRFinderPlus class rule, CLSI 2026/deposited/CLSI 2020/EUCAST binary classifiers, multiclass MIC classifier, collapsed-value regression, linear interval regression (Lipworth), majority and constant-modal-dilution predictors, all with equal tuning budgets (Sections 2.7-2.8, Table 5). Not 5 because the rule is the authors' own test-informed mapping (Sections 2.7, 2.13) and no published tool (ResFinder, k-mer/PATRIC MIC models) is compared (Supplementary S4.9 "Not run").
- **Ablation 5.** Controlled re-censoring by side and fraction, size/balance/submitter-matched decomposition, sigma sweep, nested tuning, rule-coding variants (A11), hierarchical vs allele features with and without rule indicator, repair (X1: minority vs random censored add-back) and archive swap/pooling (X2) (Sections 2.11, 3.2-3.3, 3.8; Tables 4, 7, 8). Matches B07/B12.
- **Statistics 4.** Genus-level t-intervals, Holm over an eight-contrast family, wild cluster bootstrap and exact sign-flip sensitivity tests, explicit power/MDE analysis, two-stage lab bootstrap, permutation within genera for A9, equivalence/non-inferiority margins (Section 2.10). Very transparent, but held back from 5 because the inference unit and correction family were fixed after results were seen (Section 2.10), only six non-independent genera give intervals the authors themselves call probably too narrow, and the headline contrast fails correction in both archives (Sections 3.2, 3.7).
- **Robustness/error 5.** Training-independent subset (948 isolates), twin removal, threshold sensitivity, per-laboratory spread (Table S7), human vs non-human sources, non-NARMS subset and EUCAST target on EBI, VME/ME and acceptance limits (Table 2), error by distance from breakpoint (Figure 9C), calibration/Brier and abstention (X3). Matches B07/B12/B15.
- **Interpretability 4.** SHAP mass on drug-relevant determinants and the non-specific determinant count (Section 3.6, Figure 7C), determinant-shift estimates with identifiability caveats (Section 3.4, Figure 3C), mechanistic decomposition of the penalty into category balance (Sections 3.2, 3.8), and 48% of VMEs lacking any catalogued determinant. Reference 75th percentile; no biological/experimental validation.
- **Reproducibility 4.** Frozen SHA-256 dataset, splits, per-seed results, configuration hashes, seeded tuning, access log, registered protocol and amendments; code and results present in the repository and consistent with text. Not 5 because the Data Availability Statement still reads "[REPOSITORY URL]" and "[Zenodo DOI]" (B12 had a public URL), and some re-scorings were logged retrospectively or not at all (Section 2.13).
- **Significance 3.** Practical message (keep censored records; check D_min; ~35% of NCBI pairs at risk, Section 3.8) is useful and cheap, but a classifier on all categories does equally well, the censored likelihood, portability and hierarchical features are null, and no learner beats the rule (Sections 3.5-3.6, Discussion). No deployable advance; reference median.
- **Clarity 3.** Logical structure and explicit verdicts, but ~14.8k words with 9 figures and 8 main tables, layered hedging, mixed "corrected" vs "superseded truth (v2)" results (Section 2.4), a long history of amendments, and section headings that pack multiple conditional findings make it hard to read; placeholders remain (Author Contributions, AI model name, repository URL), the Generative AI Statement points to "Section 2.12" for simulated reviews (described in 2.13), and the Supplementary Material note lists amendments A1-A7 although A8-A11 are reported. Below B12 (4, already criticised as dense).

## Weakest items
1. **Clarity (3)** - length, density, mixed truth definitions and unfilled placeholders.
2. **Significance (3)** - replicated finding is an expected one with no advantage over standard practice (all-category classifier); every model-level hypothesis was null. (Novelty, also 3, is the joint-weakest for the related reason that the replicated effect is close to expected and the censored-model theory is established.)
