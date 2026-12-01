#!/usr/bin/env python3
"""Amendment A2 data quality control: derive data/frozen/mic_long_v2.parquet from the frozen v1 dataset by removing MIC records whose
value is not on the doubling-dilution series (|log2 MIC - nearest integer| > 0.15; conventional rounded values such as 0.12, 0.06, 0.03,
0.015 pass). This removes, among others, WRAIR-MRSN records whose decimal point was lost at deposition ('<=25' for '<=0.25', '<=12' for
'<=0.12'), gradient-strip half dilutions and values that are not MICs. Deterministic; writes a report to data/QC_V2.md."""
import hashlib, numpy as np, pandas as pd
d = pd.read_parquet("data/frozen/mic_long_v1.parquet")
v = d.hi.where(np.isfinite(d.hi), d.lo)
v = v.where(v > 0, d.hi)
l = np.log2(v.astype(float)); off = (np.abs(l - np.round(l)) > 0.15)
q = d[~off].reset_index(drop=True); q.to_parquet("data/frozen/mic_long_v2.parquet", compression="zstd", index=False)
h = hashlib.sha256(open("data/frozen/mic_long_v2.parquet", "rb").read()).hexdigest()
o = d[off]
lines = ["# Amendment A2 data QC (off-dilution-series MIC values)", "",
         f"- input: data/frozen/mic_long_v1.parquet, {len(d):,} isolate-drug records", f"- removed: {int(off.sum()):,} records ({off.mean()*100:.2f}%) whose MIC is not within 0.15 log2 units of a doubling dilution",
         f"- output: data/frozen/mic_long_v2.parquet, {len(q):,} records, {q.biosample.nunique():,} isolates; sha256 {h}", "", "## Removed records by submitter (top 10)", ""]
lines += [f"- {k}: {v}" for k, v in o.groupby("submitter").size().sort_values(ascending=False).head(10).items()]
lines += ["", "## Most frequent removed values (mg/L)", ""] + [f"- {k:g}: {v}" for k, v in v[off].value_counts().head(12).items()]
open("data/QC_V2.md", "w").write("\n".join(lines) + "\n"); print("\n".join(lines[:5]))
