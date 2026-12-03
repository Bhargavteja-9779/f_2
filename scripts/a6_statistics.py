#!/usr/bin/env python3
"""Amendment A6 statistics (registered). Unit: task (mean over families and, in T1, replicates). Primary contrast in families
whose carriers are >= 50% right-censored: |collapse error| - |interval error| (positive = interval more accurate); secondary:
all families, and signed bias of each estimator. Inference: species-cluster bootstrap 95% CI (10,000, seed 20261203) and
species-level sign-flip (A4/S5 helpers). Inputs: results/a6/t1/*.csv, results/a6/t2/*.csv. Output: results/a6/statistics_a6.json."""
import glob, json
import numpy as np, pandas as pd

src = open("scripts/a4_statistics.py").read().split("tasks = pd.read_csv")[0]
ns = {"__name__": "a4_funcs"}; exec(compile(src, "a4_statistics_funcs", "exec"), ns)
ns["compare"].__globals__["SEED"] = 20261203
both = ns["both"]


def load(part):
    fs = sorted(glob.glob(f"results/a6/{part}/*.csv")); d = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    return d[d.get("skipped", pd.Series(np.nan, index=d.index)).isna()] if "skipped" in d else d


def contrasts(d, truth, ests, group):
    out = {}
    for g, h in d.groupby(group):
        o = {}
        for lab, sel in (("rc_ge_50", h.share_carriers_right_censored >= 0.5), ("all", h.share_carriers_right_censored >= 0)):
            x = h[sel].copy()
            if x.empty: o[lab] = dict(n_tasks=0); continue
            for e in ests: x[f"err_{e}"] = x[f"est_{e}"] - x[truth]
            x["abs_gain"] = x["err_collapse"].abs() - x["err_interval"].abs()
            t = x.groupby(["task", "species"]).agg(abs_gain=("abs_gain", "mean"), **{f"bias_{e}": (f"err_{e}", "mean") for e in ests},
                                                    **{f"mae_{e}": (f"err_{e}", lambda s: s.abs().mean()) for e in ests}).reset_index()
            r = dict(n_families=int(x.groupby(["task", "family"]).ngroups), n_tasks=int(len(t)), n_species=int(t.species.nunique()))
            if len(t) >= 3:
                r["abs_gain"] = both(t.abs_gain.values, t.species.values, "mae")
                for e in ests:
                    r[f"bias_{e}"] = both(t[f"bias_{e}"].values, t.species.values, "mae")
                    r[f"mae_{e}"] = float(t[f"mae_{e}"].mean())
                ci = r["abs_gain"]["ci95"]; sl = r["abs_gain"]["species_level"]
                r["verdict"] = ("interval more accurate (supported)" if ci[0] > 0 and sl.get("signflip_p", 1) < 0.05 else
                                "interval more accurate (task level only)" if ci[0] > 0 else
                                "collapse more accurate" if ci[1] < 0 else "inconclusive")
            o[lab] = r
        out[str(g)] = o
    return out


def main():
    S = {}
    t1 = load("t1"); t1["est_truth"] = t1.true_shift
    S["T1"] = contrasts(t1, "true_shift", ["interval", "interval_ridge", "collapse"], "dist")
    t2 = load("t2")
    S["T2"] = contrasts(t2, "ref_shift", ["interval", "collapse"], "scenario")
    S["T2_realised"] = {s: dict(right=float(g.groupby("task").realised_right.first().median()), left=float(g.groupby("task").realised_left.first().median()))
                        for s, g in t2.groupby("scenario")}
    json.dump(S, open("results/a6/statistics_a6.json", "w"), indent=1, default=float)
    for part in ("T1", "T2"):
        for g, o in S[part].items():
            r = o["rc_ge_50"]
            if "abs_gain" in r:
                print(part, g, r["n_tasks"], r["n_species"], "gain %+.2f [%+.2f,%+.2f] sp_p %.3f" % (r["abs_gain"]["mean"], *r["abs_gain"]["ci95"], r["abs_gain"]["species_level"].get("signflip_p", np.nan)),
                      "bias int %+.2f [%+.2f,%+.2f] col %+.2f" % (r["bias_interval"]["mean"], *r["bias_interval"]["ci95"], r["bias_collapse"]["mean"]),
                      "MAE int %.2f col %.2f" % (r["mae_interval"], r["mae_collapse"]), r["verdict"])
            else:
                print(part, g, r)


if __name__ == "__main__":
    main()
