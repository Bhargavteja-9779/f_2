# Censoring-aware genome-to-MIC prediction from public NCBI data

Code and data pipeline for a study of predicting antimicrobial minimum inhibitory concentrations (MICs) from AMRFinderPlus genotypes using heterogeneous, mostly censored public NCBI data, with evaluation across held-out laboratories, later submissions and breakpoint editions.

Quick start (CPU, ~1 minute after setup):
```bash
bash scripts/setup_env.sh        # pinned packages, reference tables, checksum check, unit tests
python run_all.py --mode quick   # exercises every code path on 2 tasks (train data only)
```
Full pre-registered study: see `experiments/PREREGISTRATION.md`. Data: `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`.
Project state and resume protocol: `CLAUDE.md`, `STATE/`.
