#!/usr/bin/env python3
"""Figure 8: external replication (A8) and training-only diagnostic (A9) of the discard penalty.
A: per-task discard penalty NCBI locked test vs EBI (A8). B: D_min (NCBI TRAIN) vs penalty in three test sets (A9).
C: registered A8 contrasts, NCBI locked estimate vs EBI estimate with genus-level 95% CI.
Inputs: results/a9/diagnostic.csv, results/a8/statistics_a8.json, results/a7/statistics_a7.json. Output: figures/Figure8_external_replication.png/.tiff"""
import json
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image

BLUE, ORANGE, AQUA, INK, MUTED, GRID = "#257de0", "#f47230", "#00b894", "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6})
D = pd.read_csv("results/a9/diagnostic.csv"); A8 = json.load(open("results/a8/statistics_a8.json")); A9 = json.load(open("results/a9/statistics_a9.json"))
fig, ax = plt.subplots(1, 3, figsize=(7.4, 3.3), gridspec_kw=dict(width_ratios=[1, 1.15, 1.1]))
# A
a = ax[0]; x = D.O1_ncbi_locked; y = D.O3_ebi; m = x.notna() & y.notna()
a.plot([-0.1, 0.6], [-0.1, 0.6], color=MUTED, lw=0.8, ls="--", zorder=1)
a.scatter(x[m], y[m], s=18, color=BLUE, edgecolor="white", linewidth=0.8, zorder=3)
r = A8["family"]["C1_aft_minus_drop_censored_bacc"]["spearman_task_ncbi_vs_ebi"]
a.set_xlabel("Discard penalty, NCBI locked test"); a.set_ylabel("Discard penalty, EBI (independent)")
a.text(0.97, 0.03, f"Spearman ρ = {r['rho']:.2f}\n{r['n']} tasks", transform=a.transAxes, va="bottom", ha="right", color=INK)
a.set_title("A  Replication across archives", loc="left", fontsize=8.5, color=INK, fontweight="bold")
# B
b = ax[1]
for col, c, mk, lab in (("O1_ncbi_locked", BLUE, "o", "NCBI locked"), ("O2_ncbi_external", ORANGE, "s", "NCBI later"), ("O3_ebi", AQUA, "^", "EBI")):
    z = D[["D_min", col]].dropna(); rho = A9["D_min"][col]["rho"]
    b.scatter(z.D_min, z[col], s=16, marker=mk, color=c, edgecolor="white", linewidth=0.7, label=f"{lab} (ρ = {rho:.2f})", zorder=3)
b.axvline(0.10, color=MUTED, lw=0.8, ls=":"); b.text(0.095, 1.0, "at risk", transform=b.get_xaxis_transform(), va="bottom", ha="right", color=MUTED, fontsize=6.5)
b.set_xlabel("Minority-class share, exact-only training set"); b.set_ylabel("Discard penalty (bAcc)")
b.legend(frameon=False, fontsize=6.6, loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=3, handletextpad=0.1, columnspacing=0.6)
b.set_title("B  Training-only diagnostic", loc="left", fontsize=8.5, color=INK, fontweight="bold")
# C
c = ax[2]; F7 = json.load(open("results/a7/statistics_a7.json"))["F"]
rows = [("Discard\n(bAcc)", F7["F1_discard_locked"], A8["family"]["C1_aft_minus_drop_censored_bacc"]),
        ("Likelihood −\ncollapse (bAcc)", None, A8["family"]["C2_aft_minus_collapse_bacc"]),
        ("AFT − rule\n(bAcc)", F7["F3_aft_minus_rule_locked"], A8["family"]["C3_aft_minus_rule_bacc"]),
        ("Likelihood −\ncollapse (exact EA)", F7["F6_interval_minus_collapse_exactEA_locked"], A8["family"]["C4_aft_minus_collapse_exactEA"])]
for i, (lab, n, e) in enumerate(rows):
    yy = len(rows) - 1 - i
    if n is not None:
        c.errorbar(n["mean_of_genus_means"], yy + 0.15, xerr=[[n["mean_of_genus_means"] - n["t_ci95"][0]], [n["t_ci95"][1] - n["mean_of_genus_means"]]],
                   fmt="o", color=BLUE, ms=4, lw=1.4, capsize=0, label="NCBI locked" if i == 0 else None)
    c.errorbar(e["mean_of_genus_means"], yy - 0.15, xerr=[[e["mean_of_genus_means"] - e["t_ci95"][0]], [e["t_ci95"][1] - e["mean_of_genus_means"]]],
               fmt="^", color=AQUA, ms=4.5, lw=1.4, capsize=0, label="EBI" if i == 0 else None)
c.axvline(0, color=MUTED, lw=0.8); c.set_yticks(range(len(rows))); c.set_yticklabels([r_[0] for r_ in rows][::-1], fontsize=7)
c.set_xlabel("Mean of genus means\n(95% CI)"); c.legend(frameon=False, fontsize=6.6, loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=2)
c.set_title("C  A8 contrasts", loc="left", fontsize=8.5, color=INK, fontweight="bold"); c.grid(axis="y", visible=False)
fig.tight_layout(w_pad=0.8)
fig.savefig("figures/Figure8_external_replication.png", dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.05)
Image.open("figures/Figure8_external_replication.png").convert("RGB").save("figures/Figure8_external_replication.tiff", compression="tiff_lzw", dpi=(300, 300))
print("ok")
