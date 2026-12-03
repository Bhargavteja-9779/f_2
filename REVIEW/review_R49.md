# Review R49: data and generalisation (manuscript v9)

Reviewer focus: whether the data are valid (MIC parsing, combination agents, breakpoints, QC exclusions), label quality, a fresh leakage audit across train, locked test and external set, subgroup performance, domain shift and external validity. I read the kit (manuscript.md, supplementary.md, tables), the code in `src/bpdrift` and `scripts/`, `data/` (frozen parquet, splits, DATASETS.md, LEAKAGE_AUDIT.md, QC_V2.md) and committed results. All new analyses below used training data, the frozen dataset's metadata, or committed stored predictions (`results/a7/isolate_preds.parquet`). I ran no release evaluation. The scripts are in my scratch directory and can be re-run in minutes.

## Summary judgement

The manuscript is now cautious in tone. Every real-data contrast is "not established" after Holm correction, and the authors list many limitations. The data layer still has problems that the earlier rounds did not find, and they affect the conclusions that the paper still asks readers to act on:

1. The one real-data result that the Abstract, Discussion and the third "practice hypothesis" rely on is fragile and confounded. This is the result that the AFT model falls below the AMRFinderPlus rule on isolates independent of training (−0.046, "6 of 6 genera", "sign-flip p 0.031, the smallest attainable"). The exact p-value depends on a Staphylococcus genus mean of −0.000008. The "independent" subset is also mostly a different testing and geographic domain, not just unrelated isolates.
2. Some categorical labels are invalid or selected. Two Salmonella tasks use breakpoints that CLSI says must not be used to call Salmonella susceptible. In several tasks, most labels are missing, and whether a label is missing depends on the panel and on the MIC.
3. Genotypes come from different AMRFinderPlus pipelines (nucleotide-only vs combined analysis, software 4.2.5 vs 4.2.7), and the mix differs strongly between splits. This shift is not reported, and it changes the "count of determinants" feature, which is among the ten leading features in 45 tasks.
4. The submission is not complete: placeholders remain, and the manuscript states that no human has verified it.

## Findings

### F1 (FATAL, editorial). No human has verified the manuscript, and required back matter is placeholder text
The Generative AI Statement ends with "Until this sentence is completed by the authors, no human verification has taken place." The Data Availability Statement gives "[REPOSITORY URL]" and "[Zenodo DOI]". Author Contributions, Funding and the model name are bracketed templates. Frontiers, like every COPE journal, requires named human authors to take responsibility for the data and analyses. A manuscript that states no human has checked its numbers cannot be accepted in any form, and a reviewer cannot evaluate data that are not deposited. This alone blocks acceptance, whatever the scientific merit.

### F2 (MAJOR). The independent-isolate result (AFT − rule = −0.046) is statistically fragile
I re-derived the independent subset with the authors' own `alias()` rule from `scripts/a7_rescore.py` and scored the stored predictions. I reproduced the genus-level mean of −0.0456 (t-test p = 0.020, exact sign-flip p = 0.031). However:
- **The Staphylococcus genus mean is −0.000008.** It is the average of +0.0020 for clindamycin and −0.0020 for gentamicin. If this value is treated as the tie it is, the exact sign-flip p is 0.0625, not 0.031. The manuscript's wording ("below zero in 6 of 6 genera", "p 0.031, the smallest attainable") depends on a rounding-level difference. The text does say Staphylococcus is "level", but it still reports the 6/6 sign count and the attainable-minimum p.
- **19 of the 44 scorable tasks have fewer than 10 isolates in one category** within the independent subset. Examples: *E. coli* cefotaxime has 1 susceptible isolate (d = −0.45). *Campylobacter coli* tetracycline has 3 non-susceptible isolates (d = −0.17). *E. coli* piperacillin–tazobactam has 21 isolates (d = −0.35). Both *S. aureus* tasks have 6–7 non-susceptible isolates. Restricted to tasks with at least 10 per class, only 5 genera remain: the mean is −0.048, t-test p 0.008, and the exact sign-flip p is 0.0625.
- **Most genera's independent data come from one laboratory.** *Campylobacter*: all from Univ. Melbourne (163 isolates). *S. aureus*: all from Queensland Health (257). *Salmonella*: 85 of 86 from SENASICA. *Acinetobacter*: 86 of 97 from JCVI. So "6 of 6 genera" is in effect a comparison over about 6 laboratories.

The paired "independent minus related" contrast (−0.041, p 0.012) has the same problems. The manuscript already places this analysis outside the correction family. However, the Abstract ("fell below an AMRFinderPlus rule ... while matching it on related isolates"), the Conclusion and practice hypothesis 3 present it as the study's main real-data signal. Requested: report the per-task class counts and the laboratory composition of the independent subset, report the sign-flip test with ties, and present this as a single-laboratory-per-genus observation.

### F3 (MAJOR). "Independent of training" is confounded with a different testing and geographic domain
The independent locked-test records differ sharply from the related ones:

| Records | Tested to CLSI | Tested to EUCAST | Standard missing | From outside the USA |
|---|---|---|---|---|
| Independent locked-test | 39% | 41% | 20% | 77% |
| Related locked-test | 96% | 3% | 1% | 12% |

Domain matters a great deal in the committed predictions (locked test, genus means, CLSI 2026 truth):

| Subgroup | AFT bAcc | Rule bAcc | AFT − rule |
|---|---|---|---|
| Tested to CLSI | 0.931 | 0.931 | +0.000 |
| Tested to EUCAST | 0.786 | 0.813 | −0.028 |
| Standard missing | 0.846 | 0.918 | −0.072 |
| Outside the USA | – | – | −0.021 |
| USA | – | – | +0.008 |

So a large part of the "independent < related" contrast may reflect transfer to EUCAST-tested, non-US laboratories, where CLSI 2026 truth is applied to MICs read under another standard. It need not reflect learners memorising related lineages. When I stratified, the direction partly survived:
- CLSI-tested independent isolates: −0.053, but only 154 isolates and 2 genera.
- Within laboratories that are not training institutions, independent isolates against BioProject- or SNP-related isolates from the same laboratory: −0.032 averaged over 15 task × laboratory cells, after removing CDC cells with 11 isolates.

The effect is therefore not refuted. It is mis-attributed, and the manuscript's lineage/relatedness reading ("the learners' parity rests on isolates related to training") is not identified. Requested: model AFT − rule with standard, country and laboratory as covariates, or report it within strata, and drop the relatedness interpretation unless it survives.

### F4 (MAJOR). Salmonella gentamicin and cefoxitin labels contradict CLSI
CLSI M100 states that for *Salmonella* and *Shigella*, aminoglycosides, first- and second-generation cephalosporins and cephamycins "may appear active in vitro but are not effective clinically and should not be reported as susceptible". For these two tasks, `breakpoints.lookup` finds no *Salmonella* row and falls back to `B_[ORD]_ENTRBCTR`:
- *Salmonella* gentamicin uses S ≤ 2 / R ≥ 8.
- *Salmonella* cefoxitin uses S ≤ 8 / R ≥ 32.

By contrast, *Salmonella* ampicillin, tetracycline and ceftriaxone resolve to `B_SLMNL`. The "susceptible" class in these two tasks has no clinical meaning; it is in effect an epidemiological cut-off proxy. The two tasks make up about 7,700 locked-test and 11,800 training records, are 2 of the 6 *Salmonella* tasks, and therefore carry about a third of a genus that has 1/6 weight in every genus-level contrast. They also enter the very-major-error and acceptance-limit statements, which are explicitly clinical. Requested: drop both tasks, or relabel them against ECOFFs and say so, then re-run the genus-level family.

### F5 (MAJOR). Categorical truth is missing not at random in several tasks
A record is labelled only when its interval lies wholly on one side of the CLSI 2026 susceptible breakpoint. Where panels start above the revised breakpoints, most susceptible isolates become indeterminate, and the labels that remain are dominated by non-susceptible isolates. Training-set shares of indeterminate records (my computation with `experiment.truth_ns`):
- *E. coli* levofloxacin: 67% indeterminate; non-susceptible prevalence among labelled records is 0.89, which is implausible for *E. coli*.
- *E. coli* amikacin: 56%.
- *E. coli* amoxicillin–clavulanate: 46%. In the committed predictions the locked test has 42.5% indeterminate and the external set 94.8%.
- *K. pneumoniae* amoxicillin–clavulanate: 37% (external set 98.8%).
- *E. coli* ciprofloxacin: 26%.

Task eligibility (at least 500 training records, minority share at least 5%) used records, not determinate labels. Balanced accuracy is computed only on isolates whose panel could resolve the breakpoint, so the evaluation population for these tasks is chosen by panel and by MIC. The manuscript's summary ("median 0.1% of records per task ... at least 5% in 5 of 53 tasks") is accurate but hides this. These are also exactly the tasks where an interval-censored model could in principle help, yet the evaluation cannot reward it there. Requested: report labelled counts per task and split, and run a sensitivity analysis that excludes tasks with more than 20% indeterminate records.

### F6 (MAJOR). The genotyping pipeline shifts between splits and is not reported
NCBI Pathogen Detection runs AMRFinderPlus either in COMBINED mode or in NUCLEOTIDE-only mode (`amrfinder_analysis_type` in `data/derived/pd_genotypes.csv.gz`). The share of NUCLEOTIDE-mode isolates differs sharply between splits:

| Species | Train | Locked test | External |
|---|---|---|---|
| *K. pneumoniae* | 18% | 0.5% | 60% |
| *P. aeruginosa* | 69% | 66% | 1% |
| *E. coli* | 34% | 15% | 10% |
| *S. aureus* | 26% | 0.4% | 0.4% |

On training isolates, NUCLEOTIDE mode reports more determinants (mean tokens per isolate):

| Species | NUCLEOTIDE | COMBINED |
|---|---|---|
| *K. pneumoniae* | 20.6 | 13.4 |
| *S. aureus* | 13.4 | 9.4 |
| *Salmonella* | 6.7 | 4.6 |

It also reports more POINT and PARTIAL calls. The "number of determinants" feature, which the authors call non-specific and which is among the ten leading SHAP features in 45 tasks, therefore partly encodes the pipeline. Pipeline versions also differ: AMRFinderPlus 4.2.5 (DB 2025-12-03.1) produced 50% of locked-test isolates, 29% of training isolates and 1% of external isolates. 92 of the 140 *P. aeruginosa* locked-test isolates have no assembly accession. The manuscript mentions only "6 AMRFinderPlus database versions". Requested: describe the shift, report performance by analysis mode and version, and preferably re-genotype with one pinned AMRFinderPlus/DB or drop the count feature as a sensitivity analysis.

### F7 (MODERATE). The discard contrast is close to a construct artefact, and the Abstract still leads with it
Exact-only training sets have fewer than 30 records of one category in 22 of 53 tasks. Examples:
- *Salmonella* ampicillin: 3 non-susceptible against 622 susceptible.
- *E. coli* trimethoprim–sulfamethoxazole: 3 against 389.
- *K. pneumoniae* ceftriaxone: 1 susceptible.
- *A. baumannii* ciprofloxacin: 23 exact records in all.

17 tasks have a locked-test penalty above 0.3. The authors partly concede this (Section 3.2). Even so, the first quantitative real-data result in the Abstract is the 0.17 difference against a model that no one would fit.

For fairness: I tried to break F1 with leave-one-genus-out. It survives in direction (genus-mean range 0.14–0.20 on the locked test, 0.12–0.18 on the external set). The issue is what the contrast means, not whether it is robust.

### F8 (MODERATE). Training-set cross-validation is not grouped by relatedness
`experiment.inner_folds` uses `GroupKFold` on the raw submitter string. Name variants of the same institution are not merged, and folds are not grouped by SNP cluster or BioProject. Across the 53 tasks, a median 74% of validation records are independent of the other folds. For *Salmonella* and *Campylobacter* tasks it is below 1%: in *Salmonella* amoxicillin–clavulanate, 83% of validation records share a SNP cluster and 87% share an institution with the training folds. The controlled experiments that "now carry the title" (re-censoring, discard decomposition, F5) are therefore internal validation with clonal leakage. The manuscript should say so and repeat F5 with folds grouped by institution alias and SNP cluster.

### F9 (MODERATE). Parsing "<x" as ≤ x/2 is wrong for most such records
`interpret.parse_mic` maps "<x" to (0, x/2]. There are 4,146 "<" records, mostly from Univ. Queensland (2,035, external set), CDC (754) and AAFC (731). In 2,217 of them, the same submitter's smallest exact reading for that species and drug is 2x. That means x is the lowest tested concentration, so "<x" stands for "≤x" and the interval is shifted one dilution too low. This changes interval-aware essential agreement for these records and 27 task labels (10 locked-test, 17 training; CDC *E. coli* and *K. pneumoniae* amikacin and fluoroquinolones). The effect is small for balanced accuracy but should be corrected or justified.

### F10 (MINOR). Combination-agent strings are not fully checked
- AAFC deposited 158 *E. coli* piperacillin–tazobactam records as "x/1" and 150 amoxicillin–clavulanate records as "x/1". All are in the locked test. Neither fits CLSI's fixed 4 mg/L tazobactam or 2:1 amoxicillin:clavulanate, and they are retained.
- Trimethoprim–sulfamethoxazole strings written in reversed order ("19/1", "9.5/0.5", "304/16"; about 170 records) are removed by the off-dilution QC rather than corrected, which loses valid data.

### F11 (MINOR). The off-dilution QC is described inaccurately and acts selectively
Section 2.2 says the step removes records "whose decimal point was lost on deposit". Many removed values (1.5, 3, 6, 12, 24, 0.047, 0.094; 289 E-test records) are gradient-strip half-step readings, which should be rounded up to the next two-fold dilution. Meanwhile E-test values close to the two-fold series (0.016, 0.032, 0.064) are kept. Radboudumc lost 236 of its 510 E-test records. Within gradient-strip laboratories the result is MIC-dependent selection. The effect on the whole dataset is small (0.07%), but the description should be corrected.

### F12 (MODERATE). Genus-equal weighting gives single laboratories with few events the weight of whole genera
In the locked test, *Staphylococcus* is one laboratory, two tasks, and both tasks have fewer than 10 records in a class. In the external set, *Salmonella* and *Campylobacter* each come from one submitter, and 4 of the 6 *Salmonella* tasks have fewer than 10 per class. Under the registered inference each of these counts as much as 20 *E. coli* tasks from 13 laboratories. Requested: a leave-one-genus-out table for every F1–F8 contrast and for the independent-subset contrast, and an inference with events-based weights.

### F13 (MODERATE). Per-task class counts are missing from the main text (pattern A4)
Table 1 is per species. Readers need, for each task and split, the numbers of susceptible, non-susceptible and indeterminate records and the number of exact MICs in each class. Without them, findings F2, F5 and F7 cannot be seen from the paper.

### F14 (MODERATE). The clinically relevant metrics and subgroup are still on the superseded truth
Very-major and major error rates, acceptance-limit counts (Table 2) and breakpoint portability are on the superseded truth. So is the human-versus-non-human subgroup (`results/subgroup_human_v2.csv`). The human/clinical subgroup, which is the intended use population, has the lowest accuracy (0.853 against 0.930). It should be re-scored under the corrected truth and reported as a primary subgroup analysis, with very-major error rates.

### F15 (MINOR). No external rule baseline (pattern D3)
The only rule is an in-house catalogue mapping that was revised after the test results had been seen. Adding ResFinder/PointFinder, or the AMRFinderPlus-derived phenotypes that Pathogen Detection itself reports (`AST_phenotypes` and the subclass calls), would give a comparator that was not informed by the test set.

### F16 (MINOR). The data documents are inconsistent with the analysis
- DATASETS.md still describes v1 (419,410 rows, 30,475 isolates), while the paper uses v2.
- LEAKAGE_AUDIT.md reports 0 near-duplicate groups spanning splits, while the paper reports that 13% of the locked test are genotype–antibiogram twins of training isolates. The two definitions differ but are not reconciled.
- LEAKAGE_AUDIT does not mention the independence rule (institution alias, BioProject, SNP cluster) used for the key subset.

## Check against REVIEW/real_reviewer_patterns.md
- **A1 (breakpoints and censoring):** handled for editions, but not for the *Salmonella* CLSI restrictions (F4), the indeterminate labels (F5) or the "<" parsing (F9).
- **A2 (resistant-class recall):** very-major error rates are on the superseded truth (F14).
- **A3 (AST-method heterogeneity):** the method is not modelled, and a large EUCAST effect is shown (F3).
- **A4 (class counts):** missing (F13).
- **B1/B2 (lineage and leakage):** test-set relatedness is audited, but training CV is not grouped by relatedness (F8).
- **B3 (site confounding):** independence is confounded with site and standard (F3).
- **C1/E3 (external validation and temporal drift):** acknowledged as not temporal.
- **D3 (published comparators):** missing (F15).
- **E1/E2 (representativeness and sampling):** 78% USA and dominated by surveillance programmes; acknowledged, but the human-clinical subgroup is not primary (F14).
- **G1 (data deposition):** placeholders (F1).
- **G2 (reference databases and pipeline versions):** the pipeline shift is not described (F6).
- **H2 (clinical applicability):** appropriately hedged.

## Recommendation
**Reject.**

The paper reports no real-data contrast that survives its own registered inference. Both test sets were re-used before the corrections. The one directional real-data finding that it turns into practice guidance (learners match the rule only on related isolates) has two problems:
- Its headline p-value rests on a tie-level genus mean, and many of its tasks have fewer than 10 events, each genus coming essentially from one laboratory (F2).
- It is confounded with the testing standard and geography (F3).

The label layer contains clinically invalid categories (F4), missing-not-at-random truth in several tasks (F5) and an unreported genotyping-pipeline shift (F6). Separately, the submission states that no human has verified it, and its data and code links are placeholders (F1).

A substantially rebuilt paper could be a useful data-audit contribution. It would need a corrected label layer, re-genotyping or pipeline stratification, relatedness-grouped CV and confirmation on an independent cohort. It cannot be reached by minor or major revision of this version.
