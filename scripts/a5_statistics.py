#!/usr/bin/env python3
"""Amendment A5 statistics (registered in experiments/PREREGISTRATION.md, Amendment A5). TRAIN-only inner folds.
Cell = (task, standard, S, R); editions sharing a breakpoint pair within task and standard are merged (identical scores).
Cell difference = mean over the 5 inner folds of bAcc(interval) - bAcc(collapse). A cell is excluded if any fold has
< 10 categorised validation records of either class (bAcc missing). Covariate: share of TRAIN records category-indeterminate.
A5-H1: straddling cells (indeterminate share >= 5%): per-task mean difference; species-cluster bootstrap 95% CI (10,000,
       seed 20261203) and species-level sign-flip p; supported iff CI excludes 0 with positive mean AND sign-flip p < 0.05.
A5-H2: cells with share < 1%: per-task mean difference; equivalent iff 90% species-cluster CI within +-0.02.
A5-H3: all cells: Spearman rho(share, difference); species-cluster bootstrap 95% CI of rho (> 0 iff CI excludes 0 above).
Inputs: results/a5/folds/*.csv, results/a5/cells.csv. Outputs: results/a5/statistics_a5.json, results/a5/cell_level.csv,
results/a5/task_standard_descriptive.csv."""
import glob, json, os, sys
sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import spearmanr

src = open("scripts/a4_statistics.py").read().split("tasks = pd.read_csv")[0]   # reuse compare/species_level/both
ns = {"__name__": "a4_funcs"}; exec(compile(src, "a4_statistics_funcs", "exec"), ns)
SEED = 20261203; NB = 10000; OUT = os.environ.get("A5_OUT", "results/a5")
# the A3 helpers read SEED from the namespace in which cluster_boot was defined: set the A5 seed there
ns["compare"].__globals__["SEED"] = SEED
both = ns["both"]; species_level = ns["species_level"]
STRADDLE, DETERMINATE = 0.05, 0.01


def cell_table(min_folds=5):
    f = pd.concat([pd.read_csv(x) for x in sorted(glob.glob(f"{OUT}/folds/*.csv"))], ignore_index=True)
    c = pd.read_csv(f"{OUT}/cells.csv")
    key = ["task", "species", "drug", "standard", "S", "R"]
    # merge editions with identical breakpoints; scores are identical within a merged cell (checked below)
    g = f.groupby(key + ["fold", "treatment"])["bacc"]
    spread = (g.max() - g.min()).fillna(0).max()
    assert spread < 1e-12, f"editions with identical breakpoints gave different scores ({spread})"
    fold = g.first().unstack("treatment")
    fold["diff"] = fold["interval"] - fold["collapse"]
    per = fold.reset_index().groupby(key).agg(n_folds=("fold", "nunique"), n_missing=("diff", lambda s: int(s.isna().sum())),
                                               n_ok=("diff", lambda s: int(s.notna().sum())),
                                               diff=("diff", "mean"), bacc_interval=("interval", "mean"), bacc_collapse=("collapse", "mean"))
    eds = f.groupby(key)["edition"].apply(lambda s: ";".join(sorted(set(s))))
    share = c.groupby(key)["indeterminate_share"].agg(["min", "max"])
    assert (share["max"] - share["min"]).max() < 1e-12
    per = per.join(eds.rename("editions")).join(share["min"].rename("indeterminate_share")).reset_index()
    per["included"] = (per.n_ok >= min_folds) & (per.n_folds == 5)
    per.loc[~per.included, "diff"] = np.nan
    return per, c


def task_means(cells, sel):
    d = cells[sel & cells.included].groupby(["task", "species"])["diff"].mean().reset_index()
    return d


def rho_boot(cells):
    rng = np.random.default_rng(SEED); d = cells[cells.included]
    by_sp = {s: [g for _, g in gs.groupby("task")] for s, gs in d.groupby("species")}
    sps = list(by_sp); out = []
    for _ in range(NB):
        parts = []
        for j in rng.integers(0, len(sps), len(sps)):
            ts = by_sp[sps[j]]; parts += [ts[k] for k in rng.integers(0, len(ts), len(ts))]
        b = pd.concat(parts)
        out.append(spearmanr(b.indeterminate_share, b["diff"]).statistic if b.indeterminate_share.nunique() > 1 else np.nan)
    return np.array(out)


def analyse(cells, c):
    S = dict(n_tasks_with_folds=int(cells.task.nunique()), n_cells=int(len(cells)), n_cells_included=int(cells.included.sum()),
             n_editions_scored=int(c.edition.nunique()), seed=SEED, n_boot=NB, thresholds=dict(straddle=STRADDLE, determinate=DETERMINATE))
    # H1
    h1 = task_means(cells, cells.indeterminate_share >= STRADDLE)
    r1 = both(h1["diff"].values, h1.species.values, "bacc") if len(h1) >= 3 else dict(n_tasks=int(len(h1)))
    sl = r1.get("species_level", {})
    r1["registered_verdict"] = "not testable (fewer than 3 tasks with an eligible straddling cell)" if len(h1) < 3 else ("supported" if r1.get("mean", 0) > 0 and r1.get("ci95", [0, 0])[0] > 0 and sl.get("signflip_p", 1) < 0.05
                                else "not supported")
    r1["n_cells"] = int((cells.included & (cells.indeterminate_share >= STRADDLE)).sum())
    S["H1_straddling"] = r1
    # H2
    h2 = task_means(cells, cells.indeterminate_share < DETERMINATE)
    r2 = both(h2["diff"].values, h2.species.values, "bacc") if len(h2) >= 3 else dict(n_tasks=int(len(h2)))
    r2["registered_verdict"] = "equivalent" if (r2.get("ci90", [-1, 1])[0] > -0.02 and r2.get("ci90", [-1, 1])[1] < 0.02) else "not shown equivalent"
    r2["n_cells"] = int((cells.included & (cells.indeterminate_share < DETERMINATE)).sum())
    S["H2_determinate"] = r2
    # intermediate band, descriptive only
    h12 = task_means(cells, (cells.indeterminate_share >= DETERMINATE) & (cells.indeterminate_share < STRADDLE))
    S["descriptive_intermediate_1_to_5pct"] = dict(n_tasks=int(len(h12)), mean=float(h12["diff"].mean()) if len(h12) else None)
    # H3
    inc = cells[cells.included]
    rho = float(spearmanr(inc.indeterminate_share, inc["diff"]).statistic)
    rb = rho_boot(cells); lo, hi = np.nanpercentile(rb, [2.5, 97.5])
    S["H3_spearman"] = dict(rho=rho, ci95=[float(lo), float(hi)], n_cells=int(len(inc)), n_tasks=int(inc.task.nunique()),
                            n_species=int(inc.species.nunique()), registered_verdict="supported (rho > 0)" if lo > 0 else "not supported")
    # descriptive: per task-standard
    ts = c.groupby(["task", "species", "drug", "standard"]).apply(
        lambda g: pd.Series(dict(n_editions=len(g), n_breakpoint_pairs=int(g[["S", "R"]].drop_duplicates().shape[0]),
                                 revised_in=";".join(g.sort_values("edition").assign(p=lambda x: list(zip(x.S, x.R)))
                                                     .pipe(lambda x: x[x.p != x.p.shift()]).edition.iloc[1:]),
                                 min_share=g.indeterminate_share.min(), max_share=g.indeterminate_share.max(),
                                 any_ge5=bool((g.indeterminate_share >= STRADDLE).any())))).reset_index()
    ts.to_csv(f"{OUT}/task_standard_descriptive.csv", index=False)
    S["descriptive"] = dict(n_task_standard=int(len(ts)), share_any_edition_ge5pct=float(ts.any_ge5.mean()),
                            n_any_edition_ge5pct=int(ts.any_ge5.sum()),
                            share_revised=float((ts.n_breakpoint_pairs > 1).mean()),
                            by_standard={s: dict(n=int(len(g)), share_any_ge5=float(g.any_ge5.mean()), share_revised=float((g.n_breakpoint_pairs > 1).mean()))
                                         for s, g in ts.groupby("standard")})
    # within-task contrast: tasks with both a straddling and a determinate cell (same data, same fits; only the scoring differs)
    w = cells[cells.included].assign(band=lambda x: np.where(x.indeterminate_share >= STRADDLE, "s", np.where(x.indeterminate_share < DETERMINATE, "d", "m")))
    p = w[w.band != "m"].groupby(["task", "species", "band"])["diff"].mean().unstack("band").dropna()
    if {"s", "d"} <= set(p.columns) and len(p) >= 3:
        r = both((p["s"] - p["d"]).values, p.reset_index().species.values, "bacc"); r["n_tasks"] = int(len(p))
        S["descriptive_within_task_straddling_minus_determinate"] = r
    return S


def main():
    cells, c = cell_table(5)
    cells.to_csv(f"{OUT}/cell_level.csv", index=False)
    S = analyse(cells, c)
    S["excluded_straddling_cells"] = int((~cells.included & (cells.indeterminate_share >= STRADDLE)).sum())
    S["n_cells_straddling_any"] = int((cells.indeterminate_share >= STRADDLE).sum())
    S["n_cells_any"] = int(len(cells))
    cx, _ = cell_table(3)
    cx.to_csv(f"{OUT}/cell_level_D14.csv", index=False)
    S["D14_exploratory_min3folds"] = analyse(cx, c)
    json.dump(S, open(f"{OUT}/statistics_a5.json", "w"), indent=1, default=float)
    for lab, T in (("registered", S), ("D14", S["D14_exploratory_min3folds"])):
      print(lab, json.dumps({k: (v.get("registered_verdict"), v.get("mean", v.get("rho")), v.get("ci95")) for k, v in T.items()
                      if isinstance(v, dict) and "registered_verdict" in v}, indent=1))


if __name__ == "__main__":
    main()
