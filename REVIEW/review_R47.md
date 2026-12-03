# Review R47: novelty and prior art (manuscript v9)

Reviewer focus: novelty, prior art and literature positioning. Materials read: REVIEW/kit/manuscript.md, REVIEW/kit/supplementary.md (by search), REVIEW/real_reviewer_patterns.md, and src/bpdrift/rules.py to check how the comparator rule is coded. I did not read the excluded folders or files. I ran a fresh literature search (web search, Crossref REST API, DOI handle resolution). zenodo.org, medrxiv.org, pmc.ncbi.nlm.nih.gov and frontiersin.org could not be reached from this environment. For those sources I used Crossref abstracts and search-engine summaries, and I say so where it matters.

## Summary of the manuscript's novelty claims

Introduction, last paragraph, and Section 1 ("What has not been tested is ..."). The paper claims four contributions:
- C1: a censoring and breakpoint audit of public genome–MIC data.
- C2: controlled training-set experiments on the cost of discarding censored records and on when the censored likelihood changes susceptibility calls.
- C3: simulations of the attenuation caused by substituting a limit for a censored value. The paper itself says this is a known property.
- C4: a multi-laboratory comparison of censoring treatments, learners and a catalogue rule, with genus-level inference.

The secondary themes are breakpoint portability (one MIC model for every edition) and catalogue-hierarchical features.

After the search, every one of these claims has close prior art. The manuscript does not cite some of it, and it cites other parts too narrowly to show the overlap. What is left that is new is a multi-species replication on NCBI data whose real-data contrasts are all "not established". That is too thin for a primary research article.

## Closest prior work found

1. **Shuaibu (2026), Zenodo deposit "Censored MIC values require a censored likelihood: data, code and results", doi:10.5281/zenodo.23279195.** The DOI handle was registered on 2026-10-10. That is before this study began (29 November 2026, Generative AI statement). From the deposit's description as indexed by search engines:
   - It uses 77,382 MIC readings for 41 antibiotics across 5,584 *K. pneumoniae* genomes and 22 study strata from BV-BRC, of which 76.6% are censored.
   - It compares substitution of the bound, discarding censored rows, dichotomising, and an interval-censored likelihood, including a gradient-boosted AFT learner, under two model classes.
   - The indexed title of the accompanying study is "Treating '>64' as 64: censored MIC values require a censored likelihood, and random splits conceal the cost". This suggests it also deals with split design (held-out strata).

   This is the same central comparison as the present paper: discard versus collapse versus interval-censored AFT, with XGBoost AFT, on public genome–MIC archives. The manuscript cites it (Introduction, Discussion), but only as a deposit "scoring models by held-out interval log-likelihood". It does not mention that it uses BV-BRC, covers many antibiotics and strata, or appears to address split design. The core design of the present paper is therefore not new. Its additions are more species and categorical metrics.

2. **Hu et al. (2024), Briefings in Bioinformatics 25:bbae206, doi:10.1093/bib/bbae206.** It benchmarked ML methods against the rule-based ResFinder on 78 species–antibiotic datasets with random, phylogeny-aware and homology-aware splits. Its abstract concludes: "Whereas ML methods generally excelled for closely related strains, ResFinder excelled for handling divergent genomes."

   This is in substance the manuscript's third practical "hypothesis": learners match a catalogue rule only on isolates related to training (Section 3.5, Discussion, Conclusion). The manuscript cites Hu et al. only for "evaluation choices drive reported accuracy". It does not say that its central rule-versus-learner finding repeats Hu et al. in the same direction.

3. **Lipworth et al. (2025), The Lancet Microbe 6:101183, doi:10.1016/j.lanmic.2025.101183** (preprint doi:10.1101/2024.05.15.24307162). From the preprint abstract on Crossref:
   - It applies multivariable interval regression of MIC on AMRFinder genes and mutations, adjusted for population structure.
   - It reports quantified determinant MIC shifts.
   - It predicts MIC and binary phenotype, with 83.3% of MICs exact and 95.2% within ±1 dilution.
   - It concludes that performance is "comparable to or better than approaches utilising machine learning models".

   The manuscript cites Lipworth for the linear interval comparator and for determinant effects. It does not reconcile its own conclusion that "exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model" with Lipworth's high reported accuracy using the same kind of features. The difference probably comes from how censored readings are scored, but the manuscript does not discuss it. The determinant-shift analysis (Section 3.4, real data) is close to Lipworth's main contribution and to CRyPTIC (2022, 2024).

4. **Toussaint et al. (2026), bioRxiv, doi:10.64898/2026.09.24.754083.** It models MICs as censored ordered intervals (Bayesian ordered logistic GWAS) and reports better balanced accuracy for MIC-category prediction than proportional-effects models. This is direct prior evidence that censored-interval representations can improve categorical prediction. The manuscript cites it only in the Discussion, as a determinant-effect method, and not in the Introduction's gap statement.

5. **Aselstyne et al. (2026), bioRxiv, doi:10.64898/2026.06.28.734076.** It relabelled isolates from the NCBI AST database under current CLSI breakpoints ("up to a 19% label swap and 56% data enlargement per species–antibiotic combination") and compared random with phylogeny-aware splits against an unseen clinical dataset. This covers the breakpoint-harmonisation part of C1 on the same data source.

6. **Dickens et al. (2025), CABBAGE, bioRxiv, doi:10.1101/2025.11.12.688105** (EMBL-EBI AMR portal, https://www.ebi.ac.uk/amr). It is a curated, unified genome–phenotype database of more than 170,000 isolates and about 1.7 million genome–phenotype pairs. It merges PATRIC/BV-BRC, NCBI antibiograms, NARMS, CDC, Pathogenwatch and literature data, and it carries AMRFinderPlus genotypes. It is not cited. It is the obvious larger and more harmonised resource, and it is the natural point of comparison for any "audit of public genome–MIC data".

7. **AMRrules / AMRgen (ESGEM-AMR working group of ESCMID).** These are curated, organism-specific interpretive rules that turn AMRFinderPlus output into S/I/R and wildtype/non-wildtype calls, including handling of intrinsic chromosomal genes (https://github.com/interpretamr/AMRrules ; https://github.com/interpretamr/amrgen ; https://amrverse.github.io/ESGEM-AMR). They are not cited. The manuscript's comparator is "our own mapping of catalogue subclasses to drugs". It was revised after the test results had been seen, and it hard-codes an intrinsic-gene list (src/bpdrift/rules.py, `INTRINSIC_FAMILIES`), which reimplements by hand what AMRrules provides.

8. **Breakpoint portability:** Nguyen et al. (2018), doi:10.1038/s41598-017-18972-w (cited), and Yang, Su and Wu (2023), Frontiers in Genetics 14:1054032, doi:10.3389/fgene.2023.1054032 (not cited). Both state that MIC prediction avoids classifiers going out of date when breakpoints are revised. The RQ3 portability motivation is therefore an established argument. Here it was tested and not supported.

9. **Batisti Biffignandi et al. (2024), Microbial Genomics 10, doi:10.1099/mgen.0.001222** (cited). It already compared censored and uncensored, categorical and numerical MIC encodings for ML prediction and recommended regression when there are enough concentration levels.

10. **Kulkarni et al. (2026), Nature Communications 17:5667, doi:10.1038/s41467-026-72225-x** (cited). I could not confirm from the indexed abstract that its loss is censoring-aware, as the manuscript says. The authors should check this description against the Methods of that paper.

## Findings

### R47-1 (MAJOR) The central design is anticipated by Shuaibu (2026), and the manuscript understates the overlap
The Introduction presents the gap as "when the censored likelihood helps ... across species". The closest prior work already compares the same four treatments, including XGBoost AFT,