# Response to Reviewer R44 (final rejector)

Manuscript version answered: v7 after the cycle-4 author-mode commits 8662c396d (D16), 02b5421d3, a17f8ae3b (D17) and db2a72919 (reframing). Quotations are from manuscript/rendered/manuscript.md, which is rendered into manuscript/Final_Manuscript.pdf (checked with pdftotext). No new experiments were run for this response.

Claimed status (for the independent verifier; the authors do not close issues): fixed 0, limitation 10, open 6.

## R44-1 (FATAL)

> No real-data contrast is established; the only Holm-supported result (F7) is a simulation whose effect size is set by the authors' chosen data-generating process (0-10 dilution shifts, 43% of family-replicates with every carrier right-censored, where interval estimates are weakly identified and errors cancel), and it failed on re-censored real MICs; yet Abstract/Discussion issue prescriptive recommendations

**Response:** The prescriptive recommendations were removed. The paper now states its main negative result directly. Abstract: "With genus-level inference (six genera sharing laboratories) and Holm correction over eight contrasts, no real-data contrast was established", ending "Whether keeping censored MICs helps against deployable alternatives remains untested on independent data". The Discussion replaces the recommendations with "Three hypotheses ... for testing on independent data, none of which rests on an established contrast", and the Conclusion ends: "These findings are hypotheses for confirmation on independent data." Sec 3.4 reports the regime ("in 43% of family–replicates every carrier was right-censored"), the shift-dependent errors and the T2 non-replication, and says the F7 p-value "describes the design rather than an effect in any population". Not done: W3 stratified by oracle size, re-runs with shift ranges 0–3 and 0–6, the l2 sensitivity analysis, and removal of the p-value and "supported" verdict from F7 (kept as registered; see Sec 2.10). The underlying fact that no real-data contrast is established cannot be fixed by revision; it is now the paper's stated result.

*Where:* Abstract; Sec 2.10; Sec 3.4; Sec 4 paras 3 and 7; Sec 5; Table 8. *Evidence:* results/a7/r45_descriptives.json (W3band, W3regime); tables/Table8_amendment_A7.md; commit db2a72919. *Claimed status:* limitation.

## R44-2 (MAJOR)

> Most displayed results (Tables 2-7, Figures 4-6, Table S2/S4, many Holm p-values in 3.3, 3.5, 3.7) use the categorical truth the authors themselves declare erroneous (pre-A7) and the task-level Wilcoxon/species-cluster bootstrap they call anti-conservative; only Table 8 is under the corrected truth and registered inference

**Response:** Largely done (Deviation D17, commit a17f8ae3b). scripts/a7_main_tables.py recomputes every paired comparison in the main tables and figures from stored re-scorings, using the genus-level estimator. All RQ2 comparisons (Table 3, Figure 4), all seven RQ4 comparators (Table 5, Figure 5B), the CLSI 2026 retrained reference (Table 6, Figure 6), the hierarchical AFT rows on the main tasks (Table 7, Figure 5A) and the bAcc and EA columns of Table 2 are now on the corrected truth. Holm p-values and species-cluster intervals were removed from these tables and figures. Statements that depended on them were withdrawn (Sec 3.5: "An earlier statement that it was better than the multiclass model and the deposited-label classifier ... is withdrawn"). Some items could not be moved because the A7 re-scoring holds only CLSI 2026 truth for twelve methods on the 53 main tasks. These are labelled "superseded (v2; D17)" in tables and text and drawn with open markers in figures: Table 2 VME, ME, acceptance limits and ECE; the stale-classifier and EUCAST rows of Table 6 and Figure 6; the A1 tasks; and three hierarchical learners. Sec 3.5 still quotes the post hoc VME contrast "Holm p = 0.002" on the superseded truth. Sec 3.2 and 3.3 still quote species-cluster intervals for the E2, S3 and E5 analyses, labelled "secondary". We did not check whether Supplementary Tables S2 and S4 were regenerated.

*Where:* Tables 2–7; Figures 4–6 legends; Sec 3.3, 3.5–3.7. *Evidence:* scripts/a7_main_tables.py; results/a7/main_v7.json; results/a7/main_v7_task_level.csv; experiments/PREREGISTRATION.md D17. *Claimed status:* limitation. Remaining: re-scoring of the v2 error-rate, calibration and multi-edition rows.

## R44-3 (MAJOR)

> On the only training-independent locked-test isolates (948), AFT minus rule is negative or zero in all six genera (-0.046, CI -0.080 to -0.011); the learner-vs-rule conclusion 'no difference' rests on a test set that is 66% same-institution / 52% same-SNP-cluster, and the independent result is moved outside family F

**Response:** The "no difference" conclusion was replaced. The Abstract reports the independent-isolate result and parity only on related isolates. The Sec 3.5 title is "Learners matched the AMRFinderPlus rule on isolates related to training but fell below it on independent isolates", and the section adds the related subset (+0.001) and the paired interaction (−0.041, CI −0.067 to −0.015, negative in all 5 genera with both kinds of isolate). It concludes: "Parity with the rule therefore held only on isolates related to training ... on isolates unlike the training data the AFT model was worse." The Discussion and Conclusion say the same, and the third hypothesis in Sec 4 is "that learned models match catalogue rules only on isolates related to their training data". The result is still outside family F, and this is stated each time. Per-task isolate counts on the independent subset are not reported.

*Where:* Abstract; Sec 3.5; Sec 4 paras 4 and 7; Sec 5. *Evidence:* results/a7/r45_descriptives.json (rule.related, rule.independent_recomputed); results/a7/rescore_subsets.json; commit db2a72919. *Claimed status:* limitation. Remaining: not co-primary; per-task n.

## R44-4 (MAJOR)

> Inference framework chosen after results (D15: genus mean; Holm family F1-F8 defined at A7 after all results seen); seven amendments in five days, registered only in the authors' own repository by the same AI agent; analyses 'that carry the title' were added after the registered hypotheses failed - forking-paths risk makes every p-value uninterpretable as confirmatory

**Response:** The study is labelled exploratory throughout (title, Abstract, Sec 1: "We therefore treat every finding as a hypothesis for confirmation on independent data"). Sec 2.10 states that the genus-mean switch was made after results had been seen (D15), and that family F was fixed "after the results of all but F7 had been seen at task or species-cluster level". Sec 2.11 states that the seven amendments were registered within five days in the project repository, and that the title analyses "were therefore added after the registered hypotheses RQ2 (on bAcc) and RQ3 had not been supported". We did not drop the "supported"/"not established" vocabulary or the Holm verdicts, and nothing was re-registered externally.

*Where:* Title; Abstract; Sec 1; Sec 2.10; Sec 2.11; Sec 4 limitations. *Evidence:* experiments/PREREGISTRATION.md. *Claimed status:* limitation.

## R44-5 (MAJOR)

> Headline 'keep censored MICs' is benchmarked against a strawman (exact-only training, discarding a median 78% of records), which the authors concede nobody deploys; against the realistic comparator (classifier on all categories) there is no difference; novelty over Hammel 2003, Lipworth 2025, CRyPTIC, Shuaibu 2026 is thin

**Response:** The headline was withdrawn (see R43-2): the Abstract and Sec 3.2 put the classifier comparison next to F1, and Sec 4 states that "these data do not favour censoring-aware MIC models for categorical calls". On novelty, the text is now explicit that the core property is known. Sec 3.2: "That excluding censored MICs biases MIC analyses is not new (Hammel et al., 2003)". Sec 4: "What this study adds is an illustration of the attenuation in heterogeneous public data, not a measurement of it". Sec 4 also cites the CRyPTIC, Lipworth and Toussaint work as existing uses. Limited novelty is a property of the work that text changes cannot remove.

*Where:* Abstract; Sec 1 para 3; Sec 3.2; Sec 4 paras 1, 3 and 7. *Evidence:* commit db2a72919. *Claimed status:* limitation.

## R44-6 (MAJOR)

> Submission not complete/accountable: Generative AI statement says no human verification has taken place; model name, author contributions, funding, repository URL and Zenodo DOI are placeholders; data availability therefore unmet

**Response:** Human-only items; unchanged (see R43-1). Placeholders remain in the title page, Data Availability, Author Contributions, Funding and the Generative AI Statement, which still says "no human verification has taken place".

*Where:* Back matter. *Evidence:* manuscript/Final_Manuscript.pdf. *Claimed status:* open (HUMAN).

## R44-7 (MAJOR)

> Genus-level t-test with 6 unequal genera (Staphylococcus 2 tasks weighted equal to Escherichia 20; E1 analyses 5 genera, 4 df) plus a Webb wild-cluster bootstrap with 6 clusters (p 0.002 where the exact sign-flip floor is 0.031) - small-cluster inference is fragile and the weighting is unexplained; a simulation contrast should not be 'tested' over genera at all

**Response:** The fragility is now reported, not resolved. Sec 2.10 shows how the Holm survivors change with the test (t-test: F7; wild cluster bootstrap: F1, F2, F7; sign-flip: none, smallest adjusted p 0.25). It states that "With six genera an exact sign-flip test cannot give p below 0.031, so sign-flip and wild cluster bootstrap p-values ... are reported only as sensitivity analyses", and gives the minimum detectable effect. The Discussion states that the approach "weights genera equally regardless of their numbers of tasks and test laboratories". Equal weighting is acknowledged but not justified. F7 is still tested over genera, with the caveat that its p-value measures the design (Sec 2.10, Table 8).

*Where:* Sec 2.10; Sec 4 limitations; Table 8 caption. *Evidence:* results/a7/r45_descriptives.json (holm, mde); commit db2a72919. *Claimed status:* limitation.

## R44-8 (MODERATE)

> Determinant-shift simulation W3: interval estimator and 'oracle' are the same additive Gaussian linear model with ridge 1e-3; for fully right-censored families the estimate is weakly identified and its error ranges from +1.9 (small oracle) to -0.8 (large oracle), so the reported +0.10 bias is an average over cancelling errors; report error stratified by censoring share/oracle size and sensitivity to shift range and l2

**Response:** Partly addressed. Sec 3.4 now says that the +0.10 mean "averages shift-dependent errors of opposite sign" and reports interval bias by generating-shift bin (+0.17, +0.45, +0.25, −0.71). It also reports the share of family–replicates with every carrier right-censored (43%) and that the oracle is "the quantity the linear interval model estimates". Not done: stratification by oracle size or by fully censored families, separate reporting or exclusion of families with ≥95% of carriers censored in every replicate, and the l2 sensitivity analysis.

*Where:* Sec 3.4 para 1; Sec 4 para 3. *Evidence:* results/a7/r45_descriptives.json (W3band, W3regime). *Claimed status:* limitation.

## R44-9 (MODERATE)

> Class-balance reporting: no per-task resistant/susceptible/censored counts in main text; VME/ME pooled and medians only; only 5/53 tasks meet acceptance limits but no per-task VME with CI in main text

**Response:** Not done. The main text has no per-task table of n_R, n_S, % censored and VME/ME with confidence intervals. VME/ME are still pooled, and the acceptance-limit counts are on the superseded truth.

*Where:* Table 1; Table 2; Sec 3.5. *Claimed status:* open.

## R44-10 (MODERATE)

> Methods/platforms (Sensititre, Vitek, Phoenix, 31% unknown) and AMRFinderPlus DB versions (6, differing between splits) not modelled; external set 66% EUCAST vs 7% training - external 'validation' is confounded and cannot speak to temporal drift

**Response:** Stated as a limitation; no re-genotyping or platform stratification was done. Sec 2.2 gives the platform mix and the six database versions. Discussion: "66% of its records in the analysed tasks were tested to the EUCAST standard and 53% on automated systems, against 7% and 34% in training ... method and set are therefore confounded, and the external results should not be read as a test of temporal drift".

*Where:* Sec 2.2; Sec 4 limitations. *Evidence:* results/a7/method_mix.json. *Claimed status:* limitation.

## R44-11 (MODERATE)

> Human clinical breakpoints applied to animal/food/environmental isolates (a large share of Salmonella/Campylobacter/E. coli data) - labels are clinically mis-specified for much of the data; no ECOFF-based sensitivity

**Response:** Stated as a limitation (Sec 2.4; Sec 4: "for which epidemiological cut-offs are often the appropriate reference"). A Homo sapiens-only subgroup is reported in Sec 3.8 (AFT minus rule −0.023; discard penalty 0.154). No ECOFF-based analysis was done.

*Where:* Sec 2.4; Sec 3.8; Sec 4 limitations. *Claimed status:* limitation.

## R44-12 (MODERATE)

> Lineage confounding acknowledged (SHAP: median 42% of top-10 mass on drug-relevant determinants without rule indicator; determinant count in top 10 in 45 tasks) but no lineage-blocked split as primary evaluation

**Response:** No lineage-blocked split was run. The confounding is stated (Sec 2.5; Sec 3.8 SHAP paragraph; Sec 4 limitations), and the isolates independent of training in institution, BioProject and SNP cluster are reported as a subset (Sec 3.5, 3.8).

*Where:* Sec 2.5; Sec 3.5; Sec 3.8; Sec 4. *Evidence:* results/a7/rescore_subsets.json. *Claimed status:* limitation.

## R44-13 (MODERATE)

> Manuscript is excessively long and convoluted for the journal (~11,000 words main text, 8 main tables, 7 amendments, 15 deviations, 44 statistics frameworks); results paragraphs interleave registered, post hoc, pre- and post-correction estimates, making the evidence unreadable

**Response:** Not addressed. The manuscript got longer: manuscript/source/manuscript.md is about 13,600 words, and there are now 17 deviations. Sec 3.3 still mixes corrected and superseded, genus-level and species-cluster estimates.

*Where:* Whole manuscript. *Claimed status:* open.

## R44-14 (MINOR)

> Inconsistent task counts across analyses (53 vs 52 E2 tasks; 155 real-data families vs 'all 221 estimable' families for the SNP-cluster Spearman 0.92)

**Response:** Partly addressed. Sec 3.4 now states the basis of the Spearman coefficient ("computed over all 221 estimable interval-model families"), but does not explain how these relate to the 155 drug-relevant families. The E2 count of 52 tasks (Figure 3B legend) against 53 elsewhere is not explained.

*Where:* Sec 3.4 para 2; Figure 3 legend. *Claimed status:* open.

## R44-15 (MINOR)

> Simulated LLM peer review rounds described as methodological history in the paper; irrelevant to readers and confusing as provenance

**Response:** Not changed (see R43-16). Sec 2.11 and 2.13 still describe the simulated review rounds; they were not moved to a Supplementary provenance note.

*Where:* Sec 2.11; Sec 2.13. *Claimed status:* open.

## R44-16 (MINOR)

> Figure 3 title vs panel content: Figure 3 title quotes W3 bias but panel shows real-data estimates whose interval values are 'not identified'; figure legends long and partly superseded

**Response:** Only the legend was clarified. It now says: "The title gives the collapse bias in the non-circular simulation of amendment A7 (W3) ...; its size is set by the simulated shift distribution, which censored carriers more heavily than the real data, and is not an estimate for real data." The panel C title still quotes the simulation bias above real-data points, and the simulation and real-data panels were not separated. The figure file is unchanged since commit c55012fb8.

*Where:* Figure 3 panel C and legend. *Evidence:* figures/Figure3_censoring_mechanism.png. *Claimed status:* open.
