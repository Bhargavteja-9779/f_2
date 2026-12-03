# Review R45: integrity and leakage audit (manuscript v7)

## Scope of audit
I read the kit materials allowed by REVIEW/kit/README.md: manuscript.md, the Supplementary Material text, and REVIEW/real_reviewer_patterns.md. I also read results/test_access_log.csv, experiments/PREREGISTRATION.md (the v1 protocol, D1–D15 and A1–A7) with its git history, the first-commit times of the results directories, REVIEW/similarity_report.md, manuscript/references/verification.csv, and data/ (DATASETS.md, LEAKAGE_AUDIT.md, the frozen parquet, the splits), plus the analysis scripts that touch test predictions. All git commands were read-only (log, show, diff). I did not run any release or test-set evaluation; the recomputations used only the frozen data and the committed results JSON/CSV files. I did not read STATE/, benchmark/, NEGATIVE_RESULTS.md, earlier reviews or responses, or the issues/author_claims files.

## Findings by area

**Test-set access counts.** The log has 2,838 rows. Grouped by reason, the rows match the Methods 2.11 breakdown exactly: 657, 260, 212, 212, 1,287, 44, 3, 2, 53, 106, 1 and 1. The four v1 units that were logged twice match D1. Model code (src/, run_all.py) did not change between the commits recorded during any release run; only scripts/ changed. **However**, at least two post-A4 analyses re-score stored test predictions without logging (R45-1). This contradicts the explicit claim "from A4 on, every such analysis is logged".

**Undisclosed test-driven decisions.** The decisions shaped by test results (the hierarchical features, the rule correction, the A2 corrections, the A7 binary refit) are disclosed as test-informed. The motivation for A5 (a failed novelty benchmark gate) is omitted from the main text's history (R45-2). The Holm family was composed after most of its members' test results were known (R45-4).

**Pre-registration compliance.** Every amendment commit precedes its first results commit:
- A1: 09:25:02 vs dev 09:25:02 and first access 09:25:34
- A2: 16:17:56 vs first access 16:18:47
- A3: 07:48 vs 07:51
- A4: 05:41 vs 05:43
- A5: 06:14 vs 06:16
- A6: 06:38 vs 06:39
- A7: 07:44 vs 07:46

Seeds (0–9, 20261130), the splits, the 12-configuration budget and the bAcc selection criterion match the protocol. Deviations from the protocol:
- the estimand changed from the median to the genus mean (D15, disclosed);
- the families changed (disclosed as secondary);
- the learning curve has wrong comparators and is not reported (D5);
- rank-biserial is not reported (D10);
- the Brier score was registered but is not reported, and no deviation is recorded for it (R45-9).

The E2 formula error (D12) was fixed and disclosed. The A5 inclusion rule was relaxed after the cell counts were seen (D14, disclosed and labelled exploratory). The A6 reporting rule was honoured: T2 failed and this is stated.

**Selective reporting.** aft_hier_mono was evaluated on the test sets (69 accesses) but appears nowhere in the manuscript. Its locked bAcc was 0.880 vs 0.879 for aft_hier, so the omission is not favourable. The learning-curve output remains in the repository, disclosed via D5.

**Citations.** All 41 references carry DOIs, and all 41 are in verification.csv as verified. Live checks against api.crossref.org compared first author, year, title words and volume for all 40 Crossref DOIs. All 40 matched; eight needed a retry after rate limiting. The Zenodo DOI (Shuaibu 2026) resolves through doi.org (HTTP 302 to zenodo.org) and is correctly flagged as non-peer-reviewed. The similarity report flags one generic 8-gram (the CLSI name), which is not a concern.

**AI disclosure.** The role of the AI is described candidly: it chose the topic and journal, ran the analysis, wrote the text, and generated the simulated reviews. But the model name and version, the end date and the human-verification sentence are placeholders, and the statement says no human verification has taken place (R45-3).

**Data licences.** NCBI data are public. The AMR R package is GPL-2 and pinned to commit bcd1d06. There is no repository LICENSE file. CLSI breakpoint values are redistributed through a GPL package; this is acceptable, but it should be stated in the Data Availability statement.

**Leakage.** There is no isolate overlap between splits, and no submitter-group overlap within a species. Overlaps with training that the manuscript discloses:
- 52% of locked-test isolates share a SNP cluster with training isolates;
- 64% belong to a BioProject that also has training isolates;
- 66% come from an institution that also contributed training isolates;
- only 948 locked-test isolates are independent of training in institution, BioProject and SNP cluster.

LEAKAGE_AUDIT.md is stale (R45-10).

**Code–paper consistency.** I spot-checked 21 numbers by recomputing them from data/frozen/mic_long_v2.parquet, the split files and results/a7/statistics_a7.json. All of them matched:
- data set: 30,444 isolates; 417,895 records; 58% censored; 115 submitter groups;
- splits: 19,394 training, 7,924 locked-test and 3,126 external isolates; 53 tasks in 7 species;
- isolates from the USA: 78%; AMRFinderPlus database versions: 6; Vitek 12%, Phoenix 11%, no platform 31%;
- readings gained by the A7 truth fix: 378 / 325 / 31;
- F1 = 0.1705, Holm p 0.087;
- F2 = 0.153;
- F5 = +0.015 (median 0.000);
- F7 = 1.458 (CI 0.88–2.03), Holm p 0.010;
- W3 collapse bias −2.44 (−3.25 to −1.64) and interval bias +0.10 (−0.54 to +0.75);
- cefotaxime: 93% non-susceptible in training, minimum probability 0.55, 74% / 15% non-susceptible in the test sets;
- the access breakdown sums to 2,838.

## Issues

**R45-1 (FATAL): unlogged test re-scoring after A4, contradicting Methods 2.11**
- *Location:* Methods 2.11 ("from A4 on, every such analysis is logged"); Results 3.8, the E. coli cefotaxime paragraph.
- *Evidence:*
  - scripts/a7_cefotaxime_diag.py (committed 2026-12-03T08:20, cb7bb77) reads results/a7/isolate_preds.parquet and computes locked/external predicted-NS shares and true NS shares (`y_v7`). Its docstring says "no new test-set access".
  - The last log row is 08:07:12, so this run is not logged.
  - The output (74% locked, 15% external NS) is reported in Results 3.8. This is a post hoc error analysis on test labels, which is exactly the class of analysis A4 says must be logged ("error, subgroup, SHAP-on-test, post hoc").
  - scripts/a7_statistics.py (`score_preds`) re-scores stored runs_v2 aft_xgb/amrfinder_rule and runs_a7 binary test predictions against the corrected truth. It was committed and run at 07:51, 07:57, 08:04, 08:09 and 08:23. The first two runs used *partial* V2 release results while that release run was still in progress (interim looks). None of these runs is logged.
  - Commands: `git log -- results/a7/ecoli_cefotaxime_diag.json results/a7/statistics_a7.json`; `grep log_test_access scripts/a7_*.py`.
- *Why it matters:* The access count is the paper's main safeguard against test-set reuse. The stated count is therefore incomplete, and a specific policy claim is false. Interim statistics computed during a release run are undisclosed looks at the test results.
- *Exact fix:*
  - Append log rows for every execution of a7_cefotaxime_diag.py and a7_statistics.py (reconstructed from the git timestamps, flagged "retrospective").
  - Correct the 2,838 total and the sentence "every such analysis is logged".
  - Add a deviation D16 describing the unlogged re-scorings and the interim looks.
  - Label the cefotaxime analysis as post hoc.
- *Needs new experiment:* n.

**R45-2 (FATAL): incomplete disclosure of novelty-driven amendments**
- *Location:* Methods 2.11 ("Amendments A1, A3 and A4 were also motivated by an internal benchmark…").
- *Evidence:* PREREGISTRATION.md, Amendment A5, "Why": "Benchmark gate v5 failed on novelty only (benchmark/benchmark_report_v5.md)".
- *Why it matters:* The main-text history understates how many analyses were added in pursuit of novelty after the confirmatory hypotheses failed. This is a garden-of-forking-paths disclosure that readers rely on.
- *Exact fix:* Change the sentence to "Amendments A1, A3, A4 and A5…", and state that A5's registered hypothesis A5-H1 was not testable.
- *Needs new experiment:* n.

**R45-3 (MAJOR): AI statement and back matter not submission-ready**
- *Location:* the Generative AI Statement, Author Contributions, Funding and Data Availability sections.
- *Evidence:* The model name and version, the end date, the CRediT roles, the funding and "[REPOSITORY URL]/[Zenodo DOI]" are all placeholders. The statement says "no human verification has taken place".
- *Why it matters:* Frontiers requires named, accountable authors, a specific statement of AI use, and public data and code (pattern G1). As it stands, no human vouches for any number.
- *Exact fix:*
  - Insert the exact model ID and dates.
  - Complete the human verification against AUTHOR_VERIFICATION_CHECKLIST.md and state it.
  - Mint the Zenodo DOI and add the repository URL.
  - Add CRediT roles and funding.
- *Needs new experiment:* n.

**R45-4 (MODERATE): Holm family composed after the results were seen**
- *Location:* Methods 2.10; Amendment A7 W0; D15.
- *Evidence:* A7 (registered 2026-12-03 07:44) defines F1–F8. By then the test results for F1–F4, F6 and F8 had been available since 2026-12-01/02 (runs_v2, a3, a4). The Methods text calls the family "fixed" and mentions only the estimand change as post hoc.
- *Why it matters:* The choice of which claims enter the multiplicity family was informed by the results. Holm is conservative, but omitting contrasts (for example the RQ2 exact-EA losses, or the A1 hierarchical gains) from F changes what the Abstract can say.
- *Exact fix:* State that the composition of F was chosen after the results were seen. List the Abstract-level contrasts excluded from F, and report Holm over a broader family as a sensitivity analysis.
- *Needs new experiment:* n.

**R45-5 (MODERATE): the only supported contrast is partly true by construction**
- *Location:* the Abstract; Results 3.4; scripts/a7_e9_sim.py.
- *Evidence:*
  - W3 is the third simulation design, after S1 (circular) and T1.
  - Its shifts of 0–10 dilutions put 208 of 221 families at ≥50% right-censoring.
  - The oracle is the additive linear fit, which is the estimand the linear interval model targets.
  - On real re-censored MICs (T2) there was no advantage: +0.14 (CI −0.48 to +0.76).
- *Why it matters:* The Abstract's single "survived correction" result is a property of the chosen data-generating process, not evidence about the data.
- *Exact fix:* Report F7 as a simulation property, not a finding. Move T2 into the same Abstract sentence as the primary real-data check. Disclose that W3 was designed after S1 and T1.
- *Needs new experiment:* n (optional: W3 with shifts restricted to the observed panel range).

**R45-6 (MODERATE): a single-laboratory genus treated as an independent unit**
- *Location:* Methods 2.10; results/a7/labboot.json.
- *Evidence:* V3 lists n_labs = 1 for Staphylococcus in the locked test.
- *Why it matters:* One of the six "independent" units is a single laboratory. Laboratory and genus effects are confounded, and the two-stage bootstrap is degenerate for that genus.
- *Exact fix:* Report the number of test laboratories per genus in Table 1. Add a leave-one-genus-out analysis (dropping Staphylococcus) for F1–F8.
- *Needs new experiment:* n.

**R45-7 (MODERATE): spin in the Abstract and Conclusion**
- *Location:* the Abstract and the Conclusion.
- *Evidence (statistics_a7.json):*
  - F8: the genus mean is −0.243 (median −0.158), so AFT's exact EA is markedly *worse* than predicting the training mode.
  - F1 and F2 are "not established" (Holm p 0.087 and 0.125), yet the text says discarding "lowered" accuracy and the paper recommends keeping censored MICs.
- *Why it matters:* The causal and normative wording outruns the paper's own inference rule.
- *Exact fix:*
  - Write "MIC models were less accurate than the constant predictor on exact MICs (−0.24, not established)".
  - Write "was associated with lower bAcc (not established)".
  - Frame the recommendation as a hypothesis.
- *Needs new experiment:* n.

**R45-8 (MINOR): deviation list out of date**
- *Location:* Methods 2.11 and the Supplementary Material paragraph, both of which say "D1–D14".
- *Evidence:* D15 exists in PREREGISTRATION.md and the Supplement, and Methods 2.10 cites it.
- *Fix:* Change the text to "D1–D15".
- *Needs new experiment:* n.

**R45-9 (MINOR): unreported test-evaluated outputs**
- *Location:* results/raw_results.csv; PREREGISTRATION.md §8 (Brier) and A1 (aft_hier_mono).
- *Evidence:* aft_hier_mono has 69 logged accesses and is not mentioned in the manuscript. The Brier score is computed for every method but is not reported, and no deviation is recorded for it.
- *Fix:* Add both to the Supplement, or record a deviation for each.
- *Needs new experiment:* n.

**R45-10 (MINOR): stale leakage audit**
- *Location:* data/LEAKAGE_AUDIT.md.
- *Evidence:* It gives the v1 counts (7,926 / 3,135 isolates; 0.515 / 0.149 SNP-cluster overlap) and does not mention institution aliases.
- *Fix:* Regenerate it from the v2 data with the A7 alias rule.
- *Needs new experiment:* n.

**R45-11 (MINOR): D11 narrative does not match the log**
- *Location:* D11; Methods 2.11.
- *Evidence:* The three A3 re-scoring rows fall at 07:51, 08:15 and 08:33 on the same day. The E6 release evaluation (08:10–08:15) ran between rows 1 and 2. Yet D11 says the interruption came at "a session end" with "no decisions taken between" the rows, and Methods says "interrupted twice".
- *Fix:* Make the D11 text and Methods 2.11 consistent with the log.
- *Needs new experiment:* n.

## Checklist against real_reviewer_patterns.md
| Pattern | Status |
|---|---|
| A1 censoring and breakpoints | Addressed (versioned AMR commit, interval coding, A7 truth fix). |
| A2 imbalance | bAcc is primary. The cefotaxime case shows threshold failure. Addressed. |
| A3 AST method heterogeneity | Platform mix is disclosed but not modelled. Partial. |
| A4 per-class n | Table 1. Adequate. |
| B1 lineage | 52% SNP-cluster overlap; cluster-disjoint subset reported. Partial. |
| B2 leakage | 66% institution overlap and 948 independent isolates disclosed; LEAKAGE_AUDIT stale (R45-10). Partial. |
| B3 site confounding | Wide per-laboratory spread (0.52). Staphylococcus is one laboratory (R45-6). Weak. |
| C1 external validation | The external set was used repeatedly; no untouched confirmation. Weak, but disclosed. |
| C2 metrics beyond accuracy | VME, ME, ECE and EA reported; Brier missing (R45-9). |
| C3 uncertainty | Genus t-intervals with df = 5. Adequate but low-powered. |
| C4 splits and tuning | Documented. OK. |
| C5 overfitting | Grouped CV. OK. |
| C6 multiple testing | Holm over F, but F composed post hoc (R45-4). |
| D1 rule baseline | Present, but test-informed. OK. |
| D2 trivial null | Constant predictor beats the MIC models (R45-7). |
| D3 prior methods | Partial. |
| E1–E3 generalisation | US-dominated (78%); short temporal horizon. Disclosed. |
| F1/F2 interpretation | SHAP shares honest; mechanism claims hedged. Simulation claim overreaches (R45-5). |
| G1 data deposit | URL and DOI placeholders (R45-3). Not met. |
| G2/G3 pipeline and environment | Versions given. OK. |
| H1 TRIPOD | Not cited. Partial. |
| H2 clinical claims | Restrained. OK. |
| H3 novelty | Modest. |
| H4 clarity | Very dense; amendment-heavy Methods. Poor. |
| H5 figures | Not audited. |

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 3 |
| Statistics | 4 |
| Reproducibility | 6 |
| Clarity | 4 |
| Journal fit | 5 |

## Recommendation
**Reject in current form.** Two genuine integrity findings make this automatic:
- R45-1: test re-scoring that was not logged, contrary to an explicit Methods claim;
- R45-2: an incomplete disclosure of novelty-driven amendments.

Both can be fixed in the text without new experiments. After they are fixed, the paper should be resubmitted for another integrity check.

Issue counts: FATAL 2, MAJOR 1, MODERATE 4, MINOR 4 (11 in total). MAJOR + MODERATE = 5.
