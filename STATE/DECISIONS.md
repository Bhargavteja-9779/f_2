# DECISIONS

## 2026-11-29T21:59:12Z — D1: Target journal = Frontiers in Microbiology
- Alternatives considered: all 25 Q1 Frontiers titles with timeline samples (see journal_selection/journal_comparison.md). Runners-up: Plant Science (3.65; chosen by sibling f_1), Physiology (3.30), Medicine (fails ≤70 d on larger sample, 73 d), AI/Digital Health/Bioinformatics (best fit but medians 70.5–80 d, fail D.2.3).
- Reason: highest weighted score (3.80) among journals passing all hard filters; fastest measured median (57 d, n=361); JIF 5.8, Q1 MICROBIOLOGY; strong computational/genomic sections; different domain from sibling f_1.
- Violated preference: median ≤50 d not met (57 d); no candidate with computational fit met it.

## 2026-11-29T22:03:26Z — D2: Topic (tentative) = C1 breakpoint drift in public AST labels
- Alternatives: 17 candidates in literature/candidates.md; C2 merged into C1; C3 killed by PLoS Biol 2025; C14 rejected (engineering, simpler baseline likely equal); C4/C5/C6/C9 crowded.
- Reason: highest score (32/35); public data large (43.5k antibiograms with raw MICs); CPU-feasible; real gap per searches; strong fit to section Antimicrobials, Resistance and Chemotherapy.
- Condition: abandon if the empirical share of legacy-interpreted MIC records is negligible.
- Breakpoint source: AMR R package clinical_breakpoints (CLSI/EUCAST 2011–2026), pinned commit bcd1d06444fb059aea149820634447d36f69c681.

## 2026-11-30T04:39:46Z — D2b: Empirical condition for C1 satisfied
- Development-stage descriptive check (no models, no test set): 2.6% of 254,990 interpretable MIC-based calls disagree with CLSI/EUCAST 2026; pairs with revised breakpoints 5–48% (K. pneumoniae amikacin 27%, polymyxin B 42%, Campylobacter jejuni ciprofloxacin 48%, A. baumannii tobramycin 16%). Topic retained.

## 2026-11-30T04:42:49Z — D3: Reframe topic → censoring-aware genome-to-MIC prediction portable across breakpoint editions and laboratory panels
- Alternatives: abandon AMR area (C8 source attribution: crowded — PLoS Genet 2021, J Infect 2024, Front Microbiol 2025, mgen 2026); genotype-anchored ECOFFs (AAC 2016 genotypic cutoffs for Salmonella exists); MIC-effect catalogue (Lancet Microbe 2025 exists for E. coli).
- Chosen because: (i) ~60% of public MIC records are censored (<=, <, >, >=) with heterogeneous panel ranges — existing genome→MIC ML treats censored values as exact or as classes (Nguyen 2018; mgen 2024 10.1099/mgen.0.001222; npj 2026); (ii) no prior use of interval-censored likelihood boosting (AFT) for MIC found (searches logged); (iii) MIC-level prediction can be re-interpreted under any breakpoint edition, addressing the drift problem constructively; (iv) the audit becomes motivation/RQ1, credited to prior works.
- Must pass E.5 novelty map and E.6 benchmark gate before topic-frozen.

## 2026-11-30 — D4: Novelty iteration 1 (E.6.5) after mixed v1 results
- Alternatives (≥5): U1 catalogue-hierarchical features; U2 monotone MIC constraints for drug-relevant determinants; U3 breakpoint-uncertainty abstention (ATU-style); U4 submitter-balanced reweighting; U5 pooled multi-species model; U6 rule-as-feature stacking.
- Prior-art check: monotone constraints and ATU-style abstention for genomic AMR prediction: no hits; hierarchical naming features: a 2026 Zenodo preregistration tests exact-name+subclass naming (cited).
- Chosen: U1 (inner CV +0.0095, p = 0.008), U2 tested and dropped; U3 kept as a pre-specified secondary analysis. Confirmation on a fresh never-evaluated task set (PREREGISTRATION amendment A1).

## 2026-12-01T22:04:19Z — Framing after A2 results
Decision: keep the project (section 10 failure clause not triggered: RQ2 met on interval-aware EA, Holm p = 0.002, locked and external), but reframe the manuscript as a corrected pre-registered benchmark with a mostly negative method result (see results/V2_DECISION.md). Alternatives: (a) return to E.6.5 for a new method iteration — rejected for now because the decision rule is formally met and the A1 iteration already failed to confirm on fresh tasks; further iterations on twice-evaluated test sets would increase the garden-of-forking-paths risk; (b) claim RQ2 success on EA alone — rejected as misleading given the exact-only EA reversal. Reason: honesty and reviewer FATAL items R11/R12.

## 2026-12-02 — D5: Manuscript v2 framing and title (H.2)
- Framing: a corrected, preregistered benchmark. Headline findings ordered by evidence strength: (1) discarding censored MICs is harmful (registered RQ2 family, Holm p < 0.001, locked and external); (2) interval likelihood vs collapse-to-exact: no bAcc gain; interval-aware EA gain with exact-EA loss (registered secondary metrics, both reported); (3) hierarchical features help every learner (post hoc PH1, labelled), A1 fresh confirmation n.s.; (4) corrected rule ≈ learners on bAcc with lower VME; (5) RQ3 not supported. Rejected alternative: claiming RQ2 success from interval-aware EA alone (misleading given exact-EA reversal).
- Prior art: Shuaibu 2026 (Zenodo 10.5281/zenodo.23279195, verified via Zenodo API) argues censored likelihood is required (K. pneumoniae, log-likelihood scoring). Positioned as complementary: we test categorical/EA endpoints across 7 species with held-out submitters.
- Title candidates (scored 1–5 on finding-led, clarity, search terms, specificity, no hype, no acronyms, length; total /35):
  1. Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction (31) ← chosen (finding-led; MIC is standard in the journal; 20 words, slightly above the 18-word target, accepted for specificity)
  2. Censored MICs in public genome–phenotype data: keep them, but an interval likelihood does not improve susceptibility calls (29)
  3. Do censored-likelihood models improve genome-based antimicrobial susceptibility prediction across laboratories? (28; question-led but hides the main positive finding)
  4. Keeping censored minimum inhibitory concentrations, not modelling them as intervals, drives genome-based susceptibility prediction (27; "drives" overstates)
  5. A preregistered benchmark of censoring, features and breakpoints in genome-to-MIC prediction from NCBI data (26; descriptive, no finding)
  Other 20 candidates, each scored ≤ 24 or overclaiming relative to the v2 results:
  6. Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions (v1 title; overclaims, RQ3 n.s.)
  7. Interval-censored boosting for genome-to-MIC prediction on public NCBI data (method-name, no finding)
  8. How should censored MICs be handled when predicting susceptibility from genomes? (question, vague)
  9. Discarding censored MICs harms genome-based susceptibility prediction (true but omits main contrast)
  10. Essential agreement on censored MICs depends on its definition (secondary finding only)
  11. Catalogue-hierarchical features improve genome-based susceptibility prediction across learners (post hoc result as headline)
  12. Breakpoint drift and censoring in public antibiograms: consequences for genomic prediction (vague)
  13. Genome-to-MIC models on pooled public data: what matters is keeping censored records (informal)
  14. A corrected benchmark of censoring-aware MIC prediction from AMRFinderPlus genotypes (descriptive)
  15. Censored likelihoods do not improve susceptibility calls from genomes (overgeneralises beyond the data)
  16. Public MIC data, censoring and breakpoints: a benchmark of eight methods across seven species (descriptive, long)
  17. When is an interval-censored likelihood worth it for MIC prediction from genomes? (question; answer not general)
  18. Rules, classifiers and MIC models for genome-based susceptibility prediction on multi-laboratory data (no finding)
  19. Re-reading MIC predictions under new breakpoints: no advantage over edition-specific classifiers (secondary finding)
  20. Learning from censored minimum inhibitory concentrations across laboratories: a preregistered evaluation (no finding)
  21. Censoring, catalogue features and breakpoint editions in genomic antimicrobial susceptibility prediction (list title)
  22. The AMRFinderPlus rule remains hard to beat for genome-based susceptibility prediction (secondary finding, informal)
  23. Keep the censored MICs: lessons from a multi-laboratory genome-to-phenotype benchmark (informal)
  24. Accelerated-failure-time models for censored MICs: a multi-species evaluation on public data (acronym-free but method-led)
  25. Genome-based MIC prediction under panel censoring and breakpoint revisions (descriptive)
- Running title: "Censored MICs in genome-based susceptibility prediction".

## 2026-12-02 (session 5) — D6 draft: E.6.5 novelty iteration 2 candidates (gate v3 FAIL: interpretability 2 < median 3.5; novelty 3 < q75 3.25)
Diagnosis: reference papers that beat us on interpretability report mechanism-level effects (which determinants shift MIC, by how much); ours reports SHAP rankings only. Novelty is "benchmark with negative method result".
Candidates (all on training/validation data only, no test access unless a release run is registered):
- U1 Determinant MIC-shift estimation under three censoring treatments (drop / collapse-to-exact / interval likelihood), linear interval regression per species–drug with submitter and SNP-cluster adjustment; compare shifts to published expected effects. Prior art: CRyPTIC 2023 (Nat Commun, 10.1038/s41467-023-44325-5) does interval regression with cluster random effects for M. tuberculosis mutations, but does not compare censoring treatments or multi-panel limits. Kept (must cite CRyPTIC).
- U2 Controlled re-censoring experiment: take exactly-measured training MICs, impose synthetic panel limits at varying positions/fractions, retrain each learner; explains when interval likelihood should and should not help (mechanism for the null bAcc result). Prior art search: no hits for controlled re-censoring of genome-MIC data. Kept.
- U3 Lineage-confounding test of feature attributions (SHAP/effects with vs without SNP-cluster adjustment). Kept as part of U1.
- U4 Independent external cohort (BV-BRC). Needs network host bvbrc.org and overlap de-duplication with NCBI; feasibility to check.
- U5 Edition-specific tuning of classifiers (CLSI 2020/EUCAST) — fairness fix demanded by reviewers; not a novelty upgrade but required.
- U6 ResFinder/PointFinder rule baseline — needs assemblies or name mapping; low priority.
Final choice deferred until R16-R21 reviews are in; register as PREREGISTRATION amendment A3 before running.

## 2026-12-03 — Novelty iteration 4 (A5)
Gate v5 failed on novelty only. Candidates: (1) prospective confirmation on post-freeze NCBI antibiograms — infeasible (0 records modified since freeze); (2) BV-BRC external confirmation — host blocked by network policy and no AMRFinderPlus genotypes (feature mismatch); (3) real breakpoint revisions as a natural experiment for the A4 mechanism — feasible, train-only, registered prediction; (4) determinant-effect resource table — modest, can be added as a supplementary data file from S1b; (5) clarity restructure (amendment history to Supplement). Prior-art check (web, 2026-12-03): reinterpretation of historical AST data under revised breakpoints is described (e.g. NHSN AR Option MIC evaluation; Frontiers 2025 commentary on interpretive drift) but no study tests how censoring treatments in genome-based prediction behave under real edition changes. Chosen: (3) as A5, plus (5) and (4) as presentation changes.

## 2026-12-03 Amendment A7 and exploratory reframing (session 13)
Cycle-3 reviews (R30-R37) converged on anti-conservative species-cluster inference, a truth-coding defect, circular simulations, asymmetric tuning and post hoc framing. Alternatives considered: (a) keep species-cluster bootstrap and add caveats (rejected: R32 simulation shows ~0.90 coverage; R36 shows S5 contradictions); (b) abandon topic and return to E.2 (deferred: stall_counter 1 < 3; real-data discard effect and simulation result remain informative); (c) correct, re-analyse with genus-level t + Holm and reframe as exploratory (chosen: honest, fixes the identified defects without new test-set decisions). Registered as A7 (e81cefe2c) before any run. Result: only F7 supported; manuscript v7 says so.

## 2026-12-03 — Back matter (human author instruction, carried over from branch claude/dreamy-albattani-k2pkrs commit a1411bdea)
The human author instructed: keep author names/affiliations/CRediT as placeholders until submission (they will supply them); Funding = none; Conflict of Interest = none; the authors will personally verify the work. Applied on the main line: Frontiers no-funding wording (COI wording was already 'none'). The Generative AI verification sentence stays bracketed for the authors to complete themselves; the agent does not write the attestation.

## 2026-12-03 — Divergent branch claude/dreamy-albattani-k2pkrs not merged
It forked at 14ed47987 (cycle 3) and ran its own amendment A7 (CLSI binary-label fix) and cycle-3 author mode in parallel with the main line, which had already completed its own A7, cycle 4 and cycle 5. Merging would create two conflicting A7 amendments and ~30k file conflicts. Only the author's back-matter instruction was carried over. Its distinct ideas (CLSI binary label from S breakpoint only, R33-1) should be checked against the main line's A7 truth fix in the next author-mode pass.

## 2026-12-05 — Final title (H.2), authors and back matter (human author instruction)
The author asked for a title a non-specialist understands, framed around the real-world problem. 25 candidates scored 1–5 on: states finding, plain language, search terms, specific, no hype, no unexplained acronyms, 10–18 words (max 35).
| # | Candidate | Score |
|---|---|---|
| 1 | Discarding out-of-range antibiotic test results weakens resistance prediction from bacterial genomes: evidence from two public databases | 33 |
| 2 | Keep the "too high to measure" results: out-of-range antibiotic tests and genome-based resistance prediction | 30 |
| 3 | Out-of-range antibiotic test results matter when predicting drug resistance from bacterial DNA | 30 |
| 4 | Throwing away incomplete laboratory results makes DNA-based antibiotic resistance predictions less accurate | 29 (overstates: "less accurate" in every case) |
| 5 | Why out-of-range antibiotic test results should be kept when predicting resistance from bacterial genomes | 29 |
| 6–25 | variants with "censored MICs", "interval regression", "genotype–phenotype", "machine learning" (jargon, 17–24), "A cross-archive replication…" (no finding, 20), question titles (22–26), "public genome–phenotype data…" (previous title, 24) | ≤26 |
Choice: #1. Accurate to the evidence (cross-archive replication; role-swap and add-back contrasts pass Holm; the within-archive average does not, which the Abstract states). Running title: "Out-of-range test results and resistance prediction". Abstract opening and closing reframed in plain language; "did not change" replaced by "no difference was detected".
Authors (instructed by the human author, 2026-12-05): P N Bhargav Teja (first; bhargavteja.pn2023@vitstudent.ac.in) and Ragavan K (second, corresponding; ragavan.k@vit.ac.in), both School of Computer Science and Engineering (SCOPE), Vellore Institute of Technology, Vellore, India. CRediT roles drafted by the agent from the usual student/supervisor split — authors must confirm. Data availability points to the GitHub repository (must be made public before submission); no Zenodo DOI exists yet, so none is cited. Generative AI statement: model Claude Opus 5.5, 29 Nov–5 Dec 2026, ends with the Frontiers responsibility sentence; the agent does not state that a human verification took place.
