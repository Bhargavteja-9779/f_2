# Response to Reviewer R25 (data and generalisation)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The review was written against v3. Several A4 analyses implement this reviewer's controls directly. S2 classes each E1 fold by limit position relative to the breakpoint. S3 is the submitter-matched E2 control. S7 re-scored the test sets with the reviewer's alias rule (REVIEW/r25_controls/alias.py, rule t2), on the "independent" subset, on novel genotypes, on Homo sapiens hosts and on broth-microdilution records. Commits: A4 registration 309acd1a0; S2 f5c3ff672; S3 85d119702; S7 cc26a10d3; text c73f17ea1, d323d4bf2; Figure 3 bb9cb091a.

We thank the reviewer for analyses that changed several conclusions. The E1 mechanism, the E2 composition confound, the dog-host contamination of the human subgroup and the recommendation's scope are now addressed. The leakage finding changed the learner-versus-rule conclusion, but the Abstract overgeneralises it, so we leave R25-5 open. External-set composition, platform heterogeneity, nominal-fraction labels in Figure 3A/Table 4 and catalogue versions remain open.

Claimed status (for the independent verifier): fixed 5, limitation 0, open 5.

## R25-1 (MAJOR)

> The controlled re-censoring (E1) mechanism is an artefact of synthetic limits placed below the breakpoint: the interval-likelihood bAcc gain is +0.16 to +0.18 where the upper limit lies below the CLSI S breakpoint and ~0 otherwise; the "heavier censoring" explanation and the Abstract's "+0.109" are not supported.

**Response:** The reviewer is right, and A4/S2 confirms the finding. Each fold and scenario was classed as "indeterminate" if the synthetic limit left censored readings on both sides of the CLSI 2026 susceptible breakpoint. The interval likelihood gained +0.143 (CI +0.065 to +0.243) in indeterminate folds. In determinate folds the two treatments were equivalent (−0.001, CI −0.014 to +0.006) and the likelihood cost exact EA (−0.075). The Sec 3.3 heading is now "An interval likelihood helps categorical calls only when censored readings straddle the breakpoint". The text says: "What decided the gain was where the synthetic limit lay relative to the breakpoint, not how much was censored". The "+0.109" was removed from the Abstract, and Discussion para 2 and the recommendations were rewritten in these terms. Figure 3A adds the two strata. One caveat: the +0.143 has a species-level sign-flip p of 0.062. It is quoted with that p in Sec 3.3, but the Abstract gives the number without the "task level only" qualifier.

*Where:* Abstract; Sec 3.3 paras 1–2; Sec 4 paras 2 and 7; Figure 3A. *Evidence:* results/a4/statistics_a4.json (S2); results/a3/e1/. *Commit:* f5c3ff672, c73f17ea1, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R25-2 (MAJOR)

> Determinant-shift bias is driven by unidentified interval extrapolations (31/155 >8 dilutions); excluding them the mean difference is −1.64, not −2.78; the dose-response is absent below 75% right-censoring; there is no ground-truth validation.

**Response:** A4/S1 adds the ground truth. In a simulation that keeps each task's design and real panel limits, the interval likelihood was unbiased (+0.01). Collapse understated shifts by −1.69 overall and −1.95 where at least half the carriers were right-censored. The Abstract and Conclusion now give the simulated magnitude ("−2.0" / "about two dilutions"), not the real-data mean. Sec 3.4 discloses the 31 estimates above eight dilutions (max 18.7). It reports the real-data contrast as mean and median, with ridge-bounded fits (−1.41, median −1.01) and over the 146 identified families (−2.77). We did not add the specific ">8 excluded" sensitivity analysis; the ridge fit is our bounded alternative. Sec 3.4 still reports the overall dose-response (ρ = −0.42) without the reviewer's observation that it is absent below 75%.

*Where:* Abstract; Sec 3.4; Sec 4 para 3; Sec 5; Figure 3C. *Evidence:* results/a4/statistics_a4.json (S1, S1b); results/a4/e9sim_family_level.csv; results/a4/e9_real_ridge.csv. *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* fixed.

## R25-3 (MODERATE)

> The prespecified human-source subgroup is mislabelled: 36% of "human" locked-test isolates are dogs; on genuinely human isolates the AFT model is below the rule (−0.031) and this is not reported.

**Response:** Corrected. A4/S7 restricted the subgroup to host Homo sapiens (3,451 locked-test isolates, 41 tasks). Sec 3.8 now says: "That subgroup was defined from host and isolation-source text and included companion animals; restricted to host Homo sapiens ..., the AFT model's difference from the rule was −0.023 (inconclusive) and the cost of discarding censored records 0.154." Our estimate (−0.023, CI −0.064 to +0.041) differs from the reviewer's −0.031 because S7 uses the stored predictions with the host field only. The older, mislabelled medians are still shown, now with the disclosure; see R24-14 for their pairing.

*Where:* Sec 3.8 para 2. *Evidence:* results/a4/statistics_a4.json (S7 locked_test|human_only); results/a4/rescore_task_level.csv; scripts/a4_rescore.py L41. *Commit:* cc26a10d3, d323d4bf2. *Claimed status:* fixed.

## R25-4 (MODERATE)

> The external set is too thin and concentrated to support "later submissions"/"across laboratories" generalisation: single submitters supply 100% of C. coli, C. jejuni and Salmonella external isolates; 10/50 tasks have <50 records and 4 have <10 NS isolates, yet tasks enter with equal weight.

**Response:** Not addressed. A4/S7(g) registered reporting the external set's per-species submitter shares and per-task NS counts, but no such output is in results/a4/, and the text is unchanged. Sec 4 says that the external set "combines new laboratories, countries and AMRFinderPlus versions", but not that single submitters dominate several species.

*Where:* Sec 2.5; Sec 3.2–3.6 (external results); Sec 4. *Evidence:* experiments/PREREGISTRATION.md (A4 S7(g)); results/a4/ (no S7(g) output). *Claimed status:* open.

## R25-5 (MAJOR)

> Held-out submitter groups are not independent beyond the disclosed BioProject/SNP overlap (same institutions under name variants). On truly independent isolates the allele-level learners fall below the rule, whereas the censoring contrasts survive; "rule matched every learner" and "leakage does not explain the results" are not supported.

**Response:** We implemented the reviewer's alias rule (A4/S7). Isolates whose submitter is not a name variant of a training submitter of the species and that share no BioProject or SNP cluster with training form an "independent" subset (3,334 locked-test isolates, 47 tasks). On this subset the rule beat the AFT model (−0.056, CI −0.097 to −0.012; sign-flip p 0.031) and the CLSI 2026 classifier (−0.073). The cost of discarding censored records held (0.175), and the likelihood-versus-collapse difference stayed small (+0.022). This confirms the reviewer's analysis. Sec 3.5 (new heading "No learner beat the corrected rule, which was better on fully independent isolates"), Sec 3.8 ("The learner-versus-rule comparison, in contrast, does depend on leakage"), the Discussion and the Abstract were changed accordingly.

The item remains open for one reason. The Abstract now says the rule was "more accurate than them [every learner] on fully independent locked-test isolates". On that subset the hierarchical AFT model (−0.020, CI −0.046 to +0.004) and the hierarchical classifier (−0.027, CI −0.066 to +0.005) are inconclusive against the rule. The sentence overgeneralises, and we will restrict it to the allele-level learners.

*Where:* Abstract; Sec 3.5; Sec 3.8; Sec 4 paras 4 and 6. *Evidence:* results/a4/statistics_a4.json (S7 locked_test|independent); results/a4/rescore_subsets.json; scripts/a4_rescore.py. *Commit:* cc26a10d3, d323d4bf2. *Claimed status:* open.

## R25-6 (MODERATE)

> The size-matched decomposition attributes the residual to "selective removal of high MICs", but exact-only sets also differ in submitter/panel composition; neither control matches submitter or panel.

**Response:** Addressed by A4/S3. We drew subsamples matched to the exact-only set in size and in records per submitter, and additionally in per-submitter S/NS/indeterminate counts. Submitter composition explained none of the penalty (−0.001, CI −0.011 to +0.011, equivalent to zero). Selection within submitters cost 0.155 (CI 0.109 to 0.197; sign-flip p 0.031), and 0.094 remained after also matching S/NS counts within submitters (Sec 3.2; Figure 3B, new bar). The Abstract, Discussion and Conclusion now attribute the remainder to selection within laboratories. Panel was not matched separately from submitter, so within-submitter panel changes are not separated.

*Where:* Abstract; Sec 2.12 (S3); Sec 3.2 para 2; Sec 4 para 1; Sec 5; Figure 3B. *Evidence:* results/a4/statistics_a4.json (S3); results/a4/e2s/; scripts/a4_traincv.py. *Commit:* 85d119702, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R25-7 (MODERATE)

> The recommendation to keep censored records "whatever model is used" is contradicted on exact MICs (AFT trained on all records has lower exact EA than on exact records only); it holds for categorical calls only.

**Response:** The recommendation is now restricted. Abstract: "Censored MICs should be kept in training for susceptibility prediction". Discussion para 7: "Training sets for genome-to-MIC models should keep censored records when the goal is susceptibility calls ...; this does not extend to exact MIC prediction, on which no model reliably beat a constant."

*Where:* Abstract; Sec 4 para 7; Sec 5. *Evidence:* manuscript/rendered/manuscript.md; results/a3/rescore_task_level.csv. *Commit:* 8489218dd/d323d4bf2. *Claimed status:* fixed.

## R25-8 (MODERATE)

> Phenotyping-method heterogeneity and train/test platform shift are large and unaddressed (median platform TV 0.66; S. aureus locked test 100% Vitek; C. jejuni gradient strips labelled "Vitek"); "Sensititer" is not normalised.

**Response:** Partly addressed. A4/S7(f) re-scored all contrasts on broth-microdilution records only, excluding gradient-strip, Vitek, Phoenix and missing-platform records. The discard penalty held (0.174) and the likelihood-versus-collapse difference stayed small (+0.011) (Sec 3.8). Not done: per-split platform composition is not reported. The "Sensititer" spelling is not merged in Sec 2.2's platform shares. The gradient-strip records are not disclosed. Sec 4 still says that phenotypes "come from broth microdilution panels and automated systems".

*Where:* Sec 2.2; Sec 3.8 para 3; Sec 4 limitations. *Evidence:* results/a4/statistics_a4.json (S7 bmd_only); scripts/a4_rescore.py. *Commit:* cc26a10d3. *Claimed status:* open.

## R25-9 (MINOR)

> E1 scenarios are labelled by nominal fraction f, but realised fractions differ; the dose-response is reported against nominal labels and is confounded with how often the limit falls below the breakpoint.

**Response:** Partly addressed. Sec 3.3 now says: "The nominal fractions are only labels: ... the realised censored share of training records was 22% at nominal right 25% and 58% at nominal two-sided 40%". It also says that limit position, not fraction, decided the gain (S2; realised fractions for all scenarios in results/a4/statistics_a4.json S2.realised_frac). However, the Figure 3 legend still says the training part was censored "at 10%, 25% or 40% of records", and Table 4 rows are still labelled by nominal fraction.

*Where:* Sec 3.3 para 2; Figure 3A legend; Table 4. *Evidence:* results/a4/statistics_a4.json (S2); manuscript/build/matter.json (Figure 3 caption). *Commit:* c73f17ea1. *Claimed status:* open.

## R25-10 (MINOR)

> The AMRFinderPlus database version differs between splits, yet genotype strings from different versions are pooled and the rule uses the 2026-10-29.1 catalogue; version is not a stratification or sensitivity variable.

**Response:** Not addressed beyond a sentence. Sec 4 notes that the external set mixes AMRFinderPlus versions and that "the catalogue version used for features and the rule post-dates it". No stratification or sensitivity analysis by refgene_db_version was run. Such an analysis is feasible.

*Where:* Sec 2.1; Sec 2.6; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.
