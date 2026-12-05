# Rejection-risk report (K.6) and final decision (K.7) — 2026-12-05

Manuscript: "Discarding out-of-range antibiotic test results weakens resistance prediction from bacterial genomes: evidence from two public databases" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy; Original Research).

State of the evidence at packaging: 53 AI-simulated review rounds in 5 full cycles. The latest cycle (R46–R53) recommended Reject in all eight reports, but it was written before amendments A8–A11 (EBI AMR Portal cross-archive replication, role swap, add-back repair, training-only diagnostic), which produced the first real-data contrasts to pass Holm correction; the current version has not been reviewed by a fresh cycle. issues.csv: 772 issues, open FATAL 25, MAJOR 158, MODERATE 227, MINOR 159 (status set only by verifiers; several FATAL items concern back-matter placeholders that were filled on 2026-12-05 and await verification). Journal-level benchmark gate v9: total 44 vs reference median 31 (above 90% of reference papers), every item ≥ median, but FAIL on novelty (3 < 75th percentile 4).

| Area | Risk | Evidence | Severity | Mitigation | Fixed? |
|---|---|---|---|---|---|
| Novelty | Prior art on censored MIC handling (Shuaibu 2026 Zenodo; Lipworth 2025 interval regression on NCBI determinants) | R47-2, R47-3; benchmark v9 novelty 3/5 | High | Contribution reframed to the discard practice, cross-archive replication and a training-only diagnostic; prior art cited | Partly |
| Methodology / forking paths | Study began as a benchmark whose registered hypotheses failed; 11 amendments; both NCBI test sets reused | Methods 2.11–2.13, D1–D18, access log | High | Declared exploratory in Abstract; later analyses registered before running; EBI archive untouched until A8 | Disclosed |
| Statistics | Few genera (6) as inference units; within-archive average discard penalty not Holm-significant | Methods 2.10, Limitations | Medium–High | Cross-archive and role-swap contrasts pass Holm; power statement given | Partly |
| Dataset / leakage | Locked test shares institutions, BioProjects and SNP clusters with training | Section 2.5 (66% / 64% / 52%) | Medium | Independent-isolate subset and independent EBI archive reported | Partly |
| Baselines | No learner beats the AMRFinderPlus rule; published-tool baseline (ResFinder/PointFinder, k-mer MIC models) missing | Results 3.5; gate v9 scorer | Medium | Reported honestly as a negative result | No (new experiment needed) |
| Generalisation | Two archives, both dominated by US surveillance labs | Limitations | Medium | EBI excludes all NCBI BioSamples | Partly |
| Reproducibility | Repository currently private | Data Availability Statement | High until fixed | Make https://github.com/Bhargavteja-9779/f_2 public and archive on Zenodo before submission | No (author action) |
| Writing | Long (~11k words) with study-history detail; some tables still mix superseded (v2) and corrected truth, labelled (D17) | Tables 2–7, D17 | Medium | History moved to Supplementary Methods; labels on every v2 row | Partly |
| Formatting | Frontiers template; author superscripts plain text in DOCX | Final_Manuscript.pdf p.1 | Low | Editorial office reformats | — |
| Citations | All DOIs verified against Crossref/Zenodo | manuscript/references/verification.csv | Low | — | Yes |
| Scope | Fits the section (AST, genomic prediction, surveillance data) | journal_selection/ | Low | — | Yes |
| Integrity / compliance | AI use must be disclosed and the authors must verify everything; simulated reviews are not peer review | Generative AI Statement; AUTHOR_VERIFICATION_CHECKLIST.md | High if checklist skipped | Authors complete the checklist before submitting | Author action |
| Timeline | Measured median submission→acceptance 57 days (n=361, IQR 40–85) for accepted papers only | journal_selection/selected_journal.md | — | Lower-bound view (rejected papers invisible) | — |

## K.7 Final decision
NOT READY by the project's own exit criteria (J.5: two consecutive minor-only review cycles, zero open FATAL/MAJOR/MODERATE issues, benchmark gate pass). The submission package was assembled on 2026-12-05 at the explicit request of the human authors. Acceptance cannot be predicted or guaranteed; the risks above, especially novelty and the reviewers' consistent rejections of earlier versions, are real. Before submitting, the authors should (1) complete AUTHOR_VERIFICATION_CHECKLIST.md, (2) make the repository public, (3) confirm the CRediT roles, and ideally (4) add a published-tool baseline.
