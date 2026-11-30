#!/usr/bin/env python3
"""Collect metrics.json from a runs directory into a long table. Usage: summarise_runs.py <runs_dir> <out_csv>"""
import sys, os, json, glob, pandas as pd
rd, out = sys.argv[1], sys.argv[2]; rows = []
for f in glob.glob(f"{rd}/*/*/seed_*/metrics.json"):
    parts = f.split(os.sep); unit = parts[-4]; seed = int(parts[-2].split("_")[1])
    task, method = unit.rsplit("__", 1)
    for evset, m in json.load(open(f)).items():
        for ed, v in m.items():
            if isinstance(v, dict):
                rows.append(dict(task=task, method=method, seed=seed, eval_set=evset, edition=ed, **v))
df = pd.DataFrame(rows); df.to_csv(out, index=False); print(len(df), "rows ->", out)
