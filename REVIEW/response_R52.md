# Response to Reviewer R52 (final rejector)

Manuscript version answered: the state at commit 1ee337b3d (cycle-5 author-mode commits 8d3200667 to 1ee337b3d). Quotations come from manuscript/rendered/manuscript.md. No test data were accessed for this response.

Claimed status (for the independent verifier): fixed 5, limitation 8, open 8.

## R52-1 (FATAL)

> No real-data contrast established; MDE 0.256 exceeds every observed effect; test sets consumed; comparator/estimand/family post hoc; needs new untouched confirmation

**Response:** This cannot be fixed without new data. The manuscript now states it directly:
- Abstract: "only the simulation contrast passed, and it describes the simulation design rather than real data ... These are hypotheses for confirmation on independent data".
- Sec 4: "no real-data contrast was established after correction for multiple contrasts".
- Sec 2.10 gives the minimum detectable effect: "0.256 bAcc at the first Holm step ... so most contrasts are reported as not established for lack of power rather than because an effect was excluded".
- Sec 2.12 covers the consumed test sets and the post hoc analyses ("a corrected re-analysis, not an untouched confirmation"). Sec 2.10 says the family and the estimand were fixed after results were seen. Sec 2.12 and Sec 4 call the rule test-informed.

No new confirmation was run.

*Where:* Abstract; Sec 2.10; Sec 2.12; Sec 4 para 1 and limitations; Sec 5; Table 8. *Claimed status:* limitation.

## R52-2 (MAJOR)

> Independent locked subset differs systematically from related isolates (EUCAST, Vitek, USA, DB version); composition unreported; relatedness interpretation confounded

**Response:** Fixed in commit 5cdeeb1ff.
- Sec 3.5 now reports the composition: "57% of their locked-test records were tested under EUCAST and 52% on automated systems, against 4% and 1% for related isolates; 12% against 88% came from the USA, and 12% against 53% were genotyped with the most common AMRFinderPlus database version".
- It adds a stratified estimate: "Within CLSI-tested records from non-automated methods, the difference was −0.056 (CI −0.149 to +0.037; 32 tasks, 3 genera), similar in size but not established, so independence of training cannot be separated from laboratory, country, testing standard and genotyping version".
- The Abstract adds: "the independent isolates came mostly from laboratories outside the USA using EUCAST or automated testing, so this gap cannot be attributed to independence alone".
- All values match results/a7/c5_independent_strata.json.

Not reported: the complementary EUCAST-or-automated stratum, which in that file is +0.005.

*Where:* Abstract; Sec 3.5 para 2. *Evidence:* results/a7/c5_independent_strata.json. *Claimed status:* fixed.

## R52-3 (MAJOR)

> Abstract/Conclusion state the likelihood lowered exact-MIC agreement as fact though F6 is not established; −0.139 is from CV outside the family

**Response:** Fixed in commit 8d3200667.
- Abstract: "the likelihood agreed less often with exactly measured MICs in training cross-validation, but the registered test-set contrast was not established (−0.083, CI −0.228 to +0.061)".
- Sec 3.3: "In cross-validation the likelihood lowered exact EA by −0.139 (CI −0.223 to −0.054), a contrast outside the correction family; the registered test-set contrast (F6, locked test) was −0.083 (CI −0.228 to +0.061; Holm p 0.477; Table 8) and was not established".
- Sec 4 and Sec 5 also say "not established on the test set".

*Where:* Abstract; Sec 3.3 para 1; Sec 4 para 2; Sec 5. *Evidence:* results/a7/statistics_a7.json. *Claimed status:* fixed.

## R52-4 (MAJOR)

> Abstract says registered censored-likelihood hypothesis not supported, but the registered rule was met (Holm p 0.002)

**Response:** Fixed in commit 8d3200667. The Abstract now reads: "Its decision rule for the censored likelihood was met only through interval-aware essential agreement (Holm p = 0.002), a metric that favours predictions near panel limits, and not on balanced accuracy". Sec 1, Sec 2.12 ("after the registered likelihood hypothesis had been met only on interval-aware essential agreement") and Sec 5 use the same wording. Sec 3.3 states that the rule "was formally met".

*Where:* Abstract; Sec 1 para 5; Sec 2.12; Sec 3.3 para 3; Sec 5. *Evidence:* results/V2_DECISION.md. *Claimed status:* fixed.

## R52-5 (MAJOR)

> Selective reporting of lab-clustered bootstrap: F4 CI +0.0007 to +0.047 excludes zero but not reported; text says no difference detected

**Response:** Fixed in commit 0f6240834. Sec 4 para 1 now reports the interval and its implication: "although a sensitivity bootstrap resampling test laboratories within genera gave an interval just above zero on the locked test (+0.0007 to +0.047; external set −0.036 to +0.042), so a small advantage of the AFT model over the classifier is possible". The Abstract and Sec 3.2 headings use "not established".

Residual wording: the same Sec 4 sentence still begins "against it no difference was detected (+0.020 ...)". Sec 3.2 para 2 does not repeat the laboratory-bootstrap F4 interval.

*Where:* Sec 4 para 1; Abstract; Sec 3.2. *Evidence:* results/a7/labboot.json. *Claimed status:* fixed.

## R52-6 (MAJOR)

> VME/ME, acceptance counts, portability, Fig 3B decomposition and hierarchical confirmation on superseded truth; 'missed resistance twice as often' not re-scored

**Response:** Partly re-scored in commit 933ee27b3.
- VME/ME and acceptance counts are now on the corrected truth in Sec 3.5 (rule VME 8.2%, AFT 10.9%; acceptance 4/3/7 of 53).
- The "twice as often" claim is replaced. Sec 4 now reads "missed resistance more often than the rule (pooled VME 10.9% against 8.2% under the corrected truth, a difference not established at the genus level)".
- Portability, the Figure 3B decomposition and the fresh-task hierarchical confirmation remain on the superseded truth. They are listed and labelled in Sec 2.4, Sec 3.6 ("remain on the superseded truth"; "15 tasks, superseded truth") and the Table 6 and Figure 3 captions.

*Where:* Sec 2.4; Sec 3.5 para 3; Sec 3.6; Sec 4 para 4; Table 2, Table 6 and Figure 3 captions. *Evidence:* results/a7/c5_safety_v7.json. *Claimed status:* limitation.

## R52-7 (MAJOR)

> No accountable human author or verification; authors, contributions, funding, model name and URL/DOI placeholders; AI-generated simulated reviews drove amendments

**Response:** The human-only items are unchanged (manuscript/build/matter.json, front and back matter). The role of the simulated reviews is disclosed in Sec 2.12 and Sec 2.13 and in the Generative AI Statement ("these were not independent human reviews").

*Where:* Back matter; Sec 2.12; Sec 2.13. *Claimed status:* open (HUMAN).

## MODERATE and MINOR

- **R52-8 (MODERATE), limitation.** Sec 4 limitations: "in 4 of 53 tasks at least 30% of training records had no CLSI 2026 category ... (up to 67% for Escherichia coli with levofloxacin, where 89% of the categorised records were non-susceptible while the uncategorised ones ... were all deposited as susceptible)". Task selection was not redone.
- **R52-9 (MODERATE), limitation.** Unweighted classifiers at 0.5 are disclosed (Sec 2.8), as is the E. coli–cefotaxime enrichment (Sec 3.6). Class-weighted classifiers are listed as not run (Sec 4). There is no prevalence-shift correction.
- **R52-10 (MODERATE), open.** The minimum detectable effect is still computed from the observed SD of the same contrast (Sec 2.10). There is no design-stage power analysis.
- **R52-11 (MODERATE), limitation.** Sec 2.10 para 2: the genera share laboratories, the intervals are "probably too narrow", and verdicts depend on the test (t, wild cluster bootstrap, sign-flip). Sec 4 says the same.
- **R52-12 (MODERATE), limitation.** No ST- or phylogeny-aware split. Sec 3.6 says count features "predict susceptibility only as long as the population structure of the training data holds", and Sec 4 says the count features partly encode the genotyping pipeline.
- **R52-13 (MODERATE), open.** No per-task R/S/indeterminate counts in the main text, no reliability plot, no TRIPOD(-AI) checklist. ECE is still on the superseded truth.
- **R52-14 (MODERATE), limitation.** The rule's coding dependence is in Sec 3.5 (0.874/0.838/0.829). The A8 training-tuned rules did not change the comparison (Sec 3.5). The CEPHALOSPORIN and uncertain-mutation drug keys are unchanged.
- **R52-15 (MODERATE), limitation.** Sec 4: testing methods not modelled, human breakpoints applied to animal and food isolates, amoxicillin–clavulanate "tested by two incompatible methods", clindamycin without inducible testing. The x/2 readings are still used as training targets.
- **R52-16 (MINOR), open.** Sec 2.8 still says "metrics were averaged over seeds", while Sec 3.5 and the Table 2 caption describe seed-averaged predictions.
- **R52-17 (MINOR), open.** The Figure 3 caption labels panel B "superseded truth" and says axis labels give the realised share. The panel itself (scripts/make_figures.py, title "B  Discarding censored MICs") carries no superseded-truth label.
- **R52-18 (MINOR), open.** Sec 2.5 still reads 64%. results/manuscript_values.json gives 0.643 (locked_test@bioproject_acc). The reviewer's 64.9% recomputation was not reconciled.
- **R52-19 (MINOR), open.** src/bpdrift/interpret.py still maps deposited "susceptible, increased exposure" to I. It was not changed.
- **R52-20 (MINOR), fixed.** Sec 1 marks Shuaibu (2026) as a non-peer-reviewed deposit whose manuscript could not be accessed and is cited only as described in the deposit record.
- **R52-21 (MINOR), open.** Sec 3.3 still interleaves superseded and corrected, family and non-family, and registered and post hoc results.
