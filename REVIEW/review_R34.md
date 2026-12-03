# Review R34 — Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy)

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (v3).

**Reviewer stance (as assigned):** competing researcher; default to reject unless proven otherwise; focus on whether the reported effects come from tuning, data choice, unfair baselines, analysis choices or simulation design rather than the claimed mechanism. Particular scrutiny of (i) the discard-penalty decomposition, (ii) the breakpoint-straddling explanation (synthetic re-censoring vs the real-edition test), (iii) the determinant-shift simulations (A4/S1, A6), and (iv) the rule-vs-learner comparison.

**Summary judgement.** This is an unusually careful, candid manuscript, and much of its honesty (negative RQ2/RQ3, failed A1 confirmation, test-informed rule, inconclusive real-MIC test) is to its credit and pre-empts many standard criticisms. But candor is not the same as evidence, and when I follow the assigned focus the picture is this: **the three "mechanistic" findings that now carry the title — the determinant-shift bias, the breakpoint-straddling condition, and the magnitude of the discard penalty — are each supported chiefly by a simulation or re-censoring design that is arranged to produce them, while the one test on real data in each case is null, inconclusive, or untestable.** The paper states these limitations in prose but still promotes the simulation-derived magnitudes to the Abstract and Conclusion. The headline claims therefore rest on simulation design and label coupling more than on the claimed mechanism. My controls (in `REVIEW/r34_controls/`) reproduce two of these artifacts on training/committed data. I recommend **major revision**: the quantitative mechanistic claims must be demoted to the status their real-data tests support, and the statistics re-expressed honestly.

Controls run (training/committed data only, no test-set evaluation):
- `REVIEW/r34_controls/s1_circularity_control.py` — collapse "bias" is sign-determined by the positivity clip and censoring share; interval recovery is built in under the generator family (R34-1).
- `REVIEW/r34_controls/discard_penalty_degeneracy.py` — ~21% of exact-only CV folds are one-class and ~34% score at chance (R34-4).

---

## MAJOR issues

### R34-1 (MAJOR) — The determinant-shift simulations (A4/S1, A6/T1) are circular and the truth is clipped positive, so the headline "about two dilutions" bias is largely built in
**Location:** Results 3.4; Abstract; Discussion; `scripts/a4_e9_sim.py`, `scripts/a6_e9_robust.py`.
**Evidence.**
1. *Generator = estimator family.* In `a4_e9_sim.py` the ground truth `beta_true` is produced by `fit(Xd, tr[["lo","hi"]], nd, L2_RIDGE)` — a ridge **interval-Gaussian** fit — and the latent log2 MIC is then simulated as `X@beta + submitter + N(0, sigma^2)`. The "interval" estimator compared is the **same** interval-Gaussian likelihood (weak penalty `L2_E9=1e-3`). Reported interval error is therefore +0.01 dilutions (MAE 0.32) essentially by construction: it is the correctly specified MLE of its own generator. The committed numbers confirm it (`results/a4/e9sim_family_level.csv`: `err_interval` mean +0.008).
2. *A6/T1 does not fix this.* T1 reuses the **identical** `beta`, submitter structure, and mean/link, and only swaps the residual **tails** (logistic, t3). It never misspecifies the mean structure, the Gaussian interval link, or the linearity — the only ways the interval model could actually be wrong. Unsurprisingly interval stays near-unbiased.
3. *Positivity clip.* `BETA_CLIP=(0.0, 8.0)` forces every true effect `>= 0`. Collapsing `">x" -> 2x` discards the right tail, which can only pull a **positive** effect toward zero. "Collapse understates" is thus the only arithmetically available direction. My control (`s1_circularity_control.py`) shows that with a **negative** true effect the collapse estimator **over**states (bias flips sign), and that the collapse bias magnitude tracks the carrier right-censoring share — pure arithmetic, independent of any mechanism.
4. *The one honest test is null.* A6/T2 re-censors **real exactly measured MICs** (reference = uncensored fit). There the interval likelihood's absolute-error advantage is **inconclusive** (both25, rc>=0.5: +0.42, 95% CI −0.31 to +0.96; species-level sign-flip p 0.28; `results/a6/statistics_a6.json`). The manuscript reports this (Sec 3.4, "+0.14 ... not shown") but the Abstract still leads with "understated ... by about two dilutions ... the interval likelihood was more accurate."
**Why it matters.** The determinant-effect result is promoted as the "clearest benefit of the censored likelihood." If its magnitude comes from a self-fulfilling simulation and a positivity clip, it cannot be cited as the practical size of the error on real heterogeneous data.
**Exact fix.** (a) State plainly in the Abstract/Conclusion that the "~2 dilutions" figure is a *simulation* number from a design that assumes the interval model's own structure and non-negative effects, and that on real re-censored MICs the interval advantage was not shown. (b) Add a genuine mean-structure/link misspecification (e.g. simulate from the collapse/exact-scale OLS model, or from a non-linear or bidirectional-effect generator) and report whether interval still wins. (c) Report S1/T1 with the positivity clip removed. **New experiment needed: yes.**

### R34-2 (MAJOR) — The breakpoint-straddling explanation (Sec 3.3) is unfalsified on real data; it rests entirely on synthetic re-censoring
**Location:** Results 3.3; `results/A5_DECISION.md`; `scripts/a5_editions.py`.
**Evidence.** The "likelihood helps only when censored readings straddle the breakpoint" claim is demonstrated only in E1/S2 synthetic re-censoring. The registered real-edition natural experiment (A5) that was designed to confirm it **could not test the confirmatory hypothesis**: of 127 task–standard–edition cells, 9 straddle (>=5% indeterminate) and **all 9 were excluded** by the registered eligibility rule (too few categorised validation records per laboratory-grouped fold). The only "positive" real-data signal is the exploratory D14 relaxation: **3 cells, all *Escherichia coli***, with gains +0.007, +0.018, **+0.236** — i.e. a mean dominated by one outlier task and zero across-species replication. In real training data the straddling regime is vanishingly rare (median 0.1% indeterminate under CLSI 2026).
**Why it matters.** Sec 3.3 and the Conclusion present the straddling condition as *the* mechanism reconciling the null RQ2 with the Shuaibu (2026) argument. A mechanism that cannot be tested on real data, occurs in 0.1% of records, and whose only real-data hint is one E. coli cell, is a hypothesis, not a finding.
**Exact fix.** Reframe Sec 3.3/Conclusion so the straddling condition is explicitly labelled a synthetic-only result with the real-edition test underpowered; remove or heavily caveat the exploratory 3-cell number (do not average a +0.236 outlier into a "+0.087"); and move the practical implication ("would matter after a breakpoint is lowered") to clearly-flagged speculation. **New experiment needed: yes** (a powered real-data test, e.g. pooling straddling cells across species with a hierarchical model, or an organism tested on a foreign panel), *or* explicit acknowledgement that it is not currently testable.

### R34-3 (MAJOR) — Species-level "p-values" are at the floor of a 5–7 unit sign test, and the S1 bootstrap pseudo-replicates families
**Location:** Results 3.2–3.4; Methods 2.10; `results/a4/statistics_a4.json`, `results/a6/statistics_a6.json`.
**Evidence.** The species-level sign-flip test has only 5–7 clusters, so its minimum achievable two-sided p is 0.0625 (5 sp), 0.03125 (6 sp), 0.0156 (7 sp). Consequently:
- The straddling gain's "species-level sign-flip p 0.062" (Sec 3.3) **is** the 5-species floor — it means "all 5 species agreed in sign" and is formally **non-significant**, yet it is presented as support for the mechanism.
- Numerous headline results reported as "p 0.031" (within-submitter selection 3.2; determinant shift 3.4; T1 3.4) are the 6-species floor — again just "all species agree."
These are near-binary indicators of sign concordance, not calibrated evidence, and should not be reported as p-values next to bootstrap CIs as if they add independent rigour. Separately, the S1 simulation inference treats **221 determinant families as independent** (Wilcoxon p≈1e-37; `statistics_a4.json` "n_tasks": 221, wins/losses 7/214) although families within a task share one simulated dataset and submitter design — pseudo-replication that massively overstates the evidence.
**Why it matters.** The manuscript leans on "species-cluster" and "species-level" inference as its defence against the small number of species; but with 5–7 clusters the test can only ever return one of a few values and provides little power or calibration. Readers will over-read p=0.031/0.062.
**Exact fix.** Replace the floor-valued sign-flip "p-values" with an explicit statement of sign concordance (e.g. "all 6 species positive") and rely on the species-cluster bootstrap CI; stop calling p=0.062 supportive. For S1/T1, resample at the task (or species→task→family) level, not the family level, and report the family count as descriptive only. **New experiment needed: no** (re-analysis of committed results).

---

## MODERATE issues

### R34-4 (MODERATE) — The discard-penalty decomposition is inflated by class degeneracy that is definitional, not informational
**Location:** Results 3.2; Table 4 (E2); `results/a3/e2/*.csv`.
**Evidence.** My control (`discard_penalty_degeneracy.py`, committed train-CV results only): of 252 exact-only CV folds, **20.6% are effectively one-class** (NS prevalence <5% or >95%) and **34.5% score bAcc <= 0.55** (chance). Because right-censored == resistant under CLSI 2026, dropping censored records deterministically strips the resistant class, and a one-class training set cannot yield bAcc above 0.5 whatever "information" the labels hold. The 0.187–0.209 penalty is therefore substantially a missing-class artifact. The size+class-matched control (remainder 0.098) matches only the **marginal** S/NS ratio; it does not restore the specific high-MIC genotype→MIC exemplars, so it cannot separate "missing class" from "missing beyond-panel isolates."
**Why it matters.** Sec 3.2's thesis — censored records "carry information beyond their number ... because discarding them removes particular isolates within each laboratory" — is partly a restatement of "you deleted one class." The quantitative split (26% size / 0% lab / 74% within-lab selection) over-credits the mechanism.
**Exact fix.** Add the missing control: hold the exact-only **size** fixed but re-inject resistant (right-censored) isolates at the full-data rate (as labelled records), and report how much of the 74% survives; report the fraction of the penalty contributed by folds with degenerate class balance. Soften the "information beyond number" language accordingly. **New experiment needed: yes** (training-data control).

### R34-5 (MODERATE) — The rule-vs-learner comparison uses a test-informed rule and a frozen 0.5 threshold
**Location:** Results 3.5; Methods 2.7, 2.11; Table 5; `scripts/a4_rule_sens.py`.
**Evidence.** The AMRFinderPlus "rule" that the paper concludes no learner beats was **revised after the first run's test results were seen** (intrinsic genes removed, drug keys rewritten; Sec 2.11 admits it is "test-informed"). The learners are scored at the registered 0.5 threshold, but at a **train-prevalence threshold** the hierarchical classifier **beats** the rule (+0.028, CI +0.006 to +0.056; Table 4/E4) with fewer major errors, and the learners' VME excess over the rule disappears. The "rule is better on fully independent isolates (−0.056)" result uses species-level sign-flip p=0.031 (= 6-species floor, see R34-3) on 47 tasks.
**Why it matters.** "No learner was shown to beat a corrected AMRFinderPlus rule" is the paper's banner negative result, but it compares a baseline tuned post hoc on test feedback against learners pinned to an arbitrary operating point. That is an unfair baseline in the direction that favours the headline.
**Exact fix.** Report the learner-vs-rule comparison at a **common, pre-specified** operating point (train-prevalence or cost-weighted) as the primary contrast; label the corrected rule as test-informed everywhere it appears in Results/Conclusion (not only Methods); and state that the hierarchical classifier beats the rule at the prevalence threshold. **New experiment needed: no** (committed results suffice).

### R34-6 (MODERATE) — E1 re-censoring is engineered to straddle the breakpoint; the +0.143 "gain" is the mechanical cost of collapse mislabeling
**Location:** Results 3.3; Table 4 (E1); `scripts/a3_traincv.py` (`limits`, `censor`).
**Evidence.** In E1 the synthetic panel limits are chosen from training quantiles and then classified by whether they fall across the CLSI 2026 breakpoint (S2). When they do, collapse maps ">x" (x below breakpoint) to 2x and can flip a possibly-resistant isolate to a susceptible training label; the interval likelihood does not. The +0.143 "gain" is that definitional mislabeling, not an emergent property. Nominal and realised censoring are also decoupled (22% realised at nominal right-25%, 58% at nominal both-40%), so the scenario labels do not describe the actual censoring load.
**Why it matters.** The experiment is presented as identifying *when* the likelihood helps, but it is constructed to create exactly the condition under which collapse must fail. It demonstrates an arithmetic identity, and (per R34-2) the condition is near-absent in real data.
**Exact fix.** Describe E1 as a constructed demonstration of the collapse mislabeling identity; report realised censoring fractions in the main text next to every E1 number; and avoid implying the magnitudes transfer to public data. **New experiment needed: no.**

### R34-7 (MODERATE) — The central narrative was selected after the registered hypotheses failed and after an internal journal-fit benchmark
**Location:** Methods 2.11, 2.12; Abstract; Conclusion; Supplementary deviations.
**Evidence.** By the authors' own account (Sec 2.11), the analyses that "now carry the title" (controlled re-censoring, size-matched control, determinant shifts) were added **after** RQ2 (bAcc) and RQ3 failed on the test sets, **and** because an internal benchmark against target-journal articles "rated the earlier versions below that set on novelty." Both test sets were evaluated before the corrected re-analysis (2,730 logged accesses), and some pre-A4 re-scorings were not logged. This is textbook garden-of-forking-paths: the story was chosen to fit a null result and a desired novelty profile.
**Why it matters.** Even though the new analyses use training data, the *framing*, task set, and emphasis were chosen with knowledge of what did and did not work on the test sets; the confirmatory status of the paper is weak.
**Exact fix.** Keep the candor but add a single explicit "confirmatory vs exploratory" table classifying every titled claim, and state in the Abstract that the central analyses are exploratory re-framings added after the registered tests failed. **New experiment needed: no.**

---

## MINOR issues

### R34-8 (MINOR) — Real-data determinant-shift magnitudes are inflated by non-identified estimates beyond the panel
**Location:** Results 3.4; `scripts/a3_determinants.py`; `results/a3/e9/*.csv`.
**Evidence.** The real-data collapse-minus-interval mean (−2.78) is inflated because 31 of 155 interval estimates exceed 8 dilutions (largest 18.7) — values no panel can measure and that the interval model is not identified to estimate when carriers are fully right-censored. The paper acknowledges this but still reports the −2.78/−3.59 means next to the simulation's calibrated numbers.
**Why it matters.** Juxtaposing non-identified point estimates with simulation magnitudes invites readers to treat them as comparable effect sizes.
**Exact fix.** Report real-data interval estimates beyond the panel only as censored lower bounds (e.g. ">= several dilutions") and base the reported magnitude solely on the ridge-penalised or within-panel subset (−1.41 / −2.77). **New experiment needed: no.**

---

## Checks against `REVIEW/real_reviewer_patterns.md`
The manuscript handles most recurring criticisms well: versioned CLSI/EUCAST breakpoints and MIC→SIR interpretation (A1), per-task class counts and VME/ME (A2/A4/C2), held-out-laboratory + later-submission evaluation and lineage-independent subsets (B1/B2/B3/C1/E3), rule baseline and constant/prevalence null (D1/D2), interval CIs (C3), documented split/CV/tuning (C4), released data, splits, code and per-seed results (G1–G3). The gaps my focus exposes are F2 (**overstated mechanistic claims not matched by the real-data evidence** — see R34-1/2) and D1/D2 fairness (**baseline is test-informed and operating-point-sensitive** — R34-5), plus a statistics-rigour gap (C3-adjacent) in the species-cluster p-values (R34-3). These are the points previous reviewers under-weighted: they accepted the simulation magnitudes and the "no learner beat the rule" banner at face value.

## Did I find fewer than 5 MAJOR+MODERATE? No.
7 MAJOR+MODERATE issues (3 MAJOR, 4 MODERATE) plus 1 MINOR. None is invented to hit a quota; each is tied to committed code/results and, where feasible, a reproducible control.

---

## Scores (1–10)
- **Novelty:** 6 — the censoring/breakpoint audit and the "when does the likelihood help / what does it cost in EA" framing are genuinely useful; the mechanistic claims that would raise novelty are the weakly-supported ones.
- **Rigour:** 5 — strong engineering and pre-registration, but the central mechanistic conclusions rest on self-favouring simulations and definitional couplings, with the real-data tests null/untestable.
- **Statistics:** 4 — species-cluster bootstrap is reasonable, but the floor-valued sign-flip "p-values" and the 221-family pseudo-replication overstate evidence and are used as if confirmatory.
- **Reproducibility:** 9 — registered protocol, logged test accesses, released data/splits/code/per-seed results; I reproduced two artifacts directly from committed data.
- **Clarity:** 6 — exceptionally thorough but dense; the candor is buried in long methods paragraphs while the Abstract/Conclusion still lead with the simulation magnitudes.
- **Journal fit:** 7 — squarely in scope for the section; a cautious, descriptive version would fit well.

## Recommendation: **MAJOR REVISION** (reject in current form unless the mechanistic claims are demoted to what their real-data tests support).
