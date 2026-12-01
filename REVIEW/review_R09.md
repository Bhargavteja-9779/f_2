# Review R09: writing, presentation, logic, citations and journal compliance

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology, Original Research)
**Material reviewed:**
- `REVIEW/kit/manuscript.md` and `manuscript.pdf`; all 7 figure PNGs in the kit, plus the committed `figures/Figure7`; Tables 1–5, S1 and S2.
- `manuscript/Final_Manuscript.docx` (end matter, legends, formatting).
- `manuscript/references/*`, `journal_selection/author_guidelines.md`.
- `results/statistics*.json`, `results/mechanism_censoring.json`, `results/dev/iteration1_inner_cv.csv`, `experiments/PREREGISTRATION.md`, and the scripts that produced them.

Scratch files are in `/tmp/reviewer_09/`.

## 1. Summary judgement

The paper is well organised (IMRaD, informative subsection titles) and unusually candid that the preregistered primary comparison was null. Unfortunately that candour does not survive into the abstract, the A1 section, the Discussion, the Conclusion or the title. A pattern runs through the text: non-significant or post hoc results are described as "confirmed", "clear" or "decisive"; means are reported as medians; and the sign convention in Table 2 contradicts both its caption and the text. Several sentences are factually wrong when checked against the authors' own results files. The figures are clean and colour-blind-safe, but they have layout collisions, missing panel letters, an uncited panel, and one figure (6B) whose content contradicts the interpretation in the text. `style_lint.py` (usage: `style_lint.py <manuscript.md|.docx>`) passes on both the kit Markdown and the DOCX: no banned phrases, "significan*" ×4, mean sentence length 28.4 words in the Markdown.

## 2. Issues

### R09-1 MAJOR: Amendment A1 is reported as "confirmed" although its preregistered primary test failed
- **Location:** Abstract ("confirmed on 16 tasks that no model had seen"); §3.6 ("we therefore report it as a confirmed but modest gain"); §4 ("a small, confirmed improvement"); §5 ("were decisive").
- **Evidence:** PREREGISTRATION A1 defines **A1-H1: `aft_hier` > `aft_xgb` on the fresh locked test** as the primary hypothesis. `statistics_A1.json` gives Holm p = 0.0554 (`significant: False`), mean difference 0.031, median 0.017, 11 wins and 4 losses. The external temporal set is also not significant (p = 0.052). The paper rescues the result with the **cluster-disjoint subset** (p = 0.018), which was not the preregistered primary endpoint. The bootstrap CI of that subset's median difference includes zero (−0.001 to +0.055; Table 5), and its mean differs from the full set by only 0.0015. The second hypothesis, A1-H2 against the hierarchical binary classifier, was also not supported for superiority (mean difference −0.004, p = 0.22).
- **Why it matters:** this is outcome switching. In a paper that presents preregistration as its main guarantee of rigour, it is the most damaging writing problem.
- **Fix:** state plainly that A1-H1 was not confirmed (p = 0.055), and present the cluster-disjoint result as a secondary sensitivity analysis. Remove "confirmed" and "decisive" from the abstract, §3.6, §4 and §5.
- **Needs experiment:** no.

### R09-2 MAJOR: the censoring-mechanism analysis is selectively reported and not labelled post hoc
- **Location:** §3.3, Figure 4, Abstract ("gains concentrated in tasks with heavily right-censored MICs"), §4 ("matters for the mechanistic reason it was designed for").
- **Evidence:** `scripts/mechanism_censoring.py` describes itself as an "Exploratory (post hoc) mechanism analysis" whose stated hypothesis concerns **ambiguity-inducing censoring**. For that metric, `mechanism_censoring.json` gives ρ = 0.10, p = 0.46 (main53, v1) and ρ = −0.05, p = 0.87 (fresh16, hier): null results. The manuscript instead reports the second metric, the share of right-censored records (ρ = 0.31, p = 0.025). It does not label the analysis post hoc. It then mixes the two metrics in one sentence: the "35 tasks with at least 10% ambiguity-inducing censoring" (0.052 vs 0.013) is a split on the null metric, given without a test. On the fresh v1 tasks the right-censoring correlation is ρ = 0.27, p = 0.32.
- **Fix:** label §3.3 as exploratory, report both metrics with their p-values (including the null ambiguity result), add a test for the high/low split or remove it, and delete "This is the mechanism the method was designed to address".
- **Needs experiment:** no.

### R09-3 MAJOR: statements in the text that contradict the authors' own results files or tables
Each item was checked against `results/statistics.json`, `results/statistics_A1.json`, `results/dev/iteration1_inner_cv.csv` or the kit tables.
1. §3.2: "median 0.858 balanced accuracy for the edition-specific classifier". 0.858 is `mean_comp` (a **mean**). Table 2 gives the median as 0.887. The sentence also compares a balanced accuracy with a major-error rate, which makes no sense; it is a 72-word sentence.
2. §3.6: "AFT-hier reached a **median** balanced accuracy of 0.827". 0.8268 is `mean_prop`, a mean.
3. **Table 2 sign convention.** The DOCX caption says "differences are AFT minus comparator", but the column holds comparator minus AFT: Majority = −0.405 with AFT winning 51/1. The text reports the primary difference as "+0.000 (95% CI −0.001 to +0.008)"; Table 2 shows "−0.000 [−0.008, +0.001]" for the same comparison. Readers will be confused about which way every CI points.
4. §3.2: "AFT beat the censored-as-exact regression … on balanced accuracy **before correction**" on the external set. Both `statistics.json` and Table 2 give Holm p = 0.019, which is significant **after** correction. The text understates a result that favours the authors, which suggests the text was written before the final statistics.
5. §3.2: "essential agreement by a median of 0.026 **dilution**". Essential agreement is a proportion of isolates, not a number of dilutions.
6. §3.4: AFT was "numerically above a classifier trained on 2026 labels". Table 3 gives a median difference of −0.000 with 5 wins and 6 losses.
7. §3.4: "raw p = 0.039". Table 3 labels the same number `p_holm`.
8. §3.6: "34 of 50 tasks improved". The source has 53 tasks: 34 better, 16 worse, 3 tied. The 0.861→0.870 values are means.
9. §3.6: "11 of 15 tasks" on a set described everywhere as 16 tasks. One task is silently missing from the balanced-accuracy analyses (n = 15), while essential agreement uses 16. This is not explained.
10. §3.2: "26 of 53 tasks improved" omits 21 losses and 6 ties.
11. §3.2: "no method differed from AFT … after correction (all Holm p > 0.3)". The majority baseline did (p < 0.001), and Table 2 lists a regression p of 0.063 in the same block.
12. §4 limitations: "The breakpoint tables for CLSI Enterobacterales begin in 2019–2020". §2.1 says "editions 2011–2026".
- **Fix:** correct each item, regenerate all such sentences from placeholders, and use one statistic (mean or median) consistently and say which.
- **Needs experiment:** no.

### R09-4 MAJOR: claims in the Discussion, Conclusion and title go beyond the evidence
- "carries **calibrated** MICs" (§4) and "a calibrated MIC model" (§4). Expected calibration error is listed as a secondary metric (§2.10) but is **never reported**. No calibration of the predicted MIC distribution, such as coverage of predictive intervals or a PIT histogram, is shown anywhere. Table 2 has a Brier score only.
- "and better when moving to CLSI breakpoints" (§4). That gain is against the classifier left on the **wrong** (EUCAST) edition. Against a classifier retrained for CLSI it is a tie. On the external set, AFT re-thresholded to EUCAST loses to the stale CLSI classifier 4/11 (Table 3), which is not discussed.
- "honest held-out evaluation and a catalogue-aware representation matter more than the choice of loss" and "were decisive" (§4, §5). No analysis compares the effect sizes of evaluation design, representation and loss.
- Title: "transfers across laboratories". The held-out units are 115 **submitter groups** (FDA, USDA, CDC programmes and similar, after merging spellings), not laboratories. The primary laboratory-transfer comparison was null, and the title credits "censoring-aware" for a transfer property that the binary classifiers share equally.
- **Fix:** remove "calibrated" or add calibration results. Restrict the portability claim to "matched retrained classifiers". Delete "decisive". Use a title that states what was found, for example: "Interval-censored MIC models match binary classifiers on held-out submitters and can be re-thresholded across breakpoint editions: a preregistered evaluation on public NCBI data".
- **Needs experiment:** only if calibration is to be claimed (compute ECE and predictive-interval coverage from existing predictions).

### R09-5 MAJOR: Figure 6B contradicts the text's interpretability claim and points to lineage or co-resistance confounding
- **Location:** §3.6 ("the gain came with an interpretable structure"); Figure 6B.
- **Evidence:** in the one example shown (K. pneumoniae–levofloxacin), 5 of the 8 top features are not fluoroquinolone determinants: class PHENICOL, subclass CHLORAMPHENICOL, allele blaTEM-1, subclass GENTAMICIN and subclass AMIKACIN. Their combined mean |SHAP| is comparable to that of qnrB. These are markers of multidrug-resistance plasmids or lineages. This is patterns F3 and B1 in the reviewer catalogue.
- **Fix:** discuss this explicitly. Report the fraction of SHAP mass on drug-relevant determinants for every task, not only the top-1 share (63%). Re-run with drug-irrelevant determinants removed as an ablation, and soften the interpretability claim.
- **Needs experiment:** yes (an ablation that removes off-target determinants is cheap).

### R09-6 MODERATE: inconsistent terminology and undefined labels
- "Laboratories" (27 uses) and "submitter groups" (7) are used interchangeably. They are different things, and the difference matters for the generalisation claim.
- "Eight species" (Abstract, §3.1, Table 1) versus "eight taxonomic groups" (§2.1). §2.1 lists Enterobacter hormaechei and Shigella, which are absent from Table 1, while Table 1 splits Campylobacter into two species. The reader cannot reconcile the two lists.
- "RQ2" and "RQ4" are used (§3.2) but no research questions are stated anywhere in the manuscript. "v1", "A1", "AFT-hier" and "A1H1/A1H2" (Tables 4–5, Figure 3) are internal project labels. Table S2 uses raw code identifiers (`abl_aft_drop_censored`, task names with underscores).
- "Abstention" and "indeterminate" records (§2.4) are excluded from the metrics, but their numbers per task and method are never given.
- **Fix:** define "submitter group" once and use it throughout. State RQ1–RQ4 at the end of the Introduction. Replace code names in all tables, and reconcile the taxa lists.

### R09-7 MODERATE: gaps and inconsistencies in Methods and reporting
- §2.8 (iv) says "censored values set to their limit" and then sets "> x as 2x", which is not the limit.
- §2.4 explains the CLSI "≥ R" rule, but the analysis is S versus non-S only, so the R rule is never used. Agents without an S category (for example polymyxins, where the pipeline uses S = 0.0001) are not addressed.
- The preregistered analyses listed in PREREGISTRATION §12 are partly unreported: per-task isolate-bootstrap CIs (computed in `results/task_ci.csv` but absent from the paper), error analysis by submitter, comparison of SHAP effects with Lipworth et al.'s interval-regression effects, memory use and prediction time. Deviations from the preregistration are not listed.
- "Supplementary Methods" (the amendment) is cited but not supplied. There is no Supplementary Material section in the DOCX.
- The EUCAST analyses cover only 21 of 53 tasks, and the manuscript never states this (see R08-2 for the code cause).
- §2.10 says the locked test was "evaluated in a single preregistered release run", while the access log records three resumed invocations.
- Patterns H1 and C2: there is no TRIPOD-style flow diagram from 43,544 records to 30,475 isolates with exclusion counts, and no per-task table of resistant, susceptible and censored counts in the main text (pattern A4). Table 1 is per species only.

### R09-8 MODERATE: figure and table presentation
- **Figure 3:** panel B y-axis labels overlap panel A's win/loss annotations ("26/21" overlaps data points and the label "AFT boosting, determinant features (v1)"). Points beyond ±0.3 are clipped and stack at the axis edge, and the legend does not say so.
- **Figure 1:** "CLSI 2020 · CLSI 2026 · EUCAST 2026" runs outside its box.
- **Figure 5:** no panel letters (A–C), which Frontiers requires. The legend does not say the classifiers marked as "trained on the target edition" are upper references.
- **Figure 6A:** the dashed "susceptible breakpoint" line is drawn at +0.5, between steps 0 and 1, which makes it ambiguous which step is "at the breakpoint". "±4 includes further" is jargon.
- **Figure 2B:** includes a category of "0 distinct lower panel limits", meaning tasks with no left-censored records, which the axis label does not convey.
- **Figure 2C:** omits Campylobacter–ciprofloxacin, which the text names as a leader. Its top bar (K. pneumoniae–polymyxin B, 42%) is an S-category artefact (see R08-6).
- **Figure 7:** the kit version differs from the figure the code produces. In the regenerated figure the legend overlaps the curves.
- **Not cited in the text:** Table 1, Table 4, Table S2, Figure 1 and Figure 4B.
- **Tables:** Table 2 mixes medians (balanced accuracy) with unlabelled summary statistics for VME, ME, Brier and EA (median? mean?). Its "nan" entries should read "n/a". Table 5 has 28 rows and belongs partly in the supplement.

### R09-9 MODERATE: citation accuracy (30 of 30 DOIs checked against Crossref or doi.org)
All 30 DOIs resolve, and first author, title, journal, volume and pages match Crossref. The OSF DOI resolves through doi.org. The problems are in how the citations are used:
- **Nguyen et al. 2018a/2018b.** The text cites "2018a,b". The reference list has Nguyen 2018 (Sci Rep 8:421) and Nguyen **2019** (J Clin Microbiol 57:e01260-18). `cited_dois.txt` maps "2018a" to the 2019 JCM paper. Comparators (iv) and (v) are each attributed to one of these papers, so the attribution is unverifiable as written. Use 2018 and 2019 and check which paper used regression and which used per-MIC classes.
- **Six references are listed but never cited:** Elseifi 2026, Kahlmeter & Turnidge 2023, McDermott 2016, CRyPTIC 2024, VanOeffelen 2021, Weis 2022. Frontiers requires a one-to-one match between citations and references. Weis 2022 (DRIAMS, cross-site validation) and VanOeffelen 2021 (PATRIC AMR data resource) are directly relevant prior work (pattern D3/H3) and should be discussed, not dropped.
- **Tamma et al. 2022** is cited as 2022, but CID volume 77 is the 2023 print issue (online August 2022). Pick one convention.
- **Kim et al. 2022** is a review, cited as an example of a binary classifier.
- "Rohin Paidisetty (2026)" is formatted inconsistently (full given name). Holt 2026 has no volume or article number. Journal names are written in full, whereas the Frontiers Harvard style uses abbreviations. Batisti Biffignandi 2024 lacks its article number (001222).
- **Content claims I could not verify from the record:** Aselstyne et al. 2026 (bioRxiv) for "relabelling changes a noticeable fraction of labels"; Batisti Biffignandi 2024 described as "single laboratory". Please quote the relevant figure from each.

### R09-10 MODERATE: compliance with the Frontiers author guidelines (`journal_selection/author_guidelines.md`)
- No word, figure or table counts on the first page (required).
- The DOCX has no line numbers or page numbers (`lnNumType` absent).
- **No italics anywhere in the DOCX.** Species names (Escherichia coli, Klebsiella pneumoniae…) and gene symbols (blaCTX-M, gyrA, parC, qnrB) are roman, contrary to the nomenclature rule.
- The title contains an abbreviation ("MICs"); the guidelines say to avoid them.
- The Data Availability statement contains the placeholders `[REPOSITORY URL]` and `[Zenodo DOI]`. Author names, affiliations, CRediT contributions and Funding are placeholders.
- The Generative AI statement names "Claude Opus" without a version, and the guidelines require the disclosure in Methods "if applicable". §2.14 does not mention it, although the AI ran the analyses.
- Supplementary Material section missing (see R09-7). Figure legends and table captions appear only in the DOCX, not in the kit Markdown.

### R09-11 MINOR: readability
- Mean sentence length is 28.4 words, and 14 sentences exceed 50 words (the longest, in §3.2, is 72 words). Split them.
- "Honest" appears 3 times as a value judgement ("the honest answer", "honest held-out evaluation") and should be removed.
- The Abstract's "every public NCBI antibiogram that could be linked" overstates coverage: only eight taxa were downloaded.
- The Discussion's first paragraph restates the Results. The Introduction does not state hypotheses.

### R09-12 MINOR: switching between means and medians hides effect sizes
- The primary median paired difference of 0.000 sits alongside mean balanced accuracies of 0.875 (AFT) and 0.836 (regression). The distribution of task differences is heavily zero-inflated with a long positive tail (Figure 3A, Figure 4).
- §3.6 reports mean gains (0.031, 0.051, 0.021), while the preregistered effect size is the median.
- Explain the zero inflation and report both statistics, labelled, in Table 2 and in the text.

## 3. Check against REVIEW/real_reviewer_patterns.md (writing-relevant)

| Pattern | Status |
|---|---|
| H1 TRIPOD reporting | Flow from raw records to analysis set, with exclusions, missing (R09-7) |
| H2 clinical applicability | Appropriately cautious in the last limitations sentence |
| H3 literature and novelty | Novelty stated, but directly relevant cited works (Weis, VanOeffelen) are listed and never discussed (R09-9) |
| H4 jargon | RQ/v1/A1 labels undefined; laboratory vs submitter (R09-6) |
| H5 figure quality | Overlaps, missing panel letters, clipping (R09-8) |
| F1/F2/F3 interpretation | Figure 6B shows off-target determinants; claims overstated (R09-5, R09-4) |
| A2/C2 VME/ME reported | Yes, in Table 2, which is good. ECE promised but missing (R09-4) |
| A4 per-class counts | Per species only, not per task (R09-7) |
| C3 uncertainty | Bootstrap CIs given for differences; per-task CIs computed but unreported (R09-7) |
| D1/D2 rule and null baselines | Present (AMRFinderPlus class rule, majority), which is good |

## 4. Scores and recommendation

| Criterion | Score (1–10) |
|---|---|
| Novelty | 5 |
| Rigour | 5 |
| Statistics | 4 |
| Reproducibility | 6 |
| Clarity | 5 |
| Journal fit | 7 |

**Recommendation: Major revision.** The science may support a modest, honest paper: censoring-aware MIC models are non-inferior and portable across editions. The current text over-sells a failed confirmatory test, contains about a dozen factual misstatements against its own results, and does not meet several mandatory Frontiers formatting requirements.
