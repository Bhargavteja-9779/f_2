# Response to reviewer R01 (Domain (clinical microbiology))

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 6, Acknowledged as limitation: 2, Disagree: 0, Open (not addressed): 2

## R01-1 (FATAL)

> **Reviewer:** EUCAST 'I' (susceptible increased exposure) pooled with R as non-susceptible; wild-type Campylobacter/Acinetobacter/P. aeruginosa called NS; drives EUCAST disagreement (80% Campylobacter cipro) and portability results

**Response:** The main error is fixed; one sentence in the audit section still needs correcting.
- Done: EUCAST I (susceptible, increased exposure) is now negative, and the EUCAST positive class is R (MIC > R breakpoint). Code: src/bpdrift/experiment.py truth_ns and src/bpdrift/models.py PredBundle.p_ns. Section 2.4 now reads: "Under EUCAST, the positive class is resistant (MIC > R), and 'susceptible, increased exposure' is counted on the susceptible side." Amendment A2 correction (3).
- Done: all EUCAST metrics and the RQ3 portability analysis were recomputed (Section 3.6, Table 5, Figure 5). RQ3 is now reported as not supported. The EUCAST→CLSI comparison that the reviewer singled out is −0.008, Holm p = 0.87.
- Not yet done: three-category categorical agreement with minor errors.
- Open: the Campylobacter audit statement. Section 3.1 still lists "48% for Campylobacter jejuni and ciprofloxacin (Figure 2C)" among pairs "where breakpoints had been revised". That figure pools deposited EUCAST calls: in results/audit_rq1_by_task.csv the CLSI 2026 disagreement is 0.005 and the EUCAST 2026 disagreement is 0.794. scripts/audit_rq1.py still counts a deposited EUCAST S that is re-categorised I as a disagreement and as an "S flip". Figure 2C shows CLSI calls only. The sentence and the audit's EUCAST handling still need correcting.

**Where:** Section 2.4; src/bpdrift/experiment.py truth_ns; src/bpdrift/models.py PredBundle.p_ns; Section 3.6, Table 5, Figure 5; Section 3.1

**Claimed status:** Fixed

## R01-2 (MAJOR)

> **Reviewer:** Breakpoint lookup drops EUCAST 'Non-meningitis'/'Intravenous' rows so EUCAST cipro/ceftriaxone/meropenem/ampicillin for Enterobacterales are treated as absent; biased 18-task EUCAST subset

**Response:** Done. src/bpdrift/breakpoints.py lookup now keeps EUCAST rows labelled Non-meningitis (and similar) or Intravenous. It prefers unlabelled rows, then non-meningitis, then intravenous, and never uses meningitis, UTI or oral rows (Amendment A2 correction (4)). Section 2.4 states: "Breakpoints were taken at the most specific organism level available for systemic, non-urinary infection, including EUCAST rows labelled for non-meningitis or intravenous use." The CLSI-versus-EUCAST portability set grew from 18 to 33 tasks (Section 2.10; Table 5). We have not added the requested supplementary table of the breakpoint used for each task and edition.

**Where:** src/bpdrift/breakpoints.py lookup (site preference); Section 2.4; Section 2.10 (33 CLSI-vs-EUCAST tasks)

**Claimed status:** Fixed

## R01-3 (FATAL)

> **Reviewer:** Essential agreement credits any prediction beyond censored limits; on exact MICs AFT pooled EA 0.822 = majority 0.820 < regression 0.899; preregistered exact-only EA omitted; 'calibrated MICs' claim unsupported

**Response:** Done. Section 2.9 now defines both preregistered EA versions and states that interval-aware EA counts "any prediction beyond a censoring limit" as agreeing with a censored reading. Section 3.3 ("Which MIC model looks best depends on the essential-agreement definition") reports that the AFT model was worse on exact EA: "−0.146 (8/44 tasks; Holm p < 0.001), with median exact EA 0.613 against 0.776". Section 3.3 also describes the interval-aware gain as "partly a property of the metric", and Figure 3 and Table 2 show both versions. The Abstract reports the trade-off, and the claim of "calibrated MICs" is gone. Section 4 (paragraph 2) recommends always reporting exact-only EA. We have not added ISO-style bias, exact-match agreement or predictive-interval coverage.

**Where:** Section 2.9 (two EA definitions); Section 3.3; Table 2 (EA_interval_median, EA_exact_median); Figure 3; Abstract; Section 4 para 2

**Claimed status:** Fixed

## R01-4 (MAJOR)

> **Reviewer:** VME/ME non-standard (I/SDD counted as VME); median VME 9%, only 4/50 tasks meet FDA VME<=1.5% & ME<=3%; not acknowledged

**Response:** Done, with gaps. src/bpdrift/experiment.py evaluate now computes vme_std = R called S among R isolates and me_std = S called R among S isolates, on the three-category truth. Section 2.9 defines them this way and cites Humphries et al. 2018. Table 2 gives pooled VME and ME and the number of tasks meeting VME ≤ 1.5% and ME ≤ 3%. Section 3.4 reports that "Only 5 of 53 tasks met conventional acceptance limits ... with the AFT model, and 8 with the rule", and Figure 6B draws the acceptance limits. Section 4 (paragraph 4) states that "none of the methods approached the acceptance limits used for phenotypic susceptibility tests ... in more than a handful of tasks", and that the results are "retrospective, in silico". Minor-error rates, categorical agreement and per-task exact binomial CIs are not reported.

**Where:** Section 2.9 (VME/ME definition); Table 2 (VME_pooled, ME_pooled, tasks_VME_le_1_5_and_ME_le_3); Section 3.4 para 2; Figure 6B; Section 4 para 4

**Claimed status:** Fixed

## R01-5 (MAJOR)

> **Reviewer:** AMRFinderPlus rule counts intrinsic genes (blaEC, blaOXA-51, blaADC, oqxAB) giving specificity ~0 in several tasks; cefoxitin rule counts ESBLs; error analysis and 'unseen allele' motivation inherit flaw

**Response:** Done for intrinsic genes; partly open for the rest.
- Done: src/bpdrift/rules.py now maps blaEC, blaADC, blaPDC, oqxA/B/R and the OXA-51 and OXA-50 families to "INTRINSIC", so the rule does not count them. The hierarchical R:rule_hit column uses the same logic (src/bpdrift/hierfeat.py). This is Amendment A2 correction (5), and Section 2.7 describes it.
- Consequence: the corrected rule is now the strongest comparator, with mean bAcc 0.889 and the lowest pooled VME, 0.036 (Section 3.4, Table 2, Table 4). Section 4 (paragraph 4) states that the v1 rule "was a weak comparator".
- Error analysis: Section 3.7 is recomputed with the corrected relevance flag.
- Not done: cefoxitin still uses the CEPHALOSPORIN/CARBAPENEM keys (rules.py, line 15), so CTX-M ESBLs still trigger a cefoxitin call. blaSHV/LEN/OKP are not excluded. There is no ResFinder/PointFinder comparison, and the unseen-allele figure is not split into acquired and intrinsic genes.

**Where:** src/bpdrift/rules.py (INTRINSIC_FAMILIES, INTRINSIC_PRODUCT_PATTERNS, token_subclass); src/bpdrift/hierfeat.py R:rule_hit; Section 2.7; Section 3.4; Section 3.7

**Claimed status:** Fixed

## R01-6 (MAJOR)

> **Reviewer:** Clinically invalid labels: Salmonella gentamicin/cefoxitin/amox-clav; S. aureus clindamycin ignores inducible (D-test) resistance (128/133 erm+ MIC-S deposited R); human breakpoints on animal/food isolates; polymyxin S-category removal counted as drift

**Response:** Partly addressed; open.
(a) Not addressed. Salmonella gentamicin, cefoxitin and amoxicillin–clavulanate are still among the 53 tasks (data/splits/task_selection.csv), and the manuscript does not mention the CLSI reporting restriction for them.
(b) Acknowledged as a limitation, not relabelled. Section 4 (paragraph 5) says "some tasks have clinically imperfect labels, such as clindamycin in S. aureus without inducible-resistance testing".
(c) Acknowledged as a limitation. Section 4 (paragraph 5): "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference (Kahlmeter and Turnidge, 2023)". Section 3.7 adds a human-source subgroup (median bAcc 0.853 for AFT and 0.890 for the rule, 40 tasks, vs 0.930 and 0.930). No ECOFF analysis was done.
(d) Explained in the text but still counted. Section 3.1 states that "for colistin and polymyxin B the current CLSI edition has no susceptible category, so every historical susceptible call disagrees", and the Figure 2 caption says the same. These calls are still included in the 2.8% audit figure.
The disagreement is not broken down by cause. Section 3.1 says only that "The audit cannot separate breakpoint drift from laboratory or deposition error".

**Where:** Section 4 para 5 (limitations); Section 3.1; Section 3.7 para 2; data/splits/task_selection.csv

**Claimed status:** Open (not addressed)

## R01-7 (MODERATE)

> **Reviewer:** Five AMRFinderPlus DB versions confounded with submission era/species; hierarchy from a different DB release

**Response:** Not fixed by re-analysis; acknowledged in part. We did not re-annotate genomes with one pinned database, and we did not stratify results by refgene_db_version. Section 4 (paragraph 5) states that the external set "combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change", and that "all determinant-based methods inherit" the gaps of the AMRFinderPlus call. Section 2.1 gives the catalogue version used for the hierarchy (2026-10-29.1). The mismatch between that version and the call versions is not quantified, and the Data Availability statement does not pin AMRFinderPlus versions.

**Where:** Section 4 para 5 ('combines new laboratories, countries and AMRFinderPlus versions'; 'The genotype is the AMRFinderPlus call ... all determinant-based methods inherit its gaps'); Section 2.1

**Claimed status:** Acknowledged as limitation

## R01-8 (MODERATE)

> **Reviewer:** No ST/lineage hold-out; test labs resemble training; lineage-specific intrinsic alleles available as features

**Response:** Not addressed by new evaluation; acknowledged as a limitation. No ST or lineage hold-out was run. Section 2.5 now reports that "64% of locked-test isolates belong to a BioProject that also has training isolates of the same species, against 1.8% of external isolates". Section 4 (paragraph 5) states that "52% share a SNP cluster, so the locked test resembles internal validation more than its name suggests" and identifies the external set as the more independent test. Section 3.7 adds results by source (human vs animal/food/environment) and by held-out submitter (Supplementary Table S5). Section 3.7 (paragraph 3) also notes that non-drug-relevant SHAP mass may reflect "markers of co-resistance or lineage".

**Where:** Section 2.5 (BioProject overlap); Section 4 para 5; Section 3.7 para 2 (human-source subgroup, per-submitter spread)

**Claimed status:** Acknowledged as limitation

## R01-9 (MODERATE)

> **Reviewer:** Portability evidence limited (11 tasks, non-significant) and not evaluated on isolates whose category changed; abstract overstates

**Response:** Done for the framing; the requested extra analysis was not run. The Abstract now says re-reading one MIC model under three editions "was non-inferior to classifiers retrained for each edition but not better than classifiers left on the old edition". Section 3.6 reports "RQ3 was therefore not supported", with all three Holm p ≥ 0.10. Section 4 (paragraph 4) describes breakpoint portability as "of little practical value on these data". We have not run the analysis restricted to isolates whose category changed between editions.

**Where:** Abstract; Section 3.6; Table 5; Figure 5; Section 4 para 4

**Claimed status:** Fixed

## R01-10 (MINOR)

> **Reviewer:** Gradient-strip rounding, SXT EUCAST variant, Shigella pooling, SDD handling, mechanism check, gene italics

**Response:** Partly addressed.
- Done: Section 2.4 now states that SDD is counted as non-susceptible.
- Done: Section 2.2 states that values more than 0.15 log2 units from the doubling series are removed (1,515 records). No separate rounding rule for gradient strips is stated.
- Partly done: Section 3.7 (paragraph 3) gives the share of SHAP mass on drug-relevant determinants, but there is no named ESBL/AmpC or gyrA/parC mechanism check.
- Not done: the EUCAST trimethoprim–sulfamethoxazole variant was not checked, the number of Shigella isolates is not given (Section 2.1 still says "E. coli/Shigella"), and gene and species names are not italicised in the rendered text.

**Where:** Section 2.2 (off-series QC); Section 2.4 (SDD counted non-susceptible); Section 3.7 para 3 (SHAP share on drug-relevant determinants)

**Claimed status:** Open (not addressed)
