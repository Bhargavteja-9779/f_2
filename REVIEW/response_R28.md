# Response to Reviewer R28 (final rejector)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The review was written against v3. Relevant changes: Deviation D12 (6805d85e2); amendment A4 registered before any run (309acd1a0), with S1/S1b/S2/S5 (f5c3ff672), S3/S4/S6 (85d119702), S7 (cc26a10d3) and S8 (636f52d23); manuscript v4 (c73f17ea1, d323d4bf2); Figure 3 (bb9cb091a).

We thank the reviewer. Status of the four headline objections: the reversed size decomposition is corrected. The E1 gain is now explained and stratified by limit position. The E9 magnitudes now rest on a known-truth simulation. The absence of human verification is unchanged and needs the human authors. Test-set reuse cannot be undone with the existing data; it is stated as a limitation.

Claimed status (for the independent verifier): fixed 6, limitation 2, open 10.

## R28-1 (FATAL)

> The E2 size decomposition is reversed: size explains 26% (0.055/0.209), not 74%; the code computes the complement of the registered formula; this is an undeclared deviation.

**Response:** Corrected and declared as Deviation D12, dated and attributed to the reviews that found it. scripts/a3_statistics.py now computes the registered ratio (L81–90). results/a3/statistics_a3.json gives 0.263 [0.141, 0.360]. The Abstract, Sec 2.12, Sec 3.2, Figure 3B, Discussion and Conclusion state 26%.

*Where:* Abstract; Sec 2.12; Sec 3.2; Figure 3B; Sec 4; Sec 5. *Evidence:* experiments/PREREGISTRATION.md (D12); results/a3/statistics_a3.json (E2); results/A3_DECISION.md. *Commit:* 6805d85e2, bb9cb091a. *Claimed status:* fixed.

## R28-2 (MAJOR)

> The E1 bAcc gain of the interval likelihood arises only in folds where the synthetic upper limit is below the CLSI S breakpoint (+0.21); with the limit at or above S the gain is ~0.

**Response:** Confirmed and adopted (A4/S2). The gain is +0.143 (CI +0.065 to +0.243) where censored readings straddle the breakpoint, and −0.001 (equivalent) otherwise. The Abstract, the Sec 3.3 heading and text, Discussion para 2, the recommendations and Figure 3A now present the gain as conditional on limit position. The text adds that such records are rare in real training data (median task 0.02%).

*Where:* Abstract; Sec 3.3; Figure 3A; Sec 4 paras 2 and 7. *Evidence:* results/a4/statistics_a4.json (S2). *Commit:* f5c3ff672, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R28-3 (MAJOR)

> E9 shrinkage magnitudes rest on unidentified interval MLEs (31/155 >8 dilutions, CI widths up to 30); no ground-truth validation; mean −1.64 when excluding >8.

**Response:** A4/S1 provides the ground truth. In a simulation using each task's design and real panel limits, the interval likelihood was unbiased, and collapse understated shifts by −1.95 where at least half the carriers were right-censored. The Abstract and Conclusion use this magnitude. Sec 3.4 reports the real-data mean and median (−2.78 / −2.10), ridge-bounded fits (−1.41 / −1.01) and identified families only (−2.77). It discloses the 31 estimates above eight dilutions and treats them as lower bounds. The ">8 excluded" mean was not added; the ridge fit is reported instead.

*Where:* Abstract; Sec 3.4; Figure 3C; Sec 4 para 3; Sec 5. *Evidence:* results/a4/statistics_a4.json (S1, S1b). *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* fixed.

## R28-4 (MAJOR)

> No human verification; placeholders for repository URL, DOI, contributions, funding and AI model.

**Response:** Unchanged. All of these placeholders remain in manuscript/build/matter.json, together with the sentence "no human verification has taken place". They need the human authors.

*Where:* Back matter. *Evidence:* manuscript/build/matter.json. *Claimed status:* open (human authors required).

## R28-5 (MAJOR)

> Both test sets were reused after corrections (2,675 accesses); there is no untouched confirmation of the corrected claims.

**Response:** We agree that the corrected analysis is not a fresh confirmation, and the manuscript says so. Sec 2.11: "Because both test sets had been evaluated before, it is a corrected re-analysis, not an untouched confirmation". The Abstract: "both test sets had been evaluated before errors were fixed". Sec 4 limitations: "the corrected analysis is not a fresh confirmation". All isolates in the frozen data set are already assigned to training or to one of the two used test sets, so no untouched data remain within this study. A confirmation would need genome–MIC pairs deposited after the data freeze. The A4 additions do not depend on the test sets for their main conclusions: S1–S6 use training data only, and S7 re-scores stored predictions without refitting. The total logged accesses are now 2,730, itemised in Sec 2.11.

*Where:* Abstract; Sec 2.11; Sec 4 limitations. *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md (A2, A4 test-set policy). *Claimed status:* limitation.

## R28-6 (MODERATE)

> The Abstract applies the training-CV decomposition (0.209) to the test penalty (0.187).

**Response:** Partly addressed; see R24-13. The Abstract now says "In training-set cross-validation, sample size explained 26% of this loss", but "this loss" is still the 0.187 test-set loss. Discussion para 1 has the same construction.

*Where:* Abstract; Sec 4 para 1. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R28-7 (MODERATE)

> E1 nominal censoring fractions misstate the realised ones (both 40% = 59%, both 10% = 27%).

**Response:** Partly addressed. Sec 3.3 now gives realised shares (22% at nominal right 25%, 58% at nominal two-sided 40%) and calls the nominal fractions "only labels". All realised fractions are in results/a4/statistics_a4.json (S2.realised_frac). The Figure 3 legend still says "at 10%, 25% or 40% of records", and Table 4 still uses nominal labels.

*Where:* Figure 3A; Table 4; Sec 3.3. *Evidence:* results/a4/statistics_a4.json (S2); manuscript/build/matter.json. *Claimed status:* open.

## R28-8 (MODERATE)

> Skewed E1/E9 effects are reported by means; right 25% has median 0 (15/12); the inconclusive right 40% is folded into the Abstract.

**Response:** Partly addressed. E9 is now reported with medians as well as means (Sec 3.4). The Abstract no longer folds in the E1 right-censoring scenarios; it reports the limit-position result. E1 is still reported by means only in Sec 3.3 and Table 4.

*Where:* Sec 3.3; Sec 3.4; Abstract. *Evidence:* results/a4/statistics_a4.json (S1b, S2). *Claimed status:* open.

## R28-9 (MODERATE)

> E1/E2 use hyperparameters tuned on the same training CV, and the interval-model sigma, for all arms.

**Response:** Partly addressed; see R24-10. A4/S4 compares interval likelihood and collapse under each of two common configurations. The exact-only, subsample and collapse arms of E1/E2 were not re-tuned separately.

*Where:* Sec 2.12; scripts/a3_traincv.py. *Evidence:* results/a4/statistics_a4.json (S4). *Claimed status:* open.

## R28-10 (MODERATE)

> RQ2b is declared formally met via a lenient either-metric rule favouring interval-aware EA.

**Response:** Not changed. Sec 3.3 keeps the registered verdict: "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met". It adds that, given the cluster interval including zero and the opposite exact-EA result, "we do not read it as support for the censored likelihood". The wording is the same as in v3.

*Where:* Sec 3.3 para 4. *Evidence:* manuscript/rendered/manuscript.md; experiments/PREREGISTRATION.md (section 10). *Claimed status:* open.

## R28-11 (MODERATE)

> The locked test is only weakly independent (64% BioProject, 52% SNP-cluster overlap; few submitters).

**Response:** A4/S7 adds a fully independent locked-test subset (3,334 isolates, 47 tasks), with submitter aliases merged and no shared BioProject or SNP cluster, together with a novel-genotype subset. The censoring conclusions held on both (discard 0.175 and 0.179). The learner-versus-rule comparison reversed: the rule beat the AFT model, −0.056. This is now reported in Sec 3.5, Sec 3.8 and the Discussion.

*Where:* Sec 2.5; Sec 3.5; Sec 3.8; Sec 4. *Evidence:* results/a4/statistics_a4.json (S7). *Commit:* cc26a10d3, d323d4bf2. *Claimed status:* fixed.

## R28-12 (MODERATE)

> Novelty is limited after correcting the mechanism claims; the foil is a non-peer-reviewed deposit.

**Response:** Partly addressed. The Introduction now builds on peer-reviewed censored-MIC work before the deposit, and Discussion para 3 positions the contribution against CRyPTIC and Toussaint. Discussion para 2 still reconciles the main null result against the Shuaibu deposit. Novelty remains for the editor to judge.

*Where:* Sec 1 para 3; Sec 4 paras 2–3. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* d323d4bf2. *Claimed status:* open.

## R28-13 (MINOR)

> The Section 3.2 text contradicts its heading.

**Response:** Fixed with D12. The heading "Censored records carry information beyond their number" now agrees with the text: "Only a minority of this loss is a loss of sample size ... size accounted for 26%".

*Where:* Sec 3.2. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* 6805d85e2. *Claimed status:* fixed.

## R28-14 (MINOR)

> The E1 mechanism is inconsistent and untested between Results and Discussion.

**Response:** The mechanism is now tested (A4/S2) and stated in the same terms in Sec 3.3 and Discussion para 2. A gain appears only where censored readings straddle the breakpoint, because the collapse can then assign the wrong category. The earlier "heavier censoring" explanation was removed from both sections.

*Where:* Sec 3.3; Sec 4 para 2. *Evidence:* results/a4/statistics_a4.json (S2). *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* fixed.

## R28-15 (MINOR)

> E9 is restricted from 221 to 155 families by an undisclosed exact-only estimability filter.

**Response:** Not addressed. Sec 3.4 reports "155 drug-relevant determinant families in 46 tasks" for the real-data comparison and 221 for the simulation and the SNP-cluster check. It does not say why 66 families drop out.

*Where:* Sec 3.4; scripts/a3_statistics.py. *Evidence:* results/a4/statistics_a4.json (S1 n_families 221; S1b n_families 155). *Claimed status:* open.

## R28-16 (MINOR)

> Human clinical breakpoints are applied to animal/food isolates; no ECOFF sensitivity analysis.

**Response:** Not addressed beyond the limitation sentence in Sec 4. An ECOFF sensitivity analysis is feasible and was not run.

*Where:* Sec 2.4; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R28-17 (MINOR)

> Clinically questionable labels (clindamycin without a D-test; polymyxins).

**Response:** NCBI antibiograms do not record inducible-clindamycin (D-test) results, so these labels cannot be corrected from the deposited data. Sec 4 states this as a limitation: "some tasks have clinically imperfect labels, such as clindamycin in S. aureus without inducible-resistance testing". Sec 3.1 notes that CLSI 2026 has no susceptible category for colistin and polymyxin B. Polymyxin testing method (reference broth microdilution versus other methods) is not separately discussed.

*Where:* Sec 3.1; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R28-18 (MINOR)

> Excessive density of RQs, amendments and codes; hard for a microbiology readership.

**Response:** Not fixed. v4 adds A4, S1–S8 and D12–D13.

*Where:* Throughout. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.
