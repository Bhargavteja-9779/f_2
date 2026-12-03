# Review R38 — Chief Editor desk check

**Manuscript:** "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis"
**Target:** Frontiers in Microbiology — section *Antimicrobials, Resistance and Chemotherapy*
**Reviewer role:** Chief Editor desk check (scope, article type, word/abstract limits, mandatory statements, overlap risk, ethics, and whether the work is sound enough to send to peer review). This is NOT a full methods re-review; it is the gatekeeping pass that decides whether the manuscript enters the review pipeline.
**Date:** 2026-12-03

---

## Summary of claims
The manuscript links NCBI BioSample antibiograms to AMRFinderPlus genotypes (30,444 isolates; 417,895 isolate–drug MICs; 58% censored) and compares ways of handling censored MICs across 53 species–drug tasks in six genera, with held-out-submitter ("locked") and later-submission ("external") evaluation. Headline claims, all explicitly framed as hypotheses for confirmation:
1. Discarding censored training records lowers balanced accuracy (~0.170 locked, ~0.153 external), mostly by unbalancing training categories — **not established** after Holm correction over 6 genera (F1 Holm p 0.087; F2 p 0.125).
2. An interval-censored likelihood does not change susceptibility calls vs collapsing censored values on real data (+0.015 bAcc, CI −0.008/+0.038; F5 **not established**), and lowers exact-MIC agreement.
3. In a simulation not drawn from any fitted model, collapsing understates determinant MIC shifts (bias −2.4 dilutions); the interval likelihood's absolute-error advantage (1.46 dilutions, Holm p 0.010; F7) is **the only one of eight pre-specified contrasts to survive correction**.
4. No learner was shown to differ from an AMRFinderPlus rule (F3 −0.002, CI −0.030/+0.026).
5. Re-reading MIC predictions under a new breakpoint edition did not beat per-edition classifiers (RQ3 not supported).

The authors disclose that the entire pipeline — analysis, text, figures, and the 14 "simulated peer-review" rounds — was produced by an autonomous agent built on Claude, that both test sets were evaluated before error-corrections, and that several comparators are test-informed.

## Overall assessment
This is an unusually candid, internally consistent manuscript. I independently recomputed the two most load-bearing genus-level contrasts from `results/a7/v2_task_level.csv` and reproduced the paper's figures to three decimals (AFT − rule = −0.0019, CI −0.030/+0.026, p 0.87; AFT − binary classifier = +0.0204, CI −0.004/+0.045, p 0.086). The statistical framing (genus as the unit of inference, Holm over a fixed family of eight, "supported" vs "not established" language) is defensible and, if anything, more conservative than most submissions to this section. Most of the recurring real-reviewer criticisms (lineage/population-structure leakage, held-out-lab and later-submission validation, MIC censoring and breakpoint editions, class imbalance and VME, rule-based and constant baselines, data/version reproducibility) are not merely acknowledged but directly instrumented. On scientific *soundness* — the only bar Frontiers applies — the work is at or above threshold.

The barriers to sending it to review are therefore **not** scientific; they are **editorial-policy and completeness** barriers, and they are serious:
- The Generative AI statement states, verbatim, that **until the authors complete an attestation "no human verification has taken place."** A manuscript with no human who has verified its data, code, numbers, figures and citations, and whose authorship fields are placeholders, cannot enter peer review at any journal. Frontiers requires identified, accountable authors.
- The novel QC mechanism (AI-generated simulated reviews by the same model that wrote the paper) is disclosed as **not** independent human review and cannot substitute for the journal's process; the Chief Editor must treat this as a wholly unreviewed submission.
- Overlap/originality with a concurrent censored-likelihood MIC deposit (Shuaibu 2026) and with the manuscript's own superseded versions must be confirmed.

My recommendation is **Major revision (desk hold)**: the science is reviewable, but the manuscript must be completed by accountable human authors and pass policy checks before it can be sent out. I do not recommend reject: the honest, well-calibrated null results plus the methodological audit are a legitimate, in-scope contribution for this section.

Because my remit is the desk check, I did not find the manuscript's *methods* to be the problem — so, as instructed, I state plainly why I did not manufacture additional MAJOR methods issues: the patterns that would normally be MAJOR here (B1 lineage leakage, C1 external validation, A1 breakpoints, A2 imbalance/VME, D1/D3 baselines, G1/G2 reproducibility) are each explicitly addressed, quantified, and limited in the text (Sections 2.5, 3.1–3.8, Discussion). Converting disclosed, correctly-caveated limitations into MAJOR flags would be unfair. They are listed below at the severity the desk check warrants (mostly as items reviewers must see, not as defects).

---

## Issues

### R38-1 — MAJOR — Placeholder authorship, affiliations, contributions, funding, licence, correspondence and repository/DOI; manuscript is not a complete submission
- **Location:** Title block (PDF p.1: "[Author One]1, [Author Two]2*", "[Department, Institution, City, Country]", "[Corresponding Author], [email@institution.edu]"); Author Contributions ("[CRediT roles by author initials …]"); Funding ("[Funding sources …]"); Data Availability ("[REPOSITORY URL]", "[Zenodo DOI]"); Generative AI statement ("[AUTHORS: insert exact model name and version]", "[date] 2026").
- **Evidence:** Every author-identity and accountability field is an unfilled template. No ORCID, no corresponding-author email, no deposited-repository URL or Zenodo DOI resolvable by an editor or reader.
- **Why it matters:** Frontiers submission cannot proceed without identified authors, affiliations, a corresponding author, a CRediT contributions statement, a funding statement, and an accessible data/code deposit. Per the editor's brief these are deliberate human-author placeholders — they are therefore bundled here as a single blocking item rather than scattered.
- **Fix:** Authors complete all identity, contribution, funding, licence, correspondence, repository-URL and Zenodo-DOI fields; provide a resolvable public deposit matching the frozen checksum.
- **New experiment:** No.

### R38-2 — MAJOR — No human verification; AI-generated "peer review" cannot substitute for journal review (editorial policy)
- **Location:** Generative AI Statement; Section 2.11; Section 2.13.
- **Evidence:** "The same AI system also generated the simulated peer-review rounds described in Methods … these were not independent human reviews." "Until this sentence is completed by the authors, no human verification has taken place."
- **Why it matters:** Frontiers requires that authors take full responsibility for AI-assisted content and verify it. As submitted, the manuscript asserts that no human has verified the data, code, numbers, figures or citations. The 14+ simulated review rounds, however rigorous, are not independent review and must not be presented in a way that implies the work has already been vetted; the Chief Editor must treat this as a fully unreviewed submission and require a signed human attestation before review.
- **Fix:** A named corresponding author completes the AUTHOR_VERIFICATION_CHECKLIST attestation in the Generative AI statement, confirming personal verification of data, code, results, figures and citations and full responsibility. Re-label the simulated reviews unambiguously as an internal QA step, not peer review.
- **New experiment:** No.

### R38-3 — MAJOR — Originality / overlap risk must be confirmed (Shuaibu 2026 deposit; superseded internal versions; self-overlap)
- **Location:** Introduction (Shuaibu, 2026 — Zenodo 10.5281/zenodo.23279195); Section 2.11 and Supplementary Table S3 (first-run vs corrected versions); Discussion.
- **Evidence:** The manuscript cites a concurrent non-peer-reviewed deposit that "compares bound substitution, discarding, dichotomising and an interval-censored gradient-boosted AFT learner on K. pneumoniae … scoring models by held-out interval-censored log-likelihood." This is close to the present work's core comparison. The manuscript also keeps superseded first-run results in the repository and reports a benchmark against the authors' own earlier versions.
- **Why it matters:** Desk check must rule out redundant/duplicate publication and confirm the stated advance over Shuaibu (2026) and over the authors' earlier deposits. Frontiers screens for prior/overlapping deposits of the same analysis.
- **Fix:** Add an explicit originality statement contrasting scope vs Shuaibu 2026 (multi-species, susceptibility/EA/determinant-shift endpoints, known-truth simulation vs single-species held-out log-likelihood), confirm no prior formal publication of these results, and run standard similarity screening against the preprint/deposit record.
- **New experiment:** No.

### R38-4 — MODERATE — Article type not declared; fit of an all-null exploratory re-analysis to a given Frontiers article type
- **Location:** PDF p.1 (no article-type designation); Abstract/Section 1 label the study "exploratory."
- **Evidence:** No article type is stated. Every registered hypothesis (RQ2b, RQ3) was unsupported; only 1 of 8 pre-specified contrasts survived correction. Body ≈ 11,000 words, 7 multi-panel figures, 8 supplementary tables.
- **Why it matters:** The editor must assign and confirm the article type (Original Research vs Brief Research Report vs Methods). The content — a methodological audit plus negative/benchmarking results — can fit Original Research or Methods, but the "exploratory, hypotheses not supported" framing should be matched to the chosen type's expectations and word/figure limits.
- **Fix:** Declare the article type at submission; confirm word count (≤ the type's limit), figure count and section structure comply with current Frontiers author guidelines for that type.
- **New experiment:** No.

### R38-5 — MODERATE — Section-scope fit: largely a biostatistics/methods contribution
- **Location:** Whole manuscript; especially Sections 2.10, 3.3–3.4 (censored likelihood, estimators, simulation).
- **Evidence:** The central contributions are statistical (interval-censored likelihood, determinant-shift estimation under censoring, inference over clustered genera) applied to AMR genotype–phenotype data.
- **Why it matters:** The *Antimicrobials, Resistance and Chemotherapy* section is appropriate for AMR genomics, but the methodological weight means the editor should confirm the section (vs a genomics/computational-methods venue) and ensure a handling editor with censored-data/statistics expertise is assigned.
- **Fix:** Confirm section fit and assign reviewers covering (a) AMR genomics/AST and (b) censored-data statistics.
- **New experiment:** No.

### R38-6 — MODERATE — Clinical breakpoints applied to non-clinical isolates and clinically imperfect labels (disclosed; reviewers must see)
- **Location:** Section 2.4 ("Human clinical breakpoints were applied to all isolates, including those from animals and food"); Discussion (ECOFF caveat, Kahlmeter & Turnidge 2023; clindamycin without inducible-resistance testing; amox-clav two methods).
- **Evidence:** The authors apply human CLSI/EUCAST breakpoints to animal/food/environmental isolates where ECOFFs are often the correct reference, and note imperfect labels for specific drug–species pairs.
- **Why it matters:** This affects the validity of some categorical labels. It is correctly disclosed and limited, so it is not a desk blocker, but it is material the subject reviewers must evaluate.
- **Fix:** None required at desk; flag for reviewers. Optionally add a sensitivity analysis under ECOFFs for the affected tasks.
- **New experiment:** Possibly (ECOFF sensitivity), at reviewers' discretion.

### R38-7 — MODERATE — Abstract length and density near the limit; single-paragraph numeric load
- **Location:** Abstract (342 words by my count; limit for Original Research is typically 350).
- **Evidence:** The abstract is 342 words in one paragraph and carries many CIs and p-values; it is within but close to the common 350-word ceiling and dense for a general-microbiology readership.
- **Why it matters:** Must comply with the section/article-type abstract limit; readability of the abstract affects triage and indexing.
- **Fix:** Confirm against the exact current limit for the chosen article type; consider trimming numeric detail. No restructuring into subsections (Frontiers abstracts are unstructured).
- **New experiment:** No.

### R38-8 — MINOR — Running title exceeds the 5-word guideline
- **Location:** PDF p.1: "Running title: Censored MICs in public genome–phenotype data" (7 words).
- **Evidence:** Frontiers caps running titles at ~5 words.
- **Fix:** Shorten (e.g. "Censored MICs in public genome data").
- **New experiment:** No.

### R38-9 — MINOR — Figure legibility/production to confirm (7 dense multi-panel figures)
- **Location:** figures/Figure2–Figure7 (multi-panel, CI-bar heavy).
- **Evidence:** Figures 3–7 carry many panels, error bars and small symbols; legends are self-contained and thorough, but at print resolution contrast/label size should be checked (real-reviewer pattern H5).
- **Fix:** Confirm resolution, colour contrast (colour-blind-safe), axis labels and minimum font size at production; ensure panels are legible when scaled to column width.
- **New experiment:** No.

### R38-10 — MINOR — Reference/preprint consistency
- **Location:** References (e.g. Aselstyne 2026, Toussaint 2026 tagged [Preprint]; Shuaibu 2026 Zenodo; several 2026 DOIs).
- **Evidence:** Mix of preprints, a non-peer-reviewed Zenodo deposit and in-press items; DOI prefixes such as "10.64898/…" should be verified as resolvable.
- **Fix:** Verify every DOI resolves (the Generative AI statement claims Crossref/Zenodo checks — confirm post-author-completion), label all non-peer-reviewed items consistently, and ensure in-press citations are updated.
- **New experiment:** No.

---

## Checklist against real_reviewer_patterns.md
For each pattern: how the manuscript stands, from the desk-check vantage. "Addressed" = handled well enough that it is not a desk blocker and should go to reviewers as-is; "Disclosed limitation" = acknowledged and correctly caveated.

- **A1 (MIC censoring, breakpoint edition, MIC→SIR):** Addressed. Versioned CLSI/EUCAST 2011–2026 (AMR R package, pinned commit); interval treatment of each MIC (§2.3–2.4); breakpoint-edition audit (§3.1, Fig 2C); portability tested (§3.6). Strong.
- **A2 (class imbalance / minority recall):** Addressed. Balanced accuracy primary; VME/ME reported (§2.9, §3.5, Table 2); per-task category balance analysed (§3.2). Resistant-class counts live in Table 1/S2.
- **A3 (phenotypic reference heterogeneity across labs):** Addressed/Disclosed. Platform mix quantified (§2.2); method not modelled (disclosed limitation); clinical-breakpoint-on-non-clinical caveat (R38-6).
- **A4 (per-class sample sizes):** Addressed. Task-inclusion thresholds (§2.5); Table 1 and S2 give counts; minority ≥5% rule.
- **B1 (lineage/population-structure leakage):** Addressed. SNP-cluster-disjoint evaluation, submitter-grouped CV, BioProject/SNP overlap reported (64%/52%), lineage sensitivity for determinant shifts; SHAP shows non-specific features flagged (§3.8). This is instrumented, not ignored.
- **B2 (duplicate/clonal leakage, pipeline locked):** Addressed. Genotype–antibiogram twins removed (13%; §3.8); vocabularies fit on training only; protocol registered before runs; test-access log.
- **B3 (site/geography confounding):** Addressed. Held-out submitters/labs; cross-submitter spread reported (S7).
- **C1 (external/independent validation):** Addressed/Disclosed. Locked + external sets; authors explicitly concede the locked test "resembles internal validation" (§4) — honest.
- **C2 (beyond accuracy: F1/MCC/PR/calibration):** Mostly addressed. bAcc, VME, ME, ECE, EA (two definitions). MCC not reported — a minor reviewer ask, not a blocker.
- **C3 (uncertainty/CIs):** Addressed. CIs on all headline contrasts; genus-level t-intervals, sign-flip, wild-cluster bootstrap.
- **C4 (split/CV/HP documented):** Addressed. §2.5–2.8 specify splits, grouped 5-fold CV, 12-config search, seeds; nested-tuning sensitivity.
- **C5 (p≫n overfitting):** Addressed. ≥5-occurrence feature filter, regularised learners; cost/size reported.
- **C6 (multiple-testing control):** Addressed. Holm over fixed family F1–F8; this is a defining strength.
- **D1 (rule-based baseline):** Addressed. AMRFinderPlus rule throughout; no learner beats it (F3).
- **D2 (trivial/null baseline):** Addressed. Constant modal-dilution predictor (F8, §3.3).
- **D3 (prior-method comparison):** Partially addressed. Comparators are internal; head-to-head with external published tools/benchmarks is limited (cited, not re-run) — a reviewer point, not a desk blocker.
- **E1/E2/E3 (representativeness, sampling bias, temporal drift):** Addressed/Disclosed. USA-dominated, surveillance-programme-dominated composition quantified; external set confounds method with time (authors state it is NOT a temporal-drift test) — honest.
- **F1/F2/F3 (interpretability, no overstated mechanism, strain vs resistance):** Addressed. SHAP shares reported with explicit flagging that <50% of mass is drug-relevant in 30 tasks; mechanistic language softened to association.
- **G1/G2/G3 (data/reference/env reproducibility):** Addressed in substance (frozen checksum, pinned tool versions, DB version, per-seed results, access log) **but** the public repository URL/DOI is a placeholder (see R38-1) — this is the one reproducibility item that is a desk blocker.
- **H1 (TRIPOD-style reporting):** Largely met (data flow Fig 1, inclusion criteria, splits, metrics).
- **H2 (overstated clinical applicability):** Addressed. Only 5/53 tasks meet VME/ME acceptance limits, stated plainly; conclusions are hypotheses.
- **H3 (literature/novelty):** Addressed, pending overlap confirmation (R38-3).
- **H4 (clarity/jargon):** Adequate; dense but defined. Abstract density noted (R38-7).
- **H5 (figure quality):** To confirm at production (R38-9).

**Net:** no real-reviewer pattern is un-handled in a way that justifies desk rejection on soundness. The desk blockers are authorship/accountability (R38-1/2), overlap confirmation (R38-3), and the public-deposit placeholder (part of R38-1).

---

## Scores (1–10)
- **Novelty:** 6 — a genuine, careful methodological audit of censored-MIC handling across species; overlap with Shuaibu 2026 and the mostly-null results temper it.
- **Rigour:** 8 — pre-registration, amendments logged, test-access accounting, conservative genus-level inference, honest withdrawal of earlier claims.
- **Statistics:** 8 — appropriate clustering unit, Holm over a fixed family, multiple sensitivity analyses; I reproduced the key contrasts.
- **Reproducibility:** 6 — substantively strong (checksum, pinned versions, per-seed results) but the public repository URL and Zenodo DOI are placeholders, so an outside reader cannot yet reproduce it.
- **Clarity:** 6 — thorough and well-structured, but very dense and numeric; abstract near the limit.
- **Journal fit:** 6 — in scope for the section but methodologically heavy; needs a statistics-literate reviewer and a declared article type.

## Recommendation
**Major revision (desk hold).** The science is sound enough to review, but the manuscript cannot enter peer review until: (1) all authorship/accountability/funding/licence/correspondence fields and the public data/code deposit (R38-1) are completed; (2) a named author signs the human-verification attestation and the AI-generated "reviews" are re-labelled (R38-2); and (3) originality/overlap vs Shuaibu 2026 and superseded versions is confirmed (R38-3). Article type and section (R38-4, R38-5) must be set, and the minor formatting items resolved. Once completed, I would send it to two reviewers (one AMR genomics/AST, one censored-data statistics).
