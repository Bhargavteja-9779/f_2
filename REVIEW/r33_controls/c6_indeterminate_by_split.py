"""R33 control 6: share of category-indeterminate records under CLSI 2026 per task and split (records excluded from categorical
metrics), the share of non-susceptible records that are right-censored, and the NS prevalence among exact-only vs all
training records. Frozen data + breakpoint table only; no model evaluation."""
import pandas as pd, numpy as np, sys
sys.path.insert(0,"src")
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
d = d.merge(s[["biosample","split"]], on="biosample")
ts = pd.read_csv("data/splits/task_selection.csv").query("selected")
rows=[]
for r in ts.itertuples():
    bp = lookup(r.species, r.drug, "CLSI 2026")
    x = d[(d.species==r.species)&(d.drug==r.drug)].copy()
    x["cat"] = [categorise(lo,hi,bp["S"],bp["R"],"CLSI") for lo,hi in zip(x.lo,x.hi)]
    x["exact"] = x.lo==x.hi; x["rc"] = ~np.isfinite(x.hi); x["lc"] = (x.lo<=0)
    x["ns"] = x.cat.isin(["I","R"])
    row = dict(species=r.species, drug=r.drug)
    for sl in ["train","locked_test","external_temporal"]:
        g = x[x.split==sl]
        row[f"indet_{sl}"] = (g.cat=="indeterminate").mean() if len(g) else np.nan
    g = x[x.split=="train"]; cat = g[g.cat!="indeterminate"]
    row["ns_prev_all"] = cat.ns.mean()
    ce = cat[cat.exact]; row["ns_prev_exact"] = ce.ns.mean() if len(ce) else np.nan
    row["exact_share"] = g.exact.mean()
    row["ns_rc_share"] = cat[cat.ns].rc.mean()        # share of NS training records that are right-censored
    row["ns_exact_n"] = int(ce.ns.sum()); row["s_exact_n"] = int((~ce.ns).sum())
    rows.append(row)
R = pd.DataFrame(rows)
pd.set_option("display.width",250)
print(R.round(3).to_string())
print("\nmedian indeterminate share by split:", R[[c for c in R if c.startswith("indet")]].median().round(4).to_dict())
print("mean indeterminate share by split:", R[[c for c in R if c.startswith("indet")]].mean().round(4).to_dict())
print("tasks with >=5% indeterminate:", (R[[c for c in R if c.startswith("indet")]]>=0.05).sum().to_dict())
print("median NS prevalence all vs exact-only (train):", R.ns_prev_all.median().round(3), R.ns_prev_exact.median().round(3))
print("tasks where exact-only training has <20 NS records:", int((R.ns_exact_n<20).sum()), "; <5:", int((R.ns_exact_n<5).sum()))
print("median share of NS train records that are right-censored:", R.ns_rc_share.median().round(3))
R.to_csv("REVIEW/r33_controls/c6_task_censoring.csv", index=False)
