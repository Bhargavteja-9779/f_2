# Candidate research directions (E.2) — Frontiers in Microbiology

Date: 2026-11-29. Search evidence: `literature/search_log.csv` (OpenAlex, PubMed; journal-restricted queries with ISSN 1664-302X).
Constraints: CPU-only (4 cores, 15 GB RAM, no GPU), public legally reusable data, no wet lab.

Scores 1–5 (5 = best): Imp = problem importance; Nov = novelty opportunity after prior-art scan; Data = public data size/quality; Comp = compute feasibility; Leak = how well leakage can be controlled; Fit = Frontiers in Microbiology fit; Inc = risk of being incremental (5 = low risk). Total = unweighted sum (max 35).

| # | Direction | Closest existing work (from search log) | Public data | Imp | Nov | Data | Comp | Leak | Fit | Inc | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | **Breakpoint drift as hidden label noise in public AST data**: re-interpret raw MICs in NCBI BioSample antibiograms under one current breakpoint edition; quantify how many deposited S/I/R calls disagree, how this distorts genotype–phenotype concordance and ML evaluation; propose breakpoint-agnostic (MIC-level) prediction that can be re-thresholded | MIC prediction (Nguyen 2018 JCM 10.1128/jcm.01260-18; Nguyen 2018 Sci Rep 10.1038/s41598-017-18972-w); concordance studies (Frontiers Microbiol 2020 10.3389/fmicb.2020.00549; 2021 10.3389/fmicb.2021.776967); single-country breakpoint-impact audits (ASHE 2025 10.1017/ash.2025.10035). None found that audits public repository labels against breakpoint editions | NCBI BioSample antibiograms (43,544 BioSamples, MIC + testing standard), NCBI Pathogen Detection AMRFinderPlus genotypes | 5 | 4 | 5 | 5 | 4 | 5 | 4 | **32** |
| C2 | Temporal and submitter-level external validation of genotype→phenotype AMR prediction with calibrated abstention | Population-structure confounding (PLoS Biol 2025 10.1371/journal.pbio.3003539); Bioinformatics 2025 open problems 10.1093/bioinformatics/btaf206; mSphere 2026 generalisability 10.1128/msphere.00647-26 | NCBI PD metadata | 5 | 3 | 5 | 5 | 4 | 5 | 3 | 30 |
| C3 | Lineage-blocked evaluation of AMR ML | PLoS Biol 2025 (same question answered) | NCBI PD | 4 | 1 | 5 | 5 | 5 | 5 | 1 | 26 |
| C4 | Cross-cohort generalisation of gut-microbiome disease classifiers | CRC-TrustBench (Front Microbiol 2026); Gut Microbes 2025 best practices 10.1080/19490976.2025.2489074; Front Aging Neurosci 2026 | curatedMetagenomicData | 4 | 1 | 4 | 4 | 3 | 5 | 1 | 22 |
| C5 | Strain-level phage–host interaction prediction benchmark | Brief Bioinf 2025 10.1093/bib/bbaf626; Brief Bioinf 2026 10.1093/bib/bbag085 | published interaction matrices (few) | 4 | 2 | 2 | 4 | 3 | 5 | 2 | 22 |
| C6 | Homology-controlled antimicrobial-peptide prediction benchmark | Brief Bioinf 2022 10.1093/bib/bbac343; GenPept-Curated-2025 | APD3, DRAMP | 3 | 1 | 4 | 4 | 4 | 4 | 1 | 21 |
| C7 | Phylogeny-blocked prediction of bacterial phenotypic traits from genome annotations | Commun Biol 2025 10.1038/s42003-025-...; MICROPHERRET 2024; metaTraits 2025 | BacDive, GTDB | 3 | 2 | 4 | 3 | 4 | 4 | 2 | 22 |
| C8 | Temporal drift of genome-based Salmonella source attribution | eLife 2023 10.7554/elife.84167; Front Microbiol 2021 Bayesian attribution | NCBI PD (isolation source) | 4 | 3 | 4 | 5 | 3 | 5 | 3 | 27 |
| C9 | MALDI-TOF AMR prediction under site/time shift | Weis 2022 Nat Med (DRIAMS); SSRN 2026 four-centre; npj Digit Med 2026 | DRIAMS | 4 | 1 | 4 | 3 | 4 | 5 | 1 | 22 |
| C10 | Plasmid host-range prediction | PlasmidHostFinder 2022; HOTSPOT 2023; mgen 2025 | PLSDB | 3 | 2 | 4 | 3 | 3 | 4 | 2 | 21 |
| C11 | Accuracy of 16S-based functional prediction across habitats | Microbiome 2020 10.1186/s40168-020-00815-y; mgen 2024 10.1099/mgen.0.001203 | paired 16S/shotgun | 3 | 1 | 3 | 4 | 3 | 4 | 1 | 19 |
| C12 | Wastewater metagenomic AMR forecasting | Lancet Microbe 2023 review; mBio 2025 | heterogeneous, sparse | 4 | 3 | 2 | 4 | 2 | 4 | 3 | 22 |
| C13 | Zoonotic-potential prediction from viral genomes | Curr Opin Virol 2023; BMC Genomics 2025 | NCBI Virus | 4 | 2 | 3 | 4 | 3 | 4 | 2 | 22 |
| C14 | Cross-drug phenotype transfer: predicting untested-drug phenotypes from genotype + partial antibiogram | antibiogram imputation sparsely studied; MDR co-resistance literature | NCBI antibiograms | 4 | 3 | 4 | 5 | 3 | 5 | 3 | 27 |
| C15 | Carbapenem resistance without carbapenemase (porin/efflux) in Klebsiella from public genomes | AAC/Microbiol Spectr case series | needs assemblies (heavy download, ~10^4 genomes) | 4 | 3 | 3 | 2 | 3 | 5 | 3 | 23 |
| C16 | Codon-usage growth-rate prediction transfer to novel taxa | gRodon PNAS 2021 | GTDB genomes | 3 | 2 | 3 | 3 | 4 | 3 | 2 | 20 |
| C17 | Benchmark of AMR gene-detection databases against phenotype across species | Brief Bioinf 2024 10.1093/bib/bbae206; ISO workflow Nat Commun 2023; Genome Med 2024 | NCBI PD | 4 | 2 | 5 | 5 | 4 | 5 | 2 | 27 |

## E.2b sibling separation
Siblings readable (public): f_1 → Frontiers in Plant Science, no topic yet; f_3, f_4 → still in journal selection (see `STATE/siblings.md`). No sibling has chosen AMR / microbial genomics. Deterministic fallback rule not needed (siblings readable), but f_2's domain (clinical/food-borne bacterial AMR) differs from f_1's.

## E.3 Kill test (top 3: C1, C2, C14 / C8 tie-break by Nov)

### C1 — breakpoint drift in public AST labels
- Only a combination of known parts? No. The individual facts (breakpoints change; MICs can be re-read) are known, but nobody (search log: 5 targeted queries, OpenAlex + PubMed) has quantified how much of the S/I/R information deposited in public genome repositories is stale or inconsistent, nor how this inflates "discordance" and biases ML benchmarks that use those labels. That is a new empirical finding plus a correction protocol.
- Does a simpler method get the same result? The core finding is a measurement; the simplest possible method (re-thresholding MICs with the current table) is part of the proposed protocol. For the modelling part, a simple rule-based genotype caller is a pre-registered baseline.
- Gap real or constructed? Real: CLSI revised Enterobacterales breakpoints for cephalosporins/carbapenems (2010), fluoroquinolones (2019), piperacillin–tazobactam (2022) and aminoglycosides (2023); public labels span 2000s–2026. Must verify empirically in the data that MIC-bearing records with legacy interpretations exist (first check in E.4/F.3; abandon if the discordance rate is negligible).
- Dataset too small or leaky? 43,544 BioSamples with antibiograms; E. coli 11,130, Salmonella 10,036, K. pneumoniae 2,528. Leakage controllable with BioProject/submitter-grouped and temporal splits; clonal duplicates handled by SNP-cluster grouping.
- Will the effect survive statistics? Label-change rates are proportions over thousands of isolates with bootstrap CIs; ML effects are paired comparisons on identical isolates.
- Generalise beyond one dataset? Multiple species, submitters, countries and years; external check against a second source (BV-BRC AMR phenotype table) to be attempted.
- Research or engineering? Research: it tests a falsifiable hypothesis about the reliability of public phenotype labels and its downstream consequences.
- Depth for a full Original Research article? Yes: audit (RQ1), concordance consequences (RQ2), ML evaluation consequences (RQ3), breakpoint-agnostic MIC model (RQ4), temporal/submitter external validation (RQ5).
- **Verdict: SURVIVES** (conditional on the empirical check that legacy-interpreted MIC records are common).

### C2 — temporal/submitter external validation with abstention
- Largely subsumed by C1's RQ5; alone it risks being judged incremental after PLoS Biol 2025 and mSphere 2026. **Merged into C1 as a secondary aim.**

### C14 — antibiogram imputation
- Simpler method risk: co-resistance tables/logistic regression may match; contribution looks like engineering; clinical value limited because labs test full panels. **Rejected.**

### Decision
Proceed with C1 (+C2 folded in). Target section: Antimicrobials, Resistance and Chemotherapy (measured median 67.5 d, n=58).
