# Review R39: novelty and prior art

Manuscript: "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis" (v7), submitted to Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy).
Reviewer focus: novelty and prior art. I ran a new literature search with the web tools (WebSearch/WebFetch, 2026-12-03). The Zenodo record for Shuaibu (2026) could be fetched. PMC and PubMed could not be reached from this environment (host blocked), so I judged Gerada et al. (2026), Lipworth et al. (2025) and Mikawa (2026) from their abstracts and search snippets only. I read the manuscript, the tables, the Supplementary Material (protocol and amendments) and results/ tables, as the kit README allows. I did not read any prohibited file.

## 1. Summary of claims
1. Audit: 58% of 417,895 linked NCBI MIC records are censored. Re-interpreting deposited calls under 2026 breakpoints changes 2.8% of them (Section 3.1). The paper lists this as a contribution.
2. RQ2a: discarding censored training records lowers bAcc by 0.170 on the locked test and 0.153 on the external set. This is not established after Holm correction (F1/F2, p 0.087/0.125). The paper says the loss comes mostly from category imbalance, not sample size (Section 3.2).
3. RQ2b: an interval-censored likelihood does not change bAcc relative to collapsing censored values (+0.015, F5) and lowers exact EA. Its synthetic gain is confined to readings that straddle the breakpoint, which the paper calls "partly by construction" (Section 3.3).
4. In a simulation not drawn from the fitted model, collapsing understates determinant MIC shifts (bias −2.4 dilutions), while the interval likelihood is nearly unbiased. F7 is the only contrast supported after correction (Section 3.4). It did not reproduce on real exact MICs that were censored synthetically.
5. No learner was shown to differ from an AMRFinderPlus rule (Section 3.5). RQ3, breakpoint portability, was not supported (Section 3.6). Hierarchical features were post hoc and failed their confirmation (Section 3.7).
6. Novelty statement (Introduction, para 3): "What has not been tested is when the censored likelihood helps the quantities that matter in practice ... across species, with the effect of censoring separated from sample size and laboratory, and against a known truth for determinant effects." Discussion: "What this study adds is an estimate of the error when such models are not used on heterogeneous public data."

## 2. Overall assessment
The manuscript is unusually candid. Almost every result is labelled "not established", and the history of the analysis is disclosed. Candour, however, is not a contribution. Taking the novelty claims one at a time:
- Claim 1, the audit, largely repeats Aselstyne et al. (2026, same NCBI source, relabelled under current CLSI, up to 19% label swaps) and Sallam (2025). It also overlaps public genotype–phenotype resources that the paper does not cite (EBI AMR Portal / CABBAGE, Dickens et al. 2025; BV-BRC).
- Claim 2 compares against a straw man. The paper itself says no one would deploy an exact-only model, and no evidence is given that published pipelines discard censored MICs. The direction of the effect is a known consequence of case deletion under censoring (Hammel 2003; Helsel 2005/2006).
- Claim 3 is a null result. Its core design, comparing substitution, discarding, dichotomising and an interval-censored gradient-boosted AFT model with study-level hold-out, was already deposited by Shuaibu (2026) on 5,584 K. pneumoniae genomes. The authors cite it but neither reconcile with it nor re-analyse its public data.
- Claim 4 is the single supported finding. Qualitatively it is the textbook attenuation of least squares under a censored outcome (Greene 1981; Nelson 1981; Helsel 2006). Its magnitude is set by the simulation design: shifts drawn U(0,10) dilutions, which leave 208 of 221 families at least half right-censored. It failed the one test on real MICs (A6 T2). It therefore does not provide "an estimate of the error ... on heterogeneous public data".
- Claim 5 consists of negative or unconfirmed results.

The Supplement shows that amendments A1, A3, A4 and A5 are titled "novelty iteration 1–4". They were triggered by an internal "benchmark gate" that failed on novelty after the registered hypotheses were not supported. The analyses that now carry the title were therefore generated to manufacture novelty, which is the opposite of a confirmatory design. Finally, the Generative AI statement says explicitly that no human has verified the content, and author, funding and repository fields are placeholders. The manuscript cannot be accepted in its current form. On novelty grounds alone I would recommend rejection with encouragement to resubmit a shorter, honestly framed methods note after confirmation on an independent resource, for example the non-NCBI part of CABBAGE.

## 3. Issues

### R39-1 (FATAL; procedural): no accountable human author or verification
- Location: Generative AI Statement; Author Contributions; Funding; Data Availability; Section 2.13.
- Evidence: the Generative AI Statement reads "Until this sentence is completed by the authors, no human verification has taken place." The model name, author roles, funding, [REPOSITORY URL] and [Zenodo DOI] are placeholders. Section 2.13 says the agent "selected the journal and the topic".
- Why it matters: Frontiers' (and COPE/ICMJE) policy requires human authors who take responsibility for the content. An agent cannot be accountable for novelty or originality claims, and the data are not deposited at a citable location (pattern G1).
- Fix: human authors must verify every number, citation and claim and complete the statement. They must also deposit the frozen data, splits and code with a real DOI before resubmission.
- New experiment: no.

### R39-2 (MAJOR): the only supported finding (F7) is a known result whose size the simulation design sets, and the Discussion overstates its novelty
- Location: Abstract; Section 3.4; Discussion para 3 ("What this study adds is an estimate of the error when such models are not used on heterogeneous public data"); Table 8 F7.
- Evidence: F7 = 1.458 dilutions (CI 0.883 to 2.033), Holm p 0.010. The simulation draws shifts uniformly from 0 to 10 dilutions. As a result, 208 of 221 families have at least half of their carriers right-censored (Section 3.4), so a large collapse bias is close to guaranteed by design. On real exact MICs censored synthetically (A6 T2, 22 tasks), the interval likelihood's advantage was not shown (+0.14, CI −0.48 to +0.76), and both estimators understated shifts. Literature not cited:
  - Greene (1981), Econometrica 49:505, on the asymptotic bias of OLS under Tobit censoring, which attenuates slopes towards zero.
  - Nelson (1981), Econometrica 49(5).
  - Helsel (2005, "Insider censoring", Hum Ecol Risk Assess; 2006, "Fabricating data: how substituting values for nondetects can ruin results", Chemosphere), where substituting the limit biases regression coefficients and case deletion is worse.
  - The detection-limit regression literature (e.g. Lubin et al. 2004, EHP).
  - In the MIC field, CRyPTIC (2024, Nat Commun) and Lipworth et al. (2025) already use interval regression for this purpose because of the same concern.
- Why it matters: the paper's headline "supported" result restates a 45-year-old statistical result. Its magnitude reflects a simulation choice, not public data, and the one test on real data failed. The claim that the study provides an estimate of the error on heterogeneous public data is therefore unsupported.
- Fix:
  - Cite the censored-regression and nondetect literature and present F7 as an illustration of a known attenuation in MIC panels, not a new finding.
  - Report the collapse bias as a function of the right-censored share of carriers and the true shift, over a grid of shift distributions that includes realistic ones (e.g. shifts calibrated to exactly measured carriers). Compare this with the analytic attenuation from Greene (1981).
  - Delete "What this study adds is an estimate of the error ..." or restrict it to the simulated setting.
- New experiment: yes (training-data simulation grid; no test access).

### R39-3 (MAJOR): the core RQ2 design substantially duplicates Shuaibu (2026), and the novelty gap is stated more broadly than the evidence supports
- Location: Introduction para 3 (novelty statement); Discussion para 2.
- Evidence: the Zenodo record 10.5281/zenodo.23279195 (Shuaibu, 10 Oct 2026, CC BY 4.0) compares four treatments: bound substitution, discarding, dichotomising, and an interval-censored likelihood including a gradient-boosted AFT learner. Data are 77,382 BV-BRC MICs for 41 drugs and 5,584 K. pneumoniae genomes (76.6% censored), with random, leave-one-study-out and label-permutation validation. Code, fold-level results and audit scripts are public. The manuscript cites the deposit but says its methods are "cited only as described in the deposit record". It does not use the public fold-level results to reconcile findings, and its own tasks include K. pneumoniae. The novelty statement says nothing has tested censoring "with the effect of censoring separated from ... laboratory". Shuaibu's leave-one-study-out design and Batisti Biffignandi et al. (2024, encodings of censored MICs) partly do this.
- Why it matters: what remains novel is the extension across species and the size-matched controls. The Introduction should say this precisely. Without a reconciliation, readers cannot tell whether the two studies agree, especially on the K. pneumoniae tasks.
- Fix:
  - Rewrite the gap statement to what is actually new (multi-species; size, submitter and class matching).
  - Re-analyse the Shuaibu public results, or run the authors' pipeline on the overlapping K. pneumoniae drugs, and report agreement or disagreement (direction of the discard and likelihood effects).
  - Discuss why held-out log-likelihood and bAcc/exact EA can rank the treatments differently. Doing this with data, rather than with the one-line remark in Discussion para 2, is the substantive comparison.
- New experiment: yes (re-analysis of public deposit or K. pneumoniae re-run).

### R39-4 (MAJOR): the "censoring and breakpoint audit" contribution overlaps prior work, and its key number conflicts with that work without discussion
- Location: Introduction para 4 (contribution list); Section 3.1; Figure 2; Introduction para 3 ("Two further problems ...").
- Evidence: Aselstyne et al. (2026, bioRxiv 10.64898/2026.06.28.734076) also use NCBI's AST data, relabel isolates under current CLSI MIC breakpoints, and report "up to 19% label swap" and "up to 56% data increase" per species–antibiotic combination. Sallam (2025, Front Microbiol) describes breakpoint drift as a confounder. The manuscript reports 2.8% overall disagreement (1.9% across the S boundary) and, per pair, 42% (K. pneumoniae–polymyxin B) and 27% (K. pneumoniae–amikacin). These numbers are not reconciled with Aselstyne's 19% maximum. The idea behind RQ3, that an MIC prediction can be re-read under any breakpoint, goes back to Nguyen et al. (2018, 2019), and RQ3 was not supported here.
- Why it matters: the audit is presented as one of the paper's contributions, but it is a re-computation of an analysis already published on the same archive. The apparent conflict (2.8% vs up to 19%; 42% here exceeds Aselstyne's maximum) suggests the two studies use different denominators or definitions. Readers need these explained.
- Fix: present Section 3.1 as descriptive context, not a contribution. Add a short reconciliation table with the same pairs, the denominator (comparable same-standard records), and whether "swap" means any category change or a change across S/R. Cite Nguyen (2018/2019) as the origin of the breakpoint-portability argument.
- New experiment: no (re-computation on frozen data only).

### R39-5 (MAJOR): prior public genotype–phenotype resources are omitted, and with them the feasibility of the independent confirmation the paper says it needs
- Location: Introduction para 1; Section 2.1; Discussion limitations ("every conclusion here needs confirmation on an independent collection"); Supplement, Amendment A5 rationale ("BV-BRC is unreachable from the analysis environment and carries no AMRFinderPlus genotypes").
- Evidence: the EBI AMR Portal (first release 2025-11), built on the CABBAGE antibiogram catalogue (Dickens et al. 2025 preprint; assembly pipeline Hunt et al. 2025), holds about 1.7 M phenotype entries from about 171k isolates with AMRFinderPlus 4.0.23 genotypes (database 2025-07-16.1). It is downloadable as parquet files. BV-BRC (VanOeffelen et al. 2021, cited only for motivation) holds the MICs used by Shuaibu (2026). Neither CABBAGE nor the EBI portal is cited. The Supplement's statement that confirmation was impossible is incorrect for CABBAGE: CABBAGE provides AMRFinderPlus calls, and it has non-NCBI sources that would not overlap the NCBI training data.
- Why it matters: every conclusion is framed as "a hypothesis for confirmation on independent data", and a suitable independent resource exists. Without a confirmation, the paper adds hypotheses but no evidence. Not citing the largest curated genotype–phenotype resource is also a significant gap in the prior art.
- Fix: cite CABBAGE/EBI AMR Portal and BV-BRC. Run a registered confirmation of F1, F5 and the F7 direction on CABBAGE isolates that are not from NCBI BioSample antibiograms, de-duplicated against the frozen set by BioSample and SNP cluster.
- New experiment: yes.

### R39-6 (MAJOR): the analyses that carry the title were added after the registered hypotheses failed, explicitly to raise a novelty score
- Location: Title; Introduction para 4; Section 2.11; Supplement amendments A1, A3, A4 and A5, which are headed "novelty iteration 1" to "novelty iteration 4".
- Evidence: the Supplement says the A3 trigger was "The fresh E.6 rubric scoring of manuscript v2 failed the benchmark gate (interpretability and novelty below the reference set)". A4: "Benchmark gate v4 failed (interpretability and novelty below the reference set)". A5: "Benchmark gate v5 failed on novelty only". Section 2.11 mentions an "internal benchmark" but not that four successive amendments were explicitly novelty iterations. Each amendment was registered before it was run, but the choice of which question to ask next was conditioned on all earlier results, including test-set results. The title and abstract present these exploratory analyses as the study's question.
- Why it matters: this is a garden of forking paths at the level of research questions. The pre-registration is formally kept for each analysis but defeated overall. For a novelty assessment, contributions produced by iterating until a novelty gate is passed cannot be weighed like contributions planned in advance. They should be presented as hypothesis generation only.
- Fix:
  - Retitle and reframe around the registered study and its negative outcome (RQ2b and RQ3 not supported; no learner beats an AMRFinderPlus rule).
  - Move A3–A7 to a clearly separated exploratory section.
  - State in the main text that four amendments were labelled novelty iterations and were triggered by an internal novelty score.
  - Or confirm the key exploratory findings prospectively on independent data (R39-5).
- New experiment: yes, if the authors choose confirmation.

### R39-7 (MODERATE): the headline discard penalty compares against a practice the literature does not show
- Location: Abstract sentence 4; Section 3.2; Discussion para 1 ("an exact-only model, which no one would deploy"); Conclusion; recommendation 1 in Discussion.
- Evidence: the exact-only arm has median locked-test bAcc 0.655 (Table 2), against 0.911 for AFT on all records. The manuscript cites no published genome-to-MIC or genome-to-AST study that discards censored MICs. Nguyen et al. (2018, 2019), Pataki et al. (2020), Batisti Biffignandi et al. (2024), Gerada et al. (2026), Lipworth et al. (2025) and Kulkarni et al. (2026) all keep censored values in some form. The negative effect of deletion under censoring is long known (Hammel 2003, cited; Helsel 2005/2006, not cited). The authors concede that the practically relevant comparator is a classifier trained on all isolates, against which the difference was +0.020 (F4, not established).
- Why it matters: the abstract's largest effect is a contrast against a practice nobody follows. Its practical novelty is close to nil.
- Fix: add a short table of how prior genome-to-MIC studies encoded censored MICs. If discarding is rare, demote F1/F2 to a secondary control and lead with F4 and F3.
- New experiment: no.

### R39-8 (MODERATE): claims about weak exact-MIC prediction are not reconciled with prior literature or with the paper's own results
- Location: Abstract ("On exactly measured MICs no MIC model reliably beat predicting the training mode"); Section 3.3 last paragraph ("Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model"); Discussion recommendation 3.
- Evidence:
  - Within the paper: Section 3.3 reports that models trained on collapsed values beat the constant on the locked test by +0.098 (CI +0.003 to +0.223). Table 2 gives locked-test median exact EA of 0.797 (AFT collapsed) and 0.776 (regression censored-as-exact), against 0.649 for the majority predictor. So "whatever the censoring model" contradicts Section 3.3 and Table 2.
  - Prior literature: Nguyen et al. (2019, Salmonella, XGBoost) report about 95% within ±1 dilution. Lipworth et al. (2025), using interval regression on 2,875 E. coli isolates, report 83.3% exact prediction (medRxiv version). Gerada et al. (2026) report 71.6% within one dilution. None of these figures is discussed. Lipworth's result also cuts against the implication that an interval likelihood inherently costs exact agreement. Here the cost is linked to σ tuned on bAcc (Section 3.3, σ paragraph) and to pooled panels.
- Why it matters: this is a claim of novelty-by-contradiction (genotype-based exact MIC prediction is weak). It needs to be explained against higher published figures, or it misleads.
- Fix: rephrase the Abstract and Section 3.3 to say that the interval-likelihood models (AFT and linear interval regression) did not beat the mode, while collapse models did on the locked test. Discuss Nguyen, Lipworth and Gerada, and give possible reasons: pooled panels, exact records as a selected 22% subset, σ tuning, catalogue-only features.
- New experiment: no.

### R39-9 (MODERATE): no head-to-head with published genome-to-MIC or genome-to-AST methods (pattern D3)
- Location: Section 2.7; Table 5; Discussion para 4.
- Evidence: the comparators are all built by the authors from the same learner family, plus an AMRFinderPlus rule. The rule's drug mapping was the authors' own and was revised after test results (Section 2.11). There is no comparison with a published rule-based caller (ResFinder 4.0 phenotype tables, abritAMR, or AMRFinderPlus's own class/subclass output used directly), nor with a published MIC predictor (Nguyen-style k-mer XGBoost, the Batisti Biffignandi pipeline, Gerada PGSE).
- Why it matters: a reader cannot place the reported bAcc (median about 0.91) or exact EA relative to the state of the art. The claim that "No learner was shown to differ from an AMRFinderPlus rule" rests on a rule that is test-informed and of the authors' own making.
- Fix: add at least one externally defined rule (ResFinder 4.0 phenotype predictions, or abritAMR) and one published MIC learner on a subset of tasks, scored with the same metrics. Restrict to training CV if test access is to be avoided.
- New experiment: yes.

### R39-10 (MODERATE): the statistical background on censored MIC distributions is missing, and key determinant-effect prior art appears only in the Discussion
- Location: Introduction para 3; Discussion para 3.
- Evidence: there is no citation of the censored-mixture and ECOFF-estimation literature: Turnidge, Kahlmeter and Kronvall (2006); Jaspers et al. (2014, CSDA; 2016, Ann Appl Stat) on semiparametric and Bayesian interval-censored MIC densities; ECOFFinder. Kahlmeter and Turnidge (2023) is cited only for breakpoint use. Toussaint et al. (2026, Bayesian GWAS on ordered censored MIC intervals) and CRyPTIC (2022, 2024) use censored likelihoods to estimate determinant effects. They are cited only in the Discussion, after the Introduction has claimed that determinant effects "against a known truth" were untested.
- Why it matters: the Introduction gives the reader a misleading picture of how established censored-MIC modelling is.
- Fix: add these citations to the Introduction and narrow the novelty sentence accordingly.
- New experiment: no.

### R39-11 (MINOR): citations used imprecisely
- Location: Discussion para 4; Introduction para 3.
- Evidence:
  - Kim et al. (2022, Clin Microbiol Rev) is a review but is cited among "benchmarks showing that evaluation choices drive reported accuracy".
  - Hammel et al. (2003), the paper's main prior-art anchor for censored versus standard regression, is a meeting abstract in a Clin Pharmacol Ther supplement.
  - "Consistent with an earlier comparison on the same isolates (Pesesky et al., 2016)" reads as if Pesesky used this study's isolates.
  - Key contextual claims rest on non-peer-reviewed items (Aselstyne 2026, Toussaint 2026, Shuaibu 2026) without saying so in the Discussion.
- Fix: correct the wording and label preprints and abstracts as such where they carry an argument.
- New experiment: no.

### R39-12 (MINOR): the hierarchical representation is still listed as a research question despite prior art and a failed confirmation
- Location: Introduction para 4 ("whether a catalogue-hierarchical representation ... improves prediction (amendment A1)"); Sections 3.7 and 4.
- Evidence: gene-family-level features were already used on NCBI antibiograms (Kim et al. 2020, VAMPr; cited). The hierarchy is the AMRFinderPlus catalogue's own class/subclass structure. The A1 confirmation failed (+0.013, CI −0.055 to +0.059), and the representation was designed using test-set errors.
- Fix: remove it from the list of questions and contributions, or keep it only as a one-sentence negative result.
- New experiment: no.

### R39-13 (MINOR): fit with the journal and section
- Location: whole manuscript.
- Evidence: the contribution is statistical methodology (handling censored outcomes; inference with six clusters). It offers no new microbiological, mechanistic or clinical finding, and clinical acceptance limits were met in only 5 of 53 tasks.
- Why it matters: readers of the Antimicrobials, Resistance and Chemotherapy section will find little they can act on.
- Fix: condense into a short methods note for a genomics or bioinformatics venue (e.g. Microbial Genomics), or add a clearly microbiological contribution.
- New experiment: no.

## 4. Checklist against real_reviewer_patterns.md
- A1 (censoring and breakpoint editions): addressed in depth (Sections 2.3–2.4, 3.1, 3.6). Novelty overlaps Aselstyne 2026 (R39-4).
- A2 (imbalance, minority recall): VME/ME are reported (Table 2), and the 5% minority threshold is stated. Adequate.
- A3 (heterogeneity of the phenotypic reference): platform shares are given, but method is not modelled (Section 2.2); the confounding of external set and method is acknowledged. Partially addressed.
- A4 (per-class counts): Table 1 and Table S2 exist. I did not verify that S/NS counts per drug are in the main text. Partial.
- B1 (lineage): SNP-cluster subsets and a one-per-cluster refit are included; 52% of locked-test isolates share a SNP cluster with training, and SHAP mass falls on lineage markers. Only partially controlled.
- B2 (leakage and duplicates): twins removed in a sensitivity analysis (13%); the independent subset has only 948 isolates. Partial.
- B3 (site confounding): held-out submitters are used, but 66% of test isolates come from institutions that also contributed training isolates. Weak.
- C1 (external validation): an external set exists but is confounded with method and standard; there is no independent resource (R39-5). Weak.
- C2 (metrics beyond accuracy): bAcc, VME, ME, ECE and EA are reported. Adequate.
- C3 (uncertainty): genus-level CIs are given for everything. Adequate, though low-powered.
- C4 (split and CV documentation): documented. Adequate.
- C5 (overfitting): tree models with modest features. Not an issue.
- C6 (multiple testing): Holm over F1–F8, but the many post hoc contrasts outside the family remain. Partial.
- D1 (rule baseline): present, but authored by the authors themselves and test-informed (R39-9).
- D2 (null model): a majority/constant predictor is included. Adequate.
- D3 (published methods): absent (R39-9).
- E1 (representativeness): 78–86% of training isolates are from the USA; acknowledged.
- E2 (sampling bias): acknowledged, not probed.
- E3 (temporal drift): the external set does not isolate drift (acknowledged).
- F1 (interpretability): SHAP shares are reported; lineage and co-resistance markers are flagged.
- F2 (overstated mechanism): the F7 "what this study adds" claim is overstated (R39-2).
- F3 (strain markers): partially (SHAP; count of determinants is a top feature in 45 tasks).
- G1 (data deposition): placeholders only (R39-1).
- G2 (tool and DB versions): the AMRFinderPlus DB catalogue version is pinned, but six genotype DB versions are mixed across splits.
- G3 (environment): versions are listed in Section 2.13.
- H1 (TRIPOD): not explicitly followed; data flow is described.
- H2 (clinical overstatement): restrained. Adequate.
- H3 (literature and novelty): inadequate. The main focus of this review: R39-2, -3, -4, -5, -7, -8, -10.
- H4 (clarity and jargon): the text is dense, amendment-laden and hard to follow (codes such as A1–A7, D1–D15, E1–E9, S1–S8, T1–T2, W3 and F1–F8 appear throughout).
- H5 (figures): the legends of Figures 4–6 say the plotted intervals are superseded by Table 8, so the figures show non-registered inference.

## 5. Scores (1–10)
- Novelty: 3
- Rigour: 5
- Statistics: 6
- Reproducibility: 5
- Clarity: 4
- Journal fit: 4

## 6. Recommendation
Reject. Resubmission of a reframed, shorter methods note is encouraged, after:
1. human verification and data deposition (R39-1);
2. explicit positioning against censored-regression theory, Shuaibu 2026 and Aselstyne 2026 (R39-2 to R39-4);
3. a registered confirmation on an independent public resource such as non-NCBI CABBAGE isolates (R39-5).

Sources consulted (web, 2026-12-03): zenodo.org/records/23279195; sciety.org/articles/activity/10.64898/2026.06.28.734076; www.ebi.ac.uk/amr (about, methods, releases); econometricsociety.org (Greene 1981); usgs.gov (Helsel 2005, 2006); documentserver.uhasselt.be (Jaspers et al. 2014, 2016); nature.com/articles/s44259-026-00217-4 (Gerada 2026, abstract snippet); medrxiv.org 10.1101/2024.05.15.24307162 (Lipworth preprint); sciety.org 10.64898/2026.09.24.754083 (Toussaint).
