# Novelty map (E.5)

| Work | Its contribution | What it does not do (relative to this study) |
|---|---|---|
| Nguyen et al. 2018 JCM (10.1128/JCM.01260-18); Nguyen et al. 2018 Sci Rep (10.1038/s41598-017-18972-w) | XGBoost genome→MIC for NARMS Salmonella / clinical K. pneumoniae | censored MICs treated as exact classes; single programme; no breakpoint-edition analysis |
| Microb Genom 2024 (10.1099/mgen.0.001222) | regression vs classification framing for K. pneumoniae MICs; notes censoring | no censored likelihood; no cross-laboratory protocol |
| npj Antimicrob Resist 2026 (10.1038/s44259-026-00217-4) | segment-based MIC prediction, external validation | single cohort; censoring not modelled |
| Lancet Microbe 2025 (10.1016/j.lanmic.2025.101183) | interval regression of AMRFinder determinants on MIC, one hospital E. coli | linear, single site, single species; no breakpoint portability, no multi-lab panels |
| CRyPTIC (PLoS Comput Biol 2024; Nat Commun 2024) | TB MIC prediction / LMM effects on standardised plate | TB-specific single plate design |
| bioRxiv 2026 (10.64898/2026.06.28.734076) | relabels NCBI AST to current CLSI; k-mer tree models; CV vs external | binary labels; no censoring model; no edition-portability evaluation |
| OSF 2026 prereg (10.17605/osf.io/aeqy9) | planned: edition/catalogue effects on discordance (2 species) | no predictive model; EUCAST only; results not reported |
| Frontiers Microbiol 2025 Opinion (10.3389/fmicb.2025.1674968) | breakpoint drift as confounder (concept) | no data |
| PLoS Biol 2025 (10.1371/journal.pbio.3003539) | population structure confounds AMR ML | binary labels; label heterogeneity not addressed |
| Hu et al. Brief Bioinf 2024 (10.1093/bib/bbae206) | benchmark of 6 AMR predictors, 78 datasets | binary; MIC/censoring not modelled |
| Barnwal et al. 2022 JCGS (10.1080/10618600.2022.2067548) | AFT objective for interval-censored survival in XGBoost | never applied to MIC data |
| **Proposed** | **interval-censored AFT boosting of log2 MIC from AMRFinderPlus determinants trained on pooled multi-laboratory public data, evaluated leave-submitter-out and temporally, with predictions re-interpreted under three breakpoint editions evaluated (CLSI 2020, CLSI 2026, EUCAST 2026)** | — |

Evidence for "no prior censored-likelihood genome→MIC model": OpenAlex/PubMed/arXiv queries on 2026-11-30 ("censored minimum inhibitory concentration prediction genome machine learning", "interval censored MIC regression whole genome sequencing", "accelerated failure time XGBoost interval censored MIC", "MIC censoring left-censored right-censored machine learning antimicrobial", "censored MIC genome prediction") — `literature/search_log.csv`. The closest is the linear interval regression of Lancet Microbe 2025 (single site), which this study includes as a baseline.

Verdict: the specific element (censored-likelihood non-linear MIC model + leave-submitter-out + breakpoint-edition portability on pooled public data) is not present in any listed work. Partial overlaps are credited and used as baselines. Risk: reviewers may see the method as "applying an existing loss"; the contribution must therefore be demonstrated empirically (gain on held-out laboratories and editions) and the descriptive audit must be thorough. Re-check before `topic-frozen` and at every review round.
