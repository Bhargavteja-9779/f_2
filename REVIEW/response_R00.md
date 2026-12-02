# Response to reviewer R00 (Chief Editor desk check)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 4, Acknowledged as limitation: 0, Disagree: 0, Open (not addressed): 3

## R00-1 (FATAL)

> **Reviewer:** Authors, affiliations, Author Contributions, Funding and repository URL/DOI are unfilled template placeholders

**Response:** Not resolved. The fields are still placeholders in manuscript/build/matter.json: authors "[Author One]1, [Author Two]2*", affiliations "[Department, Institution, City, Country]", Author Contributions "[CRediT roles ...]", Funding "[Funding sources ...]", and the Data Availability Statement still reads "available at [REPOSITORY URL] and archived at [Zenodo DOI]". Only the human authors can fill these in, and the repository has to be deposited before a DOI exists. We list this as a HUMAN item and leave it open.

**Where:** manuscript/build/matter.json (front.authors, front.affiliations, back['Author Contributions'], back['Funding'], back['Data Availability Statement'])

**Claimed status:** Open (not addressed)

## R00-2 (MAJOR)

> **Reviewer:** Publisher's note and Supplementary Material section missing; cited Supplementary Methods (amendment) not supplied

**Response:** Done. The back matter (manuscript/build/matter.json, rendered into manuscript/Final_Manuscript.docx) now has a "Publisher's Note" and a "Supplementary Material" section. That section states that the separate file contains "Supplementary Tables S1–S8, Supplementary Figure S1 and Supplementary Methods containing the registered protocol, its deviations and amendments A1 and A2". The file is manuscript/Supplementary_Material.docx (PDF alongside). We checked that its text includes Supplementary Methods, the Deviations section, Amendments A1 and A2, Tables S1–S8 and Figure S1. Section 2.11 of the manuscript cites the Supplementary Methods for the protocol. Commit hashes and timestamps of the amendments are in the repository history, not in the supplementary file.

**Where:** manuscript/build/matter.json back['Publisher's Note'] and back['Supplementary Material']; manuscript/Supplementary_Material.docx/.pdf

**Claimed status:** Fixed

## R00-3 (MAJOR)

> **Reviewer:** Generative AI statement claims human verification of citations/numbers contradicted by uncited refs, nonexistent Nguyen 2018b, false Campylobacter claim, mislabelled p_holm; no model version; not disclosed in Methods/Acknowledgements

**Response:** Partly addressed; still open.
- Done: the citation errors listed by the reviewer are corrected. Every entry in manuscript/references/references.md is cited in the text, including Elseifi 2026, Kahlmeter and Turnidge 2023, McDermott 2016, VanOeffelen 2021 and CRyPTIC 2024. Weis 2022 and the Paidisetty registration have been removed. "Nguyen 2018b" no longer appears; the text cites Nguyen et al., 2018 and 2019. All 33 DOIs were checked against Crossref/Zenodo (manuscript/references/verification.csv, verified=True for all).
- Done: p-value labels. Tables 3–6 now give p_wilcoxon, p_sign and p_holm in separate columns. p_holm is Holm-adjusted within the preregistered families (scripts/statistics_v2.py; Section 2.10).
- Done: the statement no longer claims human verification. It now ends with a bracketed instruction to the authors to make that statement themselves after completing manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
- Open (human): the exact model name and version is still "[AUTHORS: insert exact model name and version]".
- Open: neither Methods (Section 2) nor the Acknowledgments mention the use of AI, although the policy cited by the reviewer requires it.
- Open: the Campylobacter sentence. Section 3.1 now says disagreement "concentrated where breakpoints had been revised, reaching ... 48% for Campylobacter jejuni and ciprofloxacin (Figure 2C)". results/audit_rq1_by_task.csv gives a CLSI 2026 disagreement of 0.005 for C. jejuni ciprofloxacin. The 48% (results/audit_rq1.json, disagree_by_pair_top) pools deposited EUCAST calls, whose disagreement is 0.794 because EUCAST wild type is now categorised I. Figure 2C plots CLSI calls only (scripts/make_figures.py fig2_audit), so this pair cannot appear there. The sentence still needs correcting.

**Where:** manuscript/build/matter.json back['Generative AI Statement']; Methods (no AI disclosure); Acknowledgments; Section 3.1

**Claimed status:** Open (not addressed)

## R00-4 (MAJOR)

> **Reviewer:** Abstract/Discussion call A1-H1 'confirmed' although preregistered test was non-significant (p_holm=0.055, 15 tasks)

**Response:** Done. The abstract now says "a registered confirmation on 15 further tasks was not significant". Section 3.5 (third paragraph) opens "The registered confirmation of amendment A1 was not significant" and gives the corrected figures: hierarchical vs allele-level AFT +0.013, CI −0.055 to +0.059, Holm p = 0.83. It adds that the result "neither confirms nor refutes the representation effect". The Discussion (paragraph 3) says the fresh-task confirmation "was not significant, so the effect needs confirmation on independent data". The words "confirmed" and "decisive" no longer appear in that sense. The cluster-disjoint subset is no longer used to support A1.

**Where:** Abstract; Section 3.5 para 3; Section 4 para 3; Section 5

**Claimed status:** Fixed

## R00-5 (MODERATE)

> **Reviewer:** Numerical inconsistencies (0.858 vs 0.887; raw p labelled Holm; 16 vs 15 tasks; EA in 'dilutions'); preregistered exact-only EA not reported

**Response:** Done. All numbers in the text are inserted by script from results files (scripts/collect_values.py, scripts/check_numbers.py; values in manuscript/rendered/used_values.json).
- The "0.858 vs 0.887" sentence has been removed.
- p_holm columns now hold Holm-adjusted values within the preregistered families.
- 16 vs 15 tasks: Section 3.5 explains "15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates" (PREREGISTRATION Deviation D8). Section 2.11 still describes the registered set as 16 tasks.
- EA differences are reported as proportions, for example "+0.030" in Section 3.3.
- Exact-only EA is reported. Section 2.9 defines both versions. Section 3.3 gives "mean difference in exact EA against regression was −0.146 (8/44 tasks; Holm p < 0.001), with median exact EA 0.613 against 0.776", and Table 2 has an EA_exact_median column.

**Where:** Sections 3.2-3.5; Table 2 (EA_interval_median, EA_exact_median); Tables 3-6 (p_holm); Section 3.5 para 3; Section 2.9

**Claimed status:** Fixed

## R00-6 (MODERATE)

> **Reviewer:** Similarity check limited to 8-gram vs abstracts; self-overlap and overlap with Paidisetty 2026 OSF registration unassessed

**Response:** Not addressed. REVIEW/similarity_report.md was regenerated for v2 (commit 54a7a168b), but the method is the same: 8-grams against 386 abstracts, with one sentence flagged. No full-text or self-overlap check was done. The Paidisetty 2026 registration has been dropped from the reference list, and no cover letter yet explains how this work differs from it. Our differences from Aselstyne et al. 2026 and Shuaibu 2026 are now stated in the Introduction, paragraphs 3–4 (see R02-1). We expect the journal to run iThenticate on submission, and the authors need to declare any preprint. Left open.

**Where:** REVIEW/similarity_report.md

**Claimed status:** Open (not addressed)

## R00-7 (MAJOR)

> **Reviewer:** Domain soundness problems (EUCAST I pooled as NS, EUCAST systemic breakpoints dropped, rule counts intrinsic genes, inflated EA) make work unsound for review

**Response:** Done. All four points were corrected under Amendment A2 (experiments/PREREGISTRATION.md, "Corrections" (3)–(5)) and every method was re-run (results/runs_v2).
(a) EUCAST I is now on the susceptible side, with EUCAST positive class R: src/bpdrift/experiment.py truth_ns and src/bpdrift/models.py PredBundle.p_ns; Section 2.4.
(b) EUCAST Non-meningitis/Intravenous rows are now used: src/bpdrift/breakpoints.py lookup; Section 2.4.
(c) Intrinsic determinants (blaEC, blaADC, blaPDC, OXA-51 and OXA-50 families, oqxAB) are no longer counted by the rule: src/bpdrift/rules.py; Section 2.7.
(d) EA is reported both interval-aware and exact-only: Section 2.9, Section 3.3, Table 2.
The conclusions changed substantially; Supplementary Table S3 compares v1 and v2. Sub-items not yet addressed are listed under R01-1 (audit wording), R01-5 (cefoxitin mapping) and R01-6 (Salmonella labels).

**Where:** Section 2.4; Section 2.7; Section 2.9; Section 3.3; src/bpdrift/experiment.py truth_ns; src/bpdrift/breakpoints.py lookup; src/bpdrift/rules.py INTRINSIC_FAMILIES; Amendment A2 corrections (3)-(5)

**Claimed status:** Fixed
