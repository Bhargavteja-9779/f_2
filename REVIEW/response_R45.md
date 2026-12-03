# Response to Reviewer R45 (research integrity)

Manuscript version answered: v7 after the cycle-4 author-mode commits 8662c396d (R45-1, D16), 9443a2527, 02b5421d3 (R45-2), f641b0a91, a17f8ae3b (D17) and db2a72919 (reframing). Quotations are from manuscript/rendered/manuscript.md, which is rendered into manuscript/Final_Manuscript.pdf (checked with pdftotext). No new experiments were run for this response.

Claimed status (for the independent verifier; the authors do not close issues): fixed 6, limitation 1, open 4.

## R45-1 (FATAL)

> Locked-test/external predictions re-scored after A4 without logging, contradicting Methods 2.11 claim that from A4 on every such analysis is logged (a7_cefotaxime_diag.py reports test NS shares 74%/15% used in Results 3.8; a7_statistics.py re-scores runs_v2/runs_a7 test predictions on >=5 commits incl. interim looks during the V2 release run)

**Response:** Fixed in commit 8662c396d. Six rows were appended to results/test_access_log.csv with the reason "post-A4 re-scoring logged retroactively (Deviation D16; run at the commit shown)": five runs of scripts/a7_statistics.py and one of scripts/a7_cefotaxime_diag.py. Deviation D16 in experiments/PREREGISTRATION.md lists the commits and says the first three runs used partial release results. Both scripts, and scripts/a7_r45_descriptives.py, now log through scripts/access_log.py. Sec 2.11 now gives the corrected total of 2,845 accesses, which equals the number of data rows in the log. It discloses the interim looks: "6 runs that re-scored stored predictions after amendment A4 without being logged at the time (five runs of the A7 statistics script, three of them while the A7 classifier release run was still in progress, and one diagnostic run), which were added to the log afterwards (Deviation D16)". The false policy sentence was corrected to "from A4 on, such analyses were meant to be logged, but six were logged only retrospectively (Deviation D16)". One requested item was not done: the E. coli–cefotaxime paragraph in Sec 3.8 is not explicitly labelled post hoc.

*Where:* Sec 2.11; experiments/PREREGISTRATION.md D16. *Evidence:* results/test_access_log.csv (2,845 rows); scripts/access_log.py; commit 8662c396d. *Claimed status:* fixed.

## R45-2 (FATAL)

> Study-history disclosure inaccurate: main text says amendments A1, A3 and A4 were motivated by the internal novelty benchmark, but registered A5 states 'Benchmark gate v5 failed on novelty only' as its reason

**Response:** Fixed in commit 02b5421d3. Sec 2.11 now reads: "Four of the seven amendments were motivated by an internal benchmark of the manuscript against recent articles in the target journal ...: A1, A3 and A4 partly (A3 and A4 also answered simulated reviews), and A5 entirely, because the benchmark had failed on novelty alone; A2, A6 and A7 answered simulated reviews". This matches the "Why" text of A5 in experiments/PREREGISTRATION.md. Sec 3.3 states that "A5-H1 could therefore not be tested".

*Where:* Sec 2.11; Sec 3.3 para 2. *Evidence:* experiments/PREREGISTRATION.md (Amendment A5); commit 02b5421d3. *Claimed status:* fixed.

## R45-3 (MAJOR)

> Generative-AI statement and back matter incomplete: model name/version and end date are placeholders, statement says no human verification has taken place, Author Contributions/Funding/repository URL/Zenodo DOI are placeholders; accountability and data availability unmet

**Response:** Human-only items; unchanged (see R43-1). The placeholders remain in the PDF ("[AUTHORS: insert exact model name and version]", "[date]", "[REPOSITORY URL]", "[Zenodo DOI]", and the CRediT and Funding templates), and so does the sentence "no human verification has taken place".

*Where:* Back matter. *Evidence:* manuscript/Final_Manuscript.pdf; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open (HUMAN).

## R45-4 (MODERATE)

> Holm family F (8 contrasts) was defined in A7 after locked/external results for F1-F4, F6, F8 had been seen and after Abstract claims existed; Methods calls it 'fixed' without stating it was chosen post hoc (D15 covers only the estimand)

**Response:** Sec 2.10 now states that the family was composed post hoc: "Holm correction was applied over the family of eight contrasts that amendment A7 fixed, after the results of all but F7 had been seen at task or species-cluster level, to cover the statements in the Abstract and Conclusion". Results that are quoted in the Abstract but lie outside F are labelled there; for example, the independent-isolate rule contrast is marked "outside the correction family". Not done: a list of all Abstract-level contrasts excluded from F, and Holm over a broader family as a sensitivity analysis.

*Where:* Sec 2.10; Abstract. *Evidence:* commit db2a72919. *Claimed status:* fixed.

## R45-5 (MODERATE)

> The only contrast surviving correction (F7) comes from the third simulation design (after S1, T1), uses a regime where 208/221 families are >=50% right-censored and an oracle that is the additive linear projection the interval model targets; advantage partly by construction and not reproduced on real re-censored MICs (T2), yet it headlines the Abstract

**Response:** All three text fixes were made. (i) F7 is reported as a property of the simulation: Sec 2.10, Table 8 and Sec 3.4 ("this p-value describes the design rather than an effect in any population"); the Sec 3.4 title says the bias is "an amount set by the simulated shift sizes". (ii) T2 is in the same Abstract sentence: "... as expected for substitution estimators, and the interval likelihood's advantage was not reproduced on re-censored real MICs". (iii) The design order is disclosed: Sec 3.4 says amendment A7 "added a third design", and Sec 4 says "W3 after two earlier designs". The Abstract gives the 208/221 regime as 94% against 54% of real families, and Sec 3.4 names the oracle as "the quantity the linear interval model estimates". The Abstract no longer presents the simulation as a finding that survived correction. The optional W3 re-run with shifts restricted to the panel range was not done.

*Where:* Abstract; Sec 2.10; Sec 3.4; Sec 4; Table 8 caption. *Evidence:* results/a7/r45_descriptives.json (W3regime); commit db2a72919. *Claimed status:* fixed.

## R45-6 (MODERATE)

> Genus treated as independent unit but Staphylococcus contributes one locked-test laboratory (n_labs=1 in V3), so its genus mean reflects a single lab; lab-clustered bootstrap is degenerate for that genus

**Response:** Partly disclosed. Sec 4 states that the locked test of S. aureus comes from a single submitter, and that the genus approach "weights genera equally regardless of their numbers of tasks and test laboratories". Sec 2.10 states that genera share laboratories. Not done: the number of test laboratories per genus is not in Table 1, there is no leave-one-genus-out analysis of F1–F8, and the manuscript does not say that the two-stage laboratory bootstrap is degenerate for Staphylococcus.

*Where:* Sec 2.10; Sec 4 limitations. *Evidence:* results/a7/labboot.json. *Claimed status:* limitation.

## R45-7 (MODERATE)

> Abstract/Conclusion spin: F8 shows AFT exact EA worse than the constant predictor by 0.243 (genus mean, external; median -0.158), described only as 'no MIC model reliably beat the training mode'; discard penalty stated causally ('lowered') and turned into a recommendation although not established after Holm (p 0.087/0.125)

**Response:** Fixed as requested. Abstract: "On the external set, AFT exact essential agreement was below a constant training-mode prediction (−0.243, CI −0.446 to −0.040)". The Conclusion repeats the −0.243 value. The discard penalty is now worded associatively: Abstract "was associated with lower balanced accuracy ... Holm p 0.087"; Sec 3.2 "the difference is large but not established"; Conclusion "was associated with a balanced accuracy about 0.17 lower". The recommendation is now a hypothesis (Sec 4: "Three hypotheses follow ..."; Sec 5: "These findings are hypotheses for confirmation on independent data"). Sec 3.3 still contains the phrase "did not reliably beat" for the locked-test, species-cluster comparison, where it is accurate (CI −0.231 to +0.194).

*Where:* Abstract; Sec 3.2; Sec 3.3; Sec 4 para 7; Sec 5. *Evidence:* tables/Table8_amendment_A7.md (F1, F2, F8); commit db2a72919. *Claimed status:* fixed.

## R45-8 (MINOR)

> Main text and Supplementary list say deviations D1-D14 while D15 exists and is cited in Methods 2.10

**Response:** Fixed. Sec 2.11 and the Supplementary Material paragraph of the back matter now say "D1–D17". The Supplementary PDF contains D15, D16 and D17, and the string "D1–D14" no longer occurs in either PDF (checked with pdftotext).

*Where:* Sec 2.11; back matter "Supplementary Material". *Evidence:* manuscript/Final_Manuscript.pdf; manuscript/Supplementary_Material.pdf; experiments/PREREGISTRATION.md D15–D17. *Claimed status:* fixed.

## R45-9 (MINOR)

> Test-evaluated results not reported or mentioned: aft_hier_mono (69 logged accesses, A1 confirmation and secondary) and registered secondary Brier score (computed in raw_results*.csv)

**Response:** Not done. The manuscript does not mention aft_hier_mono (69 rows in results/test_access_log.csv) or the Brier score, and no deviation covering either is recorded in experiments/PREREGISTRATION.md.

*Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md. *Claimed status:* open. Remaining: report both in the Supplement or record a deviation.

## R45-10 (MINOR)

> data/LEAKAGE_AUDIT.md is stale (v1 counts 7,926/3,135 vs 7,924/3,126; no institution-alias overlap, which Methods reports as 66%)

**Response:** Not done. data/LEAKAGE_AUDIT.md was last changed in commit 8c40a0ddf. It still gives n=7926 and n=3135 and has no institution-alias overlap.

*Evidence:* data/LEAKAGE_AUDIT.md. *Claimed status:* open.

## R45-11 (MINOR)

> Deviation D11 says the A3 re-scoring was interrupted 'at a session end' with 'no decisions taken between' rows, but all three rows fall within 42 min on 2026-12-02 and the E6 release evaluation ran between rows 1 and 2; Methods says 'interrupted twice'

**Response:** Not done. D11 still says the re-scoring "was interrupted at a session end and rerun in full ... (two in session 6, one complete run in session 7) (stored predictions, no refit, no decisions taken between them)". Sec 2.11 still says "the re-scoring was interrupted twice and rerun". The log rows are at 07:51:43, 08:15:24 and 08:33:29 on 2026-12-02.

*Where:* Sec 2.11; experiments/PREREGISTRATION.md D11. *Evidence:* results/test_access_log.csv. *Claimed status:* open.
