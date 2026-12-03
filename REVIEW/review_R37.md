# Review R37 — Integrity and leakage auditor

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"
**Round:** R37 (independent peer review, integrity/leakage focus)
**Recommendation: Major revision**

## Summary

This is a pre-registered, multi-laboratory benchmark of how censored MICs should enter
genome-to-MIC prediction, built on pooled NCBI genome-antibiogram data (30,444 isolates,
417,895 isolate-drug MICs) with held-out-submitter and later-submission evaluation and
re-interpretation under several CLSI/EUCAST breakpoint editions. I audited it for the
things previous (too-lenient) reviewers are most likely to have waved through: the
test-access log versus Methods, pre-registration deviations/amendments versus git history,
seeds, the similarity report, reference verification, data licences, mandatory back matter,
and selective reporting.

**Integrity verdict: no fatal integrity breach found, and I looked hard.** On the contrary,
the study is unusually candid. Every choice a sceptic would attack is disclosed in the text:
both test sets were evaluated before the error corrections (so this is explicitly a
"corrected re-analysis", not an untouched confirmation); the central analyses were added
after the registered hypotheses had failed; the AMRFinderPlus rule and the hierarchical
features are flagged as test-informed; the authorship is an autonomous AI agent (disclosed
in the Generative AI statement, with human authors named). I verified the hard facts behind
these disclosures:

- **Amendments precede their results (git timestamps).** Each amendment registration commit
  predates the first commit carrying that amendment's result files:
  A1 reg `72fb288e1` 2026-11-30 09:25:02 < access 09:25:34; A2 reg `24f91a62b` 12-01 16:17:56
  < release access 16:18:47; A3 reg `2559ffafd` 12-02 07:48:21 < results `bc50bd238` 07:54:29;
  A4 reg `309acd1a0` 12-03 05:41:20 < results `f5c3ff672` 05:43:47; A5 reg `7f67ed919`
  06:14:59 < results `38ace4965` 06:16:12; A6 reg `13e2dd393` 06:38:36 < results
  `cc20c175b` 06:39:54. No backdating detected.
- **Test-access log is complete and matches Methods.** `results/test_access_log.csv` has 2,730
  data rows; the per-reason breakdown reproduces the counts in Section 2.11 exactly
  (657+170/483 v1, 260 A1 confirmation, 212 A1 secondary, 212 learning curve, 1,287 A2,
  44 A3 edition tuning, 3 A3 re-score, 2 A4 re-score, 53 A4 multiclass). Every release unit
  under `results/runs`, `results/runs_v2`, `results/runs_a4` (2,525 units) maps to a logged
  task-method access; I found **no** unlogged release evaluation. The only duplicate rows are
  the 4 v1 worker-restart repeats (disclosed D1) and the interrupted re-score reruns (D11/D13).
- **References verify.** 38/41 DOIs resolved live at api.crossref.org with matching
  author/year/title/venue; the 3 that failed were transient 429s or a DataCite DOI not on
  Crossref (all resolve at doi.org, including the Shuaibu Zenodo record via 302). No fabricated
  or mismatched citation found.
- **Similarity report is clean:** 1 flagged 8-gram, a boilerplate CLSI/EUCAST clause.
- **Numbers trace to files.** `scripts/check_numbers.py` passes (0 non-structural numbers
  outside placeholders); I independently reproduced the headline discard effect
  (+0.187 bAcc, species-cluster CI ~0.111-0.244), RQ2b (+0.019, CI -0.002 to +0.043),
  exact-EA reversal (-0.146), and AFT-minus-rule (-0.015) from `results/task_level_v2.csv`.

Because the questionable methodological choices are disclosed, git-ordered and
reproducible, they are **disclosed limitations, not integrity violations**. They are,
however, serious enough to cap the paper's claims, which is why this is a major revision
rather than an accept. The dominant problems are: (i) the registered confirmatory
hypotheses were null and the positive story is post-hoc/training-only; (ii) the headline
comparators are test-informed; (iii) the back matter is incomplete and self-admittedly
unverified by any human.

## Issues

### R37-1 (MAJOR) — Registered hypotheses are null; the headline is post-hoc
- **Location:** Abstract; 2.11; 3.2-3.4; 3.6; Conclusion.
- **Evidence (verified):** `results/V2_DECISION.md` and `statistics_v2.json`: RQ2b on bAcc
  (+0.019, CI includes 0, Holm p 0.19) and RQ3 are not supported; RQ2b was "formally met"
  only via interval-aware EA, which the authors themselves decline to read as support. The
  title/abstract contributions (controlled re-censoring, size-matched decomposition,
  determinant-shift bias) are all from amendments A3-A6, registered *after* the registered
  hypotheses had failed and run on **training data only** (Section 2.11, explicitly).
- **Why it matters:** A reader skimming the title would think a censored likelihood was
  shown to matter; the registered test of that on the test sets was null. The paper is a
  negative registered result wrapped in exploratory training-set analyses.
- **Fix:** Keep the frank disclosure, but make the Abstract state up front that the
  pre-registered primary comparisons (bAcc, editions) were null and that the mechanistic
  conclusions are exploratory/training-only. Do not let the title imply a confirmed effect.
- **New experiment needed:** No.

### R37-2 (MAJOR) — Test-informed comparators undercut the headline comparisons
- **Location:** 2.6; 2.7; 2.11; 3.5; 3.7.
- **Evidence (verified):** Section 2.11 states the corrected AMRFinderPlus rule coding and
  the hierarchical features were chosen after the first run's **locked-test** predictions
  were seen, and that both test sets were evaluated before the A2 corrections. The headline
  "no learner beat the corrected rule" (3.5) and the feature-gain claims (3.7) therefore use
  comparators tuned with knowledge of the test data.
- **Why it matters:** This is exactly the leakage class reviewers flag (patterns B2/D1/F3).
  It is disclosed, but the comparison is not an honest held-out test of the rule.
- **Fix:** Foreground this caveat wherever the rule/feature results are stated; where
  possible re-evaluate the test-informed rule only on the fresh 16-task set or the
  independent subset, and present the rule comparison as descriptive, not confirmatory.
- **New experiment needed:** No (re-scoring of stored predictions on untouched subsets suffices).

### R37-3 (MAJOR) — Incomplete, unverified mandatory back matter
- **Location:** Back matter (Data Availability, Author Contributions, Funding, Generative AI).
- **Evidence (verified):** `REVIEW/kit/manuscript.md` lines 142-163 still contain
  `[REPOSITORY URL]`, `[Zenodo DOI]`, the `[CRediT roles...]` placeholder, the `[Funding...]`
  placeholder, `[AUTHORS: insert exact model name and version]`, and the sentence "Until this
  sentence is completed by the authors, no human verification has taken place."
- **Why it matters:** Frontiers requires a complete, author-attested Data Availability
  statement, CRediT contributions, funding, and (for AI-assisted work) a specific GenAI
  disclosure plus human accountability. As submitted, the data location is unspecified and
  no human has verified the data, code, numbers, figures or citations.
- **Fix:** Complete all back-matter fields; deposit code/data at a resolvable URL/DOI and
  cite it; have a named human author complete the verification attestation.
- **New experiment needed:** No.

### R37-4 (MODERATE) — Central mechanism rests on a species-level non-significant synthetic result
- **Location:** Abstract; 3.3; A5; Figure 3A; Table 4.
- **Evidence (verified):** `results/a4/statistics_a4.json` S2 straddling gain +0.143
  (task-level CI 0.065-0.243) but **species** sign-flip p 0.0625 and species-level t-CI
  -0.009 to +0.321 (includes zero); `results/a5/statistics_a5.json`: A5-H1 not testable,
  A5-H3 rho 0.25 (CI -0.16 to 0.72) not supported on real editions.
- **Why it matters:** The "straddling-breakpoint" explanation is load-bearing for the whole
  reconciliation narrative yet is not replicated across species or on real data.
- **Fix:** State the species-level non-significance wherever +0.143 appears; describe the
  mechanism as hypothesised-from-synthetic-data, not demonstrated.
- **New experiment needed:** No.

### R37-5 (MODERATE) — No per-task per-class sample-size table
- **Location:** Tables S2/S4; 2.5; Data.
- **Evidence (verified):** TableS2 gives per-task bAcc and n_test only; TableS4 is per-species;
  `results/task_level_v2.csv` contains n_R/n_S/n_I per task but these are not published.
- **Why it matters:** Reviewer-standard requirement (patterns A2/A4); minority-class counts
  determine how much any per-task bAcc can be trusted.
- **Fix:** Add per-task resistant/susceptible/censored counts (both test sets) to the SI.
- **New experiment needed:** No.

### R37-6 (MODERATE) — Unverifiable non-peer-reviewed foil citation
- **Location:** Introduction; Discussion; References (Shuaibu, 2026; Zenodo 10.5281/zenodo.23279195).
- **Evidence (verified):** DOI resolves only via doi.org 302 to Zenodo; DataCite/Zenodo
  metadata APIs were unreachable through the session proxy, so content, authorship and
  independence could not be confirmed. The paper uses this deposit both to claim novelty and
  as the position it "reconciles/narrows". Its title mirrors the paper's own thesis.
- **Why it matters:** Novelty and the central framing lean on a source that cannot be checked
  and whose independence from the authors is not established.
- **Fix:** Confirm the deposit's authorship/independence in text; if it is the authors' own
  prior deposit, say so and reframe the novelty claim; otherwise cite a stable, checkable
  version.
- **New experiment needed:** No.

### R37-7 (MODERATE) — Selective reporting of the A5 exploratory relaxation
- **Location:** 3.3; A5; `results/a5/statistics_a5.json`.
- **Evidence (verified):** The D14 exploratory block records H3 Spearman rho 0.33 (95% CI
  0.07-0.75), coded "supported (rho>0)", and H2 "inconclusive" (CI to +0.025). The manuscript
  reports only the +0.087 straddling gain and the *registered* rho 0.25, omitting the
  exploratory correlation. The omission happens to cut against over-claiming, so reader harm
  is low, but reporting should be symmetric.
- **Fix:** Report the exploratory H2/H3 outcomes alongside the +0.087, or state explicitly
  that exploratory results are not interpreted.
- **New experiment needed:** No.

### R37-8 (MINOR) — Tool/catalogue versions missing from Methods
- **Location:** 2.1; 2.13. Versions exist in `data/DATASETS.md` (AMRFinderPlus 4.2.5/4.2.7,
  PD DB 2025-12-03.1 to 2026-08-07.1, catalogue 2026-10-29.1) but not in-text.
- **Fix:** Add them to Methods (pattern G2). **New experiment:** No.

### R37-9 (MINOR) — "External/temporal" set is mostly new labs, not temporal drift
- **Location:** 2.5; Discussion (disclosed). **Fix:** Rename/soften consistently to
  reflect that it mixes new submitters/countries/versions. **New experiment:** No.

### R37-10 (MINOR) — Readability: amendment/deviation/experiment-code overload
- **Location:** 2.11; 2.12; 3. **Fix:** Add one timeline table (version -> what changed ->
  what was re-evaluated) and a glossary for E/S/T/D codes (pattern H4). **New experiment:** No.

## Count of issues
MAJOR 3, MODERATE 4, MINOR 3 (MAJOR+MODERATE = 7, above the 5-issue floor). No FATAL: the
integrity audit (git ordering of amendments, completeness of the test-access log,
reference verification, similarity, number traceability) found the suspicious-looking
choices to be disclosed, ordered correctly in history, and reproducible.

## Scores (1-10)
- Novelty: 6
- Rigour: 7
- Statistics: 7
- Reproducibility: 7
- Clarity: 5
- Journal fit: 7

## Recommendation
**Major revision.** The computational work is careful, pre-registered, reproducible and
exceptionally well disclosed, and the integrity audit is clean. But the registered primary
hypotheses were null, the headline conclusions are post-hoc and training-only, the key
comparators are test-informed, and the mandatory back matter is incomplete and
self-admittedly unverified by any human. These must be fixed and the claims (and title)
brought into line with the evidence before the paper can be accepted.
