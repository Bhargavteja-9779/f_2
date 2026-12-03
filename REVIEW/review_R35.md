# Review R35: Associate Editor, Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy)

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (kit v3)

**Materials examined:** manuscript.md, Tables 1–7 and S1–S8, Figures 3 and 7 (inspected), Supplementary Material (text extracted), experiments/PREREGISTRATION.md, scripts/a3_statistics.py, src/bpdrift/models.py (majority predictor), results/a3/statistics_a3.json, results/audit_rq1_by_task.csv, data/splits/task_selection.csv, and the git history of the protocol file. Per the kit rules, I did not open STATE/, benchmark/, earlier reviews, responses or issue files.

## Editor's summary

The authors linked 30,444 NCBI isolates with MICs to AMRFinderPlus genotypes. They compared ways of handling censored MICs (discard, collapse to exact values, interval likelihood) across 53 species–drug tasks and evaluated on held-out submitters and on later submissions. Over six amendments they added training-set experiments to explain the results. The data engineering is substantial and the reporting is unusually candid: failed hypotheses, test-set accesses and post hoc analyses are all disclosed. The code and frozen data look reproducible.

The question I asked was whether this would survive review in this section. In its current form it would not.

1. **The submission is not accountable.** The Generative AI statement says that no human has verified the work. Authorship, contributions, funding and data DOIs are placeholders.
2. **No confirmatory claim remains.** Every registered confirmatory hypothesis that bears on the title failed or could not be tested. The analyses that now carry the title were added afterwards, and the paper says why: an internal benchmark rated the earlier versions low on novelty. The paper should therefore be presented as exploratory, but its title, section headings and recommendations are written as findings.
3. **The surviving positive results are expected or near-tautological.** Discarding records that are selected on the outcome loses the resistant isolates. Collapsing "> x" to 2x below the breakpoint mislabels resistant isolates. Neither result tells clinical microbiology or AMR surveillance readers something they can act on.
4. **The practical answer for readers is a negative one.** No learner beats a rule-based AMRFinderPlus call. Very-major-error rates are high. Variation between laboratories is about five times larger than the differences between methods.

Earlier reviewers concentrated on leakage and corrections, which the authors have addressed in detail. They appear to have missed several problems:
- a registered hypothesis (E1-H1) that failed in the opposite direction and is not reported (R35-3);
- a "confirmed" claim that its own numbers do not support (R35-4);
- a statement in the Abstract and Conclusion that Table 4 contradicts (R35-9);
- a degenerate task with balanced accuracy 0.500 that is never mentioned (R35-10);
- an artefact in the breakpoint audit (R35-12);
- unexplained large discrepancies in Figure 3C (R35-7).

## Issues

### R35-1: FATAL. The submission has no accountable human authors and no human verification
- **Location:** Back matter (Generative AI statement, Author Contributions, Funding, Data Availability).
- **Evidence:**
  - The Generative AI statement ends: "Until this sentence is completed by the authors, no human verification has taken place."
  - It also says that an autonomous agent "selected the journal and topic … drafted the text".
  - Author Contributions and Funding are template placeholders.
  - The repository URL and the Zenodo DOI are "[REPOSITORY URL]" and "[Zenodo DOI]".
  - The model name is a placeholder.
- **Why it matters:** Frontiers requires named human authors who take responsibility for the content, and it does not accept an AI system as an author. A handling editor cannot send out a manuscript whose own declaration says nobody has checked it. Data availability cannot be judged without a persistent identifier.
- **Fix:** Named authors must:
  - complete the verification statement and the CRediT roles;
  - give the real model name and version;
  - deposit the frozen dataset and code under a real DOI and cite it.
- **New experiment:** No.

### R35-2: MAJOR. The paper is exploratory but presents its results as findings
- **Location:** Title; Abstract; Section 2.11; Conclusion; experiments/PREREGISTRATION.md.
- **Evidence:**
  - Registered RQ2 on balanced accuracy was not supported. RQ3 was not supported. The A1 confirmation failed in both its untouched and its corrected evaluation.
  - A5-H1 could not be tested (D14), A6-H2 was not shown and E1-H1 failed (see R35-3).
  - Section 2.11 says that A1, A3 and A4 were motivated by "an internal benchmark … which rated the earlier versions below that set on novelty". It also says the analyses that now carry the title were added after RQ2 and RQ3 failed.
  - The corrected rule and the hierarchical features were both designed after test results had been seen.
  - The "registration" is a file in the authors' own git repository. PREREGISTRATION.md line 3 says "timestamp = proof", and tag pushes were blocked. There is no third-party registry such as OSF.
  - Six amendments were made between 30 November and 3 December 2026.
- **Why it matters:** The many "registered before run" statements give a confirmatory appearance that the design does not support. Choosing analyses for perceived novelty after the main tests failed is a garden of forking paths, even when disclosed. Readers of the title will take "inform susceptibility calls and determinant effects" as established.
- **Fix:**
  - Re-label the whole study as exploratory and hypothesis-generating.
  - Give it a neutral title.
  - Open the Abstract with the registered outcomes (RQ2 on balanced accuracy, RQ3 and A1 failed) before the post hoc findings.
  - Stop calling the amendments "registered" unless they were lodged with a third party.
  - Any confirmation must be lodged with a third party (OSF) and run on genuinely new data: NCBI submissions after the freeze date, or an independent collection.
- **New experiment:** Yes, for any confirmatory claim.

### R35-3: MAJOR. A failed registered hypothesis (E1-H1) is not reported
- **Location:** Section 3.3; Table 4; PREREGISTRATION.md section on E1.
- **Evidence:**
  - E1-H1 was registered as: "the interval likelihood's advantage over (b) grows with f and is larger for right than left censoring". The registered dose–response is computed on exact EA (scripts/a3_statistics.py).
  - results/a3/statistics_a3.json reports Spearman ρ of −0.24 (both sides, p 0.020), −0.30 (left, p 0.003) and −0.29 (right, p 0.004). The advantage therefore shrinks significantly as censoring increases, which is the opposite of the prediction.
  - The manuscript never states this outcome. Instead it introduces S2, a stratification by limit position registered after E1 results were known, and says that "what decided the gain was … not how much was censored".
- **Why it matters:** This is selective reporting of a registered primary hypothesis of the A3 experiment, which is the experiment the paper now calls central.
- **Fix:**
  - State E1-H1 and its result (with ρ, CI and direction) in Section 3.3 and in Table 4.
  - Label S2 as a post hoc stratification chosen after E1 was seen.
- **New experiment:** No.

### R35-4: MAJOR. The breakpoint-straddling mechanism is near-tautological, not supported by the authors' own criterion, and over-described as "confirmed"
- **Location:** Abstract; heading and text of Section 3.3; Discussion paragraph 2; Conclusion.
- **Evidence:**
  - The gain of +0.143 in straddling folds has a species-level sign-flip p of 0.062. For A5 the authors' own rule requires both CI exclusion and sign-flip p < 0.05, so this result fails it.
  - The straddling stratum is defined by a right limit with 2^U < S. In that setting the collapse maps every "> x" reading to a value at or below the breakpoint, so it is guaranteed to turn censored resistant isolates into susceptible labels. The experiment demonstrates arithmetic, not an empirical property of public data.
  - The real-data natural experiment (A5) excluded all 9 straddling cells. Its exploratory relaxation rests on 3 cells, all in E. coli.
  - The text says that fitting both treatments with the same configuration "confirmed this on the real censoring". One configuration gave +0.028 (species p 0.062). The other gave +0.001.
  - The Section 3.3 heading states the mechanism as fact.
- **Why it matters:** This is the paper's main mechanistic claim, and its real-data support is nil.
- **Fix:**
  - Remove "confirmed".
  - Retitle Section 3.3 as a hypothesis.
  - Explain in the Abstract that the result follows from how the collapse is defined.
  - Test the claim on real tasks where panel limits do straddle the breakpoint. The best examples are excluded by the task rules (see R35-11): Salmonella ciprofloxacin after the 2012 breakpoint change, E. coli amikacin after 2023, and piperacillin–tazobactam after 2022. Use a pre-specified, third-party-registered analysis.
- **New experiment:** Yes.

### R35-5: MAJOR. The headline result rests on a straw-man comparator, and the title misreads it
- **Location:** Title; Abstract; Section 3.2; Discussion paragraph 1; Recommendations.
- **Evidence:**
  - The exact-only training set is selected on the outcome: an MIC that the panel resolved. In the median task it contains 22% of records, and right-censored readings are mostly the resistant isolates. A loss of 0.187 is therefore expected, and the authors note that this has been known since Hammel et al. (2003).
  - The realistic comparator keeps every isolate as a category: the CLSI 2026 binary classifier. It is not different from the AFT model (Table 5), and the AFT model is not non-inferior to it at the training-prevalence threshold (−0.032).
  - The useful information in censored records is therefore the category they imply, not anything a censored MIC model extracts.
  - No study is cited that discards censored records for susceptibility prediction.
- **Why it matters:** The title ("Censored MICs inform susceptibility calls") and the first recommendation give clinical readers advice that nobody disputes. That inflates the paper's apparent contribution.
- **Fix:**
  - Cite published genome-to-MIC pipelines that discard censored data, or drop the framing.
  - Put the comparison against the category-based classifier forward as the relevant one.
  - Retitle the paper.
- **New experiment:** No.

### R35-6: MAJOR. Cluster inference with seven unbalanced, non-independent species
- **Location:** Section 2.10; Tables 3–7; scripts/a3_statistics.py.
- **Evidence:**
  - The tasks per species are: E. coli 20, K. pneumoniae 15, Salmonella 6, A. baumannii 5, C. coli 3, C. jejuni 2, S. aureus 2.
  - C. coli and C. jejuni are separate clusters, yet they come from the same surveillance submitters and panels.
  - The estimand is a mean over pooled tasks, so two species carry 66% of the weight.
  - A percentile two-stage bootstrap with about 6–7 clusters is known to undercover.
  - With 7 species, the smallest attainable sign-flip p is 2/128 = 0.016.
  - "Supported" verdicts are given when the bootstrap CI excludes zero even when the sign-flip p is 0.062 (straddling gain, S4). This contradicts the both-criteria rule registered for A5.
  - There is no multiplicity control across the 100+ contrasts in A3–A6, which were spread over four amendment cycles.
- **Why it matters:** Many of the "supported" claims sit near the edge, and their coverage is not trustworthy.
- **Fix:**
  - Report species-weighted estimates alongside task-weighted ones.
  - Merge the two Campylobacter species, or justify treating them separately.
  - Use a small-cluster-corrected method, for example a wild-cluster bootstrap or a random-effects meta-analysis over species with a Hartung–Knapp correction.
  - Apply one decision rule (CI and sign-flip) to every claim.
  - State the total number of contrasts examined.
- **New experiment:** No; this is a re-analysis.

### R35-7: MAJOR. The recommendation on determinant effects outruns the evidence
- **Location:** Section 3.4; Figure 3C; Discussion paragraph 3; Recommendations.
- **Evidence:**
  - The only real-data test (A6 T2: re-censored exact MICs from 22 tasks) found no advantage for the interval likelihood (+0.14, CI −0.48 to +0.76). Both estimators were biased.
  - 31 of 155 interval estimates exceed 8 dilutions (largest 18.7). These are non-identified rather than estimates.
  - The S1 "known truth" was drawn from a ridge interval fit to the same data, which favours the interval model.
  - The registered comparison with published single-site effects (D6) was dropped. That was the only external check.
  - In Figure 3C, several families with about 0% right-censored carriers show differences of −3 to −7 dilutions for both collapse and exact-only fits. The stated mechanism (right-censoring of carriers) cannot produce these, and they are not explained.
  - Despite all this, the Recommendations call the interval likelihood "the appropriate tool for estimating what determinants do to the MIC".
- **Fix:**
  - Explain the outliers at 0% right-censoring (left-censoring of non-carriers, separation, submitter fixed-effect instability).
  - Benchmark shifts against external estimates, for example Lipworth et al. (2025) for E. coli, or known β-lactamase effects.
  - Use a bounded or Bayesian prior and report estimates beyond the panel as lower bounds.
  - Soften the recommendation to match the null T2 result.
- **New experiment:** Yes (external benchmark; refit with priors).

### R35-8: MAJOR. Limited significance for clinical microbiology and AMR surveillance readers
- **Location:** Sections 2.4, 3.5 and 3.8; Discussion.
- **Evidence:**
  - No learner beats the corrected AMRFinderPlus rule. On independent isolates the rule beats the AFT model by 0.056.
  - At the registered threshold, the AFT model's very-major-error rate is 7.7%, against 3.6% for the rule.
  - Only 5 of 53 tasks meet the acceptance limits with the AFT model.
  - The median between-submitter range of balanced accuracy is 0.11 (maximum 0.52). The differences between censoring treatments are about 0.01–0.02.
  - Exact MIC prediction is barely better than a constant.
  - Much of the Salmonella, Campylobacter and E. coli data is food and animal surveillance, where ECOFFs and wild-type/non-wild-type categories are the operational reference. Human clinical breakpoints were applied instead, and censoring around ECOFFs is never analysed.
- **Why it matters:** A reader in this section would conclude: use the rule, and the choice of censoring model barely matters. That is a legitimate negative result, but the paper is not framed or sized as one.
- **Fix:**
  - Reframe the paper around the laboratory heterogeneity and rule-versus-learner findings.
  - Add an ECOFF-based analysis (training-set cross-validation is enough) for the surveillance species.
  - Shorten the paper substantially.
- **New experiment:** Yes (ECOFF re-analysis).

### R35-9: MODERATE. The "constant predictor" statement contradicts Table 4
- **Location:** Abstract; Section 3.3; Conclusion; Table 4 (E3).
- **Evidence:**
  - The Abstract says "no MIC model reliably beat predicting the training mode". The Conclusion says "on exact test MICs no MIC model reliably beat a constant predictor".
  - Table 4 on the locked test shows censored-as-exact regression at +0.098 (CI +0.003 to +0.223) and the exactified AFT model at +0.099 (CI +0.003 to +0.219). Both CIs exclude zero, which is "supported" by the authors' own rule.
- **Fix:** Say that the interval-likelihood models did not beat the constant, that collapsed-value models did on the locked test but not on the external set, and that all CIs are very wide.
- **New experiment:** No.

### R35-10: MODERATE. A degenerate task is never mentioned
- **Location:** Table S2; Section 3.5.
- **Evidence:**
  - For E. coli and cefotaxime, the balanced accuracy is 0.500 (CI 0.500–0.500, n = 330) for the AFT model, the exactified AFT model and the binary classifier, and 0.498 for linear interval regression.
  - The rule reaches 0.961 and the hierarchical AFT model 0.857.
- **Why it matters:** Several learners predict a single class on a third-generation cephalosporin (ESBL) task. This points to a label, indeterminacy or panel-limit problem, possibly limits at or above the breakpoint. It also feeds directly into the rule-versus-learner contrast.
- **Fix:**
  - Diagnose the cause and report the indeterminate share and panel limits for this task.
  - Fix or exclude the task, with a sensitivity analysis.
  - Check every task for single-class predictions.
- **New experiment:** No.

### R35-11: MODERATE. Task selection removes the clinically relevant cases where the mechanism would matter
- **Location:** Section 2.5; Table 1; data/splits/task_selection.csv.
- **Evidence:**
  - Salmonella and ciprofloxacin, the textbook case of a lowered breakpoint with low-level qnr or gyrA resistance, is excluded because its minority share is 2.8%.
  - P. aeruginosa has no main task.
  - The external set holds only 37 Salmonella and 26 C. coli isolates.
- **Fix:**
  - Add a descriptive or training-cross-validation analysis of the excluded high-relevance pairs, or lower the minority threshold.
  - Report per-species external-set sizes beside every external-set claim.
- **New experiment:** Yes (training cross-validation only).

### R35-12: MODERATE. The breakpoint audit counts label semantics as disagreement
- **Location:** Section 3.1; Figure 2C; results/audit_rq1_by_task.csv.
- **Evidence:**
  - For C. jejuni and ciprofloxacin, 79% of EUCAST calls disagree with re-interpretation (CLSI to EUCAST S-flip 0.78). This follows from EUCAST's S ≤ 0.001 convention, which places wild-type isolates in category "I", not from drift or deposition error. The manuscript says the audit "cannot separate breakpoint drift from laboratory or deposition error" and does not give this explanation.
  - For colistin and polymyxin B there is no S category, which inflates the figures in the same way.
  - Drug names are split across variants (cephalexin/cefalexin, cephalothin/cefalotin, polymyxin/polymyxin b).
- **Fix:**
  - Report susceptible-boundary crossings separately from S↔I relabelling.
  - Drop pairs with no S category from Figure 2C, or flag them.
  - Normalise drug synonyms.
- **New experiment:** No.

### R35-13: MODERATE. The paper is hard to read
- **Location:** Sections 2.11–2.12 and 3.3–3.4.
- **Evidence:**
  - The Methods read as an audit log: amendments A1–A6 (A6 is described before A5), deviations D1–D14, rounds of LLM-simulated review, an internal "novelty benchmark" and counts of 2,730 test accesses.
  - Results paragraphs carry 10–15 numerical contrasts each.
- **Fix:**
  - Move the study history to the Supplement with a timeline figure.
  - Structure the Results around three questions, each with one primary estimate.
  - Cap the main text at about 5,000 words.
- **New experiment:** No.

### MINOR issues
- **R35-14.** The Abstract combines the test-set penalty (0.187) with a cross-validation decomposition of a different quantity (26% of 0.209). The two numbers should be kept apart.
- **R35-15.** Vitek and Phoenix records (23% of all records) are not analysed as a source of breakpoint-adjacent censoring. Stratify the indeterminate share by platform.
- **R35-16.** Acceptance limits are applied to point estimates. They should use CI bounds and minimum resistant counts, as in CLSI M23 and ISO 20776-2. Per-task resistant and susceptible counts belong in a main table.
- **R35-17.** In Figure 3A the straddling and non-straddling triangles have no CIs and no fold counts. The Figure 3C title packs a simulation result into a label.
- **R35-18.** Several registered analyses are missing: the learning curve (D5), the VME comparison at matched ME (D11) and the SHAP comparison with published effects (D6). Summarise all of them in one "registered but not reported" table.
- **R35-19.** The text says "3,334 of the 7,924 locked-test and 3,126 external isolates" without saying which set the 3,334 belong to. Give the independent-subset counts per set and per species.

## What three real reviewers would most likely demand
1. **AMR clinical microbiologist:**
   - Why should anyone use a learner that does not beat AMRFinderPlus and has a VME rate of 7.7%?
   - Report CLSI M23-style per-drug performance with CIs.
   - Explain E. coli cefotaxime.
   - Use ECOFFs for surveillance isolates.
   - Discuss Vitek/Phoenix truncation.
2. **Biostatistician:**
   - Seven clusters is too few for the claimed inference.
   - Weight by species and correct for small cluster numbers.
   - Report E1-H1.
   - Stop calling the straddling result "confirmed".
   - Explain the non-identified shifts and validate them against an external truth.
3. **Genomic surveillance/ML reviewer:**
   - The discard comparator is a straw man.
   - The novelty over Hammel (2003), Lipworth (2025) and Shuaibu (2026) is small.
   - The test sets were reused.
   - The rule and features are test-informed.
   - Confirm on newly deposited data under a third-party registration.

## Coherence and whether the conclusions follow
The story has three separate parts (keep censored records; the likelihood helps only when readings straddle the breakpoint; collapse biases determinant shifts), each with a hedge, and they are joined by an amendment history.

The null results are mostly reported honestly: RQ2 on balanced accuracy, RQ3, A1, A5 and T2. There are three exceptions:
- E1-H1 is omitted (R35-3);
- "confirmed" in Section 3.3 overstates the result (R35-4);
- the constant-predictor sentence contradicts Table 4 (R35-9).

The recommendations on determinant effects and the title go beyond what the real-data evidence supports.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 4 |
| Statistics | 4 |
| Reproducibility | 7 (code, frozen data and logs are good; DOI and URL missing) |
| Clarity | 3 |
| Journal fit | 4 (mostly a statistical-methods and negative-benchmark paper; a computational-biology or biostatistics venue may fit better unless it is reframed for surveillance practice) |

## Recommendation
**Reject in current form; resubmission encouraged as a substantially shortened, explicitly exploratory paper.**

Before any reconsideration:
- accountable human authors must complete the verification and data-deposition declarations (R35-1);
- the title and claims must be reframed as exploratory (R35-2, R35-5);
- E1-H1 must be reported (R35-3);
- the degenerate task (R35-10) must be diagnosed;
- the inference must be redone with species weighting and a small-cluster correction (R35-6).

Any claim about the straddling mechanism or determinant shifts needs a third-party-registered confirmation on real straddling tasks and an external benchmark for the shifts.

**Counts:** FATAL 1, MAJOR 7, MODERATE 5, MINOR 6 (19 issues).
