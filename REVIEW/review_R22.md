# Review R22: Chief Editor desk check
Journal: Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy. Article type: Original Research.
Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (kit v3).

## Summary of claims
1. On 30,444 NCBI isolates with AMRFinderPlus genotypes (53 species–drug tasks, 7 species), discarding censored training MICs lowers balanced accuracy (bAcc) by 0.187 on the locked test. The abstract says a size-matched control shows "sample size explained 74% of this loss and the censored labels themselves 0.055".
2. On real data, an interval-censored AFT likelihood does not change bAcc relative to collapsing censored values (+0.019, CI −0.002 to +0.043). In controlled re-censoring it improves bAcc under right and two-sided censoring but lowers exact essential agreement (EA).
3. On exactly measured test MICs, no MIC model reliably beats predicting the training mode. Interval-likelihood models are worse than the mode on the external set (−0.158 exact EA).
4. Collapsing censored values biases estimated determinant MIC shifts towards zero (mean −2.8 dilutions, −3.6 where most carriers are right-censored). The interval likelihood is "the appropriate tool for estimating determinant effects".
5. A corrected AMRFinderPlus class rule matches every learner on bAcc. Re-reading MIC predictions under a new breakpoint edition is no better than keeping one classifier per edition. Hierarchical features are unconfirmed.

## Overall assessment
The submission is compliant on length: the abstract is 283 words, the main text about 7,000 words (limit 12,000), and there are 7 figures and 7 tables (14 of the 15 allowed). The topic, genome-based AST and breakpoints, is within the section's scope. The authors are commendably open about test-set reuse and about failed confirmations.

The manuscript is not ready to go to reviewers, for four reasons.

(i) One of the two headline mechanistic claims in the abstract is the reverse of what the experiment shows. In the size-matched control (E2), the 74% share the authors attribute to sample size is, by construction, the effect of *which* records are kept at a fixed size. The pure size effect is the 0.055 (Issue R22-1). The Discussion, Conclusion and Figure 3B title carry the same inversion.

(ii) The second positive claim, "bias" of determinant effect estimates, is measured against a reference model with no ground truth. That reference extrapolates to implausible shifts of up to 18.7 log2 dilutions (R22-2).

(iii) The Generative AI statement says that no human has yet verified the work. An AI agent chose the topic and the journal and ran and wrote the study. Under Frontiers policy, the work cannot enter review until named humans take responsibility for it (R22-3).

(iv) "Protocol-registered" describes a commit in the authors' own repository. That commit was made 84 seconds before the first test-set run, and the test sets were then accessed 2,675 times across three amendments (R22-4).

The clinical framing is also unsuitable for the section as it stands. About 79% of scored locked-test records are from non-human sources, yet they are judged against human clinical breakpoints and CLSI device acceptance limits (R22-5).

Several of these issues can be fixed in the text alone. Even so, the manuscript should be returned before review.

## Issues

### R22-1: MAJOR. The size-matched decomposition (E2) is interpreted backwards; the headline "size explained 74%" is the composition effect
- **Location:** Abstract (sentence 5); Section 3.2, paragraph 2; Discussion, paragraph 1 ("roughly three quarters was explained by the smaller training set; the remaining 0.055 reflects the selective removal of high MICs"); Conclusion ("mostly through the loss of training records"); Figure 3B title; scripts/a3_statistics.py lines 81–88.
- **Evidence:** Table 4 gives:
  - all − exact only (A−E) = 0.209;
  - all − size-matched random subsample (A−R) = 0.055;
  - size-and-class-matched − exact only (C−E) = 0.098.
  
  In scripts/a3_traincv.py line 109, R is a random draw of n = nE records, the same number as the exact-only set E. So R and E differ only in *composition*: R contains censored records in their natural proportion and the full-data class ratio. A and R differ only in *size*, because both are random draws from the same pool.
  
  The code nonetheless computes `share_size = 1 - s.a.mean()/s.b.mean()`, which equals (R−E)/(A−E) = 0.154/0.209 = 0.74. That quantity is the share due to composition at a fixed size. The share due to size is (A−R)/(A−E) = 0.055/0.209 = 26%.
  
  The C−E contrast splits the composition effect further. At equal size and equal class ratio, including censored records still adds 0.098 (47% of the penalty). Class ratio accounts for R−C = 0.056 (27%).
  
  The manuscript's own E1 reading agrees with this correction. There, "same-size random subsample beat discarding by 0.102" is correctly read as selection against high MICs, which is the same R−E contrast that E2 labels as "size".
- **Why it matters:** The decomposition is the paper's main explanatory contribution, and it appears in the abstract, the Discussion, the Conclusion and the first practical recommendation. The correct reading is the opposite: censored records matter mainly because of *which* isolates they are, and only about a quarter of the penalty is sample size. The heading of Section 3.2 ("carry information beyond their number") is in fact consistent with the correct reading and contradicts its own text.
- **Fix:**
  - Rename the quantity to "share explained by record composition at fixed size". Report three components: size (A−R) 0.055, 26%; class ratio (R−C) 0.056, 27%; censored-record content at matched size and ratio (C−E) 0.098, 47%. Bootstrap the CIs of each share.
  - Rewrite the abstract, Section 3.2, Discussion, Conclusion and Figure 3B title accordingly. Fix the label in a3_statistics.py.
  - Also give A−R, R−C and C−E for ea_interval.
- **New experiment:** No (re-label and re-describe existing results).

### R22-2: MAJOR. The "bias" in determinant MIC shifts (E9) has no ground truth, and the reference estimates are implausible extrapolations
- **Location:** Abstract ("Where the likelihood mattered was effect estimation … −2.8 … −3.6"); Section 3.4; Discussion, paragraph 3; Conclusion; recommendation 2; Figure 3C.
- **Evidence:** In results/a3/e9_family_level.csv (155 families), the interval-likelihood shift has median 4.32, maximum 18.7 log2 dilutions (a ~400,000-fold MIC increase), and 18 families exceed 10 dilutions.
  - The attenuation (collapse − interval) has mean −2.78 but median −2.10, and ranges down to −15.1. The large negative values sit where the right-censored share (rc) is above 0.8, so the mean is driven by tail extrapolation.
  - "Bias" is defined relative to the interval-model estimate. That estimate's size beyond the panel rests on an assumed normal log2-MIC distribution, which the authors themselves concede ("should be read as at least several dilutions").
  - No experiment with a known true shift was run. Yet E1 shows how to build one: re-censor exactly measured records and compare each method to the uncensored fit.
  - The lineage sensitivity analysis changed magnitudes by 1.4 dilutions on average.
- **Why it matters:** This is the only claim on which the paper says the censored likelihood is clearly better, and it drives the title ("inform … determinant effects") and a recommendation. Without a known truth, "collapse shrinks" is partly tautological: a collapsed value is bounded by the panel limit. The magnitudes are not interpretable.
- **Fix:**
  - Add a simulation on exactly measured training records: re-censor them at realistic panel limits, then compare interval, collapsed and exact-only estimates against the uncensored estimate. Report bias and coverage.
  - Report the median and a trimmed mean. Cap or flag estimates beyond the panel by more than k dilutions.
  - Check robustness to the error distribution (logistic or t errors).
  - Restate the abstract as "differences relative to the interval model" unless the simulation supports "bias".
- **New experiment:** Yes (training data only; no test-set access).

### R22-3: MAJOR. Human accountability for AI-generated work is not established; AI disclosure is incomplete
- **Location:** Generative AI statement; Section 2.11; Acknowledgements.
- **Evidence:**
  - The statement says an autonomous agent "selected the journal and topic, assembled and analysed the public datasets, wrote and ran the code … and drafted the text". It also says verbatim: "Until this sentence is completed by the authors, no human verification has taken place."
  - The model name and version are a placeholder ("[AUTHORS: insert exact model name and version]").
  - The Acknowledgements do not mention AI use. The Frontiers guideline summarised in journal_selection/author_guidelines.md requires disclosure in Acknowledgements and Methods, with name, version and source, and requires the authors to verify accuracy, citations and absence of plagiarism.
  - The Methods describe 22 rounds of "simulated peer review" by the same AI system. Those rounds drove amendments A2 and A3, so the design was steered by the system being evaluated.
- **Why it matters:** Frontiers will not send out for review a manuscript whose authors have not taken responsibility for its content. The study was conceived, executed and written in four days (29 November to 2 December 2026, per git history), so the editor needs explicit assurance of human verification. That verification should not be left to a placeholder.
- **Fix:**
  - The human authors complete and sign the verification sentence and state what they personally re-checked.
  - Name the exact model and version.
  - Add the AI disclosure to the Acknowledgements.
  - Consider uploading the agent prompts or logs as supplementary material.
  - Describe the "simulated reviews" neutrally as internal automated audits, and make clear they are not peer review.
- **New experiment:** No.

### R22-4: MAJOR. "Protocol-registered" overstates the registration; the test sets were reused extensively
- **Location:** Abstract ("protocol-registered but corrected re-analysis"); Section 1, paragraph 5; Section 2.11; Conclusion.
- **Evidence:**
  - The protocol, experiments/PREREGISTRATION.md, was committed to the authors' own git repository (commits 012cb0d8a and tag 1aa110ac0, 2026-11-30 05:00:32 UTC). The first test access in results/test_access_log.csv is at 05:01:56, 84 seconds later. There is no third-party timestamp (OSF, registry or public Zenodo DOI) before data access.
  - Development runs on the downloaded data (results/dev, runs_quick) preceded the protocol.
  - The test access log has 2,675 task–method accesses. Amendment A1 was designed from test-set error analysis. A2 and A3 followed simulated reviews that had seen the first test results.
  - The text discloses all of this, but the abstract still leads with "protocol-registered".
- **Why it matters:** Readers and indexers equate "registered" with an independent, time-stamped registration. This analysis is a corrected, multiply-amended re-analysis of previously seen test sets, which is an exploratory-confirmatory hybrid.
- **Fix:**
  - Replace "protocol-registered" with "analysis plan pre-specified in a version-controlled repository (commit hash, timestamp)". Provide a public timestamped archive of that commit.
  - State in the abstract that the test sets were evaluated before the corrections and amendments, and how many times.
  - Treat RQ2 to RQ4 as descriptive.
- **New experiment:** No.

### R22-5: MAJOR. Human clinical breakpoints and clinical-test acceptance limits are applied to a predominantly non-human test population
- **Location:** Sections 2.4, 3.5 (acceptance limits: VME ≤1.5%, ME ≤3%), 3.8 (human subgroup), Discussion limits paragraph, Figure 7B.
- **Evidence:**
  - results/subgroup_human_v2.csv (AFT, 40 tasks with the source field): 10,604 of 50,593 scored locked-test records (21%) are human-source; the median task is 57% human; 39,564 records are non-human.
  - The human-source subgroup performs worse: median bAcc 0.853 for AFT and 0.890 for the rule, against 0.930 and 0.930 for non-human isolates.
  - The primary endpoint is CLSI 2026 human clinical susceptibility. For animal, food and environmental isolates the relevant reference is often the ECOFF, which the authors acknowledge (Kahlmeter and Turnidge, 2023).
- **Why it matters:** The section (Antimicrobials, Resistance and Chemotherapy) and the use of Humphries et al. (2018) device-acceptance limits invite clinical reading. The pooled headline metrics are dominated by isolates for which the clinical category is not the relevant quantity. The human subgroup, which is the clinically relevant one, is worse, and it is not reported for the main contrasts.
- **Fix:**
  - Report the primary contrasts (RQ2, RQ4, the discard penalty) separately for human-source isolates.
  - Add an ECOFF-based (wild-type/non-wild-type) analysis for non-human isolates, or restrict the clinical claims and acceptance-limit statements to human isolates.
  - Move the "acceptance limits" sentence to a clearly bounded human-subset analysis.
- **New experiment:** Yes (re-scoring of stored predictions by subgroup; an ECOFF re-labelling needs another logged test access).

### R22-6: MODERATE. Inference rests on 4–7 species clusters, and the A3 family has no multiplicity control
- **Location:** Section 2.10; Table 4 (28 contrasts); Sections 3.2–3.6.
- **Evidence:**
  - The primary interval is a two-stage bootstrap over species and then tasks, with 7 clusters at most. Several "supported" verdicts rest on fewer:
    - E6 CLSI 2020 contrast: 11 tasks in 4 species, +0.042 [+0.012, +0.070];
    - E9 "mid" stratum: 4 species;
    - E1 at 40% two-sided: 6 species.
  - Percentile cluster bootstraps with fewer than about 10 clusters are known to under-cover.
  - results/manuscript_values.json already contains leave-one-species-out ranges (loso_mean_diff_range) and loso p-values, but they are not reported.
  - Table 4 assigns "supported" to each of 28 contrasts on unadjusted 95% intervals, while the registered Wilcoxon tests are Holm-adjusted. The two inference frameworks are inconsistent.
- **Why it matters:** "Supported" claims, such as the RQ3 edition-tuned result and the E1 dose-response, may not survive with honest small-cluster uncertainty.
- **Fix:**
  - Report the number of species beside every interval.
  - Add leave-one-species-out ranges, or a small-cluster-corrected method (wild cluster bootstrap, or t with G−1 df).
  - Apply a family-wise or FDR adjustment across the A3 contrasts, or label them all exploratory.
- **New experiment:** No (re-analysis of committed results).

### R22-7: MODERATE. The "held-out submitter" test set is presented as independent in the abstract
- **Location:** Abstract ("test sets of held-out submitters"); Sections 2.5 and 4 (limits).
- **Evidence:**
  - 64% of locked-test isolates share a BioProject with training isolates, and 52% share a SNP cluster (Section 2.5). The Discussion concedes that the locked test "resembles internal validation".
  - The locked test of several species comes mainly from one submitter. Only 5 species pass the two-submitter criterion (E7).
  - None of this is in the abstract.
- **Why it matters:** Lineage and project leakage (real_reviewer_patterns B1, B2 and B3) are the first thing specialist reviewers check. A reader of the abstract would overrate how far the results generalise.
- **Fix:** State the BioProject and SNP-cluster overlap in the abstract. Present the external set and the SNP-cluster-disjoint subset as the generalisation estimates, with their numbers.
- **New experiment:** No.

### R22-8: MODERATE. Abstract and summary statements are imprecise or inconsistent with the Results
- **Location:** Abstract; Discussion, paragraph 1; Section 3.7 heading; Conclusion.
- **Evidence:**
  - (a) Abstract: "sample size explained 74% of this loss". "This loss" is the locked-test 0.187, but the decomposition is from training CV, where the loss is 0.209. (On the direction of the share, see R22-1.)
  - (b) Abstract: "−0.158" is given without naming the metric (exact EA).
  - (c) Abstract: "up to +0.109" reports the single best of nine scenarios. Left censoring gave nothing.
  - (d) Discussion: the interval likelihood "changed susceptibility calls by about 0.01". Results give +0.019 and +0.012.
  - (e) Conclusion: "about three dilutions where carriers were right-censored". The abstract gives −3.6 for the same stratum.
  - (f) Section 3.7 heading "Catalogue-hierarchical features helped every learner": all species-cluster intervals include zero, the analysis is post hoc and test-informed, and the confirmation failed.
- **Why it matters:** The abstract is what most readers and indexers see. Every number there must be traceable and correctly framed.
- **Fix:**
  - Name the metric and data set beside each abstract number.
  - Give the E1 range (right, two-sided and left).
  - Align the Discussion and Conclusion numbers with the Results.
  - Retitle Section 3.7, for example "Hierarchical features: numerical gains, not confirmed".
- **New experiment:** No.

### R22-9: MODERATE. Journal fit and novelty are modest for this section
- **Location:** Whole manuscript; Introduction, paragraph 3.
- **Evidence:**
  - The contribution is mainly statistical methodology: censoring treatments, metric definitions and bootstrap inference. It has little microbiological or chemotherapeutic content.
  - Most registered hypotheses came out null or not supported: RQ2b "not read as support", RQ3 not supported, the A1 confirmation failed. The positive findings come from training-set simulations (A3).
  - Close prior work is cited: censored versus standard regression (Hammel et al., 2003), interval regression of determinant effects (Lipworth et al., 2025), MIC encodings (Batisti Biffignandi et al., 2024), and a censored-AFT comparison (Shuaibu, 2026).
  - Rule-learner parity was already reported (Pesesky et al., 2016).
- **Why it matters:** Frontiers reviews for soundness rather than impact, so this is not disqualifying. But the advance over Lipworth et al. (2025) and Shuaibu (2026) has to be stated sharply. Microbial Genomics or Frontiers in Bioinformatics may be the more natural home.
- **Fix:** Add a short paragraph that names the specific advance over each of the four closest works. Frame the paper explicitly as a methods and negative-results study (Frontiers welcomes these), with a microbiological take-home, for example which drug–species pairs are panel-limited.
- **New experiment:** No.

### R22-10: MODERATE. Internal project jargon makes the paper hard to follow
- **Location:** Throughout; Table 4 title; Figure legends.
- **Evidence:**
  - The main text depends on internal codes: amendments A1–A3, deviations D1–D11, experiments E1–E9, RQ2a/RQ2b/RQ3/RQ4, "fresh tasks", "release run".
  - Table 4 is titled "Amendment A3" and mixes training-CV and test-set contrasts.
  - TreeSHAP/SHAP is used without definition. "bAcc" and "exactified" are non-standard terms.
  - Frontiers asks for abbreviations to be defined and minimised.
  - This maps to real_reviewer_patterns H4.
- **Why it matters:** Reviewers will struggle to follow which result is registered, post hoc, training-only or test-based.
- **Fix:**
  - Replace the codes with descriptive names in the main text and keep a mapping in the Supplement.
  - Split Table 4 into a training-set experiments table and a test-set re-scoring table.
  - Define SHAP at first use.
- **New experiment:** No.

### R22-11: MINOR. Formatting does not meet the Frontiers template
- **Location:** Final_Manuscript.pdf and .docx.
- **Evidence:**
  - No line numbering: word/document.xml has no lnNumType, and the PDF text has no line numbers.
  - No word, figure and table counts on the first page.
  - Species names and gene symbols are in roman type. In the docx runs, "Escherichia coli" ×3, "Salmonella" ×7, "S. aureus" ×3, blaEC, marR and oqxAB are all non-italic.
  - manuscript.md refers to tables by file name ("Table1_data … (tables/*.md)").
  - In Table 1, P. aeruginosa contributes 0 main tasks, yet Section 3.1 lists it among the heavily censored species without saying so.
- **Fix:** Apply the template: line numbers, counts, italic taxa and genes, embedded editable tables.
- **New experiment:** No.

### R22-12: MINOR. Deliberate author placeholders (listed as a single issue)
- **Location:** Title page; Author Contributions; Funding; Data Availability; Generative AI statement (date).
- **Evidence:** The following are all placeholders: "[Author One]", "[Author Two]", the affiliations, the corresponding email, the CRediT roles, the funding text, "[REPOSITORY URL]", "[Zenodo DOI]" and "[date] 2026". Under Data Availability, the release of data, splits and code is therefore not yet verifiable, although results/ in the repository is complete.
- **Why it matters:** These block the technical check but are deliberately left for the human authors.
- **Fix:** Complete them before submission, and mint the Zenodo DOI of the tagged release.
- **New experiment:** No.

### R22-13: MINOR. Overlap and prior-deposit checks are incomplete; datasets are not cited as references
- **Location:** REVIEW/similarity_report.md; Introduction; References.
- **Evidence:**
  - The similarity screen compared the manuscript only against 386 abstracts, with 8-grams. It flagged one sentence, against Sallam (2025, Frontiers in Microbiology): "the clinical and laboratory standards institute clsi and …". The overlap risk is low, but no full-text check (iThenticate) was run.
  - Shuaibu (2026), a Zenodo deposit titled "Censored MIC values require a censored likelihood", is the closest prior work, and no relationship of the authors to it is declared.
  - Earlier versions of this manuscript (v1, v2) exist in the repository.
  - NCBI Pathogen Detection (with snapshot date) and the AMR package commit bcd1d06 are not cited as datasets in the reference list, which Frontiers requires.
- **Fix:**
  - Run a full-text similarity check.
  - Declare any relationship to Shuaibu (2026) and any preprints.
  - Add dataset citations with versions and access dates.
- **New experiment:** No.

## Checklist against real_reviewer_patterns.md
- **A1 censoring and breakpoints:** Addressed. Editions are stated (CLSI 2020/2026, EUCAST 2026, AMR package commit) and censoring is modelled explicitly. Gap: human breakpoints applied to non-human isolates (R22-5).
- **A2 class imbalance:** Partly addressed. VME and ME are reported, and the minority share is at least 5%. Per-task resistant counts are in the Supplement only.
- **A3 label provenance:** Partly addressed. Platform shares are given, but method and laboratory are not modelled. The audit cannot separate drift from error.
- **A4 per-class sizes:** Partly addressed. Table 1 gives counts per species, but there are no per-drug R/S counts in the main text.
- **B1 lineage:** Partly addressed. There are a SNP-cluster-disjoint subset and a one-per-cluster E9 refit. 52% of locked-test isolates share a SNP cluster with training (R22-7), and SHAP shows reliance on lineage or co-resistance markers.
- **B2 leakage and duplicates:** Addressed in part. Genotype–antibiogram twins were removed (E7), and vocabularies were fitted on training data. 64% BioProject overlap remains.
- **B3 site confounding:** Addressed. Held-out submitters and a per-submitter spread (Table S7). Submitters are not independent.
- **C1 external validation:** Present (external set by submission date), but not truly temporal by the authors' own admission. Test sets were reused (R22-4).
- **C2 metrics:** Good. bAcc, VME, ME, ECE and two EA definitions are reported.
- **C3 uncertainty:** CIs are reported, but with only 4–7 clusters (R22-6).
- **C4 split and tuning:** Documented (Section 2.8, Table S1).
- **C5 overfitting:** Moderate concern. The tuning budget is small and features are filtered at 5 or more occurrences. Not discussed explicitly.
- **C6 multiple testing:** Holm within registered families. None across A3 (R22-6).
- **D1 rule baseline:** Present. The AMRFinderPlus rule is reported, and it matches the learners.
- **D2 null model:** Present (majority or modal predictor). Good.
- **D3 prior methods:** Weak. No head-to-head with published MIC predictors (for example Nguyen et al. or Gerada et al.) or with ResFinder.
- **E1 representativeness:** Acknowledged (surveillance programmes, E. coli and Salmonella dominate). The majority of non-human isolates is under-discussed (R22-5).
- **E2 sampling bias:** Acknowledged, not probed.
- **E3 temporal drift:** The external set mixes time, laboratory and catalogue version. Acknowledged.
- **F1 interpretability:** SHAP shares are given (Figure 7C). The planned comparison with published effects was dropped (D6).
- **F2 overstated mechanism:** The E9 "bias" and the E2 "size" claims are overstated or misread (R22-1, R22-2).
- **F3 strain markers:** Partly addressed (Figure 7C: in 17 of 53 tasks, less than half the SHAP mass falls on drug-relevant determinants).
- **G1 data deposit:** Planned, but the URL and DOI are placeholders (R22-12).
- **G2 versions:** Good (AMRFinderPlus DB 2026-10-29.1, package versions, commit).
- **G3 environment:** requirements.txt and Makefile are present.
- **H1 TRIPOD:** Mostly covered. There is no TRIPOD or TRIPOD+AI checklist; one should be added.
- **H2 clinical claims:** Cautious in general, but the acceptance-limit framing is applied to non-human data (R22-5).
- **H3 literature and novelty:** Adequate citations; the advance needs sharpening (R22-9).
- **H4 clarity and jargon:** Poor (R22-10).
- **H5 figures:** Legible. Figure 3B's title carries the inverted claim. Figure 3C shows shifts down to −18 dilutions without comment.

## Scores (1–10)
- Novelty: 4
- Rigour: 4
- Statistics: 4
- Reproducibility: 6
- Clarity: 4
- Journal fit: 5

## Recommendation
**Reject (desk return; resubmission possible).** Before peer review, the authors must:
- correct the inverted E2 decomposition (R22-1);
- validate or reframe the determinant-shift "bias" (R22-2);
- complete human verification and full AI disclosure (R22-3);
- describe the registration and test-set reuse accurately (R22-4);
- address the clinical-breakpoint framing for non-human isolates (R22-5).

Issue counts: FATAL 0, MAJOR 5, MODERATE 5, MINOR 3.
