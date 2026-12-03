# Review R33: data and generalisation

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy), kit v3.
**Reviewer role:** data and generalisation (dataset validity, MIC and label quality, leakage, subgroup performance, domain shift).
**Materials used:** REVIEW/kit/manuscript.md and tables, data/frozen/mic_long_v2.parquet, data/splits/*.csv, stored per-seed predictions in results/runs_v2/*/seed_*/predictions.parquet, results/a3, results/a4, src/bpdrift. All analyses below re-score stored predictions or read frozen/training data. I ran no release evaluation and wrote nothing outside the two output files. Scratch scripts are in /tmp/claude-0/r33/. Some of them reuse earlier R33 control scripts found in REVIEW/r33_controls/, copied and redirected to /tmp. I re-ran every number quoted here.

## Summary of claims

1. Of 417,895 linked NCBI MIC records (30,444 isolates), 58% are censored. Deposited calls disagree with 2026 re-interpretation in 2.8% of cases.
2. Discarding censored training records costs 0.187 bAcc on the locked test (0.178 external). Sample size explains 26% of this loss and laboratory mix none. The rest is attributed to losing "within laboratories, the isolates with MICs beyond the panel", described as "the isolates that define resistance".
3. An interval likelihood does not change bAcc relative to collapsing censored values (+0.019, CI −0.002 to +0.043). It helps only when censored readings straddle the breakpoint, and that result comes from synthetic re-censoring. It lowers exact EA.
4. Collapsing censored values understates determinant MIC shifts by about two dilutions in simulations.
5. No learner beats a corrected AMRFinderPlus rule. The rule is more accurate on "fully independent" isolates (−0.056).
6. Re-reading MIC predictions under a new breakpoint edition offers no consistent advantage over per-edition classifiers.

I first reproduced the headline numbers from stored predictions: AFT minus drop-censored +0.187 [0.117, 0.241]; AFT minus rule −0.015; AFT minus censored-as-exact +0.019. These match the manuscript. The data checks also match the text: 39.0% left-censored, 18.9% right-censored, Sensititre 46%, no platform 31%. The pipeline is internally consistent. The problems are in what the data are and what the numbers are taken to mean.

My attempt to invalidate the central practical claim, that censored records should be kept, failed. The discard penalty survives every cut I tried:
- leave-one-species-out (0.174 to 0.198);
- every AST platform (0.127 to 0.214);
- every deposited standard;
- the alias-clean independent subset;
- corrected truth labels.

The explanation the paper gives for that penalty does not survive (R33-1). The leakage-robustness framing and the external set are weaker than the paper says (R33-2, R33-3, R33-4, R33-8). The claim that the rule is better on independent isolates is fragile (R33-3).

---

## Issues

### R33-1 (MAJOR): The mechanism given for the discard penalty points the wrong way for most of the effect
**Location:** Abstract ("the rest came from losing, within laboratories, the isolates with MICs beyond the panel"); 3.2 ("Discarding right-censored readings removes resistant isolates selectively"); Discussion para 1 ("systematically depleted of the isolates that define resistance"); Recommendations ("because exact-only sets lose resistant isolates selectively"); Conclusion.

**Evidence.** Script /tmp/claude-0/r33/c10_discard_direction.py on the committed results/a3/e2_task_level.csv. It compares the non-susceptible prevalence of the exact-only training set with that of all training records, per task, in training CV.
- **Exact-only set depleted of susceptible isolates** (the left-censored "≤x" readings were lost): 24 of 52 tasks, mean penalty 0.250, **55% of the total penalty**. Examples:
  - S. enterica ceftriaxone: NS prevalence 0.14 among all records, 0.98 among exact-only records;
  - E. coli levofloxacin: 0.90 to 0.96;
  - K. pneumoniae tobramycin: 0.72 to 0.95.
- **Exact-only set depleted of non-susceptible isolates** (right-censored readings lost), which is the case the manuscript describes: 18 tasks, 32% of the penalty.
- **Exact-only set nearly single-class** (minority share under 5%): 8 tasks carry 28% of the whole penalty (mean 0.381). Examples are E. coli ampicillin (NS prevalence 0.435 to 0.008) and S. enterica ampicillin (0.278 to 0.005). In these tasks the "exact-only model" is a classifier trained on almost no minority-class examples. The task-selection rule requires a 5% minority share in all training records, not in the exact-only set, so this degenerate comparison is built into the design.
- **Locked test** (script /tmp/claude-0/r33/a2_discard_by_type.py, stored predictions, CLSI 2026):
  - 64% of the exact-only model's errors fall on left-censored "≤x" test readings. These are clearly susceptible isolates at the bottom of the panel.
  - Its per-record accuracy on exactly measured test MICs is *higher* than the full AFT model's (0.843 vs 0.825).
  - The bAcc penalty restricted to exact test records is 0.068 (species-cluster CI 0.006 to 0.128), against 0.187 overall.
  - The 0.187 therefore mostly measures failure to extrapolate to off-scale readings in a test set that is 62% censored.

**Why it matters.** The Abstract, Discussion, Recommendations and Conclusion all rest on one sentence: exact-only training sets lose the resistant isolates. Across the committed tasks, most of the loss comes from losing *susceptible* isolates or from class collapse. The S3 residual (0.094 after matching S/NS counts within submitter) is real, but it is not evidence about "isolates that define resistance". A reader who designs a training set from this paper would draw the wrong lesson.

**Fix.**
- Report the E2/S3 decomposition stratified by direction of class shift. Report it with and without the 8 tasks whose exact-only set has under 5% minority share.
- Report the test-set discard penalty separately for exact, left-censored and right-censored test readings.
- Rewrite the mechanism as "exact-only sets are class-skewed in either direction and cannot score off-scale readings".
- Remove "isolates that define resistance" and "lose resistant isolates selectively".

**New experiment:** no (training-set results and re-scoring only).

### R33-2 (MAJOR): The held-out-submitter split is not submitter-disjoint; obvious aliases cross it
**Location:** Abstract ("testing on held-out submitters"); 2.5; 3.5; 3.8; Limitations.

**Evidence.** Frozen data and data/splits/isolate_splits.csv.
- **K. pneumoniae:** training contains submitter "jcvi" (15 isolates). The locked test contains "j craig venter institute" (93 isolates, **23% of the K. pneumoniae locked test**). This is the same institute.
- **E. coli:** training contains "louisiana animal disease diagnostic**s** laboratory" (135 isolates). The locked test contains "louisiana animal disease diagnostic laboratory" (25) and "louisiana state university" (70). This is a spelling variant of the same laboratory.
- **FDA centres:** if FDA-CVM, FDA-CFSAN, "FDA (unspecified centre)" and "us food and drug administration" are treated as one institution, as the manuscript's own S7 alias rule does, then 3,864 of 7,924 locked-test isolates (**48.8%**) come from an institution present in training for the same species. Examples:
  - all 2,655 FDA-CVM S. enterica locked isolates, against FDA-CFSAN and FDA-unspecified in training;
  - 877 E. coli locked isolates;
  - 214 of 380 C. coli locked isolates.
- **Independent subset:** applying the alias rule plus BioProject and SNP-cluster disjointness (script c2_independent_subset.py) leaves **1,044 locked-test isolates (13.2%)**. The manuscript's "3,334 of the 7,924 locked-test and 3,126 external isolates" is the pooled total of both sets (1,044 + 2,290; results/a4/rescore_subsets.json). Read naturally, the sentence says 42% of the locked test is independent.

**Why it matters.** The locked test is presented as a held-out-laboratory evaluation, with BioProject and SNP overlap given as the only residual dependence. Simple normalisation errors in the grouping key put the same institutions on both sides. Together with 64% BioProject and 52% SNP-cluster overlap, the locked test is close to an internal validation. That bears directly on the learner-versus-rule claims, which the authors themselves show depend on leakage.

**Fix.**
- Publish the submitter-normalisation table.
- Merge institution-level aliases: JCVI, LADDL/LSU, FDA centres, PulseNet/CDC.
- Report how many locked-test isolates are affected.
- State the per-set independent counts (locked 1,044; external 2,290).
- Rename the locked test "submitter-name-disjoint". Do not call it held-out laboratories.

**New experiment:** no for disclosure and re-scoring. A clean re-split would require a new test-set evaluation, which should be declared as such.

### R33-3 (MAJOR): "The rule was better on fully independent isolates" is fragile and should not be a headline
**Location:** title of 3.5; 3.5 text (−0.056, CI −0.097 to −0.012, sign-flip p 0.031); Discussion para 4; Conclusion.

**Evidence.** results/a4/rescore_task_level.csv (scripts c3/c4).
- The independent locked subset has median 61 isolates per task and median 15 minority-class isolates. 14 of 50 tasks have fewer than 10 minority-class isolates.
- In three of seven species the independent locked isolates come from a single laboratory: University of Melbourne for both Campylobacter species, Queensland Health for S. aureus.
- The mean of −0.056 is driven by small tasks:
  - median task difference −0.016;
  - minority-weighted mean −0.040;
  - restricted to tasks with at least 20 minority-class isolates: −0.035, CI −0.090 to +0.003 (16 tasks).
- On the independent external isolates the difference is −0.003 (CI −0.079 to +0.042).
- The comparator rule was itself recoded after the first test results were seen (2.11).

**Why it matters.** The section title and the Conclusion present a test-informed, small-sample subset contrast as a finding, and the Discussion builds an interpretation on it ("part of the learners' accuracy... rests on shared laboratories").

**Fix.**
- Report the contrast as inconclusive.
- Give the median, the minority-weighted mean and a minimum-size sensitivity analysis.
- Remove it from the section title and the Conclusion.
- State that the comparator rule is test-informed every time it is mentioned.

**New experiment:** no.

### R33-4 (MAJOR): MIC test-method heterogeneity corrupts labels and is confounded with the splits
**Location:** 2.2 ("the method was not modelled"); 2.4; 3.1 audit; all external-set results; Limitations.

**Evidence.** Frozen data; script /tmp/claude-0/r33/a5_amc_method.py; stored predictions.
- **Amoxicillin-clavulanate.** CLSI tests a fixed 2:1 ratio; EUCAST uses fixed clavulanate at 2 mg/L. The deposited strings encode which method was used ("64/2", "32/2", "16/2" against "8/4", "16/8").
  - In the external set, **526 of 612 categorised E. coli isolates (86%) and all 250 K. pneumoniae isolates** were tested with fixed 2 mg/L clavulanate (e.g. University of Liverpool, University of Queensland).
  - All of them were interpreted with CLSI 2026 2:1-ratio breakpoints.
  - Their NS prevalence is 0.85 (E. coli) and 0.91 (K. pneumoniae), against 0.22 to 0.26 for 2:1 records.
  - AFT bAcc is 0.683 on fixed-clavulanate E. coli records against 0.864 on 2:1 records; the rule gives 0.633 against 0.769. K. pneumoniae fixed-clavulanate records give AFT 0.660 and rule 0.672.
  - Both are main tasks. Their external labels are not comparable with their training labels.
- **Other combinations.** Ampicillin-sulbactam has 239 external records at fixed 4 mg/L sulbactam (e.g. "2.0/4.0", "32.0/4.0"). Trimethoprim-sulfamethoxazole has 177 records whose component ratio is impossible for a 1:19 combination ("4/1", "0.12/1", "0.5/152"), 166 of them in the E. coli locked test. The QC step, which checks the dilution series, does not catch these.
- **Platform and standard by split.**
  - Phoenix: 16.4% of training records, 0.0% of locked-test records, 2.2% of external records.
  - Vitek: 8.4% train, 5.5% locked, 55.8% external.
  - Sensititre: 37.7% train, 71.8% locked.
  - Records deposited under EUCAST: 11.3% train, 8.9% locked, 49.9% external.
  - Within K. pneumoniae, Sensititre accounts for 1% of training records and 54% of locked-test records.

**Why it matters.** The paper's object is MIC labels pooled across laboratories, and the real-reviewer patterns (A1, A3) single this out. The external set mixes temporal shift with a change of AST method and platform. For at least two main tasks, some external "errors" are artefacts of applying a CLSI ratio breakpoint to EUCAST-method MICs. The 3.1 audit of deposited calls cannot separate breakpoint drift from method either.

**Fix.**
- Parse the second component of combination agents.
- Exclude, or map with a stated rule, fixed-inhibitor MICs that are interpreted against ratio breakpoints. Drop impossible ratios in QC.
- Report the number of records affected.
- Add a table of platform, method and standard by split and species.
- Re-score external results with and without the affected records.

**New experiment:** no (QC and re-scoring of stored predictions). A refit is needed only if training labels change.

### R33-5 (MODERATE): Certainly non-susceptible censored readings are excluded from the binary truth
**Location:** Methods 2.4 ("categorised... when its whole interval lay on one side of the relevant breakpoint"); src/bpdrift/experiment.py `truth_ns()`; 3.3 indeterminate shares.

**Evidence.**
- **Code path.** `truth_ns()` applies the three-way S/I/R `categorise()` and maps any interval that is not wholly within S, I or R to NaN. A reading like E. coli ampicillin ">8" (CLSI S ≤ 8, R ≥ 32) spans I and R. It is certainly non-susceptible, yet it is excluded from training labels of the binary methods and from every categorical metric.
- **Counts under CLSI 2026** (script c7_ir_span_exclusion.py): 378 locked, 325 training and 31 external NS records are excluded. Per task:
  - E. coli ampicillin locked test: 220 records, 28% of its NS records;
  - E. coli amoxicillin-clavulanate locked: 34%;
  - K. pneumoniae amoxicillin-clavulanate locked: 45%;
  - S. aureus gentamicin external: 41%.
- **Effect** (script a1_truthfix.py). Re-scoring stored predictions with the correct binary truth changes the aggregate contrasts by at most 0.001. Single tasks move a lot: K. pneumoniae amoxicillin-clavulanate AFT goes from 0.777 to 0.850 and the rule from 0.748 to 0.799.
- **Knock-on.** The same function feeds the "share of indeterminate records" behind the S2/A5 mechanism (median 0.1%, mean 3.4%, up to 67%), so those shares count some determinate records as indeterminate.

**Why it matters.** Code and Methods disagree on the reference standard. The error is small on average but systematic: it removes exactly the off-scale NS readings that the paper is about.

**Fix.** Define the S/NS truth by the S breakpoint alone, as Methods states. Recompute the indeterminate shares and re-score. State the change as a deviation.

**New experiment:** no (re-scoring); training labels of binary methods change for 325 records.

### R33-6 (MODERATE): Genotypes come from six AMRFinderPlus database versions, confounded with split
**Location:** 2.1 (only the catalogue version used for annotation is named, 2026-10-29.1); 2.6; 3.8 (determinant count among the ten leading features in 45 tasks); external results.

**Evidence.** Frozen `refgene_db_version` (script c5_genotype_version_shift.py and /tmp/claude-0/r33/a6_dbversion.py).
- Isolates were genotyped with database versions 2025-12-03.1 to 2026-10-29.1.
- A. baumannii: 196 of 221 locked isolates used 2025-12-03.1, while 731 of 824 training isolates used 2026-08-07.1.
- E. coli: 28% of external isolates used newer versions, against 0.2% of training isolates.
- Mean determinants per isolate by version:
  - E. coli: 8.1 (2026-03-24.1) vs 13.1 to 15.5 (newer);
  - K. pneumoniae: 13.9 vs 18.9.
- Some tokens exist only under one version, e.g. aadA6 and rmtE1 at 13 to 15% in one E. coli version and absent in the others, and blaZ=PARTIAL_END_OF_CONTIG at 15% vs 0% in S. aureus.
- In K. pneumoniae, isolates genotyped with the training-dominant version score about 0.07 bAcc higher than the rest: locked AFT 0.881 vs 0.814; external 0.897 vs 0.825. This is confounded with submitter.

**Why it matters.** The feature space shifts between splits for non-biological reasons. The determinant count, a leading feature, is directly affected. This adds to the domain shift in R33-4 and is an undisclosed reproducibility issue (real-reviewer pattern G2).

**Fix.**
- Disclose the version mix per split.
- Re-run AMRFinderPlus with one database version on the assemblies; this is the proper fix.
- At minimum, stratify the results by version and drop the determinant count as a sensitivity analysis.

**New experiment:** yes (uniform re-genotyping), or at minimum a version-stratified re-scoring.

### R33-7 (MODERATE): The claim that the likelihood matters more for unfamiliar panels fails a natural test in the committed data
**Location:** Discussion para 2 ("The likelihood would matter more for panels whose range ends below a breakpoint... or for organisms tested on panels designed for other species").

**Evidence.** Scripts c9_panel_shift.py and a4_species.py.
- **Exposure:** the share of test records whose censoring limit never occurs in training. It is at least 10% in 8 locked and 17 external tasks; examples are E. coli aztreonam locked 49%, E. coli cefotaxime external 85% and A. baumannii imipenem external 83%.
- **Result:** this share is unrelated to the AFT minus censored-as-exact bAcc gain:
  - Spearman −0.05 (p 0.71) on the locked test and +0.04 (p 0.76) on the external set;
  - mean gain in high-shift locked tasks 0.000, against 0.023 elsewhere.

**Why it matters.** This is the real-data panel shift under which the Discussion predicts a benefit, and the benefit is not seen. With the failed A5 test, the breakpoint-straddling mechanism has no real-data support.

**Fix.** Report this analysis and remove or qualify the speculative sentence.

**New experiment:** no.

### R33-8 (MODERATE): The external set is weak as a temporal or independent check
**Location:** Abstract ("later submissions"); 2.5; external results in 3.2 to 3.5; Discussion.

**Evidence.** Script c8_temporal.py, which uses Pathogen Detection collection dates, and c1_composition.py.
- **Collection years:**
  - median collection year is 2017 for training, 2019 for the locked test and 2021 for the external set;
  - 63% of external isolates were collected no later than the training 90th-percentile year;
  - 68.5% of external isolates were collected in 2022 or earlier, and 1.1% in 2025 or later;
  - in S. aureus, training isolates (median 2022) were collected *later* than locked-test isolates (2018).
- **Submitters:**
  - the external C. coli (26 isolates), C. jejuni (400) and S. enterica (37) sets each come from one submitter;
  - the S. aureus locked test is entirely from one submitter.
- **Testing standard:** half of external records were tested under EUCAST (R33-4).

**Why it matters.** Statements that the external set "led to the same conclusions" give it weight it cannot bear. Species-cluster intervals treat a species represented by one laboratory as an independent cluster.

**Fix.**
- Describe the external set as a mixed submission-date, laboratory and method shift.
- Report per species the number of submitters per split and the effective number of laboratories.
- Restrict claims to E. coli and K. pneumoniae where they rest on those species.

**New experiment:** no.

### R33-9 (MODERATE): Representativeness is not characterised
**Location:** Table 1; 2.2; Discussion; Conclusion ("public NCBI genome–MIC data").

**Evidence.** From the frozen data:
- 78.4% of isolates are from the USA, 6.1% from Canada, and no other country exceeds 2.4%;
- 70.5% come from US federal or surveillance submitters (FDA, CDC, USDA, Vet-LIRN, NARMS, WRAIR);
- host is missing or "NA" for 55% of isolates.

The manuscript says only that public antibiograms are "dominated by a few surveillance programmes". It gives no geography or source breakdown, and the human subgroup rests on free text.

**Why it matters.** This is real-reviewer pattern E1/E2. Panel design, breakpoint practice (CLSI) and resistance ecology are those of US surveillance. The external set's EUCAST and Vitek records show how much changes outside that frame (R33-4).

**Fix.**
- Add country, source and host composition per split.
- Restrict the generalisation language accordingly.
- Report the main contrasts for non-US isolates.

**New experiment:** no.

### R33-10 (MINOR): Headline effect sizes are task-weighted and dominated by two species
**Location:** Abstract; 3.2; Table S4.

**Evidence.**
- E. coli and K. pneumoniae make up 35 of 53 tasks.
- Species-equal-weight means of the discard penalty are 0.144 (locked) and 0.132 (external), against 0.187 and 0.178 as reported.
- Campylobacter penalties are about 0 (C. coli 0.022, C. jejuni 0.000) and S. aureus 0.058.
- Leave-one-species-out keeps the effect (0.174 to 0.198), so the direction is robust but the size is not species-general.

**Fix.** Give the species-weighted mean next to the task mean in the Abstract, or qualify "seven species".

**New experiment:** no.

### R33-11 (MINOR): No platform-stratified results
**Location:** 3.8; Table S4.

**Evidence.** Script a3_platform.py; stored predictions, locked test.
- The discard penalty holds per platform: no platform +0.201, Sensititre +0.147, Vitek +0.127. This favours the authors.
- The AFT minus censored-as-exact gain is confined to records without a platform (+0.025, CI +0.001 to +0.053) and is absent on Sensititre (+0.001).
- On the external set it is positive only for EUCAST-deposited records (+0.028).

**Fix.** Report platform and standard strata, since these data are available and real reviewers ask for them (pattern A3).

**New experiment:** no.

### R33-12 (MINOR): No external rule-based comparator
**Location:** 2.7; 3.5.

**Issue.** The only rule is an in-house subclass-to-drug mapping, recoded after test results. No established caller is compared, such as ResFinder/PointFinder phenotype tables or AMRFinderPlus's own subclass output used without modification (pattern D3).

**Fix.** Add an unmodified, externally defined rule.

**New experiment:** no (training data and stored genotypes suffice).

### R33-13 (MINOR): The submission is incomplete
**Location:** Back matter.

**Issue.** The repository URL and Zenodo DOI are placeholders and the author contributions are blank. The Generative AI statement says "no human verification has taken place". On data availability (pattern G1) the paper cannot currently be assessed as reproducible by readers.

**Fix.** Complete these items before submission.

**New experiment:** no.

---

## Checks against REVIEW/real_reviewer_patterns.md
- **A1 (censoring and breakpoint edition):** handled extensively. The truth-coding bug (R33-5) and the ratio/fixed-inhibitor method problem (R33-4) are new.
- **A2 (imbalance):** VME/ME and bAcc are reported. Degenerate exact-only training sets are not addressed (R33-1).
- **A3 (method heterogeneity):** not addressed (R33-4, R33-11).
- **A4 (per-drug counts):** per-task n is in Table S2. Per-task S/NS and censored counts are not in the main text.
- **B1/B2 (lineage and leakage):** acknowledged. The alias failures and the 13% independent share are not (R33-2).
- **B3 (site confounding):** partially addressed (Table S7). Platform and DB version are confounded with site and split (R33-4, R33-6).
- **C1 (external validation):** present but weak (R33-8).
- **C2/C3 (metrics and uncertainty):** adequate.
- **D1/D2 (rule and null baselines):** present. D3 (published comparators) is missing (R33-12).
- **E1 to E3 (representativeness, sampling, temporal):** R33-8 and R33-9.
- **F1/F3 (lineage features):** the SHAP analysis is honest. The determinant count also carries a DB-version artefact (R33-6).
- **G1/G2:** R33-6 and R33-13.
- **H1 (TRIPOD):** not cited; a TRIPOD+AI checklist should be added.

## Count
4 MAJOR, 5 MODERATE, 4 MINOR, 0 FATAL. No issue is FATAL: the central practical recommendation (keep censored records for susceptibility prediction) survived every re-analysis I could run on committed data. Its explanation did not, and the data-quality and leakage framing needs substantial correction.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 4 |
| Statistics | 5 |
| Reproducibility | 6 |
| Clarity | 4 |
| Journal fit | 6 |

## Recommendation: Reject (resubmission possible)
The only robust positive finding is that models trained on exact-only public MICs do badly. That is close to expected, and the paper explains it with a mechanism its own committed training results contradict in most tasks (R33-1). The likelihood comparison is null on real data, and its mechanism is supported only synthetically; it also fails a natural test of panel shift (R33-7).

Several evaluation-side claims are fragile or contaminated:
- the held-out-submitter split leaks through unmerged aliases (R33-2);
- the "rule better on independent isolates" claim rests on small tasks and single-laboratory species (R33-3);
- the external set mixes method, platform and DB-version shifts with label artefacts (R33-4, R33-6, R33-8).

Both test sets have been evaluated repeatedly, and the main analyses were added after the registered hypotheses failed. A resubmission should fix the QC and labels (R33-4, R33-5), re-genotype uniformly (R33-6), rebuild the submitter grouping (R33-2), and reframe the discard result (R33-1) before any claim of generalisation is made.
