# Fresh-agent scoring of manuscript v8 (A7 + cycle-4 fixes)

Scorer: fresh agent, kit only (REVIEW/kit manuscript.md, PDFs, tables, figures, README), calibrated on benchmark/rubric_scores.csv (B01-B20). Spot-check: family F statistics in Table 8 match results/a7/statistics_a7.json (F1 mean of genus means 0.1705, t-CI 0.056 to 0.285, Holm p 0.087, sign-flip p 0.031).

Reference distribution (median / 75th percentile, approx.): novelty 3/4, gap 3/3.25, datasets 3/4, baselines 2/3, ablation 2.5/3, statistics 3/3.25, robustness 3/3.25, interpretability 3.5/4, reproducibility 2/4, significance 3/3, clarity 3/4.

| Item | Score | Ref. median |
|---|---|---|
| novelty | 3 | 3 |
| gap | 4 | 3 |
| datasets | 4 | 3 |
| baselines | 4 | 2 |
| ablation | 5 | 2.5 |
| statistics | 4 | 3 |
| robustness_error | 5 | 3 |
| interpretability | 3 | 3.5 |
| reproducibility | 4 | 2 |
| significance | 3 | 3 |
| clarity | 2 | 3 |
| **Total** | **41** | |

## 1. Novelty: 3
The contribution is an evaluation study: a censoring/breakpoint audit, controls that decompose the cost of discarding censored records, synthetic re-censoring, and determinant-shift simulations. The manuscript itself concedes that the attenuation of substitution estimators is textbook (Greene 1981, Helsel 2006, Hammel 2003), that the re-censoring gain is "partly true by construction" (collapse maps "> x" to 2x below the breakpoint), that the mechanism could not be tested on real editions (A5-H1 not testable), and that no real-data contrast was established. Interval-censored AFT boosting is an off-the-shelf XGBoost objective; the hierarchical representation failed its confirmation. What remains new is the cross-species, laboratory-split evaluation protocol (independent-isolate subset, both EA forms plus constant predictor). Higher: B07 (5: a genuinely new state variable with a robust finding), B09, B10, B12, B14 (4). B12 is the closest analogue (a lineage-aware negative benchmark) but delivers one crisp, established finding (collapse under Mash blocking); v8 delivers none. Equal to B05/B13/B15 (3).

## 2. Gap: 4
The Introduction states a precise, well-referenced gap (when the censored likelihood helps categories, EA and determinant effects, across species, separated from size and laboratory, against a known truth), and positions Kulkarni 2026, Lipworth 2025, Batisti Biffignandi 2024 and Shuaibu 2026 correctly. Deducted from 5 because the paper concedes the decisive question (help against deployable alternatives) "remains untested", and because the questions that carry the title were defined after the registered hypotheses failed, so the gap is partly reconstructed post hoc. Higher: B07 (5, gap argued from first principles and then answered).

## 3. Datasets: 4
Very large (30,444 isolates, 53 tasks, 7 species, 6 genera) with a locked test, a later-submission external set and 16 fresh tasks. But all data come from one archive; 66% of locked-test isolates come from institutions in training (64% share a BioProject, 52% a SNP cluster), only 948 locked and 2,290 external isolates are independent; the external set is confounded by EUCAST/automated testing and single submitters per genus. Higher: B07 (252 species, 20 years), B09 (>70k genomes, multiple pathogens), B15 (dual clinical/public replication), all 5.

## 4. Baselines: 4
Seven comparators with an identical tuning budget (binary classifiers on deposited and re-derived labels, multiclass, censored-as-exact regression, linear interval regression, AMRFinderPlus rule, constant predictor) is above every reference except B12. Not 5: the rule is the authors' own test-informed mapping rather than ResFinder/AMRFinderPlus-native calls; no published genome-to-MIC models (Nguyen et al. XGBoost, Kulkarni-style interval loss, PLM or k-mer features) are reproduced. Higher: B12 (5, includes a database-proximity baseline that directly tests redundancy).

## 5. Ablation: 5
Exceptionally complete: censoring treatment arms (interval, two collapse codings, discard, size-matched, size+submitter, size+class matched), sigma sweep and likelihood-chosen sigma, hierarchical vs allele features per learner, rule-indicator removal, monotone constraint, shared vs own-tuned vs nested configurations, three simulation designs with residual misspecification. Matches B07 and B12 (5). Note that parts (E2/S3 decomposition, E1) remain on the superseded truth and shared configuration, which is a rigour/clarity cost rather than a missing ablation.

## 6. Statistics: 4
Strengths: 10 seeds, genus-level t-intervals, Holm over a fixed 8-contrast family, exact sign-flip and wild cluster bootstrap sensitivity, laboratory two-stage bootstrap, equivalence margins with 90% intervals, explicit minimum-detectable-effect computation. Deducted: the genus unit and the family were fixed after results were seen (D15), the verdict depends on the test (F7 only under t, F1/F2/F7 under WCB, none under sign-flip), six non-independent genera (77% of locked isolates from cross-genus submitters) leave intervals admittedly too narrow, many headline-adjacent contrasts lie outside the family, and 2,846 logged test-set accesses (plus unlogged pre-A4 re-scorings) undermine the locked/external sets as confirmatory. Higher: B07, B12, B15 (5), whose inference was prespecified and not path-dependent.

## 7. Robustness and error analysis: 5
Genotype-antibiogram twin removal, multi-submitter-species restriction, institution/BioProject/SNP-independent subset, unseen-genotype, human-host and broth-microdilution subsets, errors by distance to breakpoint, VME without catalogue determinant, per-submitter spread, a single-task failure dissection (E. coli cefotaxime), simulation misspecification (logistic, t3) and real re-censoring. Matches B05 (4)/B07/B12/B15 (5) at the top.

## 8. Interpretability / mechanistic insight: 3
The discard penalty is explained descriptively (category-balance shift, near-single-class folds; task-level correlations without intervals), the straddling mechanism is synthetic-only and close to a tautology of the collapse rule, the real-edition natural experiment could not test it, the determinant shifts are not identified for mostly right-censored families, and SHAP shows 41-59% of attribution on drug-relevant determinants with the determinant count ranked high, i.e. reliance on lineage markers, without further biological analysis. Higher: B07 (5), B05, B06, B08, B09, B10, B11, B12, B16, B18 (4), which tie predictions or statistics to named determinants, peaks or mechanisms with biological interpretation.

## 9. Reproducibility: 4
Substantively excellent: frozen dataset with SHA-256, split files, seeded configuration sampling, every per-seed result, a test-access log, a Makefile that regenerates tables, figures and a strict number check (numbers spot-checked as consistent). Deducted to 4 because the manuscript's Data Availability gives "[REPOSITORY URL]" and "[Zenodo DOI]" placeholders, so a journal reader cannot access anything; genotypes span six AMRFinderPlus versions without re-genotyping. Higher: B12 (5, live GitHub link).

## 10. Significance: 3
Practically useful negative messages: learners did not beat a catalogue rule and fell below it on independent isolates; exact-MIC prediction does not reliably beat a constant; EA must be reported in both forms; public categories need breakpoint re-derivation. But no contrast is established, breakpoint portability (the original motivation) offered nothing, and the paper ends with "hypotheses for confirmation". Higher: B07, B09, B13, B20 (4: findings that change surveillance or lab practice, e.g. ESBL confirmation from routine AST).

## 11. Clarity: 2
About 17,000 words; the Abstract alone carries ten estimates with intervals and three layers of caveats. Results interleave corrected and superseded truth, species-cluster and genus inference, shared and own-tuned configurations, amendments A1-A7 and deviations D1-D18, so most paragraphs need several qualifications before a number can be read (e.g. Section 3.3 paragraph 2 and Section 2.11 access accounting). Section 2.12 lists amendments out of order (A7 before A5). Figures are clean but dense; in Figure 3 the panel B title overlaps the panel C region. Below every reference paper; even B12, criticised as "hard to follow", scored 4 because its single story is recoverable. Higher: all 20 references (B05, B07, B10-B13, B15, B19, B20 at 4; the rest at 3).

## Gate check (E.6.4) on these scores
Below median on interpretability (3 < 3.5) and clarity (2 < 3); novelty (3) is below the 75th percentile (4). Gate fails.

## Changes that would most raise novelty and clarity
1. Novelty: confirm one claim on a truly independent, prospectively chosen collection (e.g. a non-NCBI or non-US genome-MIC cohort never touched by the analysis), using the registered family and test as fixed now. One established result would carry more weight than the current set of hypotheses.
2. Novelty: test the breakpoint-straddling mechanism on real data designed to have it, such as cohorts with mixed panel ranges around a recently revised breakpoint, or a pooled multi-species cohort with enough indeterminate records. That would move it from "true by construction" to an empirical finding.
3. Clarity: restructure around one corrected analysis. Report everything under the corrected truth and genus inference only, re-score or drop the superseded-truth analyses (Table 2 error rates, portability, A1, E2/S3), move study history, access accounting and the deviations to the Supplement, cut the Abstract to three or four numbers, and bring the main text under about 8,000 words. Also fix the Figure 3B/3C title overlap and fill in the repository and DOI placeholders.
