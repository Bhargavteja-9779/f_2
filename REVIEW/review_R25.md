# Review R25: data and generalisation reviewer

Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy), review kit v3.

Materials used: REVIEW/kit/manuscript.md and kit tables, REVIEW/real_reviewer_patterns.md, data/frozen/mic_long_v2.parquet, data/splits/*.csv, config/submitter_map.yaml, src/bpdrift/*.py, scripts/a3_traincv.py, scripts/a3_rescore.py, scripts/extra_analyses.py, results/a3/* and the stored per-record v2 predictions in results/runs_v2/*/*/seed_*/predictions.parquet. I only re-scored stored predictions. I refitted no model, ran no release evaluation and wrote nothing to the access log. My scripts are in /tmp/claude-0/-home-user-f-2/7a8e1c58-716d-5d0f-9fde-d823f7dae0d4/scratchpad/r25/:
- alias.py: submitter aliases
- rescore.py: independence subsets
- rescore2.py: host and platform subgroups
- e1check.py: E1 limit position
- boot.py: two-stage species-then-task bootstrap

Every number below that is not quoted from the manuscript comes from these scripts or from short pandas commands on the files listed above. An earlier partial draft of this review was killed before it finished. I re-derived each of its claims. I kept the ones I could reproduce, corrected the alias percentages (39–50%, depending on whether FDA centres are merged) and the host of the mislabelled "human" isolates (all dogs, no cats), and dropped claims I could not re-verify.

## Summary of claims
1. Public NCBI genome–MIC data are mostly censored: 58% of 417,895 records. Deposited categories disagree with 2026 breakpoints in 2.8% of comparable calls.
2. Discarding censored training records costs 0.187 bAcc on held-out submitters and 0.178 on later submissions. A size-matched control attributes 74% of this loss to sample size and the remaining 0.055 to "selective removal of high MICs".
3. On real data, an interval-censored likelihood (XGBoost AFT) does not change bAcc relative to collapsing censored values (+0.019). In controlled re-censoring it helps bAcc under heavy right or two-sided censoring (up to +0.109) but hurts exact-MIC agreement. On exact test MICs, no MIC model reliably beats the training mode.
4. Collapsing censored MICs biases estimated determinant MIC shifts towards zero by 2.8 dilutions, and by 3.6 where most carriers are right-censored.
5. A corrected AMRFinderPlus class rule matches every learner on bAcc. Re-reading MIC predictions under new breakpoints offers no advantage over keeping a classifier per edition.
6. The results hold across held-out laboratories and later submissions, and leakage does not explain them.

## Overall assessment
I tried hard to invalidate the central categorical claim and could not. I re-scored the stored locked-test predictions on three stricter subsets:
- isolates from submitter groups with no same-institution alias in training (n = 3,990);
- isolates with no alias, no shared BioProject and no SNP cluster in training (n = 2,014, 25% of the locked test);
- isolates whose exact sorted genotype never occurs in training (n = 2,224).

On every subset the discard penalty stays between +0.179 and +0.190 (species-cluster CIs exclude zero), and the AFT-versus-collapse null stays between +0.014 and +0.026. "Keep censored records for categorical calls" is therefore robust, and I credit the authors for this.

Almost everything the paper adds beyond that point does not withstand checking:
- **The controlled re-censoring (E1) mechanism is an artefact of the design.** The interval likelihood's bAcc gain over collapse appears only in folds where the synthetic upper limit lies below the susceptible breakpoint (+0.16 to +0.18). Collapsing "> x" to 2x then mechanically labels resistant isolates susceptible. With the limit at or above the breakpoint, which is how real panels are built (the paper reports only 0.1% indeterminate records), the gain is about zero (R25-1).
- **The determinant-bias headline (Abstract, Conclusion) rests on unidentified extrapolations.** 31/155 interval estimates exceed 8 log2 dilutions (up to 18.7). Excluding them halves the reported bias. The right-censoring dose-response exists only in the top quartile. No ground truth validates any magnitude (R25-2).
- **"Held-out laboratories" are not independent.** The same institutions appear under different names on both sides of the split. On truly independent isolates, allele-level learners fall significantly below the rule, which contradicts "the rule matched every learner" and "leakage does not explain the results" (R25-5).
- **Further subgroup, label and data problems:** the human subgroup is 36% dogs (R25-3); the external set is thin and dominated by single submitters (R25-4); the size-matched decomposition is confounded by submitter mix (R25-6); the "keep censored records whatever model is used" recommendation is contradicted on exact MICs (R25-7); and phenotyping-method heterogeneity is unmodelled (R25-8).

Of the five contributions listed at the end of the Introduction, the controlled re-censoring, the size-matched decomposition, the determinant-bias analysis and the multi-laboratory comparison each have a validity problem shown below. The surviving result, that discarding censored records hurts categorical prediction, the authors themselves call "not new" (Hammel et al., 2003).

## Issues

### R25-1 (MAJOR): the E1 bAcc benefit of the interval likelihood is an artefact of synthetic limits placed below the breakpoint
- **Location:** Section 3.3, paragraph 2; Abstract ("up to +0.109"); Discussion, paragraph 2; Figure 3A; Table 4 (E1); scripts/a3_traincv.py, `limits()` and `censor()`.
- **Evidence.** `limits()` sets a single global upper limit U per fold from the training-fold quantile of exact MICs, independent of the breakpoint. I joined results/a3/e1/*.csv with the CLSI 2026 susceptible breakpoint S (e1check.py). The share of folds with 2^U < S (a "> limit" reading is then indeterminate, and collapse to 2^(U+1) ≤ S calls it susceptible) is 21%, 36% and 49% at f = 0.10, 0.25 and 0.40. The interval-minus-collapse bAcc gain, by fold type:

| Scenario | Limit below breakpoint: gain (folds) | Limit at or above breakpoint: gain (folds) |
|---|---|---|
| Right, f = 0.10 | +0.163 (9) | +0.009 (27) |
| Right, f = 0.25 | +0.179 (13) | +0.001 (23) |
| Right, f = 0.40 | +0.180 (16) | −0.022 (17) |
| Two-sided, f = 0.10 | +0.160 (9) | +0.005 (27) |
| Two-sided, f = 0.25 | +0.177 (13) | +0.008 (23) |
| Two-sided, f = 0.40 | +0.180 (16) | +0.036 (17) |

  The same holds at task level. In tasks where U never fell below the breakpoint, the median gain is 0.000 at every right-censoring level. The exact-EA loss is present in both fold types.
- **Why it matters.** The paper explains the real-data null by "heavier censoring distorts the fitted MIC distribution". The data show something else: the likelihood helps only when panel limits sit below the breakpoint, a situation that real panels avoid by design (0.1% indeterminate records in the median task). The amount of censoring is not what drives the gain. The abstract's "+0.109" and the recommendation that the likelihood "helps susceptibility calls mainly under heavy right or two-sided censoring" therefore describe an artificial regime. E1 also uses one global limit per fold, whereas the stated motivation is lab-specific limits (median 5 lower limits per task), so it does not reproduce the real mechanism either.
- **Fix.** Report E1 stratified by limit position relative to the breakpoint. Add a scenario with breakpoint-bracketing, submitter-specific limits, for example by sampling each training submitter's limits from the empirical panel limits of real submitters. Rewrite the Abstract, Section 3.3 and the Discussion to say that the gain arises only when limits lie below the breakpoint.
- **New experiment needed?** Re-stratifying the existing E1 output needs none. The lab-specific scenario needs a training-only re-run.

### R25-2 (MAJOR): the determinant-shift "bias" is benchmarked against unidentified interval estimates and has no ground truth
- **Location:** Section 3.4; Abstract; Conclusion; Discussion, paragraph 3; Figure 3C; results/a3/e9_family_level.csv.
- **Evidence.** Of 155 interval-likelihood shifts, 31 exceed 8 log2 dilutions (a 256-fold MIC change) and 18 exceed 10. The maximum is 18.7 (tet(B), Salmonella tetracycline, 98% of carriers right-censored), followed by tet(A) at 17.5, blaCTX-M in K. pneumoniae ceftriaxone at 15.2 and blaTEM in Salmonella ampicillin at 13.1. For comparison, the collapsed estimates for these families are 3.0–5.0 and the exact-only estimates 0.9–2.3.
  - Excluding the 31 families above 8 dilutions, the mean collapse-minus-interval difference is −1.64, not −2.78.
  - In the "≥50% right-censored" group (83 families) it is −1.86, not −3.59.
  - By right-censored share of carriers, the mean difference is −1.61 (0–25%), −2.27 (25–50%), −1.70 (50–75%) and −5.12 (75–100%). The 75–100% bucket contains 23 of the 31 extreme estimates. Below 75%, there is no association (Spearman ρ = −0.11, p = 0.25, n = 108).
- **Why it matters.** When nearly all carriers are "> limit", the interval likelihood has no data above the limit. The estimate is then set by the Gaussian tail and the submitter fixed effects, not by information. The headline numbers are averages over these extrapolations. The added sentence ("read as at least several dilutions above the panel") concedes this, but the Abstract and Conclusion still state −2.8 and −3.6 as the size of a bias. Nothing in the paper shows that the interval estimate is closer to the truth than the collapsed one; it could equally be biased away from zero.
- **Fix.**
  1. Run a semi-synthetic recovery experiment, on training data only: take tasks or families with mostly exact carrier MICs, censor them at realistic limits, and compare all three estimators with the uncensored estimate.
  2. Report the bias only for families whose interval estimate stays within the tested range plus about 2 dilutions, or report a bounded quantity such as P(MIC > limit).
  3. Remove the −2.8 and −3.6 point values from the Abstract and Conclusion unless step 1 supports them.
- **New experiment needed?** Yes (training data only).

### R25-3 (MODERATE): the prespecified human-source subgroup is mislabelled, and the correctly labelled human subgroup is where the learner is weakest
- **Location:** Section 3.8, paragraph 2; scripts/extra_analyses.py (human regex on `isolation_source`); results/subgroup_human_v2.csv.
- **Evidence.** The regex counts "urine" or "wound" as human. Of the 1,558 locked-test isolates it labels human, 557 (36%) have host *Canis lupus familiaris*: canine urine and wound samples, 490 *E. coli* and 67 *K. pneumoniae* (VetLIRN laboratories).
- **New analysis (rescore2.py, seed-averaged AFT, rule seed 0).**

| Subgroup | Tasks | AFT median bAcc | Rule median bAcc | AFT − rule (species-cluster CI) |
|---|---|---|---|---|
| Truly human | 49 | 0.850 | 0.887 | −0.031 (−0.061 to +0.009) |
| Dogs labelled "human" | 20 | 0.895 | 0.877 | −0.011 (−0.049 to +0.022) |
| Non-human | 50 | 0.935 | 0.933 | −0.001 (−0.039 to +0.036) |

  In the 20 tasks that contain both truly human and dog isolates, AFT reaches 0.815 on human isolates against 0.874 for the rule.
- **Why it matters.** The clinically relevant subgroup is the one where the learner trails the rule most. The current label hides this, and the conclusion that "the rule matched every learner" is driven by animal and food isolates.
- **Fix.** Classify hosts from the `host` field first. Report human, companion-animal and food-animal or food subgroups separately, with paired learner-minus-rule contrasts and CIs.
- **New experiment needed?** No (re-scoring only).

### R25-4 (MODERATE): the external (later-submission) set is too thin and concentrated to support generalisation claims
- **Location:** Section 2.5; external-set results in Sections 3.2–3.6; Tables 2–6.
- **Evidence.**
  - Concentration: one submitter supplies 100% of the external *C. coli* (PHAC, n = 26), *C. jejuni* (PHAC, 400) and *Salmonella* (n = 37) isolates, and 84% of *A. baumannii*.
  - Overlap: 59% of external *S. aureus* isolates come from a submitter that is also in training (Universidad de Buenos Aires).
  - Size: of the 50 external tasks, 10 have fewer than 50 categorisable records and 4 have fewer than 10 non-susceptible isolates (minimum 1), per results/a3/rescore_task_level.csv. These tasks enter unweighted task means.
- **Why it matters.** "Later submissions" here mostly means "a different single laboratory" for 4 of 7 species. bAcc computed from one or a few positives is very noisy. The external confirmations in the Abstract and Discussion therefore carry less weight than the text implies.
- **Fix.** Report per-species external counts and submitter concentration in Table 1. Exclude, or down-weight by the inverse variance of bAcc, task–set strata with fewer than 10 isolates in either class. State plainly that external-set conclusions rest on about 5 laboratories.
- **New experiment needed?** No.

### R25-5 (MAJOR): held-out submitter groups are aliases of training groups, and on independent isolates the learners fall below the rule
- **Location:** Sections 2.2, 2.5, 3.5 and 3.8 (paragraph 3); Discussion, limitations; config/submitter_map.yaml; data/splits/isolate_splits.csv.
- **Evidence (alias.py).** The eight normalisation rules leave name variants of the same institution in different splits within a species:
  - FDA-CVM (*Salmonella* test, 2,655 isolates) vs "FDA (unspecified centre)", FDA-CFSAN and "us food and drug administration" (*Salmonella* train);
  - FDA (unspecified) and FDA-CFSAN (*C. coli* test) vs FDA-CVM (train);
  - "j craig venter institute" (*K. pneumoniae* test, 93) vs "jcvi" (train, 15);
  - "louisiana animal disease diagnostic laboratory" and "louisiana state university" (*E. coli* test) vs "louisiana animal disease diagnostics laboratory" (train, 135);
  - plus the Melbourne, SDSU and Ohio Department of Agriculture variants.

  Overlap with training at the institution level:

| Definition | Share of locked-test isolates | By species |
|---|---|---|
| Name variants only (FDA centres kept apart) | 39.1% | *Salmonella* 67%, *C. coli* 48%, *K. pneumoniae* 23%, *E. coli* 9% |
| Same agency (FDA centres merged) | 49.7% | not split by species |

  The E7 "multi-submitter species" check keeps exactly the most affected species (*Salmonella*, *C. coli*, *E. coli*, *K. pneumoniae*, *C. jejuni*).
- **New analysis (rescore.py; stored predictions, CLSI 2026, threshold 0.5, two-stage bootstrap).** Locked-test isolates with no alias group, no shared BioProject and no training SNP cluster (n = 2,014; all 53 tasks scorable; median 176 records and 62 positives per task):

| Contrast | Full locked test | Independent subset |
|---|---|---|
| AFT − drop-censored AFT | +0.187 | +0.182 (+0.101 to +0.243) |
| AFT − censored-as-exact regression | +0.019 | +0.014 (−0.005 to +0.038) |
| AFT − rule | −0.015 | −0.030 (−0.058 to −0.001) |
| CLSI 2026 classifier − rule | −0.031 | −0.046 (−0.076 to −0.015) |
| AFT median bAcc | 0.911 | 0.882 |

  The rule's median bAcc is 0.905 on both. In the 47 tasks with at least 50 records and 10 positives:
  - CLSI 2026 classifier − rule: −0.047 (−0.078 to −0.012);
  - censored-as-exact regression − rule: −0.047 (−0.079 to −0.018);
  - AFT − rule: −0.031 (−0.058 to +0.001);
  - on the same 47 tasks in the full locked test: AFT − rule −0.017, classifier − rule −0.033 (both CIs include zero).

  The hierarchical classifier stays at parity with the rule (−0.006).
- **Why it matters.** The censoring conclusions survive, but the comparison of learners with the rule does not. Allele-level learners lose about 0.03 bAcc relative to a fixed rule when relatedness to training is removed, which is the signature of learning lineage or laboratory rather than resistance (patterns B1 and B2). "Leakage does not explain the results" is true for RQ2 and false for RQ4.
- **Fix.**
  1. Merge submitter aliases at institution or programme level and audit the mapping manually.
  2. Report every primary contrast on the independent subset as a registered sensitivity analysis.
  3. Revise Section 3.5, the Abstract ("matched every learner") and the Section 3.8 leakage statement.
  4. Re-splitting with institution-level groups would be the proper fix for the next release.
- **New experiment needed?** No for the re-scored subset analysis, which I did. Yes for a re-split.

### R25-6 (MODERATE): the size-matched decomposition does not identify "selective removal of high MICs"
- **Location:** Section 3.2, paragraph 2; Discussion, paragraph 1; Table 4 (E2); scripts/a3_traincv.py, `e2()`.
- **Evidence.** Exact training records are not a random sample of laboratories. The total-variation distance between the submitter mix of exact-only records and that of all training records has a median of 0.22 (IQR 0.09–0.39) and exceeds 0.30 in 21 of 53 tasks. The size-matched and size-and-class-matched controls draw at random from all records, so they differ from exact-only records in submitter or panel composition as well as in MIC range.
- **Why it matters.** The 0.055 residual (and 0.098 for the class-matched control) may reflect losing whole laboratories or panels, and hence the validation fold's label conventions, rather than losing high MICs.
- **Fix.** Add a control matched on size, class ratio and submitter (stratified subsampling within submitter), or a within-submitter version of the analysis. Until then, describe the residual as "not explained by size".
- **New experiment needed?** Yes (training-set cross-validation only).

### R25-7 (MODERATE): the "keep censored records whatever model is used" recommendation is contradicted on exact MICs
- **Location:** Abstract (last sentence); Discussion recommendations; Conclusion; results/a3/rescore_task_level.csv.
- **Evidence.** Exact EA, AFT on all records minus AFT on exact records only:
  - locked test: −0.142 (CI −0.266 to +0.006; 52 tasks);
  - external set: −0.146 (CI −0.306 to −0.030), a supported loss.

  Exact-only AFT beats the training mode on the locked test (+0.094, CI +0.004 to +0.229). AFT on all records does not (−0.048).
- **Why it matters.** For the paper's own MIC endpoint, keeping censored records hurts exact-MIC agreement. The recommendation is stated for "genome-to-MIC models" without qualification.
- **Fix.** Restrict the recommendation to categorical prediction and state the exact-EA trade-off next to it.
- **New experiment needed?** No.

### R25-8 (MODERATE): phenotyping-method heterogeneity and train/test platform shift are not handled as label-quality issues
- **Location:** Section 2.2; Discussion, limitations; `laboratory_typing_platform` and `laboratory_typing_method_version_or_reagent` fields in mic_long_v2.parquet.
- **Evidence.**
  - Platform shift: the median train-versus-locked-test total-variation distance of platform mix is 0.66, and exceeds 0.5 in 33 of 53 tasks.
  - *S. aureus*: the locked test is 100% Vitek from a single submitter.
  - *C. jejuni*: training is 100% Sensititre. The locked test is 77% unreported platform, and 816 of its records (Melbourne) are E-test gradient-strip MICs recorded as "Vitek". The paper describes its phenotypes as coming from "broth microdilution panels and automated systems", but 1,664 E-test and 74 agar-dilution records are included.
  - "Sensititer" (3,888 records) is not normalised to "Sensititre".
  - Partial mitigation: per-platform rule bAcc is similar (median 0.88–0.92; Microscan 3 tasks only), so I could not show a large performance effect.
- **Why it matters.** Gradient-strip MICs are not doubling-dilution readings. The 0.15-log2 off-series filter will drop E-test half-step values non-randomly, and method differences between submitters are confounded with the held-out submitter design (pattern A3).
- **Fix.** Report method and platform per split and task. Exclude non-dilution methods, or run a sensitivity analysis without them. Normalise platform strings. Report bAcc by platform.
- **New experiment needed?** Yes, a minor sensitivity analysis on stored predictions.

### R25-9 (MINOR): E1 dose-response is reported against nominal, not realised, censoring fractions
- **Location:** Section 3.3; Figure 3A; Table 4.
- **Evidence.** Realised censored fractions:
  - two-sided censoring: 27%, 42% and 59% at nominal f = 0.10, 0.25 and 0.40;
  - right censoring: 8%, 22% and 38%.

  The "+0.032, +0.067, +0.109 at 10%, 25%, 40%" sequence follows the share of folds with the limit below the breakpoint (21%, 36%, 49%; see R25-1).
- **Fix.** Label scenarios by realised fraction and report limit position.
- **New experiment needed?** No.

### R25-10 (MINOR): AMRFinderPlus database version differs between splits
- **Location:** Sections 2.1 and 2.6; `refgene_db_version`.
- **Evidence.** Share of isolates genotyped with a 2025 database: training 30%, locked test 51%, external 1%. Genotype strings from different catalogue versions are pooled as identical features, while the rule uses the 2026-10-29.1 catalogue.
- **Fix.** Report the version mix per split and use it as a stratification variable, or re-call genotypes uniformly.
- **New experiment needed?** No.

### Check against real_reviewer_patterns.md
| Pattern | Status in this manuscript |
|---|---|
| A1 (breakpoints) | Adequately handled. |
| A2 (imbalance) | Adequately handled: bAcc, VME and ME are reported. |
| A3 (AST-method heterogeneity) | Not handled (R25-8). |
| A4 (small per-class n) | Partly handled; external strata are degenerate (R25-4). |
| B1/B2 (lineage and leakage) | Disclosed but not resolved for the learner–rule comparison (R25-5). |
| B3 (site confounding) | Present: submitter aliases (R25-5) and platform shift (R25-8). |
| C1 (external validation) | Weak: the later set is concentrated in single laboratories (R25-4). |
| D1 and D2 (simple baselines) | Present (rule and constant predictor). |
| E1 and E2 (representativeness) | Present: three US federal programmes dominate, and FDA alone supplies 67% of the *Salmonella* locked test. |
| F2 (overstated mechanistic claims) | Present: E1 mechanism (R25-1) and determinant-effect magnitudes (R25-2). |
| H2 (clinical applicability) | Present: the human subgroup is mislabelled (R25-3). |

The manuscript is otherwise transparent about test-set reuse, amendments and its AI involvement.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 6 |
| Reproducibility | 8 |
| Clarity | 6 |
| Journal fit | 7 |

## Recommendation
**Major revision.** This is at the border of Reject. The one robust result, that censored records must be kept for categorical calls, survived every independence subset I tried. But two of the paper's advertised explanatory contributions (E1 and the determinant bias) are not supported as stated, and the learner-versus-rule parity does not hold on independent isolates. The revision must:
1. stratify or redesign E1 by limit position relative to the breakpoint;
2. validate the E9 bias with a semi-synthetic ground truth, or remove its magnitudes from the Abstract and Conclusion;
3. merge submitter aliases and report all contrasts on the independent subset;
4. fix the human subgroup and qualify the recommendations.

If items 1 and 2 cannot be supported, the paper reduces to a known result and should be rejected.
