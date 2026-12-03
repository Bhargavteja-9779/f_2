# Review R52: final rejector (manuscript v9)

Scope. I read REVIEW/kit (manuscript.md, supplementary.md, Tables 1–8, S2, Figure 3), experiments/PREREGISTRATION.md, src/bpdrift/*, scripts/a7_rescore.py, results/V2_DECISION.md, results/a7/* and data/frozen + data/splits, and re-ran analyses on committed results and training/split metadata only. I ran no test-set release evaluation. I did not open STATE/, benchmark/, NEGATIVE_RESULTS.md, literature/candidates.md or earlier reviews and responses. My scratch scripts are under the session scratchpad; no repository file other than the two R52 files was changed.

Verified as correct (so they are not raised): 417,895 records, 30,444 isolates, 115 submitter groups; 58.0% censored (39.0% left, 18.9% right); 78% USA overall (86% train, 81% locked, 23% external); locked-test SNP-cluster overlap 51.5%; 2,846 logged accesses (2,847 lines including the header); the independent-subset AFT − rule genus mean (−0.0456 from results/a7/rescore_task_level.csv); the Holm power arithmetic (0.256 and 0.157); and the lab-clustered bootstrap interval for F1 (0.081 to 0.243). The breakpoint lookup puts site preference ahead of organism rank, but I checked all 53 tasks under CLSI 2026, EUCAST 2026 and CLSI 2020, and no breakpoint changes.

## FATAL

**R52-1. The manuscript contains no established real-data finding, and its design can no longer produce one. What remains is an audit trail of an exploratory, publication-targeted search, not a research result.**
Evidence:
- Table 8: none of the seven real-data contrasts passes the paper's own rule. The only contrast that does (F7, Holm p 0.010) is a simulation, and the authors themselves say it "describes the simulation design rather than real data".
- Section 2.10: the minimum detectable effect at the first Holm step is 0.256 bAcc. The largest real effect is 0.170, and every learner contrast is ≤0.05. With six genera, the exact sign-flip test cannot give p < 0.031. The design therefore could not have established the effects it set out to test.
- The confirmatory resources are used up. There were 2,846 logged task–method test accesses, plus re-scorings that were logged late or not at all. The comparator rule was revised after test results were seen. The hierarchical features were designed from locked-test errors. The "fresh" confirmation tasks share locked-test isolates with the main tasks (Supplementary S1). The inference unit, the estimand (mean of genus means instead of the registered median) and the correction family were all fixed after results had been seen (Section 2.10; Deviation D15).
- Supplementary S1 states that four of the seven amendments were motivated by "an internal benchmark of the manuscript against recent articles in the target journal, which rated earlier versions below that set on novelty". A5 was motivated "entirely, because the benchmark had failed on novelty alone". The analyses that now carry the title were added after the registered RQ2 (bAcc) and RQ3 failed. This is the study's research question being optimised for publishability after the test sets were seen.
- What is left as "hypotheses":
  - (i) The first is close to trivial. Discarding a median 78% of training records lowers bAcc, and the paper itself attributes much of this to folds that end up with nearly one class (bAcc = 0.5 by construction; 22/53 tasks have a fold with fewer than 10 records of one category). Against the comparator that matters, a classifier trained on all categories, no difference was detected.
  - (ii) The second is textbook censored-regression attenuation (Greene 1981; Helsel 2006). It was not reproduced as an interval-likelihood advantage when real exact MICs were re-censored (+0.14, CI −0.48 to +0.76).
  - (iii) The third rests on a post hoc subset analysis outside the correction family, whose composition is confounded (R52-2).
  - The only non-hypothesis contribution is a descriptive audit: 2.8% of deposited calls disagree with re-interpretation, and the audit "cannot separate breakpoint drift from laboratory or deposition error".

A research article whose every conclusion is "a hypothesis for confirmation on independent data" also needs a new, untouched confirmation, and none is offered. Disclosing all this honestly is commendable, but disclosure does not create evidence. This is a reason to reject in its current form, not a reason to revise.

## MAJOR

**R52-2. The "independent of training" subset is a different population, and this is not reported for the locked test.** This subset carries the third practice recommendation and an Abstract sentence. I recomputed independence with the authors' own alias rule (scripts/a7_rescore.py). The 948 independent and 6,976 related locked-test isolates differ as follows:

| | Independent | Related |
|---|---|---|
| EUCAST-tested records | 57% | 4% |
| Vitek isolates (499/948) | 53% | about 1% |
| USA isolates | 14% | 90% |
| AMRFinderPlus DB 2026-08-07.1 | 57% | 14% |
| AMRFinderPlus DB 2025-12-03.1 | 10% | 55% |
| Isolates in no SNP cluster | 44% | 22% |
| Censored records | 61% | 54% |

The subset is also a few single-institution blocks: Queensland Health makes up all S. aureus (261), UMelb all Campylobacter (163), JCVI most A. baumannii, and SENASICA all Salmonella. The −0.046 contrast and the "independent minus related" −0.041 therefore compare countries, testing standards, platforms and genotyping versions as much as relatedness.

To be fair to the authors: I stratified by EUCAST-or-Vitek versus other, using task-level means and genus means. The gap persists within the CLSI/non-Vitek stratum (independent −0.051, related +0.003). It is also robust to dropping tasks with fewer than 30 independent isolates (−0.032, t-test p 0.012). So testing method alone does not explain it, but country, laboratory and genotyping version remain fully confounded with "independence". The manuscript states this composition for the external set (Section 4) but not for the independent locked subset, and it interprets the gap causally ("parity rests on isolates related to training"). In addition, "independent in institution" is defined within species, so FDA (K. pneumoniae, 41 isolates) and CDC (E. coli, 11) count as independent institutions.

**R52-3. The Abstract and Conclusion state an effect that the registered family did not establish.** The Abstract says "the likelihood lowered agreement with exactly measured MICs", and Section 4 and the Conclusion say the same, without qualification. The registered family contrast for exactly this claim is F6 (interval likelihood − collapse, exact EA, locked test). It was −0.083 with CI −0.228 to +0.061, Holm p 0.477, "not established" (Table 8). The figure used in the text (−0.139, CI −0.223 to −0.054) comes from training-set cross-validation, which lies outside the family. Section 2.10 says a contrast is called supported only when it passes Holm and its CI excludes zero. Every other unestablished contrast is hedged; this one alone is stated as fact.

**R52-4. The outcome of the registered hypothesis is misreported in the Abstract and framing.** The Abstract says the registered hypotheses "on the censored likelihood ... were not supported", and Section 2.12 and the Conclusion repeat this. But PREREGISTRATION §10 says RQ2 is supported if AFT beats both comparators on bAcc *or interval-aware EA*. results/V2_DECISION.md records "RQ2 ... FORMALLY SUPPORTED ... Decision rule satisfied" (Holm p 0.002 on both comparators), and Section 3.3 concedes the hypothesis was "formally met". The Introduction alone adds "(on balanced accuracy)". The authors may well judge interval-aware EA uninformative; their own Section 2.9 shows it accepts any prediction beyond a censoring limit. Even so, the Abstract must report the registered result as registered. The whole "exploratory re-analysis because registered hypotheses failed" framing (A7 rationale) rests on this statement.

**R52-5. A sensitivity analysis is reported selectively.** results/a7/labboot.json gives the two-stage genus/laboratory bootstrap for F4 (AFT − CLSI 2026 classifier, locked test): point 0.019, 95% CI **+0.0007 to +0.047**, which excludes zero. Section 3.2 reports the laboratory bootstrap only for F1 and says of F4 "no difference was detected". The omitted result happens to favour the authors' method, so the omission makes the text more conservative. It is still selective reporting of a planned sensitivity analysis, and it shows that verdicts depend on the choice of test (see also R52-11).

**R52-6. The key clinical safety metrics, and several headline analyses, remain on a truth definition the paper itself calls wrong.** The following were not re-scored under the corrected truth:
- the VME/ME error rates and acceptance counts (Table 2), on which the "missed resistance about twice as often" statement (7.7% vs 3.6%) rests;
- breakpoint portability, which was the study's original motivation (Table 6);
- the decomposition of the discard penalty (Figure 3B, which shows 0.21, against 0.170 in the text);
- the fresh-task confirmation of hierarchical features.

The corrected definition changed hundreds of labels (378 locked-test, 325 training and 31 external readings). Section 3.5 also concedes that every per-task VME difference became inconclusive at the training-prevalence threshold. Real reviewers flag exactly this weakness: pattern A2 (resistant-class recall) and pattern C2 (threshold-dependent errors).

**R52-7. There is no human accountability, and the submission is incomplete.** The Generative AI Statement ends: "Until this sentence is completed by the authors, no human verification has taken place." Author Contributions and Funding are placeholders, the model name is a placeholder, and the Data Availability Statement gives "[REPOSITORY URL]" and "[Zenodo DOI]". The analysis, code, text, journal choice and topic were all produced by an AI agent, and the "peer reviews" that drove seven amendments came from the same system (Section 2.12). Under Frontiers, COPE and ICMJE policy, a manuscript with no accountable human author and no accessible data deposit cannot be considered (real-reviewer pattern G1).

## MODERATE

**R52-8. Selection bias in the categorical truth from indeterminate records.** For E. coli levofloxacin, 67% of training records are indeterminate under CLSI 2026. The determinate remainder is 89% non-susceptible, while 71% of the deposited calls are S. E. coli ciprofloxacin is 26% indeterminate, K. pneumoniae amoxicillin–clavulanate 37%, and E. coli amoxicillin–clavulanate 43% in the locked test. Excluding these records selects isolates on panel floor, and hence on laboratory, which biases both the labels the classifiers are trained on and the evaluation population. The Section 3.3 statement that such records are "rare (median 0.1%)" hides the tasks where they dominate. The task-selection rule (minority ≥5%) is also computed on this selected set.

**R52-9. Large prevalence shifts between splits, with unweighted classifiers scored at a 0.5 threshold.** For E. coli cefotaxime, the CLSI 2026 non-susceptible share is 93% in training, 74% in the locked test and 15% in the external set; only 6% of deposited training calls are S. The training sets are clearly selected (for example ESBL-enriched collections), not representative, so several task comparisons reflect sampling design rather than biology (patterns E1 and E2). Per-task results should be reported against the prevalence of each split.

**R52-10. Post hoc power is computed from the observed SD of the same contrast.** The paper uses the observed SD of the F1 genus means to argue that an effect of this size could not be detected, and that "not established" is "for lack of power". Power calculated after the fact from the same data adds no information beyond the p-value (the observed-power fallacy, Hoenig and Heisey 2001). A design-stage power analysis was never registered.

**R52-11. Six non-independent clusters with equal weights.** Staphylococcus has 2 tasks and one locked-test laboratory, yet weighs as much as Escherichia (20 tasks). Twelve submitter groups supply 77% of locked-test isolates across genera. A wild cluster bootstrap with G = 6 is known to be unreliable. Verdicts change with the test used: none pass Holm under the sign-flip test, three pass under the wild bootstrap, and only the simulation passes under the t-test.

**R52-12. Lineage structure is handled only through NCBI SNP-cluster membership.** There is no ST- or phylogeny-aware split or diagnostic. Among the ten leading SHAP features, the non-specific "count of determinants" appears in 45 of 53 tasks, and 41% of the leading SHAP mass falls outside drug-relevant subclasses. Both point to lineage or population-structure proxies (patterns B1 and F3).

**R52-13. Basic reporting expected by the field is missing.** There are no per-task resistant/susceptible/indeterminate counts in the main text: Table 1 is by species, and Table S2 gives only n. Calibration appears only as a median ECE on the superseded truth. There is no reliability diagram and no TRIPOD(-AI) checklist (patterns A4, C2, H1).

**R52-14. The comparator rule is test-informed and its performance depends on its coding.** The rule was revised after test results were seen: intrinsic genes removed and drug keys revised. Its training bAcc ranges from 0.829 to 0.874 depending on coding. The key mapping is ad hoc. Every CEPHALOSPORIN-subclass determinant, including CTX-M, triggers cefoxitin and piperacillin–tazobactam non-susceptible calls, and point mutations of uncertain effect (for example marR S3N) count. Both "learners did not beat the rule" and "fell below the rule on independent isolates" depend on a comparator tuned after the fact.

**R52-15. Heterogeneous phenotype methods are pooled without modelling.** Testing method was not modelled. Human clinical breakpoints were applied to animal, food and environmental isolates. Amoxicillin–clavulanate "x/2" readings (the EUCAST method) are excluded from CLSI truth and from EA but kept as training targets for every MIC model. Clindamycin labels lack inducible-resistance testing. Each of these is disclosed, but together they make the categorical truth noisy in ways that differ by laboratory (pattern A3).

## MINOR

**R52-16. Scoring is inconsistent with the stated protocol.** Section 2.8 says metrics were averaged over seeds. scripts/a7_rescore.py instead averages predicted probabilities over seeds and then scores, and this script feeds all independent-subset, prevalence-threshold and bootstrap analyses. Under the 0.5 threshold the two procedures can differ.

**R52-17. Figure 3 does not match the text.**
- Panel B shows 0.21 for "all records − exact only", against 0.170 in the text, without stating in the panel that it is on the superseded truth with a shared configuration.
- Panel A labels realised censoring shares (8–58%), while the text uses nominal f values (10/25/40%). For example, the text's "two-sided 40%" appears as "both 58%" in the panel.

**R52-18. Rounding.** The locked-test BioProject overlap is 64.9% when recomputed (5,141/7,924), so it should be reported as 65%, not 64%.

**R52-19. EUCAST "susceptible, increased exposure" handling is inconsistent.** It is mapped to I and then to non-susceptible for the deposited-label classifier (interpret.NCBI_PHENO; experiment.deposited_ns), while the EUCAST truth puts it on the susceptible side. The deposited-label comparator is therefore trained on a definition that conflicts with the one it is judged against.

**R52-20. A key comparator is cited without verification.** Shuaibu (2026) is a non-peer-reviewed data deposit whose methods the authors "could not access". It should not be used as an established comparator in the Introduction and Discussion.

**R52-21. The text is hard to read.** Superseded and corrected truth, family and non-family contrasts, and registered and post hoc analyses alternate within single paragraphs. Section 3.3 in particular is close to unreadable for a microbiology readership (pattern H4).

## Check against REVIEW/real_reviewer_patterns.md
- A1 (censoring and breakpoints): handled well. A2 (resistant-class recall): failed, because VME is only on the superseded truth (R52-6). A3 (pooled methods): partial (R52-15). A4 (per-drug counts): missing (R52-13).
- B1 (lineage): partial (R52-12). B2 (leakage): mostly addressed. Vocabulary is fitted on training data only and folds are grouped by submitter, but 52% of locked-test isolates share a SNP cluster with training. B3 (site): the confound in R52-2.
- C1 (external validation): the external set is not temporal and is highly heterogeneous, and the independent subset is confounded. C2: calibration is weak. C3: CIs are present but unstable across tests (R52-11). C4: adequate. C5/C6: not applicable or minor.
- D1/D2 (baselines): the rule and a constant predictor are present. D3: the head-to-head comparison with prior tools is limited to a reimplementation of Lipworth-style interval regression.
- E1/E2/E3: E1 and E2 apply (R52-9). E3: the paper concedes it does not test temporal drift.
- F1/F2: claims are mostly hedged, except R52-3.
- G1/G2/G3: code and splits are present, but the deposit URL is missing (R52-7). AMRFinderPlus DB versions differ between splits and the data were not re-genotyped.
- H1: no TRIPOD. H2: clinical claims are appropriately modest. H3: adequate. H4: poor (R52-21). H5: figures are legible, but Figure 3 does not match the text (R52-17).

## Recommendation
**Reject.**

R52-1 is decisive on its own. After seven amendments and 2,846 test-set accesses, the corrected, re-framed analysis establishes no real-data effect. The design is underpowered for the effects it reports. The comparator, inference unit, estimand and correction family were chosen after results were seen, and the analyses that now carry the title were added to pass a novelty benchmark after the registered hypotheses failed.

The three "hypotheses for practice" are, in turn:
- close to trivial and partly true by construction (discarding most of the training data hurts, yet there is no difference against a classifier trained on all categories);
- textbook, and not reproduced on re-censored real MICs (attenuation under substitution);
- confounded by country, laboratory and genotyping version, and outside the correction family (parity with the rule only on related isolates; R52-2).

The Abstract also overstates one unestablished result (R52-3) and misreports the registered outcome (R52-4). Key safety metrics remain on a superseded truth (R52-6), and the submission has no accountable human author or data deposit (R52-7).

Re-analysing the same, already-consumed test sets cannot repair this. A publishable version would need a new, untouched external collection with a pre-specified, adequately powered primary contrast, and accountable human authors.
