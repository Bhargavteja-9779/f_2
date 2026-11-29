#!/usr/bin/env python3
"""Per-specialty-section submission->acceptance stats from the large samples (Original Research)."""
import pandas as pd, glob
out=[]
for f in sorted(glob.glob("journal_selection/timeline_samples/*_large.csv")):
    d=pd.read_csv(f); d=d[d.article_type=="Original Research"]; d["x"]=pd.to_numeric(d.days_sub_to_acc,errors="coerce")
    for s,g in d.groupby("section"):
        x=g.x.dropna()
        out.append(dict(journal=d.journal.iloc[0],section=s,n=len(x),median=x.median(),q1=x.quantile(.25),q3=x.quantile(.75),pct_le50=round(100*(x<=50).mean(),1),pct_le70=round(100*(x<=70).mean(),1)))
o=pd.DataFrame(out).sort_values(["journal","n"],ascending=[True,False]); o.to_csv("journal_selection/section_summary.csv",index=False)
print(o[o.n>=10].to_string(index=False))
