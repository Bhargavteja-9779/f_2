# Response to Reviewer R47 (novelty)

Manuscript version answered: HEAD 1ee337b3d (prior-art reframing in commit 8cb406007). Quotations are from manuscript/rendered/manuscript.md. Statuses were checked against the current files; the authors do not close issues.

Claimed status: fixed 3, limitation 1, open 5.

## R47-1 (FATAL) No novel verified contribution: every registered hypothesis failed and the candidate methodological novelty is pre-empted by prior art

**Response:** The absence of a novel verified result cannot be fixed by revision; the overclaim of novelty has been removed and the position is stated explicitly.
- Sec 1 para 3 now names the prior art and disclaims the method: "The closest prior work is a recent non-peer-reviewed deposit that compares the same four treatments we study ... (Shuaibu, 2026 ...)"; "For the effects of determinants, interval regression on AMRFinder genotypes has already been used to estimate MIC shifts and to predict phenotypes (Lipworth et al., 2025). We therefore do not introduce the censored likelihood for genome-to-MIC data." The earlier gap sentence ("what has not been tested is ...") is gone.
- The question is restated as a transfer test: "We ask whether the conclusions of this prior work carry over to pooled public data from seven species and many laboratories when models are scored on susceptibility categories and on exactly measured MICs rather than on likelihood".
- Sec 1 para 4 describes the simulations as illustrating "the known attenuation of substitution estimators under censoring (Greene, 1981; Helsel, 2006)"; Discussion para 3: "What this study adds is an illustration of the attenuation in heterogeneous public data, not a measurement of it."
- Abstract, Discussion para 1 and Conclusion state that no real-data contrast was established and that the findings are hypotheses for confirmation.

Remaining: the contribution list in Sec 1 para 4 still presents the censoring/breakpoint audit and the multi-laboratory comparison as contributions (see R47-5). Whether a corrected, negative transfer study is publishable is an editorial judgment.

*Where:* Sec 1 paras 3–4; Discussion paras 1, 3; Conclusion. *Evidence:* commit 8cb406007; manuscript/references/references.md. *Claimed status:* limitation.

## R47-2 (MAJOR) Core method scooped by Shuaibu 2026; dismissed in a parenthesis

**Response:** Fixed in commit 8cb406007. Shuaibu 2026 is now introduced in the main text as "The closest prior work ... a recent non-peer-reviewed deposit that compares the same four treatments we study (bound substitution, discarding, dichotomising and an interval-censored gradient-boosted accelerated-failure-time, AFT, learner) on public K. pneumoniae genomes and argues for the censored likelihood, scoring models by held-out interval-censored log-likelihood". The overstated gap sentence was removed, the paper explicitly does not claim the censored likelihood, and the differentiation is stated (multi-species, multi-laboratory data; scoring on categories and exact MICs rather than likelihood; censoring separated from sample size and laboratory). Discussion para 2 engages it substantively: "Scoring models by held-out interval log-likelihood (Shuaibu, 2026) rewards the property on which an interval model is expected to win; on exactly measured MICs no model reliably beat the training mode." The parenthesis that the accompanying manuscript could not be accessed remains, now explaining that methods are cited "only as described in the deposit record".

*Where:* Sec 1 para 3; Discussion para 2. *Evidence:* manuscript/rendered/manuscript.md; manuscript/references/references.md (Shuaibu 2026). *Claimed status:* fixed.

## R47-3 (MAJOR) Lipworth 2025 is direct prior art for determinant-effect interval regression, demoted to a comparator

**Response:** Fixed in commit 8cb406007. Lipworth 2025 is now credited as prior art in three places: Sec 1 para 3 "Interval regression has been used to estimate the MIC effects of resistance determinants in one hospital's Escherichia coli collection (Lipworth et al., 2025)" and "For the effects of determinants, interval regression on AMRFinder genotypes has already been used to estimate MIC shifts and to predict phenotypes (Lipworth et al., 2025)"; Discussion para 3 "in interval regression within one hospital collection, which addressed this question directly (Lipworth et al., 2025). What this study adds is an illustration of the attenuation in heterogeneous public data, not a measurement of it." Sec 3.4 opens by stating that attenuation by substitution "is known from censored-regression theory (Greene, 1981) and environmental statistics (Helsel, 2006) and has been reported for MICs (Hammel et al., 2003)". Sec 2.7 still uses the L2 interval regression as a comparator, cited to Lipworth.

*Where:* Sec 1 para 3; Sec 2.7; Sec 3.4 para 1; Discussion para 3. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## Moderate and minor issues

- **R47-4 (MODERATE)** fixed: CABBAGE now cited, Sec 1 para 3: "Cross-species genotype–phenotype resources assembled since our data freeze, such as CABBAGE (Dickens et al., 2025), make an independent test of these conclusions possible." (references.md, Dickens 2025). It was not used as a benchmark.
- **R47-5 (MODERATE)** open: Sec 1 para 4 still lists "a censoring and breakpoint audit of public genome–MIC data (Section 3.1)" as a contribution; it is not labelled as incremental relative to Aselstyne 2026/Sallam 2025/VanOeffelen 2021.
- **R47-6 (MODERATE)** open: hierarchical features are no longer in the contribution list and Discussion cites Kim 2020 and does not recommend them, but AMRrules/ESGEM-AMR and AMRgen remain uncited.
- **R47-7 (MODERATE)** open: Discussion cites Pesesky 2016 and Hu 2024 only for "evaluation choices drive reported accuracy"; Hu 2024's specific finding (rules better on divergent genomes, ML on related strains) is not credited.
- **R47-8 (MINOR)** open: Toussaint 2026 is cited only as "Bayesian GWAS of ordered MIC intervals" (Discussion para 3); its bAcc result is not engaged.
- **R47-9 (MINOR)** open: Yang, Su & Wu 2023 not cited; breakpoint-portability prior art not added.
