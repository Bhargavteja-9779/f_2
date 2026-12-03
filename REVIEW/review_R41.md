# Review R41: data validity and generalisation

Reviewer focus: dataset validity, how labels are derived and breakpoints handled (`src/bpdrift/`), leakage (submitter, BioProject, SNP cluster, twins), confounding of testing method and standard between splits (`results/a7/method_mix.json`), subgroup performance and external validity. As the README allows, I ran new analyses only on committed predictions (`results/a7/isolate_preds.parquet`), the frozen data (`data/frozen/mic_long_v2.parquet`) and the split files. I ran no release evaluation and made no new test-set access. My scripts are in my session scratchpad. They are described below in enough detail to rerun.

The re-analysis is anchored to the paper's own numbers. With the paper's genus-mean estimator on `isolate_preds.parquet`, I reproduce F1 on the locked test (+0.170, CI 0.056 to 0.285), F3 (−0.002, −0.030 to +0.026), F4 (+0.019) and the independent-subset F3 (−0.046, −0.080 to −0.011). The pipeline below is therefore the authors' own.

## Summary of claims
1. Public NCBI genome–MIC data are mostly censored (58% of records), and deposited categories partly disagree with re-interpretation under 2026 breakpoints (2.8%).
2. Discarding censored training records lowers balanced accuracy (bAcc) by about 0.17 on the locked test and 0.15 on the external set. The paper says this is "not established" after Holm correction over six genera, and attributes it mostly to unbalanced training categories.
3. An interval-censored likelihood does not change bAcc relative to collapsing censored values, lowers exact essential agreement, and gains under synthetic re-censoring only where readings straddle the breakpoint.
4. In a simulation not drawn from the interval model, collapsing understates determinant MIC shifts (bias −2.4 dilutions). This is the only contrast supported after correction.
5. No learner was shown to differ from an AMRFinderPlus class rule.
6. The paper evaluates on "held-out submitters and later submissions" and states that leakage sensitivity analyses (twins, independent isolates, broth microdilution only) do not change the conclusions.

## Overall assessment
The manuscript is unusually candid about its history, and most effects are labelled "not established". The repository is complete enough that I could rebuild the central contrasts from stored predictions. Within my remit, though, the paper still overstates how far its estimates generalise, in four ways.

1. **The learner–rule parity (claim 5) depends on how closely test isolates are related to training.** I compared the same tasks on test isolates related and unrelated to training. On the locked test, the AFT model's margin over the rule is 0.041 bAcc lower on isolates unrelated to training (genus-level CI −0.067 to −0.015, t-test p = 0.012). The direction is the same in all 5 genera that have both kinds of isolate. The AFT model is ahead of the rule on isolates from training institutions (+0.024) and behind it on unrelated ones (−0.046) and on non-USA isolates (−0.021, CI −0.036 to −0.006). The headline "no difference" holds only for a test set that is 93% related to training. The evidence on generalisation points towards the rule, and the text plays this down.
2. **The "held-out submitter" design is largely nominal.** 71% of locked-test task records come from an institution that also supplied training isolates of the same species. 83% share a BioProject with training (any species). Only 893 isolates in the analysed tasks are independent in all three respects. The Abstract still describes the test as "held-out submitters".
3. **The genus-level inference gives single-laboratory genera equal weight.** Staphylococcus in the locked test is one submitter, 100% EUCAST and automated, with 6–7 minority-class isolates. Campylobacter and Salmonella in the external set are each one submitter. External tasks with 1–2 minority isolates are included: Salmonella ceftriaxone has 2 non-susceptible isolates and contributes an AFT−rule difference of −0.486. External estimates move substantially with a minimum class-count rule, and the manuscript never examines this.
4. **The split comparison of testing methods is reported only for the external set.** The locked test is method-shifted in the other direction: 3.7% automated and 5.6% EUCAST against 34% and 7.4% in training. Phoenix supplies 34,110 training records (24%) and one locked-test record. Host composition differs strongly too: 28% human in training, 11% in the locked test and 83% in the external set.

I also tried hard to break claim 2, by stratifying F1 by testing standard, automated platform, USA versus non-USA origin, relatedness, SNP cluster and institution. It held in every stratum: locked-test point estimates ranged from +0.08 to +0.19, and external ones from +0.13 to +0.32. I credit the authors for this robustness. What it does not survive is restricting to exactly measured test MICs. There it falls to +0.068 (CI −0.003 to +0.139; median over tasks +0.011). The 0.17 magnitude is therefore largely a property of how many off-scale readings the test panels produce, and it does not transfer between laboratories (R41-5).

Label derivation is mostly sound. I re-derived the CLSI 2026, EUCAST 2026 and CLSI 2020 breakpoints selected for all 53 tasks, and the values match the expected CLSI/EUCAST systemic breakpoints for Enterobacterales, Campylobacter, S. aureus and Acinetobacter as stored in the AMR package. Two Salmonella tasks are clinically invalid labels, however (R41-6), and the breakpoint table is not reported (R41-9).

The empirical claims are already hedged, and most of my issues can be fixed by re-analysing committed predictions. For that reason I recommend major revision rather than rejection. If the authors keep "No learner was shown to differ from an AMRFinderPlus rule" in the Abstract without the relatedness interaction, I would move to reject.

## Issues

### R41-1 (MAJOR): Learner–rule parity is driven by test isolates related to training; on unrelated isolates the rule is ahead
- **Location:** Abstract ("No learner was shown to differ from an AMRFinderPlus rule"); Section 3.5 paragraph 1; Section 3.8 last paragraph of the leakage part; Discussion paragraph 4; Conclusion.
- **Evidence (new analysis on `results/a7/isolate_preds.parquet`, threshold 0.5, corrected truth `y_v7`, genus-mean with t-interval over genera, exactly as in `scripts/a7_rescore.py`):** Relatedness flags were rebuilt with the paper's own `alias()` rule, BioProject sets and PDS SNP-cluster sets.
  - AFT−rule on the locked test, by stratum:
    - same institution as training: +0.024 (−0.022 to +0.069; 4 genera)
    - different institution: −0.014 (−0.035 to +0.007)
    - shares a SNP cluster: +0.018 (−0.026 to +0.062)
    - shares no SNP cluster: −0.016 (−0.037 to +0.004)
    - independent in all three respects: −0.046 (−0.080 to −0.011)
    - non-USA isolates: −0.021 (−0.036 to −0.006)
    - USA isolates: +0.006
  - **Paired within-task interaction** (task-level AFT−rule on independent minus on non-independent isolates, then genus means): −0.041 (95% CI −0.067 to −0.015, p = 0.012). All 5 genera with both kinds of isolate are negative: Acinetobacter −0.025, Campylobacter −0.058, Escherichia −0.046, Klebsiella −0.062, Salmonella −0.014.
  - The same interaction for AFT minus the CLSI 2026 binary classifier is −0.008 (−0.029 to +0.014). Both learners lose ground to the rule together, which is what you would expect if learned models exploit relatedness that the fixed rule cannot.
  - On the external set, the overall AFT−rule is −0.042 (−0.128 to +0.044; from `statistics_a7.json`). This is not reported in the manuscript; only the independent-external value (−0.036) is.
  - The human-host subgroup also favours the rule (median bAcc 0.853 for AFT against 0.890 for the rule; Section 3.8).
- **Why it matters:** The paper reads the locked-test null as "no learner differs from the rule". Generalisation, however, is the question that matters for deployment and for B1 (lineage) and C1 (external validation). For that question, every distribution-shifted slice of the committed data points the same way, and the one test of the interaction is nominally significant with a consistent sign across genera. The locked-test parity is plausibly bought with relatedness leakage. The paper's own statement that "the learner-versus-rule comparison moved towards the rule ... within its uncertainty" understates a within-task effect whose interval excludes zero.
- **Fix:**
  1. Report the paired relatedness × method interaction for AFT−rule and binary−rule, on both test sets, with genus-level and laboratory-clustered intervals.
  2. Make the independent subset co-primary for F3/F4, or add it to the Holm family.
  3. Rewrite the Abstract and Conclusion to say: "On isolates unrelated to training, both learners fell behind the rule (−0.046 bAcc); learned models matched the rule only on isolates related to training."
  4. Add an ST- or clade-level holdout (see R41-8).
- **New experiment needed:** No for items 1–3 (re-scoring stored predictions). Yes for the clade-level holdout.

### R41-2 (MAJOR): "Held-out submitters" is a misleading description of the locked test
- **Location:** Abstract sentence 2 ("testing on held-out submitters and later submissions"); Section 2.5; Figure 1 legend (line 257, "a locked test set of held-out submitter groups").
- **Evidence:**
  - In `isolate_splits.csv`, submitter groups are disjoint within species (I verified: 0 overlaps). However, the 12 most common submitters overlap across species.
  - FDA-CVM supplies 21% of training isolates and 35% of locked-test isolates; FDA-CFSAN supplies 14% and 11%. These are centres of one agency and of the same NARMS programme, with the same Sensititre panels.
  - After the paper's own alias merge, 71% of locked-test task records come from an institution that supplied training isolates of the same species. `rescore_subsets.json` gives 65.7% of locked-test isolates.
  - 83% of locked-test records share a BioProject with training (any species), and 47% share a SNP cluster.
  - Only 7% of locked-test task records (893 isolates in the 53 tasks) are independent.
  - The genus-level top-submitter share of the locked test is FDA 69% for Salmonella, 43% for Escherichia and 42% for Klebsiella.
- **Why it matters:** Readers will take "held-out submitters" to mean that the labs are unseen. The Discussion concedes that the locked test "resembles internal validation", but the Abstract, which is what is indexed and cited, does not. This is pattern C1/B3.
- **Fix:**
  1. In the Abstract and Figure 1, describe the locked test as "a split by submitter group in which 66% of isolates came from institutions represented in training".
  2. Name the external set and the 893-isolate independent subset as the only sets that test generalisation.
  3. Report all F-contrasts on the independent subset in Table 8.
- **New experiment needed:** No.

### R41-3 (MAJOR): Genus-level inference rests on single-laboratory genera and on tasks with 1–2 minority isolates; external estimates are unstable
- **Location:** Section 2.10 (genus as unit); Section 3.2 (external F2 = 0.153); Section 3.5; Table 8; `results/a7/labboot.json`.
- **Evidence:**
  - Locked-test Staphylococcus is one submitter ("queensland health", 100% of records; 100% EUCAST, 100% automated), and its tasks have only 6 and 7 minority-class isolates. Yet it carries 1/6 of every genus-mean.
  - In the external set, Campylobacter (PHAC) and Salmonella (Animal and Plant Quarantine Agency, 37 isolates) are each one submitter, and 14 of 49 scorable external tasks come from a single laboratory.
  - Acinetobacter training records are 88–91% WRAIR-MRSN, and its locked test is 90% JCVI. That "genus" is one laboratory pair, yet it is the largest contributor to F1 (genus mean 0.32).
  - External tasks with tiny minority classes are scored:

    | Minimum minority count per task | Tasks | F1 (genus mean) | F3 (genus mean) |
    |---|---|---|---|
    | 1 | 49 | 0.153 | −0.042 |
    | 5 | 45 | 0.170 | −0.031 |
    | 10 | 41 | 0.189 | −0.036 |
    | 20 | 33 (5 genera) | 0.102 | −0.104 |

  - Salmonella ceftriaxone in the external set has 2 non-susceptible isolates and contributes F3 = −0.486. Salmonella gentamicin (1 minority isolate) also enters.
- **Why it matters:** The paper's main statistical safeguard is the claim that genera are independent units. In practice, several "genera" are single laboratories, and bAcc for one task can rest on 1–2 isolates. The resulting intervals measure laboratory idiosyncrasy, not genus-level variation. External-set conclusions, including F2 and the external F3/F4, are not robust to a reasonable inclusion rule. The two-stage laboratory bootstrap cannot resample laboratories within a genus that has only one.
- **Fix:**
  1. Prespecify a minimum minority count (for example 10 per class) for task scoring on each set, and report sensitivity to it.
  2. Flag single-laboratory genus × set cells, and report contrasts without them.
  3. Report a laboratory-weighted (not genus-weighted) estimate next to the genus mean.
  4. State in Section 2.10 that the effective number of independent units is smaller than six for the external set.
- **New experiment needed:** No.

### R41-4 (MAJOR): Testing method, standard, host and country are confounded with every split, not only with the external set, and are reported incompletely and inconsistently
- **Location:** Section 2.2 (platform shares); Discussion paragraph 5 ("66% EUCAST and 53% automated ... against 7% and 34% in training"); `results/a7/method_mix.json`; `scripts/a7_method_mix.py`; `scripts/a7_rescore.py` (`bmd` regex).
- **Evidence:**
  - From `method_mix.json`, automated platform and EUCAST standard shares are:

    | Split | Automated | EUCAST |
    |---|---|---|
    | Training | 34.0% | 7.4% |
    | Locked test | 3.7% | 5.5% |
    | External | 53.4% | 66.2% |

    The manuscript reports only the external contrast.
  - By platform string over the 53 tasks: Phoenix has 34,110 training records against 1 locked-test record. Sensititre is about 37% of training against about 80% of the locked test.
  - Missing platform ("NA") is 29% of training, 16% of locked-test and 30% of external records. `a7_method_mix.py` counts these as "not automated", so the training and external shares are lower bounds and are not comparable across splits.
  - MicroScan is counted as *automated* in `a7_method_mix.py` (`vitek|phoenix|microscan`) but as *broth microdilution* in the `bmd_only` subset of `a7_rescore.py` (`sensitit|microscan|broth microdilution`).
  - Human host share is 28% in training, 11% in the locked test and 83% in the external set. USA records are 83% of the locked test and 19% of the external set.
  - In my stratified re-analysis, AFT−rule changes sign by stratum. On the locked test it is −0.020 among EUCAST records and +0.020 among automated-platform records. On the external set it is −0.037 among automated and +0.010 among non-automated records. All intervals are wide.
- **Why it matters:** This is pattern A3/E1/E2. The locked test does not test transfer across platforms: the most common automated platform in training is almost absent from it. The external set changes standard, host, country, platform and AMRFinderPlus database version at the same time. "Generalisation" is therefore not interpretable along any one axis. The paper's own subset definitions disagree on what counts as broth microdilution.
- **Fix:**
  1. Add a main-text table of split × platform (including missing) × standard × host (human, animal, food, environment) × country, over task records.
  2. Use one platform classification throughout, and report contrasts within platform and standard strata on both test sets.
  3. Remove the "7% and 34%" sentence, or extend it to the locked test.
- **New experiment needed:** No.

### R41-5 (MODERATE): The discard penalty lives in off-scale test readings, so its 0.17 magnitude depends on the test laboratories' panel ranges
- **Location:** Abstract; Section 3.2; Discussion paragraph 1; Conclusion ("about 0.17 balanced accuracy").
- **Evidence (stored predictions, genus-mean):**
  - Locked test: +0.068 on test records with an exactly measured MIC (CI −0.003 to +0.139; median over tasks +0.011), against +0.182 (0.055 to 0.308; median +0.223) on censored test records.
  - External set: +0.086 (−0.032 to +0.203) on exact records against +0.208 (0.046 to 0.369) on censored records.
  - The censored share of test records differs by laboratory and standard. Among locked-test records, "≤"/"<" readings are 44% for CLSI and 27% for EUCAST. In the external set, ">" readings are 41% for EUCAST and 4% for CLSI.
- **Why it matters:** The headline number mixes a real effect (the exact-only model miscalls low-MIC isolates it never saw) with the test panels' share of off-scale readings. A laboratory whose panels resolve most MICs would see a much smaller penalty. The paper presents "about 0.17" as a transportable property of training-set handling. It is consistent with the authors' class-balance mechanism, but it is not a fixed quantity.
- **Fix:** Report F1 stratified by whether the test reading is censored, and per test laboratory against that laboratory's censored share. Qualify the magnitude in the Abstract and Conclusion.
- **New experiment needed:** No.

### R41-6 (MODERATE): Clinically invalid labels for two Salmonella tasks; human clinical breakpoints applied to most isolates
- **Location:** Section 2.4; Table 1; tasks `Salmonella_enterica__gentamicin` and `Salmonella_enterica__cefoxitin`; `src/bpdrift/breakpoints.py::lookup`.
- **Evidence:**
  - `lookup()` returns Enterobacterales order-level breakpoints for Salmonella gentamicin (CLSI 2026 S ≤ 2, R ≥ 8) and cefoxitin (S ≤ 8, R ≥ 32). CLSI M100 states that, for Salmonella spp., aminoglycosides and first/second-generation cephalosporins and cephamycins may appear active in vitro but are not clinically effective and should not be reported as susceptible. Two of the six Salmonella tasks, and therefore a third of that genus's weight, use a "susceptible" category that the standard says not to report.
  - Non-human isolates are 72% of training and 89% of locked-test isolates, all labelled with human clinical breakpoints. The authors acknowledge this, but no ECOFF-based sensitivity analysis is reported.
- **Why it matters:** This is pattern A1. A "susceptible" label that the standard forbids is not a valid clinical target, and it enters the primary metric. The study's framing (VME/ME, acceptance limits) is clinical, yet the locked test is overwhelmingly a food and animal surveillance population.
- **Fix:** Drop or flag these two tasks and re-score. Add an ECOFF-based (wild-type versus non-wild-type) re-scoring for the non-human isolates, which can be done from stored MIC predictions and the EUCAST ECOFF table. Report main contrasts with human-only isolates per test set (not pooled; see R41-10).
- **New experiment needed:** No (re-scoring only).

### R41-7 (MODERATE): Many training sets are dominated by one submitter or are selection-enriched collections, which undermines grouped CV and prevalence-based thresholds
- **Location:** Section 2.5 (task rule "at least three submitter groups"); Section 2.8 (5-fold submitter-grouped CV); Section 3.8 (E. coli cefotaxime); amendment A3 E4 (training-prevalence threshold).
- **Evidence (frozen data, training split, CLSI 2026 truth):**
  - In 23 of 53 tasks one submitter supplies more than 50% of training records; the median top share is 0.49.
  - WRAIR-MRSN supplies 88–91% of training records for all five Acinetobacter tasks and 91% for E. coli aztreonam.
  - E. coli cefotaxime has 93% non-susceptible training records, 78% from one veterinary institute: an ESBL-selective collection. Its locked-test non-susceptible share is 74% and its external share 15%.
  - The within-task range of non-susceptible prevalence across training submitters is 1.00 in most tasks.
- **Why it matters:** This is pattern E2/B3. With one group holding about 90% of records, 5-fold group CV leaves one fold dominated by that group, so tuning and the E1/E2 cross-validation controls effectively validate across one laboratory. The training prevalence used for the A3 threshold reflects deposition and selection, not epidemiology, and the cefotaxime case shows it does not transfer. The "at least three submitter groups" rule is nominal.
- **Fix:**
  1. Report the top-submitter share and the number of effective groups per task (Table 1 or S2).
  2. Rerun the E1/E2 cross-validation controls in tasks where the top share is 0.5 or less, or with submitter-capped resampling.
  3. Identify and flag submitters whose collections were selected by phenotype.
- **New experiment needed:** Yes (training-set cross-validation only; no test access).

### R41-8 (MODERATE): Lineage is controlled only at near-identical-genome level; no sequence-type or clade holdout
- **Location:** Section 2.5; Section 3.8 (twins, independent subset); Section 3.4 (E9 SNP-cluster refit).
- **Evidence:**
  - The independence filter uses PDS SNP clusters (near-identical isolates) and exact genotype–antibiogram twins.
  - 31% of locked-test task records have no PDS cluster and are counted as "not sharing a cluster" by default.
  - No sequence type, clonal complex or core-genome clade is used. The E9 one-isolate-per-SNP-cluster refit already changes shift magnitudes by 1.4 dilutions.
  - R41-1 shows that relatedness changes learner–rule contrasts.
- **Why it matters:** This is pattern B1, the most load-bearing pattern for this study. Lineages such as ST131 or ST258 span many SNP clusters. Learned models can exploit lineage markers (Section 3.8: the determinant count and non-drug determinants carry a large share of SHAP mass), and the rule cannot.
- **Fix:** Assign MLST (from the PD metadata or the assemblies) and hold out whole STs or clonal complexes for at least the E. coli, K. pneumoniae and Salmonella tasks. Report the F-contrasts on that split. At minimum, re-score stored predictions stratified by whether the test isolate's ST occurs in training.
- **New experiment needed:** Yes (an ST-level split requires refitting; ST-stratified re-scoring does not).

### R41-9 (MINOR): Breakpoint values per task and edition are not tabulated; the lookup ranks site preference above taxonomic specificity
- **Location:** Section 2.4; `src/bpdrift/breakpoints.py` (`sub.sort_values(["_pref", "rank_index"])`).
- **Evidence:**
  - The code sorts by site preference before taxonomic rank. A family- or order-level row without a site would therefore beat a species- or genus-level "Non-meningitis" row. I checked all 53 tasks × 3 editions, and none is currently affected (each lookup had candidate rows at a single rank).
  - The S/R values (for example the Acinetobacter gentamicin change 4/16 → 2/8 and amikacin 16/64 → 8/32 between CLSI 2020 and 2026, which drive 2 of the 11 portability tasks) come only from the AMR package and are not cross-checked against M100 or the EUCAST tables in the paper.
- **Why it matters:** This is pattern A1: every label should trace to a documented breakpoint. Portability results depend on which values changed.
- **Fix:** Add a supplementary table of S and R per task × edition, with the source row (organism level and site), verified against the primary documents. Sort by rank before site.
- **New experiment needed:** No.

### R41-10 (MINOR): Subgroup analyses pool the two test sets or omit set-level results
- **Location:** Section 3.8 (human subgroup: "3,451 test isolates, 41 tasks"); Section 3.5.
- **Evidence:**
  - Human-host isolates are about 850 in the locked test and about 2,600 in the external set. The 3,451 pools two sets with opposite method mixes (R41-4).
  - The overall external AFT−rule (−0.042, CI −0.128 to +0.044) is in `statistics_a7.json` but not in the text.
- **Fix:** Report each subgroup per set, and report the overall external F3/F4 next to the locked-test values.
- **New experiment needed:** No.

### R41-11 (MINOR): Per-task class counts are not in the main text
- **Location:** Table 1 (per species only); Table S2 gives `n_test_AFT` but no S/NS counts.
- **Evidence:** Minority-class counts per task and set (for example 6–7 for the S. aureus locked test, and 1–4 for six external tasks) appear nowhere. A reader cannot judge the noise in per-task bAcc.
- **Why it matters:** This is pattern A4.
- **Fix:** Add S/NS/indeterminate counts per task for training, locked test and external set.
- **New experiment needed:** No.

## Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring and breakpoints | Partly met | Censoring and editions are explicit and the corrected binary truth is sound. The breakpoint table is missing (R41-9). The Salmonella gentamicin/cefoxitin labels are invalid (R41-6). The interpretive standard is neither modelled nor stratified (R41-4). |
| A2 class imbalance / VME | Met | VME and ME are reported, with a prevalence threshold. Per-task minority counts are missing (R41-11). |
| A3 reference heterogeneity | Partly met | Platform and standard shares are reported for the external set only, with inconsistent definitions (R41-4). |
| A4 per-class sample sizes | Not met | R41-11; tiny external minority classes (R41-3). |
| B1 lineage | Not met | Only SNP-cluster level. The relatedness × method interaction is significant (R41-1, R41-8). |
| B2 duplicates / leakage | Partly met | Twins removed and vocabularies fitted on training data. The BioProject and institution overlap is large (R41-2). |
| B3 site confounding | Partly met | Per-submitter spread is reported, but genera are single laboratories (R41-3) and training is dominated by single submitters (R41-7). |
| C1 external validation | Partly met | The external set exists but confounds method, standard, host and country (R41-4). The locked test is near-internal (R41-2). |
| C2 metrics beyond accuracy | Met | bAcc, VME, ME, ECE and two EA definitions. |
| C3 uncertainty | Met with caveat | Genus-level CIs throughout, but the units are not independent laboratories (R41-3). |
| C4 split / CV documented | Met | Grouped CV is degenerate where one submitter holds about 90% of records (R41-7). |
| C5 overfitting p ≫ n | Largely met | Feature count is modest and vocabularies are fitted on training data. |
| C6 multiple testing | Met for the family F | The subgroup contrasts (independent, human) sit outside the family, so the R41-1 interaction should be added. |
| D1 rule baseline | Met | The rule is test-informed, as the paper states. |
| D2 null / prevalence model | Met | Constant-predictor baseline for EA. |
| D3 prior methods | Partly met | ResFinder and published MIC predictors are not run head-to-head. |
| E1 representativeness | Not met | 83% of locked-test records are from the USA, 89% are non-human, and Salmonella and E. coli dominate. Clinical framing despite this (R41-4, R41-6). |
| E2 sampling bias | Partly met | Selection-enriched collections are not identified (R41-7). |
| E3 temporal drift | Not met (acknowledged) | The external set is defined by submission date; collection dates are earlier and confounded. |
| F1 interpretability | Partly met | SHAP shares are reported, with a large share of non-specific and lineage features. |
| F2 overstated claims | Mostly met | Exception: the Abstract's "no learner differs" (R41-1) and "held-out submitters" (R41-2). |
| F3 strain markers | Not met | Rule versus learner on unrelated isolates (R41-1). |
| G1–G3 reproducibility | Met | Frozen data with checksums, code, a per-seed results log and a test-access log. I reproduced the contrasts from stored predictions. |
| H1 TRIPOD | Partly met | No data-flow diagram with per-split counts by platform and host. |
| H2 clinical applicability | Met | Only 5 of 53 tasks meet the acceptance limits, as stated. |
| H3 literature | Met | |
| H4 clarity | Not met | Very dense prose. The amendment history overwhelms the results. |
| H5 figures | Not assessed in depth | |

## Scores (1–10)
- Novelty: 4
- Rigour: 4
- Statistics: 5
- Reproducibility: 8
- Clarity: 4
- Journal fit: 5

## Recommendation
**Major revision.** The censoring audit, the size-matched decomposition and the simulation are useful and reproducible. However, the generalisation claims (held-out submitters; learner–rule parity) are not supported once relatedness, laboratory identity and method mix are accounted for, using the authors' own stored predictions. R41-1 to R41-4 must be addressed in the Abstract and Results. If the relatedness interaction (R41-1) is not reported and the Abstract claim is not revised, my recommendation becomes Reject.
