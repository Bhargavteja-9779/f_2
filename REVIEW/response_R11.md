# Response to Reviewer R11 (final rejector)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 12, limitation 4, open 3.

## R11-1 (FATAL)

> Prereg failure rule met (RQ2 null on primary; RQ3 significant only via undisclosed per-scenario Holm split, preregistered-family adjusted p=0.116; A1-H1 p=0.055) yet title/abstract claim method transfers and stays valid

**Response:** See R10-1 and R11-4. The RQ3 family is the registered one and RQ3 is "not supported" (Sec 3.6). RQ2 holds only on interval-aware EA, and Sec 3.3 shows the opposite result on exact EA. The A1 confirmation "was not significant" (Sec 3.5). The title and Abstract no longer claim that the method transfers or stays valid.

*Where:* Title; Abstract; Sec 3.3; Sec 3.6; Sec 2.10. *Evidence:* results/V2_DECISION.md; results/statistics_v2.json. *Claimed status:* fixed.

## R11-2 (MAJOR)

> Preregistered exact-MIC EA unreported: AFT 0.551 vs regression 0.725, multiclass 0.670, majority 0.674; ECE not better; 'calibrated MICs' false

**Response:** See R10-2. Exact EA is reported (Sec 3.3, Table 2): in v2 median exact EA is 0.613 for AFT, 0.776 for censored-as-exact regression, 0.650 for the multiclass model and 0.649 for the majority predictor. "Calibrated" was removed.

*Where:* Sec 3.3; Table 2; Abstract. *Evidence:* tables/Table2_methods.md. *Claimed status:* fixed.

## R11-3 (MAJOR)

> Held-out 'labs' are NARMS partner centres (FDA-CFSAN/CVM/CDC/USDA); S. aureus test one lab; lab transfer untested

**Response:** Acknowledged as a limitation (Sec 2.5: "several are partner laboratories of the same surveillance programmes"; Sec 4 Discussion (limitations paragraph): "held-out submitter groups are not independent laboratories: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster, so the locked test resembles internal validation more than its name suggests"). We agree that transfer to truly new laboratories is only partly tested; the external set is the more independent test (Sec 4). Not stated in the manuscript: the S. aureus tasks have one scorable test submitter each (see R10-3).

*Where:* Sec 2.5; Sec 4 limitations. *Evidence:* results/per_submitter_v2.csv. *Claimed status:* limitation.

## R11-4 (MAJOR)

> Amendment A1-H1 failed but called confirmed; AFT-hier not better than hierarchical binary (mean -0.004); 15 of 16 tasks

**Response:** Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." On the main tasks, hierarchical AFT did not differ from the hierarchical binary classifier (Holm p = 0.16, Table 6).

*Where:* Abstract; Sec 3.5; Table 6. *Evidence:* tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R11-5 (MAJOR)

> AFT has highest VME of ML methods (0.090) vs rule 0.029; nonstandard VME; no CA/minor errors/acceptance criteria

**Response:** See R10-5. VME/ME use the standard definitions. The rule's lower VME (0.036 vs 0.077 pooled) is in the Abstract, Sec 3.4 and Figure 6B, and the acceptance limits (VME ≤ 1.5%, ME ≤ 3%) are applied. Categorical agreement and minor errors are still not reported.

*Where:* Sec 2.9; Sec 3.4; Figure 6B; Abstract. *Evidence:* tables/Table2_methods.md; tables/TableS8_posthoc.md. *Claimed status:* fixed.

## R11-6 (MAJOR)

> Censoring mechanism post hoc, one of two metrics (other rho=0.10 p=0.46), fails fresh replication; comparator codes >x as 4x (not 2x) and <=x above breakpoint as exact

**Response:** See R10-6. Both metrics are reported for main and fresh tasks, the analysis is labelled exploratory, and the "> x" coding follows the protocol (2x).

*Where:* Sec 3.2 para 3; Supplementary Table S7 / Figure S1; Sec 2.7; PREREGISTRATION.md D3. *Evidence:* results/mechanism_censoring_v2.json. *Claimed status:* fixed.

## R11-7 (MAJOR)

> Portability vs never-retrained classifier is strawman; ties with retrained; EUCAST classifier tuned on CLSI 2026 BA; text contradicts Table 3

**Response:** See R10-7. Sec 3.6 matches Table 5 (e.g. +0.031, Holm p = 0.29 for CLSI 2020 → 2026; −0.008, Holm p = 0.87 for EUCAST → CLSI). Residual, not changed: every method, including the edition-specific CLSI 2020 and EUCAST 2026 classifiers, is still tuned on inner-CV balanced accuracy under CLSI 2026 (src/bpdrift/experiment.py, tune(): PRIMARY_EDITION). Sec 2.8 states this for all methods but the manuscript does not discuss it as a possible disadvantage for the EUCAST classifier.

*Where:* Sec 3.6; Figure 5; Table 5. *Evidence:* tables/Table5_portability.md; src/bpdrift/experiment.py. *Claimed status:* fixed.

## R11-8 (MODERATE)

> Config sampling seeded with Python hash() (non-deterministic); ablations use different config draws; release run resumed after code fix

**Response:** Seeding is fixed (R08-1). The A2 run was started after the A2 code commit (first A2 access in results/test_access_log.csv is logged with commit 24f91a62b). It was resumed after worker restarts without code changes to the models. Ablations draw their own configurations by design (see R10-11). The v1 resumption after a code fix is disclosed in PREREGISTRATION.md D1 and superseded.

*Where:* Sec 2.8; PREREGISTRATION.md A2 correction (6), D1. *Evidence:* src/bpdrift/experiment.py; results/test_access_log.csv. *Claimed status:* fixed.

## R11-9 (MODERATE)

> AMRFinderPlus DB version confounded with split; stated DB range wrong

**Response:** See R10-10. The incorrect range was removed. The version confound is acknowledged for the external set only (Sec 4 Discussion: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change."). For the locked test it is not quantified.

*Where:* Sec 2.1; Sec 4 (external set). *Evidence:* data/derived/pd_genotypes.csv.gz. *Claimed status:* limitation.

## R11-10 (MODERATE)

> ~1500 off-series MIC values; E-test half-steps mis-intervalled; animal isolates with human breakpoints; no ECOFF

**Response:** See R10-9. Off-series values, including gradient-strip half-steps, were removed (Sec 2.2). The use of human breakpoints for animal isolates is a stated limitation: Sec 4 Discussion: "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference (Kahlmeter and Turnidge, 2023)"; Sec 2.4: "Human clinical breakpoints were applied to all isolates, including those from animals and food (Section 4)."

*Where:* Sec 2.2; Sec 4 limitations. *Evidence:* scripts/make_qc_v2.py; data/QC_V2.md. *Claimed status:* fixed.

## R11-11 (MODERATE)

> No clade/ST-held-out evaluation; cluster-disjoint only a subset (Salmonella 14%)

**Response:** See R10-8. No clade-held-out evaluation was added. The overlap is quantified and stated: Sec 4 Discussion (limitations paragraph): "held-out submitter groups are not independent laboratories: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster, so the locked test resembles internal validation more than its name suggests".

*Where:* Sec 4 limitations; Table 3 (cluster-disjoint). *Evidence:* tables/Table3_censoring.md. *Claimed status:* limitation.

## R11-12 (MODERATE)

> Multiple numerical/statistical inconsistencies (mixed Holm families, mean called median, 'before correction', EA units, access count, 50 vs 53 tasks)

**Response:** See R10-12.

*Where:* Secs 2.10–3.6. *Evidence:* results/statistics_v2.json; results/test_access_log.csv. *Claimed status:* fixed.

## R11-13 (MODERATE)

> Learning curve compares hier vs non-hier comparators; lab-coverage inference unidentifiable

**Response:** See R10-13.

*Where:* Sec 2.12; PREREGISTRATION.md D5. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R11-14 (MINOR)

> No ResFinder/PointFinder or prior MIC-model benchmark; rule mapping undocumented

**Response:** See R10-14.

*Where:* Sec 2.7. *Evidence:* src/bpdrift/rules.py. *Claimed status:* open.

## R11-15 (MINOR)

> Per-task class/censoring counts missing from main text

**Response:** See R10-15. Not addressed.

*Where:* Table 1; Supplementary Table S2. *Evidence:* tables/Table1_data.md. *Claimed status:* open.

## R11-16 (MINOR)

> Temporal set short and not lab-disjoint

**Response:** See R10-16. Sec 4 Discussion: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change."

*Where:* Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R11-17 (MINOR)

> Figure 3 label collision/clipping; Figure 4 outliers unlabelled

**Response:** Figure 3 was rebuilt (see R10-17). The old censoring-mechanism scatter (former Figure 4) is now exploratory Supplementary Figure S1 with Spearman statistics in the legend. Its outlying tasks are still unlabelled; Supplementary Table S2 identifies tasks by name.

*Where:* Figure 3; Supplementary Figure S1. *Evidence:* figures/Figure3_censoring.png; figures/FigureS1_mechanism_exploratory.png. *Claimed status:* fixed.

## R11-18 (MINOR)

> No TRIPOD(-AI); data availability/DOI missing; prereg not in external registry

**Response:** Not addressed: no TRIPOD(-AI) checklist; the data availability URL/DOI are placeholders for the human authors. The registry point is stated as a limitation (see R08-7).

*Where:* Data Availability Statement; Sec 2.11. *Evidence:* manuscript/build/matter.json. *Claimed status:* open.

## R11-19 (MINOR)

> Abstract calls 11/4, p=0.055 a 'consistent improvement'

**Response:** The Abstract no longer contains "consistent improvement"; it says: "a registered confirmation on 15 further tasks was not significant".

*Where:* Abstract. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.
