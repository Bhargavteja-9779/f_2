#!/usr/bin/env python3
"""All figures, generated only from results/ and data files. 300 dpi TIFF + PNG; widths 85 mm (single) / 180 mm (double).
Palette: validated CVD-safe categorical order (dataviz reference palette); identity also carried by markers/labels."""
import os, json, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
PAL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
GREY = "#666666"; INK = "#191919"; MM = 1 / 25.4
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "axes.linewidth": 0.6, "legend.fontsize": 6.5, "legend.frameon": False})
METHOD_LABEL = {"aft_xgb": "AFT boosting (proposed)", "reg_exact_xgb": "Regression, censored as exact", "multiclass_xgb": "MIC multiclass", "linear_interval": "Linear interval regression",
                "binary_deposited": "Binary, deposited labels", "binary_harmonised": "Binary, CLSI 2026 labels", "amrfinder_rule": "AMRFinderPlus class rule", "majority": "Majority",
                "abl_aft_drop_censored": "AFT, censored records dropped", "abl_aft_exactified": "AFT, censored collapsed to exact", "abl_aft_genes_only": "AFT, genes only",
                "binary_clsi2020": "Binary, CLSI 2020 labels", "binary_eucast2026": "Binary, EUCAST 2026 labels"}
def save(fig, name):
    fig.savefig(f"figures/{name}.png", dpi=300, bbox_inches="tight"); fig.savefig(f"figures/{name}.tiff", dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"}); plt.close(fig)

def fig1_overview():
    fig, ax = plt.subplots(figsize=(180 * MM, 62 * MM)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 36)
    A = json.load(open("results/audit_rq1.json"))
    boxes = [(1, 20, 18, 13, "NCBI BioSample\nantibiograms\n43,544 records"), (1, 3, 18, 13, "NCBI Pathogen Detection\nAMRFinderPlus genotypes\n8 taxgroups"),
             (24, 11, 19, 14, f"Linked, frozen data\n{A['n_isolates']:,} isolates\n{A['n_records']:,} isolate–drug MICs\n{A['censored_share']:.0%} censored"),
             (48, 22, 21, 11, "Train (pre-2025)\nsubmitter-grouped\ninner CV, tuning"), (48, 11, 21, 9, "Locked test\nheld-out submitters"), (48, 1, 21, 8.5, "External temporal\nsubmitted ≥2025"),
             (74, 18, 25, 15, "Interval-censored AFT boosting\nlatent MIC T: ln T = f(x) + σZ\n→ predictive MIC distribution"),
             (74, 1, 25, 14, "Re-interpret under any edition\nCLSI 2020 · CLSI 2026 · EUCAST 2026\nbalanced accuracy, VME/ME,\nessential agreement")]
    for i, (x, y, w, h, t) in enumerate(boxes):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc="#f4f8fd" if i < 6 else "#fff4ed", ec=PAL[0] if i < 6 else PAL[1], lw=0.8))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=5.6, color=INK)
    arr = dict(arrowstyle="-|>", color=GREY, lw=0.7)
    for (x0, y0, x1, y1) in [(19.6, 26, 23.6, 20), (19.6, 9.5, 23.6, 15), (43.6, 18, 47.6, 27), (43.6, 18, 47.6, 15.5), (43.6, 18, 47.6, 5), (69.6, 27.5, 73.6, 25.5), (86.5, 17.6, 86.5, 15.6), (69.6, 15.5, 73.6, 9), (69.6, 5, 73.6, 6)]:
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=arr)
    save(fig, "Figure1_overview")

def fig2_audit():
    t = pd.read_csv("results/audit_rq1_by_task.csv"); sel = pd.read_csv("data/splits/task_selection.csv"); sel = sel[sel.selected][["species", "drug"]]
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); d["cens"] = d.measurement_sign.isin(["<=", "<", ">", ">="])
    d["left"] = d.measurement_sign.isin(["<=", "<"]); d["right"] = d.measurement_sign.isin([">", ">="])
    sp = d.groupby("species")[["left", "right"]].mean().sort_values("left"); sp["exact"] = 1 - sp.left - sp.right
    fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 66 * MM), gridspec_kw=dict(width_ratios=[1.3, 0.9, 1.0], wspace=1.25))
    ax = axs[0]; y = np.arange(len(sp)); left = np.zeros(len(sp))
    for k, (col, lab, c) in enumerate([("exact", "exact", PAL[0]), ("left", "≤ lowest tested", PAL[2]), ("right", "> highest tested", PAL[1])]):
        ax.barh(y, sp[col], left=left, color=c, height=0.62, label=lab, edgecolor="white", linewidth=0.6); left += sp[col].values
    ax.set_yticks(y, [s.replace(" ", "\n", 0) for s in sp.index], fontstyle="italic"); ax.set_xlabel("Share of MIC records"); ax.set_xlim(0, 1)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=3, handlelength=1); ax.set_title("A", loc="left", fontweight="bold")
    ax = axs[1]; ts = t.merge(sel); v = ts.n_left_limits.value_counts().sort_index()
    ax.bar(v.index, v.values, color=PAL[0], width=0.7); ax.set_xlabel("Distinct lower panel limits\nper species–drug task"); ax.set_ylabel("Tasks (n)"); ax.set_title("B", loc="left", fontweight="bold")
    ax = axs[2]; c = t.dropna(subset=["disagree_CLSI_2026"]).query("n_cmp_CLSI_2026 >= 200").sort_values("disagree_CLSI_2026", ascending=False).head(12)[::-1]
    lab = [f"{a.split()[0][0]}. {a.split()[1]} – {b.replace(' b', ' B').replace('piperacillin-tazobactam', 'pip.–tazobactam')}" for a, b in zip(c.species, c.drug)]
    ax.hlines(range(len(c)), 0, c.disagree_CLSI_2026, color=PAL[1], lw=1.2); ax.plot(c.disagree_CLSI_2026, range(len(c)), "o", color=PAL[1], ms=3.5)
    ax.set_yticks(range(len(c)), lab, fontsize=5.8); ax.set_xlabel("Deposited CLSI calls disagreeing\nwith CLSI 2026 re-interpretation"); ax.set_title("C", loc="left", fontweight="bold")
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    save(fig, "Figure2_audit")

if __name__ == "__main__":
    which = sys.argv[1:] or ["fig1", "fig2"]
    for w in which: globals()[{"fig1": "fig1_overview", "fig2": "fig2_audit"}.get(w, w)]()
