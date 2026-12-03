# Response to Reviewer R39 (novelty and prior art)

Manuscript version answered: v7 after the cycle-4 fixes (manuscript/source/manuscript.md as of commit db2a72919, rendered with `make paper`; numbers quoted from manuscript/rendered/manuscript.md and the PDF text). The review was written against v7 before commits 02b5421d3, a17f8ae3b and db2a72919. Section numbers refer to the current manuscript.

Thank you for the new literature search. The reframing in db2a72919 partly answers your point about the simulation contrast F7 (R39-2). Most of the prior-art and confirmation requests are not yet met, and we mark them open.

Claimed status (for the independent verifier): fixed 1, limitation 2, open 10.

## R39-1 (FATAL)

> No accountable human author or verification; author, funding, repository URL and DOI placeholders; the agent selected topic and journal; data not deposited at a citable location.

**Response:** Agreed. Nothing has changed here. The Generative AI Statement still says "Until this sentence is completed by the authors, no human verification has taken place", and the author, funding, [REPOSITORY URL] and [Zenodo DOI] fields are placeholders. Section 2.13 still states that the agent "selected the journal and the topic". Only the human authors can verify the work, deposit the data and code and fill these fields (see response_R38.md, R38-1 and R38-2).

*Where:* Generative AI Statement; Author Contributions; Funding; Data Availability; Section 2.13. *Evidence:* manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open (HUMAN).

## R39-2 (MAJOR)

> The only supported finding (F7) is the known attenuation of OLS/substitution under censoring (Greene 1981; Helsel 2006; uncited); its size is set by simulated shifts U(0,10), and it failed on re-censored real MICs; "What this study adds" is overstated.

**Response:** Revised in db2a72919.

- **Citations.** Greene (1981) and Helsel (2006) are now cited in Section 1 (contribution list), Section 3.4 para 1, Section 4 para 3 and the hypotheses paragraph.
- **Section 3.4 framing.** The section heading now reads "In simulations, collapsing censored MICs understated determinant shifts by an amount set by the simulated shift sizes". The section states that "the simulations below illustrate its size in our task designs, and their results are properties of the designs we chose".
- **Simulated versus real censoring.** Section 3.4 reports the censoring regime of the simulated and the real families: 94% of simulated families against 54% of real families had at least half of their carriers right-censored.
- **Dependence on shift size.** Section 3.4 also reports how the result depends on the generating shift. The collapse–interval gap is 0.27 dilutions for shifts up to four and 2.60 for shifts of six or more, and the interval likelihood's bias ranges from +0.17 to −0.71 across shift bands.
- **Re-censored real MICs (T2).** The Abstract and Discussion report the result on re-censored real MICs: +0.14, CI −0.48 to +0.76.
- **"What this study adds".** The Discussion sentence now reads "What this study adds is an illustration of the attenuation in heterogeneous public data, not a measurement of it".
- **F7 p-value.** Section 2.10 and Table 8 state that the F7 p-value "is not evidence about real data and is not used to support any recommendation".

Not done:
- the simulation grid calibrated to realistic shifts;
- the comparison with Greene's analytic attenuation;
- citations of Nelson (1981) and Lubin et al. (2004).

*Where:* Abstract; Section 1 para 5; Section 2.10; Section 3.4 para 1; Section 4 para 3; Table 8. *Evidence:* results/a7/r45_descriptives.json (W3regime, W3band); results/a7/w3_family_level.csv. *Commit:* db2a72919. *Claimed status:* fixed.

## R39-3 (MAJOR)

> The core RQ2 design duplicates Shuaibu 2026; there is no reconciliation or re-analysis, and the novelty gap is stated too broadly.

**Response:** Not addressed.
- The Introduction gap sentence is unchanged ("What has not been tested is when the censored likelihood helps … across species, with the effect of censoring separated from sample size and laboratory, and against a known truth for determinant effects"). It does not acknowledge that Shuaibu's leave-one-study-out design and Batisti Biffignandi et al. (2024) partly address laboratory separation.
- The Shuaibu public fold-level results were not re-analysed, and the K. pneumoniae tasks were not reconciled with them.
- The only comparison is the one-sentence remark in Discussion para 2 on held-out log-likelihood.

*Where:* Section 1 para 3; Section 4 para 2. *Claimed status:* open.

## R39-4 (MAJOR)

> The breakpoint audit repeats Aselstyne 2026 and Sallam 2025; the 2.8% and 42% figures are not reconciled; RQ3's idea dates to Nguyen 2018/2019.

**Response:** Not addressed. Section 1 still lists "a censoring and breakpoint audit of public genome–MIC data" as a contribution. Section 3.1 reports 2.8% overall, 42% for K. pneumoniae–polymyxin B and 27% for K. pneumoniae–amikacin, with no reconciliation against Aselstyne et al.'s "up to 19%" and no explanation of the different denominators or swap definitions. The breakpoint-portability argument (Section 1 para 2) cites Cusack, Van and Tamma, not Nguyen et al. (2018, 2019) as its origin.

*Where:* Section 1 paras 2, 4, 5; Section 3.1. *Claimed status:* open.

## R39-5 (MAJOR)

> EBI AMR Portal/CABBAGE and BV-BRC omitted; the Supplement wrongly implies independent confirmation is infeasible; no confirmation attempted.

**Response:** Not addressed. CABBAGE and the EBI AMR Portal are not cited, and BV-BRC appears only through VanOeffelen et al. (2021) as motivation. The A5 rationale in the Supplementary Methods still says "BV-BRC is unreachable from the analysis environment and carries no AMRFinderPlus genotypes". It does not discuss CABBAGE, which carries AMRFinderPlus calls. No confirmation on an independent resource has been run. The Discussion still ends with "every conclusion here needs confirmation on an independent collection".

*Where:* Section 1; Section 2.1; Supplementary Methods (A5); Section 4. *Claimed status:* open.

## R39-6 (MAJOR)

> Amendments A1/A3/A4/A5 are titled "novelty iteration 1–4", triggered by failed internal novelty gates; title-carrying analyses engineered for novelty (forking paths).

**Response:** Now disclosed in the main text (02b5421d3). Section 2.11 reads: "Four of the seven amendments were motivated by an internal benchmark of the manuscript against recent articles in the target journal, which rated earlier versions below that set on novelty and interpretability: A1, A3 and A4 partly (A3 and A4 also answered simulated reviews), and A5 entirely, because the benchmark had failed on novelty alone; … the analyses that now carry the title (controlled re-censoring, the size-matched control and determinant shifts) were therefore added after the registered hypotheses RQ2 (on bAcc) and RQ3 had not been supported on the test sets."

The study is also presented as exploratory throughout:
- The title includes "an exploratory re-analysis".
- The Abstract says "the analyses reported here were added afterwards".
- Section 1 last paragraph says "We therefore treat every finding as a hypothesis for confirmation on independent data".
- The Discussion says the experiments "were motivated by earlier results, by simulated reviews and by an internal benchmark".

Not done:
- The main text does not quote the Supplement's "novelty iteration" labels.
- The title is not reframed around the registered null result.
- A3–A7 are not moved to a separate exploratory section.
- No prospective confirmation has been run.

We claim this as a disclosed limitation, not a fix.

*Where:* Title; Abstract; Section 1 last para; Section 2.11; Section 4 (limitations). *Evidence:* experiments/PREREGISTRATION.md (A1, A3–A5 headers). *Commit:* 02b5421d3. *Claimed status:* limitation.

## R39-7 (MODERATE)

> The headline discard penalty is against an exact-only arm no one deploys; no prior study shown to discard censored MICs; deletion bias long known.

**Response:** The text now says this directly.
- Section 3.2: "An exact-only model is not, however, a realistic alternative for categorical calls", followed by the comparison with the classifier trained on the categories of all isolates (+0.020, CI −0.004 to +0.045; F4).
- The end of Section 3.2 says "That excluding censored MICs biases MIC analyses is not new (Hammel et al., 2003)".
- Discussion para 1: "The comparator that matters in practice is not an exact-only model, which no one would deploy for categorical calls".
- The Abstract gives F4 next to F1 and ends "Whether keeping censored MICs helps against deployable alternatives remains untested on independent data".

Not done:
- The requested table of how prior genome-to-MIC studies encoded censored MICs.
- Demoting F1/F2 below F3/F4 in the Abstract.
- Helsel (2005).

*Where:* Abstract; Section 3.2 paras 1–2; Section 4 para 1. *Commit:* db2a72919. *Claimed status:* limitation.

## R39-8 (MODERATE)

> "Exact MIC prediction is weak whatever the censoring model" contradicts Section 3.3 (+0.098 vs constant) and Table 2; not reconciled with Nguyen 2019, Lipworth 2025, Gerada 2026.

**Response:** Not fixed. Section 3.3 still ends with "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model". This contradicts the same paragraph: "Models trained on collapsed values beat the constant on the locked test by +0.098 (CI +0.003 to +0.223)". Discussion para 2 still says "on exactly measured MICs no model reliably beat the training mode". The published accuracies of Nguyen et al. (2019), Lipworth et al. (2025) and Gerada et al. (2026) are not discussed. The Abstract now cites only the external-set AFT-minus-constant contrast (F8), and that contrast is accurate.

*Where:* Section 3.3 last para; Section 4 para 2. *Claimed status:* open.

## R39-9 (MODERATE)

> No head-to-head with published methods (ResFinder/abritAMR, published MIC learners).

**Response:** Not done. The comparators are still our own rule and learners. Section 2.11 and the Discussion state that the rule is test-informed, but the manuscript does not state the missing comparison with published tools as a limitation, and no externally defined rule or published MIC learner was run.

*Where:* Section 2.7; Section 3.5; Section 4. *Claimed status:* open.

## R39-10 (MODERATE)

> Censored-MIC statistical prior art missing (Turnidge 2006; Jaspers 2014/2016; ECOFFinder); CRyPTIC and Toussaint 2026 appear only in the Discussion after the Introduction claims this was untested.

**Response:** Not addressed. Turnidge et al. (2006), Jaspers et al. (2014, 2016) and ECOFFinder are not cited. CRyPTIC (2022) and Toussaint et al. (2026) are still cited only in Discussion para 3. The Introduction still says that testing "against a known truth for determinant effects" has not been done. Greene (1981) and Helsel (2006) were added (R39-2), but not to the Introduction gap statement.

*Where:* Section 1 para 3; Section 4 para 3. *Claimed status:* open.

## R39-11 (MINOR)

> Imprecise citations: Kim 2022 (review) cited as a benchmark; Hammel 2003 is a meeting abstract; "same isolates" for Pesesky 2016 ambiguous; unlabelled preprints/deposits.

**Response:** Mostly not fixed.
- The Discussion still reads "benchmarks show that evaluation choices drive reported accuracy (Hu et al., 2024; Kim et al., 2022)".
- Hammel et al. (2003) is not labelled as a meeting abstract.
- The Pesesky wording is now "In an earlier study, rule-based and learned predictions evaluated on the same isolates were close in accuracy". This is clearer but not fully unambiguous.
- Toussaint (2026) is cited in the Discussion without saying that it is a preprint (the reference list tags it "[Preprint]").

*Where:* Section 1 paras 2–3; Section 4 paras 3–4; References. *Claimed status:* open.

## R39-12 (MINOR)

> The hierarchical representation is still listed as a research question despite prior art, test-informed design and a failed confirmation.

**Response:** Partly addressed in the results, but the representation is still listed as a question. The Section 3.7 heading says "Catalogue-hierarchical features gave post hoc gains that the registered confirmation did not reproduce". The Discussion says "We therefore do not recommend them as a default on this evidence" and cites VAMPr (Kim et al., 2020). However, Section 1 still lists "whether a catalogue-hierarchical representation of determinants improves prediction (amendment A1)" among the questions, and "features" among the contributions.

*Where:* Section 1 para 5; Section 3.7; Section 4 para 5. *Claimed status:* open.

## R39-13 (MINOR)

> Journal fit: a statistical-methods re-analysis with no new microbiological or clinical finding; better suited to a methods venue in condensed form.

**Response:** No change. Choosing the venue and deciding whether to condense the paper is for the authors. The manuscript states the clinical limitations: only 5 of 53 tasks met acceptance limits with the AFT model (Section 3.5), and the findings are presented as hypotheses (Section 4).

*Where:* none. *Claimed status:* open (HUMAN: venue decision).
