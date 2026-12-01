# Review R11: Final rejector (independent attempt to reject)

Manuscript: "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions". Submitted to Frontiers in Microbiology.

My mandate is to find one fatal reason if it exists, verified against code and results, and then to list every real weakness. Every claim below was checked against the repository: `experiments/PREREGISTRATION.md`, `scripts/statistics.py`, `src/bpdrift/*.py`, `results/*.json|csv`, and `data/`.

## Fatal reason

### R11-1 (FATAL): By the authors' own preregistered decision rule the method claim failed, and the headline claims survive only through an undisclosed change to the multiplicity family

**What was preregistered** (`experiments/PREREGISTRATION.md`):
- §8: the primary metric is CLSI 2026 balanced accuracy on the locked test.
- §9: "Holm correction within each RQ family (RQ2: 3 comparisons; RQ3: up to 3; RQ4: 7)".
- §10: "RQ2 supported if AFT beats `reg_exact_xgb` and `abl_aft_exactified` (Holm-adjusted p < 0.05 ...) on the primary metric or on interval-aware EA". "RQ3 supported if AFT beats the stale-edition binary classifiers". "**Failure:** if neither RQ2 nor RQ3 is supported, the method claim fails; the paper will then report the audit and the negative modelling result honestly."

**What the results show:**
- **RQ2 is not supported** on the primary endpoint:
  - Versus reg_exact: median Δ = 0.000, Holm p = 0.063.
  - Versus exactified AFT: Holm p = 0.061.
  - Interval-aware EA on the locked test: Holm p = 0.139 for both comparisons.

  The manuscript concedes this (§3.2: "RQ2 was therefore not supported on the primary endpoint").
- **RQ3 is supported only because of how the code groups the tests.** `scripts/statistics.py:57-59` calls `compare()` separately for each scenario, so Holm is applied within three mini-families. The EUCAST→CLSI scenario contains one comparison and is therefore never adjusted: p_raw = p_holm = 0.0386, the only "significant" RQ3 result (Table 3).
- **With the preregistered family, RQ3 fails.** The preregistered RQ3 family is the three stale-edition tests:

  | Stale-edition test | Raw p |
  |---|---|
  | binary_clsi2020 → CLSI 2026 | 0.131 |
  | binary_harmonised (CLSI 2026) → EUCAST 2026 | 0.605 |
  | binary_eucast2026 → CLSI 2026 | 0.0386 |

  Holm over these three gives a smallest adjusted p of 3 × 0.0386 = 0.116. I recomputed this with statsmodels. The same calculation on the external set gives an adjusted minimum of 0.060.
- **Manuscript and code disagree.** Methods §2.11 itself says p-values were adjusted "within each research question", and RQ3 is one research question. The deviation is not listed under "Deviations" in the preregistration ("(none yet)"), nor in the manuscript.

**Consequence:**
- Neither RQ2 nor RQ3 is supported, so the preregistered failure clause applies: "the method claim fails".
- Yet the title asserts that censoring-aware prediction "transfers across laboratories and breakpoint editions".
- The abstract closes with "Modelling MICs with their censoring ... yields susceptibility predictions that ... remain valid as breakpoints change".
- The Conclusion calls the multi-laboratory, breakpoint and hierarchy elements "decisive".

The secondary analyses the authors fall back on do not rescue the claim:
- **The amendment's primary hypothesis also failed.** A1-H1: AFT-hier vs AFT, p = 0.055 against a registered α of 0.05 (`statistics_A1.json`). It is nevertheless described in the abstract as "confirmed".
- **The MIC-level property the title advertises is worse than the baselines.** It is worse on the preregistered exact-only EA (R11-2).

A preregistered study whose confirmatory claims all fail cannot carry a title and abstract that state the method works. This misrepresentation of the evidence is fatal as submitted. It cannot be fixed by revision without turning the paper into a different one: an audit plus a negative result.

## Major weaknesses

### R11-2 (MAJOR): AFT's MIC predictions are worse than naive baselines on exactly measured MICs, and this preregistered metric is unreported
- **Location:** prereg §8 ("essential agreement ... interval-aware for censored truth, and exact-only subset"); `results/task_level.csv` (ea_exact); manuscript Tables 2 and 4 and Section 4.
- **Evidence (locked-test medians):**

  | Method | Exact-MIC EA (median) |
  |---|---|
  | AFT | 0.551 |
  | censored-as-exact regression | 0.725 |
  | multiclass | 0.670 |
  | majority | 0.674 |
  | AFT trained without censored records | 0.857 |

  - Paired: AFT minus regression −0.097, worse in 41 of 52 tasks, p = 1.6e-6. AFT minus multiclass −0.056, p = 1.2e-4.
  - External set: AFT is worse than the constant majority predictor (−0.097, p = 0.006).
  - The interval-aware EA the paper reports counts any prediction ≤ x+1 as correct for a "≤x" truth (`metrics.py`), and 39% of records are left-censored.
  - Calibration (ECE, computed, unreported): AFT 0.062 versus 0.054 for the binary CLSI 2026 classifier and 0.051 for linear interval regression.
- **Why it matters:** "Carries calibrated MICs that survive breakpoint changes" (Discussion) is contradicted by the authors' own results.
- **Fix:** Report exact-only EA and ECE for every method, and withdraw the MIC-quality claims.

### R11-3 (MAJOR): "Transfers across laboratories" is not tested; held-out "labs" are partner centres of one programme
- **Location:** title; Section 2.5; `data/splits/isolate_splits.csv`.
- **Evidence:**
  - *Salmonella:* training is FDA-CFSAN and FDA (unspecified); the test is FDA-CVM (2,655) and CDC (1,099). These are NARMS partners on harmonised panels, and 86% of test isolates share a SNP cluster with training.
  - *Campylobacter (both species):* the same FDA/CDC/USDA reshuffle.
  - *S. aureus:* the test is one lab (Queensland Health).
  - Groups with more than 50% of a species are forced into training.
  - The Salmonella test fraction is 40%, not the stated "about 20%".
- **Fix:** Use programme-level holdout (NARMS as one unit, WRAIR-MRSN as one unit), or country holdout. Otherwise drop the claim.
- **New experiment needed:** yes.

### R11-4 (MAJOR): The amendment is oversold, and its gain is not specific to the censored likelihood
- **Location:** Abstract; Section 3.6; Table 5.
- **Evidence:**
  - A1-H1: p = 0.055. "Confirmed" rests on a cluster-disjoint subset (p = 0.018) whose median CI spans zero ([−0.0014, 0.055]).
  - Versus the hierarchical binary classifier: mean Δ −0.004 (locked) and −0.010 (external); superiority p = 0.22.
  - n = 15, not 16, without explanation. Four of the fresh tasks rely on one S. aureus test lab.
  - The hierarchical features help binary classification equally, so they are no argument for censored modelling.
- **Fix:** Report A1-H1 as not supported. Present the hierarchy as a generic feature finding.

### R11-5 (MAJOR): Clinical safety; the proposed model is the least safe ML method on very-major errors
- **Location:** Table 2; `results/error_analysis.json`.
- **Evidence:**
  - Median VME: AFT 0.090; regression 0.067; binary CLSI 2026 0.070; multiclass 0.080; gene rule 0.029.
  - Pooled AFT VME: 16.9% in E. coli, 38% in S. aureus.
  - NS isolates without a catalogued determinant are missed 73% of the time.
  - "VME" is redefined as NS→S, with Intermediate folded into NS. Categorical agreement and minor errors are not given, and ISO 20776-2/FDA acceptance limits are ignored.
- **Fix:** Use standard definitions and report error rates at matched operating points.

### R11-6 (MAJOR): The positive "mechanism" evidence is post hoc, uses one of two metrics, does not replicate, and depends on a mis-implemented comparator
- **Location:** Section 3.3; Figure 4; `results/mechanism_censoring.json`; `src/bpdrift/models.py` (`RegExact.fit`); `src/bpdrift/experiment.py` (`exactify`); `src/bpdrift/interpret.py` (`parse_mic`).
- **Evidence:**
  - *The other metric is null and hidden.* "Ambiguity-inducing censoring" has ρ = 0.10, p = 0.46, but the text uses that very split (35 vs 18 tasks; mean 0.052 vs 0.013) without a test.
  - *The right-censoring correlation does not replicate on the fresh tasks.* ρ = 0.27, p = 0.32.
  - *The analysis is not in the preregistration.*
  - *The comparator inflates censored values.* `parse_mic` encodes ">x" as lo = 2x. `RegExact` then adds one step, so ">x" is trained as 4x, contradicting Methods ("> x as 2x"). `exactify` does the same.
  - *"≤x" values are trained as exact even above the breakpoint.* Example: 64 K. pneumoniae imipenem training records of "≤25 mg/L".
  - *The biggest gains coincide with comparator collapse.* Gains of +0.29 to +0.35 (K. pneumoniae imipenem, ertapenem, levofloxacin; E. coli levofloxacin) occur where the comparator collapses. Linear interval regression and the binary classifiers match AFT.

### R11-7 (MAJOR): The portability design cannot demonstrate a practical advantage
- **Location:** Section 3.4; Table 3; `experiment.py: tune()`.
- **Evidence:**
  - *The comparison is against a straw man.* The comparator is a classifier deliberately never retrained. With MICs in hand, retraining costs about 0.5 s; without MICs, AFT cannot be trained at all.
  - *The real comparison is a tie.* Against retrained classifiers, AFT only ties: medians −0.000 and +0.005, 5/6 and 9/7 wins/losses. Non-inferiority margins for these comparisons were not preregistered.
  - *The EUCAST comparator is tuned on the wrong edition.* All hyperparameters are selected on CLSI 2026 balanced accuracy. The "retrained" EUCAST classifier is therefore tuned on the wrong edition (mean 0.787), biasing the EUCAST comparisons toward AFT.
  - *The prose contradicts Table 3.* The text says AFT was "numerically above" the CLSI 2026 classifier; Table 3 shows −0.000 and 5/6.

## Moderate weaknesses

### R11-8 (MODERATE): Hyperparameter search is irreproducible
- `experiment.py:133` seeds configuration sampling with Python `hash()` on strings. PYTHONHASHSEED is set nowhere; I ran it twice and got 767626631 and 691714882.
- AFT and its ablations receive different random configuration draws, which confounds ablation differences of about 0.001.
- The release run was resumed after a code change ("thread fix") and a worker restart. Four task–method units were evaluated twice.

### R11-9 (MODERATE): AMRFinderPlus DB version is confounded with split
- In A. baumannii, 196 of 221 test isolates are on DB 2025-12-03.1 and 731 of 824 training isolates on 2026-08-07.1.
- 2,961 records carry DB 2026-10-29.1, contradicting the stated range of "December 2025 to August 2026".
- This bears on the "unseen allele" diagnosis that motivated the amendment.

### R11-10 (MODERATE): Data validity
- About 1,500 MIC values are off the two-fold series and outside E-test half-steps (25 ×383, 5, 0.025, 19, 9.5, 304). Some plausibly are zone diameters or entry errors.
- Gradient-strip half-steps are forced into (x/2, x] intervals.
- A large share of isolates come from dogs, chickens, pigs and cattle, but all are interpreted with human systemic breakpoints. ECOFFs are not considered.

### R11-11 (MODERATE): Population structure is not addressed
- There is only a subset analysis within a submitter split; Salmonella has only 14% cluster-disjoint test isolates.
- There is no clade- or ST-held-out evaluation and no lineage diagnostics.

### R11-12 (MODERATE): Statistical and reporting errors
- Table 2's p_holm mixes the RQ2 and RQ4 families (0.063 vs 0.313).
- "Median 0.858" is actually a mean; the median is 0.887.
- External balanced accuracy is reported as significant only "before correction", but Holm p = 0.019.
- EA is reported in "dilution" units, though it is a proportion.
- Table 3 labels a value p_holm that the text calls raw p.
- Means and medians are swapped between tables.
- Some results are "significant" while their CIs include zero.
- The test-access count is 1,186 in the text versus 1,341 rows in the log.
- Development CV used 50 tasks, not 53, without explanation.
- The genes-only ablation is filed as an analysis that "favoured the censored model".

### R11-13 (MODERATE): Learning-curve claims are unfair and unidentifiable
- AFT-hier is compared only with comparators that lack the hierarchical features.
- The "laboratory coverage, not model size" inference cannot be drawn when sample size and number of groups change together.

## Minor weaknesses

- **R11-14:** No head-to-head with ResFinder/PointFinder or with prior NCBI/PATRIC MIC models. The rule mapping (`rules.py: DRUG_KEYS`) is hand-built and not described.
- **R11-15:** Per-task S/I/R, censored and indeterminate counts are not in the main text.
- **R11-16:** The temporal set covers only 2025–26 and shares submitters with training.
- **R11-17:** In Figure 3, panel labels collide and values beyond ±0.3 are clipped. Outliers are unlabelled in Figure 4.
- **R11-18:** No TRIPOD(-AI) checklist. The data availability statement and DOI are missing from the manuscript. The preregistration is a commit in the authors' own repository, not an external registry entry.
- **R11-19:** Abstract wording: "consistent improvement" for an 11/4 split with p = 0.055.

## What is genuinely sound (so the rejection is targeted)

- The vocabulary is fitted on training data only.
- Interval categorisation follows the CLSI (≥R) and EUCAST (>R) conventions correctly.
- The AFT step mapping has no off-by-one error.
- The fresh-task evaluation was single-access, per the log.
- The audit (§3.1) is a useful descriptive contribution.

The problem is not a computational bug. It is the gap between the preregistered evidence and the claims.

## Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 3 |
| Statistics | 2 |
| Reproducibility | 5 |
| Clarity | 5 |
| Journal fit | 4 |

## Recommendation

**Reject.** A resubmission could be considered if it is reframed as a data audit with a preregistered negative modelling result, as the authors' own preregistration requires.
