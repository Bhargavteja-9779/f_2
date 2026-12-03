# Associate Editor report, round R43
Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy
Manuscript: "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis" (v7)

## Summary of claims
The authors linked 30,444 NCBI isolates (417,895 isolate–drug MICs, 58% censored) to AMRFinderPlus genotypes and compared ways of handling censored MICs in 53 species–drug tasks (7 species, 6 genera). Their claims, which they themselves label exploratory, are:
1. Discarding censored training records lowers balanced accuracy (bAcc) by 0.170 on the locked test and 0.153 on the external set. This is not established after Holm correction (p 0.087 and 0.125), and the loss comes mostly from shifts in category balance.
2. An interval-censored likelihood does not change susceptibility calls compared with collapsing censored values (+0.015, CI −0.008 to +0.038), and it lowers exact essential agreement (EA).
3. On exact MICs no MIC model reliably beats the training-mode constant.
4. In a simulation not drawn from a fitted model, collapsing understates determinant MIC shifts (bias −2.4 dilutions, against +0.1 for the interval likelihood). This is the only contrast that survives correction (F7, Holm p 0.010), and it was not reproduced on real exact MICs that were censored synthetically.
5. No learner was shown to differ from an AMRFinderPlus rule.
6. Recommendations: keep censored MICs in training sets, read collapsed or exact-only determinant effects as lower bounds, and report both forms of EA.

## Overall assessment
The paper is unusually candid. That candour shows a study whose registered hypotheses failed (RQ2 on bAcc, RQ3, A1, A5-H1, A6-H2). The analysis was rebuilt through seven amendments in five days and 2,838 test-set accesses. The amendments were prompted by LLM-generated "reviews" and by an internal benchmark of novelty against the target journal. After correction, a single result survives: a simulation in which, by design, most carriers sit beyond the panel and collapsing ">x" to 2x must underestimate the shifts. Every real-data effect is "not established".

For this section's readers (clinical microbiologists and AMR researchers) the take-home messages are:
- Do not train only on exact MICs. No practitioner does this, and the authors concede it.
- The censored likelihood does not improve categorical calls.
- MIC prediction from catalogue genotypes is no better than a constant.
- An AMRFinderPlus rule is at least as good as any learner. On isolates truly independent of training, the rule is ahead in all six genera and has half the very-major-error rate.

That is a negative methods report. Its one positive finding is close to tautological. Its presentation is an audit trail that a reader cannot follow.

Independently of the science, the submission is not compliant:
- There are no authors.
- Contributions, Funding, the repository URL and the DOI are placeholders.
- The Generative AI statement itself declares that "no human verification has taken place".
- The topic and the journal were chosen by an AI agent.
- Frontiers requires human authors who are accountable for the content.

This alone means a desk reject. On the science, the conclusions do not follow strongly enough from the evidence to warrant publication in this section. My recommendation is reject.

### Spot-checks of headline numbers (results files vs manuscript)
| Claim (manuscript) | Source | Value found | Match |
|---|---|---|---|
| 30,444 isolates; 417,895 records; 58.0% censored (39.0% ≤, 18.9% >) | results/audit_rq1.json | 30444; 417895; 0.5796 (0.390, 0.189) | yes |
| 2.8% deposited calls disagree; 1.9% cross S boundary | audit_rq1.json | 0.0275; s_flip 0.0185 | yes |
| Table 1 per-species split sums 19,394 / 7,924 / 3,126 | Table1_data.md | 19394 / 7924 / 3126 | yes |
| F1 discard penalty 0.170 (0.056–0.285), Holm p 0.087 | a7/statistics_a7.json V1/F | 0.1705, t_p 0.0124, Holm 0.0868 | yes |
| F2 0.153 (0.035–0.272), Holm 0.125 | A7_DECISION.md | same | yes |
| F7 1.46 dilutions (0.88–2.03), Holm 0.010; collapse −2.44, interval +0.10 | A7_DECISION.md / W3 | same | yes |
| Lab-clustered F1 0.081–0.243; F4 +0.001 to +0.047 | V3_labboot | 0.0807–0.2430; 0.0007–0.0469 | yes |
| Own-tuned discard 0.154 (0.071–0.236); nested 0.183 (0.137–0.229) | W2_sym / W2_nested | 0.1535 (0.071–0.236); 0.1829 (0.137–0.229) | yes |
| Discard by kind 24/8/21 tasks; 50/26/25%; ρ 0.42 vs 0.19 | W1 | 24/8/21; 0.495/0.257/0.248; 0.416/0.191 | yes |
| Independent locked AFT−rule −0.046 (−0.080 to −0.011), p 0.020; external −0.036 | V1 independent | −0.046, t_p 0.0196; −0.036 | yes; but sign-flip p 0.031 (all 6 genera favour rule) not reported |
| 948 / 2,290 independent isolates; 66% from training institution | V1_subsets | 948 / 2290 / 0.657 | yes |
| USA 78%; 86% training vs 23% external | desc | 0.784; 0.864 / 0.227 | yes |
| E. coli–cefotaxime 93% NS training; 74% locked, 15% external | ecoli_cefotaxime_diag.json | 0.927; 0.742; 0.151 | yes |
| AFT VME 0.077 / ME 0.020; rule 0.036 / 0.064; 5 vs 8 tasks meet limits | Table2_methods.md | same | yes |
| BMD-only discard 0.211 (−0.008 to 0.430) | V1 bmd_only | 0.211 (−0.008, 0.430) | yes |

The numbers are reproducible from the committed results. The problems are in what is selected for reporting, in design and in interpretation, not in transcription. Two selective omissions:
- At the training-prevalence threshold, AFT minus rule is −0.027 at the genus level, and all six genera favour the rule (sign-flip p 0.031).
- The genus-level locked-test AFT-minus-constant exact EA (−0.074, CI −0.403 to +0.256) is not reported.

## What three real reviewers at this journal would most likely demand
**Reviewer 1 (clinical microbiologist / AST standards)**
- Restrict to human clinical isolates, or use ECOFFs for animal, food and environmental isolates.
- Model or stratify the AST platform (Sensititre, Vitek, Phoenix, unknown), since panel limits, and hence censoring, are platform-determined.
- Put per-drug S/I/R and censored counts in the main text.
- Lead with VME/ME against CLSI M52/M23 acceptance limits. Only 5 of 53 tasks pass with the AFT model and 8 with the rule.
- Explain why a learner with twice the rule's VME rate is presented as equivalent.
- Tone down "should be kept in training sets" to what the data support.

**Reviewer 2 (ML / AMR genomics; Barquist-lab style)**
- Use lineage-blocked evaluation (hold out MLST/SNP clusters). 52% of locked-test isolates share a SNP cluster with training.
- Re-genotype all isolates with one AMRFinderPlus version.
- Compare head-to-head with published genome-to-MIC models on the same NCBI/NARMS data (Nguyen et al. 2018/2019; Batisti Biffignandi et al. 2024).
- Report MCC, PR-AUC and calibration (ECE is defined but never reported).
- Justify the claim of novelty over standard censored-regression theory.

**Reviewer 3 (biostatistician)**
- Explain why the estimand and inference unit changed after unblinding (D15).
- Explain why genera are weighted equally (S. aureus: 2 tasks and 1 test lab).
- Report a power analysis for k = 6.
- Explain why the one supported result is a simulation whose oracle has the estimator's functional form and whose shift distribution forces right-censoring.
- Demand confirmation on an independent, untouched dataset with an externally registered protocol (e.g. OSF), not a repository file.

## Issues

### R43-1: Non-compliant submission; no accountable human authorship
- **Severity:** FATAL
- **Location:** Back matter; Data Availability; Generative AI Statement; Section 2.13
- **Evidence:**
  - There are no title page, author list, affiliations, corresponding author or article type.
  - Author Contributions and Funding are template placeholders.
  - The data availability statement reads "[REPOSITORY URL]" and "[Zenodo DOI]".
  - The AI statement contains "[AUTHORS: insert exact model name and version]" and "[date]", and it says: "Until this sentence is completed by the authors, no human verification has taken place."
  - Section 2.13 states that the agent "selected the journal and the topic".
- **Why it matters:** Frontiers policy requires human authors who take responsibility for the content, a completed AI-use statement and accessible data. As submitted, the manuscript cannot enter peer review.
- **Exact fix:**
  - Add the named human authors and a CRediT statement.
  - Complete Funding.
  - Deposit the data and code and give a live URL and DOI.
  - Complete the AI statement with the model and version, the dates and an explicit human verification statement.
  - Declare the article type (Original Research).
- **Needs new experiment:** n

### R43-2: Headline recommendation is not supported by the evidence
- **Severity:** MAJOR
- **Location:** Abstract last sentence; Sections 3.2, 4, 5; Table 8 F1/F2/F4
- **Evidence:**
  - "Censored MICs should be kept in training sets" rests on F1/F2. By the authors' own rule these are "not established" (Holm 0.087, 0.125).
  - The comparator is an exact-only model. The Discussion concedes that "no one would deploy" it for categorical calls.
  - Against the realistic comparator, a classifier on all categories, F4 = +0.020 (CI −0.004 to +0.045), and at the prevalence threshold it is −0.035.
- **Why it matters:** The practical message is a straw man. A reader would infer an actionable finding that the data do not establish.
- **Exact fix:**
  - Remove the normative recommendation from the Abstract and Conclusion, or state it as "exact-only training is inadvisable; censored-aware modelling offers no categorical benefit over standard classifiers".
  - Make F4 the headline contrast.
- **Needs new experiment:** n

### R43-3: The only supported result is close to tautological
- **Severity:** MAJOR
- **Location:** Abstract; Section 3.4; Table 8 F7; PREREGISTRATION W3
- **Evidence:**
  - Shifts are drawn uniformly over 0–10 dilutions, so that "208 [of 221] families had at least half of their carriers right-censored".
  - The oracle is "the additive shift fitted to the complete, uncensored simulated MICs", which is the same linear additive form as the interval estimator.
  - Mapping ">x" to 2x mechanically caps carriers at one step above the panel.
  - On real exact MICs censored synthetically (A6/T2), the interval advantage was not shown (+0.14, CI −0.48 to +0.76), and both estimators were biased.
  - The real-data interval estimates reach 18.7 dilutions, which the authors call "not identified".
- **Why it matters:** That substituting a bound for a censored value biases effects towards zero is textbook censored-data theory (Hammel 2003; Tobit/AFT literature). The single "supported" finding adds little new knowledge, and the setting that produces it was chosen by the authors.
- **Exact fix:**
  - Draw shifts from an empirically grounded distribution, e.g. CRyPTIC or published effect sizes.
  - Report how the bias depends on the right-censored share.
  - Make the real-data T2 result co-equal in the Abstract.
  - Present F7 as a confirmation of known theory, not a finding.
- **Needs new experiment:** y

### R43-4: Forking paths and test-set reuse leave no confirmatory value
- **Severity:** MAJOR
- **Location:** Sections 2.10–2.12; Supplementary protocol
- **Evidence:**
  - There were 2,838 logged test-set accesses, and earlier re-scorings were not logged.
  - Seven amendments were registered in five days, all in the project's own repository. There are 15 deviations (D15: estimand changed from median to genus mean "after results had been seen").
  - Inference was changed three times: task Wilcoxon, then species-cluster bootstrap, then genus t-test.
  - The AMRFinderPlus rule was recoded after test results were seen.
  - The hierarchical features were designed from test-set errors.
  - Amendments A1/A3/A4 were motivated by "an internal benchmark of the manuscript against recent articles in the target journal, which rated the earlier versions below that set on novelty".
- **Why it matters:** The analytic path was optimised against both test sets and towards publishability. Even the authors' honest labelling cannot restore inferential validity. Every p-value is conditional on an unknown number of looks.
- **Exact fix:**
  - Fix one analysis plan.
  - Register it externally (OSF).
  - Evaluate it once on a genuinely untouched collection, e.g. BV-BRC/PATRIC isolates not in NCBI antibiograms, or a new NARMS/EUCAST data release.
  - Move the history to the Supplement.
- **Needs new experiment:** y

### R43-5: Clinical safety findings are understated
- **Severity:** MAJOR
- **Location:** Abstract; Section 3.5; Table 2; results/a7/statistics_a7.json
- **Evidence:**
  - Pooled VME is 7.7% for AFT against 3.6% for the rule (per-task excess 0.052, post hoc Holm p 0.002).
  - Only 5 of 53 tasks meet VME ≤ 1.5% and ME ≤ 3% with AFT, against 8 with the rule.
  - On the 948 independent locked-test isolates, the rule beats AFT in every genus (−0.046, CI −0.080 to −0.011, t p 0.020). The sign-flip p is 0.031, which is the minimum attainable.
  - At the training-prevalence threshold, the genus-level AFT minus rule is −0.027 with all six genera favouring the rule (sign-flip p 0.031). This is not reported in the text.
  - The Abstract says only "No learner was shown to differ from an AMRFinderPlus rule."
- **Why it matters:** For this readership the safety-critical metric is VME. The data consistently point to the transparent rule being at least as accurate and safer. Framing this as "no difference" is asymmetric with how F1 is framed ("large but not established").
- **Exact fix:**
  - State in the Abstract the VME comparison and the share of tasks meeting the acceptance limits.
  - Report all genus-level contrasts at both thresholds in a main table.
  - Describe the independent-isolate result plainly as favouring the rule.
- **Needs new experiment:** n

### R43-6: Held-out sets are not independent and lineage is not controlled
- **Severity:** MAJOR
- **Location:** Sections 2.5, 3.8, 4; Figure 7C
- **Evidence:**
  - In the locked test, 64% of isolates share a BioProject with training, 52% share a SNP cluster and 66% come from a training institution. Only 948 of 7,924 locked-test isolates are independent.
  - The S. aureus locked test comes from 1 lab.
  - The external set is 66% EUCAST (training 7%) and 53% automated systems (training 34%), and its Campylobacter and Salmonella parts each come from a single submitter.
  - SHAP: the determinant count ranks in the top ten in 45 tasks; without the rule indicator the median drug-relevant share is 42%.
  - The SNP-cluster refit changed shift sizes by 1.4 dilutions.
- **Why it matters:** These are real-reviewer patterns B1 and C1. "Held-out laboratory" and "external" overstate the degree of independence. The external set confounds standard, method and time, so it cannot test generalisation.
- **Exact fix:**
  - Re-run with lineage-blocked splits, holding out SNP clusters or STs.
  - Report the main contrasts on these splits.
  - Rename the external set as a "later-submission, method-shifted set".
  - Stratify the external results by AST standard.
- **Needs new experiment:** y

### R43-7: Inference framework is underpowered and arbitrarily weighted
- **Severity:** MAJOR
- **Location:** Section 2.10; Table 8
- **Evidence:**
  - k = 6 genera with a t-interval on 5 degrees of freedom.
  - The genera are weighted equally although S. aureus has 2 tasks and 1 test lab, and Escherichia has 20 tasks and 13 labs.
  - Campylobacter has little censoring and contributes about 0 to the discard penalty in several analyses.
  - Verdicts depend on the test: for F1, t p 0.012, wild cluster bootstrap p 0.002, sign-flip p 0.031, Holm p 0.087; task-level Wilcoxon p < 0.001.
  - No power calculation is given.
- **Why it matters:** "Not established" is largely an artefact of a framework chosen after unblinding. Readers cannot tell what is a true null and what is a lack of power.
- **Exact fix:**
  - Prespecify a hierarchical (random-effects: genus / species / task / laboratory) model with justified weights.
  - Report the minimum detectable effect for k = 6.
  - Present one primary analysis.
- **Needs new experiment:** n

### R43-8: Breakpoint applicability and AST-method heterogeneity
- **Severity:** MODERATE
- **Location:** Sections 2.2, 2.4, 3.8, 4
- **Evidence:**
  - Human clinical breakpoints are applied to animal, food and environmental isolates. Salmonella and Campylobacter are about 46% of isolates, and only 3,451 test isolates are from Homo sapiens.
  - Platform: 46% Sensititre, 12% Vitek, 11% Phoenix, 31% unknown. The paper states "the method was not modelled".
  - Censoring limits are properties of the panel, so censoring is confounded with platform and laboratory.
- **Why it matters:** These are patterns A1 and A3. Label validity for the clinical claims is uncertain, and the "effect of censoring" cannot be separated from the effect of method.
- **Exact fix:**
  - Use ECOFFs for non-human isolates, or restrict the analysis to human isolates.
  - Stratify or adjust for platform.
  - Report the main contrasts within Sensititre only. The BMD-only analysis exists (0.211, CI −0.008 to 0.430) but is underpowered.
- **Needs new experiment:** y

### R43-9: Class balance, per-task counts and metrics are missing from the main text
- **Severity:** MODERATE
- **Location:** Table 1; Sections 2.9, 3.8; Table 2
- **Evidence:**
  - Table 1 is per species only.
  - There are no per-task S/NS/censored counts in the main text.
  - E. coli–cefotaxime is 93% NS in training, 74% in the locked test and 15% in the external set. The AFT model called every test isolate NS.
  - MCC, F1 and PR-AUC are absent.
  - ECE is a declared secondary metric but is never discussed in Results (Table 2 shows rule ECE 0.088 against AFT 0.064).
- **Why it matters:** These are patterns A2, A4 and C2. NCBI submissions are resistance-enriched, prevalence shifts between splits are large, and bAcc alone hides this.
- **Exact fix:**
  - Add a main-text per-task table: n, %NS, %censored and %indeterminate per split.
  - Report MCC and PR-AUC.
  - Report and discuss calibration.
- **Needs new experiment:** n

### R43-10: MIC-level prediction fails, and interval-aware EA is lenient
- **Severity:** MODERATE
- **Location:** Sections 2.9, 3.3, 3.6; Table 2; Table 8 F6/F8
- **Evidence:**
  - Median exact EA on the locked test is 0.613 for AFT, 0.797 for collapse and 0.825 for exact-only training.
  - On the external set, AFT is below the training-mode constant (−0.243, CI −0.446 to −0.040).
  - Interval-aware EA counts any prediction beyond a censoring limit as agreeing.
  - RQ3 (breakpoint portability, the original motivation for MIC prediction) failed.
- **Why it matters:** The positive-sounding interval-aware EA results are partly a product of the definition. The real message, that MIC prediction from catalogue genotypes is unusable, is buried.
- **Exact fix:**
  - State in the Abstract and Conclusion that exact MIC prediction did not beat a constant.
  - Treat interval-aware EA as secondary, with an explicit warning that it is lenient.
- **Needs new experiment:** n

### R43-11: The manuscript reads as an audit trail
- **Severity:** MODERATE
- **Location:** Sections 2.11–2.12, 3; Figures 4–6 legends
- **Evidence:**
  - About 60 mentions of "amendment", plus labels A1–A7, D1–D15, E1–E9, S1–S8, T1–T2, W0–W4 and F1–F8.
  - Main Figures 4–6 show pre-correction truth and superseded species-cluster intervals, with legends stating that Table 8 "supersedes any verdict read from this figure".
  - Truths and inference schemes are mixed across tables.
- **Why it matters:** Pattern H4. Main-text figures that readers are told to disregard are not acceptable. The main message is unrecoverable for a clinical reader.
- **Exact fix:**
  - Rewrite around one corrected analysis.
  - Regenerate Figures 4–6 under the corrected truth with the primary inference.
  - Move the amendment and deviation history to the Supplement.
- **Needs new experiment:** n

### R43-12: Genotypes come from several AMRFinderPlus versions
- **Severity:** MODERATE
- **Location:** Sections 2.1, 2.2, 4
- **Evidence:**
  - Six database versions differ between splits. The modal-version share is 38% in training, 50% in the locked test and 46% in the external set.
  - The rule and hierarchy use DB 2026-10-29.1.
  - Isolates were not re-genotyped.
- **Why it matters:** Pattern G2. Feature drift between splits (for example in the determinant count, a top-ten SHAP feature in 45 tasks) and a rule/feature version mismatch are uncontrolled.
- **Exact fix:** Re-run AMRFinderPlus with one pinned database on all assemblies, or show the sensitivity of the main results to restricting to the modal version.
- **Needs new experiment:** y

### R43-13: No head-to-head comparison with published predictors; thin literature on censored methods
- **Severity:** MODERATE
- **Location:** Sections 1, 3.5, 4
- **Evidence:**
  - No published genome-to-MIC model (Nguyen et al. 2018/2019, VAMPr, ResFinder) is re-run on the same splits.
  - The closest prior work on censored MICs is cited from a non-peer-reviewed Zenodo deposit whose methods the authors "could not access".
- **Why it matters:** Patterns D3 and H3. Without these comparisons, readers cannot place the results in context.
- **Exact fix:**
  - Benchmark at least one published MIC predictor and ResFinder on identical splits.
  - Cite the standard censored-regression literature.
  - Drop or downweight the deposit.
- **Needs new experiment:** y

### R43-14: Internal inconsistencies
- **Severity:** MINOR
- **Location:** Sections 2.10, 2.11; Tables list; Figure 1 and 3 legends
- **Evidence:**
  - Deviations are given as "D1–D14" (Section 2.11 and back matter), but D15 is cited in 2.10.
  - The "Tables" list names Table1–Table7 and omits Table 8, the key inference table.
  - Figure 3B has 52 tasks, whereas the text has 53.
  - The Figure 1 legend mentions only amendment A3.
  - The genus-level locked-test AFT minus constant exact EA (−0.074, CI −0.403 to +0.256) is not reported.
- **Why it matters:** Each item is small, but together they show the text was not checked consistently.
- **Exact fix:** Harmonise the deviation range, the table list, the task counts and the legends, and report the missing genus-level value.
- **Needs new experiment:** n

### R43-15: Figure quality
- **Severity:** MINOR
- **Location:** Figures 2C, 3B, 3C
- **Evidence:**
  - In Figure 3, the panel B and C titles overlap the plots, and the panel C y-axis label is clipped.
  - The selection threshold for Figure 2C is not visible in the figure.
- **Why it matters:** Pattern H5.
- **Exact fix:** Re-lay out Figure 3 and add the n to each entry in Figure 2C.
- **Needs new experiment:** n

### R43-16: LLM-simulated peer review described in Methods
- **Severity:** MINOR
- **Location:** Section 2.11
- **Evidence:** Methods describes "fourteen rounds of simulated peer review, generated by large-language-model agents".
- **Why it matters:** This is irrelevant to the scientific method and erodes reader trust.
- **Exact fix:** Describe it once in the AI statement. In Methods, state only which errors were corrected.
- **Needs new experiment:** n

## Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring and breakpoint edition | Addressed | Strength of the paper. Human breakpoints on non-human isolates remain an issue (R43-8). |
| A2 class imbalance / VME | Partial | VME is reported but downplayed; prevalence shifts not reported (R43-5, R43-9). |
| A3 AST heterogeneity | Not addressed | Platform not modelled (R43-8). |
| A4 per-class counts in main text | Fails | Per-species only (R43-9). |
| B1 lineage | Partial | SNP-cluster sensitivity only; no lineage-blocked split (R43-6). |
| B2 duplicates and leakage | Partial | Twins removed (13%); feature vocabulary fitted on training only. Acceptable. |
| B3 site confounding | Partial | Submitter-grouped, but 66% institution overlap (R43-6). |
| C1 external validation | Weak | Only 948 / 2,290 independent isolates; external set confounded (R43-6). |
| C2 metrics beyond accuracy | Partial | VME/ME/EA reported; no MCC/PR; ECE unreported (R43-9). |
| C3 uncertainty | Addressed | CIs everywhere, but multiple competing frameworks (R43-7). |
| C4 split / CV / tuning | Addressed | Documented; but many post hoc changes (R43-4). |
| C5 p ≫ n | Minor concern | Features are filtered (≥5 occurrences). |
| C6 multiple testing | Addressed formally | Holm over F1–F8, but the family was chosen post hoc (R43-4). |
| D1 rule baseline | Addressed | The rule is equal or better, which should be the headline (R43-5). |
| D2 null model | Addressed | Constant predictor; MIC models fail against it (R43-10). |
| D3 published methods | Fails | R43-13. |
| E1 representativeness | Partial | 78% USA; disclosed only. |
| E2 sampling bias | Partial | E. coli–cefotaxime at 93% NS shows enrichment; not analysed. |
| E3 temporal drift | Not tested | Authors concede the external set is not a temporal test. |
| F1 interpretability | Partial | SHAP shares; lineage markers flagged. |
| F2 overstated claims | Partial | Much softened, but the Abstract recommendation still overreaches (R43-2, R43-3). |
| F3 strain markers | Partial | Determinant count and co-resistance markers among top features. |
| G1 data deposited | Fails at present | URL and DOI are placeholders (R43-1). |
| G2 versions / databases | Partial | AMRFinderPlus DB versions mixed (R43-12). |
| G3 environment | Addressed | requirements.txt and pinned versions stated. |
| H1 TRIPOD | Partial | No TRIPOD checklist or flow diagram with counts per exclusion. |
| H2 clinical applicability | Mostly addressed | Exploratory framing; but VME downplayed. |
| H3 literature and novelty | Weak | R43-3, R43-13. |
| H4 clarity | Fails | R43-11. |
| H5 figures | Minor issues | R43-15. |

## Scores (1–10)
- Novelty: 3. Censored MICs matter, but the one durable result restates known censored-regression theory; no published predictor is beaten.
- Rigour: 4. Careful bookkeeping, but the analysis path was optimised against both test sets across seven amendments.
- Statistics: 4. Honest reporting, yet the estimand and inference unit were chosen after unblinding, k = 6 is underpowered, and verdicts depend on the test.
- Reproducibility: 5. Code, seeds and results are committed and numbers verify, but the data URL/DOI are placeholders and genotypes mix six database versions.
- Clarity: 2. An audit trail with main figures the reader is told to disregard.
- Journal fit: 3. The negative, exploratory message is of limited interest to this section's clinical readers, and the submission is non-compliant.

## Recommendation: Reject
The submission is non-compliant (R43-1) and the scientific conclusions do not follow strongly enough from the evidence (R43-2, R43-3, R43-5). The one surviving result is near-tautological, every real-data effect is "not established", and the practical recommendation targets a comparator the authors admit no one deploys. A corrected, externally registered, lineage-blocked confirmation on an untouched dataset could in principle support a future submission, but that is new work, not a revision.

Issue counts: 1 FATAL, 6 MAJOR, 6 MODERATE, 3 MINOR (16 total). MAJOR+MODERATE = 12, well above the threshold of 5.