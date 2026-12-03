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
