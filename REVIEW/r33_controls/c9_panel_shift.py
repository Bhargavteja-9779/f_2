"""R33 control 9: panel-limit domain shift. For each task, the share of locked-test / external records whose censoring limit
(the bound of a '<=x' or '>x' reading) never occurs among training records, and the per-task number of distinct limits.
Also: the share of right-censored records whose limit is at or below the CLSI 2026 R breakpoint (i.e. panel ends inside the
I/R zone). Frozen data only."""
import pandas as pd, numpy as np, sys, math
sys.path.insert(0,"src")
from bpdrift.breakpoints import lookup
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
d = d.merge(s[["biosample","split"]], on="biosample")
ts = pd.read_csv("data/splits/task_selection.csv").query("selected")
rows=[]
for r in ts.itertuples():
    x = d[(d.species==r.species)&(d.drug==r.drug)].copy()
    x["llim"] = np.where(x.lo<=0, x.hi, np.nan); x["rlim"] = np.where(~np.isfinite(x.hi), x.lo, np.nan)
    tr = x[x.split=="train"]; L=set(tr.llim.dropna()); R=set(tr.rlim.dropna())
    row=dict(species=r.species, drug=r.drug)
    for sl in ["locked_test","external_temporal"]:
        g = x[x.split==sl]
        cens = g[g.llim.notna()|g.rlim.notna()]
        if len(g)==0: row[f"novel_limit_{sl}"]=np.nan; continue
        nov = ((cens.llim.notna() & ~cens.llim.isin(L)) | (cens.rlim.notna() & ~cens.rlim.isin(R))).sum()
        row[f"novel_limit_{sl}"] = nov/len(g)
        # modal limits
        row[f"modal_right_limit_{sl}"] = g.rlim.mode().iloc[0] if g.rlim.notna().any() else np.nan
    row["modal_right_limit_train"] = tr.rlim.mode().iloc[0] if tr.rlim.notna().any() else np.nan
    row["modal_left_limit_train"] = tr.llim.mode().iloc[0] if tr.llim.notna().any() else np.nan
    row["modal_left_limit_locked"] = x[x.split=="locked_test"].llim.mode().iloc[0] if x[x.split=="locked_test"].llim.notna().any() else np.nan
    rows.append(row)
R = pd.DataFrame(rows); pd.set_option("display.width",250)
print(R.round(3).to_string())
print("\nmedian share of test records with a censoring limit absent from training:", R[["novel_limit_locked_test","novel_limit_external_temporal"]].median().round(3).to_dict())
print("tasks with >=10% such records:", (R[["novel_limit_locked_test","novel_limit_external_temporal"]]>=0.10).sum().to_dict())
print("tasks whose modal right limit differs train vs locked:", int((R.modal_right_limit_train!=R.modal_right_limit_locked_test).sum()))
R.to_csv("REVIEW/r33_controls/c9_panel_shift.csv", index=False)
