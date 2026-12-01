# Review R05: data validity and generalisation

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology submission)
**Reviewer focus:** dataset validity, label quality, deduplication, a fresh leakage audit (submitter, BioProject, SNP-cluster and temporal overlap), subgroup performance, domain shift and external validity, plus an attempt to invalidate the central claim with my own experiments.
**Material inspected:** `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`, `data/frozen/mic_long_v1.parquet`, `data/splits/*`, `data/derived/pd_genotypes.csv.gz`, `config/submitter_map.yaml`, `scripts/{make_splits,leakage_audit,audit_rq1,mechanism_censoring}.py`, `src/bpdrift/*.py`, `results/{statistics.json,statistics_A1.json,task_level.csv,audit_rq1.json,mechanism_censoring.json}`, and the per-seed predictions in `results/runs/*/seed_*/predictions.parquet`.
**Scratch work:** `/tmp/reviewer_R05/subset_eval.py` (outputs `subset_eval.csv`, `per_submitter_seed0.csv`) and `/tmp/reviewer_R04/recode_exp.py` (output `recode_summary.csv`).

## Central claim under test
"On held-out laboratories the censored model matched but did not beat the strongest baselines … with gains concentrated in tasks with heavily right-censored MICs and on later submissions; … predictions are as accurate as binary classifiers across laboratories and remain valid as breakpoints change." The generalisation claim rests on two things: the submitter-held-out "locked test", which stands for "laboratories it had never seen", and the "external temporal" set, which stands for "isolates submitted later".

## What I ran, and what came out

### Experiment 1: re-evaluating held-out subsets from the stored predictions
Script: `/tmp/reviewer_R05/subset_eval.py`. I used all 10 seeds, the locked test, CLSI 2026 and the authors' threshold of 0.5. The "all" subset reproduces the paper exactly: AFT median 0.905; AFT − reg_exact Wilcoxon p = 0.0625. I then restricted each task's test records in four ways:
- **BioProject-disjoint:** the isolate's BioProject has no training isolate of that species.
- **Strict cluster-disjoint:** the isolate has a PDS SNP cluster, and that cluster has no training member. Isolates with no cluster are excluded here, whereas the paper counts them as "disjoint".
- **Genotype-novel:** the isolate's exact AMRFinderPlus genotype string never occurs in that task's training data.
- **BioProject- and cluster-disjoint:** both of the first two conditions.

| subset (53 tasks unless stated) | AFT | AFT-hier | binary CLSI2026 | linear interval | reg_exact | rule | AFT − binary (median, p) |
|---|---|---|---|---|---|---|---|
| all locked test | 0.905 | 0.927 | 0.887 | 0.903 | 0.881 | 0.891 | +0.000, p = 0.26 |
| BioProject-disjoint | 0.900 | 0.927 | 0.899 | 0.900 | 0.882 | 0.890 | +0.000, p = 0.26 |
| strict cluster-disjoint | 0.895 | 0.925 | 0.874 | 0.885 | 0.865 | 0.877 | +0.001, p = 0.08 |
| genotype-novel | 0.892 | 0.929 | 0.880 | 0.883 | 0.863 | 0.854 | +0.000, p = 0.53 |
| BioProject- and cluster-disjoint (50 tasks) | 0.889 | 0.923 | 0.863 | 0.867 | 0.849 | 0.872 | +0.001, p = 0.15 |

**Outcome.** The *relative* claim survives: AFT is on par with the binary and linear-interval comparators in every stricter subset. Absolute performance falls by about 0.01–0.025 in median balanced accuracy, and more for the binary and regression comparators. So the headline numbers are somewhat optimistic but not grossly leaky. The stricter subsets are small (median 125–250 records per task), and no lineage-level (ST or cgMLST) split was possible from the frozen data.

### Experiment 2: tracing the largest "censoring gains" to the data
Script: `/tmp/reviewer_R04/recode_exp.py`. I re-ran reg_exact and AFT with the authors' tuned configurations on 11 tasks, seeds 0–4. I corrected two things:
- 457 WRAIR-MRSN *K. pneumoniae* MICs recorded as "≤25" and "≤12" mg/L, all deposited as S, which are evidently "≤0.25" and "≤0.12";
- the comparator's "> x" coding (see R04).

**Outcome.** The gains that §3.3 highlights largely vanish:
- Kp imipenem: 0.302 → 0.009;
- Kp ertapenem: 0.290 → 0.007;
- Kp ciprofloxacin: 0.180 → 0.003;
- Kp meropenem: 0.141 → 0.018;
- across the 11 tasks, the mean falls from 0.211 to 0.082.

Excluding only the seven contaminated *K. pneumoniae* tasks from the authors' own task-level results makes the external-set RQ2 support disappear: AFT − reg_exact balanced accuracy p = 0.019 → 0.41; interval EA p = 0.005 → 0.09 (raw). This **does invalidate the secondary claim** that the censored likelihood helps "where censoring is severe and on later submissions". It does not touch the null primary result.

### Experiment 3: performance by laboratory
From the seed-0 predictions I computed one balanced accuracy per submitter group with at least 30 evaluable records: 168 lab–task cells across all 53 tasks. AFT ranges from **0.44 to 1.00** (median 0.913, IQR 0.81–0.97). Within a task, the spread between held-out laboratories reaches 0.56 (*E. coli* chloramphenicol 0.44–1.00) and 0.50 (*E. coli* ciprofloxacin). "FDA (unspecified centre)", the same NARMS programme as the training data, scores a median of 0.99. The paper reports none of this heterogeneity.

---

## Issues

### R05-1 — FATAL — Corrupted MIC values were not detected, and they produce the paper's positive censoring findings (§2.2, §3.1, §3.2 para 2, §3.3, Abstract; `interpret.py:17-43`, `dataset.py:175-206`)

**Evidence.**
- **Missing-decimal values.** 457 *K. pneumoniae* records from WRAIR-MRSN (Vitek platform, standard "missing", deposited S) carry "≤25" or "≤12" mg/L. These include 64–75 training records each for imipenem, ertapenem and meropenem, where the CLSI S breakpoint is 0.5–1 mg/L. They are plainly "≤0.25" and "≤0.12" with the decimal lost: no Vitek card has a lowest well of 25 mg/L, and a "≤25" carbapenem result deposited as susceptible is impossible.
- **No validation in the pipeline.** `parse_mic` performs no grid, range or category-consistency check.
- **The audit cannot catch them.** The RQ1 disagreement audit cannot see these records, because they are "indeterminate" under current breakpoints and so are excluded from the comparison (`audit_rq1.py`).
- **Off-grid values beyond this.** There are 12,971 exact and 33,958 censored values off the two-fold grid. Most are legitimate (0.12, 0.06, 0.015, trimethoprim/sulfamethoxazole ratio notation), but values such as 12, 24, 48, 96, 3, 6, 0.75 and 1.5 point to gradient-strip readings or other errors, and none of this is characterised.

**Impact.** See Experiment 2. These records cause the reg_exact collapse in seven of the eight largest-gain tasks. The right-censoring "mechanism" (Figure 4A) and the external-set RQ2 support depend on them.

**Fix.**
- Add a data-quality layer: per submitter, platform and drug, check each value against the known panel ranges and the dilution grid, and check consistency between the deposited category and the MIC under some edition.
- Repair the records that can be repaired, exclude the rest, and report the counts in Table 1.
- Re-freeze as v2, re-run everything, and report how each conclusion changes.

**Needs new experiment:** yes.

### R05-2 — MAJOR — "Laboratories it had never seen" overstates the independence of the locked test (§2.5, §3.2, §4, Abstract; `make_splits.py:16-25`, `config/submitter_map.yaml`, `LEAKAGE_AUDIT.md` item 5)

**Evidence.** The split is by normalised submitter string, not by laboratory or programme:
- **FDA spellings are separate "laboratories".** `submitter_map.yaml` maps the bare owner "FDA" to "FDA (unspecified centre)" and "Center for Veterinary Medicine" to "FDA-CVM". In Salmonella these are 2,192 training isolates and 2,655 locked-test isolates. Both belong to the NARMS umbrella BioProject PRJNA292661, which has **3,481 locked-test and 1,707 training Salmonella isolates**. They use the same programme, the same Sensititre CMV panels and the same SOPs.
- **The same holds for other species.** In *C. coli*, PRJNA292664 has 350 test and 728 training isolates. In *E. coli*, PRJNA292663 has 572 test and 2,094 training isolates.
- **Not disclosed.** The authors' leakage audit counts 44 BioProjects shared between train and locked test, but the manuscript never mentions this.
- **Programme lab scores highest.** In Experiment 3 the held-out "FDA (unspecified centre)" cells have a median balanced accuracy of 0.99.

**Why it matters.** This is pattern B3/C1. For Salmonella and Campylobacter, the "held-out laboratory" largely means the same surveillance programme under a different owner string. Experiment 1 shows the relative comparison is robust to BioProject-disjoint evaluation, but the absolute claims ("transfers across laboratories") and the Discussion's statement that held-out labs "resemble the training ones" understate the problem.

**Fix.**
- Group splits by programme and BioProject, i.e. connected components of submitter × BioProject.
- Re-run the main comparison.
- Report the BioProject-disjoint and programme-disjoint results in the main text.

**Needs new experiment:** yes (Experiment 1 gives a first version from the existing predictions).

### R05-3 — MAJOR — The cluster-disjoint sensitivity analysis is weak, and near-clones dominate the test set (§2.10, §3.6, §4 para 4; `make_splits.py:26-27`)

**Evidence.**
- **Half the test set shares training clusters.** 51.5% of locked-test isolates belong to a PDS SNP cluster that has training members (`LEAKAGE_AUDIT.md`).
- **Many are near-clones.** I found that **39.1%** of locked-test isolates share both the SNP cluster *and* the exact AMRFinderPlus genotype string with a training isolate.
- **Cluster-less isolates are counted as disjoint.** `cluster_in_train = PDS_acc.isin(train) & split != train` labels every isolate without a PDS cluster as "cluster-disjoint": 1,965 of the 3,845 "disjoint" locked-test isolates. For *E. coli* that is 67% of the test set. A missing cluster can mean a singleton, or simply that the isolate was not clustered, so this is not evidence of being unrelated.
- **Clusters are not lineages.** PDS clusters are fine-scale. Isolates of the same ST or clonal group (e.g. *K. pneumoniae* ST258, *E. coli* ST131) routinely fall into different clusters, so "cluster-disjoint" is not "lineage-disjoint", which is what patterns B1 and F3 ask for.
- **The subset is computed at isolate level, not per task.**

**Outcome of my strict version (Experiment 1).** It does not overturn the relative claim, but the absolute balanced accuracy of all models falls, by 0.01–0.02 for AFT.

**Fix.**
- Compute MLST and cgMLST (or use the PD `mlst` field) and run ST-held-out or clonal-complex-held-out evaluation.
- Treat isolates without a cluster separately.
- Report how often predictions track lineage, e.g. performance on the 39% near-clones against the rest.

**Needs new experiment:** yes.

### R05-4 — MAJOR — The "external temporal" set is not temporal; it mixes lab, geography, host and database shifts (§2.5, §3.2, §4, Abstract; `make_splits.py:11-14`)

**Evidence.** The set is defined by BioSample **submission** date ≥ 2025-01-01. Using `collection_date` from the PD metadata:
- **98.6%** of external isolates were collected before 2025 (median collection year 2021, against 2019 for the locked test and 2017 for train). Train contains isolates collected up to 2024.
- Submitter overlap with train is essentially zero (0/14 for *E. coli*, 0/1 for Salmonella; `LEAKAGE_AUDIT.md` item 2).
- Geography: UK 23%, USA 23%, Canada 14%, Brazil 7%, against 82–86% USA in train and locked test.
- Host: 92% human, against 28% in the locked test and 57% in train.
- AMRFinderPlus DB version: 46% on DB 2026-08-07.1, against 50% of the locked test on 2025-12-03.1.

**Why it matters.** Patterns E3/C1. The paper calls this set "isolates submitted later" and the Discussion reads it as robustness over time. In fact it measures a combined shift in laboratory, country, host and database, with almost no temporal component. The RQ2 "win" on this set is also largely the *K. pneumoniae* artefact (R05-1).

**Fix.**
- Define a true temporal set by collection date (e.g. collected ≥ 2023 with train ≤ 2021) within the same submitters.
- Analyse lab, geography and host shifts separately.
- Rename the current set "external (new submitters, mostly non-US, human)".

**Needs new experiment:** yes.

### R05-5 — MAJOR — Breakpoint validity: human systemic breakpoints are applied to animal and food isolates (§2.4, §3, Table 1)

**Evidence.**
- **The locked test is mostly non-human.** Its hosts are 28% *Homo sapiens*, 27% dog, 16% bovine and 23% missing. Only 6% of *E. coli* and 1% of Salmonella locked-test isolates are human; the remainder are retail meat, food-animal (NARMS) and veterinary diagnostic (Vet-LIRN) isolates.
- **Only human breakpoints are used.** `breakpoints.lookup` keeps `type == "human"` breakpoints for "systemic, non-urinary infections" for every isolate.
- **The edition is assumed, not known.** The deposited "testing standard" is often NARMS or missing (9,310 records missing), and the edition is unknown.

**Why it matters.** Patterns A1/A3/E1. The categorical labels, the 2.7% "inconsistency" audit and the clinical framing (VME/ME, "susceptibility calling") assume human clinical breakpoints. For most of the data, ECOFFs or veterinary (CLSI VET01) breakpoints are the relevant interpretive criteria. NARMS itself interprets with a mix of CLSI human breakpoints and NARMS consensus values.

**Fix.**
- Stratify every result by host and source (human clinical, food animal, retail meat, companion animal).
- Add an ECOFF-based (wild type / non-wild type) evaluation.
- Confine the clinical claims to human isolates.

**Needs new experiment:** yes (re-analysis of stored predictions plus ECOFF tables).

### R05-6 — MAJOR — Heterogeneous phenotypes are pooled without characterisation; label noise and method effects are unmodelled (§2.1–2.2, §3.1, §4; `dataset.py:181-206`)

**Evidence.**
- **Mixed methods and platforms.** The data mix Sensititre (190k), Vitek (49k), Phoenix (45k), MicroScan, agar dilution, in-house methods and gradient strips. The off-grid readings in R05-1 suggest Etest values are pooled with broth microdilution without rounding to the dilution grid.
- **Platform is confounded with submitter and split.** WRAIR is almost entirely Vitek and almost entirely train (740 *A. baumannii*, 2,078 *E. coli*, 105 *K. pneumoniae*, 339 *P. aeruginosa*); NARMS uses Sensititre; and so on. Method-specific bias (e.g. Vitek against BMD for carbapenems and colistin) is therefore partly what "held-out lab" performance measures.
- **Conflicts are dropped, not checked.** Conflicting duplicate isolate × drug pairs are dropped (1,380) rather than examined for systematic lab disagreement.
- **The audit's 2.7% figure cannot separate drift from error.** It compares deposited calls of *unknown* edition with 2026 breakpoints. Most "disagreement" is expected breakpoint drift (e.g. *K. pneumoniae* polymyxin, amikacin and ciprofloxacin; Campylobacter ciprofloxacin, all of which had revisions), not label error.
- **Missing phenotype calls.** 42,427 deposited calls are "ND".

**Why it matters.** Patterns A3/B3. Label reliability is the ceiling for every reported metric. Laboratory and method effects are a plausible explanation for the per-lab balanced-accuracy range of 0.44–1.00 (Experiment 3).

**Fix.**
- Report a platform × submitter × split table.
- Estimate between-lab MIC offsets for isolates of identical genotype.
- Add platform as a stratification variable in the evaluation, not as a feature.
- Separate "breakpoint drift" from "inconsistent with any edition" in the RQ1 audit.

**Needs new experiment:** partly.

### R05-7 — MAJOR — Laboratory and subgroup heterogeneity is hidden behind task medians (§3.2, Table 2, Figure 3)

**Evidence.**
- **Per-lab spread.** Experiment 3 shows AFT balanced accuracy of 0.44–1.00 across held-out lab–task cells, with ranges of 0.3–0.56 within individual *E. coli* and *K. pneumoniae* tasks.
- **Unbalanced split sizes.** The locked test is not "about 20%": Salmonella is 40% (3,937 against 5,948), because `make_splits.py:21-24` adds whole groups until ≥ 20% and the last group, FDA-CVM with 2,655 isolates, overshoots. *C. coli* is 27%. Meanwhile *P. aeruginosa* has no main task and *S. aureus* only two.
- **Tiny resistant counts in some tasks.** In *S. aureus* clindamycin, 248 of 257 test records are "≤0.25" (fewer than ten NS isolates), so its balanced accuracy is noise.
- **Collapses below chance are not discussed.** *E. coli* cefotaxime (AFT 0.500, rule 0.949) and the fresh *P. aeruginosa* imipenem task (AFT 0.480) are never mentioned.

**Why it matters.** Patterns A4/C3/E1. "Transfers across laboratories" is a statement about the distribution over laboratories, but the paper reports only medians over tasks.

**Fix.**
- Report performance per held-out laboratory, species, host and drug class, with isolate-bootstrap CIs; the preregistered per-task CIs are missing.
- Report the number of NS and S records per task in the main text.
- Discuss the failure tasks.

**Needs new experiment:** no (stored predictions suffice).

### R05-8 — MODERATE — The "fresh" confirmation set reuses the isolates that motivated the amendment (§2.13, §3.6, §4 para 3)

**Evidence.** The A1 diagnosis ("15–38% of test isolates carried an unseen drug-relevant allele") was made on locked-test isolates. **67%** of the fresh tasks' locked-test records come from isolates already in the main tasks' locked tests: 100% for *A. baumannii*, *E. coli*, *K. pneumoniae* and *S. aureus*; only *P. aeruginosa* is new. Their genotypes, and therefore their unseen alleles, are the same ones inspected. In addition, one of the 16 tasks (*S. aureus* linezolid) silently drops out, and A1-H1 failed on its primary test (p = 0.055).

**Fix.** Call A1 exploratory. Confirm it on isolates outside the inspected test sets, e.g. a re-download after the freeze, or *P. aeruginosa* only, reported separately.

**Needs new experiment:** yes.

### R05-9 — MODERATE — The motivating statistic (58% censored) has little bearing on the prediction target (§1, §3.1, Abstract)

**Evidence.** In the 53 selected tasks, the median share of records whose category is *indeterminate* under CLSI 2026 is **0.43%** (`audit_rq1.json`). Most censoring is far from the breakpoint and does not affect S/NS labels. That is consistent with the null primary result, but the abstract and introduction present 58% censoring as the core difficulty for susceptibility prediction.

**Fix.**
- Report the share of censored records that are categorically ambiguous for each task and edition.
- Frame censoring as mainly an MIC-level (EA) problem.
- Note that task selection (a CLSI breakpoint, ≥ 5% minority) further concentrates on tasks where censoring is harmless.

**Needs new experiment:** no.

### R05-10 — MODERATE — Genotype features change with the database version, and the version is confounded with split; catalogue circularity (§2.1, §2.6, §4 para 5)

**Evidence.** PD genotypes come from AMRFinderPlus DB versions 2025-12-03.1 to 2026-08-07.1, plus 2026-10-29.1 for 101 isolates. The distribution differs by split: the locked test is 50% on 2025-12-03.1, while the external set is 46% on 2026-08-07.1. Allele names, new point mutations and "PARTIAL" calls change between versions, so token vocabularies shift with split. The hierarchical features and the rule use catalogue 2026-10-29.1. The catalogue is also phenotype-informed. The authors acknowledge this, but the newer databases may encode knowledge derived from the very NARMS and CDC isolates in the test sets.

**Fix.** Re-run AMRFinderPlus with a single pinned database on all assemblies, or at least stratify by DB version and report the token-mismatch rate. Discuss the circularity quantitatively, e.g. using determinants added after the training period.

**Needs new experiment:** yes.

### R05-11 — MINOR — Deduplication and resubmissions

The duplicate check covers only identical (species, genotype, submitter, date). Isolates shared between programmes (CDC/FDA/USDA NARMS split samples) or deposited under several BioSamples by different owners are not detected across submitters. Report a cross-submitter near-duplicate check using SNP distance or identical PDS cluster plus genotype plus collection date and location.

### R05-12 — MINOR — Data availability and provenance

- `data/raw/` and `data/interim/` are git-ignored, and `make_splits.py` reads `data/interim/mic_long.parquet`, which is not shipped. The frozen v1 file is shipped, but the split-generation step cannot be re-run without the download.
- The breakpoint tables (AMR package, GPL-2) and catalogue are downloaded at run time.
- The DATASETS licence statement should cite NCBI's own terms and the GPL obligations of the redistributed breakpoint table, if any.

## Why the central claim partly survives
My experiments could not overturn the *relative* claim. AFT is on par with well-tuned binary and linear-interval models on held-out submitters, and this holds under BioProject-disjoint, strict cluster-disjoint and genotype-novel restrictions. What fails is:
- the claimed *advantage* of the censored likelihood where censoring is severe and on later submissions, which is an artefact of corrupted inputs (R05-1);
- the description of the evaluation sets as independent laboratories and as temporal (R05-2, R05-4);
- the clinical interpretation of labels for a mostly non-human, non-clinical population (R05-5).

## Patterns from REVIEW/real_reviewer_patterns.md
- **A1 (breakpoints):** applied to the wrong population (R05-5).
- **A3 (label provenance):** R05-1, R05-6.
- **A4 (per-class counts):** missing from the main text (R05-7).
- **B1/F3 (lineage):** only fine-scale clusters are used, and isolates without a cluster are counted as disjoint (R05-3).
- **B2 (duplicates):** 39% near-clones in the test set; no cross-submitter duplicate check (R05-3, R05-11).
- **B3 (site confounding):** programme and BioProject overlap (R05-2).
- **C1/E3 (external, temporal):** the external set is not temporal (R05-4).
- **E1/E2 (representativeness, sampling bias):** 82–86% USA, dominated by surveillance programmes, mostly animal or food isolates (R05-5, R05-7).
- **G1 (data availability):** good on the whole; minor gaps (R05-12).

## Scores (1–10)
- Novelty: 4
- Rigour: 3
- Statistics: 4
- Reproducibility: 6
- Clarity: 6
- Journal fit: 5

## Recommendation: **Reject** (encourage resubmission after data re-curation, programme- or lineage-disjoint and true temporal evaluation, and host-appropriate interpretive criteria)
