#!/usr/bin/env python3
"""Review cycle 5 (R48-4, R49-2, R49-3, R52-2): is the 'independent of training' locked-test subset a different testing domain?
Descriptive only, no refitting. Reads the frozen data and the stored A7 isolate-level predictions
(results/a7/isolate_preds.parquet; one logged test-set access via scripts/access_log.py).
Outputs results/a7/c5_independent_strata.json:
  composition - share of locked-test records (main tasks) that are EUCAST-tested, Vitek/automated, from the USA, and genotyped with the
                most common AMRFinderPlus database version, for independent vs related isolates
  strata      - AFT minus rule (bAcc, threshold 0.5, corrected truth) on independent isolates, genus level, overall and within
                CLSI-tested, non-automated (broth or agar dilution, E-test) records
  tie         - exact sign-flip p of the independent-isolate contrast with genera whose mean |difference| < 0.001 counted as ties (dropped)"""
import sys, json, itertools, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from genus_inference import genus_level, GENUS
from bpdrift.metrics import binary_metrics
from a7_rescore import alias
from access_log import log_access

OUT = "results/a7/c5_independent_strata.json"; R = {}
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
g = d.drop_duplicates("biosample").set_index("biosample").join(sp.set_index("biosample")[["split"]], how="inner")
g["alias"] = sp.set_index("biosample").submitter.reindex(g.index).map(alias)
tr = g[g.split == "train"]; tr_alias = tr.groupby("species").alias.apply(set); tr_bp = set(tr.bioproject.dropna()); tr_snp = set(tr.PDS_acc.dropna())
lt = g[g.split != "train"]
IND = set(lt.index[[(b not in tr_bp) and (p not in tr_snp) and (a not in tr_alias.get(s, set())) for a, b, p, s in zip(lt.alias, lt.bioproject, lt.PDS_acc, lt.species)]])

AUTO = ("vitek", "phoenix", "microscan", "sensititre aris", "automated")
rec = d.merge(sp[["biosample", "split"]], on="biosample"); rec = rec[rec.split == "locked_test"].copy()
plat = rec.laboratory_typing_platform.fillna("").str.lower() + " " + rec.laboratory_typing_method_version_or_reagent.fillna("").str.lower()
rec["eucast"] = rec.standard.fillna("").str.upper().str.contains("EUCAST")
rec["automated"] = plat.str.contains("|".join(AUTO))
rec["usa"] = rec.geo_loc_name.fillna("").str.upper().str.startswith("USA")
top_db = rec.refgene_db_version.mode().iloc[0]; rec["top_db"] = rec.refgene_db_version == top_db
rec["ind"] = rec.biosample.isin(IND)
R["composition"] = {("independent" if k else "related"): dict(n_records=int(len(x)), n_isolates=int(x.biosample.nunique()),
                    eucast=float(x.eucast.mean()), automated=float(x.automated.mean()), usa=float(x.usa.mean()), top_db=float(x.top_db.mean()))
                    for k, x in rec.groupby("ind")}
R["composition"]["top_db_version"] = str(top_db)

log_access("all_main_tasks", "aft_xgb+amrfinder_rule", "Cycle 5 R48/R49/R52: independent-isolate contrast by testing domain (stored A7 predictions, no refit)", sets="locked_test")
I = pd.read_parquet("results/a7/isolate_preds.parquet", columns=["task", "species", "drug", "eval_set", "method", "biosample", "p", "y_v7"]) \
    if "drug" in pd.read_parquet("results/a7/isolate_preds.parquet").columns else \
    pd.read_parquet("results/a7/isolate_preds.parquet", columns=["task", "species", "eval_set", "method", "biosample", "p", "y_v7"])
I = I[(I.eval_set == "locked_test") & I.method.isin(["aft_xgb", "amrfinder_rule"]) & I.biosample.isin(IND) & I.y_v7.notna()]
I["drug"] = I.task.str.split("__").str[1].str.replace("_", " ")
meta = rec[["biosample", "drug", "eucast", "automated"]].drop_duplicates(["biosample", "drug"])
I = I.merge(meta, on=["biosample", "drug"], how="left")


def contrast(J):
    rows = []
    for (task, s), x in J.groupby(["task", "species"]):
        b = {}
        for m, y in x.groupby("method"):
            if len(y) >= 10 and y.y_v7.nunique() == 2: b[m] = binary_metrics(y.y_v7.values, y.p.values, 0.5)["bacc"]
        if len(b) == 2: rows.append(dict(task=task, species=s, d=b["aft_xgb"] - b["amrfinder_rule"]))
    if not rows: return dict(n_tasks=0)
    Q = pd.DataFrame(rows); o = genus_level(Q.d.values, Q.species.values)
    return dict(g=o.get("mean_of_genus_means"), lo=(o.get("t_ci95") or [None, None])[0], hi=(o.get("t_ci95") or [None, None])[1], p=o.get("t_p"),
                sf=o.get("signflip_p"), n=o.get("n_tasks"), k=o.get("n_genera"), genus_means=o.get("genus_means"))


R["strata"] = dict(all_independent=contrast(I), clsi_non_automated=contrast(I[(~I.eucast.fillna(False)) & (~I.automated.fillna(False))]),
                   eucast_or_automated=contrast(I[I.eucast.fillna(False) | I.automated.fillna(False)]))
gm = R["strata"]["all_independent"]["genus_means"]; v = np.array([x for x in gm.values() if abs(x) >= 1e-3]); k = len(v)
flips = [abs(np.mean(v * np.array(sg))) for sg in itertools.product([1, -1], repeat=k)]
R["tie"] = dict(n_genera_nonzero=k, dropped=[a for a, x in gm.items() if abs(x) < 1e-3], signflip_p=float(np.mean([f >= abs(v.mean()) - 1e-15 for f in flips])),
                min_attainable=2 / 2 ** k)
json.dump(R, open(OUT, "w"), indent=1, default=float); print(json.dumps({k: v for k, v in R.items()}, indent=1, default=float)[:3000])
