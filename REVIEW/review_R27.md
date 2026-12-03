# Review R27 — Associate Editor report
Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy
Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (kit v3)
Materials read: REVIEW/kit/README.md, manuscript.md, Final_Manuscript.pdf (text extracted, 30 pp.), Tables 1–7 and S3/S4/S7, Figure 3 (inspected), REVIEW/real_reviewer_patterns.md, experiments/PREREGISTRATION.md, scripts/a3_statistics.py, scripts/a3_traincv.py, results/*.json|csv (task_level_v2.csv, a3/statistics_a3.json, a3/e1_contrasts.csv, a3/e2_task_level.csv, a3/e9_family_level.csv, audit_rq1.json, error_analysis_aft_xgb_v2.json, subgroup_human_v2.csv, shap_top10_aft_hier_v2.csv, test_access_log.csv, a3/rescore_subsets.json). No test-set evaluation was run; only committed results were re-analysed.

## 1. Summary of claims
1. Public NCBI genome–MIC data (30,444 isolates, 417,895 MICs) are 58% censored and 2.8% of deposited calls disagree with 2026 re-interpretation.
2. Discarding censored training records costs 0.187 bAcc (locked test); in a size-matched control "sample size explained 74% of this loss and the censored labels themselves 0.055".
3. An interval-censored (XGBoost AFT) likelihood does not change bAcc relative to collapsing censored values (+0.019, CI −0.002 to +0.043); in controlled re-censoring it improves categorical calls under right/two-sided censoring (up to +0.109) but lowers exact EA in 8/9 scenarios.
4. On exact test MICs no MIC model reliably beats the training-mode constant; interval models are worse than it on the external set (−0.158).
5. Collapsing censored values shrinks estimated determinant MIC shifts by −2.8 dilutions (−3.6 where most carriers are right-censored): "an interval likelihood is the appropriate tool for estimating determinant effects".
6. A corrected AMRFinderPlus class rule matches every learner on bAcc; MIC re-reading under new breakpoints does not beat per-edition classifiers; hierarchical features help post hoc but their registered confirmation failed.

## 2. Overall assessment
The authors have done an unusually transparent job of logging test-set accesses, amendments and deviations, and most numbers I re-computed from the committed results reproduce. Transparency is not the same as a sound paper, however, and this one should not go to external review in its current form.

First, one of the five stated contributions is reported the wrong way round. The size-matched discard control (E2; abstract, Section 3.2, Figure 3B title, Discussion, Conclusion) is interpreted backwards. The result files show that sample size explains about 26% of the discard penalty and the composition of the retained records explains about 74%, the opposite of what the text says (R27-1). The protocol's own registered formula gives the correct answer, but the code and the Methods use its complement, and this deviation is not declared.

Second, the claim that gives the paper its title and its only positive recommendation (the "inference" benefit of the interval likelihood, E9) is measured against interval-regression estimates that are not identified for the families that drive the effect. These estimates reach 18.7 log2 dilutions, about a 400,000-fold MIC shift, for tet(B) in Salmonella. There is no ground truth or simulation to show which estimator is biased (R27-3).

Third, the mandatory back matter is unfinished. The Generative AI statement itself says that "no human verification has taken place". Authors, affiliations, contributions, funding, the repository URL and the DOI are all placeholders (R27-2). On that ground alone the editorial office would return the submission.

Beyond these problems, the registered primary hypotheses (RQ2 on bAcc, RQ3) were not supported. The current narrative was built from amendments made after the test sets had been seen twice. A3 was motivated, per the protocol, by a failed "novelty" gate, which the manuscript does not disclose. The species-cluster inference rests on 7 clusters, and the clinical message for this section's readers is thin: no method approaches CLSI acceptance limits, and on human isolates the learners are below the rule.

I recommend **Reject**, with encouragement to resubmit a substantially re-framed and corrected paper.

## 3. What three real reviewers at this journal would most likely demand
**Reviewer 1 (clinical microbiologist / AST specialist).**
- Report categorical agreement with very major, major and **minor** errors according to CLSI M52 / ISO 20776-2. At present I/SDD is lumped with R in bAcc, and the 46% error rate one dilution above the S breakpoint is largely the I band (R27-7).
- Analyse human clinical isolates as the primary population, or at least prominently: there AFT bAcc is 0.853 against 0.890 for the rule.
- Use ECOFFs, not human clinical breakpoints, for animal, food and environmental isolates (R27-13).
- State plainly that no method is fit for clinical use: only 5 of 53 tasks meet the acceptance limits, and the pooled VME is 7.7%.
- Shorten the paper drastically.

**Reviewer 2 (biostatistician / ML methodologist).**
- Correct the E2 decomposition (R27-1).
- Validate the E9 shift "bias" by simulation with known shifts under re-censoring, and test robustness to the error distribution and to non-identified families (R27-3).
- Replace the 7-cluster percentile bootstrap with a mixed model, or report per species (R27-5).
- Label everything after v1 as exploratory and present the registered primary results first (R27-4).
- Report medians and realised censoring fractions in E1 (R27-6).

**Reviewer 3 (AMR genomics / bioinformatics).**
- Compare against standard genotype-to-phenotype tools (ResFinder/PointFinder phenotype tables, or a published AMRFinderPlus drug mapping) rather than an in-house rule that was corrected after the test set had been seen (R27-10).
- Run a lineage-blocked evaluation and examine the non-specific SHAP features (count of determinants, emrD) (R27-11).
- Address the dependence between "held-out" submitters and training (64% BioProject overlap) (R27-9).
- Give per-isolate AMRFinderPlus software and database versions.
- Explain how the result changes current practice (R27-15).

## 4. Issues
### R27-1 — FATAL — The size-matched discard decomposition (E2) is inverted
- **Location:** Abstract ("sample size explained 74% of this loss and the censored labels themselves 0.055"); Section 2.12 (E2 formula); Section 3.2 paragraph 2 ("so size accounted for 74% … censored records matter mostly by their number"); Figure 3B panel title ("size explains 74%"); Discussion paragraph 1 ("roughly three quarters was explained by the smaller training set; the remaining 0.055 reflects the selective removal of high MICs"); Conclusion ("mostly through the loss of training records").
- **Evidence:** In scripts/a3_traincv.py (lines 105–109), "size_matched" is a random draw of n_exact records from *all* records. It therefore has the same size as the exact-only set and the same composition as the full set (results/a3/e2_task_level.csv: mean n_fit 688.7 for both; prev_fit 0.423 for size_matched against 0.423 for all and 0.487 for exact_only). It follows that:
  - all − size_matched = 0.055 is the pure **size** effect (same composition, different n);
  - size_matched − exact_only = 0.154 (CI 0.106–0.199; statistics_a3.json) is the pure **composition** effect (same n, different composition).

  Size therefore explains 0.055/0.209 = 26%, and composition (keeping censored records) explains 74%. The registered A3 text in PREREGISTRATION.md defines "the share of the discard penalty explained by size = (all − size-matched)/(all − exact-only)", which equals 26%. The code (scripts/a3_statistics.py line 87: `share_size = 1 - s.a.mean()/s.b.mean()`) and Methods 2.12 report the complement under the same label. E1-H2 in the protocol also states that (d) versus (e), the same-n contrast, measures "information in censored labels beyond size". Figure 3B shows the 0.154 green bar directly, under a title that contradicts it. The Section 3.2 heading ("Censored records carry information beyond their number") is correct, but the paragraph beneath it says the opposite.
- **Why it matters:** This is one of the five stated contributions, it appears in the abstract, Discussion and Conclusion, and the practical recommendation it supports is reversed. The correct reading is that censored records matter mainly because of *what* they are (high- and low-MIC isolates selectively missing from exact-only data), and only secondarily because of how many there are. The formula also departs from the registered definition without a declared deviation.
- **Exact fix:** Recompute the share as (all − size_matched)/(all − exact_only) = 0.26 (CI ≈ 0.14–0.36). Rewrite the abstract, Section 3.2, the Figure 3B title, the Discussion and the Conclusion accordingly. Declare the formula error as a deviation and check every downstream sentence, including "most of this loss is a loss of sample size" and "matter mostly by their number".
- **Needs new experiment:** n

### R27-2 — FATAL — Mandatory Frontiers statements incomplete; AI statement declares no human verification
- **Location:** Title page (PDF p.1: "[Author One]", "[Department, Institution…]"); Data Availability ("[REPOSITORY URL]", "[Zenodo DOI]"); Author Contributions and Funding (template placeholders); Generative AI Statement ("[AUTHORS: insert exact model name and version]"; "Until this sentence is completed by the authors, no human verification has taken place").
- **Evidence:** See the manuscript.md back matter and PDF lines 540, 561 and 567.
- **Why it matters:** Frontiers requires named, accountable human authors, a CRediT contribution statement, a funding statement, a data-availability statement with persistent identifiers, and a generative-AI statement in which the authors take responsibility for AI-generated content. The manuscript states that an autonomous agent selected the topic and journal, ran all analyses and wrote the text, and that the "peer review" which drove amendments A2 and A3 was generated by the same system. A submission explicitly declaring no human verification would be returned by the editorial office before peer review.
- **Exact fix:** Name the authors and affiliations and complete CRediT and funding. Deposit the frozen dataset, splits and code on Zenodo, and cite the DOI. Complete the AI statement with the model and version and an explicit author verification and responsibility statement. Describe the AI-generated review rounds as internal checks, not peer review.
- **Needs new experiment:** n

### R27-3 — MAJOR — The determinant-effect "bias" (E9) is measured against non-identified, implausible interval estimates
- **Location:** Abstract ("−2.8 dilutions … −3.6"); Section 3.4; Figure 3C; Discussion paragraph 3; Conclusion; title ("inform … determinant effects").
- **Evidence:** In results/a3/e9_family_level.csv the interval-likelihood shifts have median 4.3 and maximum 18.7 log2 dilutions. 31 of 155 families exceed 8 dilutions, 18 exceed 10 and 8 exceed 12. Examples (carriers right-censored):

  | Task | Family | Interval shift (log2 dilutions) | Carriers right-censored |
  |---|---|---|---|
  | Salmonella tetracycline | tet(B) | 18.7 | 98% |
  | Salmonella tetracycline | tet(A) | 17.5 | 97% |
  | K. pneumoniae ceftriaxone | blaCTX-M | 15.2 | 92% |
  | Salmonella ampicillin | blaTEM | 13.1 | 98% |

  These amount to 10^4–10^5-fold MIC shifts and are biologically implausible: tet(B) carriers typically have tetracycline MICs of about 32–256 mg/L against a wild-type mode of about 1–2 mg/L. When nearly all carriers lie above the panel, a Gaussian interval model is close to complete separation, and the shift is set by the tail assumption, not by the data. The mean "bias" (−2.78; CI −4.52 to −2.13, strongly asymmetric) and the ≥50%-right-censored subgroup (−3.59) are driven by these families. The median attenuation is −2.10. No ground truth or simulation shows that the interval estimate is less biased than the collapsed one; the authors' own caveat ("read as at least several dilutions") concedes that the point values are not interpretable, yet the abstract quotes them as point values. That the collapsed estimate is bounded by the panel limit is true by construction and needs no data.
- **Why it matters:** This is the paper's only positive recommendation for the censored likelihood and appears in the title. As it stands, the analysis shows that two estimators disagree, not that one of them is biased.
- **Exact fix:**
  1. Simulation with known truth: take exactly measured training MICs, estimate shifts, then re-censor (as in E1) and compare the interval, collapse and exact-only estimators with the uncensored estimate.
  2. Flag and exclude non-identified families (for example, >90% of carriers right-censored), or bound the latent scale (Tobit with an upper plausibility limit, a Bayesian weakly informative prior, or t/logistic errors) and report the sensitivity.
  3. Report the median and trimmed means, and per-family estimates against published MIC distributions (EUCAST MIC database) for a few well-known determinants.
  4. Remove the point magnitudes from the abstract unless they survive steps 1–3.
- **Needs new experiment:** y

### R27-4 — MAJOR — Evidentiary status: failed registered hypotheses, reframed narrative from post-hoc amendments, undisclosed motivation for A3
- **Location:** Sections 1 (last paragraph), 2.11, 2.12 and 3.3; Discussion; PREREGISTRATION.md (Hypothesis, Section 10, Amendment A3 "Why").
- **Evidence:** The registered hypothesis was that the AFT likelihood "uses censored observations correctly" and that its predictions are portable across editions. Under the A3 primary inference, RQ2 on bAcc and RQ3 were not supported, and the A1 confirmation failed. The registered failure rule (Section 10) says the paper would "then report the audit and the negative modelling result". Instead the paper's title, abstract and recommendations now rest on A3 analyses (E1, E2, E9) designed after both test sets had been evaluated twice. PREREGISTRATION.md states that A3 was triggered because "the fresh E.6 rubric scoring of manuscript v2 failed the benchmark gate (interpretability and novelty below the reference set)". The manuscript (Section 2.11) attributes A3 only to "a second cycle of eight simulated reviews". The study ran from 29 November to 2 December 2026 (test_access_log.csv), with 2,675 task–method test accesses.
- **Why it matters:** Readers cannot tell which results are confirmatory. Adding analyses in order to pass a novelty gate is a researcher-degrees-of-freedom problem, even when each amendment was registered before it was run.
- **Exact fix:** Restructure Results so that the registered RQ2 and RQ3 outcomes (null) come first. Label E1, E2, E5, E9 and the PH analyses as exploratory and hypothesis-generating in the title, abstract and conclusions. Disclose the A3 motivation verbatim in Section 2.11. Drop "protocol-registered" from the Conclusion's first sentence, or qualify it.
- **Needs new experiment:** n

### R27-5 — MAJOR — Inference rests on a 7-cluster bootstrap dominated by two species; inconsistent use of decision rules
- **Location:** Section 2.10; Section 3.3 ("RQ2b was formally met"); all "supported" verdicts.
- **Evidence:** Of the 53 tasks, 35 come from E. coli (20) and K. pneumoniae (15). C. jejuni and S. aureus have 2 tasks each and C. coli 3. A two-stage percentile bootstrap over 7 clusters is known to under-cover, and CIs such as [+0.003, +0.067] or [−0.051, −0.001] are labelled "supported" on that basis. Per-species results differ sharply (Table S4: the AFT advantage over censored-as-exact regression is +0.13 in A. baumannii and −0.04 in S. aureus). Separately, RQ2b is declared "formally met" through the superseded task-level Wilcoxon/Holm rule on interval-aware EA (Holm p = 0.002), although A3 made the species-cluster CI primary, and that CI includes zero ([−0.004, +0.057]). Abstract and Discussion use one framework, Section 3.3 the other.
- **Why it matters:** Several "supported" verdicts (E4 +0.028, E6 +0.042 on 11 tasks in 4 species, E1 right 25%) may not survive appropriate small-cluster inference.
- **Exact fix:** Fit a mixed model (task nested in species, with a species random effect, or species fixed effects with a task random effect), or use a wild-cluster or leave-one-species-out jackknife CI. Report per-species estimates for every headline contrast. State one decision framework and apply it throughout; remove "formally met".
- **Needs new experiment:** n

### R27-6 — MAJOR — Controlled re-censoring (E1) is over-summarised and mislabelled
- **Location:** Abstract ("improved susceptibility calls under right and two-sided censoring (up to +0.109)"); Section 3.3 paragraph 2; Figure 3A axis ("fraction of training MICs censored … 10%, 25%, 40%").
- **Evidence:** results/a3/e1_contrasts.csv shows that, because MICs are discrete and censoring was set at quantiles, the realised censored fractions differ from the nominal labels: right 8/22/38%, left 19/28/45%, both 27/42/59%. For interval minus collapse on bAcc, the **median** difference is 0.000 in 6 of 9 scenarios, and +0.014 and +0.047 in two of the others. At right 25%, the scenario cited in the text, mean +0.063 coexists with median 0.000 and 15 wins against 12 losses. At right 40% the CI includes zero ([−0.002, +0.200]), so the right-censoring effect is neither monotone nor established. The claim that E1 "shows why the real-data comparison is near zero" is not tested. Median real-data censoring in the tasks (77%) exceeds the heaviest synthetic scenario, yet the real-data effect is null; the offered explanation (few indeterminate records) is conjecture.
- **Why it matters:** The categorical "benefit" of the likelihood is a few-task tail effect, and the abstract presents it as a general improvement.
- **Exact fix:** Label scenarios by realised fraction, report medians and win/loss counts in the abstract and text, and state that the right-censoring benefit is inconsistent. Remove the "shows why" wording, or add an analysis that matches synthetic censoring to the real censoring position relative to the breakpoint.
- **Needs new experiment:** n

### R27-7 — MAJOR — Clinical relevance for this section is weak, and the categorical endpoint does not follow AST evaluation conventions
- **Location:** Sections 2.9, 3.5 and 3.8; Table 2; Figure 7A/B; Discussion paragraph 4.
- **Evidence:**
  - The primary endpoint lumps CLSI I and SDD with R as "non-susceptible". The error rate is 46% one dilution above the S breakpoint (error_analysis_aft_xgb_v2.json, by_distance dist = 1: 0.463, n = 1,037), which for most drugs is the I category. Under CLSI M52 these would count as minor errors, not VME/ME, and categorical agreement and minor-error rates are not reported.
  - Pooled VME for the AFT model is 7.7% against an acceptance limit of 1.5%; only 5 of 53 tasks meet the limits.
  - In human-source isolates, the population relevant to clinical microbiologists, AFT median bAcc is 0.853 against 0.890 for the rule (subgroup_human_v2.csv). The hierarchical AFT reaches 0.914 there, but those features are unconfirmed.
- **Why it matters:** For clinical microbiologists and AMR researchers the take-home is that none of the learned approaches is usable and the simple rule is as good. The paper's contribution is therefore methodological (how to handle censored MICs), and its clinical message is not developed.
- **Exact fix:** Add three-category CA, mE, ME and VME per CLSI M52 / ISO 20776-2 on stored predictions. Present the human-isolate subgroup in the main text. Add a short section on what these results mean for laboratories that deposit or use genome–MIC data (for example, deposit full panel ranges and avoid truncated reporting), and reconsider whether a genomics or methods journal (Microbial Genomics, Bioinformatics, PLOS Comput Biol) suits it better.
- **Needs new experiment:** n (re-scoring of stored predictions)

### R27-8 — MAJOR — Clarity: the main message is buried under the audit trail
- **Location:** Whole manuscript; Abstract; Sections 2.11–2.12; Tables 2–7.
- **Evidence:**
  - The paper carries 5 research questions (RQ1 unnamed, RQ2a/b, RQ3, RQ4, A1), three amendments, experiments E1–E9 (E8 absent), deviations D1–D11, 7 dense main tables with up to 14 columns of statistics, and 7 figures.
  - The abstract contains 11 numerical claims, and the title makes three claims.
  - Methods mix procedures with study history (test-access counts, interrupted runs).
  - Section 3.3 has to explain why two definitions of EA give opposite rankings.
- **Why it matters:** Frontiers readers will not be able to say what the paper's single main finding is. Reviewers in this section routinely ask for jargon and structure to be simplified (pattern H4).
- **Exact fix:** Choose 2–3 messages: (i) the audit; (ii) keep censored records, for composition and not size (after the R27-1 fix); (iii) the censoring model barely matters for categories and harms exact MICs. Move the study history, all access counts and D-numbers to the Supplement. Reduce the main text to 4–5 display items, and cut Tables 3, 5 and 7 to the primary rows.
- **Needs new experiment:** n

### R27-9 — MODERATE — The "held-out submitter" locked test is not independent of training
- **Location:** Sections 2.5, 3.8 and 4 (limitations).
- **Evidence:** 64.3% of locked-test isolates share a BioProject with training isolates, and 51.5% share a SNP cluster (manuscript_values overlap; leakage audit). Several species' locked tests come mostly from one submitter, which is why E7 drops 2 species. The authors concede that the locked test "resembles internal validation". Yet the locked test is the registered primary set, and several claims (E4 hierarchical classifier versus rule +0.028; E6 +0.042; collapsed models beating the constant on exact EA) hold only there, not on the external set.
- **Why it matters:** Pattern B1/B2/C1: the generalisation claims rest on the weaker split.
- **Exact fix:** Report the external set alongside the locked test in every headline sentence. Explicitly downgrade claims that hold on the locked test only. Add a BioProject-disjoint re-scoring of the locked test (stored predictions).
- **Needs new experiment:** n

### R27-10 — MODERATE — The rule comparator is an in-house mapping corrected after test exposure; no standard tool is compared
- **Location:** Sections 2.7 and 3.5; abstract ("A corrected AMRFinderPlus class rule matched every learner").
- **Evidence:** The rule is the authors' own subclass-to-drug key. It was modified after the v1 test evaluation (intrinsic-gene exclusions; kanamycin, oxacillin and linezolid keys), which raised its mean bAcc from 0.845 to 0.889 (Table S3). AMRFinderPlus itself does not issue S/R calls. No established genotype-to-phenotype predictor (ResFinder 4 / PointFinder phenotype tables, or the curated AMRFinderPlus-to-drug mappings used by NARMS) is evaluated. The catalogue was also curated against surveillance phenotypes that overlap the test data.
- **Why it matters:** Pattern D1/D3: readers need to know how standard practice performs, not an ad hoc rule. The correction runs in the conservative direction for the learners, but it still makes the comparator a test-informed one.
- **Exact fix:** Add ResFinder 4 phenotype predictions (or another published mapping) as a comparator on the same isolates. Describe the rule as "an in-house catalogue-class rule" throughout, including the abstract.
- **Needs new experiment:** y

### R27-11 — MODERATE — Lineage and non-specific features are not addressed beyond SNP-cluster filtering
- **Location:** Section 3.8 last paragraph; Figure 7C.
- **Evidence:** A median 41% of the top-10 SHAP mass falls on determinants not assigned to the drug, and in 17 of 53 tasks the majority does. The "count of determinants" is in the top 10 for 45 tasks. In E. coli gentamicin, emrD (a near-core chromosomal efflux gene, subclass EFFLUX) ranks third with a negative effect (shap_top10_aft_hier_v2.csv), which looks like a lineage or assembly marker. The "relevant" share also counts the R:rule_hit indicator and class-level aggregate nodes, which inflates it.
- **Why it matters:** Pattern B1/F3 (Yu et al. 2025, cited by the authors).
- **Exact fix:** Run an ablation without non-drug determinants and without the count feature. Evaluate within lineage (for example, stratified by MLST/SNP cluster), and recompute the SHAP share excluding aggregate and rule nodes.
- **Needs new experiment:** y

### R27-12 — MODERATE — The exact-EA and constant-predictor findings are stated more favourably than the data
- **Location:** Abstract; Section 3.3 paragraph 4; Discussion.
- **Evidence:** On the locked test the median exact EA of the training-mode constant (0.649) exceeds that of the AFT model (0.613) (Table 2; task_level_v2.csv). The text says interval models "did not reliably beat" the constant. Interval-aware EA counts any beyond-limit prediction as agreeing with a censored reading, which favours a model that predicts extreme values. Its use as a co-primary decision metric for RQ2 is questionable. Exact-EA records are a selected 22% of records.
- **Exact fix:** State that the constant matches or exceeds the interval models on exact EA. Add a symmetric EA variant (for example, a cap of one step beyond the panel limit) and report EA stratified by on-scale and off-scale readings.
- **Needs new experiment:** n

### R27-13 — MODERATE — Human clinical breakpoints applied to animal, food and environmental isolates
- **Location:** Sections 2.4 and 4.
- **Evidence:** The data are dominated by surveillance programmes (Salmonella and Campylobacter mostly from food and animals). The limitation is acknowledged, but no sensitivity analysis is presented. The C. jejuni ciprofloxacin audit result (79% EUCAST disagreement) is likely an ECOFF-versus-clinical-breakpoint artefact.
- **Exact fix:** Re-score categorical metrics for non-human isolates using EUCAST ECOFFs, and interpret the Campylobacter audit accordingly.
- **Needs new experiment:** y (re-scoring with new reference categories)

### R27-14 — MODERATE — Incomplete disclosure of release-run irregularities
- **Location:** Section 2.11.
- **Evidence:** test_access_log.csv shows that the "first release run" was logged under three reasons: 4 accesses, 170 "resumed after thread fix" and 483 "resumed after worker restart". Four task–method pairs were evaluated twice in v1. The manuscript reports only the interruption of A3 re-scoring. The A1 confirmation began at 09:25 UTC, 8 minutes after v1 finished (09:17), even though A1 was supposedly designed after an error analysis of the first run.
- **Exact fix:** Disclose the v1 interruptions and duplicate accesses, and state which v1 predictions informed the A1 design and when (the error analysis must have used partial v1 results).
- **Needs new experiment:** n

### R27-15 — MODERATE — Novelty is limited once R27-1 and R27-3 are corrected
- **Location:** Introduction paragraphs 3–4; Discussion.
- **Evidence:**
  - That discarding censored MICs biases analyses is old (Hammel et al., 2003, acknowledged).
  - Interval regression of determinant effects exists (Lipworth et al., 2025).
  - XGBoost-AFT on censored MICs has been compared (Shuaibu, 2026).
  - Rule ≈ ML is known (Pesesky et al., 2016).

  The remaining new elements are the multi-laboratory scale, the size/composition decomposition (currently inverted) and the E9 comparison (currently not identified).
- **Exact fix:** Articulate the specific advance relative to Batisti Biffignandi 2024 and Shuaibu 2026 in one paragraph, and frame the paper as a benchmark and audit resource.
- **Needs new experiment:** n

### R27-16 — MODERATE — Exact-only and size-matched training sets are tiny in many tasks
- **Location:** Sections 3.2 and 2.12 (E2); Table 4.
- **Evidence:** In e2_task_level.csv, exact-only training folds hold about 22–43 records in several A. baumannii tasks (for example, ciprofloxacin, mean n_fit 22.75). The code skips a fold only when there are fewer than 20 exact records. Hyperparameters tuned on the full data are applied to these near-degenerate fits. Part of the 0.187/0.209 "discard penalty" may reflect fitting failure in a handful of tasks, and the class balance of these sets (prev_fit 0.49 against 0.42) differs.
- **Exact fix:** Report the distribution of n_fit, restrict to tasks with at least 100 exact records as a sensitivity analysis, and show the per-task E2 contrasts.
- **Needs new experiment:** n

### R27-17 — MINOR — Abstract mixes test-set and training-CV quantities
- **Location:** Abstract, sentence 5.
- **Evidence:** The 74% and 0.055 are fractions of the training-CV penalty (0.209), but they are presented as fractions of the locked-test loss (0.187).
- **Exact fix:** Separate the two quantities, or state that the decomposition is from training CV.
- **Needs new experiment:** n

### R27-18 — MINOR — Denominator inconsistency
- **Location:** Sections 2.5 and 2.12 (E7).
- **Evidence:** The manuscript gives 7,924 locked-test isolates, while rescore_subsets.json uses n_locked = 7,926 (the v1 count) for the 13% twin share.
- **Exact fix:** Use the v2 denominator consistently.
- **Needs new experiment:** n

### R27-19 — MINOR — Reference and formatting issues
- **Location:** Reference list; PDF.
- **Evidence:**
  - "Clinical Pharmacology &amp; Therapeutics" contains an HTML entity.
  - Hammel et al. 2003 is a meeting abstract.
  - Tamma et al. 2022 is listed with CID volume 77 (published 2023).
  - Three key comparators are preprints or a non-peer-reviewed Zenodo deposit (Aselstyne 2026, Shuaibu 2026; Sallam 2025 is an opinion piece).
  - The PDF lacks line numbers.
  - Section 3.4 has an unclosed parenthesis ("(CI −4.52 to −2.13; smaller in 143 of 155 families)").
- **Exact fix:** Correct the references, mark preprints, add line numbers and fix the typo.
- **Needs new experiment:** n

### R27-20 — MINOR — The SHAP "drug-relevant share" definition is circular
- **Location:** Section 3.8; Figure 7C.
- **Evidence:** R:rule_hit (the rule's call) and subclass and class aggregates (for example, "S:GENTAMICIN") count as "determinants whose subclass covers the drug". Rank-1 features are the rule hit in 32% of tasks.
- **Exact fix:** Report the share for allele and gene-family nodes only, with the rule indicator and aggregates shown separately.
- **Needs new experiment:** n

### R27-21 — MINOR — Numbering and omitted registered analyses
- **Location:** Sections 1, 2.11 and 2.12.
- **Evidence:** RQ1 and RQ5 are not named as such. There is no E8. The registered learning curve is not reported (D5), and the registered SHAP-versus-published-effects comparison was not done (D6), although it would directly support E9.
- **Exact fix:** Renumber, and either report the learning curve in the Supplement or explain why it is uninformative. Carry out D6, which is the natural external check for R27-3.
- **Needs new experiment:** n

### R27-22 — MINOR — Audit CIs over records understate uncertainty
- **Location:** Section 3.1 ("2.8% … 95% CI 2.7%–2.8%").
- **Evidence:** D9 acknowledges a record-level bootstrap. The CI is far too narrow given clustering by submitter.
- **Exact fix:** Bootstrap over submitters, or drop the CI.
- **Needs new experiment:** n

## 5. Spot-check of headline numbers against results files
| # | Claim (manuscript) | Source checked | Result |
|---|---|---|---|
| 1 | 30,444 isolates; 417,895 records; 58.0% censored (39.0% ≤, 18.9% >) | results/audit_rq1.json | Matches (0.5796, 0.3902, 0.1894) |
| 2 | 254,803 comparable calls, 2.8% disagree | audit_rq1.json | Matches (0.0275) |
| 3 | Discard penalty 0.187 (CI 0.113–0.245), 46/53 | Own recomputation from task_level_v2.csv (cluster bootstrap) | 0.187 [0.116, 0.242], 46/4 — matches |
| 4 | AFT − censored-as-exact regression +0.019 (CI −0.002 to +0.043), 30/19 | Own recomputation | 0.019 [−0.002, 0.042], 30/19 — matches |
| 5 | AFT − rule −0.015, 22/30; rule mean 0.889 | Own recomputation | −0.015, 22/30; 0.889 — matches |
| 6 | Median bAcc 0.911 (AFT), 0.655 (dropped) | Own recomputation | Matches |
| 7 | Exact EA, AFT − constant: locked −0.048, external −0.158 | Own recomputation / Table 4 | Locked −0.048 matches; external −0.154 (50 tasks) against −0.158 (49 tasks, re-scoring subset) — minor |
| 8 | Size explains 74% of the discard penalty | a3/statistics_a3.json + code | The number is reproduced, but the **interpretation is inverted** (R27-1); the registered formula gives 26% |
| 9 | E1 both 40% +0.109 (CI +0.054 to +0.216) | a3/e1_contrasts.csv | Matches; median only +0.047; realised fraction 59% (R27-6) |
| 10 | E9 −2.78 (CI −4.52 to −2.13), 143/155; ≥50% right-censored −3.59 | a3/e9_family_level.csv, statistics | Matches; driven by interval shifts up to 18.7 dilutions (R27-3) |
| 11 | 67% of errors within one dilution; 46% at +1 step; 0.4% at −2 | error_analysis_aft_xgb_v2.json | Matches (0.669, 0.463, 0.0038) |
| 12 | Human-source median bAcc 0.853 (AFT) / 0.890 (rule) against 0.930 / 0.930 | subgroup_human_v2.csv | Matches |
| 13 | 2,675 accesses (657/260/212/212/1,287/44/3) | test_access_log.csv | Totals match; v1 consists of three resumed segments and 4 duplicate pairs, not disclosed (R27-14) |
| 14 | 64% BioProject / 52% SNP-cluster overlap; 1,031 twins (13%) | manuscript_values overlap; rescore_subsets.json | Matches; denominator 7,926 against 7,924 (R27-18) |
| 15 | SHAP median 59%, 17/53 below half, count feature in 45 tasks (rank 4) | manuscript_values shap; shap_top10 csv | Matches; definition issue (R27-20) |
| 16 | 5 of 53 tasks meet VME ≤1.5% and ME ≤3% (AFT), 8 for the rule | task_level_v2.csv (vme_std/me_std) | Matches |

Thirteen of the sixteen checks reproduce exactly. In two (7, 14) the difference comes from a subset or denominator. In one (8) the number is right and the claim built on it is wrong.

## 6. Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring / breakpoint editions | Addressed | A strength: intervals, editions and versioned breakpoints are explicit. ECOFF use for non-human isolates is missing (R27-13) |
| A2 class imbalance / minority recall | Partly | bAcc, VME and ME reported; I lumped with R and no minor errors (R27-7) |
| A3 phenotype heterogeneity | Partly | Platform shares reported but not modelled; panel limits described |
| A4 per-class sample sizes | Partly | Table 1 is per species; per-task R/S counts only in Table S2. Tiny exact-only sets (R27-16) |
| B1 lineage | Partly | SNP-cluster-disjoint subset and one-per-cluster E9 sensitivity; SHAP shows non-specific features (R27-11) |
| B2 leakage / duplicates | Partly | Twins removed in E7; BioProject overlap 64% (R27-9) |
| B3 site confounding | Partly | Per-submitter spread reported (range up to 0.52), not explained |
| C1 external validation | Addressed but weak | The external set is the stronger split, yet the locked test is primary (R27-9) |
| C2 metrics beyond accuracy | Addressed | ECE, EA, VME and ME; no MCC, no CA/mE |
| C3 uncertainty | Addressed but unreliable | 7-cluster bootstrap (R27-5) |
| C4 split / CV / tuning documented | Addressed | Table S1, grouped CV |
| C5 overfitting p≫n | Partly | Small exact-only fits (R27-16) |
| C6 multiple testing | Addressed | Holm within families, secondary |
| D1 rule baseline | Addressed but in-house | R27-10 |
| D2 null model | Addressed | The constant beats the interval models on exact EA (R27-12) |
| D3 prior tools | Not addressed | No ResFinder or published-pipeline comparison (R27-10) |
| E1 representativeness | Partly | Surveillance dominance acknowledged |
| E2 sampling bias | Partly | Acknowledged, not probed |
| E3 temporal drift | Partly | The external set is by submission date and conflated with collection date |
| F1 interpretability | Partly | SHAP shares only; D6 comparison not done (R27-21) |
| F2 overstated mechanism | **Not met** | E2 inverted, E9 magnitudes unidentified, E1 "shows why" (R27-1, -3, -6) |
| F3 lineage markers | Partly | R27-11 |
| G1 data deposited | Not met at submission | URL and DOI are placeholders (R27-2); data are committed in the repository |
| G2 versions pinned | Addressed | Database 2026-10-29.1, AMR package commit; per-isolate PD AMRFinderPlus versions not reported |
| G3 environment | Addressed | Versions listed, Makefile |
| H1 TRIPOD-style reporting | Partly | No flow diagram of exclusions with counts at each stage in the main text |
| H2 clinical overstatement | Mostly fine | Appropriately cautious; clinical message thin (R27-7) |
| H3 novelty | Weak | R27-15 |
| H4 clarity | **Not met** | R27-8 |
| H5 figures | Partly | Figure 3B title states the inverted conclusion; dense panels |

## 7. Scores (1–10)
| Dimension | Score | Basis |
|---|---|---|
| Novelty | 3 | Main new elements are inverted (E2) or unidentified (E9); the remaining findings largely confirm known results |
| Rigour | 3 | Inverted decomposition, an extrapolated effect "bias", post-hoc reframing after repeated test exposure. Access logging is exemplary |
| Statistics | 3 | 7-cluster bootstrap, mixed decision frameworks, means driven by tails |
| Reproducibility | 7 | Code, frozen data, per-seed results and access log are present; DOI missing |
| Clarity | 3 | Audit-trail-heavy; three-claim title; 11-number abstract |
| Journal fit | 4 | Methodological and statistical rather than antimicrobial or clinical; no clinically usable result for this section's readers |

## 8. Recommendation
**Reject** (resubmission of a substantially re-framed and corrected manuscript could be considered).

Issue counts: **FATAL 2, MAJOR 6, MODERATE 8, MINOR 6** (22 in total; 14 MAJOR+MODERATE). New experiments are needed for R27-3, R27-10, R27-11 and R27-13. Most other issues can be fixed by re-analysing committed results and rewriting.

Minimum for reconsideration: correct E2 throughout; validate or withdraw the E9 magnitudes with a known-truth simulation; complete all mandatory statements, including a genuine human verification and responsibility statement; reframe the paper as exploratory, with the registered null results first; use small-cluster-appropriate inference; add CLSI M52-style categorical agreement and minor-error reporting and a standard-tool comparator.
