# HANDOFF
## Done
- C.1 init; Phase 0 complete: journal = Frontiers in Microbiology (JIF 5.8, Q1 MICROBIOLOGY, measured median sub→acc 57 d, n=361). See journal_selection/selected_journal.md.
- D.6 author guidelines: journal_selection/author_guidelines.md; Word template in manuscript/template/.
## Running
- nothing
## Next three actions
1. E.1: landscape searches (scripts/lit_search.py logs to literature/search_log.csv) across AMR genomics, microbiome, phage, pathogen surveillance, using public NCBI Pathogen Detection / ENA / curatedMetagenomicData.
2. E.2: >=15 candidate directions with score table (literature/candidates.md); E.2b sibling check (STATE/siblings.md).
3. E.3 kill test on top 3; pick topic; push topic to state.json immediately.
## Known problems
- Tag pushes blocked (403) by git proxy: milestone tags recorded in STATE/TAGS.md.
- Live Master Journal List status unverifiable (login). Quartile from JCR mirror, not Clarivate.
- Promising data lead: NCBI Pathogen Detection metadata TSVs (AMR_genotypes, AST_phenotypes, collection date, geo, SNP clusters), e.g. https://ftp.ncbi.nlm.nih.gov/pathogen/Results/Klebsiella/latest_snps/Metadata/ . Key prior art to beat: PLoS Biol 2025 10.1371/journal.pbio.3003539 (population structure confounds ML AMR prediction).
## HUMAN BLOCKERS
- none
