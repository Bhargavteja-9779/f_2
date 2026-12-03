# Review R50: competing researcher (manuscript v9)

Manuscript: "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy).

## Summary of the submission and of my angle

The authors link NCBI antibiograms to AMRFinderPlus genotypes (30,444 isolates, 53 species–drug tasks, six genera) and compare censoring treatments (interval-censored XGBoost AFT, collapse-to-exact, discard-censored), other MIC learners, gradient-boosted binary classifiers, a self-coded AMRFinderPlus class rule and a constant predictor. After seven amendments and two re-uses of both test sets, no real-data contrast survives Holm correction. The abstract still makes four directional statements: (i) exact-only training costs about 0.17 bAcc, (ii) the AFT model is level with a classifier, (iii) the interval likelihood lowers exact essential agreement (EA), and (iv) the AFT model falls below the rule on isolates independent of training, while every MIC model beats the constant on interval-aware EA.

I read the manuscript as a competitor would. My question is whether each of these differences belongs to censoring or to the learner at all, or whether it comes from how the baselines were built, tuned, fed and scored. The authors already disclose many limitations, and I do not repeat those. Below I show, mostly with new analyses on training data and committed result files, that every directional statement in the Abstract can be produced by a choice made in the comparison. For each one I give a control that the authors can run.

All my own computations used only the training split, with the authors' submitter-grouped folds (`E.inner_folds(train, 5)`), the corrected (v7) CLSI 2026 truth and the stored fold-level results in `results/a7/sym/`. Where I cite test-set numbers, they are read from committed files (`results/a7/main_v7_task_level.csv`, `results/task_level_v2.csv`). I made no new test-set access and fitted no model on test data.

## Findings

### R50-1 (FATAL; submission readiness, real-reviewer pattern G1/H1)
The Generative AI Statement says verbatim: "Until this sentence is completed by the authors, no human verification has taken place." The Data Availability Statement gives "[REPOSITORY URL]" and "[Zenodo DOI]", and the Author Contributions and Funding sections are template placeholders. For this journal, a manuscript that declares that no human has checked its data, code or numbers, and that names no data repository, cannot be reviewed as a scientific claim. Every other item below assumes this will be fixed. It is listed as FATAL because without it the paper cannot be sent on for decision, not because of the science.

### R50-2 (MAJOR): Parity with the rule is set by one coding choice per task in a species-blind, untuned and test-informed rule
The rule is a single table of keys for every species (`src/bpdrift/rules.py`, `DRUG_KEYS`). It ignores species, counts every point mutation whose subclass matches, and was revised after the first test results. It is given no training data at all, while each learner gets 12 configurations × 5 grouped folds. The reported parity (AFT − rule −0.002, CI −0.030 to +0.026; wins/losses 22/30) is an average over large per-task differences in both directions, and these differences track coding choices:

- **Salmonella amoxicillin–clavulanate.** The rule scores 0.628 against 0.892 for the AFT model, a +0.264 AFT advantage that by itself makes the Salmonella genus mean +0.046 (genus median −0.004). The amoxicillin–clavulanate key is {CEPHALOSPORIN, CARBAPENEM}, so blaTEM-type BETA-LACTAM determinants never fire. On training data I added BETA-LACTAM to this key for Salmonella. Rule bAcc rose from 0.815 to 0.937 (sensitivity 0.64 to 0.98). In E. coli and K. pneumoniae the same change hurts (0.830 to 0.743; 0.575 to 0.500). A species-aware key is therefore what a competent rule would use.
- **Excluding the four amoxicillin–clavulanate tasks.** The locked-test AFT − rule becomes −0.011 (genus CI −0.027 to +0.006). Excluding them together with E. coli cefotaxime gives −0.007 (CI −0.017 to +0.003), a much tighter interval. The "parity" in the abstract therefore rests on a handful of key choices.
- **Point mutations.** In `results/a4/rule_sens_train.csv`, dropping point mutations raises the rule in E. coli cefotaxime (0.645 to 0.818), doxycycline (0.831 to 0.918), tetracycline (0.899 to 0.984) and ampicillin (0.908 to 0.967). It collapses the rule in the quinolone tasks (to about 0.50). A per-task coding is easy to choose on training data.
- **A minimally tuned rule.** I gave the rule a training budget. Choosing in each fold between the v2 and no-point codings by fold-train bAcc raised the mean CV bAcc from 0.835 to 0.843. Pruning, in each fold, drug-relevant determinants whose ≥5 fold-train carriers were mostly susceptible gave 0.841. With the fold-chosen coding, the rule beat the AFT model in 27 of 53 tasks. The genus-level CV AFT − rule was −0.002 (v2), −0.006 (chosen) and −0.006 (pruned). This is before correcting the AFT's own optimism (R50-7).

**Control requested.**
- (a) Pre-specify, from the literature and not from data, a species-aware rule, for example ResFinder 4/PointFinder phenotype tables or the NARMS/CDC genotype-to-phenotype keys. Report AFT − rule with it on the locked, independent and external sets.
- (b) Report a training-tuned rule (per-fold coding choice and determinant pruning as above, fixed before re-scoring) with the same genus-level inference.
- (c) Report leave-one-task-out and leave-amoxicillin–clavulanate-out influence for F3.
- (d) State in the Abstract that "parity" is with a self-coded, untuned, test-informed rule.

### R50-3 (MAJOR): The headline "AFT falls below the rule on independent isolates" is a feature-construction asymmetry, not a learner property
The learners see only determinants seen at least five times in the task's training records (`feature_matrix(min_count=5)`) plus a raw count of determinants. The rule sees the whole AMRFinderPlus catalogue. The authors' own pre-registered error analysis (PREREGISTRATION.md, A1 diagnosis ii) found that in some held-out laboratories "15–38% of test isolates carrying a drug-relevant determinant carry ≥1 relevant allele absent from the training vocabulary, while the catalogue rule recognises them". Isolates independent of training in institution, BioProject and SNP cluster are exactly the ones expected to carry such alleles. The genotypes were also called with six AMRFinderPlus database versions that differ between splits, so symbol renaming produces further out-of-vocabulary tokens. The count-of-determinants feature, which ranks in the top ten in 45 tasks, is a lineage proxy that breaks on unrelated isolates. The −0.046 result therefore compares a vocabulary-limited learner with a catalogue-complete rule. The paper presents it as evidence that "learned models may match catalogue rules only on isolates related to their training data".

**Control requested.**
- (a) Using stored predictions, split the 948 independent locked-test isolates by whether they carry at least one drug-relevant (subclass-matching) token absent from the training vocabulary. Report AFT − rule in each stratum. If the deficit sits in the out-of-vocabulary stratum, the finding is about vocabulary.
- (b) Report the existing hierarchical AFT, which carries family, subclass and rule features, minus the rule on the independent subset.
- (c) Refit the allele-level AFT with (i) the count feature removed and (ii) an added subclass-covers-drug indicator computed from the catalogue, the same information the rule uses. Report AFT − rule on the independent subset.
- (d) Re-run (a) with the pre-revision rule (intrinsic genes counted), because the revision was informed by the same locked test.

### R50-4 (MAJOR): The binary classifier is a weak baseline that loses training labels and is scored at an unweighted 0.5 threshold under heavy imbalance
`BinaryXGB` is unweighted (no `scale_pos_weight`), scored at p ≥ 0.5, and trained only on records whose interval is determinate under CLSI 2026. The AFT model is trained on all records. Under the corrected truth, the share of training records lost to the classifier is large in exactly the tasks where the AFT "wins". I computed this on training data, and it includes amoxicillin–clavulanate x/2 QC exclusions:

| task | training records unlabeled for the classifier | AFT − classifier (locked test) |
|---|---|---|
| E. coli levofloxacin | 67% | +0.284 |
| E. coli amikacin | 56% | +0.092 |
| E. coli amoxicillin–clavulanate | 46% | +0.014 |
| K. pneumoniae amoxicillin–clavulanate | 37% | +0.077 |
| E. coli ciprofloxacin | 26% | −0.010 |

Across tasks, the AFT − classifier difference correlates with training class imbalance, |NS share − 0.5| (Spearman ρ = 0.43), and with the unlabeled share (ρ = 0.32). Its largest values are in tasks with 89–92% NS (levofloxacin) or 6–8% NS (S. aureus gentamicin +0.143, E. coli amikacin). That is the signature of a threshold or prior problem, not of MIC modelling. At the authors' own training-prevalence threshold, the sign reverses (AFT − classifier −0.035, CI −0.076 to +0.006). The Abstract and Discussion report the registered-threshold result (+0.020) as "no difference detected" without saying that the fair operating point favours the classifier.

**Control requested.** Refit the CLSI 2026 classifier with `scale_pos_weight` = n_S/n_NS and with the decision threshold chosen in the same inner grouped CV (by bAcc). Give the AFT model the same inner-CV threshold choice on P(NS). Report F4 under both. Add a classifier whose indeterminate training records are kept with a label from the interval's midpoint, or with sample weight equal to the AFT model's P(NS), so that the two methods see the same records. Report F4 also with the five tasks with ≥25% unlabeled training records excluded.

### R50-5 (MAJOR): The constant and majority baselines are chosen so that the MIC models look adequate; a two-value rule-based predictor beats the interval AFT on exact EA
The "majority" predictor has bAcc 0.5 by construction and tells nothing about the categorical contrasts. The EA "constant" (`MajorityStep`) predicts the mode of exactly measured training MICs. In my training-CV analysis on the same folds:

- **Interval-aware EA.** The constant scores 0.464 as specified, 0.565 if it predicts the mode of all training records' censoring-compatible step (upper bound for "≤ x", lower bound for "> x"), and 0.407 at the lowest step. The "wide margin" over the constant (Section 3.3, Table 4) moves by 0.10 with this arbitrary choice.
- **A rule-stratified constant.** I built a predictor that outputs the modal exact training step among isolates with the same rule call (two values per task). It reached an **exact EA of 0.696, against 0.576 for the interval AFT** (own-tuned configuration, `results/a7/sym`). It beat the interval AFT in **36 of 53 tasks** (genus-level difference −0.091, CI −0.208 to +0.026). Collapse (0.736) and exact-only (0.740) AFT arms beat it only modestly (+0.047, +0.056; intervals include zero).
- **Gaming interval-aware EA.** A predictor that outputs step −12 when the rule is negative and +13 when it is positive scores interval-aware EA 0.590 overall. It beats the AFT model in 9 tasks and at the genus level in Acinetobacter (0.697 vs 0.671) and Staphylococcus (0.802 vs 0.782).

So on exact MICs the censoring-aware AFT is worse than a lookup of two numbers, and interval-aware EA rewards predicting beyond panel limits. The manuscript's statement that "on interval-aware EA every MIC model beat the constant by a wide margin" is a property of the chosen constant.

**Control requested.** Add three baselines to Table 4 and to F8, all fitted on training data only: the rule-stratified modal step, the censoring-compatible modal step and the rule-extreme predictor. Report every MIC learner minus each on interval-aware and exact EA (locked, external, independent). Drop interval-aware EA as evidence of MIC skill unless a model beats the rule-extreme predictor.

### R50-6 (MAJOR): The discard penalty in the Abstract is mostly an artefact of near-single-class exact-only folds and of category balance, which a reweighting control would show
The authors show that the exact-only penalty tracks the shift in category balance (ρ = 0.42), that 8 tasks have nearly single-class exact-only training sets (26% of the penalty), and that 22 of 53 tasks have a fold with fewer than ten records of one category, where bAcc is 0.5 by construction. They nevertheless lead the Abstract with "about 0.17 lower", described as "large". This is a strawman comparator, and the authors concede that "no one would deploy" it. Its deficit can be produced by label balance alone, without any information in the censored readings.

**Control requested.** Fit the exact-only AFT with sample weights that restore, within each training fold, the category distribution of all records (CLSI 2026 S/NS shares), and with its threshold set at the all-records training prevalence. Report F1, F2 and the training-CV contrast (i) with this reweighted arm, (ii) restricted to tasks in which every exact-only training fold holds at least 30 records of each category, and (iii) for the matched-subsample arm under the same reweighting. If most of the 0.17 disappears, the Abstract should say that the penalty is about losing category balance, not MIC information. Move the sentence out of the Abstract's lead position until then.

### R50-7 (MAJOR): Training-CV contrasts are optimistically selected on the same folds, and every MIC model is tuned for bAcc, so the EA conclusions are tuning artefacts
(a) **Fold reuse.** `scripts/a7_traincv.py --part sym` takes each arm's configuration from `results/runs_v2/<task>__<method>/tuning.json`. Those configurations were selected on `E.inner_folds(train, 5)`, and the CV metrics are then evaluated on the same folds. I verified that the interval arm's sym CV bAcc equals the maximum of the 12 tuning scores exactly (median absolute difference 0.000 over 53 tasks). The average best-minus-median gap among configurations is 0.033 (interval), 0.029 (collapse), 0.054 (exact-only) and 0.038 (classifier). F5, a member of the registered Holm family, the "0.154" discard CV estimate and the rule CV comparisons therefore use winner's-curse estimates whose size differs between arms. The nested sensitivity (4 configurations × 2 inner folds, shared by all arms) is not the registered budget. The rule receives no optimism at all.

(b) **Selection criterion.** The tuning criterion is CLSI 2026 bAcc for every method, including MIC regressors, and the AFT scale σ and distribution were selected only for bAcc. The finding that "the likelihood lowered exact EA by −0.139" therefore compares a model tuned for something else. The authors' own σ sweep (exact EA 0.62 to 0.41) shows the size of this effect.

**Control requested.**
- Re-run F5, the CV discard contrast and the rule CV comparison with fully nested tuning at the registered budget (12 configurations × 5 inner grouped folds inside each of 5 outer folds).
- Re-tune every MIC-level arm on (i) exact EA and (ii) held-out interval log-likelihood, and re-report F6 and the exact-EA contrasts of Section 3.3 under each criterion.
- Report the number of configurations within 0.01 of the best for each arm.

### R50-8 (MODERATE): Task selection and genus weighting dilute or drive the censoring contrasts
Equal genus weights give Campylobacter (5 tasks, 12–14% censored, almost all exact, bAcc about 0.99 for every method) and Staphylococcus (2 tasks, one locked-test laboratory) together one third of every estimate. Campylobacter contributes a structural zero to every censoring contrast (discard +0.013, collapse 0.000), and S. aureus gentamicin alone sets the Staphylococcus AFT − classifier mean (+0.06). The tasks also require a CLSI 2026 breakpoint and at least 5% minority under CLSI 2026 in training. This excludes polymyxins and drugs without CLSI breakpoints and puts 35 of 53 tasks in E. coli and K. pneumoniae.

**Control requested.** For F1–F6, report (i) leave-one-genus-out estimates, (ii) the estimate restricted to tasks with at least 30% censored training records, and (iii) a task-count-weighted estimate with a laboratory-clustered bootstrap. State which genus drives each sign.

### R50-9 (MODERATE): Data choice: case-mix shifts between submitter groups are large and reflect testing practice, not biology
I compared the training CLSI 2026 NS share with the locked-test share (from committed `task_level_v2.csv` counts). The shifts include E. coli aztreonam 0.11 to 0.80, K. pneumoniae amoxicillin–clavulanate 0.90 to 0.17, Acinetobacter imipenem 0.32 to 0.72, E. coli tobramycin 0.13 to 0.45 and E. coli cefepime 0.18 to 0.49. Ten tasks have |shift| > 0.2. These patterns indicate selective testing, with some drugs tested by some submitters only on suspected resistant isolates. E. coli cefotaxime (93% NS in training; AFT and classifier call everything NS; −0.46 against the rule) is the extreme case. Learners trained on one ascertainment regime and tested on another are disadvantaged relative to a rule that ignores prevalence, and the paper does not separate this from genotype–phenotype transfer (real-reviewer patterns E2/B3).

**Control requested.** Tabulate per-task training and test NS shares and the share of each submitter's isolates tested for the drug. Re-run the AFT − rule and AFT − classifier contrasts (i) restricted to submitters that test the drug on at least 90% of their isolates of the species (full-panel surveillance) and (ii) with a prior-shift correction of the learners' P(NS), for example by EM label-shift adaptation on unlabeled test genotypes.

### R50-10 (MODERATE): Deposited-label and stale-edition classifiers are strawmen
The deposited-label classifier is trained on categories from mixed standards and editions, including EUCAST calls, and scored against CLSI 2026 truth. The portability comparators are classifiers "never retrained" after a breakpoint change, although anyone holding MICs can relabel and retrain at no cost. Differences from these comparators measure label mismatch, not the value of MIC prediction. The fair portability comparator, the classifier retrained on the target edition, is already in the paper (F4).

**Control requested.** None needed beyond reframing. Report portability only against the retrained classifier, and present the deposited and stale classifiers as label-mismatch illustrations, not comparators.

### R50-11 (MODERATE): The practice recommendation on determinant effects rests on a simulation designed in the interval model's favour
The only supported contrast (F7) comes from shifts drawn from 0 to 10 dilutions, which right-censor at least half of carriers in 94% of simulated families against 54% of real ones. Under synthetic censoring of real exact MICs, the interval advantage was not shown (+0.14, CI −0.48 to +0.76). The second "hypothesis for practice" nevertheless says that determinant effects "are best obtained with an interval likelihood".

**Control requested.** Re-run the primary simulation with shift sizes calibrated so that the distribution of the right-censored share of carriers matches the real data (for example, draw shifts per family from the empirical distribution of collapse estimates plus the censoring-limit gap), with residuals resampled from real exact MICs. Report the collapse − interval absolute-error contrast with that design, and also for families with less than 50% right-censored carriers. Make the recommendation depend on it.

### R50-12 (MODERATE): No lineage-only null model, so how much learner accuracy is population structure is unknown
The paper relies on SHAP shares (59% on drug-relevant determinants, 42% without the rule column) and the count feature to discuss lineage. This does not measure how much bAcc a model gets without resistance biology (real-reviewer patterns B1, D2, F3). The only null is the bAcc-0.5 majority.

**Control requested.** Fit the AFT and the classifier on (i) only determinants whose subclass does not cover the drug plus the count feature (a lineage/co-resistance model) and (ii) only drug-relevant determinants. Report both on the locked, independent and external sets, next to the full models and the rule.

### R50-13 (MODERATE): Error-rate comparisons depend on the operating point, and the registered matched-ME analysis was never run
VME and ME (Table 2, Figure 7B, "missed resistance about twice as often", 5 versus 8 tasks meeting acceptance limits) remain on the superseded truth at the untuned 0.5 threshold. The registered A3/E4 sub-analysis, VME at the threshold matching the rule's training ME, was not run (Deviation D11) because out-of-fold predictions were not stored (real-reviewer patterns A2/C2).

**Control requested.** Store out-of-fold training predictions. Set each learner's threshold so that its training ME equals the rule's, and report VME, ME and acceptance counts under the corrected truth on the locked and independent sets. Until then, remove the "twice as often" statement from the Discussion.

### R50-14 (MODERATE): Interval-aware EA should not be a co-primary or registered decision metric
Under `essential_agreement`, any prediction beyond a censoring limit agrees with a censored reading, so a categorical rule mapped to extreme steps scores 0.59 (R50-5). The registered likelihood hypothesis was "formally met" through this metric, and Table 3/4 still lead with it.

**Control requested.** None. Report interval-aware EA only next to the rule-extreme baseline and treat it as descriptive.

### R50-15 (MINOR): Reporting standards and per-drug counts (real-reviewer patterns H1/A4/C2)
No TRIPOD(-AI) checklist is provided. Per-task counts of S, I and R in training and test, and censored counts, are not in the main text (Table 1 is per species). MCC or F1 is not reported alongside bAcc. Please add a main-text per-task count table and a TRIPOD+AI checklist.

### R50-16 (MINOR): No head-to-head with published genotype-to-phenotype tools or MIC models (real-reviewer pattern D3)
The "MIC multiclass" and "regression" comparators are re-implementations "in the style of" Nguyen et al. The rule is a self-coded mapping. The paper compares with no released tool output (ResFinder/PointFinder phenotype predictions, or published trained MIC models), so readers cannot place the numbers. Run at least ResFinder 4 phenotype prediction on the locked-test genomes, or justify why not.

## Assessment against REVIEW/real_reviewer_patterns.md
- **Adequately handled:** A1 (censoring, breakpoint editions), C1 (external and later-submission sets, with honest caveats), C3 (intervals), G2/G3 (versions pinned).
- **Partly handled:** B1/B2 (independent subset of 948 isolates; twins removed; see R50-3, R50-12), E1–E3 (USA dominance and the external set's confounding are disclosed).
- **Not handled, or handled with weak baselines:** A2/C2 (VME on superseded truth at 0.5; R50-13), A4 (R50-15), C4 (fold reuse; R50-7), D1 (rule present but strawman-coded; R50-2), D2 (degenerate nulls; R50-5), D3 (R50-16), E2 (ascertainment; R50-9), G1 (no repository; R50-1), H1 (no TRIPOD; R50-15).
- **H4:** the prose is extremely dense with nested caveats, which makes the few directional claims hard to audit.

## Recommendation
**Reject** in its current form. I would encourage resubmission as a short data-resource and methods-caution paper once R50-1 is fixed and R50-2 to R50-7 are run.

**Rationale.** The authors have been unusually candid, and nothing is "established". But the paper still presents four directional findings in its Abstract and Conclusion, and each one can be produced by how the comparison was built rather than by censoring:
- the discard penalty by category-balance collapse in a strawman arm (R50-6);
- parity with the classifier by an unweighted 0.5 threshold and lost training labels (R50-4);
- parity with, and deficit to, the rule by species-blind key choices in one or two tasks and a vocabulary that the rule does not share (R50-2, R50-3);
- the exact-EA cost by a bAcc-only tuning criterion and a constant that a two-value rule lookup beats (R50-5, R50-7).

The one supported contrast describes a simulation design. The training-CV contrasts in the registered family reuse their tuning folds (R50-7). A study whose stated contribution is a fair comparison of ways to handle censored MICs cannot be accepted while its comparators are this easy to beat or to handicap. In addition, the manuscript states that no human has verified it (R50-1).
