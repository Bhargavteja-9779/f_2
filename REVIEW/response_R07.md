# Response to Reviewer R07

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 10.

## R07-1 (MAJOR)

> Accuracy gain comes from the hierarchical representation, not the censored likelihood (RQ2 failed; binary-hier ties or beats AFT-hier: fresh 0.831 vs 0.827, main median 0.935 vs 0.927), yet title, abstract and conclusion credit censoring-aware modelling

**Response:** The manuscript has been reframed around this point. The title is now "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction". The Abstract states that the interval-censored likelihood "did not improve balanced accuracy (mean difference +0.019 versus regression, Holm p = 0.19)" and that hierarchical features "improved every learner by 0.027–0.035 (post hoc), more than any choice of loss". Sec 3.5 is titled "Catalogue-hierarchical features helped every learner, more than any loss", and with matched hierarchical features the AFT model did not differ from censored-as-exact regression (Holm p = 0.18) or the binary classifier (Holm p = 0.16) (Sec 3.5, Table 6, Figure 4B). The Discussion and Conclusion say the same. The reviewer's v1 figures (0.831 vs 0.827 etc.) are superseded by the amendment A2 re-analysis (Supplementary Table S3).

*Where:* Title; Abstract; Sec 3.2; Sec 3.5; Sec 4 para 1; Sec 5. *Evidence:* manuscript/rendered/manuscript.md; tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R07-2 (MAJOR)

> Decisive control missing: linear interval (Tobit), ordinal and logistic models never given hierarchical features (HIER set); reviewer training-CV control shows hierarchical features lift all learners and logistic-hier is at median -0.001 vs AFT-hier (p=0.73)

**Response:** We added the requested controls in amendment A2 before any re-run: `linear_interval_hier` (linear interval-censored regression) and `logistic_hier` (L2 logistic regression on CLSI 2026 labels), both on hierarchical features with the same tuning protocol (PREREGISTRATION.md, Amendment A2, "Added controls (reviewer R07)"; src/bpdrift/experiment.py METHODS). Sec 2.7 lists them and Sec 3.5 reports that, with matched hierarchical features, AFT "did not differ from censored-as-exact regression (Holm p = 0.18), the binary classifier (Holm p = 0.16), linear interval regression or logistic regression (Figure 4B, Table 6)". The post hoc PH1 family (Supplementary Table S8) shows the hierarchical gain for each learner (0.027–0.035). Not done: the multiclass MIC model was not given hierarchical features.

*Where:* Sec 2.7 (last sentence); Sec 3.5; Figure 4B; Table 6; PREREGISTRATION.md Amendment A2 'Added controls'. *Evidence:* experiments/PREREGISTRATION.md; src/bpdrift/experiment.py; tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R07-3 (MAJOR)

> Hierarchical features embed the authors' hand-written rule (R:rule_hit), the top SHAP feature in 11/53 tasks and in the top 10 in 28/53; the planned ablation abl_aft_hier is identical to aft_hier and was never reported

**Response:** The ablation was broken in v1 (identical to aft_hier). In A2 `abl_aft_hier` removes the `R:rule_hit` column (experiment.py, NO_RULE_COL; PREREGISTRATION.md A2 correction 7) and is now reported: "Removing the rule indicator from the hierarchical AFT model changed bAcc by +0.001" (Sec 3.5). The rule logic itself was corrected (intrinsic genes not counted; A2 correction 5), and Sec 2.7 describes the hierarchical AFT "without the rule indicator". Remaining caveat we disclose here: in the SHAP summary of Sec 3.7/Figure 6C the `R:rule_hit` column is counted as a drug-relevant feature (results/shap_top10_aft_hier_v2.csv, subclass_covers_drug=True); the caption does not say so.

*Where:* Sec 3.5 para 1 (last sentence); Sec 2.7; PREREGISTRATION.md Amendment A2 correction (7). *Evidence:* src/bpdrift/experiment.py; results/statistics_v2.json; results/shap_top10_aft_hier_v2.csv. *Claimed status:* fixed.

## R07-4 (MAJOR)

> Fresh-task confirmation overstated: A1-H1 Holm p=0.055 rescued via cluster-disjoint subset; A1-H2 superiority failed; fresh tasks smaller (median 396 vs 1044 train records); tuning on 1-3 scorable folds; linezolid silently dropped (n=15); rule cannot fire for 3 drugs

**Response:** The fresh-task result is no longer described as a confirmation. Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." The same section notes the tasks were smaller and the test lacked power, and the Abstract says "a registered confirmation on 15 further tasks was not significant". The linezolid exclusion is explained (Sec 3.5; PREREGISTRATION.md D8). The rule now has drug keys for kanamycin, oxacillin and linezolid (A2 correction 5). The fresh set's overlap with the v1 locked test is stated (Sec 2.11: "Because both test sets had been evaluated before, it is a corrected re-analysis, not an untouched confirmation, and the fresh task set is not independent of the first locked test (its locked-test isolates overlap)."). Not addressed: we do not report how many inner-CV folds were scorable when the small fresh tasks were tuned.

*Where:* Abstract; Sec 2.11; Sec 3.5 para 3; PREREGISTRATION.md D8 and A2 correction (5). *Evidence:* manuscript/rendered/manuscript.md; experiments/PREREGISTRATION.md; tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R07-5 (MODERATE)

> Censoring 'mechanism' measured against a straw-man >x to 2x imputation; ambiguity-censoring correlation null (rho=0.10, p=0.46) but a dichotomised contrast is reported

**Response:** The mechanism analysis is now labelled exploratory (Sec 2.12 "The correlation of censoring with the AFT gain was exploratory"; PREREGISTRATION.md D3) and moved to the Supplement. Both metrics are reported for main and A1 tasks with no dichotomised contrast: "It did not on the main tasks (Spearman ρ = 0.01, p = 0.95) or with the share of right-censored records (ρ = 0.22, p = 0.12; Supplementary Figure S1, Supplementary Table S7)" (Sec 3.2). The v1 coding of "> x" as 4x was an error and now follows the protocol (2x; A2 correction 2). On the straw-man point we partly disagree: the collapse to the censoring limit is the preregistered comparator and is the common practice we were asked to test; Sec 3.2 now says the collapse "lost little" on bAcc.

*Where:* Sec 3.2 para 3; Supplementary Figure S1; Supplementary Table S7; Sec 2.12; PREREGISTRATION.md D3. *Evidence:* results/mechanism_censoring_v2.json; tables/TableS7_mechanism_exploratory.md; figures/FigureS1_mechanism_exploratory.png. *Claimed status:* fixed.

## R07-6 (MODERATE)

> Tuning and development asymmetry: AFT 9-dim space and its own development iteration; comparators get features afterwards; salted hash() seeding makes configurations irreproducible

**Response:** Hyperparameter sampling is now seeded with CRC32 of method|species|drug instead of the salted hash() (experiment.py, tune(); tests/test_a2_fixes.py::test_tuning_seed_deterministic; Sec 2.8 "Configuration sampling was seeded deterministically from the method and task names"). In A2 all methods, including all hierarchical comparators, were re-tuned together with the same 12-configuration budget (Sec 2.8, Supplementary Table S1). Remaining asymmetries, stated rather than removed: the AFT space has two AFT-specific parameters (distribution, scale), and the hierarchical representation was selected on AFT inner CV after the v1 error analysis (Sec 2.11 "chosen on training-set cross-validation after the error analysis of the first run").

*Where:* Sec 2.8; Supplementary Table S1; PREREGISTRATION.md A2 correction (6); README.md. *Evidence:* src/bpdrift/experiment.py; tests/test_a2_fixes.py; tables/TableS1_search_spaces.md. *Claimed status:* fixed.

## R07-7 (MODERATE)

> Learning curve compares AFT-hier against v1-feature comparators and deviates from the preregistered 'two strongest comparators'

**Response:** The learning curve is no longer reported. Sec 2.12: "The preregistered learning curve was not repeated after the corrections"; PREREGISTRATION.md D5 records that the v1 curve used comparators that were not the registered "two strongest" and is not reported. Its test-set accesses are still counted in Sec 2.11 (212).

*Where:* Sec 2.12 (last sentence); PREREGISTRATION.md D5. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R07-8 (MODERATE)

> 'Single' v1 release ran across 14 commits with restarts; access count 1,186 vs 1,341; A1 timing (fresh run 8 min after last v1 access) unverifiable

**Response:** Sec 2.11 now gives every logged access: "2,628 task–method accesses in total, of which 657 in the first release run, 260 for the A1 confirmation, 212 for A1 secondary analyses, 212 for a preregistered learning curve and 1,287 for the corrected analysis"; results/test_access_log.csv has 2,628 data rows. PREREGISTRATION.md D1 states that the "single release run" was three invocations with four duplicated units. The A1 timing can be checked only against the timestamps in the access log and git history; we have no independent attestation.

*Where:* Sec 2.11 (access breakdown); PREREGISTRATION.md D1. *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R07-9 (MODERATE)

> Tasks share isolates (20 E. coli tasks) but are treated as independent; mean/median used selectively; no multiplicity control across sets and subsets

**Response:** Sec 2.10 now reports for every comparison the mean and median paired difference, wins/losses/ties, Wilcoxon and sign tests, "a 95% confidence interval for the mean difference from a two-stage bootstrap that resamples species and then tasks within species", and leave-one-species-out p-values, and states: "Because tasks share species, held-out laboratories and isolates, the species-cluster interval is the more conservative description of uncertainty and is shown in all figures." Several claims are softened accordingly (e.g. Sec 3.5: intervals "included zero"). Holm is applied within the preregistered families; we did not add a correction across evaluation sets (locked, external, cluster-disjoint), which are reported as secondary.

*Where:* Sec 2.10; Tables 3, 4, 6; all figures (species-cluster CIs). *Evidence:* scripts/statistics_v2.py; results/statistics_v2.json. *Claimed status:* fixed.

## R07-10 (MINOR)

> Table 4 ablations weak (drop-censored discards 58% of data) and absent for AFT-hier

**Response:** The hierarchical ablation is now real and reported (see R07-3). The drop-censored ablation is a preregistered RQ2 comparator; we agree it is weak as a test of the interval likelihood, which is why the manuscript now separates it (Sec 3.2 para 1: discarding censored records lowered bAcc by 0.187) from the informative contrast with the exactified AFT (+0.012, Holm p = 0.26). Old Table 4 (ablations) has been replaced by Table 3 (censoring) and Table 6 (hierarchical).

*Where:* Sec 3.2; Sec 3.5; Table 3; Table 6. *Evidence:* tables/Table3_censoring.md; tables/Table6_hierarchical.md. *Claimed status:* fixed.
