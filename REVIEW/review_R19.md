# Review R19: Associate Editor, Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy)

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (v2, review kit).

Scope of this review: manuscript.md, Final_Manuscript.pdf, Supplementary_Material.pdf, Tables 1–6 and S1–S8, the figures, experiments/PREREGISTRATION.md, src/bpdrift/*.py, and committed results (results/task_level_v2.csv, results/test_access_log.csv, data/frozen/mic_long_v2.parquet, data/splits/*). I ran no release or test-set evaluation. My own checks were (a) summaries of committed per-task test metrics and (b) applying the rule code to the **training** split only. I followed the kit's access rules and did not read earlier reviews, responses, STATE/ or the authors' claim files.

---

## 1. Summary of claims

From 30,444 NCBI isolates (417,895 isolate–drug MICs, 58% censored) linked to AMRFinderPlus genotypes, the authors build 53 species–drug tasks in 7 species. They test on held-out submitter groups (the "locked test") and on isolates submitted from 2025 (the "external set"), and make five claims:
1. Dropping censored training records lowers balanced accuracy (bAcc) by 0.187.
2. An interval-censored XGBoost AFT likelihood does not improve bAcc over collapsing censored values (+0.019, Holm p = 0.19). It raises interval-aware essential agreement (EA) and lowers exact-MIC EA, so "the EA definition must be reported".
3. Catalogue-hierarchical features add 0.027–0.035 bAcc to every learner. This is post hoc, and the registered confirmation was not significant.
4. No learner beats a corrected AMRFinderPlus class rule on bAcc, and all learners have higher VME.
5. Re-thresholding one MIC model under CLSI 2020, CLSI 2026 and EUCAST 2026 is non-inferior to retrained classifiers but does not beat stale ones.

## 2. Overall assessment

The work is careful in many ways. The code is open, test-set accesses are logged, and the manuscript reports its own negative results. But the question this section asks is whether the paper says something new and reliable that microbiologists or AMR-surveillance readers can act on, and in its current form it does not:

- **The only large effect comes from a straw-man ablation.** Throwing censored records away is something no published genome-to-MIC or susceptibility pipeline does. In tasks with up to 95% left-censoring it also makes the retained training set depend on the outcome. The "0.187" effect is close to guaranteed by construction.
- **The other primary findings are nulls or reproduce known practice.** The interval likelihood does not help (RQ2 on bAcc). Portability is not supported (RQ3). The catalogue rule is not beaten (RQ4). The one positive result, hierarchical features, is post hoc and failed its registered confirmation.
- **The MIC-level models are not credible MIC predictors.** On exactly measured MICs, the AFT model's EA (mean 0.602) is below a constant "training-mode" predictor (0.650). The AFT beats that constant in only 26 of 52 tasks, and hierarchical AFT in only 20 of 52. Every method is far below the ≥90% EA expected of an AST device. This undermines the MIC-portability narrative and the EA "reporting requirement" interpretation. The manuscript never shows the comparison with the constant predictor.
- **The test data are not independent.** The locked test is close to internal validation: 64% BioProject overlap, 52% SNP-cluster overlap, and Salmonella's locked test is 40% of its isolates. Both test sets were accessed 2,628 times across four analysis campaigns, and some corrections were adopted after results were seen. Despite this, the abstract and conclusion still use the label "preregistered".
- **The statistical inference does not support the claimed precision.** The p-values in the abstract come from Wilcoxon tests that treat 53 strongly dependent tasks as independent. The species-cluster intervals, which the authors themselves call the appropriate description, include zero for the interval-EA gain, for the exact-EA loss on the locked test and for every hierarchical-feature gain.

Earlier reviewers seem to have accepted the authors' framing of the EA divergence as "a property of the metric" and of the dropped-censored ablation as a headline result. I do not. I also found the following, which the manuscript does not disclose:
- the comparison with the constant predictor;
- the outcome-selection bias of the exact-only EA subset (exact records are a median 21.5% of test records, as low as 0.8%);
- the rule's use of non-causal markers such as marR_S3N;
- platform heterogeneity (Vitek and Phoenix, about 22% of records, despite the Methods listing only dilution methods and gradient strips);
- the description of simulated LLM review rounds as "independent review".

**Would it survive review in this section? No, not in its current form.** I expect at least two of three reviewers to recommend rejection or major revision, and a fixable major revision is not realistic without new independent data and a re-framing. A focused resubmission could be considered: either a data and benchmark resource paper, or a methods note on EA under censoring backed by a simulation or re-censoring study.

---

## 3. Issues

### R19-1 (MAJOR): The headline effect is a straw-man ablation, and the rest of the findings are nulls
- **Location:** Title; Abstract sentences 4–5; §3.2 paragraph 1 ("the most harmful choice in the study"); Discussion paragraph 1; Conclusion; recommendation 1.
- **Evidence:**
  - The "censored records dropped" AFT is the only comparison with a large effect (mean +0.187, Table 3).
  - No cited predictive work discards censored MICs. Nguyen et al. (2018, 2019) and Gerada et al. (2026) keep them as exact or as classes, and binary classifiers never discard them.
  - In my training-split check, several tasks are almost entirely left-censored: E. coli amikacin is 95% left-censored with 4% exact; tobramycin is 87% left-censored with 7% exact. Dropping censored records therefore keeps mostly isolates whose MIC lies above the panel floor. That is selection on the outcome, so the collapse in specificity (ME 0.20, Table 2) is expected rather than discovered.
  - Everything else is null or confirms existing practice: RQ2 is not significant on bAcc, RQ3 is "not supported", the rule is not beaten (RQ4), and the A1 confirmation is not significant.
- **Why it matters:** For a microbiology readership, "do not throw away ≤x readings" is self-evident, and "use the catalogue rule" is current practice (NARMS, ResFinder and AMRFinderPlus concordance studies). Novelty and significance are the main editorial criteria in this section.
- **Fix:**
  - Present the dropped-censored arm as a sanity check, not a finding. Remove "most harmful choice" from the abstract, title logic and recommendations.
  - Report the class composition and MIC distribution of the retained training records to show the mechanism.
  - Re-frame the paper around what is new: a quantified negative result for interval likelihoods on categorical endpoints, plus the data resource.
- **New experiment:** No (re-framing plus a descriptive table from training data).

### R19-2 (MAJOR): The MIC models are no better than a constant on measured MICs, which undermines the MIC-level claims
- **Location:** §3.3; §3.6; Table 2 (EA_exact column); Discussion paragraph 2; Conclusion ("a single MIC model matched … edition-specific classifiers").
- **Evidence:**
  - My analysis of results/task_level_v2.csv (locked test, main tasks) compares mean exact-MIC EA with the "Majority" (training-mode step) predictor, which scores 0.650. The manuscript nowhere reports this comparison.

    | Model | Mean exact-MIC EA | Tasks beating the constant |
    |---|---|---|
    | AFT | 0.602 | 26/52 |
    | Hierarchical AFT | 0.584 | 20/52 |
    | Linear interval | 0.557 | 23/52 |
    | Censored-as-exact regression (best) | 0.748 | 36/52 |
    | Majority (training-mode step) | 0.650 | — |

  - Table 2's own medians tell the same story: AFT 0.613, hierarchical AFT 0.516, linear interval 0.505, majority 0.649.
  - All methods are far below the ≥90% EA used to accept AST devices (ISO 20776-2; CLSI M52; FDA AST guidance).
- **Why it matters:**
  - Portability (RQ3), the original motivation, depends on MIC predictions being accurate near breakpoints. A model that misses measured MICs more often than a constant cannot be presented as "one MIC model serving several editions".
  - The authors' explanation, that the interval-aware gain is "partly a property of the metric", is untested. A competing explanation is a property of the model: with left-censored-dominated leaves, the AFT location estimate has no lower bound, so predictions are pushed below panel floors. The scale σ is a fixed hyperparameter chosen on bAcc, not estimated from the data.
- **Fix:**
  - Add the majority/constant predictor to every EA comparison, and add the 90% EA reference line.
  - Show the distribution of predicted steps relative to each test record's panel floor.
  - Tune MIC-level models on an MIC criterion (held-out interval log-likelihood or EA) as a sensitivity analysis.
  - Restrict MIC-level claims accordingly.
- **New experiment:** Yes (re-tuning; diagnostics on stored predictions).

### R19-3 (MAJOR): The EA-definition claim rests on an untested mechanism, both EA variants are biased, and the existing standard is not cited
- **Location:** Abstract ("the essential-agreement definition must be reported"); §3.3 paragraph 2 ("which we did not test directly"); Discussion paragraph 2; recommendation 2.
- **Evidence:**
  - Exact-only EA keeps only records whose MIC fell inside the testing lab's panel. That is a selection on the outcome. On the locked test this subset is a median 21.5% of records, as low as 0.8%, and 9 tasks have fewer than 30 exact records.
  - Interval-aware EA credits any prediction beyond a censoring limit (metrics.py: `ok = pred >= a-1 & pred <= b+1`).
  - Neither variant estimates MIC accuracy without bias, and the manuscript does not establish which one is valid.
  - Standards for scoring off-scale results in EA already exist (ISO 20776-2:2021; CLSI M52; FDA Class II AST guidance) and are not cited. The "reporting requirement" is presented as new.
- **Why it matters:** This is the paper's main methodological message for microbiologists, and it is currently an untested speculation.
- **Fix:**
  - Run a semi-synthetic re-censoring study. Take exactly measured test records, impose the panel limits of training laboratories, and score each model against the known exact value.
  - Alternatively, or in addition, simulate data with a known latent MIC.
  - Report EA under the ISO 20776-2 off-scale convention.
  - Cite these standards and narrow the novelty claim.
- **New experiment:** Yes.

### R19-4 (MAJOR): The p-values ignore strong dependence between tasks; species-cluster intervals include zero for most claims
- **Location:** Abstract (Holm p = 0.002, p < 0.001, "improved every learner"); §2.10; §3.3; §3.5; Tables 3, 6, S8.
- **Evidence:**
  - 35 of 53 tasks come from E. coli (20) and K. pneumoniae (15). Tasks share isolates across drugs and share held-out submitters. Wilcoxon and sign tests over tasks treat them as independent.
  - The species-cluster 95% CIs include zero for:
    - interval-EA AFT vs regression: +0.030 [−0.004, +0.057], Holm p = 0.002;
    - exact-EA AFT vs regression, locked test: −0.146 [−0.252, +0.006];
    - all four hierarchical-feature gains, e.g. [−0.003, +0.047] with "Holm p < 0.001".
  - The hierarchical gain is concentrated in K. pneumoniae (AFT 0.837 → 0.925, Table S4) and E. coli. It is roughly zero in Salmonella, Campylobacter and S. aureus.
  - The same comparison carries different Holm p-values in different families (AFT vs rule: 0.487 in RQ4, 0.731 in PH2).
  - Per-submitter spread (median range 0.11, maximum 0.52; Table S5) is larger than any method effect, but submitter is not modelled.
- **Why it matters:** The abstract leads with inference that the authors themselves describe as less appropriate. The headline "consistent" effects are uncertain at the level that matters.
- **Fix:**
  - Use a mixed-effects model of per-isolate correctness or per-task metric, with random effects for species, task and held-out submitter, or an isolate- and submitter-cluster bootstrap.
  - Put CIs, not Wilcoxon p-values, in the abstract.
  - Report per-species effects for the hierarchical gain.
- **New experiment:** No (re-analysis of stored predictions).

### R19-5 (MAJOR): Repeated test-set use makes the "preregistered" label misleading, and the registered decision rule conflicts with the headline
- **Location:** Abstract ("53 preregistered … tasks"); §2.11; §3.3 ("By the preregistered decision rule … RQ2 was therefore supported"); Conclusion ("In a preregistered, corrected benchmark"); PREREGISTRATION §10 and A1/A2.
- **Evidence:**
  - test_access_log.csv has 2,628 accesses across v1, the A1 confirmation, A1 secondary analyses, the learning curve and A2.
  - The corrections were proposed after test results had been seen. Two of them (rule intrinsic genes; ">x" coding) changed which method looks best: Table S3 shows the rule rising from 0.845 to 0.889 and the comparators rising.
  - The hierarchical representation was chosen after an error analysis of the first test run.
  - The fresh-task confirmation was not significant, and its test isolates overlap the main locked test by 67% (A2).
  - The registered rule ("bAcc **or** interval-aware EA") declares RQ2 supported. The abstract and title argue the opposite. The OR across two endpoints was itself uncorrected.
- **Why it matters:** Readers will take "preregistered" to mean confirmatory evidence. Here no reported comparison is confirmatory on untouched data.
- **Fix:**
  - Remove "preregistered" from the abstract and conclusion, or qualify it as "preregistered, then re-analysed after test-set exposure".
  - State plainly in the abstract that RQ2 met its registered criterion only through interval-aware EA, which the authors now consider partly a metric artefact.
  - Obtain genuinely untouched evaluation data, for example antibiograms deposited after the 29 Nov 2026 freeze, or an independent non-NCBI collection.
- **New experiment:** Yes (new independent test data).

### R19-6 (MAJOR): The locked test is close to internal validation, and the external set is thin where it matters
- **Location:** §2.5; Table 1; §3.2 ("Results on cluster-disjoint isolates were similar"); Discussion limits paragraph.
- **Evidence:**
  - 64% of locked-test isolates share a BioProject with training data, and 52% share a SNP cluster.
  - Salmonella's locked test is 3,937 of 9,885 pre-2025 isolates (40%), not "about a fifth".
  - External set: Salmonella has 37 isolates and C. coli 26 (Table 1). 10 of 50 external tasks have n < 50 and 4 have fewer than 10 resistant isolates (task_level_v2.csv).
  - The "cluster-disjoint" analysis removes test isolates whose cluster is in training. It does not hold whole lineages out of training.
  - SHAP (§3.7) puts 41% of the attribution mass on determinants outside the drug's subclass, and less than half on drug-relevant determinants in 17 of 53 tasks. This is a lineage-signal warning (pattern B1).
- **Why it matters:** Generalisation to new laboratories and lineages is the central promise of a "multi-laboratory benchmark".
- **Fix:**
  - Add leave-BioProject-out and leave-SNP-cluster/ST-out evaluation, with whole clusters excluded from training.
  - Report per-task n, R, S and I counts for both test sets.
  - Flag or exclude external tasks with fewer than about 10 isolates per class.
  - Correct the "about a fifth" statement.
- **New experiment:** Yes.

### R19-7 (MAJOR): The VME comparison with the rule reflects operating points, and the clinically decisive result is buried
- **Location:** Abstract ("all learners had higher pooled very-major-error rates"); §3.4 paragraph 2; Figure 6B; Table S8 (PH2).
- **Evidence:**
  - Learners are tuned on bAcc and thresholded at a fixed 0.5. The rule sits at a different point of the trade-off (ME 0.064 vs 0.020 for AFT).
  - Per task, the hierarchical learners' VME excess over the rule is not significant (PH2 Holm p = 0.167 for all three, CIs include zero). Only allele-level AFT differs.
  - Only 5–8 of 53 tasks meet VME ≤ 1.5% and ME ≤ 3% for any method.
- **Why it matters:** For clinical and surveillance microbiologists, the main result is that no approach comes close to acceptance criteria. The rule-vs-learner VME contrast is a threshold choice, not a property of the methods.
- **Fix:**
  - Compare VME at matched ME (and ME at matched VME) using the stored probabilities.
  - Report sensitivity at fixed specificity, with per-task CIs and resistant counts.
  - Move the acceptance-limit result into the abstract and conclusion.
  - Soften "all learners had higher VME".
- **New experiment:** No (stored predictions).

### R19-8 (MAJOR): The models are not "genome-based", and the "AMRFinderPlus class rule" is the authors' own hand-built mapping
- **Location:** Title; §2.6; §2.7; rules.py DRUG_KEYS; §3.4; §3.7 (47% of VMEs without a determinant); Discussion.
- **Evidence:**
  - Features are only the AMRFinderPlus determinant calls in Pathogen Detection. There are no k-mers, pan-genome, SNPs outside the catalogue, porin or efflux regulatory variants, or copy number. ML can therefore only re-weight the catalogue, so "no learner beat the rule" is close to built in.
  - The rule is the authors' DRUG_KEYS mapping, revised in amendment A2 after test exposure. It is not AMRFinderPlus output.
  - Applying the rule code to the **training split only**:
    - marR_S3N, a common E. coli polymorphism, triggers NS calls for ampicillin (885 training isolates), chloramphenicol, doxycycline and levofloxacin;
    - amoxicillin-clavulanate is keyed only to CEPHALOSPORIN/CARBAPENEM subclasses (training sensitivity 0.64 in Salmonella, 0.74 in E. coli);
    - training specificity is 0.18 for K. pneumoniae cefepime, 0.31 for E. coli cefotaxime and 0.35 for K. pneumoniae levofloxacin.
  - The AMRFinderPlus catalogue was validated against NARMS-type phenotypes (Feldgarden et al., 2019). Those phenotypes overlap these data, which creates circularity in favour of the rule and of the catalogue features.
- **Why it matters:** The title overstates the scope. The benchmark's reference baseline is ad hoc and still contains non-causal markers.
- **Fix:**
  - Retitle, for example "catalogue-based" or "AMRFinderPlus-genotype-based".
  - Publish the full drug-to-subclass mapping as a supplementary table, with a curation rationale per drug.
  - Remove non-causal markers, or justify them.
  - Compare against an established curated rule set (ResFinder phenotype tables, or published NARMS concordance rules).
  - Discuss the catalogue–phenotype circularity.
  - Optionally add one whole-genome feature set (unitigs or k-mers) for a subset of tasks.
- **New experiment:** Partly (a curated-rule comparison; optional genome features).

### R19-9 (MODERATE): Representativeness and choice of interpretive criteria
- **Location:** Title ("multi-laboratory"); §2.4; §3.7 paragraph 2; Discussion limits paragraph.
- **Evidence (from mic_long_v2.parquet):**
  - 78% of isolates are from the USA.
  - The six largest submitter groups, all US federal programmes, contribute 68% of isolates: FDA-CVM 22.7%, FDA-CFSAN 12.1%, WRAIR-MRSN 10.7%, unspecified FDA 9.3%, CDC 8.7%, USDA-FSIS 4.7%.
  - Salmonella records have essentially no human-host annotation.
  - Accuracy is lower on human isolates (median AFT 0.853 vs 0.930), and the rule is relatively stronger there.
  - Human clinical breakpoints are applied to food and animal isolates, and no ECOFF-based endpoint is evaluated.
- **Why it matters:** Surveillance readers (EU, LMIC) need to know whether the results transfer. For non-human isolates, ECOFF-based wild-type/non-wild-type calls are the relevant endpoint (Kahlmeter and Turnidge, 2023).
- **Fix:**
  - Add a composition table (country, source, programme).
  - Make the human-clinical subset a co-primary analysis.
  - Add an ECOFF endpoint for non-human isolates.
  - Temper "multi-laboratory" to reflect US-programme dominance.
- **New experiment:** Yes (ECOFF endpoint on test sets).

### R19-10 (MODERATE): The phenotypic reference is heterogeneous and misdescribed
- **Location:** §2.2 ("broth or agar dilution, gradient strips"); Discussion ("several methods and platforms that we could not model").
- **Evidence:** In the frozen data, records are Sensititre 45%, Vitek 11.5%, Phoenix 10.8%, MicroScan 0.6%, and unknown 31%.
  - Vitek and Phoenix are automated systems with narrow, algorithm-derived MIC ranges and heavy censoring. They are not "broth or agar dilution".
  - The 0.15-log2 off-series filter would remove genuine gradient-strip half-dilutions, so whether any strip data remain is unclear.
  - Method and platform are not used for stratification.
- **Why it matters:** Reference quality and censoring patterns depend on the method (pattern A3). The EA and censoring conclusions may be driven by Vitek/Phoenix panel limits.
- **Fix:**
  - Describe the methods correctly with counts.
  - Stratify the RQ2 and EA results by platform (reference BMD-like Sensititre vs automated systems).
  - State what the QC filter removed, by platform.
- **New experiment:** No (stratified re-analysis of stored predictions).

### R19-11 (MODERATE): Breakpoint portability is weakly motivated, under-powered and over-claimed in the abstract
- **Location:** Abstract last results sentence; §2.10; §3.6; Table 5; PREREGISTRATION §9.
- **Evidence:**
  - Only 2.8% of deposited calls disagree with re-interpretation (§3.1).
  - The CLSI 2020→2026 comparison has 11 tasks.
  - The registered non-inferiority test covers only AFT vs the CLSI 2026 classifier on the same edition, using a one-sided 97.5% bootstrap CI of the **median**. The manuscript uses a species-cluster CI of the **mean** without listing this as a deviation.
  - The abstract's "non-inferior to classifiers retrained for each edition" extends the claim to comparisons that the Figure 5 legend calls "descriptive".
- **Fix:**
  - Reword the abstract.
  - List the deviation.
  - Present per-task results for the pairs that were actually revised (K. pneumoniae aminoglycosides, piperacillin-tazobactam, fluoroquinolones, polymyxins).
- **New experiment:** No.

### R19-12 (MODERATE): The hierarchical-feature gain is measured against a weak allele-level baseline and over-generalised
- **Location:** Abstract; §3.5; Discussion paragraph 3; Conclusion; recommendation 3.
- **Evidence:**
  - The allele-level vocabulary keeps tokens seen at least 5 times and keeps AMRFinderPlus tags (for example "=PARTIAL"), which fragment one gene into several features.
  - A gene-family representation, common in prior ML work, was not tested.
  - The gain is concentrated in K. pneumoniae and E. coli, its species-cluster CIs include zero, and the registered confirmation failed (+0.013, CI −0.055 to +0.059).
  - The Conclusion nevertheless says the features "improved all learners".
- **Fix:**
  - Run ablations with family-only, subclass-only and tag-stripped allele features.
  - Present the effect per species.
  - Remove the unconditional wording from the Conclusion and recommendations.
- **New experiment:** Yes.

### R19-13 (MODERATE): Tuning protocol disadvantages the MIC-level comparisons
- **Location:** §2.8; experiment.py (`tune`, SPACE_AFT).
- **Evidence:**
  - Every method, including the MIC regressors, is tuned on CLSI 2026 bAcc. EA and ECE are therefore measured on models not selected for MIC accuracy or calibration.
  - The AFT search space is six times larger (distribution × scale) but receives the same 12 random configurations.
  - The AFT scale σ is a fixed grid hyperparameter, not estimated from the data, and it directly sets P(NS) and ECE.
- **Fix:** Add a sensitivity analysis with MIC-level models tuned on held-out interval log-likelihood. Give an equal effective search budget, or use a grid for the low-dimensional AFT parameters.
- **New experiment:** Yes.

### R19-14 (MAJOR): Simulated reviews are presented as "independent review", and the back matter is incomplete
- **Location:** §1 paragraph 5 ("Independent review of a first analysis"); §2.11 ("Fourteen independent review rounds … found errors"); Generative AI Statement; Author Contributions; Funding; Data Availability.
- **Evidence:**
  - The AI statement says the autonomous agent "ran simulated peer-review rounds", and PREREGISTRATION A2 points to REVIEW/review_R00..R13.
  - The Methods call these rounds "independent review", which a reader will take to mean human or external peer review.
  - The model name, dates, author verification statement, CRediT roles, funding, repository URL and Zenodo DOI are all placeholders.
  - The statement says the agent "selected the journal and topic".
- **Why it matters:** This is misleading provenance in the Methods, and the editorial office would return the submission as incomplete. Frontiers requires human accountability for AI-generated content.
- **Fix:**
  - Describe the rounds accurately (simulated, AI-generated critiques).
  - Complete every placeholder.
  - Have named authors attest to verifying the data, code and references.
- **New experiment:** No.

### R19-15 (MINOR): Inconsistent counts and descriptions
- The abstract says "eight species" and §2.1 lists eight taxonomic groups including Enterobacter. Table 1 has no Enterobacter row and splits Campylobacter in two, and P. aeruginosa has 0 main tasks.
- The protocol counts (3,135 / 7,926 / 19,414) differ from the manuscript counts (3,126 / 7,924 / 19,394) without explanation.
- "About a fifth" in §2.5 is wrong for Salmonella (see R19-6).
- **Fix:** Reconcile the counts and add a flow diagram (TRIPOD-style).
- **New experiment:** No.

### R19-16 (MINOR): Reporting of the statistics families
- The same contrast appears in several Holm families with different adjusted p-values (RQ2/RQ4/PH2).
- The trivial Majority comparison is part of the RQ4 Holm family.
- ECE is reported for the rule's 0/1 output, where it is not meaningful.
- **Fix:** Use one family per contrast, drop Majority from the family, and drop ECE for the deterministic rule.
- **New experiment:** No.

### R19-17 (MINOR): Per-task sample sizes are missing from the main text (pattern A4)
- The main tables give medians only. The R/S/I and exact-record counts per task and per test set exist only in results files.
- Figures 3–5 show paired differences only, with no absolute per-task performance.
- **Fix:** Add a main-text or supplementary table of per-task n, n_R, n_S, n_I and n_exact for both test sets. Add an absolute-performance panel.
- **New experiment:** No.

### R19-18 (MINOR): Literature and sources
- Missing references:
  - ISO 20776-2, CLSI M23 and M52, and FDA AST guidance (needed for the EA and VME definitions);
  - NARMS genotype–phenotype concordance studies (e.g. Tyson et al. on Campylobacter and E. coli);
  - MIC-prediction studies in E. coli (e.g. Pataki et al., 2020; Moradigaravand et al., 2018).
- The main foil is a non-peer-reviewed Zenodo data deposit (Shuaibu, 2026).
- Aselstyne et al. carries an unusual DOI prefix (10.64898); verify that it is correct. It is also cited for a breakpoint-relabelling claim it may not directly support.
- **Fix:** Add the references, verify the DOIs, and motivate the study from peer-reviewed work.
- **New experiment:** No.

### R19-19 (MINOR): Preregistered analyses dropped
- The learning curve (relevant to the value of public data), the SHAP-vs-published-effects comparison and the rank-biserial effect size were dropped (deviations D5, D6, D10).
- **Fix:** Re-run the learning curve on training-set CV, which needs no test access, or state clearly that these questions remain open.
- **New experiment:** Yes (training-set CV only).

### R19-20 (MINOR): Possible proxy features for laboratory or pipeline
- The token count (`N:n_tokens`) and AMRFinderPlus assembly-quality tags (=PARTIAL, =PARTIAL_CONTIG_END) can encode the sequencing pipeline and submitter, despite the statement that "no submitter … information was given".
- **Fix:** Run an ablation without the count and with tags stripped.
- **New experiment:** Yes (small).

### R19-21 (MINOR): Clarity
- The abstract is dense with Holm p-values and in-house terms ("exactified", "collapsed", "stale").
- Results interleave registered and post hoc analyses.
- **Fix:** Rewrite the abstract around effect sizes with CIs. Separate confirmatory, secondary and post hoc results under explicit subheadings.
- **New experiment:** No.

---

## 4. Forecast of three real reviewers in this section

**Reviewer 1: clinical microbiologist or AST methods expert.**
- Will object that no method meets the CLSI M52 / ISO 20776-2 acceptance criteria, and that EA is far below 90%.
- Will ask for EA/CA/VME/ME computed per the standard, with off-scale handling as ISO prescribes (R19-2, R19-3, R19-7).
- Will flag that Vitek and Phoenix data are pooled with reference methods (R19-10).
- Will flag human breakpoints applied to animal and food isolates, and demand ECOFF analyses (R19-9).
- Will note that the rule baseline is ad hoc (R19-8).
- Likely verdict: major revision or reject, citing "limited clinical relevance; no method fit for purpose".

**Reviewer 2: AMR genomics or bioinformatics expert (AMRFinderPlus/ResFinder user).**
- Will say the features are catalogue-only, so "genome-based" is overstated, and ML cannot beat a catalogue it is built from (R19-8).
- Will ask for lineage-aware splits (ST or cluster held out) and evidence that predictions are not lineage markers, given the SHAP results (R19-6; patterns B1/F3).
- Will question US/NARMS dominance and the circularity with AMRFinderPlus curation (R19-8, R19-9).
- Will want comparison to ResFinder or published NARMS concordance rules, and probably a k-mer/unitig model (R19-8).
- Likely verdict: major revision.

**Reviewer 3: biostatistician or ML methodologist.**
- Will reject task-level Wilcoxon tests over dependent tasks and ask for mixed models or clustered bootstraps; the claims fail at species level (R19-4).
- Will object to repeated test-set use and the failed confirmation, and ask for untouched data (R19-5).
- Will note that the dropped-censored ablation is biased by construction (R19-1).
- Will demand a simulation with known latent MICs to settle the EA question (R19-3).
- Will note that every model was tuned on bAcc (R19-13).
- Likely verdict: reject, or major revision with new data.

Expected outcome of the panel: Reject, with resubmission possible if the paper is reframed and the evidence on independent data is new.

---

## 5. Scores (1–10)

| Criterion | Score | Basis |
|---|---|---|
| Novelty | 3 | Headline effect is a straw man; other findings are null or confirm practice; the EA point is partly covered by existing ISO/CLSI conventions. |
| Rigour | 5 | Careful logging and controls, but a near-internal locked test, heavy test reuse, an ad hoc rule and MIC models below a constant. |
| Statistics | 4 | Task-level tests ignore dependence; species-cluster CIs include zero for most headline claims; Holm families are inconsistent. |
| Reproducibility | 7 | Code, frozen data, access log and per-seed results are released; repository URL and DOI are placeholders; platform description is inaccurate. |
| Clarity | 6 | Generally precise and candid, but a dense abstract, mixed confirmatory and post hoc results, and misleading "independent review" wording. |
| Journal fit | 5 | Topic fits the section; practical value to microbiologists and surveillance readers is limited in the current framing. |

## 6. Recommendation

**Reject.** A resubmission would be welcome if it:
- obtains untouched, independent test data and runs lineage-aware evaluation;
- settles the EA question with a re-censoring or simulation study and the standard ISO/CLSI definitions;
- reports the MIC models against a constant baseline and the acceptance thresholds;
- re-frames the contribution around the data resource and the negative interval-likelihood result;
- corrects the provenance statements and completes the back matter.

Issue counts: FATAL 0, MAJOR 9 (R19-1 to R19-8, R19-14), MODERATE 5 (R19-9 to R19-13), MINOR 7 (R19-15 to R19-21).
