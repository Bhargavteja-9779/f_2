#!/usr/bin/env python3
"""Amendment A4 S7: re-scoring of stored v2 release predictions (no refitting). Logs ONE access row (reason "A4 re-scoring").
Subsets of each evaluation set (CLSI 2026, threshold 0.5 and training prevalence):
  all | independent (locked test: submitter not an alias of a TRAIN submitter of the species under the fixed rule t2 of
  REVIEW/r25_controls/alias.py, no BioProject and no PDS SNP cluster shared with TRAIN) | novel_genotype (sorted genotype
  string absent from TRAIN of the species) | human_only (host Homo sapiens) | bmd_only (Sensititre/MicroScan/broth
  microdilution platform; Vitek, Phoenix, other, missing and any gradient-strip record excluded).
Then reruns the error analysis (within +-1 dilution) for aft_xgb and aft_hier (scripts/extra_analyses.py --part errors).
Output: results/a4/rescore_task_level.csv, results/a4/rescore_subsets.json"""
import os, sys, glob, json, re, subprocess
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
import a3_rescore as A3R

OUT = "results/a4"; ED = "CLSI 2026"
METHODS = ["aft_xgb", "abl_aft_drop_censored", "abl_aft_exactified", "amrfinder_rule", "binary_harmonised", "binary_deposited",
           "reg_exact_xgb", "multiclass_xgb", "linear_interval", "majority", "aft_hier", "binary_harmonised_hier"]

def alias(g):
    g = str(g)
    if g in ("FDA-CVM", "FDA-CFSAN", "FDA (unspecified centre)", "us food and drug administration"): return "FDA"
    if g in ("jcvi", "j craig venter institute"): return "JCVI"
    for k, v in [("louisiana", "LSU/LADDL"), ("melbourne", "UMelb"), ("larissa", "Larissa"), ("sastra", "SASTRA"), ("gamaleya", "Gamaleya"),
                 ("south dakota", "SDSU"), ("sdsu", "SDSU"), ("ohio department of agriculture", "OhioDA"), ("vetlirn", "VetLIRN"), ("narms", "NARMS")]:
        if k in g: return v
    if g == "national antimicrobial resistance monitoring system": return "NARMS"
    return g

def subsets(d, sp):
    g = d.drop_duplicates("biosample").set_index("biosample").join(sp.set_index("biosample")[["split"]], how="inner")
    g["alias"] = sp.set_index("biosample").submitter.reindex(g.index).map(alias)
    geno = g.AMR_genotypes.fillna("").map(lambda s: ",".join(sorted(str(s).strip('"').split(","))))
    tr = g[g.split == "train"]; out = {}
    tr_alias = tr.groupby("species").alias.apply(set); tr_bp = set(tr.bioproject.dropna()); tr_snp = set(tr.PDS_acc.dropna())
    tr_geno = (tr.species + "#" + geno[tr.index]).pipe(set)
    lt = g[g.split != "train"]
    indep = [(b not in tr_bp) and (p not in tr_snp) and (a not in tr_alias.get(s, set())) for a, b, p, s in zip(lt.alias, lt.bioproject, lt.PDS_acc, lt.species)]
    out["independent"] = set(lt.index[np.array(indep)])
    out["novel_genotype"] = set(lt.index[~(lt.species + "#" + geno[lt.index]).isin(tr_geno)])
    out["human_only"] = set(lt.index[lt.host.fillna("") == "Homo sapiens"])
    return out

def bmd_mask(P, d):
    x = d.drop_duplicates(["biosample", "drug"]).set_index("biosample")
    pl = x.laboratory_typing_platform.reindex(P.biosample).fillna("").str.lower().values
    me = x.laboratory_typing_method_version_or_reagent.reindex(P.biosample).fillna("").str.lower().values
    ok = np.array([bool(re.search(r"sensitit|microscan|broth microdilution", a)) and not re.search(r"etest|e-test|gradient|strip", a + " " + b) for a, b in zip(pl, me)])
    return ok

def main():
    d = pd.read_parquet(A3R.DATA); sp = pd.read_csv(A3R.SPLITS)
    SS = subsets(d, sp)
    json.dump({k: len(v) for k, v in SS.items()} | dict(n_locked=int((sp.split == "locked_test").sum()), n_external=int((sp.split == "external_temporal").sum())),
              open(f"{OUT}/rescore_subsets.json", "w"), indent=1)
    c = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    import datetime
    with open("results/test_access_log.csv", "a") as f:
        f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')},{c},all_main_tasks,{'+'.join(METHODS)},locked_test+external_temporal,\"A4 re-scoring (stored predictions, no refit; restarted after a slow first run was stopped)\"\n")
    ts = pd.read_csv("data/splits/task_selection.csv").query("selected"); rows = []
    dd = d.merge(sp[["biosample", "split"]], on="biosample")
    from bpdrift.interpret import categorise
    from bpdrift.mic import step_interval
    from bpdrift.metrics import binary_metrics, essential_agreement
    for r in ts.itertuples():
        task = A3R.key(r.species, r.drug); tr = dd[(dd.species == r.species) & (dd.drug == r.drug) & (dd.split == "train")]
        dtask = d[(d.species == r.species) & (d.drug == r.drug)]; bp = E.lookup(r.species, r.drug, ED)
        if bp is None: continue
        ytr, _ = E.truth_ns(tr, r.species, r.drug, ED); prev = float(np.nanmean(ytr)); cache = {}
        for m in METHODS:
            for f in sorted(glob.glob(f"results/runs_v2/{task}__{m}/*/seed_*/predictions.parquet")):
                seed = int(f.split("seed_")[1].split("/")[0]); P0 = pd.read_parquet(f)
                for evset in ["locked_test", "external_temporal"]:
                    Pe = P0[P0.set == evset].reset_index(drop=True)
                    ck = (evset, tuple(Pe.biosample))
                    if ck not in cache:                      # labels depend only on the evaluation rows, not on the method/seed
                        c = np.array([categorise(l, h, bp["S"], bp["R"], "CLSI") for l, h in zip(Pe.lo, Pe.hi)])
                        y = np.where(c == "S", 0.0, np.where(np.isin(c, ["I", "R"]), 1.0, np.nan))
                        st = np.array([step_interval(l, h) for l, h in zip(Pe.lo, Pe.hi)]).reshape(-1, 2)
                        masks = {"all": np.ones(len(Pe), bool), "bmd_only": bmd_mask(Pe, dtask)}
                        for k, v in SS.items(): masks[k] = Pe.biosample.isin(v).values
                        cache[ck] = (c, y, st, masks)
                    c, y, st, masks = cache[ck]; p = Pe["p_ns_CLSI_2026"].values.astype(float) if "p_ns_CLSI_2026" in Pe else None
                    for sub, mk in masks.items():
                        if mk.sum() < 10 or p is None: continue
                        keep = mk & ~np.isnan(y); o = dict(task=task, species=r.species, method=m, seed=seed, eval_set=evset, subset=sub, n=int(mk.sum()))
                        if not Pe.pred_step.isna().all():
                            a, n = essential_agreement(Pe.pred_step.values[mk], st[mk, 0], st[mk, 1]); b, nn = essential_agreement(Pe.pred_step.values[mk], st[mk, 0], st[mk, 1], exact_only=True)
                            o.update(ea_interval=a, ea_exact=b, n_exact=nn)
                        if keep.sum() >= 10 and len(np.unique(y[keep])) == 2:
                            for nm, thr in [("t05", 0.5), ("tprev", prev)]:
                                bm = binary_metrics(y[keep], p[keep], thr=thr); o[f"bacc_{nm}"] = bm["bacc"]; o[f"sens_{nm}"] = bm["sens"]; o[f"spec_{nm}"] = bm["spec"]
                                pp = p[mk] >= thr; cc = c[mk]
                                o[f"vme_std_{nm}"] = float((~pp[cc == "R"]).mean()) if (cc == "R").any() else np.nan
                                o[f"me_std_{nm}"] = float(pp[cc == "S"].mean()) if (cc == "S").any() else np.nan
                            o["train_prev"] = prev; o["n_cat"] = int(keep.sum()); o["n_pos"] = int(y[keep].sum())
                        rows.append(o)
        print(task, flush=True)
    R = pd.DataFrame(rows); num = [c for c in R.columns if c not in ("task", "species", "method", "seed", "eval_set", "subset")]
    R.groupby(["task", "species", "method", "eval_set", "subset"])[num].mean().reset_index().to_csv(f"{OUT}/rescore_task_level.csv", index=False)
    for m in ["aft_xgb", "aft_hier"]:
        subprocess.run([sys.executable, "scripts/extra_analyses.py", "--part", "errors", "--method", m], check=True)

if __name__ == "__main__": main()
