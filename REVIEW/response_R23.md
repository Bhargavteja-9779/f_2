# Response to Reviewer R23 (novelty and prior art)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers in manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The review was written against v3. Relevant changes: new references Toussaint et al. 2026 and The CRyPTIC Consortium 2022 and 2024 (manuscript/references/references.md; d323d4bf2); Discussion para 3 rewritten (d323d4bf2); Introduction para 3 rewritten (d323d4bf2); the E9 determinant-shift analysis re-based on a known-truth simulation (A4/S1, f5c3ff672).

We thank the reviewer for identifying the closely related literature. The determinant-effect claim is now positioned against CRyPTIC and Toussaint, and the E9 magnitudes now come from a known-truth simulation. Two points remain open: the Abstract and Introduction novelty sentences have not been reconciled with Toussaint, and the Discussion is still anchored to the Shuaibu deposit.

Claimed status (for the independent verifier): fixed 4, limitation 0, open 3.

## R23-1 (MAJOR)

> Directly overlapping prior art uncited: Toussaint/Lees 2026 Bayesian ordered-interval MIC GWAS represents MICs as censored ordered intervals for both categorical prediction and determinant inference across species, contradicting the Intro/Discussion claim that this is untested across species.

**Response:** Partly addressed. Toussaint et al. (2026, bioRxiv, doi 10.64898/2026.09.24.754083) is now in the reference list. Discussion para 3 cites it among censored-data models used for determinant inference ("in Bayesian GWAS of ordered MIC intervals (Toussaint et al., 2026)"). It also restates our contribution as "not the model but the size of the error when it is not used on heterogeneous public data". Not done: Toussaint is not cited in the Introduction. The Abstract still says that how censored readings "should enter genome-based prediction has been argued but not tested across laboratories". Neither has been reconciled with Toussaint's categorical prediction across species.

*Where:* Sec 4 para 3; References; (not changed) Abstract sentence 2, Sec 1 para 3. *Evidence:* manuscript/references/references.md; manuscript/rendered/manuscript.md. *Commit:* d323d4bf2. *Claimed status:* open.

## R23-2 (MAJOR)

> Determinant-effect novelty is under-distinguished from the CRyPTIC censored-effect studies (PLOS Biology 2022; Nat Commun 2024); only single-hospital Lipworth 2025 is cited.

**Response:** Both CRyPTIC papers are now cited (The CRyPTIC Consortium, 2022, doi 10.1371/journal.pbio.3001755; The CRyPTIC Consortium et al., 2024, doi 10.1038/s41467-023-44325-5). Discussion para 3 now places the work relative to them: "Censored-data models are used for this purpose in genome-wide association studies of Mycobacterium tuberculosis, where MICs were measured on standardised plates ... Our contribution is not the model but the size of the error when it is not used on heterogeneous public data, measured across laboratories and species and checked against a known truth." The known-truth simulation (A4/S1) supports that narrower claim. The Abstract no longer presents the inference benefit as a new kind of finding; it quantifies the bias from the simulation.

*Where:* Sec 4 para 3; Abstract; Sec 3.4; References. *Evidence:* manuscript/references/references.md; results/a4/statistics_a4.json (S1). *Commit:* d323d4bf2, f5c3ff672. *Claimed status:* fixed.

## R23-3 (MODERATE)

> The "two essential-agreement definitions" presented as a contribution are the established on-scale/off-scale convention; reframe as an empirical demonstration that the convention reverses rankings.

**Response:** We agree with this framing, which the manuscript already uses. Sec 2.9 says the two EA definitions "correspond to the on-scale and off-scale conventions used in evaluations of susceptibility tests (Humphries et al., 2018)". Discussion para 2 says they "follow the on-scale and off-scale conventions already used ... and our results show how much the choice matters on censored public data". Neither the Introduction's list of contributions nor the Abstract presents the EA definitions as a contribution. This wording predates the review (v3, ecfad148a) and was not changed for v4. We did not add a citation of the MIC R package's tolerate_censoring option.

*Where:* Sec 1 contributions; Sec 2.9; Sec 3.3 para 4; Sec 4 para 2. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* ecfad148a (existing wording). *Claimed status:* fixed.

## R23-4 (MODERATE)

> The interval-likelihood determinant shifts anchoring the −2.8/−3.6 dilution headline are physically implausible (up to 18.7 log2; 31/155 >8) and driven by extrapolation; report rank/sign or winsorized/capped estimates as primary.

**Response:** The headline no longer rests on these estimates. Its size now comes from the A4/S1 simulation with known shifts and real panel limits: collapse −1.95 dilutions where most carriers are right-censored, interval likelihood unbiased. The Abstract gives −2.0, and Sec 3.4 and the Discussion say "about two dilutions". Sec 3.4 reports the real-data contrast as both mean and median (−2.78; median −2.10). It also gives ridge-bounded fits on both sides (−1.41, median −1.01) and the restriction to the 146 identified families (−2.77). It states that 31 of the 155 interval estimates exceeded eight dilutions and that such estimates should be read as "at least several dilutions" rather than as point values.

*Where:* Abstract; Sec 3.4; Sec 4 para 3; Sec 5; Figure 3C. *Evidence:* results/a4/statistics_a4.json (S1, S1b); results/a4/e9_real_ridge.csv. *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* fixed.

## R23-5 (MODERATE)

> The central thesis is positioned primarily against a non-peer-reviewed Zenodo deposit (Shuaibu 2026) rather than the peer-reviewed censored-MIC literature; re-anchor the motivation/reconciliation.

**Response:** Partly addressed. The Introduction now builds the motivation on peer-reviewed work first. It cites Hammel 2003, van de Kassteele 2012, Zhang 2020, Michael 2020, Lipworth 2025, Nguyen 2018/2019, Gerada 2026 and Batisti Biffignandi 2024, and only then describes the Shuaibu deposit as "a recent non-peer-reviewed deposit". However, Discussion para 2 still opens "The controlled re-censoring experiment reconciles this null result with the argument that censored MICs require a censored likelihood (Shuaibu, 2026)". The reconciliation is therefore still anchored to the deposit.

*Where:* Sec 1 para 3 (changed); Sec 4 para 2 (not changed). *Evidence:* manuscript/rendered/manuscript.md. *Commit:* d323d4bf2. *Claimed status:* open.

## R23-6 (MINOR)

> The claim that genome-to-MIC models have ignored censored likelihoods is over-broad; qualify it to classifiers/regressors and contrast the inference literature.

**Response:** The Introduction restricts the claim to predictive models: "Predictive genome-to-MIC models have mostly treated MICs as numbers or classes without a censored likelihood". It also states that "censored models are established for describing MIC distributions and their trends" and that interval regression has been used for determinant effects (Lipworth et al., 2025). This sentence predates the review. The new Discussion para 3 adds the inference literature the reviewer has in mind (CRyPTIC 2022/2024, Toussaint 2026).

*Where:* Sec 1 para 3; Sec 4 para 3. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* d323d4bf2 (Discussion). *Claimed status:* fixed.

## R23-7 (MINOR)

> The breakpoint-drift audit (3.1) replicates the cited Sallam 2025 and Aselstyne 2026; reserve the novelty claim for the RQ3 portability result.

**Response:** Not changed. The Introduction still lists "a censoring and breakpoint audit of public genome–MIC data (Section 3.1, Figure 2)" first among the contributions, and Sec 3.1 does not cite Sallam 2025 or Aselstyne 2026. Both are cited only in Sec 1 para 4.

*Where:* Sec 1 contributions; Sec 3.1. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.
