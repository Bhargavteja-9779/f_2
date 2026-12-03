#!/usr/bin/env python3
"""Amendment A3 E3/E4/E7: re-scoring of stored v2 release predictions (results/runs_v2), no refitting.
E3 constant predictor (`majority`) next to MIC models; E4 prevalence-threshold operating point (threshold = TRAIN NS prevalence
of the task under the edition); E7 subsets: all | no_twins (locked-test isolates without an identical species+genotype+antibiogram
twin in TRAIN) | multi_submitter species (locked test has >=2 submitters each with >=10% of isolates).
Logs one access row to results/test_access_log.csv (reason "A3 re-scoring"). Output: results/a3/rescore_task_level.csv."""
import os, sys, glob, json, datetime, subprocess
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.mic import step_interval
from bpdrift.metrics import binary_metrics, essential_agreement

DATA = "data/frozen/mic_long_v2.parquet"; SPLITS = "data/splits/isolate_splits.csv"; OUT = "results/a3"
key = lambda s, d: f"{s.replace(' ', '_')}__{d.replace(' ', '_')}"

def log_access():
    c = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    with open("results/test_access_log.csv", "a") as f:
        f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')},{c},all_main_tasks,all_v2_methods,locked_test+external_temporal,\"A7 label correction: A3 re-scoring (stored predictions, no refit)\"\n")

def twins(d, sp):
    d = d.merge(sp[["biosample", "split"]], on="biosample")
    ab = d.assign(t=d.drug + ":" + d.measurement_sign.astype(str) + d.measurement.astype(str)).groupby("biosample").t.apply(lambda s: "|".join(sorted(s)))
    g = d.drop_duplicates("biosample").set_index("biosample")
    geno = g.AMR_genotypes.fillna("").map(lambda s: ",".join(sorted(str(s).strip('"').split(","))))
    sig = g.species + "#" + geno + "#" + ab.reindex(g.index)
    trs = set(sig[g.split == "train"])
    return set(sig.index[(g.split == "locked_test") & sig.isin(trs)])

def multi_sub_species(sp):
    lt = sp[sp.split == "locked_test"]; out = []
    for s, g in lt.groupby("species"):
        share = g.submitter.value_counts(normalize=True)
        if (share >= 0.10).sum() >= 2: out.append(s)
    return set(out)

def metrics(P, rows_tr, species, drug, ed):
    bp = E.lookup(species, drug, ed); col = f"p_ns_{ed.replace(' ', '_')}"
    if bp is None or col not in P: return {}
    std = ed.split()[0]; eu = std.upper().startswith("EUCAST")
    def cat(lo, hi): return np.array([categorise(l, h, bp["R"] if eu else bp["S"], bp["R"] if eu else bp["S"], "EUCAST") for l, h in zip(lo, hi)])  # A7: binary NS from S only (CLSI)
    c = cat(P.lo, P.hi); y = np.where(c == "S", 0.0, np.where(np.isin(c, ["I", "R"]), 1.0, np.nan)); keep = ~np.isnan(y)
    ytr, _ = E.truth_ns(rows_tr, species, drug, ed); prev = float(np.nanmean(ytr))
    o = {}
    if keep.sum() >= 10 and len(np.unique(y[keep])) == 2:
        p = P[col].values.astype(float)
        for nm, thr in [("t05", 0.5), ("tprev", prev)]:
            b = binary_metrics(y[keep], p[keep], thr=thr); o[f"bacc_{nm}"] = b["bacc"]; o[f"sens_{nm}"] = b["sens"]; o[f"spec_{nm}"] = b["spec"]
            c3 = np.array([categorise(l, h, bp["S"], bp["R"], std) for l, h in zip(P.lo, P.hi)]); pp = p >= thr
            o[f"vme_std_{nm}"] = float((~pp[c3 == "R"]).mean()) if (c3 == "R").any() else np.nan
            o[f"me_std_{nm}"] = float(pp[c3 == "S"].mean()) if (c3 == "S").any() else np.nan
        o["train_prev"] = prev; o["n_cat"] = int(keep.sum()); o["n_pos"] = int(y[keep].sum())
    return o

def ea(P):
    if P.pred_step.isna().all(): return {}
    s = np.array([step_interval(l, h) for l, h in zip(P.lo, P.hi)])
    a, n = essential_agreement(P.pred_step.values, s[:, 0], s[:, 1]); b, m = essential_agreement(P.pred_step.values, s[:, 0], s[:, 1], exact_only=True)
    return dict(ea_interval=a, ea_exact=b, n_exact=m)

def main():
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    tw = twins(d, sp); ms = multi_sub_species(sp)
    json.dump(dict(n_twins_locked=len(tw), n_locked=int((sp.split == "locked_test").sum()), multi_submitter_species=sorted(ms)), open(f"{OUT}/rescore_subsets.json", "w"), indent=1)
    log_access()
    ts = pd.read_csv("data/splits/task_selection.csv").query("selected"); rows = []
    dd = d.merge(sp[["biosample", "split"]], on="biosample")
    for r in ts.itertuples():
        task = key(r.species, r.drug); tr = dd[(dd.species == r.species) & (dd.drug == r.drug) & (dd.split == "train")]
        for udir in sorted(glob.glob(f"results/runs_v2/{task}__*")):
            method = udir.split("__")[-1]
            for f in sorted(glob.glob(f"{udir}/*/seed_*/predictions.parquet")):
                seed = int(f.split("seed_")[1].split("/")[0]); P0 = pd.read_parquet(f)
                for evset in ["locked_test", "external_temporal"]:
                    Pe = P0[P0.set == evset]
                    subs = {"all": Pe}
                    if evset == "locked_test":
                        subs["no_twins"] = Pe[~Pe.biosample.isin(tw)]
                        if r.species in ms: subs["multi_submitter"] = Pe
                    for sub, P in subs.items():
                        if len(P) < 10: continue
                        base = dict(task=task, species=r.species, method=method, seed=seed, eval_set=evset, subset=sub, n=len(P), **ea(P))
                        for ed in E.EVAL_EDITIONS:
                            m = metrics(P, tr, r.species, r.drug, ed)
                            if m: rows.append(dict(base, edition=ed, **m))
        print(task, flush=True)
    R = pd.DataFrame(rows); R.to_csv(f"{OUT}/rescore_seed_level.csv.gz", index=False)
    num = [c for c in R.columns if c not in ("task", "species", "method", "seed", "eval_set", "subset", "edition")]
    R.groupby(["task", "species", "method", "eval_set", "subset", "edition"])[num].mean().reset_index().to_csv(f"{OUT}/rescore_task_level.csv", index=False)

if __name__ == "__main__": main()
