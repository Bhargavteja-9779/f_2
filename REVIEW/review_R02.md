# Review R02: Novelty and prior art

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology submission)
**Reviewer focus:** novelty, prior art, and whether cited works are described correctly. I also checked the real-reviewer pattern catalogue (H3, D3, A1, A3, E1/E2).
**Allowed sources used:** `REVIEW/kit/*`, `literature/novelty_map.md`, `literature/matrix.csv`, `manuscript/references/references.md`, and a new literature search of my own (WebSearch, PubMed E-utilities, Crossref) run on 2026-12-01. I did not open `literature/candidates.md`. Scratch files are in /tmp/reviewer_R02/.

## Summary of the claimed contribution
The manuscript claims four advances:
- (a) The first censoring-aware, non-linear genome-to-MIC model, a gradient-boosted XGBoost AFT with an interval-censored likelihood, trained on pooled multi-laboratory public data.
- (b) Evaluation on held-out submitting laboratories and on later submissions.
- (c) Re-interpretation of one MIC model under several breakpoint editions, shown to match edition-specific retrained classifiers.
- (d) An audit of censoring and breakpoint inconsistency in NCBI antibiograms.

After the primary endpoint failed, a fifth element was added: (e) catalogue-hierarchical determinant features. `literature/novelty_map.md` states the verdict as: "censored-likelihood non-linear MIC model + leave-submitter-out + breakpoint-edition portability on pooled public data ... not present in any listed work."

## Overall assessment
The combined package is new in its details, but no single element is clearly new. The manuscript also understates prior work in three places:
1. Treating MICs as interval-censored and fitting AFT/survival models to them is established statistics in veterinary and clinical AMR epidemiology.
2. My search found a public deposit from October 2026 that appears to do exactly claim (a): an interval-censored likelihood with a gradient-boosted AFT learner, for genome-based MIC prediction from pooled public data, with held-out-study validation. The manuscript does not cite or discuss it.
3. Re-reading MICs under different breakpoint editions is standard practice in surveillance, with existing tools. Applying it to predicted MICs is a direct consequence of predicting MICs at all, not a finding.

What remains new is narrow: a multi-species benchmark on NCBI BioSample antibiograms with submitter-held-out splits. That is useful, but the main method result is null (Δ = 0.000 on the primary endpoint). The novelty claim therefore rests on the benchmark and audit, and the manuscript does not present itself that way.

## Literature search (new, independent)
I ran the following searches on 2026-12-01:
- PubMed: "censored minimum inhibitory concentration genome" (3 hits); "interval censored MIC machine learning" (0); "MIC censoring tobit genomic" (0); "accelerated failure time minimum inhibitory concentration" (23 hits, mostly veterinary MIC-trend AFT models); "machine learning MIC prediction NCBI antibiogram" (5); "genome MIC prediction leave-one-laboratory-out" (latest 15 screened).
- Web searches (extended): censored MIC with AFT, interval regression and survival; breakpoint re-interpretation of predicted MICs; bioRxiv 2026 MIC prediction with censoring.
- Crossref bibliographic search for the deposit title.

Relevant hits that the manuscript does not cite:

| # | Work | Relevance |
|---|---|---|
| P1 | Zenodo record 23279195, "Censored MIC values require a censored likelihood: data, code and results", v1, 10 Oct 2026. It supports the study "Treating '>64' as 64: censored MIC values require a censored likelihood, and random splits conceal the cost". | Search snippets say it compares four ways of handling censored MICs in genomic prediction (bound substitution, discarding, dichotomising, interval-censored likelihood) under two model classes, one of them a **gradient-boosted accelerated-failure-time learner**. It uses 77,382 laboratory MICs for 41 antibiotics across 5,584 *K. pneumoniae* genomes from BV-BRC, 76.6% censored, 22 study strata, with **leave-one-study-out validation** and label-permutation tests. This is the same core idea as claim (a) and the same validation logic as claim (b), with pooled public multi-study data, published seven weeks before the manuscript's data freeze. I could not open zenodo.org from the review sandbox (host blocked), so the details above come from search-engine snippets of the record and need checking against the full record. Even so, the authors must find, cite and distinguish this work. |
| P2 | Overview of quantitative methodologies to understand AMR via MIC, *Animals* 2020, doi 10.3390/ani10081405. | Reviews AFT models and censored mixture models on the continuous MIC scale. Shows that "MIC as an interval-censored survival-type outcome with an AFT model" is established. The manuscript cites only Barnwal et al. (the XGBoost implementation), which suggests AFT for MIC is new to the field. It is not. |
| P3 | Hierarchical Bayesian latent class mixture model with censorship for temporal changes in antibiotic resistance (PLoS ONE 2019); multicategory logit model for temporal AMR change (PLoS ONE 2022); "New statistical technique for analyzing MIC-based susceptibility data" (AAC 2012, doi 10.1128/AAC.05777-11). | Censored-likelihood treatment of MICs has existed for more than a decade. |
| P4 | Yu Hu et al., "A data-quality audit of adeIJK calls in public *Acinetobacter baumannii* genome-MIC data", Diagn Microbiol Infect Dis 2027;117:117704 (epub 23 Oct 2026). | Uses **interval-censored genotype-MIC regression** on public genome-MIC data and argues that public genome-MIC records need source and annotation auditing. It overlaps with claim (d) and with the censored-regression framing. |
| P5 | GitHub FerrumSL/breakpoint-drift (R, built on the AMR package). | Re-reads historical MICs under CLSI/EUCAST editions and estimates MIC shifts with an interval-censored model. This is the "breakpoint-edition re-interpretation" machinery, publicly available. |
| P6 | Mikawa, J Microbiol Methods 2026;251:107767 (Nov 2026). | Genome-informed MIC prediction for unseen *E. coli* using **only exact MICs** (51,554 exact of the measured values). A recent example of the "discard censored" practice, and a natural citation for the problem statement. |
| P7 | CRyPTIC Consortium 2024 (PLoS Comput Biol e1012260; Nat Commun 2024). | Genome-to-MIC models for *M. tuberculosis*. CRyPTIC also has a body of interval/censored-regression work on its plate MICs. It is in the reference list but **never cited in the text**. A TB-specific caveat is reasonable, but CRyPTIC is the largest prior quantitative genome-MIC effort and should be discussed. |

From the manuscript's own reference list, the following are listed but not cited in the text: Elseifi et al. 2026 (mSphere, ML-AMR generalisability and reproducibility), Kahlmeter and Turnidge 2023, McDermott et al. 2016, CRyPTIC 2024. `references.md` also lists VanOeffelen et al. 2021 and Weis et al. 2022. Elseifi 2026 and VanOeffelen 2021 (the BV-BRC laboratory-AST genome resource, which is multi-laboratory public genome-AST data) bear directly on claims (b) and (d).

## Claim-by-claim novelty check

| Claim in manuscript | Verdict | Evidence |
|---|---|---|
| "Existing genome-to-MIC models either treat censored values as exact numbers or as additional classes ... or restrict themselves to a single laboratory" (Intro ¶3) | **Not accurate** | P1 fits a censored likelihood with boosted AFT on pooled public multi-study data. Batisti Biffignandi et al. 2024 (see below) do not describe single-laboratory data with constant limits. P4 uses interval-censored genotype-MIC regression on public data. |
| "Interval regression ... has been used ... in one hospital's *E. coli* collection (Lipworth et al., 2025), but not to train flexible predictive models on multi-laboratory data" | **Contradicted by P1 (if confirmed)** | See P1. |
| Use of the XGBoost AFT objective for MIC is new (implied; novelty map: "never applied to MIC data") | **Contradicted** | P1 explicitly uses a gradient-boosted AFT learner on genomic MIC data. |
| "How [breakpoint drift] affect[s] predictive models has not been tested" | **Partly true but overstated** | Aselstyne et al. 2026 (cited) relabel NCBI AST to current CLSI and measure the effect on ML (up to 19% label swaps). That is an empirical test of breakpoint drift on predictive models. The manuscript calls this "relabelling ... changes a noticeable fraction of labels" and does not concede that Aselstyne tested model performance under relabelling. |
| A MIC model re-thresholded under any edition matches retrained classifiers "which a fixed binary classifier cannot do" | **Not a novel finding, and not supported** | Re-thresholding is trivially available to any MIC predictor (Nguyen 2018/2019, Gerada 2026 and others); Gerada 2026 already categorises predicted MICs post hoc with EUCAST 2023 and ECOFFs. Empirically (Table 3), the stale binary classifier was not significantly worse in 2 of 3 scenarios, and the third (p = 0.039) does not survive the preregistered Holm family (see R03). |
| Multi-laboratory evaluation on public NCBI antibiograms (held-out submitter, temporal) | **Partly new** | Nguyen et al. 2019 used the same NARMS/NCBI surveillance data and reported temporal stability ("stable over time despite annual fluctuations"). Aselstyne 2026 used the NCBI AST database with an external clinical set. P1 used leave-one-study-out on pooled BV-BRC. Submitter-group held-out across 8 species is the genuinely new piece. |
| Audit: 58% censored, 2.7% deposited calls inconsistent | **Incremental** | Aselstyne 2026 (relabelling swaps up to 19% of labels), Paidisetty 2026 OSF prereg (edition and catalogue effects on NCBI PD discordance), Sallam 2025 (concept), P4 (data-quality audit of public genome-MIC data). The novelty map itself records "pure audit too close" as a prior-art risk. |
| Catalogue-hierarchical features (allele → family → subclass → class) | **Incremental** | Gene-family and class aggregation of AMRFinderPlus/CARD calls is the default behaviour of rule-based callers (AMRFinderPlus class/subclass output, ResFinder phenotype tables). Using it as ML features has been done widely, e.g. CARD ARO-ontology and drug-class features in RGI-based ML. The manuscript presents it as a finding of its own error analysis without citing any prior hierarchical or ontology-feature AMR ML work. |

## Are cited works described correctly?

1. **Batisti Biffignandi et al. 2024 (Microb Genom).** Described as restricted "to a single laboratory where censoring limits are constant". Their abstract says MICs "are measured semi-quantitatively, with varying resolution, and are typically also left- and right-censored within varying ranges". They also note that S/R interpretation "relies on guidelines which change over time", which is the breakpoint-drift motivation this manuscript claims. **Mischaracterised.** The paper anticipates both the censoring problem and the breakpoint-motivation argument, and it should be credited for both.
2. **Nguyen et al. 2018a (Sci Rep, *K. pneumoniae*) and 2018b (JCM, *Salmonella*).** The JCM paper is a 2019 publication (J Clin Microbiol 57:e01260-18, print Feb 2019), and the reference list gives 2019, but the text cites "2018b". The manuscript attributes the censored-as-exact regression comparator to 2018a and the multiclass comparator to 2018b. The abstracts of both papers describe XGBoost "models that predict MICs" without stating the target framing. The authors must cite the exact methods sections to show that 2018a used regression with ≤x→x, >x→2x and that 2018b used multiclass with censoring signs as separate classes. If both used the same framing, two of the six "current practice" comparators are attributed incorrectly. Nguyen 2019 also already did a temporal stability analysis on public surveillance data. The novelty map omits this, and the manuscript does not mention it when it claims the temporal evaluation as part of its contribution.
3. **Lipworth et al. 2025 (Lancet Microbe).** Described as estimating MIC effects with interval regression. Correct, but incomplete: Lipworth et al. also tested the predictive ability of the interval-regression model (83.3% exact and 95.2% within ±1 dilution, per `literature/matrix.csv`) and adjusted for population structure. "Not used to train predictive models" is therefore inaccurate. Their model was predictive, though linear and single-site. The Discussion's "we extend the idea to non-linear models" is fair.
4. **Gerada et al. 2026 (npj Antimicrob Resist).** Grouped with models that "treat censored values as exact numbers or as additional classes". The abstract does not specify, and `literature/matrix.csv` records censoring as "NR". The manuscript asserts something that its own literature matrix could not verify.
5. **Aselstyne et al. 2026 (bioRxiv).** Cited only for "relabelling ... changes a noticeable fraction of labels". The matrix records that they also compared 5-fold CV against an external clinical set, with phylogeny-aware against random splits, i.e. evaluation design. That overlaps directly with the claimed contribution of "honest held-out evaluation" and should be acknowledged.
6. **Paidisetty 2026.** Cited as "a preregistered analysis of genotype–phenotype discordance". Correct. The reference list labels an OSF Registries entry "[Preprint]", which is inaccurate.
7. **Hu et al. 2024.** "Benchmarks of binary predictors have shown that evaluation choices dominate reported accuracy." This is a loose paraphrase. Hu et al. benchmark six tools across 78 species–drug datasets and report strong species/drug dependence and an effect of evaluation scheme. "Dominate" overstates it.
8. **Ellington et al. 2017** is cited twice for EUCAST's judgement of insufficient evidence. The EUCAST report is now nine years old. The manuscript should acknowledge more recent positions (for example, the 2026 Holt et al. call it already cites) rather than imply the 2017 judgement is current.
9. **Tamma et al. 2022/2023 and Van et al. 2019** are breakpoint-revision commentaries for piperacillin–tazobactam and fluoroquinolones. They are cited correctly as examples of revisions.
10. **Hicks et al. 2019 and Yu et al. 2025** are cited correctly for population-structure inflation. Yu et al. is the central reference for pattern B1, yet the manuscript's only defence against B1 is the SNP-cluster-disjoint subset; it does not use lineage-blocked splits.

## Issues

**R02-1 (MAJOR). Probable direct prior art (P1) not cited, and the central novelty claim is contradicted.**
- Location: Introduction ¶3; Discussion ¶4; `literature/novelty_map.md`.
- Evidence: the Zenodo deposit (10 Oct 2026) "Censored MIC values require a censored likelihood" / "Treating '>64' as 64 ... random splits conceal the cost" covers an interval-censored likelihood versus substitution, discarding and dichotomising, with a gradient-boosted AFT learner, 5,584 *K. pneumoniae* genomes from BV-BRC (77k MICs, 76.6% censored), 22 study strata, and leave-one-study-out validation.
- Why it matters: claim (a) and much of claim (b) are anticipated.
- Fix: obtain and read the full record and any associated preprint; cite it; restate the contribution as multi-species, NCBI-antibiogram, submitter-held-out benchmark plus breakpoint analysis; compare results with it (it reports a cost of substitution that this manuscript does not find on average).
- New experiment: no (a re-analysis on the same species for comparability would strengthen the paper).

**R02-2 (MAJOR). Censored/AFT modelling of MICs is presented as new to the field.**
- Location: Intro ¶3, §2.7, Discussion.
- Evidence: P2 and P3, the 23 PubMed hits for AFT models of MIC, and P4 (interval-censored genotype-MIC regression on public data).
- Fix: add a paragraph on censored-MIC statistics (mixture models, AFT, interval regression, ECOFF estimation) and present the contribution as bringing an established likelihood into a boosted genome predictor, rather than introducing censoring-awareness.
- New experiment: no.

**R02-3 (MAJOR). The breakpoint-portability "advance" is a property, not a finding, and the comparison does not support the headline.**
- Location: Abstract ("which a fixed binary classifier cannot do"), §3.4, Discussion ¶2, Conclusion.
- Evidence: any MIC predictor can be re-thresholded (Gerada 2026 does so post hoc), and P5 provides edition re-reading tooling. Table 3 shows the stale-edition classifier was not significantly worse for CLSI 2020→2026 (p = 0.26) or CLSI→EUCAST (p = 0.18). The single positive scenario (p = 0.039) is the only test in its Holm call; under the preregistered RQ3 family, Holm gives p = 0.12 to 0.19 (verified from `results/statistics.json`).
- Why it matters: the abstract implies binary classifiers fail under edition change, and the data do not show that.
- Fix: rewrite as "re-thresholded MIC predictions were not worse than retrained or stale classifiers; with 11–18 tasks this comparison is underpowered". Remove "which a fixed binary classifier cannot do", or support it by showing that a binary classifier truly cannot be adapted (it can, with a few relabelled examples, threshold shifting on its score, or label-shift correction). Add such adaptive binary baselines.
- New experiment: yes (adaptive binary baselines).

**R02-4 (MAJOR). Batisti Biffignandi 2024 is mischaracterised, and Nguyen 2019's temporal evaluation is ignored.**
- Location: Intro ¶2–3; §2.8.
- Evidence: the Batisti Biffignandi abstract describes MICs censored "within varying ranges" and breakpoint guidelines that "change over time". The Nguyen 2019 abstract reports temporal stability on 15 years of surveillance genomes.
- Fix: correct the descriptions and credit both papers for the motivations the manuscript claims.
- New experiment: no.

**R02-5 (MODERATE). Comparator attributions to Nguyen 2018a versus 2018b are unverified, and the citation year is wrong.**
- Location: §2.8 (iv)/(v); reference list.
- Evidence: the reference list gives JCM as 2019, while the text says 2018b. The abstracts do not state regression versus multiclass framing.
- Fix: quote the methods passages that justify each comparator's form, or relabel them "Nguyen-style" without attribution; fix the year.
- New experiment: no.

**R02-6 (MODERATE). Hierarchical features are claimed without prior-art context.**
- Location: §2.13, §3.6, Abstract.
- Evidence: class/subclass/family outputs are native to AMRFinderPlus; ontology-level features (CARD ARO, drug-class aggregation) are common in AMR ML. No prior work is cited.
- Why it matters: the amendment's "novelty iteration" rests on a representation that is likely standard.
- Fix: cite prior ontology/hierarchy features and present A1 as an engineering improvement that also helps the binary classifier (§3.6 already concedes this), not as a methodological contribution.
- New experiment: no.

**R02-7 (MODERATE). Aselstyne et al. 2026 is undersold.**
- Location: Intro ¶3; Discussion ¶4.
- Evidence: `literature/matrix.csv` records that it tested CV against external sets and phylogeny-aware against random splits on the same NCBI AST source.
- Why it matters: it overlaps with "honest held-out evaluation on NCBI data".
- Fix: state explicitly what Aselstyne did and what this study adds (MIC level, submitter blocking, editions).
- New experiment: no.

**R02-8 (MODERATE). Prior quantitative genome-MIC work (CRyPTIC, BV-BRC/VanOeffelen) and recent generalisability critiques (Elseifi 2026) are in the reference list but not discussed.**
- Location: reference list against text.
- Fix: cite them in context or remove them; Frontiers checks that every reference is cited.
- New experiment: no.

**R02-9 (MINOR). Lipworth 2025 is under-described.**
- It did test prediction (83% exact, 95% ±1 dilution) and adjusted for population structure.
- Fix: correct the sentence "not to train flexible predictive models" to "not non-linear or multi-site".

**R02-10 (MINOR). Overstated paraphrase of Hu et al. 2024 ("evaluation choices dominate reported accuracy").**
- Fix: soften to what they report.

**R02-11 (MINOR). The novelty map claims re-interpretation under "32 breakpoint editions"; the manuscript evaluates 3.**
- Fix: report the multi-edition analysis (all CLSI/EUCAST 2011–2026 available in the AMR package) or drop the claim from any cover letter or highlights.

**R02-12 (MINOR). The Paidisetty OSF registration is labelled "[Preprint]".**
- Fix: label it as a registration.

## Patterns from the real-reviewer catalogue (novelty-relevant)
- **H3 (literature contextualisation):** fails. See R02-1, R02-2, R02-4 and R02-6.
- **D3 (comparison with prior methods):** partly met. Nguyen-style and Lipworth-style comparators are included, but Gerada-style or k-mer models are not, and there is no head-to-head comparison on a published benchmark (Hu et al. 2024 datasets, or the BV-BRC *K. pneumoniae* set of P1).
- **A1 (breakpoint editions):** a strength of the paper; the breakpoint source (AMR package commit) is pinned.
- **A3 (label provenance):** handled descriptively. Method and platform are parsed, but heterogeneity across them is not modelled.
- **E1/E2:** acknowledged in Limitations (FDA/USDA/CDC dominance).

## Scores (1–10)
- Novelty: **3**
- Rigour: **5**
- Statistics: **4** (see R03)
- Reproducibility: **7** (frozen data, logged test access, code)
- Clarity: **6**
- Journal fit: **6** (a fair fit for Frontiers in Microbiology as a benchmark or resource paper)

## Recommendation
**Major revision, bordering on reject.** The method novelty claim cannot stand as written:
- censored-likelihood MIC modelling, and probably boosted-AFT genome-MIC prediction with held-out-study validation, already exist;
- the primary comparison is null;
- breakpoint portability is a property of any MIC model and was not shown to beat stale classifiers.

A rewritten paper could be acceptable if it:
- presents itself as a multi-species, submitter-held-out benchmark and audit of NCBI genome-MIC data, with a careful negative-to-neutral result on censoring;
- engages with P1 to P7.
