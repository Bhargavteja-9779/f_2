#!/usr/bin/env python3
"""Feasibility check for topic C1: how often do deposited S/I/R calls disagree with the current breakpoint edition
applied to the deposited MIC? (development-stage descriptive analysis; no model, no test set)."""
import sys; sys.path.insert(0,"src")
import pandas as pd, numpy as np
from bpdrift.interpret import parse_mic, categorise, norm_pheno
from bpdrift.breakpoints import lookup
a=pd.read_parquet("data/interim/antibiograms_long.parquet"); s=pd.read_parquet("data/interim/biosamples.parquet")
a=a.merge(s[["biosample","organism","submission_date"]],on="biosample")
a["sp"]=a.organism.str.split().str[:2].str.join(" ")
a=a[(a.laboratory_typing_method=="MIC")&(a.testing_standard.isin(["CLSI","EUCAST","NARMS"]))]
a["pheno"]=a.resistance_phenotype.map(norm_pheno)
a=a[a.pheno.isin(["S","I","R"])]
keep=["Escherichia coli","Salmonella enterica","Klebsiella pneumoniae","Acinetobacter baumannii","Pseudomonas aeruginosa","Enterobacter hormaechei","Campylobacter jejuni","Staphylococcus aureus"]
a=a[a.sp.isin(keep)]
cache={}
out=[]
for (sp,drug,std),g in a.groupby(["sp","antibiotic","testing_standard"]):
    guide=("EUCAST 2026" if std=="EUCAST" else "CLSI 2026")
    bp=lookup(sp,drug,guide)
    if bp is None: continue
    for idx,r in g.iterrows():
        iv=parse_mic(r.measurement,r.measurement_sign)
        if iv is None: continue
        c=categorise(iv[0],iv[1],bp["S"],bp["R"],guide)
        out.append((r.biosample,sp,drug,std,r.submission_date,r.pheno,c,bp["S"],bp["R"]))
d=pd.DataFrame(out,columns=["biosample","sp","drug","std","subdate","deposited","current","bS","bR"])
d["year"]=pd.to_datetime(d.subdate,errors="coerce").dt.year
d=d[d.current.isin(["S","I","R"])]
d["disagree"]=d.deposited!=d.current
d["cat_change_SR"]=((d.deposited=="S")&(d.current!="S"))|((d.deposited=="R")&(d.current!="R"))
print("interpretable records:",len(d),"isolates:",d.biosample.nunique())
print("overall disagreement: %.3f"%d.disagree.mean(), " S<->nonS or R<->nonR change: %.3f"%d.cat_change_SR.mean())
t=d.groupby(["sp","drug"]).agg(n=("disagree","size"),disagree=("disagree","mean")).query("n>=200").sort_values("disagree",ascending=False)
print(t.head(30).to_string())
print(d.groupby("year").disagree.agg(["size","mean"]).to_string())
print(pd.crosstab(d.deposited,d.current).to_string())
d.to_parquet("data/interim/empirical_check.parquet")
