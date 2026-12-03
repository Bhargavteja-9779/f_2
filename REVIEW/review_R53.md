# Review R53: integrity and leakage audit (manuscript v9)

Reviewer role: integrity and leakage auditor. Materials used: REVIEW/kit/ (manuscript.md, supplementary.md, Final_Manuscript.pdf, Supplementary_Material.pdf, tables), code (scripts/, src/, run_all.py), data/ (DATASETS.md, LEAKAGE_AUDIT.md), results/ (including results/test_access_log.csv), experiments/PREREGISTRATION.md with its git history, REVIEW/similarity_report.md, manuscript/references/verification.csv, and read-only git commands. No release evaluation was run. I re-ran only read-only checks on committed files (scripts/check_numbers.py and scripts/similarity_check.py with output to stdout) and a few Crossref look-ups by DOI.

## Summary

The manuscript is unusually open about its history: two test-set evaluations before the corrections, seven amendments, a family of eight contrasts fixed after results were seen, and a test-informed rule. Several basic checks pass. Every number in the main text and the Supplement comes from a placeholder (check_numbers: 0 non-structural numbers in both). The access-log arithmetic adds up (657 + 260 + 212 + 212 + 1,287 + 3 + 44 + 2 + 53 + 106 + 1 + 1 + 6 + 1 + 1 = 2,846). The run directories match the logged units (runs_v2 1,287; runs_a4 53; runs_a7 106). Every v2 unit has seeds 0–9. Tuning seeds come from CRC32. The registered sections 1–12 of the protocol have not been edited since commit 012cb0d8a. The training-only amendment scripts filter `split == "train"`.

Despite that openness, the audit found problems that earlier reviewers missed. The main text never reports a registered family contrast that went against the authors (F6), yet the Abstract and Conclusion state its claim anyway. The Abstract and Conclusion also rest on contrasts outside the family that Methods says covers them. The order of registration and execution cannot be shown for two amendments. Several headline numbers sit on the superseded truth without being labelled. The test-access log is a lower bound with broken provenance. Finally, the submission has no accountable human author and says outright that no human has verified it.

## FATAL findings

### R53-1 Registered family contrast F6 is left out of the text while its claim stays in the Abstract and Conclusion (selective reporting)

Amendment A7/W0 (experiments/PREREGISTRATION.md, commit e81cefe2c, 07:44:25 on 2026-12-03) fixed family F as "contrasts that support claims in Abstract or Conclusion". It defined F6 as "interval − collapse exact EA (locked)". The result (results/a7/statistics_a7.json, `F/F6_interval_minus_collapse_exactEA_locked`) is −0.083, genus CI [−0.228, +0.061], Holm p 0.477, verdict "not established" (Table 8).

- The main text never reports this value. Neither "0.083" nor "F6" appears in manuscript.md; the value appears only in Tables 3 and 8 and in Supplement S4.2.
- Section 3.3 instead reports "The likelihood lowered exact EA by −0.139 (CI −0.223 to −0.054)". This is the training-set cross-validation contrast `W2_sym/interval_minus_collapse|ea_exact` (−0.1388), which is not in family F. The section adds the nested-tuning −0.267.
- On that basis the Abstract ("the likelihood lowered agreement with exactly measured MICs") and the Conclusion ("the likelihood lowered agreement with exactly measured MICs") state as a finding the claim whose registered test is F6.
- Section 2.10 says the family "covers the statements in the Abstract and Conclusion". For this statement the registered contrast failed, and the text swaps in a different, unregistered and unadjusted contrast without saying so.
- Section 3.3 also stresses the external exact-EA difference against regression (−0.190, CI excluding zero), whereas the locked-test value (−0.074, CI including zero) gets less weight.

This is outcome switching at the level of a claim.

Required: report F6 in Section 3.3 next to the CV result, and either remove the exact-EA claim from the Abstract and Conclusion or label it explicitly as not established on the registered test contrast.

### R53-2 No accountable human authorship and an explicit statement that no human verification took place

The Generative AI Statement ends: "Until this sentence is completed by the authors, no human verification has taken place." The model name is a placeholder ("[AUTHORS: insert exact model name and version]"), as are Author Contributions and Funding. The Conflict of Interest and Ethics statements are declared by "the authors", who are not named. The Data Availability Statement gives "[REPOSITORY URL]" and "[Zenodo DOI]". Section 2.13 says the agent "selected the journal and the topic", wrote the code and drafted the text.

Under COPE and Frontiers policy an AI system cannot be an author, and named humans must take responsibility for the data, analyses and citations. As submitted, nobody is accountable for any number or reference, and the data and code are not actually available to the journal. This alone makes the manuscript unpublishable in its current form, whatever its scientific merit.

## MAJOR findings

### R53-3 Abstract and Conclusion claims outside family F, one of them against a test-informed comparator

- Besides R53-1, the Abstract and Conclusion present the independent-isolate contrast "AFT model fell below an AMRFinderPlus rule (−0.046 ...)" (results/a7/r45_descriptives.json `rule.independent_recomputed`: −0.0456, t p 0.020, sign-flip p 0.031). This contrast is outside family F. Registered A7/W0 says family F is the set of contrasts that support Abstract and Conclusion claims, so placing a non-family subset contrast in the Abstract breaches the authors' own multiplicity rule. Saying "outside the correction family" does not cure the breach.
- The comparator was recoded after the first test results had been seen. Table S3 shows the rule's locked-test bAcc moving from 0.845 (v1) to 0.889 (v2), while the AFT model stayed at 0.875 and 0.874. A test-informed comparator biases this contrast towards the rule, and the Abstract does not say so.
- The related-versus-independent paired contrast is given with its t-test p (0.012) but not its sign-flip p (0.0625, `rule.interaction.sf`). For the independent contrast, by contrast, the more favourable sign-flip p is quoted.

### R53-4 The order of registration and execution cannot be shown for amendments A4 and A6

Section 2.12 and S1 say each amendment was "registered before its experiments were run" and that "their commit times precede those of their results". The git history does not support execution order.

- **A4.**
  - Scripts/a4_traincv.py and scripts/a4_e9_sim.py were committed in 4aecbac93 at 05:37:57, before the A4 registration (309acd1a0, 05:41:20, whose message says "before runs").
  - 147 s after registration, f5c3ff672 (05:43:47) commits the full S1 simulation for 53 tasks (results/a4/e9sim/*.csv with 20 replicates each), the S1b ridge re-fit, S2, partial S4 (18 tasks, 20 fits each) and S5 statistics.
  - The same commit adds two scripts not committed before, scripts/a4_e9_real.py and scripts/a4_statistics.py (165 lines).
- **A6.** The registration commit 13e2dd393 (06:38:36) says "next: implement a6_e9_robust.py". Commit cc20c175b, 78 s later (06:39:54), adds the script together with the complete T2 results and a conclusion ("interval vs collapse inconclusive; both biased low").
- No output log (results/a4/e9sim.log, pair.log) records when it was executed.
- A4/S2 is a re-analysis of the E1 results, which had already been seen, so "registered before run" has no confirmatory meaning there.

I do not claim that the runs came before registration. I claim that the evidence offered (commit order) cannot show the order, and that windows of 78–147 s for writing and running new scripts make the claim implausible without execution timestamps.

Required: give execution timestamps (for example, file creation times from the original environment or logged start times), or remove "registered before ... run" for A4 and A6 and describe them as unverifiable.

### R53-5 Headline numbers on the superseded truth are not labelled as such

Section 2.4 says "All primary results use the corrected definition" and lists what remains on the superseded truth: Table 2 error rates and acceptance counts, portability, fresh tasks, three hierarchical learners, and Figure 3B. The following text numbers come from v2 predictions and v2 truth, created before A7 (registered 07:44 on 2026-12-03) and without the A7 QC exclusions (amoxicillin–clavulanate "x/2", trimethoprim–sulfamethoxazole ratio), yet are not on that list:

- Figure 7A and "72% within one dilution" (results/error_analysis_aft_xgb_v2.json, last written in cc26a10d3 at 05:53)
- "47% of very major errors without a catalogue determinant" (same file)
- The per-submitter spread "0.11, widest 0.52" (results/per_submitter_v2.csv, e3df97451, 2026-12-01)
- The human-source subgroup "0.853 vs 0.930" (results/subgroup_human_v2.csv, e3df97451)

The Figure 7 legend calls them "locked test, CLSI 2026" with no truth label. Readers will believe they are corrected-truth numbers.

### R53-6 The test-access log is a lower bound, uses an inconsistent definition of access and breaks code provenance

1. Re-scorings before A4 that read stored test predictions were never logged. These are extra_analyses.py parts errors, subgroups and per-submitter, run at least at 72fb288e1 (2026-11-30, the error analysis that motivated A1), 781801546, and e3df97451 together with the PH1 and PH2 post hoc comparisons. This is disclosed, but the count of 2,846 is still called "logged automatically" and is not presented as a lower bound.
2. The definition is inconsistent. scripts/r45_unreported.py logs an access for reading stored metrics.json files. Several other scripts read stored test metrics and never log: scripts/a7_main_tables.py (D17 states "no test-access row is logged"), scripts/a4_s8_summary.py (which reads the same metrics.json files), scripts/statistics_v2.py, scripts/posthoc_v2.py, scripts/mechanism_censoring.py and scripts/make_tables.py. Either reading test metrics is an access or it is not.
3. Provenance is broken. The row at 10:28:58 cites commit d383fae52, which does not contain scripts/a7_r45_descriptives.py (first committed in db2a72919 at 10:38:21). The row at 11:04:33 cites 5403ae5c6, which does not contain scripts/r45_unreported.py (first committed in 9adb306de at 11:06:32). scripts/access_log.py records `git rev-parse HEAD`, not the code that ran, so the log cannot tie an access to a code version.
4. The six rows logged under D16 carry the logging time (10:13:26) and were reconstructed from the commits that changed results/a7/statistics_a7.json. A run whose output was overwritten before a commit cannot appear. Three of these runs read the V2 release predictions while that release was still in progress, and the access log cannot show what was done with those partial results.

Required: call the total a lower bound, apply one definition of access to every script listed above, and record the hash of the script file in every row.

## MODERATE findings

### R53-7 AI-simulated reviews are called "independent" in the material reproduced in the Supplement

The protocol is reproduced verbatim in Supplementary_Material.pdf. Its amendment A2 is headed "error corrections after independent review" and says "Fourteen independent review rounds (REVIEW/review_R00..R13.md) found errors". These reviews were generated by the same AI system (Section 2.12; AI Statement: "these were not independent human reviews"). The registered text cannot be changed, but the Supplement needs an editorial note at that point. Readers of the protocol alone will otherwise be misled.

### R53-8 The human-source subgroup uses the definition before A4 rather than the registered one

A4/S7(b) restricted the human-source subgroup to host Homo sapiens, excluding companion animals. Section 3.6 instead reports the A2 keyword definition, which includes "clinical/urine/blood" sources and therefore companion animals: 0.853 against 0.930, on the superseded truth. The result on the registered definition appears only in Supplement S4 (AFT minus rule −0.023, 3,451 isolates). The main text should report the registered definition.

### R53-9 Citations were checked for existence only, and the closest prior work cannot be verified

manuscript/references/verification.csv checks DOI metadata (43 rows, all "True"). No check that each source supports the claim made for it is recorded.

- Shuaibu 2026 (Zenodo 10.5281/zenodo.23279195) is the work that defines the paper's novelty gap. Its row is marked verified=True although its own source field says "zenodo.org not reachable from the session-13 environment". I could not reach Zenodo or DataCite either (proxy 403), and Crossref does not index it. The description of its methods in the Introduction cannot be verified.
- Spot checks of claim support:
  - Aselstyne 2026 (bioRxiv): the abstract reports a relabelling swap of up to 19%, which supports the claim. The same preprint also concludes that random cross-validation was a good proxy for clinical performance; that does not affect the use made of it here.
  - Holt 2026 and Elseifi 2026: consistent with the claims.
  - Hammel 2003: a one-page meeting abstract (Clin Pharmacol Ther 73:P24), presented as a published report.
  - Sallam 2025: by its title, a question-style perspective, cited as evidence that labels change.
  - CRyPTIC 2024: two references ("The CRyPTIC consortium, 2024" and "The CRyPTIC Consortium et al., 2024") cannot be told apart in the text.

### R53-10 The similarity report is stale and narrow

REVIEW/similarity_report.md was last written at 54a7a168b (manuscript v2, 2026-12-01). It compares 8-grams only against the 386 titles and abstracts of cited works. I re-ran scripts/similarity_check.py on the v9 text. The body flags only the CLSI-name sentence; the other 30 hits are reference titles and boilerplate. The Supplement flags none. So I found no evidence of overlap, but the report submitted does not describe the current text, and a full-text check (for example iThenticate) has not been done.

### R53-11 Data licences and availability are not stated

- The repository has no LICENSE.
- data/DATASETS.md says NCBI "places no restrictions", which oversimplifies NCBI's disclaimer about submitter rights.
- CLSI breakpoints are copyrighted. They are redistributed here through the AMR R package (GPL-2) and the frozen files without any statement of CLSI or EUCAST terms.
- The manuscript itself names no licence.
- The repository and Zenodo links are placeholders (see R53-2).

### R53-12 Selection optimism in the training-only experiments

scripts/a3_traincv.py `best()` takes the configuration from results/runs_v2/*/tuning.json. That configuration was selected by submitter-grouped 5-fold cross-validation on the same training set. E2, E5, S4 and A5 then score on those same folds (scripts/a4_traincv.py and scripts/a5_editions.py import `best` and `load_task`). This is selection on the evaluation folds. Only W2 has a nested sensitivity analysis. It is not leakage into the test set, but the cross-validated effects that now "carry the title" are optimistic, and the text should say so.

## MINOR findings

### R53-13 Stale cross-references in the material that records deviations

- S1 says the aft_hier_mono ablation and the Brier score are reported in "Section 3.5 and Section 3.6"; they appear only in Supplement S4.
- D16 cites "Methods 2.11", which is now 2.12.
- D17 and D18 cite "Sections 3.5–3.7"; v9 has no Section 3.7.
- A7/W4 required "amendment history and test-access counts stay in Methods". v9 moved the itemised counts to the Supplement and records no deviation for the move.

### R53-14 The error-analysis metric was redefined after its result was seen

Commit cc26a10d3 changed `error_within_1_dilution_of_breakpoint` from 0.669 to 0.717, which is the "72%" in Section 3.6. The A4 "bug fix" was registered, but the text should give both values, since A1 cited the earlier "71%" as part of the motivation.

### R53-15 Results and Discussion disagree on the genus count

Results say the genus mean was "below zero in 6 of 6 genera" (Staphylococcus −8×10⁻⁶). The Discussion says "five of six genera ... level with it in the sixth". Use one wording.

### R53-16 The first release run spanned 14 commits and its logging logic changed mid-run

Between 1aa110ac0 and 60b2370a0 only run_all.py changed: thread environment settings, and the access log moved inside the seed loop. Model code did not change. The change to logging should still be recorded as a deviation, because it changes what one row means.

### R53-17 A registered analysis that used 212 test accesses is not reported

The registered learning curve (212 accesses) is withheld under D5. The results exist (results/learning_curve.csv) and should go in the Supplement, labelled as v1 truth with non-registered comparators, rather than be withheld.

## Checks that passed

- **Number traceability.** The body of manuscript/rendered/manuscript.md is identical to the kit version, and check_numbers.py reports 0 non-structural numbers for the main text and the Supplement. Spot checks of F1–F8, the independent-isolate contrast and the access totals match the results files.
- **Seeds.** Seeds 0–9 are present for every task and method in raw_results_v2.csv (1,280 units). Configuration sampling is seeded by CRC32. Bootstrap and simulation seeds are stated.
- **Splits.** No BioSample appears in more than one split. Submitter groups are disjoint between training and the locked test within each species. Feature vocabularies are fitted on training data. The training-only amendment scripts filter to the training split.
- **Registered protocol.** Sections 1–12 are unchanged since registration. The first release access (05:01:56) follows the registration commit (05:00:32). A1, A2, A3, A5 and A7 results follow their registration commits.
- **Software.** The versions given in the text match requirements.txt and the environment.

## Recommendation

**Reject.**

The paper's scientific claims are already hedged to "hypotheses", but the integrity problems are of a different kind:

1. A registered family contrast that failed (F6) is left out of the Results text while its claim stays in the Abstract and Conclusion, supported by an unregistered contrast (R53-1).
2. The Abstract carries a contrast outside the family against a test-informed comparator, in breach of the authors' own registered multiplicity rule (R53-3).
3. No human has taken responsibility for the work, and the manuscript says so (R53-2).

Beyond these, the evidence offered for "registered before run" does not establish execution order for A4 and A6 (R53-4). Several headline numbers are on the superseded truth without a label (R53-5). The access log is a lower bound with broken code provenance (R53-6).

Most items can be fixed by rewriting text and records; only full-text similarity checking and claim-level citation verification need new work. Even so, a manuscript in which an autonomous agent selected what to report, without human verification, cannot be accepted until named authors verify it and correct R53-1 to R53-6.
