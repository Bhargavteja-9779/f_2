"""R33 control 7: records wrongly excluded as 'indeterminate' from the CLSI binary (S vs NS) truth.
experiment.truth_ns() calls interpret.categorise() with the three-way S/I/R rule and maps anything not wholly S, I or R to NaN.
A censored interval lying entirely above the S breakpoint but spanning I and R (e.g. '>8' with S<=8, R>=32) is unambiguously
non-susceptible, yet becomes NaN and is dropped from training labels of binary methods and from every categorical metric.
This script counts, per task and split, genuine S/NS-straddling records vs. I/R-spanning (certainly NS) records.
Frozen data + breakpoint table only; no model evaluation."""
import pandas as pd, numpy as np, sys, math
sys.path.insert(0,"src")
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
d = d.merge(s[["biosample","split"]], on="biosample")
ts = pd.read_csv("data/splits/task_selection.csv").query("selected")
def binary(lo,hi,S):
    lo_ = lo if lo>0 else 1e-9; hi_ = hi if math.isfinite(hi) else 1e9
    if hi_ <= S+1e-12: return "S"
    if lo_ > S+1e-12: return "NS"
    return "straddle"
rows=[]
for ed in ["CLSI 2026","CLSI 2020"]:
  for r in ts.itertuples():
    bp = lookup(r.species, r.drug, ed)
    if bp is None: continue
    x = d[(d.species==r.species)&(d.drug==r.drug)]
    c3 = np.array([categorise(lo,hi,bp["S"],bp["R"],"CLSI") for lo,hi in zip(x.lo,x.hi)])
    c2 = np.array([binary(lo,hi,bp["S"]) for lo,hi in zip(x.lo,x.hi)])
    for sl in ["train","locked_test","external_temporal"]:
        m = (x.split==sl).values
        if m.sum()==0: continue
        nan3 = (c3[m]=="indeterminate"); ir = nan3 & (c2[m]=="NS"); st = (c2[m]=="straddle")
        ns_kept = np.isin(c3[m],["I","R"]).sum()
        rows.append(dict(edition=ed, species=r.species, drug=r.drug, split=sl, n=int(m.sum()), excluded=int(nan3.sum()),
                         excluded_but_certainly_NS=int(ir.sum()), true_straddle=int(st.sum()), ns_kept=int(ns_kept),
                         frac_NS_lost=ir.sum()/max(1,ir.sum()+ns_kept)))
R = pd.DataFrame(rows)
pd.set_option("display.width",250)
print(R[R.excluded_but_certainly_NS>0].round(3).to_string())
print("\nTotals by edition/split:")
print(R.groupby(["edition","split"])[["n","excluded","excluded_but_certainly_NS","true_straddle","ns_kept"]].sum().to_string())
print("\nTasks (CLSI 2026) with >=5% of their certainly-NS records lost:")
print(R[(R.edition=="CLSI 2026")&(R.frac_NS_lost>=0.05)][["species","drug","split","excluded_but_certainly_NS","ns_kept","frac_NS_lost"]].round(3).to_string())
R.to_csv("REVIEW/r33_controls/c7_ir_span_exclusion.csv", index=False)
# which readings produce it
print("\nExample readings (CLSI 2026, all splits):")
ex=[]
for r in ts.itertuples():
    bp = lookup(r.species, r.drug, "CLSI 2026"); x = d[(d.species==r.species)&(d.drug==r.drug)]
    for lo,hi,sg,me in zip(x.lo,x.hi,x.measurement_sign,x.measurement):
        if categorise(lo,hi,bp["S"],bp["R"],"CLSI")=="indeterminate" and binary(lo,hi,bp["S"])=="NS":
            ex.append((r.species,r.drug,f"{sg}{me}",bp["S"],bp["R"]))
print(pd.Series([f"{a} | {b} | {c} | S<={d_} R>={e}" for a,b,c,d_,e in ex]).value_counts().head(25).to_string())
