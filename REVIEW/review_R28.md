# Review R28 (final rejector), manuscript v3

"Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy)

## Summary of claims
The authors link 30,444 NCBI isolates (417,895 isolate–drug MICs, 58% censored) to AMRFinderPlus genotypes and compare ways of handling censored MICs across 53 species–drug tasks. They test on held-out submitter groups (locked test) and on later submissions (external set). The manuscript is presented as a corrected re-analysis: both test sets were evaluated before the corrections. Headline claims:
1. Discarding censored training records costs 0.187 bAcc. The abstract, Section 3.2, Figure 3B, the Discussion and the Conclusion all say that sample size explains 74% of this cost.
2. On real data the interval-censored (AFT) likelihood does not change bAcc compared with collapsing censored values to exact numbers.
3. In controlled re-censoring the interval likelihood improves susceptibility calls under right and two-sided censoring (up to +0.109), but it lowers exact essential agreement (EA).
4. On exact test MICs no MIC model reliably beats a constant predictor.
5. Collapsing censored values shrinks estimated determinant shifts by 2.8 dilutions (3.6 where carriers are mostly right-censored). The authors call the interval likelihood "the appropriate tool" for estimating effects.
6. A corrected AMRFinderPlus rule matches every learner on bAcc. Re-reading MIC predictions under new breakpoints did not beat keeping a classifier per breakpoint edition.

Claims 1, 3 and 5 come from the amendment A3 "mechanism" experiments (E2, E1, E9). Together with claim 2 they form the stated novelty of the paper (Introduction, last paragraph; the contributions list).

## The single strongest reason to reject (with evidence)
**The decomposition in the size-matched control (E2) is reversed. The abstract, results, figure, discussion and conclusion state the opposite of what the experiment shows, and the formula used differs from the registered one without any recorded deviation.**

The E2 design has three training sets in submitter-grouped training CV:
- (a) all records (N);
- (b) exact records only (n_E);
- (c) a random subsample of all records of size n_E. It is mostly censored records, because only 22% of records are exact in the median task.

Table 4 gives the results:
- all − exact only = 0.209;
- all − size-matched = 0.055;
- size-matched − exact only = 0.154 (Figure 3B).

The two contrasts separate the two factors as follows:
- **Same size, different composition.** Comparing (c) with (b) holds the number of records fixed (n_E) and changes only which records are used. So 0.154 is the composition effect: the information in the censored labels and the selective loss of high MICs.
- **Same composition, different size.** Comparing (a) with (c) holds the composition fixed (a random sample of the same pool) and changes only the number of records. So 0.055 is the sample-size effect.

Sample size therefore explains 0.055/0.209 = **26%** of the penalty, and composition explains **74%**. The manuscript states the reverse in several places:
- Abstract: "sample size explained 74% of this loss and the censored labels themselves 0.055".
- Section 3.2: "Most of this loss is a loss of sample size … size accounted for 74%"; "censored records matter mostly by their number".
- Figure 3B title: "size explains 74% … of the penalty".
- Discussion: "most of that effect was the number of records … roughly three quarters was explained by the smaller training set".
- Conclusion: "mostly through the loss of training records".

Evidence:
- **The registered formula gives 26%.** `experiments/PREREGISTRATION.md` line 94 registers: "The share of the discard penalty explained by size = (all − size-matched)/(all − exact-only)". That is 0.055/0.209 = 0.26.
- **The code computes the complement.** `scripts/a3_statistics.py` lines 81–88 compute `share_size = 1 - s.a.mean()/s.b.mean()` with a = all − size_matched and b = all − exact_only. The result, 0.737, is reported as "share_of_penalty_explained_by_size".
- **Methods quote the complement without flagging it.** Section 2.12 gives the complement, "(all − exact only − (all − size-matched))/(all − exact only)", and does not mark it as a change. No deviation (D1–D11) records it.
- **The registered logic agrees with 26%.** Registered hypothesis E1-H2 (same file, line 93) defines "size-matched subsample beats drop" as "information in censored labels beyond size". E2's size-matched − exact-only contrast of 0.154 is exactly that quantity, so by the authors' own registered logic it measures information beyond size.
- **A sanity check confirms the direction.** If the loss were purely about size, a random same-size subsample would be as poor as exact-only (c = b). The manuscript's formula would then report 0% explained by size, which is the opposite of what it claims.
- **The paper contradicts itself.** The Section 3.2 heading ("Censored records carry information beyond their number") agrees with the correct reading, and the sentence beneath it says the opposite.

Why this is fatal for the manuscript as written: claim 1 is the first quantitative mechanistic finding in the abstract and the basis of the first practical recommendation. A central inferential sentence that is reversed, and computed with an undeclared change from the registered estimand, means the paper cannot be accepted. Correcting it reverses the paper's mechanistic story. Most of the discard penalty is information that a censored-aware analysis uses and an exact-only analysis throws away; it is not just the number of records.

The second near-fatal finding is in Issue R28-2. The E1 bAcc benefit of the interval likelihood comes entirely from synthetic censoring limits placed below the CLSI susceptible breakpoint, a situation that almost never occurs in the real data. Together, R28-1 and R28-2 invalidate two of the paper's four mechanistic contributions. R28-3 (E9 rests on implausible, unidentified estimates) weakens a third.

## Overall assessment
The real-data benchmark (claims 2, 4 and 6) is carefully executed, transparently reported and robust in the leakage sensitivity analyses. These conclusions are modest: the likelihood does not matter for bAcc, nothing beats the rule, and portability offers no advantage.

What would make the paper publishable in a microbiology journal is the explanation of when and why censoring treatment matters. On recomputation from the committed results, that explanation fails in three places:
- The E2 decomposition is reversed (R28-1).
- The E1 categorical benefit is produced by an unrealistic design and attributed to the wrong mechanism (R28-2).
- The E9 shrinkage magnitudes rest on interval-likelihood extrapolations of up to 18.7 log2 dilutions (about 400,000-fold), with no ground truth (R28-3).

Further problems:
- The test sets were reused after error correction.
- The hierarchical-feature arm is test-informed and its confirmation failed.
- Inference rests on seven species.
- The submission is incomplete: no human verification statement, and placeholder URLs, DOIs, contributions and funding.

Recommendation: **Reject** (resubmission possible after the E2, E1 and E9 reanalyses and full author accountability).

## Issues

### R28-1 — FATAL — E2 size decomposition reversed; undeclared change from the registered estimand
- **Location:** Abstract; Section 2.12 (E2 formula); Section 3.2 paragraph 2; Figure 3B title; Discussion paragraph 1; Conclusion; Table 4 (E2 rows).
- **Evidence:**
  - `experiments/PREREGISTRATION.md` l.94 registers the size share as (all − size-matched)/(all − exact-only).
  - `scripts/a3_statistics.py` l.81–88 computes `1 - (all-size_matched)/(all-exact_only)`.
  - Table 4: 0.055/0.209 = 0.26 is the size share; 0.154/0.209 = 0.74 is the composition share.
  - The change is not listed among D1–D11.
- **Why it matters:** The headline mechanistic claim and its recommendation are the reverse of what the data show. It is also an undeclared deviation from the protocol.
- **Fix:** Report the size share as 26% (recompute the species-cluster CI as 1 minus the current bounds, i.e. about 14%–36%). Rewrite the abstract, Section 3.2, the Figure 3B title, the Discussion and the Conclusion to say that most of the penalty comes from which records are discarded, not how many. Within that composition effect, class-ratio matching accounts for about 0.056 and the rest (0.098) is unexplained composition (submitter or panel mix). Add a deviation entry, or revert to the registered formula.
- **Needs experiment:** n.

### R28-2 — MAJOR — The E1 bAcc benefit of the interval likelihood is an artefact of synthetic upper limits below the susceptible breakpoint
- **Location:** Abstract ("improved susceptibility calls under right and two-sided censoring (up to +0.109)"); Section 3.3 paragraph 2; Figure 3A; Table 4 E1 rows; Discussion paragraph 2; recommendations ("helps susceptibility calls mainly under heavy right or two-sided censoring"); Conclusion.
- **Evidence:** I recomputed from `results/a3/e1/*.csv`, with CLSI 2026 breakpoints from `bpdrift.experiment.lookup`:
  - **Limit below the breakpoint.** In right and two-sided scenarios, the synthetic upper limit U lies below log2(S breakpoint) in 21%, 36% and 49% of folds at f = 0.10, 0.25 and 0.40. A ">2^U" reading is then categorically indeterminate, and collapsing it to 2^(U+1) labels truly non-susceptible isolates as susceptible.
  - **Those folds carry the whole gain.** In folds with U below S, interval − collapse bAcc = +0.205 to +0.217 at every fraction. In folds with U ≥ S it is −0.006 to +0.043.
  - **Excluding those folds removes the effect.** The task-level means become right +0.009, +0.001, −0.022 and both +0.005, +0.008, +0.036 at f = 0.10/0.25/0.40, against the reported +0.035/0.063/0.078 and +0.032/0.067/0.109.
  - **The exact-EA loss remains.** It is −0.029 to −0.132 in those folds.
  - **The "dose–response" follows the share of below-breakpoint folds**, not the censored fraction.
  - **Real data lack this situation.** The paper itself reports that only 0.1% of records in the median task are indeterminate under CLSI 2026.
  - **Medians are zero.** Even as reported, right 25% has median 0.000 and wins/losses 15/12, and right 40% is inconclusive (CI −0.002 to +0.200; `results/a3/e1_contrasts.csv`).
- **Why it matters:** The paper's main answer to its stated gap ("when the censored likelihood helps") is wrong. It helps only when the panel's upper limit lies below the breakpoint, not "under heavy censoring". Section 3.3 offers a different mechanism (a distorted distribution "near the breakpoint"). The practical recommendation is therefore mis-specified.
- **Fix:** Stratify E1 by limit position relative to the breakpoint, or constrain synthetic limits to lie at or above S and at or below R, as real panels do. Restate the claim as conditional on the limits not bracketing the breakpoint. Revise the abstract, recommendations and Figure 3A.
- **Needs experiment:** y (re-run E1 with realistic limits; a stratified re-analysis of the stored output is a minimum).

### R28-3 — MAJOR — E9 shrinkage magnitudes rest on unidentified interval-likelihood extrapolations; no ground truth
- **Location:** Abstract (−2.8 and −3.6 dilutions); Section 3.4; Figure 3C; Discussion paragraph 3 ("our data show the size of the bias"); recommendations.
- **Evidence:** From `results/a3/e9_family_level.csv` and `results/a3/e9/*.csv`:
  - **Implausible magnitudes.** Interval-likelihood shifts are above 8 log2 dilutions (more than 256-fold) for 31 of 155 families, and the maximum is 18.7. Examples: tet(B) in Salmonella/tetracycline 18.7 and tet(A) 17.5, which would imply MICs of hundreds of thousands of mg/L.
  - **Near-separation.** 22 of the 155 families have at least 90% of carriers right-censored, a configuration in which the Gaussian MLE is barely identified. L2 = 1e-3 in `scripts/a3_determinants.py`, so the penalty is negligible.
  - **Very wide bootstrap intervals.** Median width is 3.9 dilutions; 21 are wider than 10 and the maximum is 30.2.
  - **The mean depends on the tail.** Restricted to families with interval shift ≤ 8, the mean collapse − interval difference is −1.64 (median −1.27), against the headline −2.78.
  - **No estimator is validated.** The two estimators are compared with each other only; there is no simulation with known shifts. The re-censoring design of E1 on exact records could have supplied one.
  - **One shared σ.** The interval model uses a single Gaussian σ for all isolates, although carrier and non-carrier MIC distributions are typically bimodal.
- **Why it matters:** "Collapse moves estimates towards zero" is true by construction (the paper concedes this). The magnitude, "the size of the bias", is not measured: it is the gap between a bounded estimator and an unbounded extrapolation. Calling the interval likelihood "the appropriate tool" for effect estimation is therefore not demonstrated.
- **Fix:** Validate with synthetic censoring of exact records in tasks where carriers have measured MICs, reporting the bias of each estimator against the uncensored truth. Report medians and trimmed summaries. Flag non-identified families (carrier right-censored share ≥ 0.9) and exclude them from the headline. Drop "show the size of the bias".
- **Needs experiment:** y.

### R28-4 — MAJOR — Submission is not author-verified; mandatory back matter is placeholders
- **Location:** Generative AI statement; Data Availability; Author Contributions; Funding.
- **Evidence:** The manuscript contains "[AUTHORS: insert exact model name…]", "Until this sentence is completed by the authors, no human verification has taken place", "[REPOSITORY URL]", "[Zenodo DOI]" and "[CRediT roles…]".
- **Why it matters:** Frontiers requires named authors who are accountable for the content and data that are actually deposited. R28-1 shows that unverified AI-generated interpretation has reached the abstract. Desk-reject grounds on their own.
- **Fix:** Human authors verify and sign. Deposit and cite the archive DOI.
- **Needs experiment:** n.

### R28-5 — MAJOR — Both test sets were reused after corrections; novelty-critical results are not confirmatory
- **Location:** Sections 2.11 and 4 (limitations).
- **Evidence:**
  - 2,675 logged task–method test accesses.
  - The corrected analysis re-ran on test sets already seen.
  - The A1 representation was designed from test-set errors, and its fresh-task confirmation failed.
  - The only claims with an untouched evaluation are those of the first release, which is superseded.
- **Why it matters:** The test sets cannot support confirmatory language. Disclosure does not fix it.
- **Fix:** Obtain a genuinely new evaluation set (for example, submissions after the freeze date of 29 November 2026), or label every test result as exploratory.
- **Needs experiment:** y.

### R28-6 — MODERATE — The abstract mixes test-set and training-CV quantities
- **Location:** Abstract ("lowered balanced accuracy by 0.187 … sample size explained 74% of this loss and the censored labels themselves 0.055"); Discussion paragraph 1.
- **Evidence:** 0.187 is the locked-test penalty (Table 3). The 74% and 0.055 come from training CV, where the penalty is 0.209 (Table 4).
- **Why it matters:** It presents a training-CV decomposition as if it applied to the test result.
- **Fix:** Name the CV penalty and its decomposition separately.
- **Needs experiment:** n.

### R28-7 — MODERATE — E1 scenario labels misstate the censoring actually imposed
- **Location:** Figure 3A x-axis; Table 4; Section 3.3.
- **Evidence:** In `results/a3/e1_contrasts.csv`, realised censored fractions for nominal "both 10/25/40%" are 27%, 42% and 59%; for "right 10%" it is 8%. "40% two-sided" is in fact 59% censored.
- **Why it matters:** Readers map the results onto their own censoring levels using the wrong numbers.
- **Fix:** Label scenarios by realised fraction (already stored) and state the quantile-on-discrete-data issue.
- **Needs experiment:** n.

### R28-8 — MODERATE — Mean-driven reporting of skewed E1 and E9 effects
- **Location:** Section 3.3; Section 3.4; abstract.
- **Evidence:** Right 25% bAcc: mean +0.063, median 0.000, wins/losses 15/12. Both 25%: median +0.004. Right 40% is inconclusive but is folded into "right censoring" in the abstract. E9: see R28-3.
- **Why it matters:** A few tasks with large gains carry the means. A typical task gains nothing.
- **Fix:** Report medians and win/loss counts in the text and abstract. State that right 40% is inconclusive.
- **Needs experiment:** n.

### R28-9 — MODERATE — E1 and E2 hyperparameters were tuned on the same training CV and taken from the interval model for all arms
- **Location:** Section 2.12; `scripts/a3_traincv.py` `best(task,"aft_xgb")`.
- **Evidence:**
  - All arms reuse the aft_xgb configuration (including σ) that was tuned by grouped CV on the full training set, i.e. on the same folds later used for validation.
  - The "collapse" arm uses the interval model's σ rather than the separately tuned `abl_aft_exactified` configuration used in the main analysis.
- **Why it matters:** The validation folds informed tuning, and σ was tuned for one arm. Section 3.3 itself shows that σ drives exact EA, so the comparison of arms is confounded.
- **Fix:** Use nested tuning, or tune each arm separately, or at least run a sensitivity analysis with each arm's own tuned configuration.
- **Needs experiment:** y (cheap, training only).

### R28-10 — MODERATE — RQ2b declared "formally met" through a lenient either-metric rule
- **Location:** Section 3.3 paragraph 4.
- **Evidence:** The rule accepted either bAcc or interval-aware EA. Interval-aware EA counts any prediction beyond a censoring limit as agreeing, which structurally favours the interval model.
- **Why it matters:** The registered success criterion was satisfiable by a metric artefact. The authors already disown the result.
- **Fix:** State plainly that RQ2b is not supported on prespecified grounds. Remove "formally met".
- **Needs experiment:** n.

### R28-11 — MODERATE — Weak independence of the locked test
- **Location:** Sections 2.5 and 4.
- **Evidence:**
  - 64% of locked-test isolates share a BioProject with training isolates, and 52% share a SNP cluster.
  - The locked test of several species comes mostly from one submitter.
  - Inference rests on 7 species, with wide intervals.
- **Why it matters:** "Held-out laboratories" overstates independence. The paper concedes it is close to internal validation.
- **Fix:** Make the external set (1.8% BioProject overlap) primary, or present the locked test as internal.
- **Needs experiment:** n.

### R28-12 — MODERATE — Limited novelty once the mechanism claims are corrected
- **Location:** Introduction; contributions list.
- **Evidence:**
  - Censored or interval regression of MICs is established (Hammel 2003; van de Kassteele 2012; Lipworth 2025).
  - Encodings of censored MICs have been compared (Batisti Biffignandi 2024).
  - "Rules ≈ learners" was reported by Pesesky 2016.
  - The main foil is a non-peer-reviewed Zenodo deposit (Shuaibu 2026).
  - Hammel 2003 is a conference abstract.
- **Why it matters:** After R28-1 to R28-3, the remaining contribution is a careful but largely null benchmark.
- **Fix:** Reframe the contribution as a benchmark and data resource, and engage with peer-reviewed censored-MIC prediction work.
- **Needs experiment:** n.

### R28-13 — MINOR — Section 3.2 contradicts its own heading
- **Location:** Section 3.2.
- **Evidence:** The heading "carry information beyond their number" is followed by "matter mostly by their number".
- **Fix:** Resolve as in R28-1.
- **Needs experiment:** n.

### R28-14 — MINOR — The "plausible reading" mechanism in Section 3.3 is wrong, and the Discussion gives a different one
- **Location:** Section 3.3 paragraph 2; Discussion paragraph 2.
- **Evidence:** See R28-2. The actual mechanism is the collapse mislabelling indeterminate readings when the limit is below the breakpoint, which is what the Discussion's "0.1% indeterminate" remark implies.
- **Fix:** Use one mechanism consistently, and test it.
- **Needs experiment:** n.

### R28-15 — MINOR — The E9 sample is filtered by exact-only estimability
- **Location:** Section 3.4; `scripts/a3_statistics.py` l.109.
- **Evidence:** 221 family estimates are reduced to 155 by requiring at least 5 exact carriers. The selection is not described in Methods.
- **Fix:** Describe the filter, and report all 221 families as a sensitivity analysis.
- **Needs experiment:** n.

### R28-16 — MINOR — Human breakpoints applied to animal and food isolates
- **Location:** Section 2.4.
- **Evidence:** Epidemiological cut-offs (ECOFFs) would be the appropriate reference for these isolates. The point is acknowledged in Section 4 but not tested; no subgroup analysis with ECOFF labels is given.
- **Fix:** Add a sensitivity analysis with ECOFF labels, or restrict to human isolates.
- **Needs experiment:** y.

### R28-17 — MINOR — Several drug–species tasks have clinically questionable labels
- **Location:** Section 4.
- **Evidence:** Clindamycin in S. aureus without inducible-resistance testing; colistin and polymyxin B have no susceptible category under CLSI 2026.
- **Fix:** Flag or exclude these tasks.
- **Needs experiment:** n.

### R28-18 — MINOR — Presentation density
- **Location:** Throughout.
- **Evidence:** Seven research questions and amendments (RQ2a, RQ2b, RQ3, RQ4, A1–A3, E1–E9), many internal method codes, and Table 4 combining nine experiments.
- **Why it matters:** A microbiology readership cannot follow it.
- **Fix:** Consolidate, and move the history to the Supplement.
- **Needs experiment:** n.

## Checklist against real_reviewer_patterns.md
| Pattern | Status |
|---|---|
| A1 censoring and breakpoints | Addressed in detail; but the E1 limits were placed against the breakpoints unrealistically (R28-2) |
| A2 class imbalance | bAcc, VME and ME reported; minority share ≥ 5% filter; adequate |
| A3 reference heterogeneity | Platform shares given, not modelled; acknowledged; partial |
| A4 per-class counts | Table 1 plus Supplementary Table S2; adequate |
| B1 lineage | SNP-cluster-disjoint subset and one-isolate-per-cluster E9 refit; partial (52% share a cluster; R28-11) |
| B2 leakage | Twin removal (E7); adequate as a sensitivity analysis, but test sets were reused (R28-5) |
| B3 site confounding | Per-submitter spread reported (Supplementary Table S7), large; partial |
| C1 external validation | External set exists but had been seen before the corrections (R28-5) |
| C2 metrics beyond accuracy | VME, ME, ECE and EA reported; adequate |
| C3 uncertainty | Species-cluster CIs; adequate, but means are reported for skewed effects (R28-8) |
| C4 split and tuning documentation | Documented; E1 and E2 tuning leakage (R28-9) |
| C5 p ≫ n | Minimum-count filter and regularisation; adequate |
| C6 multiple testing | Holm within families; E9 per-family CIs not corrected (minor) |
| D1 rule baseline | Present; the rule matches the learners |
| D2 null model | Majority baseline present (E3); adequate |
| D3 prior methods | No published tool or model reproduced head-to-head except a re-implemented linear interval regression; partial |
| E1 representativeness | Acknowledged |
| E2 sampling bias | Acknowledged |
| E3 temporal drift | External set confounds drift with new laboratories; acknowledged |
| F1 interpretability | SHAP analysis given; lineage markers flagged |
| F2 overstated mechanistic claims | **Failed**: R28-1, R28-2, R28-3 |
| F3 strain markers | Partly addressed (Section 3.8 SHAP) |
| G1–G3 availability | Placeholders for repository and DOI (R28-4) |
| H1 TRIPOD-style reporting | Largely met |
| H2 clinical overstatement | Mostly restrained |
| H3 novelty | Weak (R28-12) |
| H4 clarity | Poor (R28-18) |
| H5 figures | Legible; Figure 3B title states the reversed claim |

## Scores (1–10)
- Novelty: 4
- Rigour: 4 (the real-data benchmark is careful; the mechanism experiments are flawed)
- Statistics: 4
- Reproducibility: 7 (code and results are committed; I could recompute everything above)
- Clarity: 4
- Journal fit: 6

## Recommendation
**Reject.**

| Severity | Count | Issues |
|---|---|---|
| FATAL | 1 | R28-1 |
| MAJOR | 4 | R28-2, R28-3, R28-4, R28-5 |
| MODERATE | 7 | R28-6 to R28-12 |
| MINOR | 6 | R28-13 to R28-18 |

There are 11 MAJOR or MODERATE issues, so no explanation for fewer than 5 is needed.
