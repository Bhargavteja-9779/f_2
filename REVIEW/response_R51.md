# Response to Reviewer R51 (handling editor)

Manuscript version answered: the state at commit 1ee337b3d (cycle-5 author-mode commits 8d3200667 to 1ee337b3d). Quotations come from manuscript/rendered/manuscript.md. The only new analysis for this round is Amendment A8 (training data only, results/a8/statistics_a8.json); no test data were accessed.

Claimed status (for the independent verifier): fixed 4, limitation 11, open 12.

## R51-1 (FATAL)

> No accountable human authors or verification: author contributions, funding, repository URL, DOI and AI model are placeholders; AI statement says no human verification has taken place; agent chose topic and journal

**Response:** These are human-only items and are unchanged. The placeholders remain in manuscript/build/matter.json, and so does the sentence "no human verification has taken place". Sec 2.13 discloses that the agent "selected the journal and the topic". Only the authors can fix any of this.

*Where:* Back matter; Sec 2.13. *Claimed status:* open (HUMAN).

## R51-2 (FATAL)

> No untouched confirmation: 2,846 test accesses, test-informed rule and features, post hoc analyses, estimand and family; amendments driven partly by a novelty benchmark; needs frozen evaluation on new independent data

**Response:** This cannot be fixed with the data at hand, because both test sets have been consumed. The limitation is stated throughout:
- Abstract: "This is a corrected re-analysis: both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards ... These are hypotheses for confirmation on independent data".
- Sec 2.12: "a corrected re-analysis, not an untouched confirmation"; "The corrected AMRFinderPlus rule was introduced after the first test results had been seen and is therefore test-informed"; "2,852 task–method accesses in total ... the count is therefore a lower bound".
- Sec 2.10 says the family and the genus-level estimand were chosen after results had been seen. Sec 2.6 says the hierarchical features are test-informed.
- Sec 2.12 names the benchmark as a motivation for amendments.
- Sec 1 names CABBAGE (Dickens et al., 2025) as a resource for an independent test.

No new independent data set was evaluated.

*Where:* Abstract; Sec 1 (last two paragraphs); Sec 2.10; Sec 2.12; Sec 5. *Evidence:* results/test_access_log.csv (2,852 data rows). *Claimed status:* limitation.

## R51-3 (MAJOR)

> Abstract says registered likelihood hypothesis not supported, but the registered rule is met; family called registered though fixed post hoc

**Response:** Fixed in commit 8d3200667.
- The Abstract now reads: "Its decision rule for the censored likelihood was met only through interval-aware essential agreement (Holm p = 0.002), a metric that favours predictions near panel limits, and not on balanced accuracy". Sec 1 and Sec 5 say the same.
- Sec 2.10 states when the family was fixed: "The family was fixed after all but the simulation contrast had been seen at task or species level". Sec 2.10 also says the genus-level approach "was adopted after results had been seen" (Deviation D15).

One residual point: Sec 3.3 says the rule was "formally met in the original analysis on the superseded truth". It does not say whether the task-level test is also met under the corrected truth.

*Where:* Abstract; Sec 1 para 5; Sec 2.10; Sec 3.3 para 3; Sec 5. *Evidence:* results/V2_DECISION.md. *Claimed status:* fixed.

## R51-4 (MAJOR)

> Double standard: Abstract and Conclusion state likelihood lowered exact EA although F6 not established; out-of-family independent-subset result headlined

**Response:** Fixed in commits 8d3200667 and 5cdeeb1ff.
- Abstract: "the likelihood agreed less often with exactly measured MICs in training cross-validation, but the registered test-set contrast was not established (−0.083, CI −0.228 to +0.061)".
- Sec 5: "lower agreement with exactly measured MICs, seen in cross-validation, was not established on the test set".
- Sec 3.3 reports F6 with "Holm p 0.477; Table 8".
- The independent-subset result remains in the Abstract. It is labelled "outside the correction family" and qualified: "this gap cannot be attributed to independence alone".

*Where:* Abstract; Sec 3.3 para 1; Sec 5; Table 8. *Claimed status:* fixed.

## R51-5 (MAJOR)

> Six equally weighted, non-independent genera; S. aureus degenerate in F6; task weighting changes F3 and F6; observed-power reasoning; needs pre-specified mixed-effects analysis

**Response:** Partly addressed in commit 77ed06c8d.
- Table 8 gains a task-weighted column.
- Sec 2.10 states: "Staphylococcus contributes two tasks, and in F6 one of them had only a few exactly measured MICs, so its genus difference is near zero by construction. With tasks weighted equally instead, F3 was −0.012 rather than −0.002 and F6 −0.143 rather than −0.083 (Table 8); no conclusion changes, but the size of the exact-EA difference depends on this choice."
- Sec 2.10 para 2 discloses that genera are not independent ("12 of the 50 locked-test submitter groups ... supplied 77% of locked-test isolates ... the genus-level intervals are probably too narrow").

Not done: the mixed-effects analysis. A pre-specified one is impossible now, and a post hoc one was not run. The power paragraph still derives the minimum detectable effect from the observed SD (Sec 2.10 para 2, "0.256 bAcc").

*Where:* Sec 2.10; Table 8; Sec 4 limitations. *Evidence:* results/a7/statistics_a7.json; tables/Table8_amendment_A7.csv. *Claimed status:* limitation.

## R51-6 (MAJOR)

> VME/ME, acceptance counts, ECE/Brier, portability, A1 confirmation and Fig 3B on superseded truth; Table 2 mixes columns; Fig 3B 0.209 vs 0.170; re-score from stored predictions

**Response:** Partly re-scored in commit 933ee27b3.
- VME/ME and acceptance counts are re-scored under the corrected truth in Sec 3.5: "the rule had the lower pooled very-major-error rate on the locked test (8.2%, 95% CI 7.8% to 8.7%) and the higher major-error rate (6.2%), against 10.9% (10.4% to 11.5%) and 2.0% for the AFT model ... only 4 of 53 tasks met conventional acceptance limits ... with the AFT model, 3 with the binary classifier and 7 with the rule". Source: results/a7/c5_safety_v7.json.
- The Table 2 caption now says its VME/ME/acceptance/ECE columns are on the superseded truth and points to Sec 3.5.
- Everything not re-scored is listed and labelled in Sec 2.4: "the error rates and acceptance counts of Table 2, breakpoint portability, the fresh-task confirmation of hierarchical features, three hierarchical learners and the shared-configuration decomposition of Figure 3B". Sec 3.2 explains the 0.209 vs 0.170 difference as a shared-configuration, superseded-truth decomposition.
- Still on the superseded truth: ECE, Brier and portability. Their re-scoring needs categorical truth under several editions.

*Where:* Sec 2.4; Sec 3.2 para 3; Sec 3.5 para 3; Sec 3.6 para 1; Table 2 caption; Figure 3 caption. *Evidence:* results/a7/c5_safety_v7.json. *Claimed status:* limitation.

## R51-7 (MAJOR)

> Not interpretable clinically: bAcc with I lumped as NS; no per-drug CA/VME/ME/minor errors with R counts and CIs; AFT VME 7.7% vs rule 3.6%; 5/53 tasks; external rule ME 23%; absent from Abstract

**Response:** Only partly addressed. Sec 3.5 now gives pooled corrected-truth VME and ME with CIs, the external VME (5.9% rule vs 11.5% AFT) and the acceptance counts. Sec 2.9 explains the ME convention for I.

Not done:
- There is no per-drug table of CA/VME/ME/minor errors with resistant counts.
- The external rule ME (22.6% in results/a7/c5_safety_v7.json) is not reported.
- No error rate or acceptance count appears in the Abstract.

*Where:* Sec 2.9; Sec 3.5 para 3. *Claimed status:* open.

## R51-8 (MAJOR)

> Task panel clinically unrepresentative ...; human breakpoints applied to animal/food isolates; enrichment sampling

**Response:** The task panel follows the training-only selection rules in Sec 2.5. It was not changed, because adding tasks would require new test accesses. The issues are disclosed:
- Sec 4 limitations: "Human clinical breakpoints were applied to animal, food and environmental isolates ...; some labels are clinically imperfect, such as clindamycin in S. aureus without inducible-resistance testing".
- Sec 2.4 caveats the Salmonella gentamicin/cefoxitin tasks and gives a sensitivity analysis without them (commit 1b9853be9).
- Sec 3.6 describes the E. coli–cefotaxime enrichment ("93% of training records were non-susceptible").
- Table 1 shows P. aeruginosa with 0 main tasks.

Not stated: the explicit absence of mecA–oxacillin, P. aeruginosa and Salmonella fluoroquinolone tasks.

*Where:* Sec 2.4; Sec 2.5; Sec 3.6 para 3; Sec 4 limitations; Table 1. *Evidence:* results/a7/c5_salmonella_sens.json. *Claimed status:* limitation.

## R51-9 (MAJOR)

> Locked test mostly related to training; rule advantage on independent isolates outside family and confounded; six AMRFinderPlus DB versions differ, no re-genotyping; no lineage diagnostic

**Response:** Disclosed in several places:
- Sec 2.5: "only 948 locked-test and 2,290 external isolates were independent of training ... The locked test is therefore a split by submitter group within species, not a test on unseen laboratories".
- Sec 2.2: "genotypes had been called with 6 AMRFinderPlus database versions, which differ between splits; we used the deposited calls and did not re-genotype".
- Sec 3.5 gives the composition of the independent subset and the CLSI non-automated stratum (−0.056, CI −0.149 to +0.037, not established).
- Sec 4: "it resembles internal validation more than its name suggests"; "AMRFinderPlus 4.2.5 had genotyped 29% of training isolates, 50% of locked-test isolates and 1% of external isolates".
- The independent-subset contrast is labelled outside the correction family in the Abstract and in Sec 3.5.

Not done: re-genotyping and a lineage diagnostic.

*Where:* Sec 2.2; Sec 2.5; Sec 3.5 para 2; Sec 4 limitations. *Evidence:* results/a7/c5_independent_strata.json. *Claimed status:* limitation.

## R51-10 (MAJOR)

> Rule comparator is the authors' own test-informed mapping; no comparison with ResFinder/PointFinder, native AMRFinderPlus calls or published genome-to-MIC models

**Response:** Partly addressed. Amendment A8/C1 tuned the rule on training folds only (fold-chosen and pruned codings). Sec 3.5 reports that this "did not change the comparison" (AFT minus tuned rules +0.002 and +0.001). Sec 2.7 states that the rule is "our own mapping", and Sec 2.12 and Sec 4 call it test-informed. Sec 4 lists "comparison with published tools such as ResFinder or k-mer MIC models" among the controls not run. No external tool was run.

*Where:* Sec 2.7; Sec 3.5 para 2; Sec 4 limitations. *Evidence:* results/a8/statistics_a8.json. *Claimed status:* limitation.

## R51-11 (MAJOR)

> Tuning confounds: re-censoring uses shared AFT-tuned configuration; σ tuned on bAcc; same 12-config budget despite extra AFT hyperparameters; seed 0 only; inner CV uses k=min(5, submitters), not 5-fold as stated

**Response:**
- The factual error is fixed in commit 9b18e0c5b. Sec 2.8 now reads "5-fold cross-validation grouped by submitter ... (with fewer folds, one per submitter, in the 5 tasks with fewer than 5 training submitters; at least 3)".
- The shared configuration is disclosed in Sec 3.3 para 2: "on the real censoring, the choice of shared configuration moved the likelihood's bAcc gain from +0.028 to +0.001, so synthetic gains may partly reflect tuning". The Figure 3 caption says the same.
- σ tuned on bAcc is disclosed in Sec 3.3 para 3.

Not addressed: the equal 12-configuration budget despite the AFT model's extra hyperparameters, and the single tuning seed. No re-tuning was run.

*Where:* Sec 2.8; Sec 3.3 paras 2–3; Figure 3 caption. *Evidence:* src/bpdrift/experiment.py inner_folds; commit 9b18e0c5b. *Claimed status:* limitation.

## R51-12 (MAJOR)

> Constant modal predictor beats every AFT variant on exact EA and portability gives no advantage, undercutting the MIC-prediction rationale; not in Abstract

**Response:** Reported in the body but not in the Abstract.
- Sec 3.3 para 3 gives the constant comparison (locked −0.074, CI −0.403 to +0.256; external −0.243, CI −0.446 to −0.040; Holm p 0.138). It also gives the stronger A8 rule-call baseline (0.684 vs 0.576 cross-validated exact EA) and concludes "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model".
- Sec 4 states "breakpoint portability, the original motivation for predicting MICs, offered little on these data".
- The Abstract and Conclusion do not mention the constant predictor or the lack of a portability advantage. An earlier Abstract sentence on F8 is no longer present.

*Where:* Sec 3.3 para 3; Sec 3.6 para 1; Sec 4 paras 2 and 4. *Claimed status:* open (missing from the Abstract).

## R51-13 (MAJOR)

> Thin contribution and poor clarity: dense internal labels, stacked hedges, mixed inferential frames; should be a short audit and negative-results report

**Response:** The paper is reframed as an exploratory, corrected re-analysis. The title is "an exploratory re-analysis", and the Abstract, Sec 1 and Sec 5 present the findings as hypotheses. Sec 1 states what is not new ("We therefore do not introduce the censored likelihood"), and Sec 3.4 and Sec 4 present the attenuation as known ("What this study adds is an illustration of the attenuation ... not a measurement of it").

The structural request was not carried out. Internal labels remain in the main text and legends (F6, A3, A7, A8, W3, D17, v2). The text was not shortened, and hedges remain stacked (for example Sec 3.3 and Sec 3.5).

*Where:* Title; Abstract; Sec 1; Sec 3.3; Sec 3.5; Figure captions (manuscript/build/matter.json). *Claimed status:* open.

## MODERATE and MINOR

- **R51-14 (MODERATE), limitation.** Sec 4: "it is not a test of temporal drift"; "its Campylobacter and Salmonella parts each come from a single submitter"; 66% vs 7% EUCAST.
- **R51-15 (MODERATE), open.** The Sec 4 practice hypothesis still says interval-likelihood estimates should be "read as lower bounds". Sec 3.4 says the estimates are not identified, but the hypothesis was not revised.
- **R51-16 (MODERATE), open.** The prevalence-threshold results are reported (Sec 3.2: −0.035; Sec 3.5: −0.027, 6 of 6 genera; non-inferiority lost). They are absent from the Abstract, and there is no threshold-free or ME-matched VME comparison.
- **R51-17 (MODERATE), open.** The ±0.02 margin is not justified, and there is no VME margin (Sec 2.10).
- **R51-18 (MODERATE), limitation.** Platform shares are reported and "the method was not modelled" (Sec 2.2); Sec 4 says "testing methods could not be modelled". No stratification was run.
- **R51-19 (MODERATE), open.** There is no audit of VMEs without a determinant. The 47% (Sec 3.6) is still on the superseded truth and unlabelled.
- **R51-20 (MODERATE), fixed.** Sec 2.12: "Simulated peer reviews, generated by the same AI system that assisted the analysis ... these reviews and an internal benchmark ... motivated seven amendments". Sec 2.13 says the same. The verbatim protocol still says "independent review" (see R53-7).
- **R51-21 (MODERATE), limitation.** Sec 3.6 and Sec 4: the features are test-informed and their "registered confirmation failed, so we do not recommend them as a default". There is no clean re-confirmation.
- **R51-22 (MODERATE), limitation.** Sec 3.1 states "records resampled", and that colistin/polymyxin B disagreement is definitional ("no susceptible category"). There is no clustered CI and no overall figure without colistin.
- **R51-23 (MODERATE), open.** No TRIPOD(-AI) checklist and no per-task R/S/censored/indeterminate table in the main text.
- **R51-24 (MINOR), open (partial).** The 5-fold statement is corrected in Sec 2.8. Still present: 16 vs 15 fresh tasks (Sec 2.6 vs Sec 3.6) unexplained, F7 50 tasks (Table 8) vs 53 (Sec 3.4), and 52 tasks in Figure 3B. The P. aeruginosa 0 main / 6 A1 tasks are unexplained.
- **R51-25 (MINOR), fixed.** Sec 1 describes Shuaibu (2026) as "a data deposit whose accompanying manuscript we could not access, so its methods are cited only as described in the deposit record". The DOI prefixes and Tamma years were not re-verified in this round.
- **R51-26 (MINOR), open.** Brier is only in the Supplement on the superseded truth, and the probability semantics are not explained.
- **R51-27 (MINOR), open.** Figure legends are still long and contain internal codes.
