# Response to Reviewer 4, data and generalisation (R17)

Manuscript version answered: v3 (amendment A3 controls and experiments; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. v3 renumbered sections, tables and figures: errors, subgroups and leakage are now Sec 3.8 (v2 Sec 3.7); v2 Tables 4–6 are now Tables 5–7 (new Table 4 = amendment A3); the per-submitter spread is now Supplementary Table S7 (v2 S5).

One correction the authors must flag themselves, because it concerns R17-1 directly: the size-matched discard control added for R17-1 (amendment A3, E2) is misreported in v3. scripts/a3_statistics.py (line ~87) computes `share_size = 1 - mean(all - size_matched) / mean(all - exact_only)`, which is the share of the discard penalty due to training-set composition (censored labels at equal size), not the share due to size. By the definition registered in amendment A3, (all − size-matched)/(all − exact-only), size explains 0.055/0.209, about 26%. The "74%" in the Abstract, Sec 2.12, Sec 3.2, Sec 4 and Sec 5 is the composition share. results/A3_DECISION.md repeats the error. Claims that depend on it are marked open pending correction.

Claimed status (for the independent verifier; the authors do not close issues): fixed 1, limitation 4, open 7.

## R17-1 (MAJOR)

> The -0.187 drop-censored penalty (RQ2a) is confounded with training-set size; a size-matched random subsample on committed training CV reproduces ~34% (0.060 of 0.175) of the penalty, so the censored-label information effect is about half the advertised magnitude and the title/abstract overstate it

**Response:** The requested control was registered and run (amendment A3, E2; training-set CV, 52 tasks, 7 species; Sec 2.12, Table 4). AFT on all records beat exact records only by +0.209 (CI 0.147 to 0.253); it beat a random subsample of all records of the exact-only size by +0.055 (CI 0.026 to 0.076); that size-matched subsample beat exact-only by +0.154 (CI 0.106 to 0.199); and a subsample matched on size and susceptible/non-susceptible ratio beat exact-only by +0.098 (CI 0.030 to 0.131) (results/a3/statistics_a3.json, E2.bacc). Read correctly, size accounts for about 26% of the penalty (0.055 of 0.209), close to the reviewer's ~34% estimate, and the information carried by censored labels at equal size for about three quarters. v3 reports the reverse. The Abstract says "in a size-matched control, sample size explained 74% of this loss and the censored labels themselves 0.055"; Sec 3.2 "so size accounted for 74% (64%–86%) of the penalty"; Sec 4 "roughly three quarters was explained by the smaller training set; the remaining 0.055 reflects the selective removal of high MICs"; Sec 5 "mostly through the loss of training records". This comes from the computation error at scripts/a3_statistics.py line ~87 and must be corrected in all of these places, in Sec 2.12 (whose formula gives the composition share) and in results/A3_DECISION.md before the claim can be considered answered. The controlled re-censoring result (E1: a same-size random subsample beat discarding by 0.102 at 25% right censoring) is not affected.

*Where:* Abstract; Sec 2.12 (E2); Sec 3.2 para 2; Sec 4 para 1; Sec 5; Table 4 (E2 rows). *Evidence:* results/a3/statistics_a3.json (E2); results/a3/e2_task_level.csv; scripts/a3_statistics.py; experiments/PREREGISTRATION.md (A3, E2 definition). *Claimed status:* open.

## R17-2 (MAJOR)

> Exact species+genotype+antibiogram replicates leak across the submitter split: 1032/7924 (13%) locked-test isolates have an identical twin in training (NARMS FDA-CVM/CDC/FDA-CFSAN), 72% share an identical genotype string; the committed leakage audit requires same-submitter so reports 0 cross-split near-duplicates

**Response:** A submitter-agnostic twin check and re-scoring were added (amendment A3, E7; stored predictions, no refit). Sec 2.12 defines the twins ("the 1,031 isolates (13%) whose species, sorted genotype and full antibiogram were identical to a training isolate"), and Sec 3.8 reports: "Genotype–antibiogram twins of training isolates made up 13% of the locked test. Removing them left every comparison unchanged (Table 4): the cost of discarding censored records was 0.186 (CI 0.110 to 0.244), the AFT model's difference from the rule −0.014." Residual points, not changed: data/LEAKAGE_AUDIT.md item 4 was not updated with the cross-submitter diagnostic or a note that its "0" is conditional on the same submitter; the external set was not made the primary test; and the twin count is out of 7,926 locked-test isolates in results/a3/rescore_subsets.json but 7,924 in Sec 2.5, a two-isolate discrepancy that should be reconciled.

*Where:* Sec 2.12 (E7); Sec 3.8 para 3; Table 4 (E7 rows). *Evidence:* results/a3/rescore_subsets.json; results/a3/statistics_a3.json (rescore E7_no_twins_*); tables/Table4_amendment_A3.md; data/LEAKAGE_AUDIT.md. *Claimed status:* fixed.

## R17-3 (MAJOR)

> The held-out-submitter locked test is single-submitter for most species (S. aureus 100%, P. aeruginosa 91% CDC, A. baumannii 85% jcvi, C. jejuni 77%, Salmonella 67% FDA-CVM); only E. coli and Klebsiella are genuinely multi-laboratory, so the multi-laboratory claim fails per species

**Response:** Acknowledged as a limitation, with one sensitivity analysis. "Multi-laboratory" was removed from the title, and Sec 4 now says "the locked test of several species comes mainly from one submitter, so the locked test resembles internal validation more than its name suggests". E7 restricts the locked test to "the 5 species whose locked test had at least two submitters each contributing at least 10% of isolates" (Sec 2.12), with the same conclusions (drop-censored 0.178; AFT − rule −0.016; Sec 3.8). That rule keeps C. jejuni and Salmonella (results/a3/rescore_subsets.json), so it is weaker than restricting to E. coli and K. pneumoniae. Not done: a per-species table of the number and concentration of test submitters, and restricting cross-laboratory claims to E. coli and K. pneumoniae; Sec 1 still says "a corrected multi-laboratory comparison".

*Where:* Title; Sec 1 last paragraph; Sec 2.12 (E7); Sec 3.8; Sec 4 limitations. *Evidence:* results/a3/rescore_subsets.json; tables/Table4_amendment_A3.md; data/splits/isolate_splits.csv. *Claimed status:* limitation.

## R17-4 (MAJOR)

> The seven-species benchmark is carried by two species (E. coli 20 + Klebsiella 15 of 53 tasks); Campylobacter/Salmonella sit at ceiling 0.97-0.99 and separate no methods; the authors' own species-cluster 95% CIs include zero for RQ2a-primary, every hierarchical-feature gain, AFT-vs-rule and the external RQ2 contrasts

**Response:** Partly addressed. Species-cluster CIs are now the primary inference (Sec 2.10, amendment A3), and comparisons whose interval includes zero are reported as not shown or inconclusive (e.g. Sec 3.3 "Neither a difference nor equivalence within ±0.02 was shown"; Sec 3.7 "The species-cluster intervals of these gains included zero"). Sec 4 states: "The task-level inference rests on seven species, which is why most species-cluster intervals are wide." Not stated: that E. coli and K. pneumoniae provide 35 of 53 tasks and most of the method-separating signal, while Campylobacter and Salmonella are near ceiling.

*Where:* Sec 2.10; Sec 3.3; Sec 3.7; Sec 4 limitations; Supplementary Table S4. *Evidence:* tables/TableS4_per_species.md; tables/Table1_data.md. *Claimed status:* limitation.

## R17-5 (MODERATE)

> Task selection was not re-frozen after the A2 QC removed 1515 records; recomputed on frozen v2 data at least 3 retained tasks fall below the preregistered >=500 training-record threshold (E. coli cefotaxime 519->436, K. pneumoniae imipenem 558->486), so task_selection.csv is inconsistent with the analysed data

**Response:** Not addressed. Task selection was not re-derived on the v2 data, no deviation was registered for it, and Sec 2.5 still states the ≥500 training-record rule as if it held for all 53 analysed tasks. Re-deriving selection on data/frozen/mic_long_v2.parquet, registering the deviation and reporting whether conclusions change without the sub-threshold tasks are needed.

*Where:* Sec 2.2; Sec 2.5. *Evidence:* data/splits/task_selection.csv; experiments/PREREGISTRATION.md (no deviation entry). *Claimed status:* open.

## R17-6 (MODERATE)

> The external set confounds host (human share 28%/11% train/locked -> 83% external), geography (USA 86% -> 23%), AMRFinder DB version, lab and date simultaneously, and most isolates were collected before 2025 (median 2021); 10/50 external tasks have n<50 and 8 have minority<10 (Salmonella 1-2), so 'external confirms' rests on covariate-shifted and degenerate tasks

**Response:** Acknowledged as a limitation in Sec 4: "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change; the catalogue version used for features and the rule post-dates it." Not done: stratification of the external results by host and country, flagging or excluding external tasks with fewer than 10 minority isolates, and quantifying the host and country shift in Results. Sec 4 still says the external set "led to the same conclusions on the censoring comparisons", although some A3 results differ between the sets (e.g. E3: AFT worse than the constant predictor on external exact EA only).

*Where:* Sec 2.5; Sec 3.3; Sec 4 limitations. *Evidence:* tables/Table4_amendment_A3.md (E3 rows); tables/Table3_censoring.md. *Claimed status:* limitation.

## R17-7 (MODERATE)

> Combination-agent labels mix inhibitor conventions: CLSI (2:1 series) and EUCAST (fixed inhibitor) panels are pooled under one CLSI 2026 truth; E. coli amox-clav NS rate is 17% (CLSI) vs 77% (EUCAST) and K. pneumoniae 85% vs 10%, so testing standard not biology drives the label, adding submitter-correlated label noise

**Response:** Not addressed. Sec 2.2 still says only "Combination agents were represented by the reporting component". No audit of non-susceptible rates by testing standard for combination agents, no stratification and no sensitivity analysis excluding mixed-convention combination tasks was run, and the issue is not mentioned as a limitation.

*Where:* Sec 2.2; Sec 2.4. *Evidence:* src/bpdrift/interpret.py; manuscript/rendered/manuscript.md. *Claimed status:* open.

## R17-8 (MODERATE)

> The 'collapse is as good as the interval likelihood' conclusion depends on an arbitrary censored-value substitution; on committed training CV an equally reasonable coding (<=x -> x/2) shifts exact-MIC EA by -0.064 and bAcc by +0.008 and moves the AFT-vs-collapse gap, yet only one substitution is reported

**Response:** Partly addressed in results, not in the manuscript. The controlled re-censoring experiment (A3, E1) included the alternative coding; Sec 2.12 lists it ("collapse to exact values (as above, and with ≤ x as x/2)"). results/A3_DECISION.md summarises the result: "Collapse ≤x→x/2 vs ≤x→x (left/both): equal bAcc, worse exact EA and MAE (supported in 4 of 6 scenarios)". The Results section does not report this comparison, and the sensitivity of the real-data comparison to the collapse convention (including "> x" as x) was not run.

*Where:* Sec 2.7; Sec 2.12 (E1); Sec 3.3. *Evidence:* results/A3_DECISION.md; results/a3/statistics_a3.json (E1 contrasts); results/a3/e1_contrasts.csv. *Claimed status:* open.

## R17-9 (MODERATE)

> Where the interval model shows a positive categorical bAcc gain it is carried by ~5 high-indeterminacy boundary tasks (Spearman rho=0.48 with indeterminate share; removing top-5 gives mean +0.002 p=0.55), so the small RQ2b point estimate is a panel-boundary artifact not a general effect

**Response:** Not addressed. The indeterminacy stratification was not run or reported. Sec 4 states that "in the median task only 0.1% of records were indeterminate under CLSI 2026", which describes the median task but not the high-indeterminacy tasks that carry the mean.

*Where:* Sec 3.3; Sec 4 para 2; Table 3. *Evidence:* results/task_level_v2.csv; tables/Table3_censoring.md. *Claimed status:* open.

## R17-10 (MINOR)

> AMRFinderPlus genotyping (DB 2025-12 to 2026-10) post-dates and is partly curated from the phenotypes, including pre-2020 training isolates, so all determinant features encode hindsight; prospective performance is upper-bounded beyond what the audit conveys

**Response:** Stated as a limitation in Sec 4: "the catalogue version used for features and the rule post-dates it", "The genotype is the AMRFinderPlus call, whose catalogue has been curated against surveillance phenotypes that overlap our test data, and all determinant-based methods inherit its gaps", and "Finally, these are retrospective, in silico results." The manuscript does not say explicitly that prospective performance is likely lower than these estimates.

*Where:* Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R17-11 (MINOR)

> Indeterminate-record exclusion leaves influential tasks with little usable categorical truth (E. coli amikacin 56%, levofloxacin 67%, ciprofloxacin 26% of training indeterminate), so the tasks driving R17-1 and R17-9 have the least reliable ground truth

**Response:** Not addressed. The determinable fraction per task is not reported, and high-exclusion tasks are not flagged or down-weighted. Sec 2.4 describes the exclusion rule only.

*Where:* Sec 2.4; Sec 2.5; Supplementary Table S2. *Evidence:* tables/TableS2_per_task_bacc_locked_test.md. *Claimed status:* open.

## R17-12 (MINOR)

> Clinical generalisation is likely worse than headline: human-source isolates are harder (AFT bAcc 0.853 vs 0.930 animal/food) yet are only 11% of the locked test and 83% of the external set, so the pooled locked-test number is animal/food-weighted and overstates clinical applicability

**Response:** Not addressed beyond the existing subgroup sentence. Sec 3.8 reports "Accuracy was lower on isolates from human sources (median bAcc 0.853 for AFT and 0.890 for the rule, in 40 tasks) than on isolates from animals, food and the environment (0.930 and 0.930)", but the manuscript does not give the human share of the locked and external sets or say that pooled locked-test results are weighted towards animal and food isolates.

*Where:* Sec 3.8 para 2; Sec 4. *Evidence:* results/subgroup_human_v2.csv. *Claimed status:* open.
