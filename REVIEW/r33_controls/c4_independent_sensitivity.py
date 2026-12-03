"""R33 control 4: robustness of the 'independent locked-test' AFT-minus-rule contrast (manuscript -0.056) to tiny tasks.
Uses committed stored scores in results/a4/rescore_task_level.csv (seed-level rows averaged per task); no refit, no new test access."""
import pandas as pd, numpy as np
r = pd.read_csv("results/a4/rescore_task_level.csv")
rng = np.random.default_rng(1)
def contrast(es, sub, a="aft_xgb", b="amrfinder_rule", col="bacc_t05"):
    x = r[(r.eval_set==es)&(r.subset==sub)&(r.method.isin([a,b]))]
    p = x.pivot_table(index=["task","species"], columns="method", values=[col,"n_pos","n_cat"], aggfunc="mean").dropna()
    df = pd.DataFrame({"diff": p[col][a]-p[col][b], "pos": p["n_pos"][a], "neg": p["n_cat"][a]-p["n_pos"][a]}).reset_index()
    df["minority"] = np.minimum(df.pos, df.neg)
    return df
def sp_boot(df, B=4000):
    sps = df.species.unique(); out=[]
    for _ in range(B):
        s = rng.choice(sps, len(sps)); vals=[]
        for sp in s:
            g = df[df.species==sp]; vals.append(g["diff"].values[rng.integers(0,len(g),len(g))])
        out.append(np.concatenate(vals).mean())
    return np.percentile(out,[2.5,97.5])
for es in ["locked_test","external_temporal"]:
  for a,b in [("aft_xgb","amrfinder_rule"),("binary_harmonised","amrfinder_rule"),("aft_xgb","abl_aft_drop_censored")]:
    df = contrast(es,"independent",a,b)
    for thr in [0,1,10,20]:
        g = df[df.minority>=thr]
        if len(g)<5: continue
        w = g.minority
        print(f"{es:18s} {a}-{b:22s} minority>={thr:2d}: tasks={len(g):2d} species={g.species.nunique()} mean={g['diff'].mean():+.3f} median={g['diff'].median():+.3f} minority-weighted={np.average(g['diff'],weights=w):+.3f} CI={np.round(sp_boot(g,1500),3)}")
