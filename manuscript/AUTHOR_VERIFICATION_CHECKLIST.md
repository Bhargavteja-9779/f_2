# Author verification checklist (must be completed by the human authors before submission)

This manuscript was produced by an autonomous AI research agent. Frontiers' policy holds the human authors fully accountable, and AI tools cannot be authors. Tick every item personally; do not delegate it back to the agent.

## A. Placeholders only you can fill
- [ ] Author names, affiliations, corresponding author and e-mail (`manuscript/build/matter.json` → `front`).
- [ ] Author names, affiliations, corresponding author and Author Contributions (CRediT roles): to be filled by the authors at submission (decision 2026-12-03). Funding (none) and Conflict of Interest (none) are filled as instructed by the authors.
- [ ] Repository URL and Zenodo DOI in the Data Availability Statement (create the Zenodo archive of this repository first).
- [ ] Generative AI statement: insert the exact model name and version used (from the session records), the end date, and confirm (remove the bracket from) the verification sentence, which is true only once you have completed this checklist. Also mention AI use in the Acknowledgements if your institution requires it.
- [ ] Suggested reviewers in the cover letter: real people without conflicts of interest.

## B. Scientific content
- [ ] Read the whole manuscript and supplementary material; you must be able to defend every claim.
- [ ] Read `experiments/PREREGISTRATION.md` (protocol, deviations D1–D8, amendments A1 and A2) and confirm that the manuscript's description of the study history (Section 2.11) is accurate and complete.
- [ ] Confirm the test-set access counts in Section 2.11 against `results/test_access_log.csv`.
- [ ] Re-run `make analysis` and `make paper` in a clean environment (README) and check that tables, figures and the DOCX regenerate identically; `scripts/check_numbers.py` must report 0 non-structural numbers.
- [ ] Spot-check at least 10 numbers in the manuscript against `results/statistics_v2.json`, `results/posthoc_v2.json` and `tables/`.
- [ ] Check the hand-typed structural counts in figure captions (`manuscript/build/matter.json` → `captions`: task counts, acceptance limits) against the tables.
- [ ] Check clinical statements: CLSI/EUCAST category handling (Section 2.4), acceptance limits for VME/ME (Humphries et al., 2018), and the polymyxin/colistin statement in Section 3.1.
- [ ] Confirm that applying human clinical breakpoints to animal/food isolates is acceptable for your framing, or add ECOFF-based analyses.

## C. Citations and originality
- [ ] Open every reference in `manuscript/references/references.md` (verification log: `verification.csv`) and confirm it supports the sentence that cites it.
- [ ] Read the Zenodo record by Shuaibu (2026; doi 10.5281/zenodo.23279195) and, if a peer-reviewed article now exists, cite it and re-check how our results are positioned (Discussion, second paragraph).
- [ ] Search again for prior work published after 1 December 2026 on censored-likelihood MIC prediction and hierarchical determinant features.
- [ ] Review `REVIEW/similarity_report.md`; run your institution's plagiarism check on the final DOCX.

## D. Data and licences
- [ ] Confirm NCBI data reuse terms and the AMR R package licence (GPL-2) for redistribution of derived tables; choose and add a LICENSE file for the released code (none is present yet; R29-10).
- [ ] Confirm the frozen data files' checksums (`data/SHA256SUMS`).

## E. Submission
- [ ] Use the official Frontiers template (`manuscript/template/`) if the submission system requires it; check word count, figure formats (TIFF/PNG at 300 dpi in `figures/`) and that tables are editable.
- [ ] Non-simultaneous-submission statement is true.
