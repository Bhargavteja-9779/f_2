# Response to Associate Editor (R10)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 11, limitation 3, open 4.

## R10-1 (MAJOR)

> Title/abstract overclaim: prereg failure rule met (RQ2 null; RQ3 significant only after splitting Holm family, preregistered-family adjusted p=0.116)

**Response:** In A2 the RQ3 Holm family is the registered one ("RQ3 (all stale-edition comparisons in one family)", Sec 2.10; PREREGISTRATION.md D2), and RQ3 is reported as "not supported" (Sec 3.6). RQ2 is reported as formally supported only on interval-aware EA, which is explicitly qualified in Sec 3.3: "By the preregistered decision rule, which accepted either bAcc or interval-aware EA, RQ2 was therefore supported. On records with an exactly measured MIC, however, the AFT model was worse". The title and Abstract no longer claim that the method transfers or stays valid.

*Where:* Title; Abstract; Sec 2.10; Sec 3.2–3.3; Sec 3.6. *Evidence:* results/V2_DECISION.md; results/statistics_v2.json; tables/Table5_portability.md. *Claimed status:* fixed.

## R10-2 (MAJOR)

> Preregistered exact-MIC EA omitted; AFT significantly worse than regression/multiclass and not better than majority; ECE not better; 'calibrated MICs' unsupported

**Response:** Exact EA is now reported as a preregistered secondary metric (Sec 2.9) and features in the Abstract ("lowered agreement on exactly measured MICs (−0.146)"). Sec 3.3: "median exact EA 0.613 against 0.776". Table 2 lists exact EA for every MIC-level method, including the majority predictor (0.649), so readers can see that AFT is below it on this metric. ECE is in Table 2. "Calibrated MICs" was removed.

*Where:* Sec 2.9; Sec 3.3; Table 2 (EA_exact_median, ECE_median); Abstract. *Evidence:* tables/Table2_methods.md; results/statistics_v2.json. *Claimed status:* fixed.

## R10-3 (MAJOR)

> Held-out labs are sub-units of the same NARMS programme (FDA-CFSAN/CVM/CDC/USDA); S. aureus test = one lab; Salmonella 86% in-cluster; test fraction 40% not 20%

**Response:** Partly addressed. Sec 2.5: "Submitter groups are not fully independent: several are partner laboratories of the same surveillance programmes, and 64% of locked-test isolates belong to a BioProject that also has training isolates". Sec 4 Discussion (limitations paragraph): "held-out submitter groups are not independent laboratories: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster, so the locked test resembles internal validation more than its name suggests". Still open: (i) Sec 2.5 still describes the locked test as holding "about a fifth" of each species' isolates, but Table 1 shows larger shares (e.g. Salmonella 3,937 locked-test vs 5,948 training isolates). (ii) The manuscript does not state that both S. aureus tasks have a single scorable test submitter (results/per_submitter_v2.csv).

*Where:* Sec 2.5; Sec 4 limitations. *Evidence:* data/splits/isolate_splits.csv; tables/Table1_data.md; results/per_submitter_v2.csv. *Claimed status:* open.

## R10-4 (MAJOR)

> Amendment A1-H1 failed (p=0.055) but reported as 'confirmed' via secondary cluster-disjoint subset; AFT-hier not better than hierarchical binary; 15 vs 16 tasks

**Response:** Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." The 15 vs 16 discrepancy is explained there and in PREREGISTRATION.md D8. The Abstract no longer calls the result confirmed.

*Where:* Abstract; Sec 3.5; PREREGISTRATION.md D8. *Evidence:* tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R10-5 (MAJOR)

> No CLSI M52/ISO 20776-2 metrics; VME defined as NS->S; AFT has highest VME among ML (0.090) vs rule 0.029; pooled VME 17% E. coli, 38% S. aureus

**Response:** VME and ME now follow the standard definitions on the three-category truth (Sec 2.9 "VME; resistant isolates called susceptible, among resistant isolates … (Humphries et al., 2018)"; experiment.py vme_std/me_std). Sec 3.4 reports pooled VME 0.077 for AFT vs 0.036 for the rule, a post hoc per-task VME excess of 0.052 (Holm p = 0.002), and that "Only 5 of 53 tasks met conventional acceptance limits … with the AFT model, and 8 with the rule". The Abstract says "all learners had higher pooled very-major-error rates than the rule". Not added: categorical agreement and minor-error rates.

*Where:* Sec 2.9; Sec 3.4 para 2; Figure 6B; Table 2; Abstract. *Evidence:* src/bpdrift/experiment.py; tables/Table2_methods.md; tables/TableS8_posthoc.md. *Claimed status:* fixed.

## R10-6 (MAJOR)

> Censoring 'mechanism' selectively reported (ambiguity metric rho=0.10 p=0.46 omitted; fresh non-replication); comparator codes >x as 4x not 2x and <=x above breakpoint as exact

**Response:** The "> x" coding is now 2x in all censored-as-exact comparators as the protocol states (A2 correction 2; tests test_exactify_codes_gt_as_2x, test_regexact_target_gt_as_2x; Sec 2.7 "≤ x as x, > x as 2x"). The mechanism analysis is exploratory and reports both metrics on main and A1 tasks (Sec 3.2; Table S7; Figure S1). Sec 3.2 also notes: "The large right-censoring effect reported in the first analysis did not persist after mis-parsed MICs were removed and the "> x" coding was made consistent". Coding "≤ x" as x is the preregistered definition and was kept.

*Where:* Sec 3.2 para 3; Sec 2.7; Supplementary Table S7; PREREGISTRATION.md A2 correction (2), D3. *Evidence:* src/bpdrift/experiment.py; tests/test_a2_fixes.py; results/mechanism_censoring_v2.json. *Claimed status:* fixed.

## R10-7 (MODERATE)

> Portability vs stale classifier is a strawman; EUCAST 'retrained' classifier tuned on CLSI 2026 BA; RQ3 NI margins not preregistered; 18 of 21 tasks

**Response:** Portability is now compared both with stale classifiers (the preregistered RQ3 family) and with classifiers retrained for the target edition (Sec 3.6; Figure 5; Table 5). The conclusion is negative: "a single MIC model can serve several editions without retraining, but on these data it offered no accuracy advantage over keeping a classifier per edition". With the EUCAST row fix, the CLSI–EUCAST comparison covers 33 tasks. On the NI margin we disagree: −0.02 bAcc is in PREREGISTRATION.md Sec 9 ("RQ3 non-inferiority analysis vs binary_harmonised on CLSI 2026: margin −0.02"). Residual, not changed: every method, including the edition-specific CLSI 2020 and EUCAST 2026 classifiers, is still tuned on inner-CV balanced accuracy under CLSI 2026 (src/bpdrift/experiment.py, tune(): PRIMARY_EDITION). Sec 2.8 states this for all methods but the manuscript does not discuss it as a possible disadvantage for the EUCAST classifier.

*Where:* Sec 3.6; Figure 5; Table 5; Sec 2.10. *Evidence:* tables/Table5_portability.md; src/bpdrift/experiment.py. *Claimed status:* fixed.

## R10-8 (MODERATE)

> Lineage structure only via post hoc cluster-disjoint subset; no clade-held-out split or lineage diagnostics

**Response:** We did not add a clade-held-out split. That would mean new test-set evaluations on data we have already seen twice. The overlap is now quantified and stated as a limitation: Sec 4 Discussion (limitations paragraph): "held-out submitter groups are not independent laboratories: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster, so the locked test resembles internal validation more than its name suggests". The external set has 1.8% BioProject overlap and "led to the same conclusions on the censoring and feature comparisons" (Sec 4). Cluster-disjoint results are reported for every RQ2 comparison (Table 3; Sec 3.2 "Results on cluster-disjoint isolates were similar").

*Where:* Sec 4 limitations; Sec 2.9 (cluster-disjoint isolates); Table 3. *Evidence:* tables/Table3_censoring.md. *Claimed status:* limitation.

## R10-9 (MODERATE)

> Off-series MIC values (~1500, e.g. 25, 5, 0.025) kept; E-test half-steps forced into two-fold intervals; animal/food isolates with human breakpoints; no ECOFF

**Response:** Sec 2.2: "MIC values more than 0.15 log2 units from the doubling-dilution series were removed (1,515 records, 0.4%)" (scripts/make_qc_v2.py). This also removes gradient-strip half-steps, which lie at least 0.4 log2 off the series, so they are no longer forced into two-fold intervals. The breakpoint point is a stated limitation: Sec 4 Discussion: "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference (Kahlmeter and Turnidge, 2023)"; Sec 2.4: "Human clinical breakpoints were applied to all isolates, including those from animals and food (Section 4).". Sec 3.7 also reports the human-source subgroup.

*Where:* Sec 2.2 (QC); Sec 2.4; Sec 4 limitations. *Evidence:* scripts/make_qc_v2.py; data/QC_V2.md. *Claimed status:* fixed.

## R10-10 (MODERATE)

> AMRFinderPlus DB version confounded with split (A. baumannii test on 2025-12-03.1 vs train 2026-08-07.1); stated DB range wrong (2026-10-29.1 present)

**Response:** The incorrect statement of the AMRFinderPlus database range was removed. Sec 2.1 now names only the catalogue version used for annotations (2026-10-29.1). The version confound is acknowledged only for the external set: Sec 4 Discussion: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change." We did not quantify or discuss the version difference between training and locked-test isolates (e.g. A. baumannii), so this part remains only partly addressed.

*Where:* Sec 2.1 (catalogue DB stated only for annotations); Sec 4 (external set). *Evidence:* data/derived/pd_genotypes.csv.gz. *Claimed status:* limitation.

## R10-11 (MODERATE)

> Tuning seed via Python hash() not reproducible across processes; methods/ablations get different random configs; prereg not in external registry

**Response:** Fixed as in R08-1 (CRC32 seeding, unit test). Each method, ablations included, still draws its own 12 configurations (the seed includes the method name), so ablations do not share configurations with the full model. That is the preregistered equal-budget design, which we kept. The registry point is a limitation: Sec 2.11 says the protocol was "registered in the repository", not in an external registry (see R08-7).

*Where:* Sec 2.8; Sec 2.11; PREREGISTRATION.md A2 correction (6). *Evidence:* src/bpdrift/experiment.py; tests/test_a2_fixes.py. *Claimed status:* fixed.

## R10-12 (MODERATE)

> Numerical inconsistencies (mixed Holm families in Table 2; 0.858 mean called median; 'before correction' vs Holm 0.019; EA in 'dilution'; access count 1186 vs 1341; 50 vs 53 tasks)

**Response:** All listed inconsistencies were corrected: Holm within the registered families only (Sec 2.10); means and medians labelled; no "before correction" wording; EA differences as proportions; the access count is generated from the log (2,628, equal to the number of rows in results/test_access_log.csv); inner-CV "of 50" statements removed, with 53 tasks used throughout.

*Where:* Sec 2.10; Sec 2.11; Sec 3.2–3.4; Tables 3–6. *Evidence:* results/test_access_log.csv; results/statistics_v2.json; scripts/check_numbers.py. *Claimed status:* fixed.

## R10-13 (MODERATE)

> Learning curve compares AFT-hier to non-hier comparators; 'lab coverage not model size' inference unidentifiable

**Response:** The learning curve and the inference drawn from it were removed (Sec 2.12: "The preregistered learning curve was not repeated after the corrections"; D5).

*Where:* Sec 2.12; PREREGISTRATION.md D5. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R10-14 (MINOR)

> Hand-built class rule undocumented; no ResFinder/PointFinder or prior-model benchmark

**Response:** Partly addressed. The rule is now documented in Sec 2.7: "calls an isolate non-susceptible when any determinant whose catalogue subclass covers the drug is present; chromosomal determinants present in essentially all isolates of a species (blaEC, blaADC, blaPDC, the OXA-51 and OXA-50 families and oqxAB) were not counted". No ResFinder/PointFinder or published MIC-model benchmark was added; it would need assemblies for all isolates rather than the AMRFinderPlus calls we use. The manuscript does not state this as a limitation.

*Where:* Sec 2.7 (rule documented). *Evidence:* src/bpdrift/rules.py; manuscript/rendered/manuscript.md. *Claimed status:* open.

## R10-15 (MINOR)

> Per-task S/I/R, censored and indeterminate counts not in main text

**Response:** Not addressed. Table 1 gives per-species counts (isolates, records, censored share, splits, tasks), and Supplementary Table S2 gives per-task bAcc with the number of test records and CIs. No table gives per-task S/I/R, censored and indeterminate counts.

*Where:* Table 1 (per species); Supplementary Table S2. *Evidence:* tables/Table1_data.md; tables/TableS2_per_task_bacc_locked_test.md. *Claimed status:* open.

## R10-16 (MINOR)

> Temporal set short (2025-26) and not lab-disjoint

**Response:** Acknowledged as a limitation: Sec 4 Discussion: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change." Sec 4 also reports its low BioProject overlap with training (1.8%).

*Where:* Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R10-17 (MINOR)

> Figure 3 label collisions and clipped values; outliers unlabelled

**Response:** Figure 3 was redrawn as a forest plot of mean paired differences with species-cluster CIs and win/loss counts and Holm p-values on the right. There are no point labels that can collide and no clipped axis. The old outlier scatter is now exploratory Supplementary Figure S1.

*Where:* Figure 3 (rebuilt as forest plot). *Evidence:* figures/Figure3_censoring.png; scripts/make_figures.py. *Claimed status:* fixed.

## R10-18 (MINOR)

> No TRIPOD(-AI) checklist; data availability statement/DOI missing; incomplete 2026 references

**Response:** Not addressed. No TRIPOD(-AI) checklist has been prepared. The data availability URL/DOI are placeholders for the human authors. The references were regenerated from Crossref/Zenodo records (scripts/verify_refs.py), which addresses incomplete 2026 entries.

*Where:* Data Availability Statement; References. *Evidence:* manuscript/build/matter.json. *Claimed status:* open.
