# LOG (append-only)
- 2026-11-29T21:23:27Z session 1: C.0 found no branches with STATE/state.json (empty repo) -> new project. C.1 initialised.
- 2026-11-29T21:40:06Z D.2: JCR mirror lookup (wos-journal.info) for 51 journals; JIF cross-checked against Frontiers homepages (all match). Energy Research discontinued in WoS.
- 2026-11-29T21:40:06Z D.3: timeline sampling running (article-page Received/Accepted, Original Research, 12-month window).
- 2026-11-29T21:59:12Z D.3–D.6 done: timelines for 25 Q1 journals (n≥80 each; n≥300 for top 3); scoring; selected Frontiers in Microbiology; author guidelines extracted; Word template saved.
- 2026-11-29T22:03:26Z E.1–E.3: landscape searches logged; 17 candidates scored; kill test → C1 (breakpoint drift). Antibiogram download running.
- 2026-11-30T04:39:46Z Empirical check C1: 254,990 interpretable MIC records (26,696 isolates); 2.6% deposited calls disagree with current edition; affected pairs 5–48% (scripts/empirical_check.py). Condition satisfied. PD genotype download started.
- 2026-11-30T04:43:14Z Genotypes linked: 32,041 isolates (8 taxgroups, PD versions in data/derived/pd_versions.json). Censoring: 58.4% of 431,961 genome-linked MIC records; up to 10 distinct lower panel limits per drug.
- 2026-11-30T04:45:40Z E.4 matrix (53 verified papers) + synthesis; E.5 novelty map written.
- 2026-11-30T04:51:33Z F.4 leakage audit generated (within-species submitter overlap 0; PDS cluster overlap locked_test 51.5%, external 14.9% → sensitivity analyses).
