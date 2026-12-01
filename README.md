# Censoring-aware genome-to-MIC prediction from public NCBI data

Code and data pipeline for a study of predicting antimicrobial minimum inhibitory concentrations (MICs) from AMRFinderPlus genotypes using heterogeneous, mostly censored public NCBI data, with evaluation across held-out submitting laboratories, later submissions and breakpoint editions.

## Quick start (CPU, about one minute after setup)
```bash
bash scripts/setup_env.sh        # pinned packages, reference tables, checksum check, unit tests
python3 run_all.py --mode quick  # exercises every code path on 2 tasks (training data only, never the test sets)
```
Network access to raw.githubusercontent.com (AMR package tables) and ftp.ncbi.nlm.nih.gov (AMRFinderPlus catalogue) is needed once.

## Reproducing the reported (amendment A2) results
The analysis dataset is `data/frozen/mic_long_v2.parquet` (derived from the frozen v1 file by `python3 scripts/make_qc_v2.py`; checksums in `data/SHA256SUMS`). All per-seed results are committed under `results/runs_v2/`, so tables, figures and manuscript numbers can be regenerated without re-training:
```bash
python3 scripts/summarise_runs.py results/runs_v2 results/raw_results_v2.csv
python3 scripts/statistics_v2.py
python3 scripts/audit_rq1.py
python3 scripts/mechanism_censoring.py
python3 scripts/extra_analyses.py --part errors --method aft_hier
python3 scripts/extra_analyses.py --part shap --method aft_hier
python3 scripts/extra_analyses.py --part subgroups
python3 scripts/extra_analyses.py --part cost
python3 scripts/make_tables.py && python3 scripts/make_figures.py
python3 scripts/collect_values.py && python3 scripts/render_manuscript.py
python3 scripts/check_numbers.py manuscript/rendered/manuscript.md manuscript/rendered/used_values.json
python3 scripts/style_lint.py manuscript/rendered/manuscript.md
node manuscript/build/build_docx.js   # Final_Manuscript.docx (needs the docx npm package)
```
Re-training from scratch (about 3 h on 4 CPU cores) evaluates the locked test sets and appends to `results/test_access_log.csv`; it requires a reason:
```bash
PYTHONHASHSEED=0 python3 run_all.py --mode full --release --reason "<why>" --workers 4 --methods <list>
python3 run_all.py --mode full --release --taskset fresh --reason "<why>" --workers 4 --methods <list>
```
Runs are resumable (DONE markers). Hyperparameter sampling is seeded deterministically (CRC32 of method, species and drug).

## History
The pre-registered v1 analysis and amendment A1 (`results/runs/`, `results/statistics.json`, `results/statistics_A1.json`) contained errors found in independent review (`REVIEW/`); amendment A2 in `experiments/PREREGISTRATION.md` lists the corrections. v1 outputs are kept unchanged for transparency.

Full protocol: `experiments/PREREGISTRATION.md`. Data: `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`, `data/QC_V2.md`. Project state and resume protocol: `CLAUDE.md`, `STATE/`.
