# Censored MICs in genome-based susceptibility prediction: a multi-laboratory benchmark on public NCBI data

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
make analysis   # statistics, post hoc comparisons, audit, error/SHAP/subgroup/cost analyses from results/runs_v2 (about 15 min on 4 cores)
make paper      # tables, figures, manuscript values, render, strict number check, style lint, similarity, DOCX and PDF
```
`make paper` needs the `docx` npm package (`npm install docx`) and LibreOffice for the PDF. `scripts/check_numbers.py` fails if any number in the manuscript did not come from `results/manuscript_values.json`.
Re-training from scratch (about 3 h on 4 CPU cores) evaluates the locked test sets and appends to `results/test_access_log.csv`; it requires a reason:
```bash
PYTHONHASHSEED=0 python3 run_all.py --mode full --release --reason "<why>" --workers 4 --methods <list>
python3 run_all.py --mode full --release --taskset fresh --reason "<why>" --workers 4 --methods <list>
```
Runs are resumable (DONE markers). Hyperparameter sampling is seeded deterministically (CRC32 of method, species and drug).

## History
The pre-registered v1 analysis and amendment A1 (`results/runs/`, `results/statistics.json`, `results/statistics_A1.json`) contained errors found in AI-generated review cycles run within this project (`REVIEW/`; not independent peer review); amendment A2 in `experiments/PREREGISTRATION.md` lists the corrections. v1 outputs are kept unchanged for transparency.

Full protocol: `experiments/PREREGISTRATION.md`. Data: `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`, `data/QC_V2.md`. Project state and resume protocol: `CLAUDE.md`, `STATE/`.
