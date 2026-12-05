# HANDOFF

## Session 22 (claude/eloquent-edison-s7km9p) — submission package
- C.0: fast-forwarded to brave-planck (session 21, includes dreamy-albattani).
- Author instruction: authors P N Bhargav Teja (1st) and Ragavan K (2nd, corresponding), VIT Vellore SCOPE; plain-language title; no placeholders; final zip.
- Done: new title (DECISIONS, 25 candidates), Abstract opening/closing in plain language (348 words), front/back matter filled (no placeholders; AI statement model Claude Opus 5.5, responsibility sentence; data at GitHub repo), DOCX metadata authors, cover letter (scripts/make_cover_letter.py, numbers from rendered values), REVIEW/rejection_risk.md (K.7 NOT READY by internal criteria), Target_Journal_Submission.zip. make paper OK (0 unresolved, check_numbers 0, style_lint OK), 20 tests, verify_state OK.

## Session 20 (claude/dreamy-albattani-k2pkrs)
- C.0: adopted eloquent-edison (session 19) tree into this branch (merge commit 3b8f96ae8; cycle-3 dreamy commits kept in history only). Env f_2: EBI hosts added.
- USER: stop reviews; novelty experiments first, then paper.
- A8 registered (714aae05d) before download; EBI 2026-07 downloaded (md5 OK, data/ebi/CHECKSUMS), built (scripts/a8_ebi_build.py; results/a8/build_summary.json). RUNNING scripts/a8_ebi_eval.py (resumable; skips existing units; logs access once per unit). Then scripts/a8_statistics.py.

## Session 19 (claude/eloquent-edison-s7km9p) STOPPED at user request
- C.0: fast-forwarded to fervent-newton (session 18). claude/dreamy-albattani-k2pkrs NOT merged (divergent cycle-3 fork with its own A7; see DECISIONS); author instruction carried over: Funding = none, COI = none, verification sentence stays bracketed for authors (agent must not write the attestation).
- DONE: safety metrics under v7 (scripts/a7_safety_v7.py, results/a7/safety_v7.json, 1 logged access): pooled VME AFT 0.109 vs rule 0.082; acceptance 4 vs 7; Table 2/Fig 7 v7; D17 updated.
- Env f_2 now also allows ftp.ebi.ac.uk, www.ebi.ac.uk (EBI AMR Portal releases 2025-11, 2025-12, 2026-07 listed). New account: create env with NCBI hosts + crossref/doi/openalex/zenodo + EBI hosts.
- NEXT: see state.json next_action.

## Session 15 (claude/eloquent-edison-s7km9p)
- C.0: fast-forwarded to fervent-newton (session 14; all branches ancestors). Env f_2, data present.
- Cycle 4: R38-R41 complete; R42-R44 were stubs, R45 missing -> relaunched as fresh agents -> ALL DONE and merged (R38-R45: R38/R41/R42 major, R39 major?, R40/R43/R44/R45 reject).
- Key cycle-4 findings: R45-1 FATAL unlogged test re-scoring (a7_cefotaxime_diag.py, a7_statistics.py score_preds) contradicts Methods 2.11; R45-2 A5 novelty-gate trigger undisclosed; F7 (only Holm-surviving contrast) is simulation-design-driven (R42-R45); main tables still on uncorrected truth (R44-2); rule beats all learners on 948 independent locked isolates in all 6 genera (-0.046) and at prevalence threshold, unreported (R43, R44); VME 7.7% vs rule 3.6%.
- Author mode: R45-1 fixed (8662c396d: 6 retro-logged access rows, D16, scripts/access_log.py), R45-2 fixed (A5 novelty trigger disclosed). R44-2 (v7 truth in all main tables/figures) delegated to an agent; if it died, check git diff of scripts/make_tables.py, make_figures.py, manuscript/source/manuscript.md.
- Author mode cycle 4 DONE: R45-1 (D16), R45-2, R44-2 (v7 truth in main tables/figures, D17), reframing blocks A-G (F7 as simulation property, hypotheses not recommendations, rule vs learners on 948 independent isolates, test-set overlap, inference/power, decomposition caveats). Abstract 348 words; make paper/check_numbers/style_lint/20 tests/verify_state OK. fix_commit set for 28 issues (status open until verifier F).
- STOPPED at user request (usage limit): responses R38-R45 agents (partial files may exist) -> relaunch.
- ENV: needs NCBI/crossref hosts (personal env f_2 in old account; create equivalent in new account).
- NEXT: see state.json next_action.

## Session 13 (claude/brave-planck-bqxtkw)
- C.0: fast-forwarded to dreamy-albattani (session 12; all branches ancestors); switched to env f_2; setup/get_data/17 tests/verify_state OK.
- Issues R30, R31, R34, R35, R36 merged into REVIEW/issues.csv.
- RUNNING: R32 (stats), R33 (data), R37 (integrity) fresh agents -> REVIEW/review_R3x.md + issues_R3x.csv. If session dies, relaunch only those missing Scores/Recommendation.
- Cycle 3 complete (R30-R37 merged; open F11 M119 Mod163). Amendment A7 registered (PREREGISTRATION.md) and V1 done.
- A7 DONE (results/A7_DECISION.md, results/a7/statistics_a7.json): only F7 (non-circular simulation) supported after Holm; manuscript v7 built (exploratory), check_numbers 0, style_lint OK.
- RUNNING: W2 nested sensitivity (python3 scripts/a7_traincv.py --part nested --workers 1; resumable, slow ~15 min/task; report completeness); responses R30-R33 (-> author_claims_E_part1.csv) and R34-R37 (-> author_claims_E_part2.csv) by fresh agents; gate v7 fresh scorer (-> benchmark/our_scores_v7_fresh.csv). If session dies: relaunch only missing outputs.
- NEXT: concat author_claims_E parts; fresh verifier E -> REVIEW/verifier_E.csv, apply to issues.csv; append v7 row to benchmark/our_scores.csv, python3 scripts/benchmark_compare.py --version v7 --write; review cycle 4 (R38-R45) on rebuilt kit.

## Session 12 (claude/dreamy-albattani-k2pkrs)
- C.0: fast-forwarded to gifted-turing (session 11, all branches ancestors); env f_2; get_data OK, 17 tests, verify_state OK.
- Verifier D (fresh agent) done: REVIEW/verifier_D.csv (17 closed, 1 limitation, 99 open) applied to issues.csv -> open FATAL 7, MAJOR 89, MODERATE 123. Top open: E9 simulation correctly specified by construction (needs real exact-MIC re-censoring + misspecified errors); test-informed rule not flagged in Abstract; post-hoc status not in Title/Abstract; missing ECOFF/host/EA-variant sensitivities; small inconsistencies (7,924 vs 7,926; Fig 3A nominal fractions).
- A5 run complete (53 tasks, TRAIN only, ~15 min on 4 CPUs) + scripts/a5_statistics.py: registered H1 NOT TESTABLE (9/127 cells straddle, all excluded by >=10/class/fold rule), H2 equivalent, H3 n.s.; D14 exploratory: 3 E. coli tasks +0.087, no species replication. results/A5_DECISION.md; NEGATIVE_RESULTS updated.
- Manuscript v5: A5 in 2.12/3.3/Discussion, Abstract/Conclusion hedged (simulation correctly specified; post-hoc framing; straddling share skewed). make paper OK, check_numbers 0.
- Gate v6 (fresh scorer on v5): 42, FAIL on novelty only (stall_counter 1).
- Amendment A6 registered then run (T1 misspecified-error simulation; T2 real exact-MIC re-censoring): collapse always understates ~2 dilutions; interval more accurate in simulation but biased under misspecification; T2 inconclusive. 'Unbiased' claim withdrawn. results/A6_DECISION.md.
- Manuscript v6: A6 in 2.12/3.4/Discussion/Conclusion; Abstract rewritten (316 words, <=350; states post-hoc status and test-informed rule); back matter D1-D14, A1-A6; denominators 7,924/3,126 consistent. make paper OK, check_numbers 0.
- RUNNING: review cycle 3 R30-R37 (fresh background agents). If the session dies, relaunch only reviews whose review_R3x.md lacks Scores/Recommendation or whose issues_R3x.csv is missing.
- NEXT: see state.json next_action (review cycle 3 R30-R37).

## Session 11 (claude/gifted-turing-zoq6eh) — in progress
- C.0 done; env f_2; get_data/tests/verify_state OK. Cycle-2 reviews R22-R29 all in and merged (REVIEW/issues.csv, 424 rows); verifier C applied (R14-R21: 11 closed).
- D12 (E2 inversion) fixed; amendment A4 registered (309acd1a0) and run: S1-S7 done (results/a4/statistics_a4.json); D13 recorded (S7 rerun).
- Key A4 results: simulation shows collapse understates determinant shifts by ~2 dilutions (interval unbiased); E1 gain only when censored readings straddle the breakpoint; discard penalty = 26% size + 0% laboratory mix + 74% within-lab selection; on independent locked-test isolates the corrected rule beats AFT (-0.056) and the classifier; discard penalty robust on all subsets.
- Manuscript v4 written and built (Abstract, Intro, 2.11 study history incl. internal benchmark motivation, 2.12 A4, 3.2-3.5, 3.8, Discussion, Conclusion, Figure 3, refs 40/40). check_numbers 0, style_lint OK.
- RUNNING: S8 multiclass EUCAST release (scripts/run_a4_release.sh -> results/runs_a4; resumable by DONE markers; log results/release_a4_multiclass.log); response agent writing REVIEW/response_R22..R29.md + author_claims_D.csv (if missing, relaunch).
- NEXT: (1) when S8 done: summarise EUCAST multiclass metrics (compare with runs_v2 metrics.json), mention in 3.5/Table 5 note; commit; (2) fresh verifier on author_claims_D -> verifier_D.csv, apply statuses; (3) fresh rubric scorer -> gate v5 (benchmark_compare.py --version v5), novelty_iteration 3; tag novelty-v3 (tag push is refused by the git proxy: record only); (4) review cycle 3 (R30-R37: desk, novelty, stats, data, competitor, AE, rejector, integrity) on rebuilt kit (python3 scripts/make_review_kit.py). Remaining known open items: human authorship/AI statement placeholders (HUMAN), LICENSE (human choice), SHAP share without rule indicator (R29-7), Holm-vs-CI wording in 3.3/3.5 (R24-3), Table 4 lacks A4 rows.

## Session 10 STOP (user request: usage limit; continue in new account)
- DONE this session: R27 AE (reject; 2 FATAL 6 MAJOR), R28 rejector (reject; 1 FATAL 4 MAJOR), responses R14-R17 (author_claims_C_part1.csv, 55 rows) and R18-R21 (author_claims_C_part2.csv, 78 rows) — all committed.
- R26 competitor COMPLETE (reject; 1 FATAL 6 MAJOR; control scripts in REVIEW/r26_controls/). PARTIAL at stop (agents killed): R25 data, R29 integrity. Check line counts; if review lacks Scores/Recommendation or issues CSV is missing, relaunch ONLY those as fresh agents (prompts: same as session 10 — role, kit README rules, outputs review_R2x.md + issues_R2x.csv with header "id","round","severity","summary","needs_experiment","location") and WAIT in-session.
- NEW findings to address in author mode (verify first): R28-2 re-censoring bAcc gain arises only when synthetic upper limit < CLSI S breakpoint (gain ~0 otherwise); R27-3/R28-3 E9 determinant shifts lack ground truth (31/155 families >8 dilutions) -> simulation with known shifts; R18-1 non-inferiority fails at training-prevalence threshold; code bugs: multiclass ignores EUCAST R breakpoint, AFT preds not clipped before log, '67% within one dilution' counts only 0/+1.
- NEXT: (1) finish R25/R26/R29; (2) merge issues R22-R29 into REVIEW/issues.csv; concatenate author_claims_C parts; fresh verifier on R14-R21; (3) author mode cycle 2: fix E2 inversion (scripts/a3_statistics.py L87, statistics_a3.json, A3_DECISION, manuscript Abstract/1/2.12/3.2/4/5, Table 4, Fig 3B) as deviation; E.6.5 iteration 3 (register amendment A4 before new runs: E9 simulation, re-censoring stratified by limit vs breakpoint).
- ENV: switch to personal env f_2 (or create one allowing ftp.ncbi.nlm.nih.gov, eutils.ncbi.nlm.nih.gov, api.crossref.org, doi.org, api.openalex.org, zenodo.org) before scripts/get_data.py.

## Session 10 (claude/eloquent-edison-s7km9p)
- C.0: fast-forwarded to fervent-newton (session 9). Switched session to env f_2 (env_01VDp8qLLv4wkA9f2n427CgW); get_data OK, 17 tests, verify_state OK. Kit rebuilt.
- LAUNCHED (fresh agents, waiting in-session): R25 data, R26 competitor (both restarted from scratch; earlier drafts were 3-5 lines), R27 AE, R28 rejector, R29 integrity; responses R14-R17 (author_claims_C_part1.csv) and R18-R21 (author_claims_C_part2.csv).
- CONFIRMED by R24, R25 draft, R26 draft independently: E2 size-share inverted (scripts/a3_statistics.py L87). Size explains 26% (0.055/0.209), composition 74%. Must be fixed in code, statistics_a3.json, A3_DECISION, manuscript (Abstract, 2.12, 3.2, Discussion, Conclusion, Table 4, Fig 3B).
- NEXT: commit outputs as they land; merge issues R22-R29 into REVIEW/issues.csv; verifier on author_claims_C; author mode for cycle 2 (E2 fix first); E.6.5 iteration 3.

## Session 9 (stopped at user request: usage limit; continue in new account)
- Resumed on claude/fervent-newton-enqf6y (fast-forwarded to sweet-allen, session 8).
- Cycle-2 reviews received: R22 desk (reject/resubmit; 5 MAJOR), R23 novelty (major; 2 MAJOR), R24 statistics (reject; 1 FATAL, 4 MAJOR). R25 (data) and R26 (competitor) PARTIAL drafts committed. R27, R28, R29 and responses R14-R21 NOT done.
- IMPORTANT: background agents die when the session ends or hits the usage limit; launch them and keep the session waiting until they finish; commit outputs as they land.
- NEXT: rerun R25-R29 + responses R14-R21 (prompts: see workflow in session 9 log line / previous HANDOFF roles), merge issues R22-R29 into REVIEW/issues.csv, verifier, E.6.5 iteration 3.

## Session 8
- Resumed on claude/sweet-allen-i0qk80 (fast-forwarded to keen-mendel); env switched to personal env f_2; get_data OK, 17 tests, verify_state OK.
- Session-7 background agents had produced nothing. RELAUNCHED (background, session 8): reviewers R22 desk, R23 novelty, R24 stats, R25 data, R26 competitor, R27 AE, R28 rejector, R29 integrity -> REVIEW/review_R2x.md + issues_R2x.csv; responses R14-R17 -> response_R1x.md + author_claims_C_part1.csv; R18-R21 -> author_claims_C_part2.csv. Gate v4 is DONE (FAIL 37). If the session dies: relaunch only missing outputs.
- NEXT: commit outputs as they land; merge issues R22-R29 into REVIEW/issues.csv; concatenate author_claims_C parts; fresh verifier on R14-R21; then E.6.5 iteration 3 (interpretability, clarity, novelty) + author mode for cycle-2 issues.

## Session 7
- Resumed on claude/keen-mendel-lc6eiu; env f_2 (env_01MYwSJedBQqisS7QcfRk3t6) rebuilt.
- DONE: a3_rescore + a3_statistics (results/a3/statistics_a3.json), results/A3_DECISION.md, Deviation D11 (E4 rule-ME-matched VME not run; 3 re-scoring access rows).
- DONE: manuscript v3 (manuscript/source/manuscript_v2.md kept; v3 = manuscript.md): new title, A3-centred results (3.2 size control, 3.3 re-censoring trade-off + E5 + constant baseline, 3.4 determinant shifts, 3.5 operating points, 3.6 edition tuning, 3.7 failed A1 confirmation incl. untouched v1 numbers, 3.8 twins/multi-submitter + n_tokens disclosure); Figure 3 = A3 figure, Table 4 = A3 table, figures/tables renumbered in citation order; species-cluster CI primary; AI-simulated review wording; access counts from log; learning-curve disclosure; platforms; locked share 21-40%; new verified refs. make paper passes (check_numbers 0, style_lint OK; similarity flags only the CLSI org name). DOCX now embeds figures.
- RUNNING (background agents, session 7): reviewers R22-R29 -> REVIEW/review_R2x.md + issues_R2x.csv; fresh scorer -> benchmark/our_scores_v4_fresh.csv; responses R14-R21 -> REVIEW/response_R1x.md + author_claims_C.csv. If the session dies, check which files exist and relaunch only the missing ones (review kit: python3 scripts/make_review_kit.py).
- NEXT after they finish: merge issues R22-R29 into REVIEW/issues.csv; fresh verifier on author_claims_C (R14-R21); append v4 row to benchmark/our_scores.csv and run scripts/benchmark_compare.py --version v4 --write; author mode for cycle-2 issues.
## Status at stop
- DONE: A3 E1, E2, E5, E9 (results/a3/*, statistics in results/a3/statistics_a3.json for these), E6 release run (44 units, logged).
- NOT DONE: re-scoring E3/E4/E7 incl. E6 methods was killed mid-run -> rerun `python3 scripts/a3_rescore.py && python3 scripts/a3_statistics.py` (~45 min on 4 CPUs).
- NEW ACCOUNT: create a personal cloud env allowing ftp.ncbi.nlm.nih.gov, eutils.ncbi.nlm.nih.gov, api.crossref.org, doi.org, api.openalex.org, zenodo.org before scripts/get_data.py.
- Key A3 results: E1 interval likelihood vs collapse under right/both censoring: bAcc +0.06..+0.11 (species CI excl. 0) but exact EA -0.04..-0.13; E2 74% (64-86%) of discard penalty explained by size, residual +0.055 bAcc; E5 exact EA falls with AFT scale, NLL-selected scale worse on all metrics; E9 collapse attenuates determinant shifts by 2.8 dilutions (3.6 when >=50% carriers right-censored; rho -0.42).

## Session 6 so far
- C.0: fast-forwarded claude/hopeful-meitner-t5j25s to jolly-faraday (all branches ancestors). New personal env "f_2" created in this account (NCBI FTP, eutils, crossref, doi, openalex, zenodo). get_data OK, 17 tests, quick mode, verify_state OK.
- R14-R21 issues merged (307 total). Fresh verifiers set R00-R13 statuses (REVIEW/verifier_A.csv, verifier_B.csv): open FATAL 4, MAJOR 66, MODERATE 81.
- Amendment A3 registered (commit 2559ffafd) BEFORE any A3 run. Scripts: scripts/a3_traincv.py (E1/E2/E5, train CV only), a3_determinants.py (E9), a3_rescore.py (E3/E4/E7 re-scoring, 1 logged access), a3_statistics.py (species-cluster primary inference + TOST). E6 = binary_clsi2020_ed / binary_eucast2026_ed in experiment.py, release run on RQ3 tasks (log results/release_A3_e6.log).
- Running at time of writing: E1/E2/E5 -> E9 -> E6 (chained), re-scoring. All resumable (one CSV per task in results/a3/<part>/; run_all DONE markers). If killed: rerun the same commands (see Makefile-style lines in LOG). After E6: rerun scripts/a3_rescore.py (it picks up new methods; logs one more access), then scripts/a3_statistics.py.
- Early E1 (17 tasks): under synthetic censoring the AFT interval likelihood has WORSE exact EA than collapse-to-exact (-0.05 to -0.13, species CI excludes 0) — likely the fixed bAcc-tuned AFT scale (E5 shows exact EA falls steeply with scale). Report honestly; E9 (determinant shifts) shows collapse strongly attenuates shifts of right-censored determinants (E. coli cipro gyrA 6.0 vs 2.1 dilutions).
## Next actions
1. Finish A3 runs and statistics; write results/A3_DECISION.md. 2. Deviation D11 if the E4 rule-ME-matched VME contrast is not done (needs training OOF predictions). 3. Manuscript v3 + Supplement (D5-D11, A3), fix verifier-open text items (stale DOCX/PDF, "about a fifth", n_tokens SHAP disclosure, AI-simulated review wording, Figure 1 "8 groups", uncited Fig1/TS2/TS4), responses R14-R21, benchmark gate v4 by fresh scorer, review cycle 2.
## Consensus of cycle-1 reviewers (drives A3)
- Inference must be clustered by species (7 species, 53 dependent tasks); species-cluster CIs include zero for most effects (R16-1, R17-4, R19, R20).
- Drop-censored effect partly a sample-size artefact: add size-matched random-subsample control (R17-1); outcome-selected training set (R19).
- Interval-likelihood models worse than constant training-mode predictor on exact MICs: add constant baseline and report (R19, R20).
- Leakage: 13% locked-test isolates are genotype+antibiogram twins of training isolates across submitters (R17-2); single-submitter test sides for 5/7 species (R17-3); Salmonella locked test 40% not "a fifth" (R19, R20).
- RQ3 confounded: classifiers tuned on CLSI 2026 only (R20) -> edition-specific tuning.
- Hierarchical features test-informed; registered A1 confirmation failed and untouched A1 run unreported (R16-5, R20, R21-1, R21-2) -> report honestly, label exploratory.
- Rule baseline is own drug-key mapping, fires on marR_S3N (R19); 22% MICs from Vitek/Phoenix undisclosed (R19); multiclass ignores EUCAST R breakpoint (R20).
- Methods wording "independent review rounds" must say AI-simulated; deviations D5-D10 missing from Supplementary PDF; back-matter placeholders contradictory (R14-1, R21-3/5/7).
- Re-censoring / simulation study of EA requested (R19) = upgrade U2.
## Next actions
1. R18 done. 2. Merge R14-R21 issues into REVIEW/issues.csv; fresh verifier sets statuses (R00-R13 via author_claims_A/B.csv). 3. Register amendment A3 in experiments/PREREGISTRATION.md BEFORE running: U2 re-censoring experiment, U1 determinant MIC-shift under censoring treatments with SNP-cluster adjustment, species-cluster primary inference, size-matched control, constant baseline, twin-aware leakage sensitivity, edition-specific tuning; all on training/validation unless a release run is registered. 4. Implement, run, manuscript v3, responses R14-R21, rerun gate (benchmark_report_v4), next review cycle.
## Known problems
- api.datacite.org unreachable (OSF DOIs unverifiable).
- A benchmark-scorer subagent was once stopped by an API safeguard flag; keep agent prompts strictly computational.
## HUMAN BLOCKERS
- None blocking the loop. Human placeholders (authors, affiliations, CRediT, funding, repo URL/Zenodo DOI, exact AI model version + verification sentence) — manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.

## Session 11 — stopped at user request (account limit), 2026-12-03
- Done: responses R22–R29 + REVIEW/author_claims_D.csv; Abstract/Conclusion wording; amendment A5 registered (experiments/PREREGISTRATION.md, STATE/DECISIONS.md); scripts/a5_editions.py written and tested on 1 task (results/a5/cells.csv, results/a5/folds/Escherichia_coli__gentamicin.csv).
- Interrupted: verifier D (fresh agent) was stopped before finishing; rerun it from scratch (discard any partial REVIEW/verifier_D.csv).
- Prospective NCBI data: none exists since freeze (0 records); BV-BRC blocked by network policy — recorded in DECISIONS.
- Next: see state.json next_action. No HUMAN BLOCKER beyond checklist items (authors, AI statement, LICENSE, repo URL/DOI).

## Session 13 end (user ran out of usage; continue in new account)
- Verifier E done: REVIEW/verifier_E.csv (18 closed, 10 limitation, 15 partial, 61 open); statuses applied to REVIEW/issues.csv; counts in state.json.
- Since v7: Table 8 (A7 F1-F8, genus-level) added; Table 4 verdicts and Fig 3-6 legends marked superseded; nested tuning complete (53 tasks) and reported in 3.3;
  E. coli cefotaxime bAcc 0.5 explained (results/a7/ecoli_cefotaxime_diag.json, Section 3.8); README/limitations wording fixed.
- Next: see state.json next_action (PARTIAL list from verifier_E.csv; S2 recompute under v7; then cycle 4 R38-R45).
- No background jobs running. HUMAN BLOCKERS unchanged: authors, affiliations, CRediT, funding, repo URL/Zenodo DOI, AI model version, human verification sentence.

## Session 16 (claude/gifted-turing-zoq6eh)
- C.0: fast-forwarded to eloquent-edison (session 15; all branches ancestors). verify_state OK.
- RUNNING: responses R38-R41 (-> author_claims_F_part1.csv) and R42-R45 (-> author_claims_F_part2.csv) by fresh agents. If session dies: relaunch only missing outputs.
- Responses R38-R45 DONE (author_claims_F.csv: 16 fixed, 32 limitation, 55 open). EBI AMR Portal hosts unreachable from this environment (R39-5 blocked by network).
- RUNNING: verifier F (fresh agent) -> REVIEW/verifier_F.csv (written incrementally). If session dies: relaunch from scratch.
- Quick fixable items found by responders: 25 vs 32 straddling tasks (Sec 3.3, Fig 3A; results/a7/w4_s2.json says 25); -0.035 vs -0.032 same contrast (Sec 3.2/3.5); Figure 3 layout (R43-15/R44-16); Fig 1 graphic "held-out submitters"; Sec 2.4 "all results corrected truth" vs Table 4 E1 rows; aft_hier_mono accesses + Brier unreported (R45-9/11); LEAKAGE_AUDIT stale.
- Verifier F applied (36 closed, 12 partial, 55 open). Author-mode fixes committed (5403ae5c6, 9adb306de: D18 aft_hier_mono + Brier reported).
- Network: env f_2 now allows ftp.ebi.ac.uk and www.ebi.ac.uk (for EBI AMR Portal / CABBAGE independent confirmation, R39-5), but the session's auto-mode safety check refused the download. HUMAN decision: allow EBI download (permission rule) or drop this candidate.
- RUNNING: gate v8 fresh scorer -> benchmark/our_scores_v8_fresh.csv + justification. Then append row to our_scores.csv, `python3 scripts/benchmark_compare.py --version v8 --write`.
- Gate v8: 41 FAIL (clarity 2). Clarity restructure v9 committed (d1e48cd8b): main text 8,426 words, abstract 248, history/details in manuscript/source/supplementary.md.
- RUNNING: review cycle 5, R46-R53 (desk, novelty, stats, data, competitor, AE, rejector, integrity) as fresh agents -> REVIEW/review_R4x/R5x.md + issues_R4x/R5x.csv. If session dies: relaunch only those missing "## Recommendation". Then merge into issues.csv, responses, verifier G, gate v9.

## Session 17 (claude/brave-planck-bqxtkw)
- C.0: fast-forwarded to claude/gifted-turing-zoq6eh (session 16, most advanced; contains all other active lines except the stale session-12 dreamy-albattani branch). verify_state OK.
- Cycle 5 reviews had not been written in session 16; kit rebuilt (header v9) and R46-R53 relaunched as fresh agents.
- RUNNING: R46-R53 -> REVIEW/review_R46..R53.md + issues_R46..R53.csv. If session dies: relaunch only those missing "## Recommendation". Then merge into issues.csv, responses, verifier G, gate v9.
- Cycle 5 COMPLETE: all 8 reviews R46-R53 received (all reject); 141 issues merged into REVIEW/issues.csv (12 FATAL, 43 MAJOR).
- Author mode started: F6 exact-EA claim and RQ2 decision-rule statement corrected throughout (commit 8d3200667).
- IN PROGRESS (stopped at user request): WCB restricted-residual fix (R48-2). genus_inference.py changed and a7_statistics.py rerun (results/a7/statistics_a7.json updated, one access logged).
  NOT yet rerun: a7_w4_s2.py, a7_main_tables.py, a7_r45_descriptives.py, r45_unreported.py; manuscript not rebuilt since. See state.json next_action.
- USER INSTRUCTION (session 17): focus on FATAL/MAJOR issues, not MINOR.
- Session 17 stopped at user request (account limit). No background jobs running.

### Session 20 (cont.) — paper rewrite
- Manuscript reframed: title "Discarding censored MICs in public genome–phenotype data: a cross-archive replication and a training-only diagnostic".
- New Methods 2.12 (A8/A9), renumbered 2.13 Study conduct and 2.14 Software; Results 3.7 with Figure 8; Discussion opens with the replicated result; Conclusion rewritten.
- Constants added to collect_values (a8_min_n, a8_min_class, a8_seeds, a9_risk, a9_perm, a8_release). Figure 8 caption in matter.json.
- `make paper`: 0 unresolved placeholders, 0 non-structural numbers, style_lint OK, abstract 329 words.
- Remaining HUMAN items: authors/affiliations/CRediT, data DOI, AI statement verification sentence.

### Session 21 — amendment A10
- Registered A10 (experiments/PREREGISTRATION.md) before fitting. Scripts: a10_fit.py (X1/X2, 50 tasks x 3 seeds), a10_statistics.py, a10_uncertainty.py (X3/X4), a10_prevalence.py (X5), a10_figure.py (Figure 9).
- Results: X2-H1 discard penalty when trained on EBI, tested NCBI locked 0.109 (Holm p 0.023) — supported; X2-H2 pooling +0.007 n.s.
  X1-H2 minority repair − exact on EBI 0.132 (Holm p 0.014) — supported; X1-H1 repair − random count-matched −0.017 — not supported.
  X3 calibration/selective prediction nulls. X4 errors peak one dilution above S breakpoint (AFT 63%, rule 44%). X5 35% of NCBI pairs (45% of records) at risk.
- Manuscript: abstract 341 words; new Results 3.8; Figure 9 + caption.

## Session 21 (claude/brave-planck-bqxtkw) — merge
- GitHub reconnected; pushed session-18 commits. Found claude/dreamy-albattani-k2pkrs (session 20, most advanced: EBI replication A8, A9, A10) diverged.
- Merged with tree = session 20 (`git merge -s ours` from session-20 side, history of both kept; tag pre-merge-s18 = old tip).
- Ported session-18 unique work into Supplementary S4.9 and Results 3.5: independent-subset composition/strata (scripts/c5_independent_strata.py), Salmonella sensitivity, label selection and fold count (scripts/c5_data_audit.py), competitor controls renumbered A11 (scripts/a11_controls.py, results/a11/; registered as A8 at 75a85a664 before running).
- Responses R46-R49 (pre-merge) exist; R50-R53 incomplete. Next: gate v9 scorer, then verifier.
