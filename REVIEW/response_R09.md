# Response to Reviewer R09 (writing and reporting)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 7, open 5.

## R09-1 (MAJOR)

> A1 reported as 'confirmed' although preregistered primary A1-H1 failed (Holm p=0.055); rescued by non-primary cluster-disjoint subset whose CI includes 0

**Response:** The word "confirmed" is gone. Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." The Abstract: "a registered confirmation on 15 further tasks was not significant"; the Discussion: "the registered fresh-task confirmation was not significant, so the effect needs confirmation on independent data before it is used as a default". The cluster-disjoint subset is no longer used to support A1.

*Where:* Abstract; Sec 3.5 para 3; Sec 4 para 3. *Evidence:* manuscript/rendered/manuscript.md; tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R09-2 (MAJOR)

> Mechanism analysis selectively reported: script's stated ambiguity-censoring metric null (rho=0.10, p=0.46); right-censoring metric reported instead, not labelled post hoc; metrics mixed; no test for 0.052 vs 0.013

**Response:** Both metrics, near-breakpoint (ambiguity) censoring and right censoring, are now reported side by side and labelled exploratory: "It did not on the main tasks (Spearman ρ = 0.01, p = 0.95) or with the share of right-censored records (ρ = 0.22, p = 0.12; Supplementary Figure S1, Supplementary Table S7)" (Sec 3.2). Sec 2.12 and PREREGISTRATION.md D3 record that the analysis is not preregistered. The untested dichotomised contrast was removed.

*Where:* Sec 3.2 para 3; Sec 2.12; Supplementary Table S7; Supplementary Figure S1; PREREGISTRATION.md D3. *Evidence:* results/mechanism_censoring_v2.json; tables/TableS7_mechanism_exploratory.md. *Claimed status:* fixed.

## R09-3 (MAJOR)

> About a dozen text statements contradict results/tables: means called medians (0.858, 0.827); Table 2 sign opposite to caption and text; external bacc Holm p=0.019 called 'before correction'; EA in 'dilutions'; 'numerically above' when 5/6; '34 of 50' really 34/16/3 of 53; 15 vs 16 tasks; CLSI years

**Response:** All statements were rewritten from the v2 results, and each number is now inserted by placeholder (R08-3). Specifically: means and medians are labelled (e.g. Sec 3.2 "mean bAcc difference of +0.019 … median +0.002"); EA differences are given as proportions ("+0.030"), with no "dilution" units; Holm-adjusted p-values are labelled as such; "numerically above" and "34 of 50" no longer appear; the 15 vs 16 fresh tasks are explained (Sec 3.5); tables were regenerated with explicit "AFT minus comparator" direction (Tables 3–6 headers "mean_diff"; figure axes "AFT minus comparator").

*Where:* Abstract; Secs 2.11, 3.2–3.6; Tables 2–6. *Evidence:* manuscript/rendered/manuscript.md; scripts/check_numbers.py; results/manuscript_values.json. *Claimed status:* fixed.

## R09-4 (MAJOR)

> Overclaiming: 'calibrated MICs' with no ECE/calibration reported; 'better when moving to CLSI' only vs stale classifier; 'decisive'; title says 'laboratories' and credits censoring for a transfer property binary classifiers share

**Response:** The words "calibrated" and "decisive" no longer appear in the manuscript. Portability is now reported against both stale and retrained classifiers. Sec 3.6 is titled "Re-reading MIC predictions under a new edition matched retrained classifiers but did not beat stale ones" and concludes "RQ3 was therefore not supported". The title no longer credits censoring-aware modelling. We kept "multi-laboratory" in the title because the data come from 115 submitter groups. The limitation that held-out groups are not independent laboratories is stated in Sec 2.5 and Sec 4. ECE is reported in Table 2 but not used for any claim.

*Where:* Title; Abstract; Sec 3.6; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## R09-5 (MAJOR)

> Figure 6B contradicts the interpretability claim: 5/8 top features for Kp levofloxacin are phenicol/aminoglycoside/blaTEM-1 markers (co-resistance/lineage confounding)

**Response:** The Kp–levofloxacin panel was replaced by a distribution over all 53 tasks (Figure 6C), and the interpretability claim was rewritten: "In a median task, 59% of the SHAP mass of the ten leading features fell on determinants whose catalogue subclass covers the drug, and in 17 of 53 tasks less than half did … the remainder fell on other determinants, such as markers of co-resistance or lineage, which predict susceptibility only as long as the population structure of the training data holds" (Sec 3.7). Remaining issue: the determinant-count feature is excluded from this share without saying so (see R12-4).

*Where:* Sec 3.7 para 3; Figure 6C and caption. *Evidence:* results/shap_top10_aft_hier_v2.csv; figures/Figure6_errors_and_determinants.png. *Claimed status:* fixed.

## R09-6 (MODERATE)

> Terminology: laboratories vs submitter groups; eight species vs eight taxonomic groups (E. hormaechei absent); RQ2/RQ4/v1/A1 undefined; code names in tables

**Response:** Partly addressed. RQ2a/RQ2b/RQ3/RQ4 and the amendment are defined in the last paragraph of the Introduction. "v1" no longer appears in the text ("first analysis"). Submitter groups are defined in Sec 2.2/2.5, and Sec 4 says "held-out submitter groups are not independent laboratories". Still open: Sec 3.7 ("in some laboratories", "held-out laboratories") still uses laboratory for submitter group. Sec 2.1 lists eight taxonomic groups including Enterobacter, while Table 1 lists eight species without Enterobacter. Supplementary Table S2 still uses code names (aft_xgb, reg_exact_xgb, …) as column headers, although main tables use descriptive names.

*Where:* Sec 2.1; Sec 2.5; Sec 3.7 heading; Supplementary Table S2. *Evidence:* manuscript/rendered/manuscript.md; tables/TableS2_per_task_bacc_locked_test.md. *Claimed status:* open.

## R09-7 (MODERATE)

> Methods/reporting gaps: comparator (iv) wording; unused CLSI R rule; no-S-category agents; preregistered analyses unreported (per-task CIs, by-submitter errors, SHAP vs Lipworth, memory); Supplementary Methods missing; EUCAST covers only 21/53 tasks; no flow diagram or per-task counts

**Response:** Mostly addressed. Comparator definitions are rewritten (Sec 2.7) and agents without a CLSI S category are discussed (Sec 3.1). Per-task CIs are in Supplementary Table S2 (AFT_ci_lo/hi), per-submitter results in Table S5 and memory/prediction time in Table S6. The SHAP comparison with Lipworth et al. is declared not done (Sec 2.12; D6). Supplementary Methods (the protocol with deviations and amendments) are in the Supplementary Material, and EUCAST coverage was fixed (R08-2). Not done: Figure 1 is a design schematic without record counts at each filtering step (no flow diagram), and per-task record/category counts are not in the main text (see R10-15).

*Where:* Sec 2.7; Sec 2.12; Supplementary Tables S2, S5, S6; Supplementary Methods. *Evidence:* manuscript/rendered/manuscript.md; tables/; manuscript/Supplementary_Material.pdf. *Claimed status:* open.

## R09-8 (MODERATE)

> Figures: label overlap and undeclared clipping (Fig 3); text overflow (Fig 1); no panel letters (Fig 5); ambiguous breakpoint line (Fig 6A); misleading 0 category (Fig 2B); Fig 2C mismatches text; stale Fig 7; Table 1, Table 4, Table S2, Fig 1, Fig 4B never cited

**Response:** Partly addressed. Figures 3–6 were redrawn as labelled forest/scatter panels with panel letters, no clipping and the breakpoint line described in the caption (Figure 6A "the dashed line marks the breakpoint"). Old Figure 7 was removed, and Tables 1–6 are all cited. Still open: Figure 1 is not cited anywhere in the text, and neither are Supplementary Tables S2 and S4. In Figure 1 the line "CLSI 2020 · CLSI 2026 · EUCAST 2026" reaches the box border. Figure 2B still shows a 0 category (2 tasks) that the caption does not explain. Figure 2C does not show the Campylobacter value cited in Sec 3.1 (R08-6).

*Where:* Figures 1–6; figure citations in text. *Evidence:* figures/*.png; manuscript/rendered/manuscript.md. *Claimed status:* open.

## R09-9 (MODERATE)

> Citations: Nguyen 2018a/b vs reference list 2018/2019 mismatch; six references never cited (incl. directly relevant Weis 2022, VanOeffelen 2021); Tamma year convention; Kim 2022 review cited as a classifier; formatting. All 30 DOIs resolve

**Response:** The list was rebuilt from cited DOIs (scripts/verify_refs.py, Crossref/Zenodo metadata). All 33 entries are cited in the text, including McDermott 2016, CRyPTIC 2024, Kahlmeter 2023, Elseifi 2026 and VanOeffelen 2021 (Sec 1, Sec 4). Nguyen et al. are cited as 2018 and 2019, matching the list, and Tamma 2022 and 2023 are separate entries. Uncited items (Weis 2022, Paidisetty) were removed. Kim et al. 2022 is a review; it is still cited among the classifier references in Sec 1 as an overview of that family. We consider this acceptable but can move it if the editor prefers.

*Where:* References (manuscript/references/references.md); in-text citations. *Evidence:* manuscript/references/references.md; manuscript/references/verification.csv; scripts/verify_refs.py. *Claimed status:* fixed.

## R09-10 (MODERATE)

> Frontiers non-compliance: no word/figure/table counts, no line/page numbers, no italics for species/genes, abbreviation in title, placeholder data availability and authors, AI disclosure lacks version and Methods mention, no Supplementary section

**Response:** Partly addressed. A Supplementary Material section now exists (Tables S1–S8, Figure S1, Supplementary Methods), and the Generative AI statement describes the agent's role. Still open: authors, affiliations, contributions, funding, data DOI and the exact AI model version are placeholders for the human authors. The DOCX builder (build_docx.js) does not add line numbers or word/figure/table counts, and species and gene names in the body are not italicised. Methods do not mention AI use, and the title still contains the abbreviation "MICs".

*Where:* Front/back matter (manuscript/build/matter.json); DOCX build. *Evidence:* manuscript/build/matter.json; manuscript/build/build_docx.js. *Claimed status:* open.

## R09-11 (MINOR)

> Long sentences (mean 28.4 words; 14 over 50 words); loaded word 'honest'; abstract overstates coverage; no explicit hypotheses in Introduction

**Response:** Partly addressed. "honest" no longer appears. The Introduction ends with explicit questions (RQ2a, RQ2b, RQ4, RQ3, amendment A1), and the Abstract no longer overstates coverage (it gives eight species in the data and seven in the tasks via Sec 2.5). Not addressed: sentence length. A rough count on the rendered text still gives about 29 words per sentence on average and around 19 sentences over 50 words.

*Where:* Whole text; Sec 1 last paragraph. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R09-12 (MINOR)

> Switching between means and medians hides zero-inflated, skewed differences (median 0.000 vs mean 0.875/0.836); report both, labelled

**Response:** Every comparison now reports both mean and median paired differences (Sec 2.10; Tables 3–6 columns mean_diff and median_diff), and Table 2 gives both bAcc_mean and bAcc_median. The text labels which one is quoted, e.g. Sec 3.2 "mean bAcc difference of +0.019 … median +0.002".

*Where:* Sec 2.10; Sec 3.2; Tables 2–6. *Evidence:* tables/Table2_methods.md; tables/Table3_censoring.md. *Claimed status:* fixed.
