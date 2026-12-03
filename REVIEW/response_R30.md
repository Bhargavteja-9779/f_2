# Response to Reviewer R30 (Chief Editor desk check)

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 59751c892, which includes the v7 corrections from the response audit: D14 counts and relaxed H3, the ME definition, exploratory headings, the 3.8 subset wording). The review was written against v6 (manuscript/source/manuscript_v6.md). Relevant changes since v6 come from amendment A7, registered before any A7 run (e81cefe2c): V1 binary-truth fix and amoxicillin–clavulanate/SXT QC (f378ae254), re-scoring (c508ce774); V2 CLSI-label classifiers refitted on corrected labels (results/runs_a7); V3 genus → test-laboratory bootstrap (64b914afc); W0 genus-level inference with Holm over F1–F8 (results/a7/statistics_a7.json key F); W1 discard-penalty direction; W2 own-tuned configurations (nested tuning incomplete); W3 non-circular determinant simulation; W4 A5 re-run and reporting fixes; manuscript v7 (5fa169941, 528e3c53d, eec84501d, de82003d6, 77ad438b6).

We thank the editor for a thorough desk check. v7 makes the substantive changes asked for. The title and Abstract now present the study as an exploratory re-analysis. Inference uses six genera with Holm correction over a fixed family. AI use is disclosed in Section 2.13 and in the Acknowledgments. Several items are still open. Some need the human authors (by-line, CRediT, Funding, repository/DOI, AI model/version and the verification sentence). Others are format and readability work we have not done (Table 4, italics, line numbers, RGB figures, dataset citations, the ≥/< coding, the T2 sign convention).

Claimed status (for the independent verifier): fixed 1, limitation 3, open 11.

## R30-1 (FATAL)

> Submission is an unfilled template: author names, affiliations, corresponding author, CRediT contributions, Funding, repository URL and Zenodo DOI are bracketed placeholders; mandatory statements (Author Contributions, Funding, Data/Code Availability) are effectively missing

**Response:** Not resolved. These items can only be supplied by the accountable human authors. manuscript/build/matter.json still contains "[Author One]1, [Author Two]2*", bracketed affiliations, "[Corresponding Author]", the CRediT and Funding templates, and "[REPOSITORY URL]" / "[Zenodo DOI]" in the Data Availability Statement. All of these remain unticked in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md, section A.

*Where:* Title page; back matter (Data Availability, Author Contributions, Funding). *Evidence:* manuscript/build/matter.json (front, back); manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* none. *Claimed status:* open (human authors required).

## R30-2 (FATAL)

> Generative AI statement incomplete (model name/version and end date are placeholders) and itself states that no human verification has taken place; AI selected topic and journal, ran analyses and wrote the text; no accountable human author; AI not disclosed in Methods/Software or Acknowledgements as required

**Response:** Partly addressed.
- **Done:** v7 discloses AI use in Methods. Section 2.13 says the analysis code, statistical scripts and text "were produced by an autonomous agent built on a large language model (Claude, Anthropic ...), which also generated the simulated review rounds of Section 2.11; it selected the journal and the topic". The Acknowledgments now say "Generative AI (an autonomous agent built on Claude, Anthropic) was used to design and run the analyses and to draft the text".
- **Still open:** The Generative AI Statement keeps "[AUTHORS: insert exact model name and version]", "[date] 2026" and the sentence "Until this sentence is completed by the authors, no human verification has taken place". The checklist is unticked. There is still no accountable human author, and the agent cannot supply one.

*Where:* Section 2.13 (changed); Acknowledgments (changed); Generative AI Statement (unchanged). *Evidence:* manuscript/rendered/manuscript.md (2.13); manuscript/build/matter.json (back: Generative AI Statement, Acknowledgments); manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* de82003d6, eec84501d. *Claimed status:* open (human authors required).

## R30-3 (MAJOR)

> Title and abstract conclusion are built on post hoc analyses added after the registered hypotheses failed; 'censored MICs inform determinant effects' and 'an interval likelihood reduces bias' rest on simulations in which the interval model is correctly or nearly specified, while the only real-data check (A6 T2) was inconclusive

**Response:**
- **Title:** The title no longer states a finding. It is now "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis".
- **Abstract framing:** The Abstract states that "the registered hypotheses on the censored likelihood and on breakpoint editions were not supported, both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards". It ends with "these are hypotheses for confirmation on independent data". The Conclusion says the same.
- **Determinant-effect simulation:** The claim now rests on the A7/W3 simulation, whose truth comes from no fit. Shifts are uniform on 0–10 dilutions with sub-additive (epistatic) combination, submitter offsets are N(0,1), and residuals are resampled empirically, so the interval model's mean and residuals are both misspecified. In families with at least half of carriers right-censored (208 families, 50 tasks), the collapse bias was −2.44 dilutions (−3.25 to −1.64) and the interval bias +0.10 (−0.54 to +0.75). The absolute-error advantage was 1.46 dilutions (genus t-CI 0.88 to 2.03; Holm p 0.010; results/a7/statistics_a7.json F7).
- **Real-data check:** The Abstract and Section 3.4 state that this advantage "was not reproduced when real exact MICs were censored synthetically" (A6 T2: +0.14, CI −0.48 to +0.76).
- **Wording:** The claim "an interval likelihood reduces bias" no longer appears as a general statement. The Abstract and Conclusion recommend reading collapsed or exact-only estimates as lower bounds, as a hypothesis.

*Where:* Title; Abstract; Section 1 last paragraph; Section 3.4 paras 1 and 3; Section 4 para 3; Section 5. *Evidence:* results/a7/statistics_a7.json (W3, F.F7); results/a7/w3_family_level.csv; scripts/a7_e9_sim.py; results/a6/statistics_a6.json (T2). *Commit:* e81cefe2c, 7e9f258a0, 5fa169941, 528e3c53d, de82003d6. *Claimed status:* fixed.

## R30-4 (MAJOR)

> 'Protocol-registered' claim is not externally verifiable: registration and all six amendments are commits in the authors' own Git repository (tag push blocked), not a time-stamped third-party registry; amendments A1-A6 were all made within about five days

**Response:** This cannot be fixed retrospectively, and v7 now states it.
- **Abstract:** The Abstract no longer says "protocol-registered re-analysis".
- **Introduction:** Section 1 says the study "began as a protocol-registered benchmark" whose registered hypotheses failed.
- **Section 2.11:** Section 2.11 says: "All seven amendments were registered within five days, in the project repository rather than in an external registry; their commit times precede those of their results."
- **Discussion:** The limitations paragraph repeats that registration "is in the project repository rather than an external registry".

No external registry entry exists, and a time-stamped archive (Zenodo) requires the human authors.

*Where:* Abstract; Section 1 last paragraph; Section 2.11; Section 4 limitations. *Evidence:* experiments/PREREGISTRATION.md; manuscript/rendered/manuscript.md. *Commit:* 5fa169941, de82003d6. *Claimed status:* limitation.

## R30-5 (MAJOR)

> No untouched held-out evaluation remains: 2,730 logged test accesses plus unlogged pre-A4 re-scoring, test-informed rule and hierarchical features, corrected re-analysis on already-seen test sets; all test-set claims (learner vs rule, discard cost, RQ2/RQ3) are effectively internal validation

**Response:** We agree, and we could not fix it. No new independent dataset was available: no new NCBI antibiograms were deposited after the freeze, and BV-BRC was unreachable. v7 states the problem instead:
- **Abstract:** "both test sets had been evaluated before errors were corrected".
- **Section 2.11:** It is "a corrected re-analysis, not an untouched confirmation". The section gives the updated access count (2,838 task–method accesses, including 106 for the A7 binary refits and one each for the A7 re-scoring and the laboratory bootstrap) and says that pre-A4 re-scoring was not logged. It labels both the rule and the hierarchical features as test-informed.
- **Discussion:** "the locked test resembles internal validation more than its name suggests".
- **Conclusion:** every finding is framed as a hypothesis "for confirmation on independent data".

*Where:* Abstract; Sections 2.6, 2.11, 3.5, 4 (limitations), 5. *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md (A7 test-set policy). *Commit:* e81cefe2c, 5fa169941, de82003d6. *Claimed status:* limitation.

## R30-6 (MODERATE)

> Simulated LLM peer review by the same AI system is presented in Methods as the driver of corrections and amendments; Supplementary protocol cites internal reviewer IDs (R07, R22-2, Verifier D); the public README calls the same process 'independent review', contradicting the manuscript

**Response:** Partly addressed.
- **Done:** Section 2.11 calls the reviews "simulated peer review, generated by large-language-model agents of the same AI system that assisted the analysis". Section 2.13 and the Generative AI Statement say the same.
- **Not changed:** README.md line 27 still says "errors found in independent review (`REVIEW/`)". The verbatim protocol reproduced in the Supplementary Methods still cites internal reviewer IDs (experiments/PREREGISTRATION.md: "R07", "R22-2", "Verifier D"). The A7 "Why" paragraph adds further IDs (R30–R37). None of these has been annotated.

*Where:* Section 2.11; Section 2.13; README.md (History); Supplementary Methods. *Evidence:* README.md; experiments/PREREGISTRATION.md. *Commit:* de82003d6 (2.13). *Claimed status:* open.

## R30-7 (MODERATE)

> Inference rests on 5-7 species clusters: two-stage cluster bootstrap with so few top-level clusters undercovers, and the exact species sign-flip has attainable floors of 0.016/0.031/0.0625 (k = 7/6/5), with several Campylobacter species means exactly 0, so 'supported/equivalent' verdicts are coarse and partly degenerate

**Response:** Partly addressed.

**Done:** Amendment A7/W0 changed the primary inference (Section 2.10).
- **Unit and interval:** The independent unit is now the genus (six; C. coli and C. jejuni merged). The effect is the mean of genus means, with a 95% t-interval (5 df) and the median over tasks alongside.
- **Correction and verdict rule:** Holm correction runs over the fixed family F1–F8. A contrast is called "supported" only when its Holm p < 0.05 and its interval excludes zero.
- **Sensitivity tests:** Section 2.10 states that "with six genera an exact sign-flip test cannot give p below 0.031". Sign-flip and wild cluster bootstrap results are reported as sensitivity analyses only. The two-stage species bootstrap is described as one that "under-covers with this few clusters" and is called anti-conservative.
- **Consequence:** Only F7 is supported (Holm p 0.010). F1 (discard penalty, 0.170, CI 0.056 to 0.285, Holm p 0.087) and every other contrast is "not established".

**Still open:**
- Main Table 4 still prints species-cluster bootstrap intervals with "supported" verdicts (24 rows; unchanged since commit 87511a753).
- Several Results sentences still quote species-level sign-flip p-values: 0.062 in Section 3.3, 0.016 in Section 3.4 para 2 and 0.031 in para 3.
- Campylobacter genus means of exactly 0 remain in several contrasts (for example W2 interval − collapse bAcc).

The verdicts in Table 4 can therefore still contradict the genus-level analysis.

*Where:* Section 2.10; Abstract; Sections 3.2–3.5; Table 4. *Evidence:* scripts/a7_statistics.py; results/a7/statistics_a7.json (F); tables/Table4_amendment_A3.md. *Commit:* e81cefe2c, fd1976b49, 77ad438b6, 5fa169941. *Claimed status:* open.

## R30-8 (MODERATE)

> Limited novelty and partial section fit: the robust result (discarding censored MICs removes resistant isolates) is expected from censored-data theory and Hammel 2003; the likelihood-vs-collapse comparison is null on real data; contribution is mainly statistical methodology with little new microbiological or clinical insight

**Response:** We accept the assessment. It cannot be remedied by revision, but v7 states it.
- **Discard result:** Section 3.2 says "That excluding censored MICs biases MIC analyses is not new (Hammel et al., 2003)". The mechanism is corrected: the penalty arises mostly from category imbalance, not from losing resistant isolates (W1; see R33-1).
- **Likelihood comparison:** The Abstract, Section 3.3 and Section 5 report it as null on real data.
- **Determinant estimation:** Section 4 places it after existing censored models (CRyPTIC, Kulkarni 2026, Toussaint 2026, Lipworth 2025): "What this study adds is an estimate of the error when such models are not used on heterogeneous public data."

Whether this contribution fits the section is a decision for the editor.

*Where:* Section 1 paras 3–5; Section 3.2 para 2; Section 4 paras 1–3. *Evidence:* manuscript/rendered/manuscript.md; results/a7/w1_discard_direction.csv. *Commit:* 528e3c53d, de82003d6. *Claimed status:* limitation.

## R30-9 (MODERATE)

> Readability: Methods and Results are dominated by project bookkeeping (RQ2a/b, A1-A6, D1-D14, E1-E9, S1-S8, T1-T2); A6 described before A5; main Table 4 is a 40-row dump with code identifiers (abl_aft_exactified, binary_harmonised_hier, species_cluster_ci95) and truncated cells in the PDF

**Response:** Not addressed, and v7 adds amendment A7, which makes the bookkeeping heavier.
- **Section 2.12:** still describes A6 before A5, with A7 now between them.
- **Table 4:** unchanged since v3: 42 lines, code identifiers and the species_cluster_ci95 column.
- **Results labels:** still use the E/S/T and A labels throughout.

*Where:* Sections 2.11–2.12; Table 4; figure legends. *Evidence:* tables/Table4_amendment_A3.md; manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.

## R30-10 (MODERATE)

> The closest prior work (Shuaibu 2026) is a Zenodo dataset record, not a peer-reviewed article, yet it frames the Discussion ('reconciles... and narrows it'); per the authors' own unchecked verification checklist no human has read it, so the novelty positioning is unverified

**Response:** Partly addressed.
- **Done:** Section 1 now calls it "a recent non-peer-reviewed deposit". The Discussion no longer says that the study "reconciles" or "narrows" it: Section 4 para 2 cites it once, for its log-likelihood scoring.
- **Still open:** Item C of manuscript/AUTHOR_VERIFICATION_CHECKLIST.md ("Read the Zenodo record by Shuaibu ...") is still unticked. No human has read the record, so the positioning remains unverified by a human.

*Where:* Section 1 para 3; Section 4 para 2; References. *Evidence:* manuscript/references/references.md; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* 528e3c53d. *Claimed status:* open (human verification required).

## R30-11 (MINOR)

> Format non-compliance: no word/figure/table counts on first page, no line numbers, figures supplied as RGBA PNG (not TIFF/JPEG RGB), Figure 1 text overflows its box, Acknowledgements placed after the Generative AI statement, author metadata in Supplementary PDF

**Response:** Not addressed.
- **Front page and line numbers:** manuscript/build/build_docx.js adds neither word/figure/table counts nor line numbering.
- **Figures:** TIFF copies exist in figures/, but they are RGBA like the PNGs.
- **Figure 1:** has not been redrawn.
- **Back-matter order:** unchanged; the Acknowledgments still follow the Generative AI Statement.

*Where:* PDF page 1; figures/; back matter. *Evidence:* manuscript/build/build_docx.js; figures/*.tiff (mode RGBA); manuscript/build/matter.json. *Commit:* none. *Claimed status:* open.

## R30-12 (MINOR)

> Datasets not cited in the reference list with version/identifier (NCBI BioSample snapshot, Pathogen Detection release, AMRFinderPlus database 2026-10-29.1, AMR package commit, frozen analysis dataset DOI)

**Response:** Not addressed. The versions are given in the text of Section 2.1: access date 29 November 2026, AMR package commit bcd1d06 and AMRFinderPlus database 2026-10-29.1. The reference list cites only the articles (Berends 2022; Feldgarden 2019, 2021). It has no dataset entries, and the frozen-dataset DOI awaits the Zenodo deposit by the human authors.

*Where:* Section 2.1; References; Data Availability. *Evidence:* manuscript/references/references.md. *Commit:* none. *Claimed status:* open.

## R30-13 (MINOR)

> Section 2.3 defines intervals only for exact, <= x and > x readings, but 4.5% of records carry '>=' (3.5%) or '<' (1.0%) signs; their coding (>= x -> [x, inf), < x -> (0, x/2]) is not described

**Response:** Not addressed. Section 2.3 is unchanged from v6 and still defines only exact, "≤ x" and "> x".

*Where:* Section 2.3. *Evidence:* manuscript/source/manuscript.md (2.3). *Commit:* none. *Claimed status:* open.

## R30-14 (MINOR)

> Species binomials and gene symbols (Escherichia coli, Salmonella, K. pneumoniae, blaEC, oqxAB, marR) are not italicised in the DOCX/PDF, contrary to the gene-nomenclature requirement

**Response:** Not addressed. The source text has no italic markup for binomials or gene symbols, and the DOCX builder only handles italics minimally.

*Where:* Throughout. *Evidence:* manuscript/source/manuscript.md; manuscript/build/build_docx.js. *Commit:* none. *Claimed status:* open.

## R30-15 (MINOR)

> Sign convention of the A6 T2 contrast (+0.14) is not defined in the text, so readers cannot tell which estimator was numerically better

**Response:** Not addressed. The v7 sentence in Section 3.4 para 3 is the same as in v6: "the interval likelihood's smaller absolute error was not shown (+0.14, CI −0.48 to +0.76)". It does not state that positive means |collapse − reference| − |interval − reference| > 0, that is, interval better. The A7/W3 analogue defines "positive = interval better" in the registration (experiments/PREREGISTRATION.md, W3) but not in the manuscript text.

*Where:* Section 3.4 para 3. *Evidence:* manuscript/source/manuscript.md; results/a6/statistics_a6.json (T2). *Commit:* none. *Claimed status:* open.
