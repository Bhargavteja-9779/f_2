# Review R47: novelty and prior art (manuscript v9)

Reviewer R47. Focus: novelty and prior art. I did a fresh literature search (WebSearch;
Crossref, Europe PMC, DOI handle resolution; PubMed/bioRxiv/Zenodo-style queries) and
checked every verifiable source against the manuscript's novelty claims. I read the
manuscript, the supplementary methods, `src/bpdrift/rules.py`, and the figure/table legends
in the kit. All DOIs below were resolved against Crossref or the DOI handle system during
this review; none is invented. Default stance per the kit README is reject unless the paper
proves otherwise.

Summary judgement up front: this is an unusually candid manuscript. By its own account **no
real-data contrast survived correction**, every registered hypothesis (RQ2 censored
likelihood on bAcc; RQ3 breakpoint editions; RQ4 superiority over comparators) failed, the
headline analyses were added post hoc, and both test sets were evaluated before correction.
A primary-research article that establishes no positive finding must rest its claim to
publication on the **novelty of the approach**. That is exactly where the paper is weakest:
the one would-be-novel methodological contribution — an interval-censored / AFT likelihood
for predicting MICs from genomes and for estimating determinant effects — is substantially
pre-empted by work the authors themselves cite (Shuaibu 2026; Lipworth 2025) and by work
they miss (Toussaint 2026; CABBAGE/Dickens 2025). The residual novelty is a framing and an
inference scheme around a set of null results. That is not enough.

---

## 1. Closest prior art found

**Shuaibu (2026), Zenodo, doi:10.5281/zenodo.23279195** — *"Censored MIC values require a
censored likelihood: data, code and results."* I resolved the DOI (handle record points to
`zenodo.org/doi/10.5281/zenodo.23279195`) and recovered the deposit description through
indexed search. It compares **four treatments of censored MICs — bound substitution,
discarding, dichotomising, and an interval-censored likelihood — fitted with a
gradient-boosted accelerated-failure-time (AFT) learner**, on **77,382 laboratory MIC
readings for 41 antibiotics across 5,584 *Klebsiella pneumoniae* genomes from BV-BRC, 76.6%
censored**, scored against an intercept-only null by held-out interval-censored Gaussian
log-likelihood. This is the manuscript's central method (XGBoost AFT, `≤x`→x / `>x`→2x
collapse, discard, interval likelihood) on the same problem. The manuscript cites it (ref
Shuaibu 2026) but describes it as "a recent non-peer-reviewed deposit … whose accompanying
manuscript we could not access." **This is the single most important prior-art fact in the
review and it directly undercuts the paper's novelty sentence** (see §2.1).

**Lipworth et al. (2025), The Lancet Microbe 6:101183, doi:10.1016/j.lanmic.2025.101183**
(preprint doi:10.1101/2024.05.15.24307162). Uses **multivariable interval regression** to
estimate the **change in MIC associated with acquisition of genes/mutations in the NCBI
AMRFinder database**, with and without population-structure adjustment, in 2,875 *E. coli*
isolates, then predicts MIC and S/R by leave-one-out CV and reports performance "comparable
to or better than … machine learning models." The manuscript cites it only as the source of
its "L2-penalised linear interval-censored Gaussian regression" comparator, but it is far
more than a comparator: it is **direct prior art for the paper's determinant-effect
contribution** (interval likelihood → attenuation-free effect estimates for AMRFinder
determinants). The manuscript's "estimates of what determinants do … against a known truth"
is an incremental simulation layer on top of exactly this.

**Toussaint, Hellewell, Mäklin, Horsfield, Lees (2026), bioRxiv,
doi:10.64898/2026.09.24.754083.** Bayesian bacterial GWAS that represents **MICs as censored
ordered intervals** rather than binary/continuous, recovers resistance variants, and
**"can improve balanced accuracy for MIC prediction compared to a proportional-effects
model."** The manuscript cites it (Toussaint et al., 2026) but only in passing in the
Discussion; it is substantive prior art that the censored-interval representation improves
*categorical prediction* — one of the manuscript's own stated open questions.

**Kulkarni et al. (2026), Nature Communications 17:5667,
doi:10.1038/s41467-026-72225-x.** CNNs trained on standardised-plate MICs with a loss that
penalises predictions only outside each reading's concentration interval (i.e. a
censoring-aware / interval loss) reaching diagnostic-grade accuracy. Cited and fairly
characterised as single-organism/single-plate, but it is prior art that an interval-aware
loss helps genome→MIC prediction.

**Batisti Biffignandi et al. (2024), Microbial Genomics 10:001222,
doi:10.1099/mgen.0.001222.** Explicitly frames *K. pneumoniae* MICs as left- and
right-censored and compares MIC encodings. Cited; fairly characterised as single-species.

**Hu et al. (2024), Briefings in Bioinformatics 25:bbae206, doi:10.1093/bib/bbae206.**
Benchmark of four ML methods vs the rule-based ResFinder across 78 species–antibiotic
datasets with random, phylogeny-aware and homology-aware splits; finds **ML excels on
closely related strains while the rule excels on divergent genomes.** This is prior art for
the manuscript's headline §3.5 result ("learners fell below the rule on isolates independent
of training") — the manuscript presents that pattern as a finding, but it is an already
published and well-known phenomenon. Cited, but not credited for this specific point.

**Aselstyne et al. (2026), bioRxiv, doi:10.64898/2026.06.28.734076.** Relabels NCBI AST
isolates under current CLSI MIC breakpoints, reporting **up to 19% label swap and 56% data
enlargement**, and compares random vs phylogeny-aware splits. This is prior art for the
manuscript's §3.1 breakpoint audit and for the whole "deposited categories reflect the
depositor's breakpoint edition" motivation. Cited.

**Not cited — should be: Dickens et al. (2025), "A comprehensive AMR genotype–phenotype
database (CABBAGE)," bioRxiv, doi:10.1101/2025.11.12.688105** (EMBL-EBI AMR portal,
`ebi.ac.uk/amr`). A unified genotype–phenotype resource of >170,000 isolates / ~1.7M
genome–phenotype pairs sourced from NCBI antibiograms, NARMS, PATRIC/BV-BRC etc., annotated
with **AMRFinderPlus**, explicitly built to support "benchmarks of genotype-to-phenotype
predictive methods." Posted 13 Nov 2025, well before this v9. Its existence materially
weakens the manuscript's implicit framing that linking NCBI antibiograms to AMRFinderPlus
genotypes across species is itself a contribution, and it is the natural shared benchmark the
paper should situate against. **Omission is a genuine prior-art gap.**

Also relevant and uncited for context: **Yang, Su & Wu (2023), Frontiers in Genetics
14:1054032, doi:10.3389/fgene.2023.1054032** (predict MIC directly, explicitly to avoid
breakpoint revisions — the manuscript's RQ3 motivation, already in the literature); and the
AMRrules / ESGEM-AMR interpretive-rules effort and the **AMRgen** R package
(`interpretamr`/`amrverse`, 2024–2025), which formalise exactly the "catalogue subclass →
drug, excluding intrinsic genes, wildtype/non-wildtype" logic the manuscript reinvents in
`src/bpdrift/rules.py` and calls "our own mapping."

---

## 2. Novelty claims checked one by one

### 2.1 "What has not been tested is when the censored likelihood helps … across species, with censoring separated from sample size and laboratory, and against a known truth" (Intro, lines 14, 18)
**Largely not novel; overstated.** The core comparison (interval likelihood vs
substitution/discard/dichotomise, gradient-boosted AFT) is **Shuaibu 2026**. The
determinant-effect / attenuation question is **Lipworth 2025** (interval regression on
AMRFinder determinants) and the attenuation itself is textbook (Greene 1981; Helsel 2006;
Hammel 2003 — all cited). What is genuinely new is only the *bundling*: multi-species pooling,
the explicit size-/laboratory-matched decomposition, and a simulation with a no-fit truth.
The sentence "what has not been tested is …" claims a gap that Shuaibu and Lipworth already
occupy on the two quantities that matter most (categories and determinant effects). The
manuscript's self-defence ("across species … separated from sample size and laboratory") is
real but thin, and — critically — **every one of these analyses returned a null or
not-established result**, so the novel framing delivers no novel knowledge. Severity: MAJOR.

Compounding this: the manuscript cites Shuaibu but states it "could not access" the
accompanying manuscript and so cites "only as described in the deposit record." The deposit
record itself already discloses the method, data scale and scoring; a reader cannot tell from
the manuscript how much of the present design was anticipated. Given that Shuaibu covers the
same AFT/interval-likelihood/collapse/discard/dichotomise comparison, the paper owes a direct,
explicit differentiation (species count, metric set, inference), not a one-line brush-off.

### 2.2 "The paper contributes a censoring and breakpoint audit of public genome–MIC data" (Intro, line 18; §3.1)
**Incremental.** Censoring of public MIC archives and breakpoint-edition relabelling are
established: VanOeffelen 2021 (cited), Aselstyne 2026 (cited; 19% label swap), Sallam 2025
(cited; "breakpoint drift"), and CABBAGE/Dickens 2025 (uncited). The specific numbers
(58% censored; 2.8% deposited-vs-reinterpreted disagreement) are new descriptive statistics
for this particular linkage, but a descriptive audit that overlaps three cited works plus one
uncited database is a minor contribution, not a headline. Severity: MODERATE.

### 2.3 Interval-aware vs exact essential agreement as a reporting point (§3.3, Discussion)
**Modestly novel and the most defensible contribution.** The demonstration that interval-aware
and exact EA rank models in opposite directions on censored public data, and the
constant-predictor baseline, is a useful reporting caution I did not find stated this crisply
elsewhere (Humphries 2018 defines on/off-scale EA but not this inversion on genome-predicted
MICs). It is a methods/reporting note, not a finding. Severity: not an issue; credit where due.

### 2.4 Catalogue-hierarchical determinant representation (§2.6, §3.6; Fig 5, Table 7)
**Not novel and the registered confirmation failed.** Gene-family/hierarchical features are
Kim et al. 2020 (VAMPr; cited) and the subclass→drug interpretive layer is the AMRrules/AMRgen
programme (uncited). The manuscript concedes the feature was test-informed and its fresh-task
confirmation failed (+0.006, CI crossing zero; non-inferiority not shown). Presenting it at all
as a candidate contribution, against uncited prior art doing the same thing, is a novelty
overreach even though the authors ultimately do not recommend it. Severity: MODERATE.

### 2.5 "Learners did not beat the AMRFinderPlus rule and fell below it on isolates independent of training" (§3.5)
**The pattern is prior art.** Hu et al. 2024 already show rules beat ML on divergent genomes
and ML wins on related strains; Pesesky 2016 (cited) shows rule/ML parity. The manuscript's
contribution is to quantify it on this specific pooled dataset with a submitter-independent
subset — worth reporting, but it is confirmation of a known effect, not a novel discovery, and
the comparator rule is **the authors' own test-informed re-coding** (`rules.py`,
intrinsic-gene exclusion added after test results were seen), which further blunts any novelty
claim. Severity: MINOR (novelty lens; the leakage/test-informed-comparator issues are other
reviewers' remit).

### 2.6 "Multi-laboratory comparison … with genus-level inference" (Intro, line 18)
**Methodologically distinctive, but it is an inference choice adopted post hoc after results
were seen (Deviation D15), over six non-independent genera, and underpowered by the authors'
own minimum-detectable-effect calculation.** A novel-but-underpowered inference scheme wrapped
around null results is not a scientific contribution of substance. Severity: folded into the
overall recommendation rather than scored separately here.

---

## 3. Check against REVIEW/real_reviewer_patterns.md

The pattern catalogue flags **H3 (novelty not articulated / prior work not adequately
addressed)** as a recurring real-reviewer criticism (sources 12, 13, 17, 26). This manuscript
triggers H3 squarely: the single closest precedent (Shuaibu 2026) is dismissed in a
parenthesis, the closest determinant-effect precedent (Lipworth 2025) is demoted to a
comparator, and the most relevant shared resource (CABBAGE 2025) is absent. Pattern **D1/D3**
(rule-based and prior-method baselines; is ML even needed?) is, ironically, answered by the
paper's own result that ML does not beat the rule — which for a novelty reviewer means the
paper demonstrates its own method is unnecessary on these data, removing the practical
justification for the new approach. **A1** (censoring/breakpoint handling) is handled well and
is the paper's genuine strength, but handling a known problem carefully is rigour, not novelty.

---

## 4. Were real references invented? Reference integrity spot-check
I verified via Crossref/DOI-handle: Shuaibu 2026 (handle resolves), Lipworth 2025
(10.1016/j.lanmic.2025.101183), Toussaint 2026 (10.64898/2026.09.24.754083), Kulkarni 2026
(10.1038/s41467-026-72225-x), Aselstyne 2026 (10.64898/2026.06.28.734076), Gerada 2026
(10.1038/s44259-026-00217-4, npj Antimicrobials and Resistance — resolves; note it is 762
clinical *E. coli*, k-mer/segment-based, not a censored-likelihood method, so the manuscript's
grouping of it under "treated MICs as numbers … without a censored likelihood" is accurate),
Holt 2026 (10.1038/s44259-026-00278-5), Elseifi 2026 (10.1128/msphere.00647-26), Batisti
Biffignandi 2024, Hu 2024, VanOeffelen 2021, Yu 2025 (10.1371/journal.pbio.3003539), Sallam
2025. All resolve to the titles/venues as cited. I found **no fabricated reference** in the
material I checked. This is to the authors' credit and consistent with the AI-generated-and-
Crossref-checked workflow declared in the Generative AI Statement.

---

## 5. What previous reviewers appear to have missed
1. **The Shuaibu 2026 deposit is a near-complete methodological scoop of the core
   contribution, not a peripheral citation.** Same learner (gradient-boosted AFT), same four
   censoring treatments, same data family (public genome–MIC). Earlier reviewers accepted the
   "we could not access the accompanying manuscript" framing; a novelty reviewer must treat the
   *deposited method itself* as prior art, which it is, and demand explicit differentiation.
2. **Lipworth 2025 is direct prior art for the determinant-effect strand, not merely a
   comparator.** The paper's attenuation/interval-likelihood determinant story is an
   incremental simulation on an already-published interval-regression-on-AMRFinder result.
3. **CABBAGE (Dickens 2025) is missing** — the field now has a dedicated cross-species
   AMRFinderPlus genotype–phenotype benchmark resource that this paper neither cites nor
   benchmarks against.
4. **The §3.5 "rule beats learners on divergent isolates" result is Hu 2024, restated.**
5. The paper's novelty claim survives only because all its tests returned nulls — i.e. the
   "novel" questions were asked but not answered, so there is no novel *result* to protect.

---

## Recommendation

**Reject.**

Rationale: For a primary-research article, publishability turns on delivering either a novel,
verified result or a clearly novel method. This manuscript delivers neither. By its own
account no contrast is established after correction and every registered hypothesis failed, so
there is no positive scientific finding to carry it. Its sole candidate methodological novelty
— an interval-censored/AFT likelihood for genome→MIC prediction and for determinant-effect
estimation — is substantially anticipated by Shuaibu 2026 (same AFT/interval-likelihood/
collapse/discard/dichotomise comparison on public *K. pneumoniae* MICs), Lipworth 2025
(interval regression on AMRFinder determinants, with prediction "comparable to or better than"
ML), Toussaint 2026 (censored-interval MIC representation improving balanced accuracy), and
Kulkarni 2026 (interval loss for genome→MIC); the breakpoint audit overlaps Aselstyne 2026 and
Sallam 2025; the hierarchical features are Kim 2020 / AMRrules; and the rule-beats-learners
pattern is Hu 2024. The relevant cross-species benchmark resource (CABBAGE/Dickens 2025) is not
even cited. The genuine strengths — the censoring/EA reporting discipline, the honest negative
reporting, the clean reference integrity, and the careful inference framework — are real but
amount to a rigorous *null-result methods note*, not a novel contribution warranting a research
article in this venue. The work would be defensible as a registered-report-style negative study
or a methods/reporting commentary that foregrounds, rather than brackets, Shuaibu 2026 and
Lipworth 2025 and benchmarks against CABBAGE — but as submitted its novelty claims are
overstated relative to retrievable prior art, and the contribution does not clear the bar.
Given the kit's default-reject stance and the depth of prior-art overlap, I cannot recommend
major revision in place of rejection: no revision can manufacture the missing novel result, and
the honest reframing required would change the paper's category.
