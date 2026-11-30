#!/usr/bin/env python3
"""Build literature/matrix.csv from verified metadata (pool.json / meta_cache.json) + hand annotations from abstracts.
NR = not reported in the abstract (full text to be checked before citing specifics)."""
import json, csv
pool={w["doi"]:w for w in json.load(open("literature/pool.json"))}
pool.update(json.load(open("literature/meta_cache.json")))
# doi: (problem, dataset, size, method, protocol, baselines, metrics, headline, ablation, robustness, external, stats, code, limitations, gap)
A={
"10.1128/JCM.01260-18":("genome->MIC prediction","NARMS nontyphoidal Salmonella","5278 genomes","XGBoost on k-mers","CV","NR","MIC accuracy ±1 dilution","~95% within ±1 dilution (abstract)","n","n","n","NR","y","censored MICs treated as exact classes","no handling of censoring; single programme panel"),
"10.1038/s41598-017-18972-w":("genome->MIC prediction","clinical K. pneumoniae","1668 genomes, 20 drugs","XGBoost on k-mers","CV","NR","accuracy ±1 dilution","92% within ±1 dilution","n","n","n","NR","y","censored values as exact; one source","censoring and cross-lab portability not addressed"),
"10.1099/mgen.0.001222":("how to frame MIC prediction","K. pneumoniae + simulated traits","4367 genomes","Elastic net, RF, LMM","CV; regression vs classification","between framings","accuracy","choose regression vs classification by no. of levels","y","n","n","NR","NR","notes left/right censoring but no censored likelihood","censored likelihood not used"),
"10.1038/s44259-026-00217-4":("genome->MIC prediction","clinical E. coli","762 strains + external","progressive genome-segment model","CV + external","annotated determinants, k-mers","EA (±1 dilution), F1","71.6% within ±1 dilution; external F1 0.85","n","n","y","NR","NR","small; censoring NR","single cohort; censoring"),
"10.1016/j.lanmic.2025.101183":("MIC effect of AMR determinants","Oxfordshire E. coli (UTI/BSI)","2875 isolates, 24,858 MICs","multivariable interval regression on AMRFinder determinants","LOO CV","none (descriptive)","exact/±1 dilution agreement","83.3% exact, 95.2% ±1 dilution","n","n","n","95% CI, population-structure adjustment","NR","single centre, single species","multi-site heterogeneous panels; non-linear models"),
"10.1371/journal.pcbi.1012260":("genome->MIC TB","CRyPTIC M. tuberculosis","10,859 isolates, 13 drugs","ML on unassembled reads","train/val/test + external binary set","mutation catalogue","EA, sensitivity, specificity","EA >92% first-line","n","n","y","NR","y","TB-specific plate","not for other species"),
"10.1038/s41467-023-44325-5":("genotype->MIC effects TB","CRyPTIC","15,211 isolates, 23 countries","linear mixed model","descriptive","NR","effect sizes","492 MIC-elevating variants","n","n","n","LMM","y","TB only","—"),
"10.1371/journal.pbio.3003539":("population-structure confounding of AMR ML","public genomes, 4 species","24,000+ genomes","ML with structured splits","lineage-aware evaluation","random splits","AUC, etc.","sampling structure inflates performance","n","y","n","NR","NR","binary labels","label heterogeneity not studied"),
"10.64898/2026.06.28.734076":("ML pipeline factors for AMR","NCBI AST database","9 species–drug combos","tree models on k-mers; relabel by current CLSI","5-fold CV vs clinical external set","phylogeny-aware vs random splits","F1","relabelling swaps up to 19% labels; random CV close to external","y","n","y","NR","y","binary; preprint","censoring and MIC-level prediction not modelled"),
"10.17605/osf.io/aeqy9":("catalogue version vs breakpoint edition effects on discordance","NCBI PD E. coli, K. pneumoniae","NR","preregistered secondary analysis","EUCAST editions","—","VME, ME","results not yet reported","n","n","n","prereg","y","2 species, EUCAST only, no prediction models","no MIC-level prediction"),
"10.3389/fmicb.2025.1674968":("breakpoint drift as surveillance confounder","—","—","opinion","—","—","—","conceptual argument","n","n","n","—","—","no data","empirical quantification missing"),
"10.7759/cureus.104338":("impact of outdated CLSI breakpoints","single-lab disk diffusion","9279 isolates","re-interpretation, McNemar","retrospective","—","category shifts","significant misclassification with outdated breakpoints","n","n","n","chi-square, McNemar","n","disk diffusion only, one lab","genomic data not considered"),
"10.1017/ash.2025.10035":("impact of CLSI aminoglycoside revisions","Canadian surveillance","NR","re-interpretation","retrospective","—","susceptibility change","reported shift in susceptibility","n","n","n","NR","n","country-specific","—"),
"10.1080/10618600.2022.2067548":("survival regression with AFT loss in XGBoost","benchmarks","NR","XGBoost AFT objective (interval censoring)","benchmark","Cox, other survival models","NR","supports left/right/interval censored labels","NR","NR","NR","NR","y","method paper (not MIC)","not applied to MIC data"),
"10.1145/2939672.2939785":("scalable tree boosting","benchmarks","—","XGBoost","—","—","—","—","—","—","—","—","y","—","—"),
"10.1371/journal.pcbi.1006258":("E. coli resistance prediction from pan-genome","E. coli clinical","1936 genomes","gradient boosting on pan-genome/pop-structure features","CV","NR","accuracy","high accuracy; population structure informative","y","n","n","NR","NR","binary labels","—"),
"10.1371/journal.pcbi.1007349":("factors affecting ML AMR performance","N. gonorrhoeae (7 datasets), K. pneumoniae, A. baumannii","NR","ML across datasets","cross-dataset","NR","NR","performance varies across populations","n","y","y","NR","NR","binary","—"),
"10.1128/cmr.00179-21":("review ML for AMR","—","—","review","—","—","—","limitations: data heterogeneity, evaluation","—","—","—","—","—","—","—"),
"10.1016/j.cmi.2016.11.012":("role of WGS in AST (EUCAST subcommittee)","—","—","expert report","—","—","—","WGS not yet ready to replace AST for most species","—","—","—","—","—","2016","—"),
"10.1038/s41598-021-91456-0":("AMRFinderPlus tool/catalog","NCBI PD","—","tool","—","—","—","gene, point mutation, stress/virulence detection","—","—","—","—","y","—","—"),
"10.1128/AAC.00483-19":("validating AMRFinder","NARMS isolates","6242 isolates","tool validation vs AST","genotype-phenotype","ResFinder","concordance","high concordance","n","n","n","NR","y","binary","—"),
"10.1128/AAC.02140-16":("genotypic cutoffs for Salmonella","NARMS Salmonella","NR","genotype-anchored MIC cutoffs","descriptive","ECOFF","—","genotypic cutoff values proposed","n","n","n","NR","n","single species/programme","multi-species public data"),
"10.1128/AAC.01030-16":("WGS for AMR detection in Salmonella","NARMS","640 isolates","resistance gene detection","concordance","—","concordance","99% concordance","n","n","n","NR","NR","single programme","—"),
"10.1128/cmr.00100-22":("wild-type MIC distributions and ECOFFs","EUCAST data","—","review","—","—","—","lab and methodological factors in MIC distributions","—","—","—","—","—","—","—"),
"10.1038/srep27930":("AMR prediction in PATRIC/RAST","PATRIC","NR","AdaBoost on k-mers","CV","—","accuracy","classifiers for multiple species","n","n","n","NR","y","binary","—"),
"10.1093/bib/bbab313":("genome–AST data resource","BV-BRC","67,000+ genomes","curation","—","—","—","large paired resource","—","—","—","—","y","heterogeneous labels","label harmonisation"),
"10.1093/bioinformatics/btab681":("compare encodings/ML for AMR","E. coli","NR","ML on SNPs/k-mers","CV","multiple ML","AUC","comparable performance across encodings","y","n","n","NR","y","binary","—"),
"10.1093/jac/dkaa345":("ResFinder 4.0 genotype->phenotype","multi-species","NR","database + rules","validation","—","concordance","phenotype prediction module","n","n","n","NR","y","rule-based","—"),
"10.1093/nar/gkac920":("CARD 2023","—","—","database","—","—","—","ML support and resistome prediction","—","—","—","—","y","—","—"),
"10.1093/cid/ciac688":("rationale for CLSI 2022 breakpoint revisions","—","—","review of revisions","—","—","—","explains revised breakpoints (e.g. aminoglycosides, pip-tazo)","—","—","—","—","—","—","—"),
"10.1038/s41598-020-71693-5":("ciprofloxacin MIC prediction E. coli","E. coli","704 genomes","ML on mutations + AMR genes","CV","NR","MIC accuracy","accurate MIC prediction (abstract)","n","n","n","NR","NR","censoring NR","—"),
"10.1371/journal.pcbi.1008319":("AMR prediction from conserved genes","PATRIC","NR","ML on conserved genes","CV","NR","accuracy","—","n","n","n","NR","y","binary","—"),
"10.1038/s41591-021-01619-9":("MALDI-TOF AMR prediction (DRIAMS)","4 hospitals","300,000+ spectra","LightGBM/MLP","temporal + site validation","—","AUROC","site and time shifts reduce performance","n","y","y","NR","y","not genomic","—"),
"10.3389/fmicb.2020.01013":("AMR prediction Gram-negatives from NCBI BioSample","NCBI BioSample","NR","ML on genes/variants","CV","NR","accuracy","—","n","n","n","NR","NR","labels as deposited","label heterogeneity"),
"10.1093/bib/bbae206":("benchmark of AMR predictors","78 species–drug datasets","NR","Kover, PhenotypeSeeker, Seq2Geno2Pheno, Aytan-Aktug, ResFinder","3 evaluation schemes × 3 sampling","as listed","F1 etc.","no method dominates; evaluation choice matters","n","y","y","NR","y","binary labels","MIC-level, censoring"),
"10.1128/msphere.00647-26":("generalisability/reproducibility of ML AMR","—","—","review","—","—","—","phenotype definitions differ across studies","—","—","—","—","—","—","—"),
"10.3389/fmicb.2020.00549":("WGS predictions Salmonella serotype + AMR","Canadian Salmonella","NR","tool evaluation","concordance","several tools","concordance","—","n","n","n","NR","NR","binary","—"),
"10.3389/fmicb.2021.776967":("WGS AMR prediction Campylobacter","Canadian poultry","271 isolates","5 computational approaches","concordance","—","concordance","—","n","n","n","NR","NR","small","—"),
"10.1016/j.cmi.2019.03.007":("CLSI vs EUCAST discrepancies","—","—","commentary/analysis","—","—","—","non-harmonised breakpoints affect reporting/surveillance","—","—","—","—","—","—","—"),
"10.1128/cmr.00100-22#dup":None,
"10.1038/s44259-026-00278-5":("call for sharing AST with genomes","—","—","perspective","—","—","—","calls for sharing matched phenotype data","—","—","—","—","—","—","—"),
"10.3389/fcimb.2021.610348":("best practice for limited-data AMR ML","NR","NR","ML practice","CV","—","—","—","—","—","—","—","—","—","—"),
"10.1038/ncomms10063":("Mykrobe predictor S. aureus/M. tb","clinical isolates","NR","de Bruijn graph genotyping","validation","phenotype","sensitivity/specificity","rapid accurate prediction","n","n","y","NR","y","rule-based","—"),
"10.1128/jcm.01431-22":("cefepime susceptibility E. coli from WGS","E. coli","NR","ML","validation","NR","NR","—","n","n","NR","NR","NR","single drug","—"),
"10.1089/fpd.2024.0170":("ARP and MIC prediction Salmonella","Salmonella","6394 genomes","RF, XGB, CNN on pan-genome/pan-resistome","CV","between algorithms","accuracy","—","n","n","NR","NR","NR","censoring NR","—"),
"10.1016/j.sjbs.2022.02.047":("MIC prediction N. gonorrhoeae","N. gonorrhoeae","NR","ML","CV","NR","NR","—","n","n","n","NR","NR","—","—"),
"10.1093/jac/dkx217":("PointFinder chromosomal mutations","S. enterica, E. coli, C. jejuni","150 isolates","web tool","concordance","—","concordance","—","n","n","n","NR","y","small","—"),
"10.1128/jcm.02072-18":("2019 CLSI fluoroquinolone revision","—","—","review","—","—","—","rationale for lower FQ breakpoints","—","—","—","—","—","—","—"),
"10.1093/cid/ciad012":("2023 CLSI pip-tazo revision P. aeruginosa","—","—","review","—","—","—","rationale for revision","—","—","—","—","—","—","—"),
"10.2460/ajvr.24.10.0314":("MIC imputation from phenotypes","NARMS cattle E. coli","NR","random forest","CV","NR","NR","MICs imputable from other drugs","n","n","n","NR","NR","no genotype","—"),
"10.1128/aem.02873-15":("WGS vs AST Campylobacter NARMS","NARMS","114 isolates","gene detection","concordance","—","concordance","high correlation","n","n","n","NR","NR","small","—"),
"10.1007/s10096-020-04043-y":("AMR prediction C. jejuni clinical","clinical C. jejuni","516 isolates","gene/mutation detection","concordance","—","concordance","—","n","n","n","NR","NR","—","—"),
"10.15252/emmm.201910264":("P. aeruginosa AMR ML with genome+transcriptome","clinical P. aeruginosa","414 isolates","ML classifiers","CV","feature sets","sensitivity/specificity","expression adds information","y","n","n","NR","NR","binary","—"),
"10.1186/s13073-024-01346-z":("P. aeruginosa AMR variant DB + prediction","public + curated","NR","curated catalogue + GWAS + ML","validation","NR","NR","improved detection","n","n","y","NR","y","binary","—"),
}
rows=[]
for doi,ann in A.items():
    if ann is None: continue
    m=pool.get(doi)
    if m is None: print("MISSING meta",doi); continue
    rows.append([m.get("title"),m.get("year"),m.get("venue"),doi]+list(ann))
cols=["paper","year","venue","DOI","problem","dataset","size","method","protocol","baselines","metrics","headline_result","ablation","robustness","external_validation","statistics","code_available","limitations","gap_left"]
with open("literature/matrix.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(cols); w.writerows(rows)
print(len(rows),"rows")
