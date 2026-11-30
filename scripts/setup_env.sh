#!/usr/bin/env bash
# Rebuild the environment from pinned requirements (Python 3.13 tested).
set -euo pipefail
python3 -m pip install -q -r requirements.txt
python3 scripts/get_data.py
python3 -m pytest -q tests
