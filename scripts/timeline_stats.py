#!/usr/bin/env python3
"""D.3 statistics: submission->acceptance and acceptance->publication per journal (Original Research only)."""
import pandas as pd, glob, numpy as np, json, sys
rows=[]
for f in sorted(glob.glob("journal_selection/timeline_samples/*.csv")):
    d=pd.read_csv(f)
    if d.empty: continue
    o=d[(d.article_type=="Original Research")].dropna(subset=["days_sub_to_acc"])
    o=o[o.days_sub_to_acc!=""]
    x=pd.to_numeric(o.days_sub_to_acc,errors="coerce").dropna()
    if len(x)==0: rows.append(dict(journal=d.journal.iloc[0],n=0)); continue
    y=pd.to_numeric(o.days_acc_to_pub,errors="coerce").dropna()
    rows.append(dict(journal=d.journal.iloc[0]+(" [large]" if "_large" in f else ""), n=len(x), median=float(x.median()), q1=float(x.quantile(.25)), q3=float(x.quantile(.75)),
        p10=float(x.quantile(.10)), p90=float(x.quantile(.90)), pct_le50=round(100*float((x<=50).mean()),1), pct_le70=round(100*float((x<=70).mean()),1),
        median_acc_to_pub=float(y.median()) if len(y) else None, pool=int(d.pool_size.iloc[0])))
out=pd.DataFrame(rows).sort_values("median")
out.to_csv("journal_selection/timeline_summary.csv",index=False)
print(out.to_string(index=False))
