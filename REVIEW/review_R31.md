# Review R31 — Novelty and prior art

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"
**Venue:** Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy)
**Reviewer focus:** novelty / prior art. I ran a fresh literature search (web search + Crossref DOI verification) to find work that already does what this paper does — censored/interval MIC modelling, genome-to-MIC prediction, effects of discarding or collapsing censored MICs, determinant-effect estimation with censored MICs, and breakpoint-edition re-interpretation — and checked each novelty claim in the Introduction contribution paragraph and the Discussion one by one.

## Summary judgement

There is **no single paper that makes this one redundant.** The combination it delivers — all linkable NCBI antibiograms across seven species, the information in censored labels separated from sample size and from laboratory, a known-truth check on determinant-shift bias, and a breakpoint-edition natural experiment — is not published elsewhere as a package. The manuscript is also unusually honest: the title and abstract are heavily hedged, most direct competitors are cited (Shuaibu 2026, Lipworth 2025, Toussaint 2026, Batisti Biffignandi 2024, Aselstyne 2026, Sallam 2025, Hammel 2003), and several headline results are framed as negative or inconclusive.

However, the **individual** contributions are more incremental than the contribution paragraph implies, and the prior-art positioning has concrete gaps. The two that matter most: (1) a **published, peer-reviewed genome-to-MIC model that already uses a censor-aware (interval) loss** is not cited, directly weakening the Introduction's novelty framing; and (2) the central inference result (collapsing censored MICs biases determinant effects, interval/Tobit does not) is a **rediscovery of the classical detection-limit literature** that is not cited. Neither sinks the paper, but both require the authors to re-position the work and tone down specific claims. Nothing here requires a new experiment.

I was asked not to invent problems to hit a quota. I found 1 MAJOR and 4 MODERATE novelty/prior-art issues plus 1 MINOR. I do not claim a FATAL redundancy because, after a genuine search, I could not find one paper (or a tight pair) that reproduces the integrated contribution; see "Papers that could have made this redundant" below for the ones I checked and why each falls short.

## Claim-by-claim check of novelty statements

**Introduction, line 14 — "Predictive genome-to-MIC models have mostly treated MICs as numbers or classes without a censored likelihood (Nguyen 2018, 2019; Gerada 2026)."**
Partly out of date. The hedge "mostly" is doing real work. Two genome-to-MIC works use a censor-aware objective: Shuaibu 2026 (cited, non-peer-reviewed Zenodo deposit) and **Kulkarni, Green, Mann, Farhat et al. 2026, Nature Communications (10.1038/s41467-026-72225-x)** — a CNN that predicts *M. tuberculosis* MICs with a loss computed only outside the recorded concentration interval (i.e. an interval/censored-aware loss) and that argues MIC models beat binary models for treatment outcome. The latter is peer-reviewed and is **not cited**. See R31-1.

**Introduction contribution paragraph (line 18):**
- *"a censoring and breakpoint audit of public genome–MIC data"* — the censoring half (58% censored, panel-limit heterogeneity) is a clean, novel descriptive contribution at this scale. The breakpoint half overlaps Aselstyne 2026 (relabelling under current CLSI; "up to 19% label swap, 56% data enlargement") and Sallam 2025 (breakpoint drift). The manuscript's 2.8% deposited-vs-reinterpreted disagreement is far lower than Aselstyne's 19% and the gap is not reconciled. See R31-3.
- *"a controlled re-censoring experiment that identifies when the censored likelihood changes susceptibility calls and what it costs in exact-MIC accuracy"* — this **is** genuinely novel. I found nothing that isolates the "straddling-the-breakpoint" condition under which the interval likelihood changes categorical calls, nor the exact-EA cost of the likelihood. Closest is Shuaibu 2026, which scores by held-out interval log-likelihood (the manuscript correctly notes this rewards the interval model by construction). Defensible as novel.
- *"size- and laboratory-matched controls that separate the information in censored labels from their number and from the laboratories that report them"* — novel and the strongest methodological contribution. No prior work decomposes the discard penalty this way.
- *"an analysis, checked against a simulation with known effects, of how censoring treatments bias estimated determinant MIC shifts"* — the method is Lipworth 2025 (interval regression of ARG→MIC effects). The known-truth bias quantification is the novel element, but by the authors' own words the simulation "favours the interval model by construction" and the advantage "was not shown" on re-censored real MICs. The *direction* of the bias is textbook (Lubin 2004). See R31-2 and R31-5.
- *"a corrected multi-laboratory comparison of censoring treatments, learners, features, a constant predictor, operating points and breakpoint editions, with leakage sensitivity analyses"* — integrative; overlaps Hu 2024, Yu 2025, Elseifi 2026, Aselstyne 2026 (all cited). Rigor is high; novelty is limited. See R31-6.

**Discussion, line 126 — "Our contribution is not the model but the size of the error when it is not used on heterogeneous public data, measured across laboratories and species and checked against a known truth."**
This is the right, narrow framing and I endorse it. But it should cite the classical substitution-bias result (Lubin 2004) and the ML-label analogue (Svensson 2025) as the source of the *phenomenon*, so the paper claims only the *magnitude on heterogeneous public data*. See R31-2.

**Discussion, line 124 — reconciliation with Shuaibu 2026.** Fair and well done. The "straddling" narrowing is a real advance over Shuaibu's log-likelihood-only scoring.

**RQ3 (Section 3.6) — one MIC model vs edition-specific classifiers.** The underlying argument (MIC prediction is robust to breakpoint revision; binary labels go stale) is already standard and is stated explicitly by Toussaint 2026 and argued by Gerada 2026 and Batisti Biffignandi 2024. The negative finding is useful but is framed as a first test. See R31-4.

## Citations I relied on (all verified against Crossref / publisher records on 2026-12-03)

- Kulkarni, Green, Mann, Malatesta, Farhat et al. (2026) *Nat Commun* 17, 10.1038/s41467-026-72225-x — genome-to-MIC CNN, interval-style loss, MIC>binary for outcome. **Verified real; not cited by manuscript.**
- Lubin, Colt, Camann, Davis, Cerhan et al. (2004) *Environ Health Perspect* 112, 10.1289/ehp.7199 — half-limit substitution biased >5–10% censored; Tobit unbiased for regression parameters. **Verified; not cited.**
- Svensson et al. (2025) *AI in the Life Sciences*, arXiv 2409.04313 — censored (Tobit) losses needed for regression labels; discarding hurts. **Verified; not cited.**
- Grazian (2023) *Stat Methods Med Res* 32, 10.1177/09622802231211010 — censored Gaussian mixture for MIC + TB resistance mutations. **Verified; not cited.**
- Toussaint, Hellewell, Mäklin, Horsfield, Lees (2026) 10.64898/2026.09.24.754083 — Bayesian ordered-logistic GWAS treating MICs as censored ordered intervals; improves categorical MIC prediction; threshold-dependent effects. **Verified; cited correctly (Discussion).**
- Aselstyne, Karthik, El Azami, Pogorelcnik, Fournier, Chandar (2026) 10.64898/2026.06.28.734076 — NCBI AST, relabel under current CLSI → up to 19% label swap, 56% data enlargement. **Verified; cited, but numeric contrast with Section 3.1 missing.**
- Lipworth et al. (2025) *Lancet Microbe* 6, 101183, 10.1016/j.lanmic.2025.101183 — interval regression of ARG→MIC in one-hospital *E. coli*. **Verified; cited.**
- Gerada et al. (2026) *npj AMR* 4, 51, 10.1038/s44259-026-00217-4 — genome-to-MIC, 762 *E. coli*, 71.6% within one dilution. **Verified; cited.**
- Hammel et al. (2003) *Clin Pharmacol Ther* 73, 10.1016/s0009-9236(03)90441-3 — censored vs standard MIC regression. **Verified; cited.**
- Yu, Wheeler, Barquist (2025) *PLoS Biol* 23, e3003539; Elseifi et al. (2026) *mSphere* 11, e00647-26; Holt et al. (2026) *npj AMR* 10.1038/s44259-026-00278-5 — **all verified; cited correctly.**
- FerrumSL/breakpoint-drift (Zenodo 10.5281/zenodo.23770271; cites Sallam 2025) — R tool re-reading MICs under CLSI/EUCAST editions with an interval-censored MIC-shift model. Public tool, relevant to Section 3.1 / A5; not cited.

Shuaibu (2026) Zenodo 10.5281/zenodo.23279195: I confirmed the deposit exists with the title the references give ("Censored MIC values require a censored likelihood…"); DataCite metadata was not reachable from this session (api.datacite.org and zenodo.org are outside the session's allowed network), so I verified existence and title via web search but could not independently re-read its full methods. The manuscript's characterisation of it is consistent with the public description.

*Network note:* zenodo.org, api.datacite.org, www.medrxiv.org and sage.cs.umass.edu could not be fetched from this session (outside allowed network domains), so for those sources I relied on web-search summaries and Crossref rather than full text.

## Issues

### R31-1 — MAJOR — Missing published genome-to-MIC model with a censor-aware loss
**Location:** Introduction para 3 (line 14); Discussion (lines 124, 126); RQ4 (Section 3.5).
**Evidence:** Kulkarni, Green, Mann, Farhat et al. 2026 (*Nat Commun*, 10.1038/s41467-026-72225-x; verified) train genome-to-MIC CNNs for *M. tuberculosis* with a loss that penalises predictions only outside the recorded concentration interval — an interval/censored-aware objective — and report that MIC models outperform binary models for predicting treatment outcome. The Introduction states genome-to-MIC models "have mostly treated MICs as numbers or classes without a censored likelihood," citing only Nguyen 2018/2019 and Gerada 2026, and the only censor-aware genome-to-MIC comparator acknowledged is the non-peer-reviewed Shuaibu 2026.
**Why it matters:** The strongest novelty hook (an interval likelihood for genome-to-MIC that the field has not used) is weakened by a peer-reviewed counterexample. For a reviewer judging prior art, omitting the most directly comparable published work is a material gap, and it also bears on the RQ4 MIC-vs-binary discussion.
**Fix:** Cite Kulkarni et al. 2026; state precisely how this manuscript differs (across-lab public NCBI data vs standardised TB plates; isolation of *when* the likelihood changes categories; the exact-EA cost; the determinant-effect bias). Soften "mostly" to name the exceptions.
**New experiment needed:** No.

### R31-2 — MODERATE — Collapse/substitution bias of determinant effects is a rediscovery of the detection-limit literature
**Location:** Section 3.4 (lines 92–94); Introduction (line 14); Discussion (line 126).
**Evidence:** The finding that collapsing/substituting censored MICs understates determinant shifts (~2 dilutions where carriers are mostly right-censored) while the interval/Tobit model is unbiased under its assumptions is the classical detection-limit result. Lubin et al. 2004 (*EHP*, 10.1289/ehp.7199; verified) show one-half-limit substitution is biased once >5–10% of values are censored and that Tobit regression is unbiased for regression parameters; Svensson et al. 2025 (arXiv 2409.04313; verified) show the same for ML regression labels. The manuscript cites only Hammel 2003 for the MIC-specific version and otherwise presents the simulation finding as a fresh result.
**Why it matters:** It inflates the apparent originality of Section 3.4 and of the Introduction's "what has not been tested … against a known truth." The genuine novel element is the *magnitude on heterogeneous multi-lab public data*, not the existence or direction of the bias.
**Fix:** Cite Lubin 2004 and Svensson 2025; re-word Section 3.4 and the Discussion so the contribution is explicitly "quantifying a known bias at scale on public data," not discovering it.
**New experiment needed:** No.

### R31-3 — MODERATE — Breakpoint/label audit overlaps cited and uncited prior work; numeric discrepancy unaddressed
**Location:** Section 3.1 (line 73); Introduction (line 16).
**Evidence:** Aselstyne 2026 (cited) relabels NCBI AST under current CLSI and reports up to 19% label swaps and 56% data enlargement across 9 species–antibiotic combinations; Sallam 2025 (cited) defines breakpoint drift; the FerrumSL/breakpoint-drift tool (Zenodo 10.5281/zenodo.23770271) already re-reads MICs under CLSI/EUCAST editions with an interval-censored MIC-shift model. The manuscript reports only 2.8% deposited-vs-reinterpreted disagreement (1.9% crossing the susceptible boundary) and does not reconcile this with Aselstyne's much larger figure or position its audit against these works.
**Why it matters:** The audit is sold as a contribution but a reader cannot tell what is new relative to Aselstyne/Sallam, and the order-of-magnitude difference in the headline statistic looks like a definitional discrepancy (deposited-vs-reinterpreted agreement vs forced relabelling of all records) that must be explained.
**Fix:** Add one paragraph contrasting the audit's scope/definition with Aselstyne 2026 and Sallam 2025 (and cite the breakpoint-drift tool), and explain why 2.8% here is consistent with "up to 19%" there (e.g. per-pair vs pooled, which records are comparable).
**New experiment needed:** No.

### R31-4 — MODERATE — RQ3 breakpoint-portability premise is already established in the literature
**Location:** Section 3.6 (line 101); Introduction contribution paragraph (line 18).
**Evidence:** The premise that MIC prediction is robust to breakpoint revision whereas binary classifiers go stale is standard: Toussaint 2026 states MICs are "not dependent on threshold values that can change over time and between data sources," and Gerada 2026 / Batisti Biffignandi 2024 make the same argument. The manuscript frames RQ3 as testing an open question and reports a null (no consistent advantage).
**Why it matters:** The negative result is valuable, but presenting the motivating idea as untested overstates novelty and under-credits prior framing.
**Fix:** Attribute the portability argument to Toussaint 2026 / Gerada 2026 and present RQ3 as an empirical test of a widely-assumed benefit that it fails to confirm on these data.
**New experiment needed:** No.

### R31-5 — MODERATE — Net-novel determinant-effect contribution over cited prior art is thin and rests on a self-favouring simulation
**Location:** Section 3.4 (lines 92–94); Discussion (line 126).
**Evidence:** The determinant-effect estimator is Lipworth 2025's interval regression; CRyPTIC 2024 and Toussaint 2026 also estimate determinant/variant effects from censored MICs. The only differentiator is the known-truth bias magnitude, which the authors themselves say comes from an S1 simulation that "favours the interval model by construction" (normal residuals matching the model), and the advantage "was not shown" (A6/T2) when real exact MICs were re-censored (interval minus collapse absolute-error difference +0.14, CI −0.48 to +0.76).
**Why it matters:** For a novelty reviewer, the verified, assumption-free advance over Lipworth 2025 is small; the paper should not let the large simulated numbers (−2 to −3.6 dilutions) carry the contribution.
**Fix:** State explicitly that, over Lipworth 2025 / Toussaint 2026, the novel claim is restricted to the magnitude of collapse bias under known truth, and that on re-censored real MICs the interval advantage was not demonstrated.
**New experiment needed:** No.

### R31-6 — MINOR — Benchmark contribution is integrative; one further censored-MIC reference missing
**Location:** Section 3.5 (line 96); Introduction (line 14).
**Evidence:** "No learner beat the corrected rule" and the multi-method comparison overlap Pesesky 2016, Hu 2024, Yu 2025, Elseifi 2026, Aselstyne 2026 (all cited), and the rule is a test-informed, self-authored comparator (acknowledged). Grazian 2023 (censored Gaussian mixture for MIC + TB GWAS; verified) is a relevant established censored-MIC model not cited among van de Kassteele/Zhang/Michael.
**Why it matters:** Minor — the benchmark's novelty is limited and already hedged; adding Grazian 2023 rounds out the censored-MIC modelling lineage.
**Fix:** Add Grazian 2023 to the censored-MIC-models sentence; keep the benchmark framed as integrative/sensitivity rather than novel.
**New experiment needed:** No.

## Scores (1–10)

- **Novelty: 5/10** — No redundant paper exists; the size/lab decomposition and the "straddling" condition are genuinely new. But the headline framings (censor-aware genome-to-MIC, collapse bias, breakpoint portability) each have closer prior art than acknowledged, including one uncited peer-reviewed competitor.
- **Rigour: 8/10** — Pre-registration, amendments, leakage sensitivity analyses, known-truth checks, honest negative results. Strong; outside my focus but notably careful.
- **Statistics: 7/10** — Two-stage species/task bootstrap, species-level sign-flips, equivalence rules; appropriately hedged. Wide intervals from seven species are acknowledged.
- **Reproducibility: 8/10** — Frozen checksummed dataset, per-seed results, code, protocol and deviations released; test-access log. (The release-eval restriction prevented me from re-running test metrics, per kit rules.)
- **Clarity: 6/10** — Dense and heavily caveated; the contribution paragraph overstates while the body under-sells the negatives, which a reader must reconcile.
- **Journal fit: 8/10** — Squarely in scope for Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy).

## Recommendation: **Major revision**

Rationale: the paper is not redundant and is methodologically careful, so reject is not warranted on novelty grounds. But the prior-art positioning must be corrected before publication — above all the uncited peer-reviewed censor-aware genome-to-MIC work (R31-1) and the uncited detection-limit/substitution-bias literature (R31-2) — and several novelty claims (audit, RQ3 portability, determinant-effect advance) must be re-scoped to what is genuinely new over cited and now-added references. None of these require new experiments; they require citation, reconciliation, and toned-down framing.
