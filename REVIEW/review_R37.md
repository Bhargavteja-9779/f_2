# Review R37: integrity and leakage audit

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy), kit v3 / manuscript v6.
**Reviewer role:** integrity and leakage auditor. Under the brief, any integrity finding is FATAL.
**Materials read:** REVIEW/kit (manuscript.md, PDFs as text, all tables). I also read results/test_access_log.csv, experiments/PREREGISTRATION.md with its git history, REVIEW/similarity_report.md, manuscript/references/verification.csv, results/*.json|csv, results/a3–a6, data/ and git metadata. I did not open STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, or other reviews, responses or issue files. I ran no release evaluation.

## Summary judgement

The study is unusually transparent about its history. Several things check out:
- The test-access counts in Section 2.11 match the log exactly.
- Every amendment was committed before its first result file.
- Seeds 0–9 are complete for every release unit.
- All 40 DOIs resolve to the cited works.
- The frozen data match their checksums.

I found no fabrication, no unlogged release refit, and no test-set leakage into the training or tuning of the reported models.

The manuscript still cannot be accepted, for four reasons:
1. **No human has taken responsibility for it.** The Generative AI statement itself says that no human verification has taken place (FATAL).
2. **The study's own registered reporting rules are applied selectively.** This happens in the Abstract and in the essential-agreement comparison.
3. **The study history leaves things out.** It does not say that A5 was also novelty-driven, and it presents the "straddling" mechanism, which the protocol itself calls post hoc, as a registered result.
4. **"Every test-set access was logged" is not true as written.**

## Verification performed

### 1. Test-access log against Section 2.11
`results/test_access_log.csv` has 2,730 rows. By reason:

| Phase | Rows | Section 2.11 |
|---|---|---|
| prereg-v1 release (3 invocations: 4 + 170 + 483) | 657 | 657 ✓ |
| A1 confirmation, fresh tasks | 260 | 260 ✓ |
| A1 secondary, main tasks | 212 | 212 ✓ |
| Registered learning curve (locked test only) | 212 | 212 ✓ |
| A2 corrected re-analysis | 1,287 | 1,287 ✓ |
| A3 edition-specific tuning | 44 | 44 ✓ |
| A3 re-scoring | 3 | 3 ✓ |
| A4 re-scoring | 2 | 2 ✓ |
| A4 multiclass fix | 53 | 53 ✓ |

Further cross-checks:
- **D1.** The four duplicated v1 units are confirmed: E. coli gentamicin binary_harmonised and binary_deposited, E. coli chloramphenicol multiclass, and E. coli cefoxitin binary_deposited.
- **A2 units.** Every task–method unit in `raw_results_v2.csv` (1,280 units) has a logged access. The 7 logged A2 units without results are all S. aureus–linezolid, which is consistent with D8.
- **Unreported method.** `aft_hier_mono` was evaluated on the test sets 69 times (16 A1-fresh + 53 A1-secondary). The manuscript never mentions it (see R37-5).
- **Logging change mid-run.** `run_all.py` changed how accesses are logged in the middle of the v1 release run (commit 8b2815e0, 05:08 on 30 Nov). After the change, a unit is logged only when a seed is actually evaluated. D1 says "three invocations of the same command" and does not mention this change.

### 2. Amendment timing (git commit time of the amendment text against the first result)

| Amendment | Registered (commit) | First result | Lag | Remarks |
|---|---|---|---|---|
| A1 | 30 Nov 09:25:02 (text fixed 09:25:19) | first fresh-task test access 09:25:34 | 15 s | Train-CV development results that chose the features were committed in the same commit. This is inherent to the design and disclosed. |
| A2 | 1 Dec 16:17:56 | first v2 access 16:18:47 | 51 s | ok |
| A3 | 2 Dec 07:48:21 | scripts 07:50:58; first re-score access 07:51:43; first E1 results 07:54:29 | 3.4 min | ok |
| A4 | 3 Dec 05:41:20 | S1/S2/S5 results 05:43:47; S3/S4 05:45:41; first access 05:45:03 | 2.5 min | **A4 draft scripts (`a4_e9_sim.py`, `a4_traincv.py`) were committed at 05:37:57, before registration.** S2, S1b and S5 re-analyse E1/E9 results that were already seen. |
| A5 | 3 Dec 06:14:59 | script and first task 06:16:12 | 73 s | D14 (06:34:10) came after all fold files (06:33:02) and after a 1-task statistics run (06:32:55); `cell_level.csv` was written at 06:34:27. This is consistent with the D14 wording, but it cannot be verified that the excluded cells' differences were not viewed. |
| A6 | 3 Dec 06:38:36 | script file mtime 06:39:04; T2 output 06:39:10 | 34 s | ok by timestamps. However, T2 repeats an analysis whose answer (−0.78) a simulated reviewer had already obtained, as the amendment itself states. |

No amendment text was edited after registration: the diffs from each registration commit to HEAD only add text. Every amendment therefore precedes its results on the git clock. Two caveats remain:
- The train-only runs have no start timestamps and are not logged.
- All 193 commits are authored by the agent itself, and the history can be rewritten. Without an external registry, "registered before any experiment was run" is self-attested (R37-7).

### 3. Deviations D1–D14
- **D1:** confirmed by the log. It omits the change to the logging logic (R37-5).
- **D2, D3, D6, D7, D9, D10:** accurate and disclosed.
- **D4:** vague ("addressed in A2 or listed as not done").
- **D5:** the registered learning curve was run (212 test accesses) and withheld. Its v1 output actually favours AFT (+0.016 to +0.040 bAcc over censored-as-exact regression), so withholding it is not self-serving. A registered analysis whose output exists should still be reported with caveats (R37-8).
- **D8:** confirmed (7 linezolid units logged, no results).
- **D11:** the three access rows are at 07:51, 08:15 and 08:33 on 2 Dec, consistent with the stated interruption.
- **D12:** a sign-inverted quantity reversed a headline conclusion in manuscript v3 ("74% explained by size"). It was corrected and disclosed, which is to the authors' credit. It also shows that the train-CV pipeline was not independently checked.
- **D13:** confirmed (05:45:03 and 05:49:43).
- **D14:** timing is consistent with the claim (see above).

### 4. Seeds
`raw_results_v2.csv` holds seeds 0–9 for all 1,280 units (15,636 rows per seed). Hyperparameter sampling is CRC32-seeded in v2, and bootstrap seeds are recorded. The train-only mechanism experiments use seed 0 only (R37-14).

### 5. Selective reporting
Registered and computed, but missing from the manuscript (R37-8):
- the learning curve;
- the Brier score;
- RQ4 on the cluster-disjoint subsets (RQ5);
- the full v1 results, which amendment A1 promised to report "unchanged";
- the registered median effect sizes;
- the significant external-set Holm test for the exactified AFT (p = 0.033);
- the significant hierarchical correlation in Table S5 (ρ = 0.305, p = 0.026).

None of these omissions is obviously self-serving, but the pattern is real.

### 6. Similarity report
The report is an in-house 8-gram comparison against 386 abstracts. It flags one sentence (a shared generic phrase with Sallam, 2025), which is harmless. The check is too weak to clear the paper: no full texts and no standard tool (R37-12).

### 7. Citations
I checked all 40 DOIs against Crossref; the Zenodo DOI I checked against the Zenodo API. All 40 resolve. First author, year, journal, volume and pages match the reference list.

I also checked the cited claims against abstracts for Aselstyne (label swaps of up to 19% after relabelling: supports the claim), Elseifi (generalisability review: adequate), Toussaint (censored ordered-interval GWAS: supports), Shuaibu (a Zenodo dataset deposited 10 Oct 2026 titled "Censored MIC values require a censored likelihood": correctly described as non-peer-reviewed), Pesesky, Humphries and Hammel.

Hammel et al. (2003) is a one-page meeting abstract (P24) (R37-13). Every in-text citation is in the reference list, and every listed reference is cited. I also re-ran the A5 NCBI claim: antibiogram[filter] returns 43,544 records, and restricting to 2026/11/29–2026/12/31[mdat] returns 0. The claim holds.

### 8. Licences
There is no LICENSE file. The GPL-2 AMR-package tables are redistributed, and they include CLSI breakpoints, which are CLSI copyright. The Data Availability Statement contains placeholders (R37-9).

### 9. Generative AI statement and accountability
See R37-1.

### 10. Leakage
I found no leakage into model fitting:
- Vocabularies, tuning and the task rule use training data only.
- The A3–A6 mechanism experiments use only training data.

Leakage of information into design choices is disclosed: the A1 features and the rule correction were informed by the test set. The S7 "independent" subset reverses the learner-versus-rule comparison, and the manuscript reports this.

---

## Issues

### R37-1 — FATAL — No accountable human author or human verification
- **Location:** Back matter (Generative AI Statement, Author Contributions, Funding); `manuscript/AUTHOR_VERIFICATION_CHECKLIST.md`; git history.
- **Evidence:**
  - The statement reads: "[AUTHORS: insert exact model name and version] … Until this sentence is completed by the authors, no human verification has taken place."
  - Author Contributions and Funding are template placeholders.
  - All 193 commits are authored by "Claude <noreply@anthropic.com>".
  - Every checklist item is unticked. The checklist also tells the authors to verify Section 2.11 against "deviations D1–D8, amendments A1 and A2", so a human who follows it would never check D9–D14 or A3–A6.
  - The AI "selected the journal and topic". The review rounds that drove the amendments were AI-generated.
- **Why it matters:** Frontiers (and COPE) require human authors to take responsibility for the content. AI tools cannot be authors. As submitted, nobody is accountable for the data, the code, the 40 citations or the claims. This is an authorship-integrity failure, not a formatting gap.
- **Fix:**
  - Named human authors personally carry out and document the verification: rerun `make analysis`/`make paper`, spot-check the numbers, and read the cited works.
  - Complete the Generative AI statement with the exact model and version and the dates.
  - Fill in CRediT roles and funding.
  - Update the checklist to D1–D14 and A1–A6.
  - State in the cover letter which analyses a human independently re-ran.
- **New experiment:** no.

### R37-2 — MAJOR — The registered S5 reporting rule is broken in the Abstract and Results
- **Location:** Abstract; Sections 3.3 and 3.8; Discussion; Conclusion; `results/a4/statistics_a4.json` (S2, S7).
- **Evidence:**
  - Amendment A4/S5 says a contrast in the Abstract or Conclusion may be called "supported" only if the species-cluster CI excludes 0 *and* the species sign-flip p < 0.05. Otherwise the text must say "supported at task level only".
  - The Abstract says discarding censored records lowered bAcc "also on isolates independent of training in laboratory, project and lineage". For that subset, S7 gives 0.175 [0.087, 0.247] with sign-flip p = 0.0625, i.e. "supported at task level only". The external-set penalty (0.178) is also p = 0.0625 and also task-level only.
  - The Abstract and Section 3.3 say the likelihood "helped only when censored readings straddled the breakpoint (+0.143; species-level p 0.062)". The verdict stored in statistics_a4.json is "supported at task level only", and the section heading presents it as an established finding.
- **Why it matters:** The authors registered this rule because 4–7 species clusters can make percentile intervals under-cover (A4 rationale). Applying it only where convenient defeats its purpose.
- **Fix:** Add "supported at task level only (species-level p = 0.06)" wherever these contrasts appear. Change the heading of Section 3.3 and the Conclusion's "only when" wording to match.
- **New experiment:** no.

### R37-3 — MAJOR — Primary inference is applied asymmetrically to the essential-agreement comparisons
- **Location:** Section 3.3 (paragraph on the two EA definitions); Discussion paragraph 2; `results/statistics_v2.json` → `RQ2EA_locked_test`.
- **Evidence:**
  - On the locked test, AFT minus censored-as-exact regression on exact EA is −0.146 with a species-cluster CI of [−0.252, +0.006]. Against the exactified AFT it is −0.147 [−0.255, +0.012].
  - Both intervals include zero, so by the paper's primary rule (Section 2.10) they are "inconclusive".
  - The text reports only the anti-conservative Holm p (< 0.001) and calls this the "opposite result on exact MICs". In the same sentence it dismisses the interval-EA gain (+0.030, CI −0.004 to +0.057) because its interval includes zero.
  - The Discussion says the model "is less accurate on exactly measured MICs, both under controlled censoring and on held-out laboratories". The held-out-laboratory half of that claim is not supported under the paper's own rule. The train-CV half is supported: S2 determinate stratum −0.075; S4 −0.154 and −0.182 with sign-flip p 0.016.
- **Why it matters:** Applying a looser inference standard to the result that fits the narrative is selective reporting of uncertainty.
- **Fix:** Report the species-cluster CI for the test-set exact-EA contrasts and call them inconclusive. Base the exact-EA claim on the train-CV experiments, and remove "on held-out laboratories" from the Discussion.
- **New experiment:** no.

### R37-4 — MAJOR — The study history is incomplete, and a post hoc mechanism is presented as registered
- **Location:** Sections 2.11, 2.12, 3.3 and 3.4; Abstract; Supplementary protocol A4, A5 and A6.
- **Evidence:**
  - **A5's motivation is omitted.** Section 2.11 says "Amendments A1, A3 and A4 were also motivated by an internal benchmark". The registered A5 text is titled "novelty iteration 4" and opens "Benchmark gate v5 failed on novelty only". The paper does not disclose that A5 was also novelty-driven.
  - **The S2 hypothesis came from the data.** A4 says the cycle-2 reviews had already suggested, from the E1 results, that the gain "may arise only when the synthetic limit leaves censored readings category-indeterminate". S2 then re-analysed those committed E1 results. The A5 rationale states explicitly that this mechanism "was found post hoc on synthetic censoring".
  - The manuscript nonetheless presents S2 as a registered amendment analysis. It puts S2 in the Abstract, in the heading of Section 3.3 and in the Conclusion, and nowhere labels it post hoc or data-derived. Section 2.11 adds that each amendment was "registered before any of its experiments were run", which is true but misleading for re-analyses of results already seen.
  - **A6/T2's answer was known in advance.** T2 repeats reviewer R26's re-censoring analysis, whose answer (interval bias −0.78) was known and cited in the A6 rationale. The A6 decision file says T2 "reproduces reviewer R26's −0.78". The manuscript presents T2 as a fresh registered check.
- **Why it matters:** A reader must be able to tell a confirmatory test from a pattern found in data already seen. Here the protocol and the paper describe the status of the same analysis differently. I rate this MAJOR rather than FATAL because the Abstract already discloses that "the analyses explaining the results were added after the registered hypotheses … had failed", and nothing stated is false. As written, though, readers will be misled about S2.
- **Fix:**
  - Name A5 (and any later gate-driven amendment) in the benchmark-motivation sentence.
  - Label S2, S1b and S5 "registered re-analyses of results already seen (hypothesis data-derived; protocol A5 calls it post hoc)" wherever they are reported, including the Abstract.
  - State that T2 replicated an analysis whose result was known before registration.
- **New experiment:** no.

### R37-5 — MAJOR — "Every test-set access was logged" is not accurate; logging units are inconsistent; one method is undisclosed
- **Location:** Section 2.11; `results/test_access_log.csv`; `run_all.py` (commit 8b2815e0).
- **Evidence:**
  - Section 2.11 opens with "Every test-set access was logged automatically". Two sentences later it concedes that re-scoring analyses before A4 were not logged. Those unlogged analyses include the v1 test-set error analysis from which the A1 features and the rule corrections were designed, PH1/PH2, the subgroup and per-submitter analyses, SHAP, and Table S3.
  - The "A3 re-scoring" rows (3) and "A4 re-scoring" rows (2) each stand for re-scoring all main tasks and all v2 methods, i.e. hundreds of task–method evaluations. Elsewhere one row is one task–method unit. Adding them into one figure of "2,730 task–method accesses" is therefore not meaningful.
  - The logging logic was changed during the registered release run.
  - The 69 test evaluations of `aft_hier_mono` are not mentioned anywhere in the manuscript. They are within the 260 + 212 count, but the method is never named.
- **Why it matters:** The access count is the paper's main safeguard against test-set reuse. It should be exact in its units and complete in its scope. Table S3 also shows that the test-informed rule correction changed the direction of the learner-versus-rule comparison (v1 AFT − rule +0.030; v2 −0.015).
- **Fix:**
  - Reword to "every release evaluation was logged".
  - Report re-scoring passes separately as passes, with the number of task–method units each covered.
  - List, with git commit dates, every unlogged analysis of stored test predictions and what decision each informed.
  - Name `aft_hier_mono` and its result (Δ vs aft_hier ≈ +0.002 on v1).
  - Mention the mid-run logging change under D1.
- **New experiment:** no.

### R37-6 — MAJOR — Title and central claims rest on post-failure, novelty-driven analyses that have not been confirmed
- **Location:** Title; Abstract; Section 2.11; prereg sections 10–11; amendments A3–A6.
- **Evidence:**
  - The registered primary hypotheses failed: RQ2 on bAcc (+0.019, CI including 0) and RQ3.
  - The protocol's failure rule (section 10) committed to "report the audit and the negative modelling result".
  - Instead, six amendments were registered within four days (30 Nov – 3 Dec). Four are titled "novelty iteration" and were triggered by an internal gate that scored the manuscript below a reference set on novelty.
  - The title's three claims (susceptibility calls, determinant effects, exact-MIC prediction) all come from A3–A6 train-CV experiments and simulations.
  - The one attempt at independent confirmation (A5) could not test its primary hypothesis.
- **Why it matters:** This is analytic flexibility steered toward a publishable story. Each step is registered, but taken together this is still a forking-paths problem. The honest headline result of the registered study is a null result on the likelihood and on portability, plus a large penalty for discarding censored records.
- **Fix:**
  - Retitle and restructure so that the registered RQ2/RQ3/RQ4 outcomes come first.
  - Present A3–A6 as exploratory mechanism work, with the number of amendments and their motivation stated in the Abstract.
  - Alternatively, confirm the straddling and determinant-shift claims on an independent data set analysed under a frozen protocol, for example a different archive with deposited MIC panels, or newly deposited NCBI data after a waiting period.
- **New experiment:** yes, for confirmation; no, if the paper is reframed.

### R37-7 — MODERATE — "Amendment before results" holds on the git clock but cannot be verified independently
- **Location:** `experiments/PREREGISTRATION.md` history; `results/a3`–`a6` logs; commit 4aecbac93.
- **Evidence:**
  - The timing table in Section 2 above shows every amendment committed 15 s to 3.4 min before its first result. No registered text was altered afterwards.
  - However, the A4 draft scripts were committed 3 min 23 s before the A4 registration.
  - None of the train-only run logs (a3_e1.log, a4/e2s.log, a4/pair.log, a4/e9sim.log, a5/run.log, a6/t1.log) contains a start timestamp, and train-only runs are not entered in the access log.
  - All commits are authored by the agent; git timestamps are self-asserted and the history is rewritable. No external registry (e.g. OSF) holds the protocol.
- **Why it matters:** The claim "registered before any experiment was run" for A3–A6 rests only on the agent's own records.
- **Fix:** Deposit the protocol and amendment history (with commit hashes) in an external timestamped registry; write run-start timestamps and the HEAD hash into every train-only run log; state this limitation in Section 2.11.
- **New experiment:** no.

### R37-8 — MODERATE — Registered analyses computed but not reported
- **Location:** Section 2.11; Tables 2, 5, S3, S5; results/learning_curve.csv; results/raw_results_v2.csv; protocol sections 8 and 12 and A1.
- **Evidence:** learning curve run (212 test accesses) and withheld (D5); Brier score registered and computed but absent, with no deviation; RQ4 on cluster-disjoint subsets (registered RQ5) present in statistics_v2.json but missing from Table 5; A1 promised that all v1 results would be "reported unchanged", but Table S3 shows only 5 contrasts (v1 RQ3 omitted); the external-set Holm p = 0.033 for AFT vs exactified AFT is not mentioned; Table S5 shows a significant hierarchical correlation (rho 0.305, p 0.026) that the text does not mention.
- **Why it matters:** Readers cannot judge selective reporting unless every registered output is visible. None of these omissions is clearly self-serving.
- **Fix:** Add a supplementary table of all registered outputs (learning curve with its caveats, Brier, cluster-disjoint RQ4, full v1 results), or add a deviation entry for each omission.
- **New experiment:** no.

### R37-9 — MODERATE — Licences and data availability unresolved
- **Location:** Data Availability Statement; data/DATASETS.md; data/SHA256SUMS; repository root.
- **Evidence:** No LICENSE file. The GPL-2 AMR-package tables, including CLSI and EUCAST breakpoints, are redistributed in data/raw/amr_pkg without a licence notice, and CLSI copyright is not addressed. The Data Availability Statement contains [REPOSITORY URL] and [Zenodo DOI] placeholders. task_selection_fresh.csv is not listed in SHA256SUMS.
- **Fix:** Add a code licence and third-party notices; confirm redistribution terms for the breakpoint tables, or replace them with a download script; complete the statement; add the missing checksum.
- **New experiment:** no.

### R37-10 — MINOR — The supplementary protocol calls the AI-generated reviews "independent"
The A2 heading and rationale say "independent review", which contradicts the main text and the GenAI statement. Add a bracketed clarification in the reproduced protocol.

### R37-11 — MINOR — Indeterminate-share figures mix two definitions
The median "0.1%" comes from one definition (0.0006 in manuscript_values.json). The mean 3.4%, the 5 tasks at 5% or more, and the maximum of 67% come from results/a4/task_indeterminate_share.csv, whose median is 0.015%. Use a single definition throughout.

### R37-12 — MINOR — The similarity check is weak
It is an in-house 8-gram comparison against 386 abstracts only. The one flagged sentence is generic and acceptable. Run a standard full-text tool before submission.

### R37-13 — MINOR — One citation is a meeting abstract
All 40 DOIs resolve and their metadata match, but Hammel et al. (2003) is a one-page meeting abstract (Clin Pharmacol Ther 73, P24). It is cited as primary evidence and listed without a page. Label it as an abstract or replace it with a full paper.

### R37-14 — MINOR — Seed sensitivity of the mechanism experiments
The release runs are complete for seeds 0–9, but E1, E5, E9, S4 and A5 use seed 0 only. Report a seed-sensitivity check for the headline A3–A6 effects.

### R37-15 — MINOR — Small count and wording inconsistencies
E7 uses the v1 denominator (1,031 of 7,926), while 7,924 is used elsewhere. The phrase "3,334 of the 7,924 locked-test and 3,126 external isolates" is ambiguous about which set the 3,334 isolates belong to.

## Severity counts
- FATAL: 1 (R37-1)
- MAJOR: 5 (R37-2 to R37-6)
- MODERATE: 3 (R37-7 to R37-9)
- MINOR: 6 (R37-10 to R37-15)

There are 8 MAJOR plus MODERATE issues, so no written explanation for a shortfall is needed. I deliberately did not escalate R37-4 and R37-5 to FATAL: the relevant facts are disclosed elsewhere in the manuscript or protocol, and no statement is fabricated. The failures are of accuracy and completeness, not misconduct.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 5 |
| Reproducibility | 6 |
| Clarity | 5 |
| Journal fit | 6 |

## Recommendation
**Reject in current form.** The FATAL accountability issue (R37-1) alone rules out acceptance: no human has verified the work or taken responsibility for it. A resubmission could be considered once named human authors have completed and documented verification and the MAJOR issues are addressed. That means applying the registered reporting rules consistently, correcting the study-history and access-log statements, and reframing the paper around the registered outcomes or confirming the post hoc mechanisms on independent data.
