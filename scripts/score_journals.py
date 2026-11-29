#!/usr/bin/env python3
"""D.4 weighted scoring of survivors. Speed and IF-rank scores are computed from data; fit/similarity/risk are
judgements (recorded with reasons in journal_comparison.md). Weights: fit .30, speed .25, IF rank .20, similarity .15, risk .10."""
import pandas as pd
t=pd.read_csv("journal_selection/timeline_summary.csv"); t=t[~t.journal.str.contains(r"\[large\]")]
m=pd.read_csv("journal_selection/jcr_mirror_lookup.csv")
d=t.merge(m[["journal","jif","best_pct","quartile_best","index"]],on="journal")
d=d[(d.quartile_best=="Q1")]
d["hard_pass_speed"]=d["median"]<=70
def speed(x): return 5 if x<=50 else 4 if x<=60 else 3 if x<=65 else 2 if x<=70 else 1
def ifr(p): return 5 if p>=90 else 4 if p>=85 else 3 if p>=80 else 2
# judgement scores (1-5) for a computational, public-data, CPU-only study
J={ # fit, similarity of recent papers to planned computational work, reviewer-expectation risk (5 = low risk)
"Frontiers in Microbiology":(4,4,4),"Frontiers in Physiology":(4,3,3),"Frontiers in Plant Science":(4,4,3),"Frontiers in Medicine":(3,3,3),
"Frontiers in Cell and Developmental Biology":(2,2,2),"Frontiers in Marine Science":(3,3,3),"Frontiers in Veterinary Science":(2,2,3),
"Frontiers in Forests and Global Change":(3,3,3),"Frontiers in Endocrinology":(3,3,3),"Frontiers in Agronomy":(3,3,3),"Frontiers in Big Data":(4,4,3),
"Frontiers in Bioinformatics":(5,5,3),"Frontiers in Bioengineering and Biotechnology":(3,3,3),"Frontiers in Public Health":(3,3,3),
"Frontiers in Computational Neuroscience":(4,4,3),"Frontiers in Cellular and Infection Microbiology":(3,3,3),"Frontiers in Nutrition":(2,2,3),
"Frontiers in Pharmacology":(3,3,2),"Frontiers in Psychology":(2,2,3),"Frontiers in Digital Health":(5,4,3),"Frontiers in Immunology":(3,3,2),
"Frontiers in Radiology":(4,4,3),"Frontiers in Aging Neuroscience":(3,3,3),"Frontiers in Human Neuroscience":(3,3,3),"Frontiers in Artificial Intelligence":(5,5,3)}
rows=[]
for _,r in d.iterrows():
    f,s,k=J.get(r.journal,(3,3,3)); sp=speed(r["median"]); ir=ifr(r.best_pct)
    rows.append(dict(journal=r.journal,n=r.n,median_days=r["median"],pct_le70=r.pct_le70,jif=r.jif,best_pct=r.best_pct,hard_pass_speed=r.hard_pass_speed,
        fit=f,speed=sp,if_rank=ir,similarity=s,risk=k,weighted=round(.3*f+.25*sp+.2*ir+.15*s+.1*k,2)))
o=pd.DataFrame(rows).sort_values(["hard_pass_speed","weighted"],ascending=[False,False])
o.to_csv("journal_selection/journal_scores.csv",index=False); print(o.to_string(index=False))
