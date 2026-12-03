#!/usr/bin/env python3
"""Amendment A7 V1 + V3: re-scoring of stored v2 release predictions (no refitting). Logs ONE access row per part.
V1: every stored method re-scored under the corrected binary truth (I/R-spanning censored readings = NS; fixed-clavulanate
    amoxicillin-clavulanate excluded from CLSI truth and EA; SXT strings with ratio != 1:19 excluded), next to the pre-A7 truth.
    Subsets: all | independent (extended alias rule, per set) | bmd_only.
V3: two-stage bootstrap (genus, then test laboratory within genus) of task-level contrasts F1 (all - exact-only), F3 (AFT - rule),
    F4 (AFT - binary classifier) on the corrected truth.
Outputs: results/a7/rescore_task_level.csv, results/a7/isolate_preds.parquet, results/a7/rescore_subsets.json, results/a7/labboot.json"""
import os, sys, glob, json, re, subprocess, datetime
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.mic import step_interval
from bpdrift.metrics import binary_metrics, essential_agreement

DATA = "data/frozen/mic_long_v2.parquet"; SPLITS = "data/splits/isolate_splits.csv"; OUT = "results/a7"; ED = "CLSI 2026"
METHODS = ["aft_xgb", "abl_aft_drop_censored", "abl_aft_exactified", "amrfinder_rule", "binary_harmonised", "binary_deposited",
           "reg_exact_xgb", "multiclass_xgb", "linear_interval", "majority", "aft_hier", "binary_harmonised_hier"]
BOOT_METHODS = ["aft_xgb", "abl_aft_drop_censored", "amrfinder_rule", "binary_harmonised"]
GENUS = lambda s: s.split()[0]


def norm(g):
    return re.sub(r"[^a-z0-9 ]", "", str(g).lower()).strip()


def alias(g):
    """A7/V3 extended alias rule: A4/S7 rule t2 plus normalised-string merges of the same institution."""
    g = norm(g)
    rules = [(("fda", "food and drug administration", "cfsan", "center for veterinary medicine"), "FDA"),
             (("jcvi", "j craig venter", "craig venter"), "JCVI"), (("louisiana", "laddl", "lsu "), "LSU"),
             (("melbourne",), "UMelb"), (("larissa",), "Larissa"), (("sastra",), "SASTRA"), (("gamaleya",), "Gamaleya"),
             (("south dakota", "sdsu"), "SDSU"), (("ohio department of agriculture",), "OhioDA"), (("vetlirn",), "VetLIRN"),
             (("narms", "national antimicrobial resistance monitoring"), "NARMS"), (("cdc", "centers for disease control"), "CDC")]
    for keys, v in rules:
        if any(k in g or g == k.strip() for k in keys): return v
    return g


def log_access(reason):
    c = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    with open("results/test_access_log.csv", "a") as f:
        f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')},{c},all_main_tasks,{'+'.join(METHODS)},locked_test+external_temporal,\"{reason}\"\n")


def main():
    os.makedirs(OUT, exist_ok=True)
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    g = d.drop_duplicates("biosample").set_index("biosample").join(sp.set_index("biosample")[["split"]], how="inner")
    g["alias"] = sp.set_index("biosample").submitter.reindex(g.index).map(alias)
    tr = g[g.split == "train"]; tr_alias = tr.groupby("species").alias.apply(set); tr_bp = set(tr.bioproject.dropna()); tr_snp = set(tr.PDS_acc.dropna())
    lt = g[g.split != "train"]
    indep = np.array([(b not in tr_bp) and (p not in tr_snp) and (a not in tr_alias.get(s, set())) for a, b, p, s in zip(lt.alias, lt.bioproject, lt.PDS_acc, lt.species)])
    IND = set(lt.index[indep]); ALIAS = g.alias.to_dict()
    sub = dict(independent_locked=int((indep & (lt.split == "locked_test").values).sum()), independent_external=int((indep & (lt.split == "external_temporal").values).sum()),
               n_locked=int((lt.split == "locked_test").sum()), n_external=int((lt.split == "external_temporal").sum()),
               locked_from_training_institution=float(np.mean([a in tr_alias.get(s, set()) for a, s in zip(lt[lt.split == "locked_test"].alias, lt[lt.split == "locked_test"].species)])))
    json.dump(sub, open(f"{OUT}/rescore_subsets.json", "w"), indent=1)
    log_access("A7 truth fix re-scoring (stored predictions, no refit)")
    ts = pd.read_csv("data/splits/task_selection.csv").query("selected"); rows = []; iso = []
    meas = d.set_index(["biosample", "drug"]).measurement
    for r in ts.itertuples():
        task = f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}"; bp = E.lookup(r.species, r.drug, ED)
        if bp is None: continue
        dtr = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp[["biosample", "split"]], on="biosample")
        dtr = dtr[dtr.split == "train"]; prev = float(np.nanmean(E.truth_ns(dtr, r.species, r.drug, ED)[0])); cache = {}
        x = d[(d.species == r.species) & (d.drug == r.drug)].drop_duplicates("biosample").set_index("biosample")
        for m in METHODS:
            fs = sorted(glob.glob(f"results/runs_v2/{task}__{m}/*/seed_*/predictions.parquet"))
            if not fs: continue
            P = pd.concat([pd.read_parquet(f) for f in fs]); num = ["pred_step", "p_ns_CLSI_2026"]
            P = P.groupby(["biosample", "set"], sort=False).agg(lo=("lo", "first"), hi=("hi", "first"), **{c: (c, "mean") for c in num}).reset_index()
            for evset in ["locked_test", "external_temporal"]:
                Pe = P[P.set == evset].reset_index(drop=True)
                if Pe.empty: continue
                ck = (evset, tuple(Pe.biosample))
                if ck not in cache:
                    Pe["measurement"] = [meas.get((b, r.drug)) for b in Pe.biosample]
                    yn, _ = E.truth_ns(Pe, r.species, r.drug, ED)                                   # corrected (v7)
                    c2 = np.array([categorise(l, h, bp["S"], bp["R"], "CLSI") for l, h in zip(Pe.lo, Pe.hi)])
                    yo = np.where(c2 == "S", 0.0, np.where(np.isin(c2, ["I", "R"]), 1.0, np.nan))  # pre-A7
                    st = np.array([step_interval(l, h) for l, h in zip(Pe.lo, Pe.hi)], float).reshape(-1, 2)
                    bad = E.qc_exclude(Pe, r.drug, "any", for_ea=True); st_n = st.copy(); st_n[bad] = np.nan
                    pl = x.laboratory_typing_platform.reindex(Pe.biosample).fillna("").str.lower().values
                    me = x.laboratory_typing_method_version_or_reagent.reindex(Pe.biosample).fillna("").str.lower().values
                    bmd = np.array([bool(re.search(r"sensitit|microscan|broth microdilution", a)) and not re.search(r"etest|e-test|gradient|strip", a + " " + b) for a, b in zip(pl, me)])
                    masks = {"all": np.ones(len(Pe), bool), "independent": Pe.biosample.isin(IND).values, "bmd_only": bmd}
                    cache[ck] = (yn, yo, st, st_n, masks, c2)
                yn, yo, st, st_n, masks, c2 = cache[ck]; p = Pe.p_ns_CLSI_2026.values.astype(float)
                if m in BOOT_METHODS:
                    iso.append(pd.DataFrame(dict(task=task, species=r.species, eval_set=evset, method=m, biosample=Pe.biosample,
                                                 lab=Pe.biosample.map(ALIAS), p=p, y_v7=yn, y_v2=yo)))
                for sb, mk in masks.items():
                    if mk.sum() < 10: continue
                    o = dict(task=task, species=r.species, method=m, eval_set=evset, subset=sb, n=int(mk.sum()))
                    if not np.all(np.isnan(Pe.pred_step.values)):
                        for tag, S_ in (("v2", st), ("v7", st_n)):
                            o[f"ea_interval_{tag}"] = essential_agreement(Pe.pred_step.values[mk], S_[mk, 0], S_[mk, 1])[0]
                            o[f"ea_exact_{tag}"] = essential_agreement(Pe.pred_step.values[mk], S_[mk, 0], S_[mk, 1], exact_only=True)[0]
                    for tag, y in (("v2", yo), ("v7", yn)):
                        keep = mk & ~np.isnan(y)
                        o[f"n_cat_{tag}"] = int(keep.sum())
                        if keep.sum() >= 10 and len(np.unique(y[keep])) == 2:
                            for nm, thr in [("t05", 0.5), ("tprev", prev)]:
                                o[f"bacc_{nm}_{tag}"] = binary_metrics(y[keep], p[keep], thr=thr)["bacc"]
                    rows.append(o)
        print(task, flush=True)
    pd.DataFrame(rows).to_csv(f"{OUT}/rescore_task_level.csv", index=False)
    pd.concat(iso).to_parquet(f"{OUT}/isolate_preds.parquet", index=False)


def bacc(y, p):
    k = ~np.isnan(y); y, p = y[k], p[k] >= 0.5
    if len(np.unique(y)) < 2: return np.nan
    return 0.5 * (p[y == 1].mean() + (~p[y == 0]).mean())


def labboot(B=2000, seed=20261203):
    """V3: genus -> test laboratory (within genus) two-stage bootstrap of task-level bAcc contrasts on the corrected truth."""
    log_access("A7 lab-clustered re-scoring (stored predictions, no refit)")
    I = pd.read_parquet(f"{OUT}/isolate_preds.parquet"); I["genus"] = I.species.map(GENUS)
    W = I.pivot_table(index=["task", "genus", "eval_set", "biosample", "lab", "y_v7"], columns="method", values="p").reset_index()
    pairs = dict(F1_all_minus_exact_only=("aft_xgb", "abl_aft_drop_censored"), F3_aft_minus_rule=("aft_xgb", "amrfinder_rule"),
                 F4_aft_minus_binary=("aft_xgb", "binary_harmonised"))
    rng = np.random.default_rng(seed); out = {}
    for ev in ["locked_test", "external_temporal"]:
        X = W[W.eval_set == ev]; genera = sorted(X.genus.unique()); labs = {gn: sorted(X[X.genus == gn].lab.unique()) for gn in genera}
        def stat(df):
            res = {}
            for k, (a, b) in pairs.items():
                grp = df.groupby("task")
                t = [bacc(gg.y_v7.values, gg[a].values) - bacc(gg.y_v7.values, gg[b].values) for _, gg in grp]
                gm = pd.Series(t, index=grp.genus.first().values).dropna()
                res[k] = float(gm.groupby(level=0).mean().mean()) if len(gm) else np.nan
            return res
        point = stat(X); draws = {k: [] for k in pairs}
        byg = {gn: {lb: X[(X.genus == gn) & (X.lab == lb)] for lb in labs[gn]} for gn in genera}
        for _ in range(B):
            parts = []
            for gi, gn in enumerate(rng.choice(genera, len(genera), replace=True)):
                ls = rng.choice(labs[gn], len(labs[gn]), replace=True)
                for li, lb in enumerate(ls):
                    q = byg[gn][lb].copy(); q["task"] = q.task + f"#{gi}"; q["genus"] = q.genus + f"#{gi}"; parts.append(q)
            s = stat(pd.concat(parts))
            for k in pairs: draws[k].append(s[k])
        out[ev] = {k: dict(point=point[k], ci95=[float(np.nanpercentile(draws[k], 2.5)), float(np.nanpercentile(draws[k], 97.5))],
                           n_genera=len(genera), n_labs={gn: len(v) for gn, v in labs.items()}) for k in pairs}
    json.dump(out, open(f"{OUT}/labboot.json", "w"), indent=1)


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "rescore"
    main() if part == "rescore" else labboot()
