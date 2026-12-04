# Response to Reviewer R53 (research integrity)

Manuscript version answered: the state at commit 1ee337b3d (cycle-5 author-mode commits 8d3200667 to 1ee337b3d). Quotations come from manuscript/rendered/manuscript.md. No test data were accessed for this response.

Claimed status (for the independent verifier): fixed 2, limitation 2, open 13.

## R53-1 (FATAL)

> Registered family contrast F6 never reported in the main text; Abstract and Conclusion still claim the likelihood lowered exact-MIC agreement, supported by the unregistered CV contrast (outcome switching)

**Response:** Fixed in commit 8d3200667.
- F6 is now reported in Sec 3.3: "the registered test-set contrast (F6, locked test) was −0.083 (CI −0.228 to +0.061; Holm p 0.477; Table 8) and was not established". The CV contrast is labelled "a contrast outside the correction family".
- Abstract: "the likelihood agreed less often with exactly measured MICs in training cross-validation, but the registered test-set contrast was not established (−0.083, CI −0.228 to +0.061)".
- Conclusion: "lower agreement with exactly measured MICs, seen in cross-validation, was not established on the test set".
- The Sec 3.3 heading reads "lower exact-MIC agreement was seen in cross-validation but not established on the test set".
- Sec 2.10 adds the task-weighted F6 (−0.143).

*Where:* Abstract; Sec 3.3 heading and para 1; Sec 2.10; Sec 5; Table 8. *Evidence:* results/a7/statistics_a7.json. *Claimed status:* fixed.

## R53-2 (FATAL)

> No accountable human authorship; model name, contributions, funding, URL and DOI placeholders; COI and ethics declared by unnamed authors; agent selected topic and journal

**Response:** These are human-only items and are unchanged (manuscript/build/matter.json). Sec 2.13 discloses that the agent selected topic and journal.

*Where:* Back matter; Sec 2.13. *Claimed status:* open (HUMAN).

## R53-3 (MAJOR)

> Abstract and Conclusion rest on contrasts outside the Holm family (independent-isolate −0.046 against a rule recoded after test results were seen); interaction contrast reports t p (0.012) but omits sign-flip p (0.0625)

**Response:** Only partly addressed.
- The Abstract now leads with the family result ("only the simulation contrast passed") and with F6. It labels the independent-isolate contrast "outside the correction family" and adds the testing-domain caveat.
- Sec 3.5 and Sec 5 label the subset analyses as outside the family and unadjusted. Sec 2.12 and Sec 3.5 state that the rule was recoded after test results were seen.
- Sec 3.5 now gives the sign-flip p of the independent-isolate contrast and its tie-adjusted variant ("exact sign-flip p 0.031 ... counting it as a tie ... 0.062").

Not done:
- The interaction contrast in Sec 3.5 still reports only the t-test ("−0.041 (CI −0.067 to −0.015, p 0.012)"). The sign-flip p of 0.0625 in results/a7/r45_descriptives.json (rule.interaction.sf) is omitted.
- Sec 2.10 still says the family "covers the statements in the Abstract and Conclusion", although the Abstract and Conclusion contain an out-of-family contrast.

*Where:* Abstract; Sec 2.10; Sec 3.5 para 2; Sec 5. *Evidence:* results/a7/r45_descriptives.json. *Claimed status:* open.

## R53-4 (MAJOR)

> Registration-before-run cannot be shown for A4 and A6 (scripts committed before or seconds after registration; outputs without execution timestamps)

**Response:** This cannot be repaired retrospectively, so it is disclosed in commit 9d9d40d60. Sec 2.12: "For amendments A4 and A6 the analysis scripts were committed before or within minutes of the registration and the outputs carry no run timestamps, so the history cannot prove that these analyses were not run before they were registered."

Not changed: the Supplement S1 sentence "their commit times precede those of their results". It is literally true but omits this caveat.

*Where:* Sec 2.12. *Claimed status:* limitation.

## R53-5 (MAJOR)

> Headline numbers on the superseded (v2) truth and computed before A7 QC presented unlabelled as current: Fig 7A (72%), 47% VMEs without determinant, per-submitter spread 0.11/0.52, human subgroup 0.853/0.930; Section 2.4's list omits them

**Response:** Not addressed. Sec 3.6 para 3 still presents these numbers without a superseded-truth label:
- "72% occurred within one dilution of the susceptible breakpoint (Figure 7A)"
- "47% of its very major errors"
- "median within-task range ... 0.11, widest 0.52"
- "median bAcc 0.853 for AFT ... (0.930)"

The list of superseded results in Sec 2.4 does not include them, and the Figure 7 caption has no superseded label. Commit 933ee27b3 re-scored only VME/ME and acceptance counts.

*Where:* Sec 2.4; Sec 3.6 para 3; Figure 7 caption; Table S7. *Evidence:* results/error_analysis_aft_xgb_v2.json, per_submitter_v2.csv, subgroup_human_v2.csv (unchanged). *Claimed status:* open.

## R53-6 (MAJOR)

> Test-access log is a lower bound: unlogged re-scorings, inconsistent access definition, wrong commit citations, retroactive rows

**Response:** This cannot be repaired retrospectively, so it is disclosed in commit 9d9d40d60. Sec 2.12: "Test-set accesses were logged automatically (2,852 task–method accesses in total), although some re-scorings of stored predictions were logged only retrospectively or not at all, and reading stored test metrics was logged by some scripts and not by others; the count is therefore a lower bound". The count of 2,852 equals the number of data rows in results/test_access_log.csv.

Not done: the two log rows that cite commits not containing the accessing script were not corrected, and the access definition was not unified across scripts.

*Where:* Sec 2.12; Supplement S1. *Evidence:* results/test_access_log.csv. *Claimed status:* limitation.

## MODERATE and MINOR

- **R53-7 (MODERATE), open.** The verbatim protocol in the Supplementary Material (built from experiments/PREREGISTRATION.md) still says "error corrections after independent review" and "Fourteen independent review rounds", with no editorial annotation. S1 itself says "simulated peer review".
- **R53-8 (MODERATE), open.** Sec 3.6 still reports the A2 keyword-based human subgroup (0.853 vs 0.930) instead of the registered A4/S7(b) Homo sapiens definition.
- **R53-9 (MODERATE), open.** Shuaibu is now described in Sec 1 as an unread deposit. manuscript/references/verification.csv still marks it verified, with "zenodo.org not reachable". The Hammel (meeting abstract), Sallam (perspective) and CRyPTIC 2024 references are unchanged. No claim-support check was done.
- **R53-10 (MODERATE), open.** REVIEW/similarity_report.md was not regenerated, and no full-text originality check was done.
- **R53-11 (MODERATE), open.** No licences are stated, and the CLSI redistribution terms are not addressed. The repository URL and DOI are HUMAN placeholders.
- **R53-12 (MODERATE), open.** The optimism of non-nested training-CV experiments (E1, E2, E5, S4, A5) is not acknowledged. Only the A7 reduced nested sensitivity analysis is reported (Sec 2.11, Sec 3.3).
- **R53-13 (MINOR), open.** Supplement S1 still points to "Section 3.5 and Section 3.6" for aft_hier_mono and Brier. The PREREGISTRATION D16–D18 cross-references are unchanged.
- **R53-14 (MINOR), open.** Only the redefined 72% value is reported (Sec 3.6). The earlier 0.669 is not given.
- **R53-15 (MINOR), fixed.** Sec 3.5 says "below zero in 6 of 6 genera (in Staphylococcus by a negligible amount, so level with the rule ...)". Sec 4 says "fell below the rule in five of six genera and was level with it in the sixth". The two now agree.
- **R53-16 (MINOR), open.** Deviation D1 describes three invocations of the release run, but there is no deviation for the change to the access-logging logic in run_all.py during the run.
- **R53-17 (MINOR), open.** The learning curve is still withheld (Supplement S1; Deviation D5).
