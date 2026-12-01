#!/usr/bin/env python3
"""RQ1 descriptive audit of the frozen public genome–MIC dataset (all isolates; no models).
Outputs results/audit_rq1.json and results/audit_rq1_by_task.csv."""
import sys, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise
rng = np.random.default_rng(0)
def boot_ci(x, B=2000):
    x = np.asarray(x, float); x = x[~np.isnan(x)]
    if len(x) == 0: return [np.nan, np.nan]
    m = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(B)]; return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]
d = pd.read_parquet("data/frozen/mic_long_v2.parquet")
d["censored"] = d.measurement_sign.isin(["<=", "<", ">", ">="]).astype(float)
d["left"] = d.measurement_sign.isin(["<=", "<"]); d["right"] = d.measurement_sign.isin([">", ">="])
rows = []
for (sp, drug), g in d.groupby(["species", "drug"]):
    r = dict(species=sp, drug=drug, n=len(g), n_submitters=g.submitter.nunique(), censored=g.censored.mean(),
             n_left_limits=g.loc[g.left, "hi"].nunique(), n_right_limits=g.loc[g.right, "lo"].nunique())
    for ed in ["CLSI 2026", "EUCAST 2026"]:
        bp = lookup(sp, drug, ed)
        if bp is None: continue
        std = ed.split()[0]
        cat = np.array([categorise(l, h, bp["S"], bp["R"], std) for l, h in zip(g.lo, g.hi)])
        key = ed.replace(" ", "_")
        r[f"indeterminate_{key}"] = float(np.mean(cat == "indeterminate"))
        same = (g.standard.values == std) & np.isin(g.deposited.values, ["S", "I", "R"]) & np.isin(cat, ["S", "I", "R"])
        r[f"n_cmp_{key}"] = int(same.sum())
        r[f"disagree_{key}"] = float(np.mean(cat[same] != g.deposited.values[same])) if same.any() else np.nan
        g[f"cat_{key}"] = cat
    if "cat_CLSI_2026" in g and "cat_EUCAST_2026" in g:
        both = np.isin(g.cat_CLSI_2026, ["S", "I", "R"]) & np.isin(g.cat_EUCAST_2026, ["S", "I", "R"])
        r["clsi_vs_eucast_disagree"] = float(np.mean(g.cat_CLSI_2026[both] != g.cat_EUCAST_2026[both])) if both.any() else np.nan
        r["clsi_vs_eucast_S_flip"] = float(np.mean((g.cat_CLSI_2026[both] == "S") != (g.cat_EUCAST_2026[both] == "S"))) if both.any() else np.nan
    rows.append(r)
t = pd.DataFrame(rows); t.to_csv("results/audit_rq1_by_task.csv", index=False)
# overall disagreement: records whose deposited call can be compared with the same-standard 2026 re-interpretation
cmp = []
for (sp, drug), g in d.groupby(["species", "drug"]):
    for ed in ["CLSI 2026", "EUCAST 2026"]:
        bp = lookup(sp, drug, ed)
        if bp is None: continue
        std = ed.split()[0]; gg = g[(g.standard == std) & g.deposited.isin(["S", "I", "R"])]
        if gg.empty: continue
        cat = np.array([categorise(l, h, bp["S"], bp["R"], std) for l, h in zip(gg.lo, gg.hi)]); m = np.isin(cat, ["S", "I", "R"])
        cmp.append(pd.DataFrame(dict(species=sp, drug=drug, edition=ed, disagree=(cat[m] != gg.deposited.values[m]).astype(float),
                                     s_flip=((cat[m] == "S") != (gg.deposited.values[m] == "S")).astype(float),
                                     r_flip=((cat[m] == "R") != (gg.deposited.values[m] == "R")).astype(float))))
c = pd.concat(cmp)
sel = pd.read_csv("data/splits/task_selection.csv"); sel = sel[sel.selected]
out = dict(n_records=int(len(d)), n_isolates=int(d.biosample.nunique()), n_species=int(d.species.nunique()), n_species_drug=int(t.shape[0]),
           censored_share=float(d.censored.mean()), censored_share_ci=boot_ci(d.censored.values[rng.integers(0, len(d), 200000)]),
           left_censored_share=float(d.left.mean()), right_censored_share=float(d.right.mean()),
           median_left_limits_per_task_selected=float(t.merge(sel[["species", "drug"]]).n_left_limits.median()),
           max_left_limits_per_task=int(t.n_left_limits.max()),
           n_compared_calls=int(len(c)), disagree_share=float(c.disagree.mean()), disagree_ci=boot_ci(c.disagree.values),
           s_flip_share=float(c.s_flip.mean()), s_flip_ci=boot_ci(c.s_flip.values),
           r_flip_share=float(c.r_flip.mean()), r_flip_ci=boot_ci(c.r_flip.values),
           disagree_by_pair_top=c.groupby(["species", "drug"]).agg(n=("disagree", "size"), disagree=("disagree", "mean"), s_flip=("s_flip", "mean"), r_flip=("r_flip", "mean")).query("n >= 100").sort_values("disagree", ascending=False).head(8).reset_index().to_dict("records"),
           tasks_disagree_ge_10pct=int((c.groupby(["species", "drug"]).disagree.mean() >= 0.10).sum()),
           selected_tasks_median_censored=float(t.merge(sel[["species", "drug"]]).censored.median()),
           selected_tasks_median_indeterminate_clsi2026=float(t.merge(sel[["species", "drug"]])["indeterminate_CLSI_2026"].median()),
           selected_tasks_median_clsi_vs_eucast_S_flip=float(t.merge(sel[["species", "drug"]])["clsi_vs_eucast_S_flip"].median(skipna=True)),
           by_species={sp: dict(n_isolates=int(g.biosample.nunique()), censored=float(g.censored.mean())) for sp, g in d.groupby("species")})
json.dump(out, open("results/audit_rq1.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "by_species"}, indent=1))
