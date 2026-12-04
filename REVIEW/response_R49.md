# Response to Reviewer R49 (data and domain)

Manuscript version answered: HEAD 1ee337b3d (cycle-5 commits 5cdeeb1ff, 933ee27b3, 1b9853be9, d4abbb48e, 77ed06c8d). Quotations are from manuscript/rendered/manuscript.md and manuscript/build/matter.json. Statuses were checked against the current files and code; the authors do not close issues. No data, code or labels were changed in response to R49; all changes are text disclosures and sensitivity analyses on stored predictions.

Claimed status: fixed 1, limitation 7, open 8 (1 of the open items is HUMAN-only).

## R49-1 (FATAL) No human verification; Data Availability, Author Contributions, Funding and AI model name are placeholders; no human author; data not deposited

**Response:** Not addressed; human-only (as R46-1 to R46-4). matter.json still contains "[AUTHORS: insert exact model name and version]", "[date]", "Until this sentence is completed by the authors, no human verification has taken place", "[REPOSITORY URL]", "[Zenodo DOI]", the CRediT and Funding templates, and placeholder authors.

*Where:* back matter; title page. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open (HUMAN).

## R49-2 (MAJOR) Independent-subset AFT − rule (−0.046) is fragile (Staphylococcus tie, small classes, one lab per genus)

**Response:** Partly disclosed (commit 5cdeeb1ff); the requested restriction to tasks with ≥10 isolates per class was not run. Sec 3.5 para 2: "the genus mean was below zero in 6 of 6 genera (in Staphylococcus by a negligible amount, so level with the rule; counting it as a tie, the exact sign-flip p over the other 5 genera was 0.062, the smallest attainable)"; "These subset and threshold analyses lie outside the correction family and are not adjusted for multiplicity"; the external independent isolates do not replicate it (−0.036, −0.102 to +0.029); and the CLSI non-automated stratum gives −0.056 (CI −0.149 to +0.037), not established. Discussion para 4: "this subset analysis lies outside the correction family and needs confirmation"; practice hypothesis 3 is phrased as a hypothesis ("learned models may match catalogue rules only on isolates related to their training data"). Discussion limitations state that external Campylobacter and Salmonella each come from a single submitter. Not disclosed: 19/44 tasks with <10 isolates in a class, the ≥10-per-class result (5 genera, sign-flip p 0.0625), and that the locked independent data of several genera come from one laboratory each.

*Where:* Abstract; Sec 3.5 para 2; Discussion paras 4–6. *Evidence:* results/a7/c5_independent_strata.json. *Claimed status:* limitation.

## R49-3 (MAJOR) Independent subset is a different domain; relatedness interpretation not identified

**Response:** The confound cannot be removed with these data; it is now reported and the interpretation withdrawn (commit 5cdeeb1ff). Sec 3.5 para 2: "The independent isolates were, however, a different testing domain: 57% of their locked-test records were tested under EUCAST and 52% on automated systems, against 4% and 1% for related isolates; 12% against 88% came from the USA, and 12% against 53% were genotyped with the most common AMRFinderPlus database version. Within CLSI-tested records from non-automated methods, the difference was −0.056 (CI −0.149 to +0.037; 32 tasks, 3 genera), similar in size but not established, so independence of training cannot be separated from laboratory, country, testing standard and genotyping version." Abstract: "the independent isolates came mostly from laboratories outside the USA using EUCAST or automated testing, so this gap cannot be attributed to independence alone." Discussion limitations describe the external set's EUCAST (66%) and automated (53%) shares. Not reported: locked-test AFT bAcc by testing standard (0.786 EUCAST vs 0.931 CLSI). Discussion para 4 still says the result "suggests that the learners' parity rests on isolates related to training".

*Where:* Abstract; Sec 2.5; Sec 3.5 para 2; Discussion. *Evidence:* results/a7/c5_independent_strata.json (composition, strata); scripts/c5_independent_strata.py. *Claimed status:* limitation.

## R49-4 (MAJOR) Salmonella gentamicin and cefoxitin labelled with Enterobacterales breakpoints contrary to CLSI

**Response:** Disclosed with a sensitivity analysis (commit 1b9853be9); the tasks and the breakpoint lookup (src/bpdrift/breakpoints.py) are unchanged. Sec 2.4: "For Salmonella, CLSI states that aminoglycosides and first- and second-generation cephalosporins and cephamycins may appear active in vitro but are not clinically effective; the gentamicin and cefoxitin tasks nevertheless used the Enterobacterales breakpoints, so they measure prediction of an in-vitro category rather than of a reportable result. Without these two tasks the discard penalty on the locked test was 0.187 (CI 0.059 to 0.314) instead of 0.170, and the AFT model minus the rule +0.000 instead of −0.002." The sensitivity covers F1–F4 (results/a7/c5_salmonella_sens.json); VME statements were not re-run without the two tasks.

*Where:* Sec 2.4. *Evidence:* results/a7/c5_salmonella_sens.json; scripts/c5_salmonella_sens.py. *Claimed status:* limitation.

## R49-5 (MAJOR) Categorical truth missing not at random where panels start above revised breakpoints

**Response:** Disclosed (commit d4abbb48e); task eligibility and labels unchanged. Discussion limitations: "Categorical labels were selective in a few tasks: in 4 of 53 tasks at least 30% of training records had no CLSI 2026 category because their interval spanned the breakpoint (up to 67% for Escherichia coli with levofloxacin, where 89% of the categorised records were non-susceptible while the uncategorised ones with a deposited category were all deposited as susceptible), so in these tasks the binary models learned from a subset enriched for one category." Sec 2.4 states that indeterminate records are excluded from categorical metrics. Not disclosed: the external-set indeterminate shares for amoxicillin–clavulanate (95%/99%), that task eligibility counted records rather than labels (Sec 2.5 still "at least 500 records"), and a sensitivity analysis without the affected tasks.

*Where:* Discussion limitations; Sec 2.4. *Evidence:* results/a7/c5_data_audit.json (indeterminate); scripts/c5_data_audit.py. *Claimed status:* limitation.

## R49-6 (MAJOR) Unreported genotyping-pipeline shift between splits; determinant count encodes the pipeline

**Response:** Disclosed (commit d4abbb48e); genomes were not re-genotyped. Discussion limitations: "The genotyping pipeline also differed between splits: AMRFinderPlus 4.2.5 had genotyped 29% of training isolates, 50% of locked-test isolates and 1% of external isolates, and genomes were not re-genotyped with one version, so features that count determinants partly encode the pipeline." Sec 2.2: genotypes "had been called with 6 AMRFinderPlus database versions, which differ between splits; we used the deposited calls and did not re-genotype". Sec 3.6 notes the determinant count was a top-10 feature in 45 tasks. Not disclosed: the NUCLEOTIDE-only analysis mode shares and its higher token counts; no model without the count feature was fitted.

*Where:* Sec 2.2; Sec 3.5 para 2; Sec 3.6 para 3; Discussion limitations. *Evidence:* results/a7/c5_data_audit.json (pipeline). *Claimed status:* limitation.

## Moderate and minor issues

- **R49-7 (MODERATE)** fixed: Sec 3.2 para 3 "In 22 of 53 tasks at least one exact-only training fold held fewer than ten records of one category ... so much of the penalty may reflect the loss of determinate category labels rather than anything specific to modelling censoring"; Abstract calls the 0.17 "a large difference not established at the genus level". Leave-one-genus-out not reported.
- **R49-8 (MODERATE)** open: CV folds still grouped by raw submitter (Sec 2.8; src/bpdrift/experiment.py inner_folds); clonal leakage within CV not disclosed.
- **R49-9 (MODERATE)** open: src/bpdrift/interpret.py parse_mic still maps "<x" to (0, x/2]; not disclosed.
- **R49-10 (MINOR)** open: "x/1" combination strings and reversed TMP-SMX strings not corrected or disclosed.
- **R49-11 (MINOR)** open: Sec 2.2 still describes off-dilution QC as removing lost decimal points; gradient-strip half-steps not addressed.
- **R49-12 (MODERATE)** limitation: Sec 2.10 discloses genus-equal weighting and Staphylococcus degeneracy, Table 8 adds task-weighted means; Sec 3.2 says lab bootstrap is "degenerate for Staphylococcus"; Discussion: external Campylobacter/Salmonella from single submitters. Event-weighted inference and leave-one-genus-out for all contrasts not run.
- **R49-13 (MODERATE)** open: no per-task S/NS/indeterminate/exact count table.
- **R49-14 (MODERATE)** open: VME/ME and acceptance counts now re-scored under corrected truth (Sec 3.5); portability disclosed as superseded (Sec 2.4, 3.6); but the human vs non-human subgroup (0.853 vs 0.930, Sec 3.6) is still from subgroup_human_v2 and not labelled superseded.
- **R49-15 (MINOR)** limitation: Discussion limitations list "comparison with published tools such as ResFinder or k-mer MIC models" as not run; rule is test-informed (Sec 2.12); A8 training-tuned rule control reported (Sec 3.5).
- **R49-16 (MINOR)** open: data/DATASETS.md and data/LEAKAGE_AUDIT.md unchanged.
