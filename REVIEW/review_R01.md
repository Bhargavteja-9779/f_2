# Review R01 — Domain expert (clinical microbiology / AMR genomics)
**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology, Original Research)
**Verification:** I read src/bpdrift/{breakpoints,interpret,metrics,mic,rules}.py, data/raw/amr_pkg/clinical_breakpoints.txt, data/frozen/mic_long_v1.parquet, data/splits/task_selection*.csv, results/{raw_results.csv,audit_rq1_by_task.csv,error_analysis.json,statistics*.json} and experiments/PREREGISTRATION.md. Every number below that is not quoted from the manuscript was recomputed from these files.

## Summary of the submission
The authors linked 30,475 NCBI BioSample antibiograms to Pathogen Detection AMRFinderPlus genotypes and trained XGBoost AFT (interval-censored) models of the MIC for 53 species–drug tasks. They compare these with binary, regression, multiclass, linear interval-regression and rule comparators on submitter-held-out and temporal test sets. They then re-threshold the predictions under CLSI 2020, CLSI 2026 and EUCAST 2026, and add catalogue-hierarchical features.

## Significance for the field
The question matters. Breakpoint drift and MIC censoring are real obstacles to reusing public AST data, and a model that outputs MICs, not categories, is attractive for surveillance. The data audit (58% censored; panel heterogeneity) is useful in itself. Submitter-held-out evaluation, a temporal set and an access log are more rigorous than most of this literature.

However, the domain layer is where the paper's claims live: breakpoints, categories, error-rate definitions, essential agreement and the rule baseline. That layer contains several errors I could verify, and they change or invalidate the headline conclusions:
- The "portability to EUCAST" result is built on a mis-specified EUCAST category scheme and a breakpoint lookup that drops most systemic EUCAST breakpoints.
- The "calibrated MIC" claim rests on an essential-agreement definition that rewards predictions in censored tails. On on-scale MICs the AFT model is no better than predicting the modal MIC.
- The "rule matches ML" finding uses a rule that counts intrinsic chromosomal genes.
- The reported error rates are 3 to 6 times above every accepted performance standard, and the paper does not say so.

Readers in clinical microbiology would not accept the results as framed.

## Issues

### R01-1 — FATAL — EUCAST "I" (susceptible, increased exposure) is treated as non-susceptible, and this drives the EUCAST and portability results and the "disagreement" audit
**Location:** Section 2.4 ("non-susceptible (intermediate or resistant)"); Section 2.10; src/bpdrift/metrics.py:15 (`y_true_ns: 1 = non-susceptible (I/R)`); src/bpdrift/interpret.py `categorise`; Section 3.1; Section 3.4; Table 3; Figure 5.
**Evidence:**
- Since 2019, EUCAST "I" means *susceptible*, increased exposure. For several agent–organism pairs EUCAST sets an arbitrary "S ≤ 0.001 mg/L", so that **all wild-type isolates are categorised I**. The lookup returns exactly this for the paper's tasks: Campylobacter jejuni/coli ciprofloxacin S = 0.0001, R = 0.5; A. baumannii ciprofloxacin S = 0.0001, R = 1; P. aeruginosa ciprofloxacin, levofloxacin, imipenem, ceftazidime and piperacillin–tazobactam all S = 0.0001.
- Under the code, every wild-type isolate in these tasks becomes "non-susceptible" under EUCAST 2026.
- results/audit_rq1_by_task.csv: Campylobacter coli ciprofloxacin `disagree_EUCAST_2026` = 0.812 and C. jejuni = 0.794, while `disagree_CLSI_2026` = 0.000 and 0.005. P. aeruginosa tasks show 17–24% EUCAST disagreement for the same reason. Section 3.1 nevertheless names "Campylobacter with ciprofloxacin" among the leaders and attributes it to "breakpoint revisions". The CLSI M45 breakpoint (≤1/≥4) is unchanged in every edition from 2020 to 2026 in the authors' own table.
- Two of the 18 CLSI↔EUCAST portability tasks (Campylobacter ciprofloxacin ×2) and A. baumannii ciprofloxacin are degenerate under this scheme. The EUCAST-trained binary comparator scores a mean of 0.786 balanced accuracy in these comparisons, versus 0.837 for the CLSI-trained one. The only "significant" portability result (EUCAST→CLSI, raw p = 0.039) is a comparison against this handicapped comparator.
**Why it matters:** The paper's clearest practical claim ("predictions transfer across breakpoint editions") is partly an artefact of collapsing a susceptible category into non-susceptible. Clinically, it would report wild-type P. aeruginosa as non-susceptible to ceftazidime.
**Fix:** For EUCAST use S+I versus R (susceptible at any dosing) as the binary endpoint, or report a three-category analysis with categorical agreement, minor errors, ME and VME (CLSI M52 / ISO 20776-2 nomenclature). Remove tasks where EUCAST has no S category from the binary EUCAST analysis, or analyse them as WT/non-WT against ECOFFs. Re-run RQ1 disagreement and RQ3 portability. Correct the Campylobacter statement.
**New experiment:** Yes (re-analysis of existing predictions; no retraining needed for the AFT model).

### R01-2 — MAJOR — The breakpoint lookup silently drops systemic EUCAST breakpoints, so the EUCAST analysis covers a biased subset of tasks
**Location:** src/bpdrift/breakpoints.py `lookup` (`sub = sub[sub.site.isna() & (~sub.uti.astype(bool))]`); Section 2.4 ("for systemic, non-urinary infections"); Section 3.4 ("18 tasks").
**Evidence:**
- In clinical_breakpoints.txt the EUCAST 2026 Enterobacterales MIC rows carry a `site` label: ciprofloxacin "Non-meningitis" 0.25/0.5, ceftriaxone "Non-meningitis" 1/2, meropenem "Non-meningitis" 2/8, ampicillin "Intravenous" 8/8.
- Because the filter keeps only rows with an empty site, `lookup('Escherichia coli','ciprofloxacin','EUCAST 2026')` returns None. So does the same call for E. coli/K. pneumoniae ceftriaxone, ciprofloxacin, meropenem, ampicillin and cefotaxime.
- These are the most important systemic agents. The EUCAST analysis is instead dominated by agents with unlabelled rows, including the degenerate I-only ones from R01-1.
- The Methods statement "systemic, non-urinary" is therefore not what the code does. "Non-meningitis" *is* the systemic breakpoint.
**Why it matters:** The CLSI↔EUCAST conclusions describe an unrepresentative, non-random subset of tasks, and readers would assume EUCAST was applied wherever it exists.
**Fix:** Select "Non-meningitis" or "Intravenous" rows explicitly when there is no unlabelled row. Tabulate the breakpoint actually used for every task × edition in a supplementary table, including the source row and note. Re-run RQ3.
**New experiment:** Yes (re-analysis).

### R01-3 — FATAL — Essential agreement is inflated by crediting any prediction beyond a censored limit; on on-scale MICs the AFT model is no better than the majority predictor
**Location:** Section 2.10 (EA "within one step of the observed value or of the observed censored range"); src/bpdrift/metrics.py:6–12 and mic.py `step_interval` (censored bounds set to ±inf); Table 2 EA column; Section 3.2 ("AFT beat ... essential agreement by a median of 0.026"); Discussion ("carries calibrated MICs").
**Evidence:**
- For a "≤ x" truth the lower bound is −inf, so *any* prediction ≤ x+1 counts as agreement. The same applies at the top of the range.
- With 58% censored records, this rewards a model that pushes predictions into the tails, which is exactly what an AFT likelihood with censored data does.
- The preregistration (Section 3, secondary metrics) commits to reporting exact-only EA, and raw_results.csv contains it (`ea_exact`). The manuscript omits it.
- My recomputation over all 69 tasks on the locked test, pooling exact-MIC records (n = 20,512):

| method | interval EA (median) | exact-only EA (pooled) |
|---|---|---|
| AFT (v1) | 0.860 | **0.822** |
| majority | 0.469 | **0.820** |
| censored-as-exact regression | 0.840 | 0.899 |
| MIC multiclass | 0.831 | 0.898 |
| AFT, drop censored | 0.596 | 0.911 |

- On the external temporal set (n = 7,047 exact records): AFT 0.613, majority 0.545, regression 0.598.
- FDA guidance for AST device clearance and ISO 20776-2:2021 both require EA ≥ 90% on evaluable (on-scale) results. ISO 20776-2 handles off-scale results specifically and does not count them as automatic agreement.
**Why it matters:** The claim that the model "carries calibrated MICs that survive breakpoint changes" is the paper's justification for MIC-level modelling. On the MICs that can actually be checked, the AFT model is indistinguishable from predicting the modal MIC and clearly worse than the simple comparators. The one RQ2 "win" (EA on later submissions) is a property of the metric, not of the model.
**Fix:**
- Report EA per ISO 20776-2: on-scale reference MICs only, with off-scale results handled by the standard's rules.
- Report bias (the percentage of predictions above or below the reference).
- Report exact-match (±0 dilution) agreement and a calibration check of the predictive distribution, for example coverage of the 80% and 95% predictive intervals on exact MICs.
- Restate RQ2 and the Discussion accordingly.
**New experiment:** No (the values exist in results); restating requires re-analysis.

### R01-4 — MAJOR — VME/ME definitions deviate from CLSI M52 / FDA / ISO conventions, and the rates are far above every acceptance threshold without comment
**Location:** Section 2.10 ("very-major-error rate (non-susceptible isolates called susceptible)"); Table 2; Section 3.5; Discussion.
**Evidence:**
- In the standards, a VME is a *resistant* reference called susceptible, with resistant isolates as the denominator. Errors involving I or SDD are *minor* errors. The code (metrics.py `binary_metrics`) counts I and SDD isolates (CLSI cefepime and piperacillin–tazobactam SDD; every EUCAST I) as "VME" when called S. The preregistration itself calls these "VME-like"; the manuscript drops the qualifier.
- error_analysis.json `by_distance`: the error rate is 0.557 at one dilution above the S breakpoint. For most of these CLSI breakpoints (S ≤ x, I = 2x, R ≥ 4x) that is precisely the I category, so most of the reported "VMEs" are minor errors.
- Even on the authors' lenient definition, Table 2 reports median VME of 9.0% for AFT and 7.0% for the edition-specific classifier on held-out laboratories. error_analysis.json gives an E. coli VME of 16.9% and a K. pneumoniae ME of 14.4%.
- FDA acceptance criteria are VME ≤ 1.5% and ME ≤ 3% (with EA ≥ 90%). Recomputed from raw_results.csv, only **4 of 50** v1 tasks meet VME ≤ 1.5% and ME ≤ 3% for AFT, and 3 of 50 for the binary classifier.
**Why it matters:** Clinical microbiology readers judge genotype-based AST by these error rates. The manuscript never says that no model approaches acceptable performance, while the Abstract and Conclusion describe predictions "as accurate as binary classifiers" and "valid as breakpoints change".
**Fix:**
- Report categorical agreement, minor error, ME (denominator: S isolates) and VME (denominator: R isolates) in standard form, with exact binomial CIs per task.
- Report the fraction of tasks meeting FDA/ISO thresholds.
- State plainly that the methods are not fit for replacing AST and discuss the surveillance use case instead.
**New experiment:** No (re-analysis).

### R01-5 — MAJOR — The AMRFinderPlus rule baseline counts intrinsic chromosomal genes and is a straw man; the error analysis built on "drug-relevant determinants" inherits the flaw
**Location:** Section 2.8 (i); src/bpdrift/rules.py `DRUG_KEYS`; Section 3.2; Section 3.5; Section 2.13 ("indicator for any determinant whose subclass covers the drug"); Discussion ("a simple gene-presence rule matches tuned models").
**Evidence:**
- `token_subclass` maps blaEC to BETA-LACTAM, blaOXA-66 (OXA-51 family) to CARBAPENEM, blaADC to CEPHALOSPORIN, and oqxA/oqxB to "...QUINOLONE...".
- In the frozen data, blaEC is present in 100% of E. coli, blaOXA-51-family and blaADC in 99.8% of A. baumannii, and blaSHV in 97.8% of K. pneumoniae. oqxAB is chromosomal in K. pneumoniae.
- As a result, rule specificity is 0.000 for E. coli ampicillin, 0.018 for A. baumannii imipenem, 0.056 for A. baumannii meropenem, 0.000 for A. baumannii ampicillin–sulbactam, and 0.026/0.031 for K. pneumoniae ciprofloxacin/levofloxacin (raw_results.csv). Balanced accuracy is about 0.50 in each.
- The cefoxitin rule calls any CEPHALOSPORIN-subclass gene (for example CTX-M ESBLs) cefoxitin-resistant, although ESBLs do not hydrolyse cephamycins. K. pneumoniae cefoxitin specificity is 0.245.
- No gene-presence rule used in practice (ResFinder phenotype tables, the AMRFinderPlus/PD "resistance phenotype", EUCAST expert rules) counts intrinsic genes in this way.
- The same "drug-relevant determinant" flag drives two analyses. First, Section 3.5's "51% of VMEs had no catalogued determinant" and "ME with determinant". Second, the "15–38% of test isolates carried a drug-relevant allele never seen in training" motivation for Amendment A1.
- Intrinsic chromosomal alleles (blaOXA-51-family variants, blaADC, blaEC, blaSHV/LEN/OKP) differ by lineage. An "unseen allele" of these is a lineage marker, not a resistance mechanism. The hierarchical "gene family" feature that rescues them may therefore encode population structure (pattern F3/B1).
**Why it matters:** "The rule matches tuned ML" and "errors at unseen resistance alleles" are two of the paper's main messages, and both depend on a mis-specified rule.
**Fix:**
- Exclude intrinsic and core genes, using the AMRFinderPlus catalogue's `scope = core`, species-specific intrinsic lists and EUCAST Expected Resistant Phenotypes.
- Implement the rule with drug-level (not class-level) mapping, for example cephamycin activity for cefoxitin requiring AmpC (CMY/DHA/ACC/FOX) or porin mutations, and carbapenemase-only rules for carbapenems.
- Also compare against ResFinder 4 / PointFinder phenotype predictions as an established benchmark (pattern D3).
- Redo the error analysis, and report the "unseen allele" figure separately for acquired versus intrinsic genes.
**New experiment:** Yes (re-run rule baseline and error analysis; AFT-hier possibly re-run with intrinsic genes flagged).

### R01-6 — MAJOR — Labels for some species–drug pairs are clinically invalid or not determinable from MIC alone
**Location:** Section 2.5 task list (data/splits/task_selection.csv); Section 3.1 audit.
**Evidence:**
(a) **Salmonella gentamicin, Salmonella cefoxitin and Salmonella amoxicillin–clavulanate** are analysed with Enterobacterales order-level breakpoints (lookup returns `B_[ORD]_ENTRBCTR`). CLSI M100 instructs that for Salmonella/Shigella, aminoglycosides and first/second-generation cephalosporins and cephamycins "may appear active in vitro but are not effective clinically and should not be reported as susceptible". A "CLSI 2026 susceptible" label for these tasks has no clinical meaning.
(b) **S. aureus clindamycin** (task 51): in the frozen data, 133 erm-positive isolates have a clindamycin MIC ≤ 0.5 mg/L, and **128 (96%) were deposited as R**. This is inducible MLSB resistance detected by D-test, and CLSI requires such isolates to be reported resistant. The MIC-derived "CLSI 2026" label calls them susceptible, so a model that correctly flags erm is scored as making a major error. This also explains the 11.6% "disagreement" for this pair in the audit, which the paper blames on breakpoint drift.
(c) **Host and source:** about half of the isolates come from FDA-CVM/CFSAN/USDA (NARMS retail meat and food animals). Hosts include dog (1,544), chicken (1,128), cattle and pigs. All are interpreted with *human systemic* clinical breakpoints. For surveillance of such isolates, ECOFFs (WT/non-WT; Kahlmeter and Turnidge 2023, which is in the reference list but never cited) are the appropriate and more genotype-concordant endpoint.
(d) **Polymyxins:** CLSI removed the S category for colistin and polymyxin B in 2020 (lookup S = 0.0001). The 100% / 88% / 76% / 42% "disagreement" for P. aeruginosa / E. coli / K. pneumoniae polymyxins in audit_rq1_by_task.csv is a category-definition artefact. Section 3.1 lists K. pneumoniae polymyxin B as the top example of breakpoint inconsistency.
**Why it matters:** The audit statistic in the abstract (2.7% inconsistent; "25 pairs > 10%") mixes real breakpoint revisions (aminoglycosides 2023; piperacillin–tazobactam 2022/2023) with D-test reporting rules, the removal of a category and the EUCAST-I artefact. Several prediction tasks have labels that a clinical microbiologist would not accept.
**Fix:**
- Drop or relabel the Salmonella aminoglycoside and cephamycin tasks.
- Apply D-test-aware labels for S. aureus clindamycin (use the deposited category, or derive inducible resistance from erm presence with erythromycin R).
- Decompose disagreement by cause: edition change, category removal, D-test or expert rule, EUCAST-I.
- Add an ECOFF-based WT/non-WT analysis, or at least stratify human-clinical versus animal/food isolates.
**New experiment:** Yes (re-labelling and re-analysis).

### R01-7 — MODERATE — Mixed AMRFinderPlus database versions are confounded with time and submitter, and the catalogue version used for the hierarchy differs from the one used to make the calls
**Location:** Section 2.1 ("database releases between December 2025 and August 2026"; hierarchy from 2026-10-29.1); Sections 2.5, 3.2, 3.5 and 3.6.
**Evidence:**
- Five refgene_db_version values are present.
- 2025-12-03.1 covers 9,372 of the Salmonella isolates, and 2026-08-07.1 almost all Campylobacter and most post-2024 isolates. Of about 1,734 isolates submitted from 2025 onward, 1,457 are on 2026-08-07.1, whereas pre-2019 isolates are mostly on 2025-12-03.1.
- Allele naming and point-mutation coverage change between database releases. "Unseen alleles" and the temporal-set results may therefore partly reflect database-version differences rather than biology.
**Fix:**
- Re-run AMRFinderPlus with one pinned database on all assemblies, or at least on the test sets.
- Otherwise, show that results are stable within a single database version and report how many "unseen alleles" are naming changes.
- Pin the AMRFinderPlus version and database version in the Data Availability statement (pattern G2).
**New experiment:** Yes (or a stratified re-analysis).

### R01-8 — MODERATE — Population structure and representativeness are only partially addressed
**Location:** Sections 2.5, 3.2 and 4 (Limitations).
**Evidence:**
- The held-out unit is the submitter group, and groups contributing more than 50% of a species stay in training. The test laboratories are therefore smaller US programmes resembling the training ones, as the authors concede.
- The cluster-disjoint subset uses NCBI SNP clusters. No lineage (ST/cgMLST) hold-out is reported for the main comparisons, and no analysis shows whether predictions track lineage within a resistance genotype (patterns B1/F3).
- Given R01-5, lineage-specific intrinsic alleles are directly available to the models as features.
**Fix:** Add ST-held-out evaluation for E. coli, K. pneumoniae and Salmonella. Report performance stratified by human-clinical versus food/animal source and by country. Run a within-ST analysis of feature attributions.
**New experiment:** Yes.

### R01-9 — MODERATE — Breakpoint-portability scope and terminology
**Location:** Sections 3.4 and 4; Abstract.
**Evidence:**
- Only 11 tasks have a CLSI 2020→2026 change, and all are aminoglycoside or piperacillin–tazobactam revisions.
- Results are "non-inferior/not significant" (Table 3: median differences −0.000 to +0.010, all Holm p > 0.25). The abstract presents these as "matched classifiers retrained for each edition".
- The fixed-classifier comparison is mainly a demonstration that a classifier trained on old labels is wrong after a breakpoint moves, which is true by construction.
- The interesting test is whether the MIC model is accurate *near the new breakpoint*. Section 3.5 shows this is where errors concentrate (56% at S+1).
**Fix:** Report performance restricted to isolates whose category changed between editions (the only isolates where portability matters). Soften the abstract.
**New experiment:** No (re-analysis).

### R01-10 — MINOR
- Section 2.3: an exact reading x maps to (x/2, x]. This is standard, but gradient-strip values (non-doubling, for example 0.38, 0.75) are rounded by `step_of`, and the rounding rule (up to the next doubling dilution, per CLSI) should be stated.
- Section 2.2: trimethoprim–sulfamethoxazole is represented by the trimethoprim component. This is correct for CLSI. EUCAST also expresses it as trimethoprim, but the EUCAST 2026 breakpoint used (0.5/0.5) should be checked against the "Non-meningitis"/"UTI" variants (see R01-2).
- E. coli and Shigella are pooled ("Escherichia coli/Shigella"). Shigella has distinct epidemiology and AST reporting rules, so state how many Shigella isolates there are.
- Cefepime and piperacillin–tazobactam SDD: state how SDD was treated (currently as non-susceptible).
- "ESBL" and "AmpC" are not discussed anywhere, although cephalosporin tasks dominate. A short biological check of the top features against known mechanisms (CTX-M, CMY-2, gyrA S83/D87, parC S80) would strengthen the interpretability claim.
- Gene symbols are not italicised (Frontiers style).

## Patterns from real_reviewer_patterns.md
- A1 (breakpoints and censoring): addressed in design, but undermined by R01-1, R01-2 and R01-6.
- A2 (minority-class recall): VME is reported but non-standard (R01-4).
- A3 (AST heterogeneity): platform and panel are noted, but not modelled or stratified. Sensititre accounts for about 14k isolates; Vitek, Phoenix and MicroScan for the rest.
- A4 (per-class counts): Table 1 gives per-species counts; a per-task S/I/R and censored count table belongs in the main text.
- B1/F3 (lineage): R01-5 and R01-8.
- B2 (leakage): vocabulary fitted on training data; acceptable.
- B3 and C1 (site, external validation): submitter hold-out and temporal set present, but all in a US-dominated pool.
- C2 (calibration): Brier and ECE are reported, but EA is misleading (R01-3).
- C3 (uncertainty): CIs are given for cross-task comparisons but not for per-task VME/ME.
- D1–D3 (baselines): the rule is a straw man (R01-5); there is no ResFinder/PointFinder or PD phenotype benchmark.
- E1–E3 (generalisation): animal and food dominance not addressed (R01-6c); temporal horizon short (2025–2026).
- F1/F2 (mechanism): "interpretable structure" asserted from SHAP on one task (K. pneumoniae levofloxacin), where chromosomal oqxAB/gyrA dominate.
- G1/G2 (reproducibility): code is good; database versions are mixed (R01-7); repository URL is a placeholder.
- H2 (clinical overstatement): R01-4.
- H3 (literature): Kahlmeter and Turnidge (ECOFFs) and VanOeffelen et al. (the PATRIC AST resource) are in the reference list but never discussed.

## Count of MAJOR+MODERATE issues
There are 2 FATAL, 4 MAJOR and 3 MODERATE issues. Each was verified against the code or the results files, as noted above.

## Scores (1–10)
- Novelty: 5 (AFT boosting of MICs plus breakpoint re-thresholding is a modest step beyond Lipworth et al. 2025, Gerada et al. 2026 and Nguyen et al.)
- Rigour: 3
- Statistics: 4
- Reproducibility: 6 (code and frozen data are excellent; database versions are mixed; the repository link is a placeholder)
- Clarity: 6
- Journal fit: 6

**Recommendation: Reject** (resubmission encouraged after correcting the category scheme, the breakpoint selection, the essential-agreement definition, the rule baseline and the clinically invalid tasks; the conclusions may change materially).
