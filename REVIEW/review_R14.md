# Review R14: Chief Editor desk check (Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy)

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (Original Research, manuscript v2).
Materials checked: REVIEW/kit/manuscript.md, Final_Manuscript.pdf (18 pp.), Supplementary_Material.pdf (11 pp., including the verbatim protocol), Tables 1–6 and S1–S8, figures/*.png, experiments/PREREGISTRATION.md, requirements.txt, REVIEW/similarity_report.md, REVIEW/real_reviewer_patterns.md. I followed the kit README: I did not open STATE/, benchmark/, earlier reviews, responses or issue files.

## 1. Summary of claims
1. Audit: 417,895 NCBI MIC records (30,444 isolates, 8 species) are 58.0% censored; 2.8% of deposited calls disagree with re-interpretation under 2026 breakpoints, concentrated in revised drug–species pairs.
2. RQ2a: discarding censored training records lowers bAcc by 0.187 (locked test, Holm p < 0.001) and 0.178 (external).
3. RQ2b (primary): interval-censored XGBoost AFT vs censored-as-exact regression, bAcc +0.019 (Holm p = 0.19); interval-aware EA +0.030 (Holm p = 0.002) but exact-MIC EA −0.146.
4. Post hoc: catalogue-hierarchical features improve every learner by 0.027–0.035; registered fresh-task confirmation not significant.
5. RQ4: no learner beats a corrected AMRFinderPlus class rule on bAcc; all learners have higher pooled VME than the rule.
6. RQ3: re-thresholding one MIC model under a new breakpoint edition is non-inferior to retrained classifiers but not better than stale ones.
7. Recommendations: keep censored records, report both EA definitions, prioritise catalogue-aware features.

## 2. Overall assessment
Formal limits are met. The abstract has 295 words (limit 350). The main text from Introduction to Conclusion has about 5,100 words (limit 12,000). There are 6 figures and 6 tables (limit 15), and 8 keywords. Ethics, conflict of interest, data availability, generative-AI and publisher's-note sections are present. Scope fits the section: genome-based prediction of antimicrobial susceptibility, breakpoint interpretation and AMR surveillance data. The computational design is serious and well documented. It has held-out submitters, a later-submission set, a rule baseline, a majority floor, species-cluster CIs and a test-access log. The paper is therefore not desk-rejectable on validity grounds.

It cannot go to external review in its present form, for three reasons.

**(a) Integrity and generative-AI disclosure.** Methods §2.11 and the Supplementary protocol describe AI-simulated review rounds as "Fourteen independent review rounds". The Supplementary Material also exposes internal workflow artefacts, such as REVIEW/review_R00..R13.md, STATE/TAGS.md, "the project returns to E.6.5" and "reviewer R07". The Generative AI statement says these were "simulated peer-review rounds", so the manuscript contradicts itself on a point that Frontiers policy treats as material.

**(b) Headline claims go beyond the data.** The abstract and conclusion contain at least two statements that the paper's own tables contradict:
- "No learner beat a corrected AMRFinderPlus class rule on balanced accuracy" is contradicted by hierarchical AFT +0.036 over the rule on the external set (Holm p = 0.018).
- "Non-inferior to classifiers retrained for each edition" is contradicted by the external EUCAST interval [−0.045, +0.022], which crosses the −0.02 margin.

The title also contradicts the outcome of the registered decision rule: by §10 of the protocol, RQ2 was supported.

**(c) A key MIC-level result is not reported.** On exact-MIC essential agreement, the AFT model is worse than the majority predictor. It is also worse than the AFT model trained without censored records. This undercuts the recommendation to keep censored records "whatever model is used".

Most problems are in reporting and framing, and one new descriptive analysis is requested. I therefore return the manuscript to the authors before review rather than rejecting it.

## 3. Issues

### R14-1 — MAJOR — AI-simulated review rounds presented as "independent review"; internal workflow artefacts in the submission
- **Location:** §2.11; Supplementary Methods (Amendment A2, "Why"; protocol header; §10); Generative AI statement; PDF metadata.
- **Evidence:**
  - §2.11: "Fourteen independent review rounds of the resulting manuscript found errors…".
  - Supplement A2: "Fourteen independent review rounds (REVIEW/review_R00..R13.md) found errors…" and "Added controls (reviewer R07)". The protocol also says "Tag prereg-v1 (recorded in STATE/TAGS.md; tag pushes are blocked by the environment)", "the project returns to E.6.5" and "novelty iteration 1".
  - Generative AI statement: the agent "ran simulated peer-review rounds" and the statement refers to "AUTHOR_VERIFICATION_CHECKLIST.md".
  - Final_Manuscript.pdf and Supplementary_Material.pdf metadata: Author = "autonomous research agent".
  - The data were accessed on 29 November 2026, PDF creation is dated 1 December 2026 and protocol deviation D8 is dated 2 December 2026. The whole study, including 2,628 test-set accesses and 14 review rounds, therefore took about four days.
- **Why it matters:** An editor or reader will take "independent review" to mean human peer review. Frontiers requires generative-AI use to be disclosed accurately and consistently, and requires human authors to take responsibility for it. File paths, agent jargon and metadata naming an "autonomous research agent" signal that no human editing pass has been done.
- **Fix:**
  - In §2.11 and the Supplement, say "internal review by AI-simulated reviewers (Generative AI statement)".
  - Remove repository-internal paths, agent stage codes and reviewer IDs from the verbatim protocol. Mark redactions, or keep the verbatim file in the repository and give a cleaned copy in the Supplement.
  - Remove the checklist filename from the Generative AI statement.
  - Set the PDF metadata to the authors.
- **New experiment:** No.

### R14-2 — MAJOR — Abstract and Conclusion do not say that results are a corrected re-analysis of already-seen test sets, or how much locked-test isolates overlap with training
- **Location:** Abstract; §5 Conclusion; title ("multi-laboratory benchmark").
- **Evidence:**
  - The abstract says "53 preregistered species–drug tasks… testing on held-out submitters". The Conclusion says "In a preregistered, corrected benchmark".
  - §2.11 reports 2,628 task–method test accesses, of which 1,287 belong to the corrected analysis. It calls the analysis "a corrected re-analysis, not an untouched confirmation".
  - §2.5 and §4: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster. The Discussion itself says "the locked test resembles internal validation more than its name suggests".
- **Why it matters:** Many readers see only the abstract. As written, it implies a confirmatory test on independent laboratories, and neither is the case.
- **Fix:** Add one sentence to the abstract, for example: "Results are from a corrected re-analysis after both test sets had been evaluated; held-out submitter groups shared BioProjects with training for 64% of locked-test isolates, so the post-2025 external set is the more independent test." Make the Conclusion match.
- **New experiment:** No.

### R14-3 — MAJOR — Title and abstract conclusion contradict the preregistered decision rule
- **Location:** Title; Abstract; §3.3; Protocol §10.
- **Evidence:**
  - Protocol §10: "RQ2 supported if AFT beats reg_exact_xgb and abl_aft_exactified (Holm-adjusted p < 0.05, positive median difference) on the primary metric or on interval-aware EA."
  - §3.3: "By the preregistered decision rule … RQ2 was therefore supported" (interval-aware EA +0.030, Holm p = 0.002; +0.027, Holm p = 0.002).
  - The title nevertheless asserts that "modelling them as intervals" matters less, and the abstract never states the registered verdict.
- **Why it matters:** When a registered decision rule is overridden by a post hoc reinterpretation, the reinterpretation must be stated openly and the registered outcome must come first. Otherwise the preregistration is used selectively. The argument that interval-aware EA is partly a metric artefact may well be correct, but the paper itself says it is untested ("which we did not test directly", §3.3).
- **Fix:**
  - State in the abstract that the registered RQ2 criterion was met through interval-aware EA but not on the primary endpoint, then give the authors' reading.
  - Retitle so the claim names the endpoint, for example "…matters more than modelling them as intervals for susceptibility categories".
  - Either test the explanation, by showing the distribution of AFT predictions relative to censoring limits for exact-MIC errors, or label it as a hypothesis everywhere.
- **New experiment:** Optional, a descriptive analysis of stored predictions.

### R14-4 — MAJOR — Two abstract and conclusion claims are contradicted by the paper's own tables
- **Location:** Abstract; §3.5; Table 5; §5.
- **Evidence:**
  - **Rule claim.** The abstract says "No learner beat a corrected AMRFinderPlus class rule on balanced accuracy". §3.5 says "on the external set, hierarchical AFT exceeded the rule by +0.036 (post hoc, Holm p = 0.018)". Table 2 external bAcc means are 0.873 (hierarchical AFT) against 0.837 (rule). The Discussion correctly restricts the claim to allele-level features; the abstract does not.
  - **Portability claim.** The abstract says the MIC model "was non-inferior to classifiers retrained for each edition". The only registered non-inferiority test is against the CLSI 2026 classifier, with interval [−0.002, +0.032]. For EUCAST 2026 retrained, Table 5 is labelled "descriptive": locked [−0.016, +0.009], external [−0.045, +0.022]. The external lower bound crosses the −0.02 margin, and CLSI 2020 retrained was not tested.
- **Why it matters:** Abstract claims must be literally true.
- **Fix:**
  - Rule claim: "No learner with allele-level features beat…; with hierarchical features, AFT exceeded the rule on the external set only (post hoc)".
  - Portability claim: "was non-inferior to the CLSI 2026-trained classifier (registered test); differences from the EUCAST-retrained classifier were small but not formally tested and the external interval crossed the margin".
- **New experiment:** No.

### R14-5 — MAJOR — The hierarchical-feature result was informed by the test set, failed its registered confirmation, and is still promoted as a recommendation
- **Location:** Abstract; §3.5; §4 paragraph 3 and recommendations; §5; Supplement Amendment A1; Table 6.
- **Evidence:**
  - **Test-informed origin.** The A1 "Diagnosis" was taken from the v1 test-set error analysis on the same 53 tasks: "15–38% of test isolates carrying a drug-relevant determinant carry ≥1 relevant allele absent from the training vocabulary". The representation was then chosen on inner CV, but the motivating signal came from the test sets on which the +0.027–0.035 gains are reported.
  - **Weak main-task evidence.** The species-cluster CIs include zero, for example [−0.003, +0.047] for AFT.
  - **Registered confirmation failed.** A1-H1 gave +0.013 [−0.055, +0.059], Holm p = 0.83. The registered A1-H2 non-inferiority against the hierarchical binary classifier (margin −0.02) also fails: −0.032 [−0.109, +0.005], and the text does not say so.
  - **Unreported reversal on fresh external tasks.** On the fresh tasks' external portion, the hierarchical binary classifier beat hierarchical AFT, −0.033 [−0.078, −0.007], 3/9 (Table 6), and this is not mentioned.
  - **Promotion despite all this.** The abstract says the features improved every learner "more than any choice of loss". The Conclusion says "Catalogue-hierarchical features improved all learners" without qualification. The Discussion says such features "deserve priority".
- **Why it matters:** A post hoc, test-informed effect that failed its own registered confirmation is a hypothesis, not a finding. It should not appear as a recommendation in the abstract or Conclusion.
- **Fix:**
  - In the abstract and Conclusion, describe the effect as a post hoc, test-informed observation that was not confirmed.
  - Report the A1-H2 non-inferiority failure and the fresh-external reversal in §3.5.
  - Remove "more than any choice of loss". Discarding censored records is a data-handling choice and has a much larger effect.
  - Make the third recommendation conditional on future confirmation.
- **New experiment:** No (confirmation would need new independent data).

### R14-6 — MAJOR — On exactly measured MICs the AFT model is worse than a constant predictor and worse than training without censored records; this is not reported
- **Location:** Table 2; Table 3; Figure 3; §3.3; §4 recommendations.
- **Evidence:**
  - Table 2 median exact EA, locked test: Majority 0.649, AFT 0.613, hierarchical AFT 0.516, linear interval 0.505, AFT with censored records dropped 0.825.
  - Same metric, external set: Majority 0.667, AFT 0.560, hierarchical AFT 0.487.
  - Table 3, exact EA of AFT minus censored-dropped AFT: −0.142 on the locked test; −0.143 [−0.296, −0.032] on the external set, where the interval excludes zero.
  - Discussion: "Training sets for genome-to-MIC models should keep censored records, whatever model is used."
- **Why it matters:**
  - This is the "barely beats a trivial null" pattern (D2) in reverse: the flagship MIC model's quantitative MIC predictions are worse than predicting the modal MIC.
  - The recommendation to keep censored records holds only for categorical calls and interval-aware EA. For exact MIC agreement, the paper's own data favour the opposite.
  - Exact-only EA is also defined on a subset that discarding censored records trains on directly. A reader needs to know this before accepting any "keep censored records" recommendation for MIC prediction.
- **Fix:**
  - Report the majority exact-EA comparison in §3.3.
  - Restrict the keep-censored recommendation to categorical endpoints, or state the trade-off explicitly.
  - Check that the majority exact-EA is computed in the same way as for the learners: the modal training reading mapped to a step, with ±1 agreement.
  - Discuss what the result implies for the stated purpose of predicting MICs, namely breakpoint portability.
- **New experiment:** No (re-analysis of stored predictions).

### R14-7 — MODERATE — Prespecified outcomes and analyses are changed or missing without a deviation entry
- **Location:** §2.9–2.10; Protocol §8–9; Amendment A2; Table 4.
- **Evidence:**
  - Protocol §8 lists the Brier score, sensitivity and specificity as secondary outcomes, and §9 lists the matched-pairs rank-biserial correlation. None of these appears in the manuscript.
  - The protocol effect size is the median paired difference with a task-level bootstrap CI. The paper headlines mean differences with species-cluster CIs.
  - Registered non-inferiority uses a "one-sided 97.5% bootstrap CI of the median difference", and A2 promises a "Holm-adjusted … non-inferiority". §3.4 instead uses a two-sided 95% species-cluster interval of the mean, without Holm adjustment.
  - Table 4 reports a registered ablation, "AFT, genes only" (+0.045, Holm p = 0.017), which is never described in Methods or Results.
- **Why it matters:** These changes are probably defensible, but in a paper that relies on its preregistration every change must be declared.
- **Fix:**
  - Add a deviations table listing each change and its rationale.
  - Report Brier, sensitivity, specificity and rank-biserial in the supplement.
  - Report the registered non-inferiority statistic alongside the new one.
  - Describe the genes-only ablation and its result.
- **New experiment:** No.

### R14-8 — MODERATE — Leakage and circularity risks from genotype provenance and isolate duplication are not addressed
- **Location:** §2.1, §2.5, §4.
- **Evidence:**
  - Genotypes are NCBI Pathogen Detection calls produced by heterogeneous AMRFinderPlus software and database versions over time. Only the reference catalogue used for annotation is versioned (2026-10-29.1); per-isolate versions are not recorded or analysed.
  - The catalogue was curated partly against NCBI and NARMS phenotypes (Feldgarden et al., 2019). The rule and the hierarchical subclass features may therefore encode knowledge derived from the same isolates. §4 concedes only that the genotype "is informed by phenotype".
  - There is no deduplication of the same strain deposited under several BioSamples or submitters, for example reference strains or isolates shared between surveillance programmes.
  - Lineage control is limited to a SNP-cluster-disjoint subset. No sequence-type-held-out evaluation is reported (patterns B1 and B2).
- **Why it matters:** These risks could inflate the rule's and the hierarchical features' advantage over learners, and they bear on the paper's main comparative claims.
- **Fix:**
  - Report the AMRFinderPlus version distribution by split.
  - Run a sensitivity analysis restricted to isolates called with one version.
  - Deduplicate by assembly or SNP distance across BioSamples.
  - Discuss catalogue curation overlap with NARMS/NCBI isolates in the test sets.
- **New experiment:** Yes (sensitivity re-analysis; no new test-set tuning).

### R14-9 — MODERATE — The rule baseline was redefined after unblinding
- **Location:** §2.7, §2.11, §3.4, §4; Amendment A2 correction (5).
- **Evidence:**
  - The intrinsic-gene exclusion list (blaEC, blaADC, blaPDC, OXA-51 and OXA-50 families, oqxAB) and new drug keys (kanamycin, oxacillin, linezolid) were added after v1 test results were known.
  - The rule's mean bAcc rose from 0.845 to 0.889 (Table S3).
  - The paper's strongest practical claim, that the rule "set the bar" and has the lowest VME, rests on this redefined comparator. The VME comparison is also post hoc (Holm p = 0.002).
- **Why it matters:** The authors argue that the correction is defined by clinical standards. However, the list was hand-picked, and its limits (for example other intrinsic determinants, or species-specific efflux) were not prespecified.
- **Fix:**
  - Derive intrinsic determinants by a stated rule, such as presence in ≥ x% of training isolates of the species, or the catalogue's intrinsic flag.
  - Report the rule under that rule-based definition as a sensitivity analysis.
  - Show that the conclusions do not depend on the chosen list.
- **New experiment:** Yes (re-score stored rule calls; no learner refits).

### R14-10 — MODERATE — Limited novelty, a weak foil and a strawman contrast
- **Location:** Abstract; §1 paragraph 3; §4 paragraph 2; references.
- **Evidence:**
  - The censored-likelihood claim being tested is attributed to a single, non-peer-reviewed Zenodo "data, code and results" deposit (Shuaibu, 2026).
  - The authors' own verification checklist, referenced in the Generative AI statement, still asks the human authors to read that record. Yet the statement says "every reference was checked".
  - The headline effect, a 0.187 bAcc drop from discarding censored data when the median task is 77% censored, is expected. Most of the "susceptible" evidence lies at the lower panel limits.
  - The study's genuinely new contribution is narrower: categorical calls are insensitive to the censoring model, interval-aware EA is a metric artefact, and the rule baseline is strong.
- **Why it matters:** These points bear on journal fit and on how the contribution should be framed.
- **Fix:**
  - Position the work against peer-reviewed censored-MIC prediction literature, not a deposit alone.
  - Present the discard result as a sanity check rather than "the most harmful choice in the study".
  - Lead with the EA-definition and rule-baseline findings.
  - Have the human authors read and verify the Shuaibu record before submission.
- **New experiment:** No.

### R14-11 — MODERATE — Placeholders left for the human authors (one issue, as instructed)
- **Location:** Title page; Data Availability; Author Contributions; Funding; Generative AI statement.
- **Evidence:** The following placeholders remain:
  - "[Author One]1, [Author Two]2*"
  - "[Department, Institution, City, Country]"
  - "[Corresponding Author], [email@institution.edu]"
  - "[REPOSITORY URL]" and "[Zenodo DOI]"
  - "[CRediT roles …]"
  - "[Funding sources …]"
  - "[AUTHORS: insert exact model name and version]" and "[date] 2026"
  - "[AUTHORS: before submission, state here that you have verified …]"
- **Why it matters:** These are mandatory for Frontiers. In particular, the generative-AI statement must name the model and version and must contain the authors' acceptance of responsibility. The data-availability statement must give a working repository and DOI, and the registration timestamps can only be verified if the Git history is public.
- **Fix:** The human authors complete every placeholder, make the repository and its full Git history public, and mint the Zenodo DOI before submission.
- **New experiment:** No.

### R14-12 — MINOR — Citation order and completeness of figures and tables
- **Location:** Main text; Final_Manuscript.pdf.
- **Evidence:**
  - Figure 1 is never cited in the text; only its legend exists.
  - Supplementary Tables S2 and S4 are never cited.
  - Table 3 is cited before Table 2 (§3.2), Table 6 before Table 5 (§3.5), and Figure 6B before Figures 4 and 5 (§3.4).
  - `pdfimages -list` shows that Final_Manuscript.pdf contains no embedded images, so the review PDF has no figures.
- **Fix:**
  - Cite Figure 1 in §2.
  - Cite S2 and S4.
  - Renumber tables and figures in citation order.
  - Embed the figures, or supply them with the review PDF.
- **New experiment:** No.

### R14-13 — MINOR — Frontiers formatting and reference details
- **Location:** Title page; References; back matter; Table 1.
- **Evidence:**
  - The running title has six words; Frontiers asks for at most five.
  - Journal names are given in full instead of abbreviated, as Frontiers style requires.
  - Tamma et al. "(2022) … Clinical Infectious Diseases 77, 1585–1590": volume 77 is the 2023 issue, so the year should be checked against Frontiers' year-of-publication convention.
  - The Sallam reference has the punctuation "confounder in … surveillance?." with a duplicated mark.
  - The Publisher's Note is inserted by Frontiers at production and need not be submitted.
  - The "Contribution to the field" statement required by the submission system is not provided.
  - No main-text table gives per-task resistant and susceptible counts (pattern A4); Table 1 is per species only.
- **Fix:**
  - Correct the running title, abbreviations and the two references.
  - Draft the contribution statement.
  - Add per-task R/S/indeterminate counts to Table S2, or as a new main table.
- **New experiment:** No.

### R14-14 — MINOR — Residual overstatements and missing reporting checklist
- **Location:** §3.7; title; Methods.
- **Evidence:**
  - §3.7 calls VMEs in isolates without a catalogued determinant "a failure no determinant-based method can avoid". This is not strictly true: the learners use non-drug determinants, and 41% of SHAP mass in the median task lies on them.
  - The title calls the study "multi-laboratory", although public antibiograms are "dominated by a few surveillance programmes" (§4) and 64% of locked-test isolates share a BioProject with training isolates.
  - No TRIPOD+AI-style checklist is supplied (pattern H1).
- **Fix:**
  - Soften the §3.7 sentence to "a failure that catalogue-based calls cannot avoid".
  - Qualify "multi-laboratory".
  - Add a TRIPOD+AI checklist to the supplement.
- **New experiment:** No.

## 4. Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring/breakpoints | Addressed | Interval definition (§2.3), edition-specific interpretation (§2.4) and three editions are covered; the disagreement audit cannot separate drift from error (acknowledged). |
| A2 imbalance / minority recall | Mostly addressed | bAcc, VME/ME and pooled rates are reported; only 5/53 tasks meet acceptance limits; per-task R counts are not in the main text (R14-13). |
| A3 reference heterogeneity | Partly | Method and platform are not modelled (acknowledged §4); no stratification by AST method. |
| A4 per-class sample sizes | Partly | Table 1 is per species; per-task R/S counts are missing (R14-13). |
| B1 lineage confounding | Partly | SNP-cluster-disjoint subset and SHAP analysis (41% non-drug mass) are given; no ST-held-out split (R14-8). |
| B2 leakage / duplicates | Not addressed | No cross-BioSample deduplication; catalogue-curation circularity (R14-8). |
| B3 site confounding | Addressed | Held-out submitters with per-submitter spread (Table S5); BioProject overlap of 64% is disclosed in the body but not the abstract (R14-2). |
| C1 external validation | Addressed with caveat | External post-2025 set exists, but test sets were reused (R14-2). |
| C2 metrics beyond accuracy | Mostly | ECE, VME/ME and two EA definitions; Brier and sensitivity/specificity are missing despite being registered (R14-7). |
| C3 uncertainty | Addressed | Species-cluster CIs, LOSO and per-task CIs. |
| C4 split/CV/tuning documented | Addressed | §2.5, §2.8, Table S1. |
| C5 p ≫ n overfitting | Adequate | Min-count vocabulary, regularised learners, grouped CV. |
| C6 multiple testing | Addressed | Holm within families, with post hoc labels. |
| D1 rule baseline | Addressed, but redefined after unblinding (R14-9). | |
| D2 null model | Not addressed for MIC endpoints | AFT exact EA is below the majority predictor (R14-6). |
| D3 prior methods | Partly | Nguyen-style multiclass and Lipworth-style linear interval are included; no ResFinder comparison; the foil is a non-peer-reviewed deposit (R14-10). |
| E1 representativeness | Partly | Dominance of programmes is acknowledged; no geographic composition table. |
| E2 sampling bias | Acknowledged (§4), not probed. | |
| E3 temporal drift | Partly | The external set is defined by submission date, not collection date (acknowledged). |
| F1 interpretability | Addressed | TreeSHAP with drug-relevance share; the planned comparison with published effects was not done (disclosed). |
| F2 overstated mechanism | Minor residual (R14-14). | |
| F3 strain markers | Partly | SHAP shows lineage/co-resistance markers; no within-lineage test. |
| G1 data deposited | Pending | Repository URL and DOI are placeholders (R14-11). |
| G2 tool/DB versions | Partly | The catalogue DB is versioned, but per-isolate AMRFinderPlus versions are not (R14-8). |
| G3 environment | Addressed | requirements.txt is pinned and matches §2.13 (XGBoost 3.4.1, scikit-learn 1.9.1, SciPy 1.18.1, statsmodels 0.15.0, Python 3.13). |
| H1 reporting standard | Not addressed | No TRIPOD+AI checklist (R14-14). |
| H2 clinical applicability | Addressed | Claims are appropriately cautious; acceptance limits are reported. |
| H3 literature/novelty | Weak (R14-10). | |
| H4 clarity/jargon | Mostly good | Internal jargon remains in the Supplement (R14-1). |
| H5 figure quality | Adequate | Figure 3 is legible and its legend self-contained; figures are missing from the review PDF (R14-12). |

**Desk items:**
- **Scope:** fits the section.
- **Article type:** Original Research is appropriate.
- **Limits:** all met.
- **Mandatory statements:** present, but several are placeholders (R14-11). The generative-AI statement contradicts §2.11 (R14-1).
- **Plagiarism and self-overlap:** low risk. The similarity screen flagged one generic 8-gram that matches Sallam (2025), about the CLSI/EUCAST naming. The screen covered only 386 abstracts, so a full iThenticate check is still required at submission. Self-overlap with the cited Shuaibu deposit cannot be assessed from the kit, and the authors should declare any relationship to it.
- **Validity:** sound enough to review after the reporting fixes.

## 5. Scores (1–10)
- Novelty: 4
- Rigour: 6
- Statistics: 6
- Reproducibility: 7
- Clarity: 6
- Journal fit: 6

## 6. Recommendation
**Major revision.** Return the manuscript to the authors before external review. Issues R14-1 to R14-6 (integrity of the AI and review disclosure, abstract accuracy, the registered decision rule, the hierarchical-feature claim, and the MIC null-model result) and the placeholders in R14-11 must be resolved before the manuscript is sent to reviewers.
