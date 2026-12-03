#!/usr/bin/env python3
"""Genus-level inference shared by amendment-A7 scripts (moved verbatim from scripts/a7_statistics.py so that it can be imported
without running the A7 statistics pipeline). Clusters = genera (C. coli + C. jejuni merged). Effect = mean of genus means of task-level
differences (median and mean over tasks also given); t-interval over genus means (df = k-1) and t-test p; exact sign-flip p over genera
(with its attainable minimum); null-imposed wild cluster bootstrap-t with Webb six-point weights (B draws)."""
import math, itertools
import numpy as np, pandas as pd
from scipy.stats import t as tdist

SEED = 20261203
GENUS = lambda s: str(s).split()[0]
WEBB = np.array([-math.sqrt(1.5), -1, -math.sqrt(0.5), math.sqrt(0.5), 1, math.sqrt(1.5)])


def genus_level(diff, species, B=9999):
    s = pd.Series(np.asarray(diff, float), index=[GENUS(x) for x in species]).dropna()
    if s.empty: return dict(n_tasks=0)
    g = s.groupby(level=0).mean(); k = len(g); out = dict(n_tasks=int(len(s)), n_genera=k, median_over_tasks=float(s.median()),
                                                          mean_over_tasks=float(s.mean()), genus_means={a: float(b) for a, b in g.items()})
    mean = float(g.mean()); out["mean_of_genus_means"] = mean
    if k < 2: return out
    se = float(g.std(ddof=1) / math.sqrt(k)); q = tdist.ppf(0.975, k - 1)
    tstat = mean / se if se > 0 else np.inf
    out.update(t_ci95=[mean - q * se, mean + q * se], t_p=float(2 * tdist.sf(abs(tstat), k - 1)))
    flips = [abs(np.mean(g.values * np.array(sg))) for sg in itertools.product([1, -1], repeat=k)]
    out["signflip_p"] = float(np.mean([f >= abs(mean) - 1e-15 for f in flips])); out["signflip_min_attainable_p"] = 2 / 2 ** k
    rng = np.random.default_rng(SEED); u = g.values.copy(); ts = []          # null-imposed (restricted: residuals under H0 mean = 0) wild cluster bootstrap-t
    for _ in range(B):
        w = rng.choice(WEBB, k); gs = w * u; m = gs.mean(); sd = gs.std(ddof=1) / math.sqrt(k)
        ts.append(m / sd if sd > 0 else 0.0)
    out["wcb_p"] = float(np.mean(np.abs(ts) >= abs(tstat))); return out
