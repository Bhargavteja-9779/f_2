# Review R29: integrity and leakage audit

Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (v3, REVIEW/kit/manuscript.md). Target journal: Frontiers in Microbiology.

## Scope
Rules in REVIEW/kit/README.md were followed. I did not read STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, or any prior review, response, issues or author_claims file. The draft of the previous, interrupted R29 instance was used only as a list of leads. I re-checked every finding kept here and dropped those I could not reproduce or that did not hold up.

What I read:
- the kit manuscript, tables and Supplementary_Material.pdf (extracted with pdftotext)
- experiments/PREREGISTRATION.md, with its full git history (8 commits, checked line by line for edits to registered sections)
- results/test_access_log.csv, results/*.json|csv, results/a3/*, results/A3_DECISION.md
- data/ documentation and frozen files, and the code in src/ and scripts/
- REVIEW/similarity_report.md and manuscript/references/verification.csv

What I ran or queried:
- all 37 reference DOIs against api.crossref.org, and against zenodo.org for the Shuaibu deposit
- scripts/similarity_check.py on v3
- re-derivations from committed result files only

No release or test-set evaluation was run, and no git state was changed.

Checks against REVIEW/real_reviewer_patterns.md, within this integrity remit:
- **B1/B2 (lineage and leakage):** disclosed. The overlaps are 52% shared SNP cluster and 64% shared BioProject; the twin removal in E7 was verified as a re-scoring only.
- **C1 (external validation):** present, but see R29-3 for what the text omits from it.
- **C3 (uncertainty):** species-cluster CIs throughout.
- **C4 (fold scheme):** misreported (R29-5).
- **F2 (mechanistic claims):** see R29-7.
- **G1/G2 (availability):** URL and DOI placeholders, and no licence (R29-10).
- **H1 (reporting):** study history incomplete (R29-2).

## Findings by area

### 1. Test access log vs Methods
- **Counts match.** results/test_access_log.csv has 2,675 rows, split by reason as v1 4 + 170 + 483 = 657, A1 confirmation 260, A1 secondary 212, learning curve 212, A2 1,287, A3 E6 44 and A3 re-scoring 3. This matches Sec 2.11 exactly.
- **Ordering is clean.** Registration commits came before the first access of each block: v1 at 05:00:32, first access 05:01:56; A1 at 09:25:02/09:25:19, first access 09:25:34; A2 at 2026-12-01 16:17:56, first access 16:18:47; A3 at 2026-12-02 07:48:21, first re-score 07:51:43 and E6 08:10–08:15. Every logged commit exists. The sections of PREREGISTRATION.md registered before testing were never edited afterwards (append-only).
- **Problems.** The logging rule is applied inconsistently. Re-scoring stored predictions is logged for A3 but not for scripts/extra_analyses.py, posthoc_v2.py or mechanism_censoring.py, all of which read locked and external predictions and test MICs. There are 69 accesses of aft_hier_mono, which the main text never mentions. The 3 "all_main_tasks × all_v2_methods" rows are not "task–method accesses" (R29-4).

### 2. Test-informed decisions
- **Disclosed:** the A1 hierarchical features (designed from a test-set error analysis), the A2 corrections, and E6 re-tuning after RQ3 was not supported.
- **Not disclosed in the main text:**
  - The A3 motivation: a novelty and interpretability "benchmark gate" failure, and the amendment titles "novelty iteration 1/2" (R29-2).
  - The post-test change to the rule comparator, which raised its mean bAcc by +0.044 and flipped AFT − rule from +0.030 to −0.015 (Table S3; R29-6).

### 3. Pre-registration compliance and seeds
- **Seeds:** 0–9 for all 19 methods (raw_results_v2.csv).
- **Splits:** 19,394 / 7,924 / 3,126, reproduced from the split file and mic_long_v2. The v2 file matches its SHA-256; it has 417,895 records, 30,444 isolates and 115 submitter groups.
- **RQ2 decision rule:** reported correctly. It was formally met on interval EA, and the authors decline to read this as support.
- **Undeclared deviations (R29-5):**
  - Brier score is not reported.
  - Median → mean as the effect measure.
  - The RQ3 non-inferiority test was changed.
  - E1 f = 0 reference and bias metric are not reported.
  - E5 ECE is not reported.
  - "5-fold" CV is stated, but 5 tasks have 3–4 folds.

### 4. Selective reporting (R29-3)
- **E4 at the prevalence threshold:**
  - AFT − CLSI 2026 classifier is −0.032 [−0.085, +0.001]. Non-inferiority is not shown, yet Sec 3.5 states non-inferiority, and only at 0.5.
  - AFT − rule is −0.031.
  - Table 4 shows only the E4 rows that came out "supported".
- **Table 7, external set:** the hierarchical AFT beats both matched comparators (CIs exclude 0), and on the fresh tasks it loses to the hierarchical classifier (−0.033 [−0.078, −0.007]). The text describes only the locked test. Omissions go in both directions, but in each case the text drops what the cluster-CI rule calls "supported".
- **Exploratory association:** ρ = 0.305 (p = 0.026) for the hierarchical pair is omitted, while the text says "no association".
- **Learning curve:** not reported (D5, disclosed). It is not self-serving.

### 5. Citation verification
- **All 37 DOIs resolve.** First author, year and title match Crossref/Zenodo and verification.csv.
- **Aselstyne et al.** resolves to a 2026 bioRxiv/openRxiv record under the 10.64898 DOI prefix.
- **Shuaibu (2026)** is a real third-party Zenodo deposit dated 2026-10-10 (CC-BY-4.0). Its description reports leave-one-study-out validation over 22 strata, and the manuscript's account of it leaves this out (R29-9).
- **Formatting faults:** see R29-12.

### 6. AI-use statement
- **Main text is accurate about the reviews:** it correctly says the simulated reviews were AI-generated and not independent.
- **Statement is incomplete:** the model name, version and end date are placeholders, and it states that "no human verification has taken place". The authors are placeholders.
- **Supplement contradicts the main text:** it reproduces "Fourteen independent review rounds" (R29-1).

### 7. Data licences
NCBI terms and GPL-2 (AMR package) are stated in data/DATASETS.md. Gaps:
- no LICENSE file in the repository
- no terms for the AMRFinderPlus catalogue
- CLSI copyright not addressed
- placeholder repository URL and DOI
- stale data/README.md, which still names v1 as authoritative (R29-10)

### 8. Code–paper consistency
**Verified:**
- 417,895 / 30,444 / 115 and the split sizes
- the E9 headline (−2.78 [−4.52, −2.13], 12/143, −3.59 at ≥50% right-censored, ρ = −0.42)
- the E2 and E3/E4/E6/E7 figures quoted in the text
- Table S3
- the access counts

**Inconsistent:**
- The SHAP "drug-relevant share" includes the rule indicator (R29-7). Without it the median is 42%, not 59%, and 30 tasks are below half, not 17.
- E9 "79%", "0.92" and "1.4 dilutions" are computed over 221 families, not the 155 reported (R29-8).

### 9. Similarity
The committed report was produced on v2 against abstracts only. I re-ran it on v3. At 8-grams it flags only reference titles plus one generic phrase and the COI boilerplate; at 6-grams, generic phrases. There is no plagiarism concern, but the report is stale (R29-11).

## Issues

### R29-1 — FATAL — No accountable human authorship; AI statement incomplete
- **Location:** Final_Manuscript.pdf p1; Back matter; Supplementary Methods A2.
- **Evidence:**
  - By-line "[Author One]1, [Author Two]2*".
  - Author Contributions and Funding are template text.
  - The Generative AI Statement contains "[AUTHORS: insert exact model name and version]" and "[date]", and states "Until this sentence is completed by the authors, no human verification has taken place."
  - The COI and Ethics statements are declared by "the authors", who do not exist yet.
  - Commit trailers record the model (Claude Opus 5.5), so the omission is not for lack of information.
  - The Supplement reproduces "Fourteen independent review rounds", contradicting Sec 2.11's correct "not independent".
- **Why it matters:** Frontiers, COPE and ICMJE require named human authors who take responsibility for every claim; AI cannot be an author. A manuscript whose own statement says that no human has verified it cannot be assessed as a scholarly submission. This is an integrity gate, not formatting. It is transparently disclosed, but it is unresolved.
- **Fix:**
  - Named human authors must complete manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
  - Insert the model name and version and the date range.
  - Replace the placeholder sentence with a signed verification statement.
  - Complete CRediT, Funding and COI.
  - Edit the Supplement's reproduced A2 text with an inline note, e.g. "independent [sic: AI-generated, not independent; see Sec 2.11]".
- **New experiment:** no.

### R29-2 — MAJOR — Study history in main text omits the novelty-gate motivation of A3 and the post-hoc origin of the headline findings
- **Location:** Sec 2.11; Abstract; Title; PREREGISTRATION.md A1/A3.
- **Evidence:**
  - Sec 2.11: "A second cycle of eight simulated reviews led to amendment A3."
  - The registered A3 "Why" reads: "The fresh E.6 rubric scoring of manuscript v2 failed the benchmark gate (interpretability and novelty below the reference set), and the cycle-1 reviews ..." A1 and A3 are headed "novelty iteration 1/2".
  - results/A3_DECISION.md calls E9 "the interpretability upgrade for the benchmark gate" and instructs "Reframe around" E1/E2/E9 for v3.
  - The title and the last three abstract sentences are carried by these A3 analyses. They were added after the registered RQ2 (primary bAcc) and RQ3 were not supported on test data.
  - E1/E2/E9 are train-only and were registered before running, so there is no test leakage. The problem is disclosure and framing.
- **Why it matters:** readers judge a registered study by which findings were planned. Here the title-level findings come from a third amendment whose motivation the main text understates, and the Supplement is not a substitute for the main-text history.
- **Fix:**
  - Rewrite Sec 2.11 to state that A1 and A3 were "novelty iterations" triggered after the registered hypotheses were not (fully) supported, A3 partly by an internal novelty/interpretability rubric.
  - Add one abstract sentence saying the controlled experiments (E1, E2, E9) were added by a later amendment, after the registered comparisons were known.
  - Label E1/E9 as secondary, amendment-registered analyses wherever they are presented as main findings.
- **New experiment:** no.

### R29-3 — MAJOR — Selective reporting of test-set contrasts
- **Location:** Sec 3.3 para 1, 3.5, 3.7; Tables 4, 7, S5; results/a3/statistics_a3.json.
- **Evidence (A3 registered E4 for every probabilistic method):**
  - At the training-prevalence threshold on the locked test, AFT − binary CLSI 2026 = −0.032 [−0.085, +0.001] and AFT − rule = −0.031 [−0.078, +0.010]. Neither appears in Table 4 or the text.
  - Sec 3.5 still states "The AFT model was non-inferior to the CLSI 2026 classifier", which is true only at 0.5.
  - Table 4 includes only the E4 contrasts verdicted "supported".
- **Evidence (Table 7, external set, main tasks):**
  - aft_hier − reg_exact_hier = +0.018 [+0.004, +0.040]
  - aft_hier − binary_harmonised_hier = +0.018 [+0.001, +0.052]
  - fresh tasks: aft_hier − binary_harmonised_hier = −0.033 [−0.078, −0.007]
  - All of these are "supported" under the paper's own rule; Sec 3.7 reports only the locked-test "did not differ".
- **Evidence (Table S5):** aft_hier − reg_exact_hier vs right-censored share gives ρ = 0.305, p = 0.026. The text says "no association".
- **Why it matters:** the paper defines "supported" as a CI that excludes zero and then does not report several contrasts that meet that bar or that break a stated claim (non-inferiority). Choosing which test-set contrasts to report after seeing them is selective reporting, even when the omissions go in both directions.
- **Fix:**
  - Report every E4 contrast at both thresholds and on both sets (a supplementary table is acceptable), and qualify the non-inferiority claim as threshold-dependent.
  - State the external and fresh-task Table 7 results in Sec 3.7.
  - Report all eight Table S5 correlations in the text, with the number of tests.
- **New experiment:** no.

### R29-4 — MODERATE — Test-access accounting incomplete and inconsistent
- **Location:** Sec 2.11; Sec 2.12; results/test_access_log.csv; scripts/extra_analyses.py, posthoc_v2.py, mechanism_censoring.py.
- **Evidence:**
  - A3 defines re-scoring stored predictions as a logged access (scripts/a3_rescore.py log_access).
  - The pre-specified error analysis, per-submitter, human-subgroup and isolate-bootstrap analyses (extra_analyses.py reads runs_v2 predictions and joins locked-test MICs), PH1/PH2 and the mechanism correlation do the same without logging.
  - Sec 2.12 even describes PH1/PH2 as "without new test-set access".
  - 69 accesses are of aft_hier_mono (16 + 53), which the main text never mentions.
  - The 3 A3 rows are each "all_main_tasks/all_v2_methods", so "2,675 task–method accesses" is not a coherent unit.
  - I found no evidence of an unlogged model evaluation (no results/runs_v2 commit predates its log row).
- **Why it matters:** the access count is presented as the study's safeguard against test-set reuse, so it has to measure one defined thing.
- **Fix:**
  - Define access consistently: either log all re-scorings, or count A3 re-scoring separately as "re-scoring events".
  - List every analysis that touched test predictions.
  - Mention aft_hier_mono and its test results (Δ vs aft_hier) in the Supplement.
- **New experiment:** no.

### R29-5 — MODERATE — Undeclared deviations from the registered protocol
- **Location:** Sec 2.8–2.10; PREREGISTRATION.md §6, §8, §9, A3.
- **Evidence:**
  - The Brier score was a registered secondary metric. It is computed (raw_results_v2.csv `brier`, statistics_v2 `brier_median`) and never reported.
  - The registered effect size was the median with a task bootstrap; the paper uses the mean.
  - The registered RQ3 non-inferiority test was a one-sided 97.5% bootstrap of the median; the paper uses a species-cluster CI of the mean.
  - A3 E1 registered an f = 0 reference and a bias metric, and E5 registered ECE; none is reported.
  - Methods says "5-fold", but C. coli ×3, A. baumannii imipenem (4 folds) and ampicillin-sulbactam (3 folds) used fewer folds.
  - D1–D11 list none of these. D10 covers only the rank-biserial correlation.
- **Fix:** add these to the deviations list, or report the registered quantities in the Supplement, and correct Sec 2.8.
- **New experiment:** no.

### R29-6 — MODERATE — Post-test change to the rule comparator not labelled test-informed
- **Location:** Sec 2.7; Discussion para 6; Abstract; Table S3.
- **Evidence:**
  - The intrinsic-gene exclusions and new drug keys were introduced "after review of the first analysis", i.e. after the v1 locked/external results had been seen.
  - Table S3: the rule's mean bAcc went from 0.845 to 0.889, and AFT − rule from +0.030 to −0.015.
  - The abstract's "A corrected AMRFinderPlus class rule matched every learner" rests on this change.
  - The Discussion says the corrections were "defined by the protocol and clinical standards rather than by their effect on results" and "reduced rather than created the advantages of the censoring model".
  - Which chromosomal genes count as intrinsic is an analyst judgement, not a protocol definition, and the corrections did create the rule's advantage.
- **Fix:** label the rule correction as test-informed in Sec 2.7 and the Discussion, as is done for the hierarchical features; report v1-rule vs v2-rule per task; soften the abstract to "a rule corrected after the first analysis".
- **New experiment:** no.

### R29-7 — MODERATE — SHAP "drug-relevant" share counts the rule indicator
- **Location:** Sec 3.8 last paragraph; Figure 7C; scripts/collect_values.py; results/shap_top10_aft_hier_v2.csv.
- **Evidence:** collect_values excludes only N:n_tokens. R:rule_hit has `subclass_covers_drug = True` and is the top-ranked feature in about a third of tasks. Recomputed:

  | Share computed | Median share | Tasks below half |
  |---|---|---|
  | Including rule_hit | 0.594 | 17 |
  | Excluding rule_hit | 0.421 | 30 of 53 |

- **Why it matters:** the text calls the 59% "SHAP mass ... on determinants whose catalogue subclass covers the drug". The rule indicator is not a determinant, it is the comparator's own output. With it excluded, most tasks rely mainly on non-drug-relevant features, which reverses the sentence "relied on drug-relevant determinants".
- **Fix:** report both shares; describe rule_hit separately; redraw Figure 7C.
- **New experiment:** no.

### R29-8 — MINOR — E9 denominator mismatch
- **Location:** Sec 3.4; scripts/a3_statistics.py L122–124.
- **Evidence:** `q = e9[e9.treatment == "interval"]` uses 221 families. The text reports 155 compared families. Restricted to those 155 the values are 78% (not 79%), Spearman 0.95 (not 0.92) and 0.94 dilutions (not 1.4).
- **Fix:** compute on the 155 families or state n = 221.
- **New experiment:** no.

### R29-9 — MODERATE — Prior work described in a way that overstates novelty
- **Location:** Abstract sentence 2; Introduction para 3; Discussion para 2.
- **Evidence:** the Zenodo record 10.5281/zenodo.23279195 (2026-10-10) describes "fold-level results ... under random K-fold, leave-one-study-out and label-permutation validation" over 22 study strata, under the title "... and random splits conceal the cost". The manuscript describes the deposit only by its scoring rule and claims the question was "argued but not tested across laboratories".
- **Fix:** describe its held-out-study design and findings accurately, and restate the novelty as multi-species, breakpoint-edition and determinant-effect analyses.
- **New experiment:** no.

### R29-10 — MODERATE — Licences and data availability
- **Location:** Data Availability; repository root; data/README.md; data/DATASETS.md.
- **Evidence:**
  - `git ls-files | grep -i licen` is empty.
  - [REPOSITORY URL] and [Zenodo DOI] are placeholders.
  - No terms are stated for the AMRFinderPlus catalogue annotations used for the features and the rule, and CLSI breakpoint copyright is not mentioned.
  - data/README.md says "mic_long_v1.parquet ... authoritative", while all reported analyses use v2.
- **Fix:**
  - Add a LICENSE for the code (e.g. MIT, or GPL-compatible if AMR-package-derived tables are redistributed) and a separate one for the derived data (e.g. CC-BY-4.0).
  - State the terms for the third-party sources.
  - Fill in the URL and DOI.
  - Update data/README.md.
- **New experiment:** no.

### R29-11 — MINOR — Similarity report stale
- **Location:** REVIEW/similarity_report.md.
- **Evidence:** generated at the v2 commit (2026-12-01), against abstracts only. My v3 re-run found only titles and boilerplate.
- **Fix:** regenerate on v3, against full texts where available and against the Shuaibu deposit.
- **New experiment:** no.

### R29-12 — MINOR — Reference details
- **Location:** References.
- **Evidence:**
  - Hammel 2003 is a CPT meeting abstract with no pages and an "&amp;" entity, yet it is used twice for priority claims.
  - Pesesky 2016 lacks article number 1887.
  - Holt 2026 lacks a volume or article number.
  - Everything else verified.
- **Fix:** correct the entries, and cite a full paper for the censored-regression priority claim or label Hammel as an abstract.
- **New experiment:** no.

## Severity counts
FATAL 1, MAJOR 2, MODERATE 6, MINOR 3.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 5 |
| Rigour | 4 |
| Statistics | 5 |
| Reproducibility | 6 |
| Clarity | 6 |
| Journal fit | 6 |

## Recommendation
**Reject in current form** (resubmission possible). The test-set log is genuine and well ordered, and I found no unlogged model evaluation and no fabricated citation. The FATAL finding is that no accountable human author has verified the work, and the manuscript states this itself. The MAJOR findings are an incomplete main-text study history and selective reporting of test-set contrasts. R29-1 must be resolved before any editorial assessment; R29-2 and R29-3 require text and table changes, not new experiments.
