# Response to Reviewer R31 (prior-art and novelty audit)

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 59751c892, which includes the v7 corrections from the response audit: D14 counts and relaxed H3, the ME definition, exploratory headings, the 3.8 subset wording). The review was written against v6 (manuscript/source/manuscript_v6.md). Relevant changes since v6:
- **Citation:** Kulkarni et al. 2026 is cited in the Introduction and Discussion, and its DOI was checked against Crossref (manuscript/references/verification.csv; de82003d6).
- **New simulation:** a determinant-shift simulation whose truth is drawn from no fitted model (amendment A7/W3; e81cefe2c, 7e9f258a0).
- **Discussion:** paragraph 3 rewritten to place the determinant analysis after existing censored-MIC models (528e3c53d, de82003d6).

We thank the reviewer for the literature audit. The most important omission, Kulkarni 2026, is now cited and distinguished. The other suggested references (Lubin 2004, Svensson 2025, Grazian 2023, FerrumSL/breakpoint-drift) and the RQ3 prior-art repositioning were not added in v7. We report them as open.

Claimed status (for the independent verifier): fixed 2, limitation 0, open 4.

## R31-1 (MAJOR)

> Published genome-to-MIC model with a censor-aware (interval/binned) loss is missing from the prior-art positioning: Kulkarni/Green/Mann/Farhat et al. 2026 (Nat Commun 10.1038/s41467-026-72225-x) trains CNNs to predict M. tuberculosis MICs with a loss evaluated only outside the concentration interval (an interval/censored-aware objective) and shows MIC models beat binary models for treatment outcome. This directly bears on the Introduction claim that genome-to-MIC models 'have mostly treated MICs as numbers or classes without a censored likelihood' and on RQ4 (MIC vs binary). Cite and distinguish.

**Response:** Done. Section 1 para 3 now reads: "For Mycobacterium tuberculosis, convolutional networks trained on standardised-plate MICs with a loss that penalises predictions only outside each reading's concentration interval reached diagnostic-grade accuracy and predicted treatment response better than binary models (Kulkarni et al., 2026); that work concerns one organism and one plate design, whereas public archives mix panels, laboratories and species." The sentence about genome-to-MIC models without a censored likelihood follows it and is now qualified by that contrast. Section 4 para 3 also lists Kulkarni et al. 2026 among the existing censored-data models for estimating determinant effects. The reference was verified against Crossref (verification.csv: 10.1038/s41467-026-72225-x, True).

*Where:* Section 1 para 3; Section 4 para 3; References. *Evidence:* manuscript/references/references.md; manuscript/references/verification.csv. *Commit:* de82003d6. *Claimed status:* fixed.

## R31-2 (MODERATE)

> The central inference finding (collapsing/substituting censored MICs understates determinant shifts by ~2 dilutions; interval/Tobit unbiased) is a rediscovery of the classical detection-limit result, not cited: Lubin et al. 2004 (EHP, 10.1289/ehp.7199) show half-limit substitution is biased once >5-10% are censored and Tobit is unbiased for regression parameters; Svensson et al. 2025 (AI in the Life Sciences, arXiv 2409.04313) show the same for ML regression labels (Tobit/censored losses). Only Hammel 2003 is cited. Position Section 3.4 as confirmation-at-scale, not a new phenomenon.

**Response:** Not addressed. Neither Lubin et al. 2004 nor Svensson et al. 2025 is in manuscript/references/references.md. Section 3.4 does not cite the detection-limit literature.

v7 does move partly in the requested direction. Section 4 para 3 says that censored-data models "are already used for this purpose" and that "what this study adds is an estimate of the error when such models are not used on heterogeneous public data". The headline estimate now comes from a simulation not drawn from the interval model (A7/W3: collapse bias −2.44 dilutions, interval +0.10). Even so, Section 3.4 is not explicitly framed as confirming a known phenomenon at scale, and the classical results are not cited.

*Where:* Section 3.4; Section 1 para 3; Section 4 para 3. *Evidence:* manuscript/references/references.md; manuscript/rendered/manuscript.md. *Commit:* none for this item. *Claimed status:* open.

## R31-3 (MODERATE)

> Breakpoint/label audit (Section 3.1) overlaps Aselstyne et al. 2026 (cited) and Sallam 2025 (cited) and a public tool (FerrumSL/breakpoint-drift, Zenodo 10.5281/zenodo.23770271; interval-censored MIC-shift model, re-reads MICs under CLSI/EUCAST editions) that is not cited. The manuscript's 2.8% deposited-vs-reinterpreted disagreement is far below Aselstyne's 'up to 19% label swap' under current CLSI relabelling; the discrepancy and the novelty of the audit relative to these works are not discussed.

**Response:** Not addressed. The FerrumSL/breakpoint-drift record is not cited. Section 3.1 still reports the 2.8% disagreement (95% CI 2.7%–2.8%) without comparing it with Aselstyne et al.'s figure. Section 1 still lists the audit as a contribution without saying how it relates to Aselstyne et al. 2026 and Sallam 2025.

*Where:* Section 3.1; Section 1 paras 4–5. *Evidence:* manuscript/references/references.md; manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.

## R31-4 (MODERATE)

> RQ3 breakpoint-portability framing understates that the robustness-of-MIC-to-breakpoint-revision argument is already standard (Gerada 2026, Batisti Biffignandi 2024, and explicitly Toussaint et al. 2026: MICs 'not dependent on threshold values that can change over time'). The manuscript's negative result is useful but is presented as a novel test of an untested idea; prior-art positioning for RQ3 is incomplete.

**Response:** Not addressed. Section 3.6 is substantively unchanged from v6. Section 1 para 2 still motivates MIC prediction by breakpoint revision without crediting this argument to Gerada 2026, Batisti Biffignandi 2024 or Toussaint 2026. Toussaint et al. 2026 is cited only for Bayesian GWAS (Section 4 para 3). The Discussion does call breakpoint portability "the original motivation for predicting MICs" and reports that it "offered little on these data". It does not say that the argument is standard in prior work.

*Where:* Section 1 paras 2 and 5; Section 3.6; Section 4 para 4. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.

## R31-5 (MODERATE)

> The determinant-effect contribution (Section 3.4) is the Lipworth 2025 interval-regression method applied to NCBI data; the only net-novel element over Lipworth 2025 / CRyPTIC 2024 / Toussaint 2026 is the known-truth bias magnitude, which by the authors' own statement comes from a simulation that 'favours the interval model by construction' and whose advantage 'was not shown' when real exact MICs were re-censored. The verified novel contribution over cited prior art is therefore thin and should be stated as such.

**Response:**
- **Positioning in the Discussion:** Section 4 para 3 lists the existing censored-MIC models for determinant effects (CRyPTIC 2022/2024, Kulkarni 2026, Toussaint 2026, Lipworth 2025). It then states the narrow contribution: "What this study adds is an estimate of the error when such models are not used on heterogeneous public data". It adds that "the size of the advantage on real data is therefore unknown".
- **Non-circular simulation:** The circular known-truth simulation the reviewer criticises no longer carries the claim. Amendment A7/W3 replaced it with a simulation whose truth comes from no fit: uniform 0–10 shifts, sub-additive combination and empirical residuals. In that simulation the interval likelihood's absolute-error advantage was 1.46 dilutions (genus t-CI 0.88 to 2.03; Holm p 0.010; results/a7/statistics_a7.json F7). The S1 simulation, which favours the interval model by construction, is kept and labelled as such in Section 3.4.
- **Null real-data result:** The Abstract, Section 3.4 and Section 5 state that the advantage "was not reproduced" on re-censored real MICs (A6/T2: +0.14, CI −0.48 to +0.76).

*Where:* Section 3.4 paras 1–3; Section 4 para 3; Abstract; Section 5. *Evidence:* results/a7/statistics_a7.json (W3, F.F7); results/a7/w3_family_level.csv; scripts/a7_e9_sim.py. *Commit:* e81cefe2c, 7e9f258a0, 528e3c53d, de82003d6. *Claimed status:* fixed.

## R31-6 (MINOR)

> Benchmark/'no learner beat the rule' contribution (Section 3.5) is integrative over already-cited work (Pesesky 2016, Hu 2024, Yu 2025, Elseifi 2026, Aselstyne 2026) and uses a test-informed, self-authored rule; its novelty is limited and already acknowledged. Grazian 2023 (Stat Methods Med Res, censored Gaussian mixture for MIC+GWAS) could be cited among established censored-MIC models.

**Response:** Partly addressed.
- **Done:** Section 3.5 is now titled "No learner was shown to differ from the AMRFinderPlus rule". Under genus-level inference AFT − rule was −0.002 (CI −0.030 to +0.026; Holm p 0.867). The test-informed nature of the rule is stated in Sections 2.11, 3.5 and 4.
- **Not done:** Grazian 2023 is not cited (absent from manuscript/references/references.md).

*Where:* Section 3.5; Section 1 para 3. *Evidence:* manuscript/references/references.md; results/a7/statistics_a7.json (F.F3). *Commit:* 528e3c53d. *Claimed status:* open.
