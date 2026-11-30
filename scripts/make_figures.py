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
METHOD_LABEL = {"aft_hier": "AFT, hierarchical features", "reg_exact_hier": "Regression (censored as exact), hierarchical", "binary_harmonised_hier": "Binary CLSI 2026, hierarchical", "aft_hier_mono": "AFT, hierarchical + monotone", "aft_xgb": "AFT boosting, determinant features (v1)", "reg_exact_xgb": "Regression, censored as exact", "multiclass_xgb": "MIC multiclass", "linear_interval": "Linear interval regression",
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



def _paired(tasks_file, evset, prop, comps, edition="CLSI 2026"):
    T = pd.read_csv("results/raw_results.csv"); T = T[(T.edition == edition) & (T.eval_set == evset)].groupby(["task", "method"]).bacc.mean().unstack()
    keep = set(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in pd.read_csv(tasks_file).query("selected").itertuples())
    T = T.loc[T.index.intersection(keep)]
    return {c: (T[prop] - T[c]).dropna() for c in comps if c in T}

def fig3_main():
    fig, axs = plt.subplots(1, 2, figsize=(180 * MM, 78 * MM), gridspec_kw=dict(wspace=0.95))
    panels = [("data/splits/task_selection.csv", "aft_xgb", ["reg_exact_xgb", "abl_aft_exactified", "multiclass_xgb", "linear_interval", "binary_deposited", "binary_harmonised", "amrfinder_rule"],
               "A  Pre-registered v1: 53 tasks, locked test"),
              ("data/splits/task_selection_fresh.csv", "aft_hier", ["aft_xgb", "reg_exact_hier", "binary_harmonised_hier", "reg_exact_xgb", "multiclass_xgb", "linear_interval", "binary_deposited", "binary_harmonised", "amrfinder_rule"],
               "B  Amendment A1: 16 fresh tasks, locked test")]
    for ax, (tf, prop, comps, title) in zip(axs, panels):
        D = _paired(tf, "locked_test", prop, comps); rng = np.random.default_rng(0)
        for i, c in enumerate(comps):
            v = D[c].clip(-0.3, 0.3); y = i + rng.uniform(-0.18, 0.18, len(v))
            ax.scatter(v, y, s=5, color=PAL[0], alpha=0.55, linewidths=0)
            ax.plot([D[c].median()] * 2, [i - 0.3, i + 0.3], color=PAL[1], lw=1.6)
            ax.text(0.31, i, f"{(D[c] > 0).sum()}/{(D[c] < 0).sum()}", va="center", ha="left", fontsize=5.8, color=GREY)
        ax.axvline(0, color=GREY, lw=0.6, ls="--"); ax.set_yticks(range(len(comps)), [METHOD_LABEL[c] for c in comps]); ax.invert_yaxis()
        ax.set_xlim(-0.31, 0.31); ax.set_xlabel(f"Δ balanced accuracy, {METHOD_LABEL[prop].split(',')[0] + (' (v1)' if prop == 'aft_xgb' else ', hierarchical')}\nminus comparator (CLSI 2026)")
        ax.set_title(title, loc="left", fontsize=7, fontweight="bold")
    save(fig, "Figure3_main_comparisons")

def fig4_mechanism():
    R = pd.read_csv("results/mechanism_censoring.csv"); J = json.load(open("results/mechanism_censoring.json"))
    fig, axs = plt.subplots(1, 2, figsize=(180 * MM, 66 * MM), sharey=True, gridspec_kw=dict(wspace=0.12))
    for ax, (pair, lab) in zip(axs, [("aft_xgb-reg_exact_xgb", "A  Determinant features (v1)"), ("aft_hier-reg_exact_hier", "B  Hierarchical features (A1)")]):
        for k, (ts, mk, col) in enumerate([("main53", "o", PAL[0]), ("fresh16", "s", PAL[1])]):
            g = R[(R.pair == pair) & (R.task_set == ts)]; j = J[f"{ts}|{pair}"]
            ax.scatter(g.right_censored, g.gain, marker=mk, s=11, color=col, alpha=0.8, linewidths=0, label=f"{'53 v1 tasks' if ts == 'main53' else '16 fresh tasks'} (ρ = {j['rho_right']:.2f}, p = {j['p_right']:.2g})")
        ax.axhline(0, color=GREY, lw=0.6, ls="--"); ax.set_xlabel("Share of right-censored (> x) training MICs"); ax.set_title(lab, loc="left", fontsize=7, fontweight="bold")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1); ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    axs[0].set_ylabel("Δ balanced accuracy, censored likelihood\nminus censored-as-exact regression")
    save(fig, "Figure4_censoring_mechanism")

def fig5_portability():
    T = pd.read_csv("results/raw_results.csv"); T = T[T.eval_set == "locked_test"].groupby(["task", "method", "edition"]).bacc.mean().reset_index()
    S = json.load(open("results/statistics.json")); t20 = set(S["RQ3_tasks"]["clsi2020_vs_2026_differ"]); tEU = set(S["RQ3_tasks"]["clsi2026_vs_eucast2026_differ"])
    sc = [("CLSI 2020 → CLSI 2026", t20, "CLSI 2026", [("aft_xgb", "AFT, re-thresholded"), ("binary_clsi2020", "Binary, trained on CLSI 2020"), ("binary_harmonised", "Binary, trained on CLSI 2026")]),
          ("CLSI 2026 → EUCAST 2026", tEU, "EUCAST 2026", [("aft_xgb", "AFT, re-thresholded"), ("binary_harmonised", "Binary, trained on CLSI 2026"), ("binary_eucast2026", "Binary, trained on EUCAST 2026")]),
          ("EUCAST 2026 → CLSI 2026", tEU, "CLSI 2026", [("aft_xgb", "AFT, re-thresholded"), ("binary_eucast2026", "Binary, trained on EUCAST 2026"), ("binary_harmonised", "Binary, trained on CLSI 2026")])]
    fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 60 * MM), sharey=True, gridspec_kw=dict(wspace=0.15))
    for ax, (title, tasks, ed, ms) in zip(axs, sc):
        x = T[(T.edition == ed) & T.task.isin(tasks)].pivot(index="task", columns="method", values="bacc")[[m for m, _ in ms]].dropna()
        for i, (m, lab) in enumerate(ms):
            v = x[m].dropna(); ax.scatter(np.full(len(v), i) + np.random.default_rng(i).uniform(-0.15, 0.15, len(v)), v, s=6, color=PAL[i], alpha=0.6, linewidths=0)
            ax.plot([i - 0.28, i + 0.28], [v.median()] * 2, color=INK, lw=1.4)
        ax.set_xticks(range(3), [l for _, l in ms], rotation=25, ha="right", fontsize=6); ax.set_title(f"{title}\n{len(x)} tasks", fontsize=6.5)
    axs[0].set_ylabel("Balanced accuracy (locked test)")
    save(fig, "Figure5_portability")

def fig6_errors():
    fig, axs = plt.subplots(1, 2, figsize=(180 * MM, 62 * MM), gridspec_kw=dict(wspace=0.35))
    ax = axs[0]
    for k, (m, f) in enumerate([("aft_xgb", "results/error_analysis.json"), ("aft_hier", "results/error_analysis_aft_hier.json")]):
        e = pd.DataFrame(json.load(open(f))["by_distance"])
        ax.plot(e.dist + (k - 0.5) * 0.12, e.error_rate, marker="os"[k], ms=4, lw=1.4, color=PAL[k], label=METHOD_LABEL.get(m, "AFT, hierarchical features"))
    ax.axvline(0.5, color=GREY, lw=0.6, ls="--"); ax.text(1.6, 0.36, "dashed line:\nsusceptible breakpoint", fontsize=5.8, color=GREY)
    ax.set_xlabel("Observed MIC − susceptible breakpoint (dilution steps;\n±4 includes further)"); ax.set_ylabel("Categorical error rate (locked test)"); ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=1)
    ax.set_title("A", loc="left", fontweight="bold")
    ax = axs[1]; S = pd.read_csv("results/shap_top10_aft_hier.csv")
    tn = "Klebsiella_pneumoniae__levofloxacin"; g = S[(S.task == tn) & ~S.determinant.isin(["N:n_tokens"])].head(8)[::-1]
    ax.barh(range(len(g)), g.mean_abs_log2, color=[PAL[0] if c else PAL[3] for c in g.subclass_covers_drug], height=0.6)
    ax.set_yticks(range(len(g)), [d.replace("A:", "allele ").replace("F:", "family ").replace("S:", "subclass ").replace("C:", "class ").replace("R:rule_hit", "any drug-relevant determinant") for d in g.determinant], fontsize=5.8)
    ax.set_xlabel("Mean |SHAP| (log2 MIC units)"); ax.set_title("B  K. pneumoniae – levofloxacin", loc="left", fontsize=7, fontweight="bold")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=PAL[0], label="catalogue subclass covers drug"), Patch(color=PAL[3], label="other")], loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)
    save(fig, "Figure6_errors_and_determinants")

def fig7_lcurve():
    L = pd.read_csv("results/learning_curve.csv"); fig, ax = plt.subplots(figsize=(85 * MM, 60 * MM))
    for k, m in enumerate(["aft_hier", "aft_xgb", "binary_harmonised", "reg_exact_xgb"]):
        g = L[L.method == m].groupby(["task", "frac"]).bacc.mean().reset_index().groupby("frac").bacc.agg(["mean", "sem"])
        if g.empty: continue
        ax.errorbar(g.index * 100, g["mean"], yerr=1.96 * g["sem"], marker="osD^"[k], ms=3.5, lw=1.2, capsize=2, color=PAL[k], label=METHOD_LABEL.get(m, "AFT, hierarchical features"))
    ax.set_xlabel("Training submitter groups used (%)"); ax.set_ylabel("Balanced accuracy (locked test)\nmean over tasks ± 95% CI"); ax.legend(loc="lower right"); ax.set_xticks([25, 50, 100])
    save(fig, "Figure7_learning_curve")

if __name__ == "__main__":
    names = dict(fig1="fig1_overview", fig2="fig2_audit", fig3="fig3_main", fig4="fig4_mechanism", fig5="fig5_portability", fig6="fig6_errors", fig7="fig7_lcurve")
    for w in (sys.argv[1:] or list(names)): globals()[names.get(w, w)]()
