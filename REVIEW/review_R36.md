# Review R36 (final rejector): "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"

Target: Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy. Manuscript v3 in REVIEW/kit.

Access: I followed REVIEW/kit/README.md. I did not open STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, or the earlier review, response, issue or author-claim files. I read the manuscript, tables, Figure 3, src/bpdrift/*, scripts/a3_traincv.py, scripts/a3_statistics.py, scripts/a4_statistics.py and experiments/PREREGISTRATION.md. I also checked committed results (statistics_a4.json, rescore_task_level.csv, rescore_subsets.json, task_level_v2.csv, A6_DECISION.md), the frozen data (v1 and v2) and the splits. I ran no models and accessed no test set. Every number below comes from committed result files or training/frozen data.

## Summary of the submission
The authors link NCBI antibiograms to AMRFinderPlus genotypes (30,444 isolates, 53 tasks, 7 species). They compare ways of handling censored MICs with XGBoost AFT and other learners on held-out submitters and on later submissions. The registered hypotheses failed: the likelihood did not improve bAcc (RQ2), breakpoint portability gave no advantage (RQ3), and the A1 confirmation failed. The paper's current claims come from later analyses on training data only:
- discarding censored records costs about 0.19 bAcc, mostly through within-laboratory selection;
- an interval likelihood helps only when censored readings straddle the breakpoint (synthetic re-censoring);
- collapsing censored values understates determinant shifts (simulation).

## Fatal reason
**R36-1 (FATAL): the manuscript has no accountable, verified authorship and its data statement is unfulfilled.** The Generative AI statement says: "Until this sentence is completed by the authors, no human verification has taken place." Several required parts are still placeholders: Author Contributions, Funding, the AI model name, the repository URL and the Zenodo DOI. The same AI system chose the journal and topic, ran every analysis, wrote the text and generated the 30+ "peer-review" rounds that drove six amendments.

Frontiers' authorship and AI policies, and COPE, require named human authors who take responsibility for the content. No editor can send out, or accept, a paper whose own statement says no human has checked it. The text also says "Data, splits, code and every per-seed result are released", which is false for any reader until the URL and DOI exist.

This defect is not cosmetic. With this many forking paths (R36-2), human verification is the only remaining safeguard.

On the science alone, I did not find a coding error that invalidates the main real-data result. Discarding censored records costs about 0.19 bAcc, and this held up on every check I made: twins removed, independent isolates, broth-microdilution records only, species-level tests. My scientific case for rejection is therefore R36-2 together with R36-3 and R36-8. These make the paper's actual novel claims either unconfirmed or overstated.

## Major issues

**R36-2 (MAJOR). Every confirmatory test of the new claims failed or could not be run.**
- Location: Title, Abstract, 2.11, 3.2–3.4, Conclusion.
- Evidence (PREREGISTRATION and manuscript):
  - RQ2 on bAcc was not supported (+0.019, CI −0.002 to +0.043).
  - RQ3 was not supported.
  - The A1 fresh-task confirmation failed.
  - A5-H1 (straddling cells on real editions) could not be tested: 0 eligible cells.
  - A6-H2 (interval beats collapse on real re-censored MICs) was inconclusive in all scenarios.
  - The registered failure rule in PREREGISTRATION line 50 ("report the audit and the negative modelling result honestly, and the project returns to E.6.5") was followed by more novelty iterations.
  - The manuscript says an internal benchmark rated the earlier versions low on novelty, and that this motivated A1, A3 and A4.
- What remains: the claims that survive on real held-out data are (i) discarding about 78% of labels, chiefly the resistant tail, hurts, which follows from the censoring itself; and (ii) the likelihood lowers exact EA. The straddling mechanism is shown only on synthetic panels whose limits lie below the breakpoint. That situation affects 0.1% of records in the median real task.
- Why it matters: the title and contributions present post hoc training-CV and simulation findings as the paper's results. The test sets were accessed 2,730 times and the comparator rule was revised after test results were seen.
- Fix:
  - Present the paper as exploratory throughout, title included.
  - Confirm the straddling mechanism and the determinant-shift bias on genuinely new data, for example a later NCBI pull or an independent collection with wider-range panels. Panels designed around old breakpoints, such as polymyxins, are natural candidates.
- New experiment needed: yes.

**R36-3 (MAJOR). The primary inference is anti-conservative with 6–7 clusters, and the authors' own species-level analysis contradicts several "supported" claims.**
- Location: 2.10; Tables 3–5; results/a4/statistics_a4.json.
- Evidence:
  - The percentile two-stage cluster bootstrap with k = 7 is known to be too narrow.
  - C. coli and C. jejuni are counted as separate clusters despite shared NARMS submitters and determinants. With one Campylobacter cluster, the smallest attainable sign-flip p for k = 6 is 0.031.
  - The repository's S5 species-level t-intervals and sign-flip tests disagree with claims the text reports as supported:

| Claim in text | Bootstrap CI | Species-level t-interval | Sign-flip p |
|---|---|---|---|
| Hierarchical classifier − rule, prevalence threshold (+0.028) | [+0.006, +0.056] | [−0.003, +0.044] | |
| Size share of the discard penalty (0.055) | | [0.006, 0.075] | 0.0625 |
| External discard penalty | | | 0.0625 |
| Independent-isolate discard penalty | | | 0.0625 |
| AFT − constant, external exact EA | | [−0.346, +0.009] | 0.109 |
| E1/S2 straddle gain | | [−0.009, +0.321] | |

  - E6 rests on 4 species, where the smallest possible sign-flip p is 0.125. The bootstrap there has very few distinct resamples, yet "+0.042 (CI +0.012 to +0.070)" is reported.
- Why it matters: "supported" is the paper's decision rule, and it labels as supported several effects that do not hold up at the level where independence is plausible.
- Fix:
  - Make species-level (or genus-level) inference primary, or use a small-cluster-corrected method such as a wild cluster bootstrap or CR2/Satterthwaite.
  - Merge the Campylobacter clusters.
  - Report the t-interval and sign-flip p next to every CI in Tables 3–7.
  - Downgrade the affected claims.
- New experiment needed: no (reanalysis).

**R36-8 (MAJOR). The determinant-effect claim in the title and recommendations is not supported on real data.**
- Location: Title ("inform … determinant effects"); Abstract; 3.4; Discussion ("An interval-censored likelihood is the appropriate tool for estimating what determinants do to the MIC").
- Evidence:
  - The only real-data validation (A6 T2) found the interval model's advantage inconclusive (+0.14, CI −0.48 to +0.76), and both estimators biased low (interval −0.68).
  - The real-data E9 comparison has no ground truth. Its reference, the interval estimate, is not identified for 31/155 families (>8 dilutions, up to 18.7 dilutions, a roughly 400,000-fold MIC shift). Figure 3C is dominated by these points.
  - The S1 "known truth" is generated from ridge-penalised interval fits of the same model class, clipped to 0–8 dilutions. Its result (collapse −1.95) depends on that clipping and generation.
  - The T2 reference is itself an exact-only fit. E9 calls this the most biased estimator (−3.65), so T2 says nothing about the real right tail.
  - Exact-only versus interval is never tested against a real reference.
- Fix:
  - Build a real reference: isolates or determinant families measured on extended-range panels by some submitters and censored by others. Fit with the censoring imposed and compare.
  - Otherwise, remove "determinant effects" from the title and soften the recommendation to "collapse understates shifts in simulation; no estimator was shown accurate on real data".
- New experiment needed: yes (or rewording).

## Moderate issues

**R36-4 (MODERATE). Hyperparameters differ between treatments in E1/E2.**
- Location: 2.12; scripts/a3_traincv.py (`best(task,"aft_xgb")`).
- Evidence:
  - E1 fits the collapse treatment with the configuration, including σ and distribution, tuned for the interval likelihood on real data.
  - S4 shows that configuration choice alone moves the real-data interval − collapse contrast from +0.028 (AFT configuration) to +0.001 (collapse configuration).
  - In E2 the all-records configuration was selected as the best of 12 on the same GroupKFold folds it is then scored on. The exact-only and size-matched subsamples, about 22% of n, get that configuration untuned.
- Why it matters: E1 is the evidence for the title mechanism. Part of the +0.063 to +0.143 gains may be configuration mismatch rather than likelihood.
- Fix: in E1, tune each treatment by nested CV within the training fold, or at least give the collapse the abl_aft_exactified configuration. In E2, use nested tuning for every arm.
- New experiment needed: yes (training data only, cheap).

**R36-5 (MODERATE). Results at the training-prevalence threshold are reported selectively, and AFT probabilities rest on a fixed hyperparameter.**
- Location: 3.5; E4; Table 2 (ECE).
- Evidence:
  - At the prevalence threshold the AFT model is below the rule (−0.031) and below the CLSI 2026 classifier (−0.032) in all 7 species (sign-flip p 0.016 each).
  - It is also below the hierarchical classifier (−0.058, supported), hierarchical linear interval regression (−0.059) and hierarchical regression (−0.040).
  - The text reports the favourable "hierarchical classifier beat the rule" but not that the censoring-aware model is the weakest learner at a calibrated operating point.
  - XGBoost AFT does not estimate σ. P(NS) = 1 − F((ln bS − μ)/σ) with σ a tuned constant, so AFT ECE and prevalence re-thresholding depend on an arbitrary scale. At a threshold of 0.5, σ does not affect the call at all.
- Fix: report all E4 contrasts in the main text, which S7(c) already promised. State that AFT probabilities are not calibrated by design, or calibrate σ (or apply Platt scaling) on inner folds.
- New experiment needed: no (re-score stored predictions, already logged).

**R36-6 (MODERATE). The major-error rate does not match its definition.**
- Location: 2.9; 3.5; Figure 7B; `evaluate()` in src/bpdrift/experiment.py.
- Evidence: `me_std = pp[c3=="S"].mean()` with `pp = p_ns >= 0.5`, where under CLSI p_ns is P(MIC > S breakpoint). The code therefore counts S isolates predicted I or R as major errors, but Methods define ME as "susceptible isolates called resistant". Minor errors are not reported anywhere.
- Why it matters: the acceptance-limit counts (5/53 AFT, 8/53 rule; ME ≤ 3%) and Figure 7B misapply Humphries et al. (2018), and the comparison penalises methods differently. The MIC models could output three categories.
- Fix: derive S/I/R calls from predicted MICs, report VME, ME and minor errors under M52/ISO 20776-2, and apply the acceptance criteria only to methods that give three categories.
- New experiment needed: no.

**R36-7 (MODERATE). The external and "independent" results rest on very small per-task samples.**
- Location: 2.5; 3.5; 3.8; Abstract and Conclusion (the rule is better on independent isolates).
- Evidence (from committed task-level files):
  - External set: 15 of 50 tasks have fewer than 20 minority-class isolates and 8 have fewer than 10. Salmonella gentamicin has 1 R and ceftriaxone 2 R, and the Salmonella external set totals 37 isolates.
  - Independent locked subset: median 61 records per task, median minority class 15, and 14 tasks with fewer than 10 minority isolates.
  - The text's "3,334 of the 7,924 locked-test and 3,126 external isolates" pools both sets, while it is cited for a locked-test result.
- Why it matters: bAcc on 1–10 minority isolates is very noisy, and equal task weighting gives these tasks full weight. The headline "rule better on fully independent isolates" rests on this subset.
- Fix: report locked-only isolate counts and per-task class counts, use an inverse-variance or minimum-minority-count weighting sensitivity, and exclude tasks with fewer than 10 minority isolates.
- New experiment needed: no.

**R36-9 (MODERATE). Breakpoints are used where clinical reporting is not appropriate.**
- Location: 2.4–2.5; Table 1.
- Evidence: Salmonella gentamicin and Salmonella cefoxitin are tasks (2 of 6 Salmonella tasks). The lookup falls back to Enterobacterales breakpoints, but CLSI M100 states that aminoglycosides and first/second-generation cephalosporins and cephamycins are not clinically effective against Salmonella and should not be reported as susceptible. Human clinical breakpoints are also applied to animal and food isolates (acknowledged).
- Why it matters: readers in this section will see this as a clinical-labelling error, and the "acceptance limit" framing becomes meaningless for these tasks.
- Fix: drop or flag these tasks, or use ECOFFs for them and for non-human isolates as a sensitivity analysis.
- New experiment needed: no (re-score).

**R36-10 (MODERATE). The censoring comparators are weak.**
- Location: 2.7; 2.12 E1; 3.3.
- Evidence: the "collapse" maps ">x" to 2x, which for x below the breakpoint creates false susceptible labels. Every interval-likelihood gain in E1 comes from these cases. The obvious practical alternatives are missing: drop only category-indeterminate readings from categorical training, substitute with a larger offset, or fit a parametric Tobit/interval model with σ estimated. Discarding all censored records is a weak baseline that few current genome-to-MIC studies use; the closest prior work collapses or encodes them (Nguyen et al.; Batisti Biffignandi et al.).
- Fix: add at least the "indeterminate-as-missing" and estimated-σ comparators to E1 and to the real-data comparison.
- New experiment needed: yes (training data only).

**R36-16 (MODERATE). Clarity and readability.**
The Methods are mainly a study history: six amendments, 14 deviations, E1–E9, S1–S8, T1–T2 and nine access counts. Results interleave registered, post hoc and exploratory statements in nearly every paragraph. A clinical-microbiology reader cannot tell what is confirmatory.
- Fix: one table of hypotheses with their status (registered/post hoc, data used, outcome); move the history to the Supplement; keep two or three questions in the main text.

## Minor issues
- **R36-11. The off-series QC is described inaccurately.** Of the 1,515 removed records, 289 are E-test half-dilution readings (1.5, 0.75, 0.38, 3, 6, 24, 48), which should be rounded up to the next dilution per CLSI/EUCAST rather than discarded. Reversed-order TMP-SMX strings ("9.5/0.5", "19/1", "304/16") were also dropped rather than parsed. Correct the description in 2.2 and round or parse these records.
- **R36-12. Database versions differ by split.** The share of genotypes from the 2025 reference database is 29% in training, 50% in the locked test and 0.9% in the external set. This feature-shift source is not reported; report it and add it as a limitation.
- **R36-13. The breakpoint lookup does not follow the stated rule.** `lookup()` sorts by site preference before `rank_index`, so a genus- or order-level row without a site beats a species-level "Non-meningitis" row. This contradicts "most specific organism level" in 2.4. List the task/edition pairs affected.
- **R36-14. Counts do not match.** isolate_splits.csv gives 19,414/7,926/3,135 isolates (and rescore_subsets.json gives n_locked 7,926), against 19,394/7,924/3,126 in the text. Platform shares ignore the spelling variant "Sensititer" and omit Microscan.
- **R36-15. Figure 3 problems.** The straddling and determinate triangles in panel A, which carry the paper's mechanism, have no CIs, and the x-axis uses nominal fractions although the text says realised fractions differ (22% vs 25%, 58% vs 40%). Panel C's axis is dominated by unidentified interval estimates down to −17 dilutions; truncate it or mark those points.

## Check against real_reviewer_patterns.md
- **Handled adequately:**
  - A1 (breakpoint editions)
  - B1/B2 (lineage and leakage: SNP-cluster and twin analyses)
  - C1 (held-out labs and later submissions)
  - D1/D2 (rule and majority baselines)
  - G2/G3 (versions pinned)
- **Weak:**
  - A2/A4: the counts exist, but minority counts in the evaluation subsets are tiny (R36-7).
  - A3: platform heterogeneity is not modelled, and E-test readings were removed (R36-11).
  - C2: ME is mis-defined and minor errors are missing (R36-6).
  - C3: CIs are anti-conservative (R36-3).
  - F2: mechanistic and determinant claims are overstated (R36-8).
  - G1: the repository URL and DOI are placeholders (R36-1).
  - H2/H4: clarity (R36-16).

## Number of MAJOR and MODERATE issues
There are 3 MAJOR and 7 MODERATE issues, 10 in total, so the requested minimum of 5 is met. Every issue rests on verifiable evidence from the code, committed results or the frozen data.

## Scores (1–10)
- Novelty: 3. Keeping censored data is expected, the likelihood gain is null on real data, and the mechanism is synthetic.
- Rigour: 4. The study is thoroughly controlled and transparent, but it went through many forking paths, used the test sets repeatedly, and revised the comparator after seeing test results.
- Statistics: 4. Inference rests on 6–7 clusters with anti-conservative CIs, and ME is mis-defined.
- Reproducibility: 6. Code, frozen data and logs exist locally, but the public URL and DOI are missing and nothing has been human-verified.
- Clarity: 3.
- Journal fit: 5. The topic fits; the clinical breakpoint handling and the presentation do not.

## Recommendation
**Reject.** One fatal issue (R36-1): no accountable human verification, and placeholder authorship and data statements. Scientifically, the paper's novel claims are either unconfirmed by any registered test on real data (R36-2, R36-8) or rest on anti-conservative few-cluster inference (R36-3). The one robust finding, that discarding censored MICs hurts susceptibility prediction, is expected and not enough for publication. A resubmission would need human authors who verify and take responsibility for the work, confirmation on new data, small-cluster-correct inference, and a much shorter, hypothesis-centred presentation.

Counts: FATAL 1, MAJOR 3, MODERATE 7, MINOR 5 (16 issues).
