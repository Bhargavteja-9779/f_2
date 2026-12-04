#!/usr/bin/env python3
"""Figure 9: amendment A10. A: X1 repair arms (mean bAcc over tasks, NCBI locked and EBI). B: X2 transfer/pooling contrasts (genus-level 95% CI).
C: X4 EBI error rate by distance from the CLSI 2026 S breakpoint. D: X5 distribution of D_min over NCBI species-drug pairs.
Inputs results/a10/*.json|csv. Output figures/Figure9_mechanism_transfer.png/.tiff"""
import json
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image

BLUE, ORANGE, AQUA, INK, MUTED, GRID = "#257de0", "#f47230", "#00b894", "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6})
T = pd.read_csv("results/a10/x1x2_task_level.csv"); S = json.load(open("results/a10/statistics_x1x2.json")); U = json.load(open("results/a10/uncertainty.json"))
P = pd.read_csv("results/a10/prevalence.csv")
fig, ax = plt.subplots(2, 2, figsize=(7.4, 6.0))
# A
a = ax[0, 0]; arms = ["exact", "control", "repair", "all"]; lab = ["Exact\nonly", "Exact +\nrandom\ncensored", "Exact +\nminority\ncensored", "All\nrecords"]
for j, (ts, c, mk, nm) in enumerate((("locked", BLUE, "o", "NCBI locked"), ("ebi", AQUA, "^", "EBI"))):
    X = T[(T.exp == "X1") & (T.test == ts)].pivot_table(index="task", columns="arm", values="bacc")[arms].dropna()
    m = X.mean(); se = X.std() / np.sqrt(len(X)); xs = np.arange(4) + (j - 0.5) * 0.18
    a.errorbar(xs, m, yerr=1.96 * se, fmt=mk, color=c, ms=5, lw=1.4, capsize=0, label=nm, linestyle="-")
a.set_xticks(range(4)); a.set_xticklabels(lab, fontsize=6.8); a.set_ylabel("Balanced accuracy (mean over tasks)")
a.legend(frameon=False, fontsize=7, loc="lower right"); a.grid(axis="x", visible=False)
a.set_title("A  Adding back censored records", loc="left", fontsize=8.5, color=INK, fontweight="bold")
# B
b = ax[0, 1]
rows = [("Discard penalty,\ntrained on EBI", S["X2"]["H1_discard_penalty_trained_on_ebi"]), ("Pooled − NCBI-only\n(AFT)", S["X2"]["H2_pooled_minus_ncbi_aft"]),
        ("EBI-trained − NCBI-\ntrained (AFT)", S["X2_secondary"]["ebi_aft_minus_ncbi_aft"]), ("Pooled AFT − rule", S["X2_secondary"]["pooled_aft_minus_rule"])]
for i, (l, v) in enumerate(rows):
    y = len(rows) - 1 - i; g = v["mean_of_genus_means"]; lo, hi = v["t_ci95"]
    b.errorbar(g, y, xerr=[[g - lo], [hi - g]], fmt="o", color=BLUE, ms=4.5, lw=1.4, capsize=0)
b.axvline(0, color=MUTED, lw=0.8); b.set_yticks(range(len(rows))); b.set_yticklabels([r[0] for r in rows][::-1], fontsize=7)
b.set_xlabel("Δ balanced accuracy, NCBI locked test\n(mean of genus means, 95% CI)"); b.grid(axis="y", visible=False)
b.set_title("B  Swapping and pooling archives", loc="left", fontsize=8.5, color=INK, fontweight="bold")
# C
c = ax[1, 0]
for m, col, mk, nm in (("aft_xgb", BLUE, "o", "AFT model"), ("binary_harmonised", AQUA, "^", "Classifier"), ("amrfinder_rule", ORANGE, "s", "AMRFinderPlus rule")):
    e = U["error_by_step"][m]; ks = sorted(int(k) for k in e); c.plot(ks, [e[str(k)] for k in ks], marker=mk, color=col, lw=2, ms=4.5, label=nm)
c.axvline(0.5, color=MUTED, lw=0.8, ls="--"); c.set_xticks(range(-4, 5)); c.set_xticklabels(["≤−4", "−3", "−2", "−1", "0", "+1", "+2", "+3", "≥+4"])
c.set_xlabel("Dilutions from the CLSI 2026 susceptible breakpoint\n(exactly measured EBI MICs)"); c.set_ylabel("Categorical error rate")
c.legend(frameon=False, fontsize=7, loc="upper left"); c.set_title("C  Where errors fall (EBI)", loc="left", fontsize=8.5, color=INK, fontweight="bold")
# D
d = ax[1, 1]; g = P[P.archive == "NCBI"]
d.hist(g.D_min, bins=np.linspace(0, 0.5, 21), color=BLUE, edgecolor="white", linewidth=1.5)
d.axvline(0.10, color=MUTED, lw=0.8, ls=":"); d.text(0.095, 0.97, "← at risk", transform=d.get_xaxis_transform(), ha="right", va="top", color=MUTED, fontsize=7)
d.set_xlabel("Minority-category share among exactly measured MICs"); d.set_ylabel("NCBI species–drug pairs")
d.set_title("D  How common is the risk?", loc="left", fontsize=8.5, color=INK, fontweight="bold")
fig.tight_layout(h_pad=1.2, w_pad=1.0)
fig.savefig("figures/Figure9_mechanism_transfer.png", dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.05)
Image.open("figures/Figure9_mechanism_transfer.png").convert("RGB").save("figures/Figure9_mechanism_transfer.tiff", compression="tiff_lzw", dpi=(300, 300))
print("ok")
