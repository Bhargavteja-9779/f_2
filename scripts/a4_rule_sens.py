"""Amendment A4 S6 (adapted from REVIEW/r26_controls/rule_sens.py). TRAIN only: sensitivity of the AMRFinderPlus class-rule bAcc (CLSI 2026) to comparator coding choices.
Variants: v2 coding; v2 drug keys with the raw catalogue subclasses incl. intrinsic genes (approximates v1); v2 without point mutations.
Output: results/a4/rule_sens_train.csv"""
import sys, os; sys.path.insert(0,"src")
import numpy as np, pandas as pd
from bpdrift import experiment as E, rules as Ru
from bpdrift.dataset import genotype_tokens
from bpdrift.metrics import binary_metrics
d=pd.read_parquet("data/frozen/mic_long_v2.parquet"); s=pd.read_csv("data/splits/isolate_splits.csv"); ts=pd.read_csv("data/splits/task_selection.csv"); ts=ts[ts.selected]
d=d.merge(s[["biosample","split"]],on="biosample"); d=d[d.split=="train"]
lk=Ru.subclass_lookup()
import pandas as pd
c=pd.read_csv("data/raw/ReferenceGeneCatalog.txt",sep="\t",low_memory=False); c=c[c.type=="AMR"]
raw={}
for col in ["allele","gene_family"]:
    for k,v in zip(c[col],c.subclass):
        if isinstance(k,str) and k and k not in raw: raw[k]=str(v)
m=pd.read_csv("data/raw/AMRProt-mutation.tsv",sep="\t")
for k,v in zip(m.standard_mutation_symbol,m.subclass): raw.setdefault(str(k),str(v))
for k,v in zip(m.reported_mutation_symbol,m.subclass): raw.setdefault(str(k),str(v))
def call(rows,drug,variant):
    keys=Ru.DRUG_KEYS.get(drug,set()); out=[]
    for g in rows.AMR_genotypes:
        hit=0.
        for t in genotype_tokens(g):
            if variant=="no_point" and "=POINT" in t: continue
            if variant=="v1_with_intrinsic": sc=raw.get(t.split("=")[0])
            else: sc=Ru.token_subclass(t)
            if sc and keys & set(sc.split("/")): hit=1.; break
        out.append(hit)
    return np.array(out)
res=[]
for r in ts.itertuples():
    t=d[(d.species==r.species)&(d.drug==r.drug)].reset_index(drop=True)
    y,_=E.truth_ns(t,r.species,r.drug,"CLSI 2026"); k=~np.isnan(y)
    row=dict(task=r.species.replace(" ","_")+"__"+r.drug.replace(" ","_"),species=r.species)
    for v in ["v2","v1_with_intrinsic","no_point"]:
        p=call(t,r.drug,v); b=binary_metrics(y[k],p[k]); row[v]=b["bacc"]; row[v+"_vme"]=b["vme"]; row[v+"_me"]=b["me"]
    res.append(row)
R=pd.DataFrame(res); R.to_csv("results/a4/rule_sens_train.csv",index=False)
print(R[["v2","v1_with_intrinsic","no_point"]].mean().round(3)); 
print("tasks where coding changes bAcc by >0.05:", ((R.v2-R.v1_with_intrinsic).abs()>0.05).sum(), ((R.v2-R.no_point).abs()>0.05).sum())
print(R.assign(d1=R.v2-R.v1_with_intrinsic,d2=R.v2-R.no_point).sort_values("d1",ascending=False).head(8)[["task","v2","v1_with_intrinsic","no_point"]].round(3).to_string())
