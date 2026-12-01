# Review R00 — Chief Editor desk check
**Journal:** Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy
**Article type claimed:** Original Research
**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"
**Files examined:** REVIEW/kit/manuscript.md, manuscript/Final_Manuscript.docx (converted with pandoc), manuscript/Final_Manuscript.pdf (page 1), journal_selection/author_guidelines.md, REVIEW/similarity_report.md, experiments/PREREGISTRATION.md, results/statistics.json, results/statistics_A1.json, results/raw_results.csv, Table 2/3/5, manuscript/references/verification.csv. Scratch work in /tmp/reviewer_R00/.

## Decision summary
**Desk reject (return as technically incomplete; resubmission possible).** The submission is not complete: authorship, affiliations, Author Contributions, Funding and the data/code repository link are unfilled template placeholders, no Publisher's note or Supplementary Material section is present, and the Generative AI statement makes a verification claim that the manuscript itself contradicts. Under the brief I apply ("desk-reject if anything mandatory is missing"), this alone decides the outcome. Separately from completeness, the scientific content is in scope and the design (preregistration, submitter-held-out test, temporal set, access log) is above average for the field. But the domain-level problems I noticed while checking it (handled in detail by R01) would very likely sink it at review anyway. I list them so the authors can fix them before resubmitting.

## Checklist

| Item | Requirement | Status |
|---|---|---|
| Scope | AMR, resistance prediction, susceptibility testing (section ARC) | **In scope.** Genome-based prediction of MIC and susceptibility, breakpoint drift. |
| Article type | Original Research | Appropriate. It is primary research and includes disconfirming results. |
| Main-text word count | at most 12,000 | **Pass.** About 4,400 words (Introduction to Conclusion, docx). Not stated on the first page as the guidelines require. |
| Abstract | at most 350 words, no citations | **Pass.** 257 words, single paragraph. Contains spin (see E-4). |
| Keywords | 5 to 8 | Pass (7). |
| Authors / affiliations / corresponding author | mandatory | **FAIL.** "[Author One]1, [Author Two]2*", "[Department, Institution, City, Country]", "[email@institution.edu]". |
| Data Availability Statement | mandatory, with repository and link or accession | **FAIL (incomplete).** "available at [REPOSITORY URL] and archived at [Zenodo DOI]". No BioSample accession list or frozen-dataset DOI is reachable by reviewers. |
| Ethics Statement | mandatory | Pass (public, de-identified bacterial data). |
| Author Contributions | mandatory, CRediT | **FAIL.** Template text "[CRediT roles by author initials, e.g. AO: ...]". |
| Funding | mandatory | **FAIL.** Template text "[Funding sources and grant numbers, or: ...]". |
| Conflict of Interest | mandatory | Present (boilerplate). With no named authors it cannot be verified. |
| Generative AI statement | mandatory; name, version, model, source; also disclosed in Methods/Acknowledgements; authors verify citations | **Present but inaccurate and incomplete** (E-3). |
| Publisher's note | required back matter | **FAIL. Absent.** |
| Supplementary Material | section and separate file when cited | **FAIL.** The text cites "Supplementary Methods" (Section 2.13) and Supplementary Tables S1/S2, but the docx has no Supplementary Material section and no supplementary file is in the submission. The kit has only TableS1/S2 .md. |
| Figures | 300 dpi TIFF, individual files, legends at end | Pass (TIFF supplied; legends at end). |
| Line numbers, word/figure/table counts on first page | template requirement | Not visible in the PDF first page; no counts given. |
| References | Harvard, all cited, all in list | **FAIL** (E-5): 6 uncited entries, 1 citation with no matching reference, 1 badly formatted entry. |
| Similarity | iThenticate-level check | Only an author-run 8-gram check against 386 abstracts (E-6). |

## Issues

### R00-1 — FATAL — Mandatory front and back matter is unfilled template placeholder text
**Location:** Final_Manuscript.docx title page; Data Availability, Author Contributions and Funding sections.
**Evidence:** verbatim placeholders: "[Author One]1, [Author Two]2*", "[Department, Institution, City, Country]", "[Corresponding Author], [email@institution.edu]", "[REPOSITORY URL] ... [Zenodo DOI]", "[CRediT roles by author initials ...]", "[Funding sources and grant numbers, or: ...]".
**Why it matters:** Frontiers cannot assign the manuscript, check conflicts of interest or open review without accountable named authors, funding disclosure and contributions. The Data Availability statement does not meet the policy because reviewers cannot reach the data or code.
**Fix:** Complete every field. Deposit the frozen dataset (mic_long_v1.parquet plus the BioSample accession list), splits, code and per-seed results on Zenodo with a DOI, and cite it in the Data Availability statement and in the reference list as a dataset.
**New experiment:** No.

### R00-2 — MAJOR — Publisher's note and Supplementary Material section missing; cited supplementary items not supplied
**Location:** Back matter; Sections 2.9 and 2.13.
**Evidence:** The docx section list goes Data Availability, Ethics, Author Contributions, Funding, Conflict of Interest, Generative AI, Acknowledgments, References, Tables, Figure Legends. There is no "Publisher's note" and no "Supplementary Material". Section 2.13 relies on "a dated amendment (Supplementary Methods)" to establish that the amendment preceded the fresh-set evaluation, and that document is not supplied.
**Why it matters:** The preregistration and amendment are central to the paper's credibility claim ("confirmed on 16 tasks no model had seen"). Reviewers cannot check them from the submission.
**Fix:** Add the Publisher's note. Add a Supplementary Material section. Upload the preregistration and Amendment A1 (with commit hashes and timestamps), Tables S1/S2 and the test-access log summary as supplementary files.
**New experiment:** No.

### R00-3 — MAJOR — The Generative AI statement is inaccurate and does not meet the disclosure policy
**Location:** Generative AI Statement; Methods 2.14; Acknowledgments.
**Evidence:**
(a) The statement says an autonomous agent "was used to assemble and analyse the public datasets, implement and run the models and statistical analyses, generate the figures and tables ... and draft the text". In other words, essentially the whole study. It then says "All datasets, code, numerical results, figures and citations were verified by the authors against the primary sources." This verification claim is contradicted by the manuscript itself:
- The reference list has 6 entries that are never cited (Elseifi et al. 2026; Kahlmeter and Turnidge 2023; McDermott et al. 2016; VanOeffelen et al. 2021; Weis et al. 2022; CRyPTIC 2024).
- "Nguyen et al., 2018b" is cited three times, but the list contains Nguyen 2018 and Nguyen 2019 and no 2018b.
- One entry is formatted "Rohin Paidisetty (2026)".
- Section 3.1 attributes the Campylobacter–ciprofloxacin disagreement to "breakpoint revisions in the sampled period". results/audit_rq1_by_task.csv shows CLSI disagreement of 0.5% for that pair, and the CLSI M45 breakpoint (1/4 mg/L) is identical in every edition from 2020 to 2026 in the breakpoint table the authors used. The 80% figure is an EUCAST-I artefact (see R01).
- Table 2 and Table 3 have a column headed `p_holm` that holds raw p-values in at least two cells. RQ3 EUCAST→CLSI shows 0.039, which is p_raw = 0.0386 in statistics.json; RQ2 external bacc shows 0.019, which is p_raw = 0.0193. The text calls one of these "raw p" and the other "before correction".
(b) The policy asks for name, **version** and model. "Claude Opus ... 2026" gives no version.
(c) The policy (author_guidelines.md) also requires disclosure in Methods and Acknowledgements. Neither mentions AI use.
**Why it matters:** An unverifiable or inaccurate statement about human verification of AI-generated science is an integrity issue, not a formatting one. Responsibility for the content cannot be assessed while the authors are anonymous placeholders.
**Fix:** Name the exact model and version. Add a Methods sentence and an Acknowledgements line. Truthfully describe which outputs humans checked and how. Actually perform the citation and number audit and correct the errors listed above. Consider uploading the agent logs as supplementary material, as the policy permits.
**New experiment:** No.

### R00-4 — MAJOR — The abstract and Section 3.6 call a non-significant preregistered test "confirmed"
**Location:** Abstract ("confirmed on 16 tasks that no model had seen, gave a small but consistent improvement"); Section 3.6 ("we therefore report it as a confirmed but modest gain"); Discussion ("a small, confirmed improvement"); Conclusion ("decisive").
**Evidence:** statistics_A1.json, A1H1_fresh_locked_test: aft_hier vs aft_xgb, n_tasks = 15 (the abstract says 16), 11 wins / 4 losses, p_holm = 0.055, `significant: false`. Only the cluster-disjoint subset reaches p = 0.018, and the preregistration does not name that subset as the A1-H1 endpoint (A1-H1 is "primary metric, fresh locked test"). The preregistered primary hypothesis RQ2 also failed (p_holm = 0.063).
**Why it matters:** Frontiers reviewers judge whether conclusions follow from the data. Calling a failed preregistered test "confirmed" is outcome spin, and the abstract is what readers and indexers see.
**Fix:** State in the abstract that A1-H1 was not significant on its preregistered endpoint (p = 0.055, 15 tasks). Present the cluster-disjoint result as secondary. Remove "confirmed" and "decisive".
**New experiment:** No.

### R00-5 — MODERATE — Internal numerical inconsistencies
**Location:** Section 3.2; Table 2; Table 3; Section 3.4.
**Evidence:**
- Section 3.2 gives "median 0.858 balanced accuracy for the edition-specific classifier". Table 2 gives 0.887.
- The p_holm/raw-p mislabelling described in R00-3.
- Section 3.6 says "16 fresh tasks" but the primary test used 15 tasks, and the reason is not explained.
- Section 3.2 reports "essential agreement by a median of 0.026 dilution". EA is a proportion, not a number of dilutions.
- The preregistration (Section 3, secondary metrics) commits to reporting exact-only EA. The manuscript reports only interval EA. That is selective reporting, and R01 shows it changes the conclusion.
**Fix:** Regenerate every number in the text from results files. Report exact-only EA. Explain the dropped task.
**New experiment:** No.

### R00-6 — MODERATE — The similarity and self-overlap check is inadequate
**Location:** REVIEW/similarity_report.md.
**Evidence:** The check was an author-run 8-gram comparison against 386 *abstracts* only. It did not cover full texts. It did not cover the authors' own public preregistration, repository README or OSF material (self-overlap). It did not cover the closely related OSF registration "Two clocks..." (Paidisetty 2026), which addresses the same question on the same NCBI Pathogen Detection data. The two flagged sentences are trivial, so plagiarism risk looks low, but self-overlap and overlap of ideas are unassessed.
**Fix:** Frontiers will run iThenticate on submission. The authors should declare any preprint (bioRxiv/medRxiv), and the cover letter should explain how this work differs from Paidisetty 2026 and Aselstyne et al. 2026.
**New experiment:** No.

### R00-7 — MAJOR (scientific; for the authors' information on resubmission) — Domain soundness problems that make the work unlikely to survive review as it stands
These were noticed during the desk check and verified in the code. R01 details them.
(a) EUCAST "I" ("susceptible, increased exposure") is pooled with R as "non-susceptible", and VME/ME are computed on that basis. Wild-type Campylobacter, Acinetobacter and P. aeruginosa therefore count as non-susceptible under EUCAST 2026.
(b) The breakpoint lookup (src/bpdrift/breakpoints.py, `sub.site.isna()`) drops EUCAST rows labelled "Non-meningitis" or "Intravenous". As a result EUCAST breakpoints for Enterobacterales ciprofloxacin, ceftriaxone, meropenem and ampicillin are silently treated as non-existent.
(c) The AMRFinderPlus rule baseline counts intrinsic chromosomal genes. blaEC in 100% of E. coli, blaOXA-51-family in 99.8% of A. baumannii, and oqxAB in K. pneumoniae make the rule call every isolate non-susceptible in several tasks (E. coli ampicillin specificity 0.000).
(d) The reported essential agreement credits any prediction beyond a censored limit. On exact (on-scale) MICs the AFT model's pooled EA is 0.822, essentially the same as the majority predictor (0.820) and below censored-as-exact regression (0.899).
**Why it matters at desk:** Together these suggest the main claims (portability across editions, calibrated MICs, the rule comparison) are not yet sound enough for review.
**Fix:** See R01.
**New experiment:** Yes (re-analysis).

## Is it sound enough to send to review?
Not in this form. The completeness failures (R00-1 to R00-3) block it administratively. Fixing them would not be enough: the AI-statement inaccuracy, the spin around non-significant preregistered tests (R00-4) and the domain errors flagged in R00-7 would draw a reject at review. The underlying idea, a public multi-laboratory genome–MIC benchmark with censoring and breakpoint provenance, is in scope and valuable. A corrected resubmission would be welcome.

## Count of MAJOR+MODERATE issues
There are 1 FATAL, 4 MAJOR and 2 MODERATE issues. A desk check is not meant to be a full methodological review, so I have not tried to produce more. R01 covers the domain substance.

## Scores (1–10)
- Novelty: 5
- Rigour: 4
- Statistics: 5
- Reproducibility: 3 (repository and DOI placeholders; supplementary material missing)
- Clarity: 6
- Journal fit: 7

**Recommendation: Reject (desk reject; technically incomplete; encourage resubmission once complete and corrected).**
