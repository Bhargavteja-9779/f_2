# Review R33 — Data and generalisation

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"
**Venue:** Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy)
**Reviewer focus:** dataset validity, label/MIC quality, panel/platform limits, leakage re-audit, subgroup performance, domain shift, external validity.

## Summary judgement

This is an unusually candid and self-critical manuscript. It reports mostly null or negative registered results, corrects a long list of its own earlier errors, and repeatedly warns the reader about test-informed analyses and non-independent splits. That honesty is genuine and raises the floor on rigour relative to the typical submission in this space. The problem is that the paper's *remaining positive claims* — the ones it leads with in the abstract, title and conclusion — rest on exactly the parts of the data pipeline that my re-audit finds weakest: a mislabelled "held-out-laboratory" design that is really held-out-batch within a few surveillance programmes, an "independent" subset too thin and single-lab to carry the headline rule-beats-learner result, an "external/temporal" set that is neither later in time nor an independent population, a binary truth function that silently discards unambiguously-resistant censored records, and features that partly encode which AMRFinderPlus catalogue version was run on which split.

None of these individually kills the central *descriptive* contribution (that public genome–MIC data are mostly censored and that discarding censored records hurts). But collectively they mean the paper's generalisation and causal claims are not supported at the strength stated, and several are confounded in ways the current analyses do not resolve. I recommend **major revision**.

I found **5 MAJOR and 4 MODERATE** issues (plus 3 MINOR), above the threshold in my brief; I did not need to pad.

---

## MAJOR issues

### R33-1 (MAJOR) — Binary truth silently discards certainly-non-susceptible censored records
**Location:** `src/bpdrift/experiment.py:60-70` (`truth_ns`), `src/bpdrift/interpret.py:46-58` (`categorise`); control `REVIEW/r33_controls/c7_ir_span_exclusion.py`.

`truth_ns` derives the S-vs-NS label by calling the three-category `categorise`, which returns `indeterminate` (→ NaN, dropped) whenever an MIC interval is not *wholly* within a single S/I/R band. But a right-censored reading such as `>8` for E. coli ampicillin (CLSI 2026 S≤8, R≥32) spans the **I and R** bands only: it is unambiguously **non-susceptible** for the binary task, yet it is thrown away. My audit finds this removes certainly-NS records at non-trivial rates:

- E. coli ampicillin locked test: 220 certainly-NS records dropped vs 575 kept (28% of NS lost).
- E. coli amox-clav locked test: 130 dropped vs 249 kept (34%).
- K. pneumoniae amox-clav locked test: 26 dropped vs 32 kept (45%).
- S. aureus gentamicin external: 15 dropped vs 22 kept (41%).
- Totals: ~378 certainly-NS records dropped from the locked test and ~325 from training under CLSI 2026; the dropped readings are almost all deposited "ND" `>8/4`-type values from Sensititre food-animal panels.

**Why it matters.** These are true positives for the exact binary task the paper scores. Dropping them (a) distorts non-susceptible prevalence used to set the "training-prevalence threshold," (b) removes the hardest resistant isolates from binary classifier training, and (c) makes the very-major-error and balanced-accuracy numbers non-comparable across tasks because the denominator silently changes. It also interacts with the paper's central censoring argument: these are precisely the "resistant isolates beyond the panel" the paper says matter, and the binary truth function discards them.

**Fix.** In `truth_ns`, collapse the interval against the **single S breakpoint** (NS iff `lo > bS`), not the 3-way bands; an interval entirely above S is NS regardless of the I/R boundary. Re-derive all categorical labels and metrics, and report how many records change class. Needs re-computation (no new test access — this is a labelling fix on stored data).

### R33-2 (MAJOR) — The "independent isolates" result rests on a thin, single-lab subset
**Location:** manuscript Sec 3.5 / Discussion; `results/a4/statistics_a4.json` S7; controls `c2_independent_subset.py`, `c3_independent_power.py`, `c4_independent_sensitivity.py`.

The headline "no learner beat the rule, and the rule was *better on fully independent isolates* (−0.056)" is a load-bearing claim. Re-deriving the independent subset with the paper's own alias (r25 t2) + BioProject + SNP-cluster rule, I get **1044 locked-test isolates (13.2%)** that are leakage-free, and they are dominated by one submitter per species: A. baumannii 89% jcvi, Campylobacter coli/jejuni 100% U. Melbourne, P. aeruginosa 100% CDC, S. aureus 100% Queensland Health, Salmonella 52% CDC. Per task the median minority-class count in the independent locked test is **15**, and **14 of 50 tasks have <10 minority isolates**.

My sensitivity re-analysis on the committed stored scores (`c4`, two-stage species bootstrap):
- all tasks: −0.056 (CI −0.094, −0.013)
- tasks with ≥10 minority: −0.044 (CI −0.079, −0.003)
- tasks with ≥20 minority: **−0.035 (CI −0.090, +0.003)** — no longer excludes zero.

So the "rule wins on independent isolates" conclusion is driven by the smallest, noisiest, most single-lab tasks and is not robust to a minimal power filter. The binary-classifier-beats-rule claim on the same subset (−0.073) attenuates identically.

**Why it matters.** This is the manuscript's main generalisation claim and its main caveat on the learners. It is presented with a CI that excludes zero, implying robustness it does not have.

**Fix.** Re-run the independent-subset contrasts with a pre-specified minimum minority count, report per-species not just pooled, and state plainly that the subset is effectively one laboratory per species (so "independent" means "one unseen lab," not a population). State the attenuated estimate. Needs re-computation on stored predictions (no new test access).

### R33-3 (MAJOR) — "Held-out laboratories" are not independent laboratories
**Location:** Sec 2.5, Sec 4, `data/LEAKAGE_AUDIT.md`; control `c1_composition.py`.

The split holds out whole submitter groups, but per species the locked test collapses onto one or two submitters: S. aureus locked test **100% one submitter** (Queensland Health), P. aeruginosa **91% CDC**, Salmonella **67% FDA-CVM**, A. baumannii **85% jcvi**, Campylobacter jejuni **77% USDA-FSIS**. Effective number of test laboratories (inverse Simpson) is 1.0–2.1 for five of seven species. Meanwhile 64% of locked-test isolates share a BioProject with training and 52% a SNP cluster (the paper's own numbers; I reproduce 79% BioProject and 51.5% SNP). The submitter-group normalisation itself merges partner labs of the same programme (NARMS, VetLIRN), so "different submitter" ≠ "different laboratory/method/population."

**Why it matters.** The paper's framing throughout ("held out submitters," "multi-laboratory comparison," "later submissions") implies external validity. In reality most species' test sets are a held-out *batch* from the same surveillance programme. This is the single most study-relevant criticism in the reviewer-pattern catalogue (B1/C1/E2) and is under-stated: the Discussion admits it in one sentence but all headline numbers are still pooled across tasks as if labs were independent.

**Fix.** Report the effective number of test laboratories per species (Table), and restrict the primary generalisation claims to the species where ≥2 substantial independent labs exist (effectively E. coli and K. pneumoniae). Re-label "held-out laboratories" as "held-out submitter batches" except where genuinely independent. No new experiment; reporting + re-framing.

### R33-4 (MAJOR) — The "external/temporal" set is not temporal and not an independent population
**Location:** Sec 2.5, Sec 4; control `c8_temporal.py`.

The external set is defined as submissions ≥2025-01-01, and the paper claims it "combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change." My audit shows it is not even later in collection time: **63% of external isolates were collected no later than the training 90th-percentile collection year**; median collection year is 2021 (external) vs 2019 (locked test) — i.e. the external set is on average *contemporaneous or older* in biology, with a median 4-year submission lag. Only 1.1% were collected in 2025+. For Campylobacter coli/jejuni and Salmonella the external set is 100% a single submitter (PHAC / APQA).

**Why it matters.** The paper repeatedly cites external-set agreement as evidence the censoring conclusions hold "on isolates independent of training." But the external set confounds lab, country and catalogue version with a submission-date gate that does not correspond to temporal drift, and for several species is again one lab. It cannot bear the "temporal validity / domain-shift" weight assigned to it, and the manuscript's own hedge (Sec 4) is buried while the abstract and results use it as corroboration.

**Fix.** Either rebuild a genuine temporal split on **collection** year (and report its composition) or rename the set "later-deposited set" and drop all temporal-drift language. Report collection-year distributions per split. No new test-set evaluation needed if renamed.

### R33-5 (MAJOR) — AMRFinderPlus database version is a split-correlated feature confounder
**Location:** Sec 2.1 / data availability; control `c5_genotype_version_shift.py`.

Features are AMRFinderPlus determinant tokens, but the catalogue/DB version that produced them differs systematically by split. Examples (isolate-level crosstabs): Salmonella locked test is 95% DB `2025-12-03.1` while training is 94% other versions; P. aeruginosa has no `2026-08` isolates in the locked test but 24% in training; E. coli training is 100% `2026-03` while external has `2026-05/08/10`. Crucially, **determinant tokens themselves shift with version**: 30 tokens occur ≥2% in one K. pneumoniae DB version and 0% in another; for P. aeruginosa, `oprD` truncation calls (`oprD_W6Ter`, `oprD_D286Gfs…`) appear at 15–20% under `2026-01` and **0% under `2026-08`**. Mean token count per isolate and the share of PARTIAL/POINT calls also move with version.

**Why it matters.** When the DB version is correlated with the split, a model can exploit version-specific token presence/absence as a proxy for split membership — a subtle form of batch leakage that affects *all* determinant-based methods, including the rule. It also means apparent domain shift between train and test is partly software drift, not biology. The leakage audit (item 8) notes catalogue knowledge is "shared by all methods" but does not check that version is balanced across splits — it is not.

**Fix.** Re-genotype all isolates with a single frozen AMRFinderPlus DB version (the paper already has `2026-10-29.1` for the rule), or at minimum report the version×split crosstab, test token-prevalence homogeneity across versions within a split, and add a sensitivity analysis restricted to one DB version. Needs a (training-side) re-genotype or at least the homogeneity reporting.

---

## MODERATE issues

### R33-6 (MODERATE) — The discard-penalty decomposition is driven by left-censoring and degenerate tasks, not the stated mechanism
**Location:** Sec 3.2, Discussion; control `c10_discard_direction.py` on `results/a3/e2_task_level.csv`.

The paper's narrative is that discarding censored records "removes, within each laboratory, the isolates with MICs beyond the panel [i.e. resistant]." Classifying the 52 E2 tasks by the direction of prevalence change in the exact-only set:
- **55%** of the total penalty comes from tasks where the exact-only set is depleted of **susceptible** isolates (left-censored `≤x` lost), the *opposite* of the stated "lose resistant isolates" mechanism;
- only 32% comes from right-censoring-dominated tasks;
- **8 near-single-class tasks (minority <5%)** contribute 28% of the penalty with a mean penalty of 0.38, i.e. the exact-only model collapses to the bAcc=0.5 floor — an artefact of losing the only few minority exact records, not an information argument.

**Why it matters.** The "exact-only sets are systematically depleted of the isolates that define resistance" claim (Discussion, Conclusion) is only half-true and is inflated by floor artefacts. The size-vs-information split (26%) is also sensitive to these degenerate tasks.

**Fix.** Report the decomposition split by censoring direction and excluding near-degenerate tasks; restate the mechanism symmetrically (discarding removes whichever class the panel censors). Uses committed CV results only.

### R33-7 (MODERATE) — Panel-limit domain shift between train and test is large and unmodelled
**Location:** Sec 2.9, 3.3; control `c9_panel_shift.py`.

For a paper about censoring, the test panels differ markedly from training: **23/53 tasks have a different modal right-censoring limit in locked test vs training**, and the share of test records whose censoring limit never appears in training reaches 49% (E. coli aztreonam), 61% (E. coli amox-clav external), 82–85% (A. baumannii cipro/imipenem external). Interval-aware EA counts any prediction beyond a censoring limit as agreeing, so where the test panel is narrower or wider than training the EA metric partly measures panel geometry, not predictive skill.

**Why it matters.** The "interval-aware vs exact EA give opposite rankings" result (Sec 3.3) and the EA comparisons to the constant baseline are confounded by this shift; the interval-aware advantage is partly a reward for predicting past panel limits that differ between splits.

**Fix.** Report panel-limit shift per task, and stratify the EA comparisons by whether the test panel matches the training panel. Uses frozen data only.

### R33-9 (MODERATE) — Human clinical breakpoints applied to a majority-non-clinical population, then scored as if clinical
**Location:** Sec 2.4, 3.8, 4.

Much of the data (Salmonella, Campylobacter, large parts of E. coli) is NARMS/VetLIRN food-animal and veterinary surveillance, yet human systemic CLSI/EUCAST breakpoints are applied throughout and pooled bAcc/VME/ME are reported as if clinically interpretable. The paper notes ECOFFs would be appropriate (Kahlmeter & Turnidge) but only in a limitations sentence. Tellingly, the human-source subgroup performs *worse* (bAcc 0.853 vs 0.930 for animal/food/env), i.e. the headline accuracy is buoyed by easy wild-type food-animal distributions scored against human breakpoints.

**Why it matters.** VME/ME "acceptance limits" (Humphries 2018) are clinical constructs; applying them to food-animal isolates against human breakpoints is a category error, and the pooled error profiles in Fig 7B/Table 2 are not clinically meaningful for the majority population.

**Fix.** Either stratify all categorical metrics by human vs non-human and lead with the human subset for clinical claims, or add ECOFF-based interpretation for surveillance isolates. The data are present (host, isolation_source). No new test access.

### R33-10 (MODERATE) — Confirmatory framing is undermined by pervasive test-informed construction
**Location:** Sec 2.11, 3.7; abstract/conclusion.

The paper is admirably explicit that both test sets were evaluated before the corrections (2,730 logged accesses; corrected analysis alone 1,287), that the hierarchical features and the corrected rule were designed after seeing test errors, that the title analyses were added after the registered hypotheses failed, and that the A1 fresh-task confirmation failed in both its untouched and corrected forms. That candour is to the authors' credit — but the abstract and conclusion still present point estimates and CIs (e.g. the −0.056 independent-isolate result, the +0.143 straddling gain) with confirmatory phrasing.

**Why it matters.** With this much test reuse and post-hoc selection, the reported CIs are optimistic and the "corrected re-analysis" is not an out-of-sample confirmation. Readers skimming the abstract will over-read the numbers.

**Fix.** Mark every test-informed/post-hoc estimate as such in the abstract and conclusion (not only in Methods), and demote CIs on those to descriptive. This is largely editorial.

---

## MINOR issues

### R33-8 (MINOR) — Combination-agent parsing: verified mostly correct
`parse_mic` reduces `a/b` to the first component. I checked trimethoprim-sulfamethoxazole specifically (an analysed task): across Sensititre/Vitek/MicroScan the first component is consistently the trimethoprim value (ratios 1:19 to 1:19.8), so the scale is **not** mixed and parsing is correct. Residual concern is only that the 1:19 convention is undocumented in Methods and a handful of off-ratio deposits are unflagged. Lowered to MINOR after verification; no action required beyond a Methods sentence.

### R33-11 (MINOR) — No per-task resistant/susceptible/censored count table in the main text
Reviewer pattern A4/A2. Several analysed tasks have very small minority classes (E. coli chloramphenicol 0.09, amikacin 0.064, pip-tazo 0.057) and exact-only training sets with <5 NS records (3 tasks). A main-text per-task count table is needed for the reader to judge which per-task CIs and EA values are interpretable.

### R33-12 (MINOR) — Near-duplicate isolates retained
1,107 near-duplicate isolates (identical genotype+submitter+date, audit item 4) are kept because they stay within one split. They inflate effective n within a submitter and are not down-weighted in task-level or EA metrics; consider collapsing or weighting.

---

## Check against the real-reviewer-pattern catalogue
- **B1 lineage/population leakage, C1 held-out-lab/temporal validation** — the paper engages seriously (SNP-cluster sensitivity, independent subset) but the execution is undercut by R33-2/3/4: the "independent" and "external" sets are thin and single-lab, and the temporal set is not temporal. Partially addressed, over-claimed.
- **A1 censoring/breakpoint handling** — strong and central, but R33-1 shows a labelling bug and R33-7 an unmodelled panel shift.
- **A2 class imbalance / minority recall** — VME/ME reported (good), but R33-11 (no count table) and R33-9 (wrong breakpoint reference for majority population) weaken it.
- **A3 AST-method/lab heterogeneity** — acknowledged but not modelled; R33-5 (DB version) and platform mix (control `c11`) show split-correlated heterogeneity.
- **E2/E3 surveillance sampling & temporal drift** — R33-4 shows the temporal claim is unsupported.
- **D1/D2 rule and null baselines** — excellently handled (constant predictor, AMRFinderPlus rule); this is a genuine strength.

## What is solid and should be kept
The censoring/breakpoint audit (Fig 2), the constant-predictor floor on exact-MIC prediction, the controlled re-censoring experiment on training data, the determinant-shift simulation with misspecification checks, and the general humility of the conclusions are good and above the norm for the field. The negative/null results are credible and worth publishing.

---

## Scores (1–10)
- **Novelty:** 5 — the censoring-treatment question and the size/lab decomposition are a modest but real contribution; the modelling is standard (XGBoost AFT) and the strongest claims are negative.
- **Rigour:** 5 — thorough and self-correcting, but the generalisation claims rest on confounded splits (R33-2/3/4/5) and a labelling bug (R33-1).
- **Statistics:** 5 — species-cluster bootstrap and registered families are appropriate, but CIs on test-informed/thin subsets are over-interpreted (R33-2, R33-10).
- **Reproducibility:** 8 — frozen data with checksums, pinned versions, per-seed results, test-access log; strong. (Would be 9 with the DB-version and labelling fixes.)
- **Clarity:** 5 — dense and heavily caveated; the amendment/deviation bookkeeping is hard to follow and the key limitations are buried relative to the headline numbers.
- **Journal fit:** 7 — appropriate for the section; the descriptive audit and cautionary message suit Frontiers in Microbiology.

## Recommendation: **MAJOR REVISION**
The descriptive core is publishable, but the generalisation and causal claims require: fixing the binary-truth labelling (R33-1), re-grounding the independent-subset and held-out-lab claims on adequately powered, genuinely multi-lab data with per-species reporting (R33-2/3), re-building or renaming the temporal set (R33-4), controlling AMRFinderPlus DB version across splits (R33-5), and correcting the discard-mechanism and breakpoint-population framing (R33-6/9). None requires new locked/external test evaluation beyond re-scoring stored predictions, so the revisions are feasible without breaking the test lock.
