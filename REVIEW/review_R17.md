# Independent review R17 — Data and generalisation

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy).

Reviewer role: DATA AND GENERALISATION (dataset validity, MIC label quality and censoring coding, breakpoint harmonisation, leakage re-audit, subgroup performance, domain shift, external validity). Default stance: reject unless proven otherwise.

## 1. Summary of the claims

The authors link NCBI BioSample antibiograms to AMRFinderPlus genotypes (417,895 isolate–drug MICs, 30,444 isolates, 8 species; 58% censored) and run a preregistered, error-corrected benchmark over 53 species–drug tasks, testing on held-out submitter groups (locked test) and on isolates submitted from 2025 (external set). Central claims:

- **RQ2a:** Discarding censored training records is severely harmful (−0.187 balanced accuracy, bAcc).
- **RQ2b (headline):** An interval-censored AFT likelihood does **not** improve susceptibility calls over collapsing censored values to exact numbers (+0.019 bAcc, Holm p = 0.19); it raises interval-aware essential agreement (EA) but lowers exact-MIC EA (−0.146), so the ranking is metric-dependent.
- **RQ4:** No learner beats a corrected AMRFinderPlus class rule on bAcc; all learners make more very-major errors.
- **A1/post hoc:** Catalogue-hierarchical features help every learner (+0.027–0.035) more than any loss, but the registered fresh-task confirmation was not significant.
- **RQ3:** A single MIC model, re-thresholded, matches but does not beat edition-specific classifiers.

The data-handling is unusually careful by the standards of this literature (versioned breakpoints, submitter-grouped splits, a leakage audit, a disclosed test-access log, honest reporting of null and negative results). It is also, after fourteen prior review rounds, a corrected re-analysis of test sets that were seen before — the authors say so. My job was to find what the previous sixteen reviewers missed. I ran new analyses on the committed training data and committed per-seed predictions (no release/test-set evaluation). I found four MAJOR issues that qualify or undercut the headline and generalisation claims, plus five MODERATE ones.

## 2. Overall assessment

The paper's modelling conclusions are probably directionally right, but three of its four load-bearing empirical claims are more fragile, more confounded, or rest on far less data than the text conveys:

1. The dramatic RQ2a number (−0.187) is **substantially a sample-size artifact**, not a measure of the information in censored labels (new size-matched control below).
2. The "multi-laboratory / held-out-submitter" framing is **overstated**: for several species the locked test is effectively one submitter, and 13% of locked-test isolates are exact genotype+antibiogram replicates of training isolates that the committed leakage audit did not catch.
3. The seven-species claim is carried by **two species**; the species-cluster CIs the authors themselves report include zero for nearly every key effect.
4. The "external" set is a **simultaneous host/geography/time/lab/catalogue shift**, not a clean generalisation test, and several of its tasks are degenerate (1–2 minority isolates).

None of these is fatal to the honest, descriptive core (the censoring/breakpoint audit, the EA-definition warning, "features > loss"). But the title-level claim and the external-validity reassurance are not adequately supported. This is a major revision at best.

## 3. Issues

### R17-1 — MAJOR — The −0.187 "discarding censored records is harmful" effect is confounded with training-set size and is inflated by roughly a third
**Location:** Abstract; §3.2; Figure 3; Table 3 (RQ2a rows).
**Evidence:** Dropping censored records removes 58% of training rows (median 77% within the 53 tasks), so the drop-censored model is trained on far fewer isolates than the full model. The paper attributes the entire penalty to the *information* in censored labels, never separating it from the *quantity* of training data. I ran a size-matched control on the committed training data (5-fold submitter-grouped inner CV, the tasks' own tuned configs, seeds 0–2): for each task I trained the AFT model on (a) all records, (b) exact records only (= drop-censored), and (c) a random subsample of all records down to the number of exact records. Means over 53 tasks: all 0.844, size-matched-random 0.784, exact-only 0.669. So of the 0.175 dev-CV drop penalty, **0.060 (≈34%) is reproduced by simply shrinking the training set at random**, independent of censoring; only 0.115 is attributable to the censored labels themselves. The confound is strongest exactly where the headline is largest: in the 26 tasks where dropping censoring depletes a whole category (<50 exact records of one class), all-vs-exact = 0.274 but all-vs-size-matched = 0.096.
**Why it matters:** The title and abstract lead with "retaining censored MICs matters"; the magnitude (−0.187/−0.19) is the single most cited number. A third of it is just "more training data helps", which is unremarkable. The genuine censoring-information effect is real but about half the advertised size.
**Fix:** Report the size-matched control as the correct RQ2a contrast (keep-all vs a random subsample of equal n), and restate the effect of *censored-label information* separately from training-set size. Soften the title/abstract accordingly.
**New experiment:** Yes (I ran a dev-CV version; authors should run the preregistered release version).

### R17-2 — MAJOR — Exact genotype+antibiogram replicates leak across the submitter split; the committed leakage audit misses them
**Location:** §2.5; data/LEAKAGE_AUDIT.md items 2 and 4; §4 limitations.
**Evidence:** The audit's near-duplicate check (item 4) requires *same submitter, genotype, and date*, so by construction it finds 0 cross-split duplicates ("submitter-level splitting keeps them together"). But NCBI surveillance programmes (NARMS) deposit the same or clonal isolates under several submitter groups (FDA-CVM, CDC, FDA-CFSAN, USDA-FSIS) that the split assigns to opposite sides. I matched isolates on species + full AMRFinderPlus genotype string + full antibiogram (identical lo/hi for ≥5 drugs): **1,032 of 7,924 locked-test isolates (13%) have an exact such twin in training**, concentrated in Salmonella FDA-CVM (565), CDC (162), E. coli FDA-CFSAN (97). 72% of locked-test isolates share an identical genotype string with some training isolate. These are effective replicates whose genotype→phenotype map the model has already seen.
**Why it matters:** This inflates locked-test performance beyond the (already disclosed) BioProject/SNP-cluster overlap, and the audit explicitly reports "0" cross-split near-duplicates, which is misleading. It is precisely the Theme-B2 leakage real reviewers flag (patterns #13, #14, #23).
**Fix:** Add a genotype+antibiogram (submitter-agnostic) deduplication diagnostic to the audit; report locked-test metrics on the twin-removed subset; correct the "groups spanning >1 split: 0" statement to note it is conditioned on same submitter. The external set (0 such twins, 1.8% BioProject overlap) remains the trustworthy test and should be promoted to primary.
**New experiment:** Yes (replicate-removed re-scoring on the locked test).

### R17-3 — MAJOR — "Held-out laboratories" is single-submitter for several species; the multi-laboratory claim does not hold per species
**Location:** Title; Abstract ("multi-laboratory"); §2.5; §3.7; Supplementary Table S5.
**Evidence:** Models are species-specific, so the relevant quantity is submitter diversity of each species' locked test. From the committed splits, the largest single submitter's share of each species' locked test is: S. aureus 100% (1 submitter, Queensland Health), P. aeruginosa 91% (CDC), A. baumannii 85% (jcvi), Campylobacter jejuni 77% (USDA-FSIS), Salmonella 67% (FDA-CVM). Only E. coli (max 41%) and Klebsiella (23%) are genuinely multi-laboratory on the test side. For 5 of 7 species the "held-out-submitter" test is dominated by one lab, so the per-task bАcc for those species measures one lab's reproducibility, not cross-laboratory transfer.
**Why it matters:** The central selling point over prior work is evaluation on unseen laboratories. For most species that evaluation is effectively single-lab, which is closer to internal validation (the paper concedes the locked test "resembles internal validation" for BioProject reasons but not that it is single-submitter per species). This is Theme C1/B3.
**Fix:** Report, per species, the number and concentration of test submitters (Table S5 should lead with this). Restrict strong cross-lab claims to E. coli and Klebsiella. Re-title away from "multi-laboratory" or qualify it.
**New experiment:** No (tabulation of committed splits).

### R17-4 — MAJOR — The seven-species benchmark is carried by two species; most key effects have species-cluster CIs spanning zero
**Location:** Abstract; §3.2–§3.5; Tables 3–6, S4.
**Evidence:** Of 53 tasks, Campylobacter (5 tasks) and Salmonella (6 tasks) sit at ceiling (per-species bАcc 0.97–0.99, Table S4) and separate no methods; S. aureus (2 tasks) and A. baumannii (5) are small. E. coli (20) and K. pneumoniae (15) provide 35 of 53 tasks and essentially all the method-separating signal (e.g. hierarchical gain K. pneumoniae 0.837→0.925). The authors' own species-cluster 95% CIs include zero for: RQ2a-primary (+0.019, [−0.002,+0.043]), every hierarchical-feature gain (e.g. AFT [−0.003,+0.047]), the AFT-vs-rule difference, and the external RQ2 contrasts. With the species as the resampling unit there are effectively ~2 informative clusters.
**Why it matters:** "Across seven species and two kinds of held-out data" overstates the evidential base. Nearly every headline comparison is formally non-significant once the authors' own conservative (correct) uncertainty is used; the paper leans on the task-level Wilcoxon, which treats correlated tasks as independent.
**Fix:** State plainly that E. coli and K. pneumoniae drive the conclusions; present species-cluster CIs as the primary inference (they already compute them) and temper claims whose CI includes zero.
**New experiment:** No.

### R17-5 — MODERATE — Task selection was not re-frozen after the A2 quality-control step; preregistered thresholds are violated
**Location:** §2.2, §2.5; data/splits/task_selection.csv.
**Evidence:** task_selection.csv encodes n_train from the v1 frozen data; the ≥500-training-record rule was applied to those counts. The A2 QC then removed 1,515 off-series records *without re-deriving task selection*. Recomputing on the frozen v2 data, at least 3 retained tasks now fall below the preregistered minimum: E. coli cefotaxime (519→436), K. pneumoniae imipenem (558→486), and others shifted by up to 84 records. These tasks remain "selected".
**Why it matters:** A preregistered inclusion rule is violated post hoc; small tasks are the ones most sensitive to the censoring comparisons. It also means the committed task_selection.csv is internally inconsistent with the data actually analysed.
**Fix:** Re-derive task selection on mic_long_v2 and either drop the sub-threshold tasks or register the deviation explicitly; report whether conclusions change.
**New experiment:** Minor re-run.

### R17-6 — MODERATE — The "external" set confounds host, geography, time, laboratory and catalogue version simultaneously, and several external tasks are degenerate
**Location:** §2.5; §3.2–§3.5; §4; Table 3 external rows.
**Evidence:** The external set is defined only by submission date ≥ 2025. Compared with training it flips on nearly every covariate: human-host share 28% (train) / 11% (locked) → **83% (external)**; USA share 86% → **23%**; AMRFinderPlus DB versions differ; and most isolates were *collected* before 2025 (median collection year 2021), so it is not a temporal-drift test either. Per-task external sizes are often tiny: 10 of 50 tasks have n < 50, 8 have a minority class < 10, and all Salmonella external tasks have n = 37 with 1–2 minority isolates. The paper repeatedly uses "the external set led to the same conclusions" as reassurance.
**Why it matters:** "Same conclusion on the more independent external set" is the main generalisation argument, but the set confounds five things at once and is dominated by the harder human subgroup (R17-12), while several of its tasks cannot support any inference. This is Theme E1/E2/E3 and C3.
**Fix:** Decompose the external shift (stratify by host and by country); drop or flag tasks with minority < 10; stop presenting single-covariate "temporal" language for a five-way shift (the Discussion partly does this — bring it into Results and the abstract).
**New experiment:** Stratified re-scoring on committed external predictions.

### R17-7 — MODERATE — Combination-agent MIC labels mix inhibitor conventions; CLSI/EUCAST panels are pooled under one CLSI breakpoint
**Location:** §2.2 (reporting component); §2.4; interpret.parse_mic.
**Evidence:** parse_mic reduces "a/b" to the first component, which is correct for the reporting drug, but CLSI (2:1 dilution series) and EUCAST (fixed inhibitor, e.g. clavulanate 2 mg/L, tazobactam 4 mg/L) encode the combination differently, and the task truth is a single CLSI 2026 call applied to both panels. For E. coli amoxicillin–clavulanic acid the non-susceptible rate in the committed data is 17% among CLSI-tested isolates versus 77% among EUCAST-tested isolates; for K. pneumoniae amox-clav, training NS is 85% (CLSI) vs 10% (EUCAST) — the testing standard, not biology, drives the label. Combination agents are among the tasks where the censoring comparators diverge most.
**Why it matters:** For β-lactam/inhibitor tasks the label is partly a function of which lab convention produced the MIC, adding structured (submitter-correlated) label noise that no model can resolve and that interacts with the submitter split. Theme A1/A3.
**Fix:** Either stratify combination-agent tasks by testing standard, model the standard as a covariate for label-definition (not for prediction), or exclude mixed-convention combination tasks from the primary analysis and show robustness.
**New experiment:** Standard-stratified label audit (committed data).

### R17-8 — MODERATE — "Collapse is as good as the interval likelihood" depends on an arbitrary censored-value substitution
**Location:** §2.7; §3.2; models.RegExact / experiment.exactify ("≤x→x, >x→2x").
**Evidence:** The collapse comparator codes ≤x as x and >x as 2x. This is one of several defensible choices. On the committed training data (dev CV, tuned configs) I compared the published collapse (≤x→x) with an equally reasonable one (≤x→x/2, i.e. one dilution below the limit): mean bАcc shifts by +0.008 and exact-MIC EA by −0.064 (0.748→0.684), and the AFT-vs-collapse bАcc gap moves from +0.015 to +0.007. The headline "no difference between AFT and collapse" and the EA-exact contrast are both sensitive to a coding choice that is neither preregistered as principled nor varied.
**Why it matters:** The comparator the paper declares "as good as intervals" is a moving target; the EA-exact penalty attributed to the interval model partly reflects where the arbitrary collapse point sits, not a property of the AFT.
**Fix:** Report sensitivity to the collapse convention (at least ≤x→x and ≤x→x/2, >x→2x and >x→x); frame conclusions on the envelope rather than one substitution.
**New experiment:** Yes (I ran a dev-CV version).

### R17-9 — MODERATE — Where the interval model "wins" on categorical accuracy, the win comes from a few high-indeterminacy tasks, not a general effect
**Location:** §3.2; Figure 3A; Table 3.
**Evidence:** The locked-test AFT-vs-regression bАcc difference (+0.019) correlates with the share of truth-indeterminate records (Spearman ρ = 0.48, p < 0.001) and is carried by ~5 tasks (E. coli levofloxacin +0.34, amikacin, ciprofloxacin — all with 10–67% indeterminate records). Removing the top 5 tasks: mean +0.002, Wilcoxon p = 0.55. Restricting to tasks with <5% indeterminacy, mean +0.007. This actually *supports* the paper's null conclusion for RQ2b, but shows the small positive point estimate is a handful of panel-boundary tasks where collapsing creates indeterminate labels, i.e. a metric/boundary artifact rather than better MIC modelling.
**Why it matters:** The authors should not lean on the +0.019/+0.030 interval-aware gains as any evidence for the interval likelihood; they are concentrated and boundary-driven. Strengthens their own "metric artifact" reading of EA (§3.3) and should be stated for bАcc too.
**Fix:** Show the indeterminacy stratification; state that the residual categorical gain is boundary/indeterminacy-driven, not general.
**New experiment:** No (committed task-level results).

### R17-10 — MINOR — AMRFinderPlus genotyping post-dates the phenotypes and is partly trained on them (circularity), beyond what §2.11/audit item 8 convey
**Location:** §2.1; §4; LEAKAGE_AUDIT item 7–8.
**Evidence:** All isolates (including pre-2020 training isolates) were genotyped with AMRFinderPlus DB 2025-12 to 2026-10, a curated catalogue informed by published genotype–phenotype studies that include surveillance isolates of these very species. The features therefore encode phenotype-informed curation. Disclosed as affecting all methods equally, which is fair, but it caps the interpretability of "the rule matches the learners" since both inherit the same hindsight catalogue.
**Why it matters:** Limits external/temporal validity claims; a prospectively genotyped isolate with a novel determinant would be handled worse than the retrospective numbers suggest.
**Fix:** Note explicitly that the comparison is retrospective with a hindsight catalogue and that prospective performance is an upper-bounded estimate.
**New experiment:** No.

### R17-11 — MINOR — Indeterminate-record exclusion leaves some tasks with little usable categorical signal
**Location:** §2.4; §2.5.
**Evidence:** Records whose censored interval straddles the breakpoint are excluded from categorical metrics. In training this reaches 56% (E. coli amikacin), 67% (E. coli levofloxacin), 26% (E. coli ciprofloxacin). Such tasks contribute a categorical label to only a minority of isolates, so their task-level bАcc is estimated on a small, non-random (panel-determined) subset.
**Why it matters:** These high-exclusion tasks are also the ones driving R17-1 and R17-9, so the most influential tasks have the least reliable categorical ground truth.
**Fix:** Report the determinable-fraction per task and down-weight or flag tasks where it is low.
**New experiment:** No.

### R17-12 — MINOR — Clinical generalisation is likely worse than headline because the human subgroup is both harder and dominant in the only clean test
**Location:** §3.7; §4.
**Evidence:** Accuracy is lower on human-source isolates (AFT median bАcc 0.853 vs 0.930 on animal/food/environmental). The locked test is only 11% human (so its headline is dominated by the easier animal/food isolates), while the external set is 83% human. The clinically relevant number is therefore closer to the human-subgroup/external figure, which is lower and noisier.
**Why it matters:** Theme H2 (overstated clinical applicability). A reader applying this to clinical E. coli should expect the human-subgroup performance, not the pooled headline.
**Fix:** Foreground the human-subgroup metrics for clinical claims; state the pooled locked-test numbers are animal/food-weighted.
**New experiment:** No (committed subgroup results).

## 4. Check against real_reviewer_patterns.md

- A1 (censoring/breakpoint handling): well addressed — versioned breakpoints, explicit interval coding, re-interpretation audit. Residual issue is combination-agent conventions (R17-7).
- A2/A4 (class imbalance, per-class counts): VME/ME reported; but minority counts expose degenerate external/fresh tasks (R17-6) that are not flagged.
- B1/B2/B3 (lineage/leakage/site): partly addressed (SNP-cluster sensitivity, BioProject disclosure) but replicate leakage missed (R17-2) and site/host confound unquantified (R17-6, R17-12).
- C1 (external validation): present but confounded (R17-6); C3 uncertainty — the honest species-cluster CIs undercut the claims (R17-4).
- D1/D3 (rule baseline, prior methods): excellent — the corrected rule is the strongest baseline and the paper reports it beating the learners.
- E1/E2/E3 (representativeness, sampling/temporal): acknowledged in Discussion but not quantified in Results (R17-6).
- G1/G2/G3 (reproducibility): strong — frozen data with checksums (v2 SHA verified), pinned versions, access log, released per-seed results.

Issue count is well above the floor (4 MAJOR + 5 MODERATE), so no justification for fewer is needed.

## 5. Scores (1–10)

- Novelty: 5 — the negative/qualifying result (keep records; intervals don't help categorical calls; features > loss; rule wins) is a useful corrective, but each component is incremental and the framing oversells the evidence base.
- Rigour: 5 — careful machinery and honest reporting, undermined by the size-size confound (R17-1), replicate leakage (R17-2), single-submitter tests (R17-3) and post-QC selection drift (R17-5).
- Statistics: 5 — correct species-cluster bootstrap is computed but not used as the primary inference; most headline effects are non-significant under it (R17-4).
- Reproducibility: 8 — frozen, checksummed data, pinned environment, access log, per-seed outputs; among the best in this literature.
- Clarity: 7 — dense but well organised; limitations are unusually candid, though several quantified confounds belong in Results not only Discussion.
- Journal fit: 7 — appropriate for Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy).

## 6. Recommendation

**Major revision.** The descriptive audit and the "report both EA definitions / features beat loss" messages are sound and worth publishing, but the title-level RQ2a magnitude is confounded with sample size (R17-1), the multi-laboratory/external-validity framing is not supported by the split composition (R17-2, R17-3, R17-6), and the seven-species evidence is really two species (R17-4). These require re-analysis (size-matched RQ2a, replicate-removed locked test, re-frozen task selection, stratified external) and substantial retitling/tempering before the central claim can stand.
