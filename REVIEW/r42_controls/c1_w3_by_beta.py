"""R42 control 1: is the F7 simulation advantage produced by the generating shift range (0-10 dilutions)?
Training-design simulation outputs only (results/a7/w3). Rep-level errors vs oracle, stratified by beta_generating."""
import glob, numpy as np, pandas as pd
D = pd.concat([pd.read_csv(f) for f in glob.glob("results/a7/w3/*.csv")])
D = D[D["skipped"].isna()] if "skipped" in D else D
for t in ["interval", "collapse", "exact_only"]:
    D["ae_" + t] = (D["est_" + t] - D.est_oracle).abs(); D["e_" + t] = D["est_" + t] - D.est_oracle
D["bbin"] = pd.cut(D.beta_generating, [-0.5, 2.5, 4.5, 6.5, 8.5, 10.5], labels=["0-2", "3-4", "5-6", "7-8", "9-10"])
g = D.groupby("bbin", observed=True)
print(g.agg(n=("rep", "size"), rc=("share_carriers_right_censored", "mean"), bias_int=("e_interval", "mean"), bias_col=("e_collapse", "mean"),
            mae_int=("ae_interval", "mean"), mae_col=("ae_collapse", "mean")).round(3).to_string())
print("\nby right-censored share of carriers (rep level):")
D["rcbin"] = pd.cut(D.share_carriers_right_censored, [-0.01, 0.1, 0.5, 0.9, 1.0])
print(D.groupby("rcbin", observed=True).agg(n=("rep", "size"), beta=("beta_generating", "mean"), mae_int=("ae_interval", "mean"),
      mae_col=("ae_collapse", "mean"), bias_int=("e_interval", "mean"), bias_col=("e_collapse", "mean")).round(3).to_string())
# Task-level contrast within realistic shifts (beta<=4), genus means
G = lambda s: s.split()[0]
for lab, m in [("beta<=4", D.beta_generating <= 4), ("beta>=6", D.beta_generating >= 6), ("all", D.beta_generating >= 0)]:
    T = D[m].groupby(["task", "species"]).apply(lambda x: (x.ae_collapse - x.ae_interval).mean()).reset_index(name="d")
    gm = T.groupby(T.species.map(G)).d.mean()
    print(lab, "n_rows", int(m.sum()), "genus means", gm.round(3).to_dict(), "mean", round(gm.mean(), 3))
print("\nshare of family-level families (F7 stratum rc>=0.5):", (pd.read_csv("results/a7/w3_family_level.csv").rc >= .5).mean())
