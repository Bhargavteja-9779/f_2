# Data
Raw downloads are not committed (see `.gitignore`). Run `python scripts/get_data.py` to fetch pinned reference tables and verify checksums (`data/SHA256SUMS`).
The frozen analysis dataset `data/frozen/mic_long_v1.parquet` and split files `data/splits/` are committed and authoritative.
`python scripts/get_data.py --rebuild` re-downloads live NCBI data (content changes daily; will not match the frozen checksum).
See `DATASETS.md` (sources, licences, sizes) and `LEAKAGE_AUDIT.md`.
