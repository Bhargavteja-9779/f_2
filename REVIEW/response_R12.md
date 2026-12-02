# Response to Reviewer R12 (research integrity)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 8, limitation 1, open 5.

## R12-1 (FATAL)

> Registered A1-H1 (aft_hier > aft_xgb, fresh locked test) failed (Holm p=0.055) and A1-H2 superiority vs hierarchical binary failed (mean diff -0.004), yet the abstract, Sec 3.6, Discussion and Conclusion report a 'confirmed' and 'consistent' improvement; violates prereg Sec 10

**Response:** Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." The words "confirmed" and "consistent" are no longer used for A1 in the Abstract, Sec 3.5, Discussion or Conclusion. The Conclusion credits the features only with the post hoc main-task result, and the Discussion says the effect "needs confirmation on independent data".

*Where:* Abstract; Sec 3.5; Sec 4; Sec 5. *Evidence:* tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R12-2 (FATAL)

> Manuscript and DOCX report 1,186 test-set accesses; the log has 1,341 (manuscript_values.json says 1341); learning-curve test evaluations continued after the manuscript commit; 4 duplicate v1 units and 6 accesses without results undisclosed; 'single release run' was 3 invocations

**Response:** Sec 2.11 now reports all 2,628 logged accesses by purpose, including the 212 learning-curve accesses. The number is generated from results/test_access_log.csv by collect_values.py, so text and log cannot diverge. PREREGISTRATION.md D1 discloses the three invocations and the four duplicated units, and the Supplementary Material reproduces the protocol with its deviations. Not itemised in the manuscript: accesses that produced no stored result.

*Where:* Sec 2.11; PREREGISTRATION.md D1. *Evidence:* results/test_access_log.csv; results/manuscript_values.json. *Claimed status:* fixed.

## R12-3 (FATAL)

> RQ3 Holm family split per scenario (statistics.py L57-59) against prereg Sec 9; under the registered family min Holm p=0.116 so RQ3 is unsupported, yet 'better when moving to CLSI' is claimed; 'numerically above' the 2026 classifier is false (median -0.0003, 5/6); superiority hypothesis re-framed as equivalence in the title

**Response:** statistics_v2.py applies Holm to all stale-edition comparisons in one family (Sec 2.10). The per-scenario split is recorded as deviation D2 and superseded. RQ3 is reported as not supported (Sec 3.6), and "numerically above" and "better when moving to CLSI" were removed. The title no longer makes a portability claim. Non-inferiority against the retrained classifier is reported as a non-inferiority result only (Sec 3.4).

*Where:* Sec 2.10; Sec 3.6; Figure 5; Table 5; PREREGISTRATION.md D2. *Evidence:* scripts/statistics_v2.py; tables/Table5_portability.md. *Claimed status:* fixed.

## R12-4 (FATAL)

> Selective presentation: learning curve used the weakest comparators (reg_exact, binary_harmonised) instead of the registered 'two strongest' (linear_interval, binary_deposited) and added aft_hier post hoc without a label; Fig 6B and the '63%' statistic silently drop the rank-3 n_tokens feature (top-10 in 41/53 tasks; 60.4% with it kept)

**Response:** Partly addressed. The learning curve, with its non-registered comparators, is no longer reported (Sec 2.12; D5). Figure 6B is replaced by a 53-task distribution. Still open: the SHAP share in Sec 3.7 and Figure 6C ("59% of the SHAP mass of the ten leading features") is computed after removing the determinant-count feature `N:n_tokens` (scripts/collect_values.py), which is among the ten leading features in 45 of 53 tasks (results/shap_top10_aft_hier_v2.csv). Neither the text nor the caption says so.

*Where:* Sec 2.12; Sec 3.7 para 3; Figure 6C caption. *Evidence:* scripts/collect_values.py; results/shap_top10_aft_hier_v2.csv. *Claimed status:* open.

## R12-5 (FATAL)

> Deviations section still '(none yet)'; censoring-mechanism analysis (Sec 3.3, Fig 4) is exploratory and unregistered but appears in the abstract as confirmatory; registered items not run or reported (abl_aft_hier, error analysis by submitter, SHAP vs published effects, memory, EUCAST RQ1, per-task CIs)

**Response:** The Deviations section now lists D1–D8. The mechanism analysis is exploratory (D3; Sec 2.12) and absent from the Abstract. Of the registered items: abl_aft_hier is fixed and reported (Sec 3.5); errors by submitter (Sec 3.7; Table S5); memory and prediction time (Table S6); per-task CIs (Table S2). SHAP versus published effects is declared not done (Sec 2.12; D6) and the learning curve is declared not repeated (D5). Sec 2.12 separates prespecified, post hoc and exploratory analyses.

*Where:* PREREGISTRATION.md 'Deviations' D1–D8; Sec 2.11; Sec 2.12; Supplementary Methods. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R12-6 (FATAL)

> Generative AI statement claims all data, numbers and citations were verified by the authors, but authors, contributions and repository fields are placeholders; the 5.5-h autonomous pipeline and the uncaught errors show no human verification; reference 'verification' was DOI resolution only

**Response:** The unsupported claim was removed. The Generative AI statement now describes what the autonomous agent did (data, code, analyses, figures, simulated review, drafting). It says that "every reference was checked against Crossref or Zenodo records" (metadata checks, not checks of content support), and it leaves "[AUTHORS: before submission, state here that you have verified …]" for the humans, with a checklist in AUTHOR_VERIFICATION_CHECKLIST.md. Human verification has not happened yet. The model version, authors and contributions remain placeholders.

*Where:* Generative AI Statement; Author Contributions (manuscript/build/matter.json). *Evidence:* manuscript/build/matter.json; AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open.

## R12-7 (MAJOR)

> Fresh confirmation set not independent: 67% (564/842) of its locked-test isolates are in the v1 locked test whose allele composition motivated A1; 'no model had seen' overstates; Sec 2.5 'external set never used for any decision' contradicted by A1

**Response:** Sec 2.11 now says: "Because both test sets had been evaluated before, it is a corrected re-analysis, not an untouched confirmation, and the fresh task set is not independent of the first locked test (its locked-test isolates overlap)." PREREGISTRATION.md A2 gives the overlap ("67% of its test isolates are in the main locked test"). The claim that the external set was "never used for any decision" no longer appears.

*Where:* Sec 2.11; PREREGISTRATION.md Amendment A2 'Runs'. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R12-8 (MAJOR)

> Means reported as medians (0.858 is a mean, Table 2 median 0.887; AFT-hier 'median 0.827' is mean_prop); EA reported in 'dilution' units; check_numbers.py accepts any number found anywhere in the values JSON, so it cannot catch mislabelled statistics

**Response:** Statistics are labelled by the placeholder that produces them, e.g. Table 2 bacc_median vs bacc_mean and the text "mean difference" vs "median". EA differences are proportions. check_numbers.py no longer searches the values file for a match. It requires every number to come from a placeholder (marked render) and re-renders placeholders to detect stale text. Correct labelling still depends on the placeholder key chosen in manuscript/source/manuscript.md, which a script cannot check.

*Where:* Whole text; scripts/check_numbers.py. *Evidence:* scripts/check_numbers.py; manuscript/rendered/manuscript_marked.md; results/manuscript_values.json. *Claimed status:* fixed.

## R12-9 (MODERATE)

> statistics.py first committed after the first locked-test access and edited after results; run_all.py access logging changed mid-release; reads of stored test predictions for downstream analyses are not logged

**Response:** Partly addressed. The A2 analysis plan, with families and tests, was written into PREREGISTRATION.md Amendment A2 in the commit that preceded the A2 run (24f91a62b). However, scripts/statistics_v2.py was committed at 16:19:17 UTC, about 30 s after the first A2 test access (16:18:47 in results/test_access_log.csv). This was hours before the run completed and before any result was summarised, but it is still after first access. Post hoc analyses (PH1/PH2) are labelled as computed "from stored predictions without new test-set access" (Sec 2.12). Reads of stored predictions are still not logged, and the manuscript does not say so.

*Where:* Sec 2.11; Sec 2.12. *Evidence:* results/test_access_log.csv; scripts/statistics_v2.py (git history). *Claimed status:* open.

## R12-10 (MODERATE)

> Six listed references never cited (McDermott, CRyPTIC, Kahlmeter, Elseifi, VanOeffelen, Weis); Nguyen 2018a/b vs 2018/2019 mismatch; Paidisetty entry malformed and its overlap with this study not discussed; verification only checks that DOIs resolve, not that sources support the claims

**Response:** See R09-9. All listed references are cited; uncited and malformed entries were removed. scripts/verify_refs.py now checks title, year and authors against Crossref (or Zenodo) and writes manuscript/references/verification.csv. Whether each source supports the sentence citing it has not been checked by a script. This is left to the human author checklist (AUTHOR_VERIFICATION_CHECKLIST.md), and we do not claim it is done.

*Where:* References; in-text citations. *Evidence:* manuscript/references/references.md; manuscript/references/verification.csv; scripts/verify_refs.py. *Claimed status:* fixed.

## R12-11 (MODERATE)

> AMRFinderPlus calling-DB versions vary by isolate (2025-12 to 2026-08) and likely by submission date, while the rule and hierarchy use 2026-10-29.1; possible temporal and unseen-allele confound

**Response:** See R10-10. Sec 4 Discussion: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change."

*Where:* Sec 4 (external set). *Evidence:* data/derived/pd_genotypes.csv.gz. *Claimed status:* limitation.

## R12-12 (MINOR)

> Similarity screen covers abstracts only (354 of 386 records have abstracts), not full texts

**Response:** Not addressed. The similarity screen (scripts/similarity_check.py, run by `make paper`) still compares the manuscript with the retrieved literature records' abstracts, not full texts. A full-text plagiarism check should be run by the authors or the journal.

*Where:* REVIEW/similarity_report.md; scripts/similarity_check.py. *Evidence:* REVIEW/similarity_report.md. *Claimed status:* open.

## R12-13 (MINOR)

> No licence stated for the released frozen data and code; CLSI/EUCAST breakpoint terms not addressed; NCBI disclaimer simplified

**Response:** Not addressed. The repository has no LICENSE file, and the manuscript does not state licences for the released frozen data and code or address CLSI/EUCAST breakpoint terms of use. The authors need to choose licences before archiving (same placeholder as the repository URL/DOI).

*Where:* Repository root (no LICENSE); Data Availability Statement. *Evidence:* README.md; manuscript/build/matter.json. *Claimed status:* open.

## R12-14 (MINOR)

> '16 fresh tasks' but all A1 tests use n=15 (S. aureus linezolid drops out) without explanation

**Response:** Sec 3.5: "15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates"; PREREGISTRATION.md D8; Abstract: "15 further tasks".

*Where:* Abstract; Sec 3.5; PREREGISTRATION.md D8. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.
