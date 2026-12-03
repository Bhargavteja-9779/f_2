# Response to Reviewer 3, statistics (R16)

Manuscript version answered: v3 (amendment A3 controls and experiments; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. v3 renumbered sections, tables and figures: the rule comparison is now Sec 3.5, portability Sec 3.6, hierarchical features Sec 3.7, errors and subgroups Sec 3.8; v2 Tables 4, 5 and 6 are now Tables 5, 6 and 7 (new Table 4 = amendment A3); v2 Tables S5, S7 and S8 are now Tables S7, S5 and S6.

One correction the authors must flag themselves, although it does not belong to an R16 issue directly: the "share of the discard penalty explained by size" (A3, E2) is computed as its complement in scripts/a3_statistics.py (line ~87). Size explains about 26% (0.055 of 0.209), not the 74% printed in the Abstract and Sec 3.2; 74% is the share due to training-set composition. This will be corrected together with R15-2 and R17-1.

Claimed status (for the independent verifier; the authors do not close issues): fixed 2, limitation 2, open 13.

## R16-1 (MAJOR)

> Task-level Wilcoxon treats 53 tasks in 7 species (shared isolates/submitters) as independent; species-level reanalysis gives p=0.094 (AFT hier gain), 0.56 (reg hier gain); several 'Holm p<0.001' claims have species-cluster CIs including zero; need cluster-aware primary model (LMM/GLMM or species sign-flip)

**Response:** Partly addressed. Amendment A3 made the species-cluster bootstrap the primary inference before any A3 analysis was run, and Sec 2.10 now says: "the primary inference, fixed by amendment A3, is the mean paired difference with a 95% confidence interval from a two-stage bootstrap that resamples species and then tasks within species (10,000 resamples). A difference is called supported only when this interval excludes zero … The registered task-level Wilcoxon signed-rank tests … are reported as secondary; they treat tasks as independent and are therefore anti-conservative." The Abstract now quotes CIs, not Holm p-values, and Sec 3.7 reports that the hierarchical gains' intervals include zero. Still open: (i) some Results sentences still rest on the Wilcoxon where the cluster CI includes zero, e.g. Sec 3.3 "with exact EA the difference was −0.146 (8/44 tasks; Holm p < 0.001)" (CI −0.252 to +0.006, Table 3) and Sec 3.5 "its per-task VME exceeded the rule's by 0.052 (Holm p = 0.002)" (CI −0.009 to +0.110, Table S6); (ii) no mixed model or species-level sign-flip test was fitted, and the under-coverage of a percentile bootstrap with seven clusters is not discussed beyond "The task-level inference rests on seven species, which is why most species-cluster intervals are wide" (Sec 4); (iii) Table 1 does not give the number of held-out submitters per species.

*Where:* Sec 2.10; Sec 3.3; Sec 3.5; Sec 3.7; Sec 4; Abstract. *Evidence:* experiments/PREREGISTRATION.md (A3); scripts/a3_statistics.py; results/a3/statistics_a3.json; tables/Table3_censoring.md; tables/TableS6_posthoc.md. *Claimed status:* open.

## R16-2 (MAJOR)

> RQ2 declared supported via OR rule on interval-aware EA (no multiplicity control across endpoints) that authors themselves call a metric artefact; sidesteps preregistered failure clause (Sec 10)

**Response:** Partly addressed. Sec 3.3 now reports the primary-endpoint result first ("the registered primary comparison … gave a mean bAcc difference of +0.019 (CI −0.002 to +0.043; 30/19 tasks; Holm p = 0.19)") and says: "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met; given the cluster interval that includes zero and the opposite result on exact MICs, we do not read it as support for the censored likelihood." Still open: the manuscript does not state that, by our reading, the method claim falls into the protocol's failure branch (Sec 10: "if neither RQ2 nor RQ3 is supported, the method claim fails"), and it does not note that the OR rule has no error control across the two endpoints.

*Where:* Sec 3.3 para 4; Sec 3.6; PREREGISTRATION.md Sec 10. *Evidence:* tables/Table3_censoring.md; experiments/PREREGISTRATION.md. *Claimed status:* open.

## R16-3 (MAJOR)

> 'Features matter more than censoring model' / 'more than any choice of loss' untested; difference-of-differences mean +0.008 (p=0.17, species CI -0.030..+0.039); AFT vs multiclass loss effect (+0.027) equals hierarchical gain

**Response:** Partly addressed. Both phrases were removed from the Abstract and Conclusion, and the Sec 3.7 heading is now "Catalogue-hierarchical features helped every learner, but the confirmation failed". Still open: Sec 4 keeps an untested comparative claim, "Hierarchical features gave the largest numerical gains of any design choice". No formal contrast of the two effects was added, and the claim is not true against discarding censored records (0.187).

*Where:* Abstract; Sec 3.7 heading; Sec 4 para 5; Sec 5. *Evidence:* manuscript/rendered/manuscript.md; tables/TableS6_posthoc.md; tables/Table5_comparators.md. *Claimed status:* open.

## R16-4 (MAJOR)

> Null RQ2 result read as 'did not improve' without TOST/power; CI upper +0.043 exceeds 0.02 margin; MDE ~0.025; mean +0.019 driven by 3 tasks (E. coli-levofloxacin +0.338), median +0.002; Discussion misquotes as 'about 0.01'

**Response:** Partly addressed. An equivalence test with the registered ±0.02 margin is now reported in Sec 3.3: "Neither a difference nor equivalence within ±0.02 was shown (90% CI +0.001 to +0.039)", and Sec 4 says "a difference neither shown nor excluded". Still open: (i) the Abstract ("did not change balanced accuracy on real data relative to collapsing censored values to exact numbers (+0.019, CI −0.002 to +0.043)") and the Conclusion ("did not change categorical accuracy on real data") still use equivalence wording; (ii) Sec 4 still says "about 0.01"; (iii) medians are not quoted in the Abstract; (iv) no per-task forest plot and no examination of the outlying tasks (E. coli–levofloxacin and the two A. baumannii tasks) were added; (v) no power analysis.

*Where:* Abstract; Sec 3.3 para 1; Sec 4 para 1; Sec 5. *Evidence:* tables/Table3_censoring.md; results/a3/statistics_a3.json (rescore E7_all_bacc, ci90). *Claimed status:* open.

## R16-5 (MAJOR)

> Registered A1-H2 non-inferiority (aft_hier vs binary_harmonised_hier, margin -0.02) on fresh tasks not reported and fails (median lower bound -0.022; species CI -0.109); fresh external set favours comparator (3/9, CI -0.078..-0.007)

**Response:** Partly addressed. Sec 3.7 now reports the failure on the fresh locked test: "−0.032 against the hierarchical classifier (CI −0.109 to +0.005), so the registered non-inferiority against that classifier (margin −0.02) was not shown." Still open: the registered estimator (one-sided bound of the median) is not reported, and the fresh external result (−0.033, CI −0.078 to −0.007, 3/9 tasks) appears only in Table 7, not in the text or Abstract.

*Where:* Sec 3.7 para 2; Table 7. *Evidence:* tables/Table7_hierarchical.md; results/statistics_v2.json (A1_fresh_*). *Claimed status:* open.

## R16-6 (MODERATE)

> Main-task A1 comparisons labelled 'registered' though A1 designates them post hoc; same comparisons appear in two Holm families with different adjusted p (0.187/0.281; 0.177/0.532; 0.155/0.311)

**Response:** Not addressed in the tables. The text labels the main-task hierarchical effects as post hoc (Sec 2.12 "Not prespecified and labelled post hoc: the effect of hierarchical features within each learner"; Sec 3.7 "post hoc"), and the phrase "for three of the four learners" is gone. However, Table 7 still labels the 53-main-task rows "A1 (registered)", and the duplicated comparisons with different Holm p remain: AFT vs censored-as-exact regression 0.187 (Table 3, RQ2) and 0.281 (Table 5, RQ4); hierarchical AFT vs hierarchical regression 0.177 (A1) and 0.532 (A2 controls); hierarchical AFT vs hierarchical classifier 0.155 and 0.311 (Table 7).

*Where:* Tables 3, 5 and 7; Sec 2.12; Sec 3.7. *Evidence:* tables/Table7_hierarchical.md; tables/Table3_censoring.md; tables/Table5_comparators.md. *Claimed status:* open.

## R16-7 (MODERATE)

> Tasks with 1-6 minority test isolates weighted equally in tests/means; VME acceptance judged on point estimates (0/6 errors has 46% upper bound); need minimum counts, inverse-variance pooling, exact CIs

**Response:** Not addressed. Tasks are still weighted equally, no minimum per-class test count was introduced, per-task VME/ME have no exact CIs, and Sec 3.5 still judges acceptance on point estimates ("Only 5 of 53 tasks met conventional acceptance limits … with the AFT model, and 8 with the rule").

*Where:* Sec 2.5; Sec 2.10; Sec 3.5; Table 2. *Evidence:* tables/Table2_methods.md. *Claimed status:* open.

## R16-8 (MODERATE)

> Exact-EA denominators tiny and laboratory-selected (median 76; 0-18 in 7 tasks); MIC models tuned on bAcc not EA, confounding the exact-EA penalty; explanation untested

**Response:** Partly addressed; the rest is stated. The selection is now described in Sec 2.9: "because exact records are a selected subset (in the median task 22% of records), it describes MIC prediction where the panel resolved the MIC, not for all isolates." The tuning confound was examined for the AFT scale on training data (A3, E5; Sec 3.3): "Part of the exact-MIC loss comes from the scale σ, which the registered protocol tuned on bAcc. Exact EA fell from 0.62 at σ = 0.5 to 0.41 at σ = 2 in cross-validation". The controlled re-censoring (E1) evaluates exact EA on validation folds without laboratory selection of exact records and also finds the interval likelihood lower in eight of nine scenarios. Not done: restricting test exact EA to tasks with enough exact records, stratifying it by submitter, and tuning all MIC models on EA.

*Where:* Sec 2.9; Sec 3.3 paras 2–3; Table 4 (E1, E5). *Evidence:* results/a3/statistics_a3.json (E1, E5); results/a3/e5_task_level.csv. *Claimed status:* limitation.

## R16-9 (MODERATE)

> Abstract claim that all learners had higher pooled VME than rule lacks inference; pooled VME dominated by E. coli (42%) and Salmonella (34%); per-task PH2 VME tests non-significant on locked test

**Response:** The Abstract claim was removed. Sec 3.5 presents pooled rates as descriptive and threshold-dependent ("these profiles depend on the operating point"), and reports the cluster-aware comparison at a training-prevalence threshold: "the per-task VME differences between learners and the rule were all inconclusive (AFT +0.035, CI −0.014 to +0.064)". Pooled rates still have no CI (Table 2), and the post hoc Holm p for the 0.5-threshold VME excess is discussed under R16-1.

*Where:* Abstract; Sec 3.5 para 2; Table 4 (E4). *Evidence:* results/a3/statistics_a3.json (rescore E4_vme_std_*); tables/Table2_methods.md. *Claimed status:* fixed.

## R16-10 (MODERATE)

> Exploratory censoring correlation selectively reported: hierarchical pair rho=0.305 p=0.026 (Table S7) omitted while text concludes 'It did not' and effect 'did not persist'; no correction over 8 correlations

**Response:** Partly addressed. "It did not" and "did not persist" were removed; Sec 3.3 now says "An exploratory analysis found no association between the AFT gain and the share of censored training records near the breakpoint (Spearman ρ = 0.01, p = 0.95) or of right-censored records (ρ = 0.22; Supplementary Table S5, Supplementary Figure S1)". Still open: the hierarchical pair (ρ = 0.305, p = 0.026 for the right-censored share, main tasks; Table S5) is still not mentioned in the text, and there is no correction across the eight correlations.

*Where:* Sec 3.3 para 1; Supplementary Table S5. *Evidence:* tables/TableS5_mechanism_exploratory.md. *Claimed status:* open.

## R16-11 (MODERATE)

> Hierarchical features motivated by locked-test error analysis then credited on same locked test; 2,628 test accesses, >150 p-values, fragmented Holm families, post hoc effect foregrounded in abstract

**Response:** The post hoc effect is no longer in the Abstract or Conclusion. Its test-informed origin is stated in Sec 2.6 ("designed after an error analysis of the first release run that used locked-test predictions, so it is test-informed") and Sec 2.11, and Sec 3.7 ends: "The representation effect is a post hoc, test-informed observation on the main tasks and remains unconfirmed." Inferential claims are limited by the A3 primary rule (Sec 2.10; Wilcoxon/Holm secondary). The number of reported p-values was not reduced, and no global error control was added.

*Where:* Abstract; Sec 2.6; Sec 2.10; Sec 2.11; Sec 3.7; Sec 4 para 5. *Evidence:* manuscript/rendered/manuscript.md; experiments/PREREGISTRATION.md (A1, A3). *Claimed status:* fixed.

## R16-12 (MODERATE)

> Registered median-based NI bound degenerate (0.000); silent switch to mean species CI; NI only on seen locked test, not shown on external (EUCAST lower -0.045); abstract claims NI for CLSI 2020 with no reported comparison

**Response:** Partly addressed. The Abstract no longer claims non-inferiority to classifiers retrained for each edition, and the switch to species-cluster intervals is now registered (A3; Sec 2.10). Still open: Sec 3.5 still states "The AFT model was non-inferior to the CLSI 2026 classifier (species-cluster interval of the mean difference −0.002 to +0.032, margin −0.02)" on the locked test only, without the registered median-based bound, without explaining its degeneracy, and without the external-set result.

*Where:* Abstract; Sec 2.10; Sec 3.5 para 1; Sec 3.6; Table 6. *Evidence:* results/statistics_v2.json (NI_*); tables/Table5_comparators.md; tables/Table6_portability.md. *Claimed status:* open.

## R16-13 (MODERATE)

> No power/sample-size justification; A1 confirmation on 15 tasks had ~40% power (MDE ~0.056-0.065 vs target 0.027); learning curve dropped (D5)

**Response:** Not addressed. No power or minimum-detectable-effect calculation is reported for any confirmatory test. Sec 3.7 now calls the A1 confirmation "failed", but its low power is not stated. The learning curve remains unreported (Sec 2.11; Deviation D5).

*Where:* Sec 2.11; Sec 3.7; PREREGISTRATION.md Sec 9, A1, D5. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* open.

## R16-14 (MINOR)

> Audit 95% CI (2.7-2.8%) bootstraps records, not submitters/isolates as registered (D9), printed without caveat

**Response:** A caveat was added in the text, but the interval was not recomputed. Sec 3.1: "2.8% disagreed (95% CI 2.7%–2.8%, records resampled; Deviation D9)". D9 states that these intervals "understate uncertainty for clustered records and are reported as descriptive". A submitter-cluster bootstrap was not run.

*Where:* Sec 3.1; PREREGISTRATION.md D9. *Evidence:* scripts/audit_rq1.py; results/audit_rq1.json. *Claimed status:* limitation.

## R16-15 (MINOR)

> Registered effect size (median with task-bootstrap CI) computed but not reported; abstract quotes means where medians are ~0

**Response:** Not addressed. Tables 3, 5, 6 and 7 give the median paired difference but not its task-bootstrap CI. The Abstract still quotes means only (e.g. +0.019, whose median is +0.002; Table 3). The change to the mean as primary effect is now registered (A3).

*Where:* Abstract; Tables 3, 5–7, S6. *Evidence:* tables/Table3_censoring.md; experiments/PREREGISTRATION.md (A3, D10). *Claimed status:* open.

## R16-16 (MINOR)

> Human vs non-human subgroup compared via medians over unmatched task sets, no paired test

**Response:** Not addressed. Sec 3.8 still compares medians: "median bAcc 0.853 for AFT and 0.890 for the rule, in 40 tasks … than on isolates from animals, food and the environment (0.930 and 0.930)". No paired within-task difference with a cluster-aware CI was added.

*Where:* Sec 3.8 para 2. *Evidence:* results/subgroup_human_v2.csv. *Claimed status:* open.

## R16-17 (MINOR)

> Per-task CIs bootstrap isolates ignoring submitter clustering and only for AFT; ECE reported for deterministic rule

**Response:** Not addressed. Supplementary Table S2 still gives isolate-bootstrap CIs for AFT only (AFT_ci_lo, AFT_ci_hi), and Table 2 still reports ECE for the AMRFinderPlus class rule (0.088 locked).

*Where:* Supplementary Table S2; Table 2. *Evidence:* tables/TableS2_per_task_bacc_locked_test.md; tables/Table2_methods.md. *Claimed status:* open.
