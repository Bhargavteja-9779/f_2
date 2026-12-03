# Review R30: Chief Editor desk check
Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy. Manuscript v3: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes". Article type: Original Research.

Access: I followed REVIEW/kit/README.md. I read the kit (manuscript.md, both PDFs, tables, figures), REVIEW/real_reviewer_patterns.md, journal_selection/author_guidelines.md, experiments/PREREGISTRATION.md, results/A6_DECISION.md, results/a4/statistics_a4.json, scripts/a4_statistics.py, scripts/similarity_check.py, REVIEW/similarity_report.md, the repository README, data/SHA256SUMS and the frozen data file. I also opened manuscript/AUTHOR_VERIFICATION_CHECKLIST.md, because the Generative AI statement names it. I did not read STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, or earlier reviews, responses, issue files or author-claims files. I ran no evaluations on the test sets.

## 1. Desk-check summary

| Check | Requirement | Finding |
|---|---|---|
| Scope | Antimicrobials, Resistance and Chemotherapy | Acceptable but partial. The paper is AMR genotype-to-phenotype prediction, but the contribution is mostly statistical methodology (R30-8). |
| Article type | Original Research | Appropriate. |
| Abstract | One paragraph, no citations, ≤ 350 words | 316 words, one paragraph, no citations. **Pass.** |
| Main text | ≤ 12,000 words | About 9,180 words (Introduction to Conclusion, headings excluded). **Pass.** The counts are not stated on the first page (R30-11). |
| Keywords | 5–8 | 8. **Pass.** |
| Display items | – | 7 figures and 7 tables. Table 4 belongs in the Supplement (R30-9). |
| Data Availability | Mandatory, with repository link | **Placeholder** ("[REPOSITORY URL]", "[Zenodo DOI]"). Fails (R30-1). |
| Code availability | Public repository with DOI | **Placeholder.** Fails (R30-1). |
| Ethics | Statement required | Present and adequate (public, de-identified bacterial data). **Pass.** |
| Author Contributions (CRediT) | Mandatory | **Placeholder template text.** Fails (R30-1). |
| Funding | Mandatory | **Placeholder.** Fails (R30-1). |
| Conflict of Interest | Mandatory | Present. **Pass.** |
| Generative AI statement | Name, version, use; authors' verification | **Incomplete.** Model and version are placeholders, and the statement says that no human verification has taken place. Fails (R30-2). |
| Authors and affiliations | Required | "[Author One]", "[Author Two]", "[Department, Institution…]". Fails (R30-1). |
| Plagiarism / self-overlap | – | Low risk on the evidence available (see section 4). |
| Formatting | Line numbers, counts, TIFF/JPEG figures, italic gene symbols | Several deviations (R30-11, R30-14). |

**Desk decision: return without review (desk reject).** The submission is missing mandatory statements: authors, CRediT contributions, Funding, and the Data and Code Availability links. The Generative AI statement itself declares that no human has verified the work. The editorial office cannot send a manuscript to review without an accountable corresponding author. Separately from these administrative failures, the science has three MAJOR problems (R30-3 to R30-5) that would need fixing before any re-submission.

## 2. Issues

### R30-1 — FATAL — Mandatory statements and author information are unfilled placeholders
- **Location:** PDF title page; Back matter (Data Availability, Author Contributions, Funding).
- **Evidence:** Title page: "[Author One]1, [Author Two]2*", "[Department, Institution, City, Country]", "[Corresponding Author], [email@institution.edu]". Data Availability: "available at [REPOSITORY URL] and archived at [Zenodo DOI]". Author Contributions: "[CRediT roles by author initials, e.g. AO: …]". Funding: "[Funding sources and grant numbers, or: …]".
- **Why it matters:** Frontiers requires Data Availability, Author Contributions (CRediT) and Funding statements, plus code deposition for computational work. With these as placeholders the submission is incomplete. No one is identified to correspond with or to hold responsible for the work.
- **Fix:** Name real authors with affiliations and a corresponding author. Give CRediT roles by initials and complete funding information with grant numbers, or an explicit "no funding" statement. Deposit the frozen dataset, splits, code and access log (GitHub plus a Zenodo DOI) and put the real URL and DOI in the text.
- **New experiment:** no.

### R30-2 — FATAL — The Generative AI statement is incomplete, and the work has no human verification or accountability
- **Location:** Generative AI Statement; Section 2.13 (Software); Acknowledgments. The PDF metadata of both files gives Author = "autonomous research agent".
- **Evidence:** "An autonomous research agent built on Claude ([AUTHORS: insert exact model name and version], Anthropic), run … between 29 November and [date] 2026, selected the journal and topic, assembled and analysed the public datasets, wrote and ran the code … and drafted the text." The statement goes on: "Until this sentence is completed by the authors, no human verification has taken place." Every box in the verification checklist it cites (manuscript/AUTHOR_VERIFICATION_CHECKLIST.md) is unchecked. Section 2.13 does not list the AI system, and the Acknowledgements do not disclose it, although the guidelines require disclosure in Methods and Acknowledgements.
- **Why it matters:** Under Frontiers policy, AI cannot be an author. The human authors must state the model name and version and confirm that they have verified the accuracy of data, analyses and citations and checked for plagiarism. The manuscript says outright that no human has done this. The journal cannot review or publish a paper for which no person takes responsibility.
- **Fix:** Human authors must verify the data, code, numbers, figures and every citation. They must then complete the statement (exact model and version, dates, scope of use), add a matching disclosure to the Methods (2.13) and the Acknowledgements, and sign the responsibility sentence. They should also consider uploading the agent's prompts and logs as supplementary material.
- **New experiment:** no. Human verification is required.

### R30-3 — MAJOR — The title and conclusions rest on post hoc analyses and claim more than the real-data evidence shows
- **Location:** Title; final sentence of the Abstract; Section 3.4, second paragraph; Discussion, paragraph 3; Conclusion.
- **Evidence:** Section 2.11 says the analyses "that now carry the title (controlled re-censoring, the size-matched control and determinant shifts) were therefore added after the registered hypotheses RQ2 (on bAcc) and RQ3 had not been supported", and that they were motivated partly by an internal benchmark that rated earlier versions low on novelty. The title says censored MICs "inform … determinant effects". The Abstract concludes that "an interval likelihood reduces, but may not remove, bias in determinant-effect estimates". The support for this is:
  - The S1 simulation draws Gaussian residuals, so the interval model is correctly specified by construction.
  - The A6 T1 simulation uses misspecified residuals; there the interval estimate is itself biased (+0.24 and +0.61).
  - The only real-data test is A6 T2: real exact MICs, censored synthetically. Its registered contrast was inconclusive in all three scenarios (+0.14, CI −0.48 to +0.76; +0.02; +0.42, CI −0.31 to +0.96; results/A6_DECISION.md), and both estimators were biased.

  So on real data the claim that the likelihood "reduces bias" is not shown. What is shown is that collapse is biased.
- **Why it matters:** The registered primary result is that an interval likelihood did not improve susceptibility calls, and that result has been demoted beneath secondary, post hoc findings. A reader who sees only the title and abstract would conclude that the interval likelihood is validated for estimating determinant effects. That conclusion holds only in simulation.
- **Fix:** Retitle around the registered findings. One option: "Keeping censored MICs, not modelling them with an interval likelihood, drives genome-based susceptibility prediction from public data". Restate the last sentence of the Abstract and the Conclusion along these lines: "Collapsing censored MICs understated determinant shifts in every simulation; an interval likelihood was more accurate in simulation but its advantage was not demonstrated on real MICs." In the Abstract, label the determinant-shift and re-censoring analyses as post hoc or exploratory. In Section 3.4, define the sign of the T2 contrast (see R30-15).
- **New experiment:** not needed for the rewording. A real-data check would be needed only to keep the current claim, for example isolates tested on two panels, one of them extended-range, so that the censored readings have measured values.

### R30-4 — MAJOR — The "protocol-registered" claim cannot be verified independently
- **Location:** Section 1, last paragraph ("protocol-registered benchmark"); Section 2.11; Supplementary Methods; Discussion.
- **Evidence:** The PREREGISTRATION.md header reads: "Registered by Git commit (timestamp = proof) … Tag `prereg-v1` … (tag pushes are blocked by the environment)." Amendments A1 to A6 are dated between 29 November and 3 December 2026. The data were accessed on 29 November and A6 is dated 3 December, the day the PDF was built. Every amendment was written
---
[Appended by the orchestrating session, 2026-12-03: the reviewer's output was interrupted while writing R30-4. The text below is the reviewer's own hand-back summary, reproduced verbatim in substance; full issue details are in REVIEW/issues_R30.csv.]

R30-4 MAJOR: "Protocol-registered" is not externally verifiable: registration and amendments A1–A6 are commits in the authors' own Git repository (tag push blocked), all dated 29 Nov–3 Dec 2026.
R30-5 MAJOR: No untouched held-out evaluation remains (2,730 logged test-set accesses plus unlogged pre-A4 re-scoring; rule and hierarchical features test-informed). A new independent test set is needed (needs experiment).
R30-6 MODERATE: Simulated LLM peer review is described in Methods as driving the corrections/amendments; the public README calls it "independent review", contradicting the manuscript.
R30-7 MODERATE: Inference rests on 5–7 species clusters; cluster bootstrap undercovers with so few clusters; exact sign-flip floor p = 0.031 (6 species) / 0.0625 (5); several Campylobacter species means exactly 0.
R30-8 MODERATE: Limited novelty and partial section fit; the robust finding (discarding censored MICs costs accuracy) is expected.
R30-9 MODERATE: Readability: amendment/deviation codes (A1–A6, D1–D14, E1–E9, S1–S8, T1–T2) dominate; Table 4 uses code identifiers.
R30-10 MODERATE: Closest prior work (Shuaibu 2026) is a Zenodo dataset record framing the Discussion; checklist says no human has read it.
R30-11 MINOR: No word/figure/table counts or line numbers; figures RGBA PNG not TIFF/JPEG; Figure 1 text overflow; section order.
R30-12 MINOR: Datasets not cited in the reference list.
R30-13 MINOR: Section 2.3 does not define handling of "≥" and "<" readings (4.5% of records).
R30-14 MINOR: Species and gene names not italicised.
R30-15 MINOR: Sign of the T2 contrast not defined.

Compliance checks passed: abstract 316 words (≤ 350); main text ~9,180 words (≤ 12,000); 8 keywords; Ethics and COI present; data checksums verify; headline counts match frozen data (417,895 records, 30,444 isolates, 58.0% censored); similarity check flags one standard phrase (journal should still run iThenticate).

Scores: novelty 4, rigour 5, statistics 5, reproducibility 6, clarity 4, journal fit 6.
Recommendation: Reject (desk reject; return without review).
