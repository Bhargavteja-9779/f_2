# Review R15 — Reviewer 2 (novelty and prior art)

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (review kit v2, Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy).

Scope and access. I read REVIEW/kit/README.md and kept to its rules: I did not open STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, or earlier reviews, responses or issue files. I read the manuscript, the tables, the supplementary PDF (text extraction), experiments/PREREGISTRATION.md, src/bpdrift/hierfeat.py and metrics.py, data/frozen/mic_long_v2.parquet, data/splits/*.csv and results/task_level_v2.csv. I ran one new analysis on committed results and training data only (no test-set evaluation). It is described under R15-2.

Literature search. I ran my own web search (WebSearch worked). Full-text fetches from ncbi.nlm.nih.gov, zenodo.org, cran.rstudio.com and github.io were blocked by the session network, so the following come from search-result snippets plus my own knowledge: Pesesky 2016, Mahfouz 2020, VAMPr, Hammel 2003, the MIC R package, ISO 20776-2 and the FDA AST guidance. I could not open the Shuaibu (2026) Zenodo deposit that motivates the paper.

## 1. Summary of claims

1. Most of the 417,895 linked NCBI genome–MIC records are censored (58%). Under 2026 breakpoints, 2.8% of comparable deposited calls disagree, concentrated where breakpoints were revised (Section 3.1).
2. Discarding censored training records lowers bAcc by 0.187 (Holm p < 0.001). The title calls this the main finding.
3. Fitting an interval-censored XGBoost-AFT likelihood does not improve bAcc over collapsing censored values to exact (+0.019, Holm p = 0.19).
4. The ranking of methods flips with the essential-agreement (EA) definition: interval-aware EA +0.030, exact EA −0.146. The paper presents "report both EA definitions" as a recommendation.
5. Catalogue-hierarchical determinant features (allele → family → subclass → class, plus a rule indicator) improve every learner by 0.027–0.035. This is post hoc, and the registered confirmation was not significant (p = 0.83).
6. No learner beats a corrected AMRFinderPlus class rule on bAcc, and all learners have higher VME rates than the rule.
7. Re-reading one MIC model under a new breakpoint edition is non-inferior to retrained classifiers but no better than stale ones. RQ3 is not supported.
8. The Introduction lists five contributions: a censoring and breakpoint audit; a test of the censored-likelihood claim on categorical and two EA endpoints across species and held-out data; a separation of features, learners and the rule baseline; a portability test; and an error analysis.

## 2. Overall assessment

The analysis is transparent and preregistered, and its own negative results are reported honestly. That is to its credit. Judged on novelty, though, the paper overstates what is new, and the result it puts in the title is close to a straw man.

- **The title finding is old and expected.** That discarding censored MIC records harms estimation was shown for MIC regression more than 20 years ago (Hammel et al., AAC 2003). The paper also cites no genome-to-MIC predictor that actually discards censored records. My own analysis shows the 0.187 loss follows mechanically from losing the minority class: in 20 of 50 matched tasks, the exact-only training set has fewer than 20 isolates of one category.
- **The EA "reporting requirement" already exists.** ISO 20776-2, the FDA AST-system guidance (on-scale/"evaluable" results) and the MIC R package by an author the paper cites (Gerada) already define how off-scale MICs enter essential agreement. The package has a `tolerate_censoring` option (strict / gold_standard / test / both).
- **The hierarchical-feature contribution is not new and is entangled with the rule.** Hierarchical determinant annotations designed for classifier input (MEGARes Type/Class/Mechanism/Group, CARD ARO), gene-family features (VAMPr on NCBI BioSample antibiograms), and gene-family-level rules (Pesesky 2016, in this journal) all predate it. As implemented, the representation carries the rule's own drug-subclass knowledge, so "features beat loss" partly means "adding the rule to the learner helps".
- **The rule-versus-ML benchmark omits the studies that did it first.** Pesesky et al. 2016 (Front. Microbiol.), Mahfouz et al. 2020 (JAC; bAcc, VME and ME of CARD/ResFinder rules on PATRIC/NDARO) and VAMPr (Kim et al. 2020, NCBI antibiograms) are not cited.
- **The motivating claim is weakly sourced.** The paper is framed as a test of a claim from a single non-peer-reviewed Zenodo dataset deposit (Shuaibu 2026; resource type "dataset" in manuscript/references/verification.csv), which no reader can evaluate from the manuscript.

After these are removed, what is genuinely new is narrow: a careful negative result that XGBoost-AFT does not beat collapse-to-limit for categorical calls on NCBI data whose held-out "laboratories" overlap training BioProjects for 64% of isolates. That can be publishable in Frontiers, which reviews mainly for validity, but only after the novelty claims are rewritten, the title is changed and the missing prior art is engaged.

## 3. Issues

### R15-1 — MAJOR — The title and lead finding ("retaining censored MICs matters") is established prior knowledge, tested against a practice the paper does not show is used
- **Location:** Title; Abstract ("Discarding censored records lowered balanced accuracy by 0.187"); Section 3.2 first paragraph ("the most harmful choice in the study"); Discussion paragraph 1; Conclusion; first recommendation in Section 4.
- **Evidence:**
  - Hammel et al. (Antimicrob Agents Chemother 2003, "Comparison of censored regression and standard regression analyses for modeling relationships between antimicrobial susceptibility and patient- and institution-specific variables") already compared censored regression with standard regression that excludes censored MICs or substitutes 2L/2R. Exclusion and substitution gave biased estimates and CI coverage as low as 0%, against ≥91.5% for censored regression.
  - The statistical literature on detection-limit data reached the same conclusion long ago (Tobit and multiple imputation versus deletion).
  - The manuscript cites van de Kassteele 2012, Zhang 2020 and Michael 2020 for censored MIC statistics, but never says that deletion is already known to be harmful.
  - No genome-to-MIC predictor is cited that discards censored records. Nguyen 2018/2019, Batisti Biffignandi 2024 and Gerada 2026 all keep them. "Discarding" therefore appears to be a strawman arm, not an observed practice.
- **Why it matters:** The title elevates a predictable ablation to the main contribution. A reader expecting a new insight about censoring gets a known result and a null result.
- **Fix:**
  - Retitle around what is actually new, e.g. "An interval-censored likelihood does not improve genome-based susceptibility calls on pooled public MIC data".
  - Cite Hammel 2003 and the detection-limit literature.
  - Either document which published genome-to-MIC studies discard censored records, or demote the discard arm to a sanity check.
- **Needs new experiment:** No.

### R15-2 — MAJOR — The 0.187 "discard" effect is explained by class depletion, not by censoring as such
- **Location:** Section 3.2; Table 3 (RQ2 row "censored records dropped": 0.187, CI 0.113–0.245); Table 2 (median bAcc 0.655).
- **Evidence:** My own analysis joined data/frozen/mic_long_v2.parquet, data/splits/isolate_splits.csv, task_selection.csv and results/task_level_v2.csv (locked test, CLSI 2026; 50 of 53 tasks matched by name).
  - Exact records are a median 22% of training records (min 2.9%).
  - The exact-only training set contains a median of only 47.5 isolates of its minority category; it has fewer than 20 in 20 of 50 tasks and fewer than 50 in 26.
  - The bAcc loss correlates with the minority-category exact count (Spearman ρ = −0.68, p = 5e-8) and with the exact fraction (ρ = −0.65).
  - The largest losses are in tasks where the exact-only set is almost one-class:

    | Task | Exact minority-category isolates | bAcc loss |
    |---|---|---|
    | A. baumannii–ciprofloxacin | 4 | 0.53 |
    | E. coli–trimethoprim-sulfamethoxazole | 3 | 0.46 |
    | E. coli–levofloxacin | 4 | 0.45 |
    | Salmonella–ampicillin | 3 | 0.42 |
    | K. pneumoniae–tobramycin | 5 | 0.41 |

- **Why it matters:** The contrast confounds "censoring handling" with "training on a near-one-class, 5–20× smaller sample". The headline magnitude is a property of the panel ranges, not evidence about how censoring should be modelled.
- **Fix:**
  - Add a control trained on a random subsample of all records, matched to the exact-only arm on size and category counts.
  - Add a class-reweighted exact-only arm.
  - Report the per-task minority-category count of the exact-only set.
  - Rephrase the effect as "most of the information about clearly susceptible and clearly resistant isolates is in censored records".
- **Needs new experiment:** Yes. Training-side only; it can be scored on the already-accessed test sets, but must be logged as a new access.

### R15-3 — MAJOR — The EA "reporting requirement" is presented as new, but censored-EA definitions are already codified in standards and in software by a cited author
- **Location:** Abstract ("the essential-agreement definition must be reported"); Section 3.3 final paragraph; Discussion paragraph 2; second recommendation in Section 4; Introduction contribution "two essential-agreement endpoints".
- **Evidence:**
  - ISO 20776-2:2021 and the FDA Class II Special Controls Guidance for AST Systems (2009) distinguish on-scale ("evaluable") results from off-scale results when computing EA. Device evaluations routinely report "evaluable EA" separately from overall EA.
  - The CRAN package MIC (A. Gerada, first author of the cited Gerada et al. 2026) implements `essential_agreement(..., tolerate_censoring = c("strict","gold_standard","test","both"), tolerate_matched_censoring = ...)`. These are exactly the alternatives the manuscript contrasts.
  - The manuscript's "interval-aware EA" (src/bpdrift/metrics.py: agreement if the predicted step lies in [a−1, b+1]) corresponds to a tolerant setting. Its "exact EA" (a == b) is the on-scale/evaluable EA.
  - Neither the standards nor the package is cited.
- **Why it matters:** One of the three take-home recommendations restates existing regulatory practice. The reader also cannot tell how the two EA definitions relate to what device studies and Gerada et al. report.
- **Fix:**
  - Cite ISO 20776-2, the FDA guidance (or CLSI M52) and the MIC package.
  - Map both EA definitions onto them explicitly.
  - Recast the contribution as "the known on-scale/off-scale distinction reverses the ranking of censoring-aware models" — that observation is the new part.
- **Needs new experiment:** No.

### R15-4 — MAJOR — The rule-versus-ML and hierarchical-feature contributions ignore directly overlapping prior work, including a paper in this journal
- **Location:** Introduction paragraph 2 and contribution sentence ("a separation of the effects of features, learners and the corrected rule baseline"); Discussion paragraphs 3–4.
- **Evidence:** The following studies are not cited:
  - **Pesesky et al. 2016** (Front. Microbiol. 7:1887). Head-to-head rules versus ML on WGS of Enterobacteriaceae (89.0% vs 90.3% agreement). It reported that rule errors arise because predictions are "based on gene family, rather than on knowledge of the specific variant", and that ML errors come from rare genes unseen in training. This is the manuscript's representation argument (Section 4, "Many test isolates carry alleles that are rare or absent ... a gene-family ... feature lets every learner borrow strength") stated nine years earlier.
  - **Mahfouz et al. 2020** (JAC 75:3099). Large-scale assessment of CARD/ResFinder marker rules on 2,587 PATRIC/NDARO isolates, reporting balanced accuracy, ME and VME, with the same VME/ME trade-off the manuscript reports for its rule (Section 3.4).
  - **Kim et al. 2020, VAMPr** (PLOS Comput Biol 16:e1007511). ML with gene-family (KEGG orthology) variant features on NCBI BioSample antibiograms, the very data source used here.
  - **MEGARes** (Lakin 2017; Doster 2020; Bonin 2023). An acyclic Type/Class/Mechanism/Group annotation hierarchy designed for "count-based analysis and classifier training".
  - **CARD's ARO ontology**, used for drug-class aggregation in RGI.
  - **Lüftinger et al. 2021** (Front. Cell. Infect. Microbiol.). Optimism of random CV in WGS-AST and genome-distance-aware splits.
  - **Macesic et al. 2020** (mSystems). Rules versus ML for polymyxin resistance in K. pneumoniae.
  - **ResFinder phenotype tables** (Bortolaia 2020, cited only as a caller). They map genes to drug classes at family level.
- In addition, "Kim et al., 2022" (Clin Microbiol Rev review) is cited in Discussion paragraph 4 as a "benchmark in which simple catalogue-based calls perform well". It is a review, not a benchmark.
- **Why it matters:** Without these, the reader cannot judge what the paper adds. Given Pesesky 2016 and Mahfouz 2020, "ML does not beat a curated rule; rule has lower VME, higher ME" is a replication. Given MEGARes, ARO and VAMPr, hierarchical features are a known design choice.
- **Fix:**
  - Add a related-work paragraph positioning the rule benchmark and the representation against these papers.
  - Rewrite the contribution sentence to claim only what is new: scale, NCBI held-out submitters, and the hierarchical × censoring-loss factorial.
  - Correct the Kim 2022 attribution.
- **Needs new experiment:** No.

### R15-5 — MAJOR — The "hierarchical representation" embeds the rule, so "features matter more than the loss" partly means "adding the rule helps"; the representation was designed after the first test-set error analysis and failed its confirmation
- **Location:** Section 2.6; Section 3.5; Abstract ("improved every learner ... more than any choice of loss"); Discussion paragraph 3; third recommendation; Supplementary Methods amendment A1, which is titled "novelty iteration 1"; src/bpdrift/hierfeat.py.
- **Evidence:**
  - hier_matrix() adds `S:<subclass>` and `C:<class>` features for every determinant plus `R:rule_hit`, computed with the rule's own token_subclass logic.
  - The S: features whose subclass matches DRUG_KEYS are the rule's decision variable decomposed. Removing only `R:rule_hit` (+0.001, Section 3.5) therefore does not test whether the gain comes from re-encoding the rule.
  - A1 was "chosen on training-set cross-validation after the error analysis of the first run" (Section 2.11). That error analysis was run on the locked test (Section 2.12, Figure 6A–B), so test-set errors informed the design.
  - The registered confirmation was +0.013 (CI −0.055 to +0.059; Holm p = 0.83).
  - All four PH1 species-cluster CIs on the locked test include zero (Table S8: e.g. AFT −0.003 to +0.047).
  - On the locked test, hierarchical AFT versus the rule is +0.012 (Holm p = 0.56).
  - "More than any choice of loss" is false as written: the discard arm moved bAcc by 0.187.
- **Why it matters:** A recommendation ("catalogue-aware features matter more than the censoring model") rests on a post hoc, test-informed, unconfirmed effect whose mechanism may simply be learner + rule. Learner + rule hybrids are not new (see R15-4).
- **Fix:**
  - Add an ablation with family-level features only (no S:/C:/R: features), and one with S:/C: features only. This shows whether the gain is "borrowing strength across alleles" (the Discussion's explanation) or "importing the rule's drug map".
  - Remove "more than any choice of loss" from the Abstract.
  - Demote the third recommendation to a hypothesis.
  - State in the Abstract that the confirmation failed: "was not significant" is there, but not that the CIs include zero.
- **Needs new experiment:** Yes. Two ablations; training-side, with a logged test access.

### R15-6 — MODERATE — The central research gap rests on a non-peer-reviewed dataset deposit, and the "not tested" gap claim is overstated
- **Location:** Abstract sentences 2–3; Introduction paragraph 3 ("A recent deposit argues ... Whether that advantage carries over ... has not been tested"); Discussion paragraph 2.
- **Evidence:**
  - Shuaibu (2026), DOI 10.5281/zenodo.23279195, is listed in manuscript/references/verification.csv as Zenodo resource type "dataset". It is the only source for "Interval-censored likelihoods have been proposed as the correct way to learn from such data".
  - No peer-reviewed paper is cited that proposes censored likelihoods for genome-to-MIC prediction. My searches found none, apart from hackathon and Vivli-challenge material ("MICSA: MICs through the lens of Survival Analysis", 2025, Chindelevitch group; descriptive survival analysis of MIC distributions, not genome prediction).
  - Lipworth et al. 2025 (cited) already compared genotype-based interval regression with ML for E. coli MICs and judged it "comparable or better".
  - I could not open the Zenodo record (network blocked). Its claims, data and authorship relative to this manuscript cannot be verified from the kit.
- **Why it matters:**
  - If the AFT-for-genome-MIC idea has no peer-reviewed proponent, the paper's framing ("test of the censored-likelihood claim") rebuts a position the field has not taken.
  - If the deposit is related to the present authors, that must be disclosed.
  - In either case, the novelty is "first application and evaluation of XGBoost-AFT to genome-to-MIC prediction". That claim is stated nowhere, and it is the paper's real methodological novelty.
- **Fix:**
  - State plainly whether any peer-reviewed genome-to-MIC study used a censored likelihood, and if none, claim that.
  - Cite Hammel 2003 and Lipworth 2025 as the actual prior evidence.
  - Describe what the deposit reports and its relationship to the authors.
  - Remove "proposed as the correct way" unless a peer-reviewed source supports it.
- **Needs new experiment:** No.

### R15-7 — MODERATE — The paper speculates that the interval-aware EA gain is a metric artefact although stored predictions could test this directly
- **Location:** Section 3.3 paragraph 2 ("consistent with one explanation, which we did not test directly"); Discussion paragraph 2 ("it reflects where the model places predictions relative to censoring limits rather than better MIC estimates").
- **Evidence:** The Discussion states the mechanism as fact, while the Results say it was not tested. The test needs no new test access, because per-record predictions are stored (results/error_records_aft*_v2.csv.gz). Three quantities would settle it:
  - the share of AFT predictions beyond the training panel limits;
  - the predicted-minus-observed step for exact records, AFT versus regression;
  - EA after clipping predictions to the panel range.
- **Why it matters:** The EA-reversal finding is the most interesting genuinely new observation in the paper (see R15-3). Leaving its mechanism untested undercuts the one contribution that survives the prior-art check.
- **Fix:** Compute these from stored predictions, report them, and align the Discussion wording with what was shown.
- **Needs new experiment:** No (analysis of stored predictions only).

### R15-8 — MODERATE — "Held-out laboratories" is claimed as a distinguishing feature, but the locked test is not laboratory-independent, and prior work has already shown such splits matter
- **Location:** Introduction paragraph 3 ("across laboratories that were not seen in training, has not been tested"); Abstract ("testing on held-out submitters"); Section 2.5; Section 4 limitations ("64% of locked-test isolates share a BioProject ... 52% share a SNP cluster").
- **Evidence:**
  - 64% BioProject overlap and 52% SNP-cluster overlap for the locked test (Section 4).
  - The only largely independent set is the external one (1.8% BioProject overlap). On it, the primary RQ2 contrast is +0.007 (p = 0.64), and hierarchical-versus-rule reverses sign relative to the locked test (+0.036 versus +0.012).
  - Hicks 2019, Lüftinger 2021, Yu 2025 and Elseifi 2026 already showed the effect of structure-aware splits, so this design element is not itself new.
- **Why it matters:** The novelty claim "across laboratories not seen in training" is effectively supported by one set, defined by submission date, which also mixes AMRFinderPlus versions.
- **Fix:**
  - Rephrase the gap as "on later NCBI submissions with little BioProject overlap", and make the external set co-primary in the Abstract.
  - Drop "multi-laboratory" from the title or qualify it.
- **Needs new experiment:** No.

### R15-9 — MODERATE — The breakpoint audit and portability contributions add little beyond prior work and are not positioned against it
- **Location:** Section 3.1 (2.8% disagreement); Section 3.6; Introduction contributions 1 and 4; Discussion paragraph 4.
- **Evidence:**
  - Breakpoint-drift relabelling is already documented in Sallam 2025 (cited) and in the cited Aselstyne 2026 preprint. The audit "cannot separate breakpoint drift from laboratory or deposition error" (Section 3.1).
  - The "one MIC model, any breakpoint" argument is the explicit motivation of Nguyen 2018 ("in silico MIC panel") and VanOeffelen 2021.
  - RQ3 was not supported (Table 5: Holm p = 0.29, 0.10, 0.87). On the external set the stale classifier is identical (0.000, p = 1.000).
  - Two of five claimed contributions are therefore replication or null results, and the manuscript does not say what they add beyond the cited works.
- **Fix:**
  - State what the audit adds relative to Sallam 2025 and Aselstyne 2026 (e.g., the NCBI-wide scale and the per-pair figures), or move it to the Supplement.
  - Present RQ3 as a negative finding against the Nguyen 2018 motivation, explicitly.
- **Needs new experiment:** No.

### R15-10 — MODERATE — Prior genome-to-MIC work is characterised in one sentence without saying how each study handled censoring
- **Location:** Introduction paragraph 3 ("Predictive genome-to-MIC models have mostly treated MICs as numbers or classes without a censored likelihood (Nguyen et al., 2018, 2019; Gerada et al., 2026)").
- **Evidence:**
  - Batisti Biffignandi et al. 2024 explicitly discuss left/right censoring and recommend regression versus classification according to the number of observed concentration levels. That is a direct precedent for the regression-versus-multiclass comparison here, but it is cited only for "single-laboratory studies avoid the problem".
  - Pataki et al. 2020 (Sci Rep; E. coli ciprofloxacin MIC) and the CRyPTIC MIC work are not described with respect to censoring.
  - Without a table of how prior studies encoded "≤x" and ">x", the reader cannot judge whether the collapse comparator matches common practice. It codes ">x" as 2x, which v1 coded as 4x (A2).
- **Fix:** Add a short table or paragraph listing, for 5–8 key genome-to-MIC studies, the censored-value encoding, EA definition and data source. Use it to justify the comparators.
- **Needs new experiment:** No.

### R15-11 — MINOR — Placeholders in the back matter: data deposition and AI-use verification are incomplete
- **Location:** Data Availability ("[REPOSITORY URL] ... [Zenodo DOI]"); Generative AI Statement ("[AUTHORS: insert exact model name and version]", "[AUTHORS: before submission, state ...]"); Author Contributions; Funding.
- **Evidence:** These are literal placeholders in manuscript.md, lines 125–140.
- **Why it matters:** Pattern G1 (data deposition) cannot be satisfied with a placeholder. Frontiers requires a verifiable statement on AI use and author responsibility.
- **Fix:** Deposit the data, insert the DOI and complete the statements.
- **Needs new experiment:** No.

### R15-12 — MINOR — The overlap between the A1 confirmation set and the main locked test is not quantified in the manuscript
- **Location:** Section 2.11 ("its locked-test isolates overlap").
- **Evidence:** The PREREGISTRATION amendment A2 states that "67% of its test isolates are in the main locked test". The manuscript gives no number.
- **Fix:** Report the 67% in Section 2.11 and Section 3.5.
- **Needs new experiment:** No.

## 4. Checklist against real_reviewer_patterns.md

| Pattern | Status | Comment |
|---|---|---|
| A1 Censoring and breakpoint edition | Addressed | Editions are explicit (CLSI 2020/2026, EUCAST 2026, AMR package commit), and censoring is central. The prior-art gaps are R15-1, R15-3 and R15-6. |
| A2 Class imbalance / minority recall | Partly addressed | bAcc, VME and ME are reported. Class depletion invalidates the size of the discard contrast (R15-2). |
| A3 Pooled-lab phenotype heterogeneity | Partly addressed | Acknowledged as not modelled (Section 4). The submitter spread is large (median range 0.11, max 0.52). |
| A4 Per-class sample sizes | Partly addressed | Table 1 gives counts per species, not per task and class. Per-task counts are in the supplement only. |
| B1 Lineage confounding | Partly addressed | Cluster-disjoint subset reported. 52% SNP-cluster overlap in the locked test (R15-8). SHAP shows non-mechanistic features in 17/53 tasks. |
| B2 Leakage / duplicates | Partly addressed | Train-only vocabularies; duplicate conflicts removed. BioProject overlap of 64% remains. |
| B3 Site confounding | Addressed | Held-out submitters plus per-submitter spread. Independence is limited (R15-8). |
| C1 External validation | Partly addressed | The external set exists, but it is defined by submission date and mixes AMRFinderPlus versions (R15-8). |
| C2 Metrics beyond accuracy | Addressed | bAcc, VME, ME, ECE and two EA definitions. |
| C3 Uncertainty | Addressed | Species-cluster bootstrap CIs and leave-one-species-out p. |
| C4 Split / CV / tuning documented | Addressed | Section 2.8 and Table S1. |
| C5 p ≫ n overfitting | Partly addressed | min_count = 5. The exact-only arm has very few minority examples (R15-2). |
| C6 Multiple testing | Addressed | Holm within families. |
| D1 Rule baseline | Addressed | Corrected rule included, but the prior rule-versus-ML literature is not cited (R15-4). |
| D2 Null model | Addressed | Majority predictor, although its margin is not prominent. |
| D3 Comparison to prior methods / benchmarks | Not addressed | No comparison with Pesesky 2016, Mahfouz 2020 or VAMPr, nor with published per-task numbers from Nguyen or Gerada (R15-4, R15-10). |
| E1 Representativeness | Partly addressed | Acknowledged as dominated by a few programmes. |
| E2 Sampling bias | Partly addressed | Acknowledged; not probed. |
| E3 Temporal drift | Partly addressed | The external set is not a clean temporal split (acknowledged). |
| F1 Feature interpretability | Partly addressed | SHAP share on drug-relevant determinants. The planned comparison with published effects was not done. |
| F2 Overstated mechanism | Not addressed | The EA mechanism is stated as fact in the Discussion although it was untested (R15-7). The "features matter more" claim is post hoc (R15-5). |
| F3 Strain markers versus resistance | Partly addressed | 17/53 tasks have less than half their SHAP mass on relevant determinants. Not followed up. |
| G1 Data deposited | Not addressed | Placeholders only (R15-11). |
| G2 Tool and DB versions | Addressed | AMRFinderPlus DB 2026-10-29.1 and AMR package commit given, although per-isolate AMRFinderPlus versions vary. |
| G3 Environment | Addressed | Versions listed; requirements.txt present. |
| H1 TRIPOD-style reporting | Partly addressed | No TRIPOD (or TRIPOD-AI) checklist supplied. |
| H2 Clinical overclaim | Addressed | "Retrospective, in silico". Only 5–8 of 53 tasks meet the acceptance limits. |
| H3 Literature context / novelty | Not addressed | Core failure of this manuscript (R15-1, R15-3, R15-4, R15-6, R15-9, R15-10). |
| H4 Jargon | Mostly addressed | Defined, but dense. "Exactified", "censored-as-exact" and "interval-aware" need a glossary. |
| H5 Figure quality | Not assessed in depth | Legends are self-contained. |

## 5. Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 5 |
| Statistics | 6 |
| Reproducibility | 6 |
| Clarity | 6 |
| Journal fit | 6 |

## 6. Recommendation

**Major revision.** On novelty alone, the manuscript as written would merit rejection. The title result is known and mechanically expected (R15-1, R15-2); the EA recommendation restates existing standards (R15-3); and the rule-versus-ML and hierarchical-feature contributions omit directly overlapping work, including a paper in this journal (R15-4, R15-5).

I recommend major revision rather than rejection for two reasons. Frontiers assesses mainly soundness, and the core negative result is a legitimate, carefully preregistered contribution: XGBoost-AFT does not beat collapse-to-limit on categorical calls, and the EA ranking reverses on on-scale MICs. A resubmission must:
- retitle and reframe the paper around that result;
- engage the prior art listed above;
- add the class-matched discard control and the hierarchical-feature ablations;
- test the EA mechanism from stored predictions.

Issue counts: FATAL 0, MAJOR 5, MODERATE 5, MINOR 2.
