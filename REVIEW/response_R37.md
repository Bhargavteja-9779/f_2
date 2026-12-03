# Response to Reviewer R37 (integrity)

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; HEAD 77ad438b6). The review was written against v6. All changes come from amendment A7 (registered at commit e81cefe2c before any A7 run), as summarised in response_R34.md.

Tables and figures were not regenerated for v7. The back-matter placeholders remain for the human authors.

Thank you for this integrity review. Your point on selective reporting (R37-7) was part of the motivation for A7/W4, although the specific omission you identified persists (see below).

Claimed status (for the independent verifier): fixed 3, limitation 2, open 5.

## R37-1 (MAJOR)

> Registered confirmatory hypotheses (RQ2b on bAcc, RQ3) were not supported; the title/abstract story rests on post-hoc, training-only experiments (A3-A6) added after the registered hypotheses failed. Fully disclosed and git-ordered, but the paper is a null registered result reframed around exploratory analyses.

**Response:** v7 now presents itself as such:
- **Title:** "… an exploratory re-analysis".
- **Abstract:** "The study is exploratory: the registered hypotheses on the censored likelihood and on breakpoint editions were not supported, both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards."
- **Section 1 last para:** states the same.
- **Section 5:** opens "In an exploratory re-analysis …, undertaken after the registered hypotheses … had not been supported" and ends "These findings are hypotheses for confirmation on independent data".
- **Sections 3.3 and 3.6:** report the registered RQ2b and RQ3 outcomes as not supported.

*Where:* Title; Abstract; Section 1; Sections 3.3, 3.6; Section 5. *Evidence:* experiments/PREREGISTRATION.md (A7 "Why"). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R37-2 (MAJOR)

> Headline comparisons use test-informed comparators: the AMRFinderPlus rule coding and the hierarchical features were both revised/designed after the first test-set predictions were seen, and both test sets were evaluated before corrections, so the corrected re-analysis is not an independent test. Caps the strength of 'no learner beat the rule' and all feature-gain claims.

**Response:** We cannot undo this, so v7 states it in five places:
- Section 2.6 calls the hierarchical representation "test-informed".
- Section 2.11 calls the corrected rule "a test-informed comparator" and the corrected analysis "not an untouched confirmation".
- Section 3.5 is now headed "No learner was shown to differ from the AMRFinderPlus rule" and reports the coding sensitivity.
- Section 3.7 calls the feature effect "a post hoc, test-informed observation … unconfirmed".
- Section 4 says "the corrected analysis is not a fresh confirmation", and the Discussion does not recommend the hierarchical features.

The Discussion limitation paragraph still says that the corrections "reduced rather than created the advantages of the censoring model". That is accurate for the censoring model, but it is not a statement about the rule.

*Where:* Sections 2.6, 2.11, 3.5, 3.7, 4. *Evidence:* tables/TableS3_v1_to_v2.md; results/a4/statistics_a4.json (S6). *Commit:* 528e3c53d. *Claimed status:* limitation.

## R37-3 (MAJOR)

> Mandatory Frontiers back matter is incomplete and unverified as submitted: Data Availability repository URL and Zenodo DOI are placeholders; Author Contributions and Funding are placeholders; the Generative AI statement leaves model name/version and dates as placeholders and explicitly states that no human verification has yet taken place. Author accountability is not established.

**Response:** This is not resolved. Every item you list remains a placeholder in manuscript/build/matter.json, and only the human authors can complete them. Since v6, AI use has been added to the Acknowledgments and Section 2.13 (eec84501d). That does not establish accountability.

*Where:* Back matter. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* eec84501d. *Claimed status:* open (human authors required).

## R37-4 (MODERATE)

> The central mechanistic claim (interval likelihood helps only when censored readings straddle the breakpoint) is supported only at task level in synthetic re-censoring (species sign-flip p 0.062; species-level CI -0.009 to +0.321 includes zero) and could not be confirmed on real data (A5-H1 not testable; registered A5-H3 rho 0.25 n.s.). The +0.143 figure conveys more certainty than the species-level non-replication warrants.

**Response:** Section 3.3 now qualifies the +0.143 straddling gain in three ways:
- It says that "at the genus level the gain was not established".
- It calls the mechanism "partly true by construction".
- It reports the A5 re-run under the corrected truth: A5-H1 is not testable, with 1 eligible cell in 1 task, and A5-H3 is not shown (ρ 0.27, CI −0.24 to 0.75). It concludes that "the breakpoint-straddling explanation therefore rests on synthetic re-censoring".

The +0.143 figure no longer appears in the Abstract, which describes the gain only qualitatively as "confined to readings straddling the breakpoint, a situation that is rare in these data". With own-tuned configurations, interval − collapse on real data is +0.015 (F5, Holm p 0.477).

*Where:* Abstract; Section 3.3 para 2; Section 4 para 2. *Evidence:* results/a7/a5/statistics_a5.json; results/a7/statistics_a7.json (F.F5). *Commit:* eec84501d, 528e3c53d. *Claimed status:* fixed.

## R37-5 (MODERATE)

> Per-task per-class sample sizes (resistant/susceptible/censored counts) are not tabulated despite being standard for this field and present in the results files; only per-species bAcc (TableS4) and the minority>=5% selection rule are given.

**Response:** Not addressed. No per-task class-count table was added. Table 1 is per species, and Table S2 gives only the AFT test n per task.

*Where:* Tables 1, S2, S4. *Claimed status:* open.

## R37-6 (MODERATE)

> Key novelty/foil citation Shuaibu 2026 (Zenodo 10.5281/zenodo.23279195) is a non-peer-reviewed deposit whose content and independence from the authors could not be verified (DataCite/Zenodo metadata unreachable; doi.org only 302-resolves). The paper leans on it to establish novelty and as the position it 'reconciles/narrows'.

**Response:** v7 relies less on this deposit:
- Section 1 describes it explicitly as "a recent non-peer-reviewed deposit".
- Novelty is now positioned mainly against peer-reviewed work, including the newly cited Kulkarni et al. (2026), Lipworth et al. (2025) and Batisti Biffignandi et al. (2024).
- The Discussion uses Shuaibu (2026) only for the point about scoring by held-out interval log-likelihood.

The deposit's content and independence still need to be confirmed by the human authors (manuscript/AUTHOR_VERIFICATION_CHECKLIST.md, item C). v7 states its non-peer-reviewed status honestly.

*Where:* Section 1 para 3; Section 4 para 2; References. *Evidence:* manuscript/references/references.md; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* 5fa169941, de82003d6. *Claimed status:* limitation.

## R37-7 (MODERATE)

> Selective reporting in the A5 exploratory relaxation: statistics_a5.json D14 records H3 Spearman rho 0.33 (95% CI 0.07-0.75) coded 'supported' and H2 'inconclusive', but the manuscript reports only the +0.087 straddling gain and the registered rho 0.25, omitting the exploratory correlation result.

**Response:** Still open. A5 was re-run under the corrected truth (results/a7/a5/statistics_a5.json). In its D14 exploratory relaxation:
- H3 is ρ 0.34 (CI 0.05 to 0.75), coded "supported (rho > 0)".
- H2 is equivalent.
- The straddling cells give +0.071 (4 cells, 4 tasks, 1 species).

Section 3.3 reports the registered H3 (ρ 0.27, not shown) and the exploratory straddling mean (+0.071), but it still omits the exploratory H3 correlation. Its "three eligible straddling cells" does not match the 4 cells in the D14 block.

*Where:* Section 3.3 para 2. *Evidence:* results/a7/a5/statistics_a5.json (D14_exploratory_min3folds); results/a7/a5/cell_level_D14.csv. *Commit:* eec84501d. *Claimed status:* open.

## R37-8 (MINOR)

> AMRFinderPlus tool and catalogue versions (4.2.5/4.2.7; DB 2025-12-03.1 to 2026-08-07.1; catalogue 2026-10-29.1) appear only in data/DATASETS.md, not in Methods 2.13; reviewers of this field expect them in-text.

**Response:** Partly addressed. Section 2.1 gives the catalogue version (2026-10-29.1), and Section 2.2 says that genotypes were called with 6 AMRFinderPlus database versions that differ between splits. The tool versions (4.2.5/4.2.7) and the database version range are still not given in the Methods.

*Where:* Sections 2.1, 2.2, 2.13. *Evidence:* data/DATASETS.md. *Claimed status:* open.

## R37-9 (MINOR)

> External set is defined by submission date, but most isolates were collected earlier (disclosed), so it tests new laboratories/countries/AMRFinder versions more than temporal drift; 'external/temporal' framing should be softened consistently.

**Response:** The text now uses "external set" throughout. "Temporal" appears only once, in Section 4, which says that the set "combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change". The Abstract says "later submissions". The results-file keys keep the name "external_temporal", but that name does not appear in the manuscript.

*Where:* Abstract; Section 2.5; Section 4. *Commit:* 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R37-10 (MINOR)

> Dense amendment/deviation bookkeeping (A1-A6, D1-D14, E1-E9, S1-S8, T1-T2) makes the Methods and Results very hard to follow; a single timeline figure/table and a glossary of experiment codes are needed.

**Response:** Not addressed. No timeline figure or table and no glossary was added, and A7 adds the codes V1–V3 and W0–W4 (the latter mostly in the registration, not the text).

*Where:* Sections 2.11–2.12; Section 3. *Claimed status:* open.
