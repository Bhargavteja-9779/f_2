#!/usr/bin/env python3
"""All figures (v2 = amendment A2 corrected analysis), generated only from results/ and data files. 300 dpi TIFF + PNG; widths 85 mm (single) / 180 mm (double).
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

def fig2_audit():
    t = pd.read_csv("results/audit_rq1_by_task.csv"); sel = pd.read_csv("data/splits/task_selection.csv"); sel = sel[sel.selected][["species", "drug"]]
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); d["cens"] = d.measurement_sign.isin(["<=", "<", ">", ">="])
    d["left"] = d.measurement_sign.isin(["<=", "<"]); d["right"] = d.measurement_sign.isin([">", ">="])
    sp = d.groupby("species")[["left", "right"]].mean().sort_values("left"); sp["exact"] = 1 - sp.left - sp.right
    fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 66 * MM), gridspec_kw=dict(width_ratios=[1.3, 0.8, 1.0], wspace=1.6))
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



METHOD_LABEL.update({"aft_xgb": "AFT (interval likelihood)", "linear_interval_hier": "Linear interval regression, hierarchical", "logistic_hier": "Logistic regression, hierarchical"})
S2 = json.load(open("results/statistics_v2.json")); PH = json.load(open("results/posthoc_v2.json"))
def fp(p): return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"
def _find(rows, comp, metric=None):
    for r in rows:
        if r["comparator"] == comp and (metric is None or r["metric"] == metric): return r

def fig1_overview():
    fig, ax = plt.subplots(figsize=(180 * MM, 62 * MM)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 36)
    A = json.load(open("results/audit_rq1.json")); B = json.load(open("data/derived/build_counts.json"))
    boxes = [(1, 20, 18, 13, f"NCBI BioSample\nantibiograms\n{B['n_biosamples_raw']:,} records"), (1, 3, 18, 13, "NCBI Pathogen Detection\nAMRFinderPlus genotypes\n8 taxonomic groups"),
             (24, 11, 19, 14, f"Linked, frozen, QC'd data\n{A['n_isolates']:,} isolates\n{A['n_records']:,} isolate–drug MICs\n{A['censored_share']:.0%} censored"),
             (48, 22, 21, 11, "Train (pre-2025)\nsubmitter-grouped\ninner CV, tuning"), (48, 11, 21, 9, "Locked test\nheld-out submitters"), (48, 1, 21, 8.5, "External set\nsubmitted ≥ 2025"),
             (74, 18, 25, 15, "Compared factors\ncensoring: drop · as exact · interval\nlearner: rule · binary · MIC models\nfeatures: allele · hierarchical"),
             (74, 1, 25, 14, "Re-interpret under\nCLSI 2020 · CLSI 2026 · EUCAST 2026\nbalanced accuracy, VME/ME,\nessential agreement (2 definitions)")]
    for i, (x, y, w, h, t) in enumerate(boxes):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc="#f4f8fd" if i < 6 else "#fff4ed", ec=PAL[0] if i < 6 else PAL[1], lw=0.8))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=5.6, color=INK)
    arr = dict(arrowstyle="-|>", color=GREY, lw=0.7)
    for (x0, y0, x1, y1) in [(19.6, 26, 23.6, 20), (19.6, 9.5, 23.6, 15), (43.6, 18, 47.6, 27), (43.6, 18, 47.6, 15.5), (43.6, 18, 47.6, 5), (69.6, 27.5, 73.6, 25.5), (86.5, 17.6, 86.5, 15.6), (69.6, 15.5, 73.6, 9), (69.6, 5, 73.6, 6)]:
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=arr)
    save(fig, "Figure1_overview")

M7 = json.load(open("results/a7/main_v7.json"))["comparisons"]      # R44-2: corrected (A7) truth, genus-level inference (scripts/a7_main_tables.py)

def _forest(ax, items, title, xlab, xlim=None):
    """items: (label, main_v7 comparison id, colour). Mean of genus means of paired task differences with genus-level 95% t-interval
    (not multiplicity-adjusted, outside family F); tasks won/lost at right. Rows still on the superseded v2 truth (Deviation D17) are drawn
    with open markers and dashed bars and marked 'v2' at right."""
    items = [(lab, M7[k], c) for lab, k, c in items if k in M7]
    for i, (lab, r, c) in enumerate(items):
        lo, hi = r["t_ci95"]; old = r["truth"] == "v2"
        ax.plot([lo, hi], [i, i], color=c, lw=1.3, ls="--" if old else "-")
        ax.plot(r["mean_of_genus_means"], i, "o", color=c, mfc="white" if old else c, ms=3.8)
        ax.text(1.02, i, f"{r['wins']}/{r['losses']}" + ("  v2" if old else ""), transform=ax.get_yaxis_transform(), va="center", fontsize=5.6, color=GREY)
    ax.axvline(0, color=GREY, lw=0.6, ls="--"); ax.set_yticks(range(len(items)), [it[0] for it in items]); ax.invert_yaxis()
    ax.set_xlabel(xlab); ax.set_title(title, loc="left", fontsize=7, fontweight="bold")
    if xlim: ax.set_xlim(*xlim)

def fig3_censoring():
    fig, axs = plt.subplots(2, 1, figsize=(150 * MM, 120 * MM), gridspec_kw=dict(hspace=0.55))
    for ax, ev, t in zip(axs, ["locked_test", "external_temporal"], ["A  Locked test (held-out submitters)", "B  External set (submitted ≥ 2025)"]):
        it = []
        for comp, nm in [("reg_exact_xgb", "regression, censored as exact"), ("abl_aft_exactified", "AFT, censored collapsed to exact"), ("abl_aft_drop_censored", "AFT, censored records dropped")]:
            it += [(f"bAcc vs {nm}", f"RQ2_{ev}_all_bacc_{comp}", PAL[0]), (f"EA (interval) vs {nm}", f"RQ2_{ev}_all_ea_interval_{comp}", PAL[2]),
                   (f"EA (exact MICs) vs {nm}", f"RQ2_{ev}_all_ea_exact_{comp}", PAL[1])]
        _forest(ax, it, t, "Mean of genus means, AFT minus comparator (genus-level 95% t-interval)")
    save(fig, "Figure4_censoring")

def fig4_features():
    fig, axs = plt.subplots(1, 2, figsize=(180 * MM, 62 * MM), gridspec_kw=dict(wspace=1.55))
    it = [(METHOD_LABEL[a].split(",")[0], f"PH1_locked_test_{a}", PAL[2]) for a in ["aft_xgb", "reg_exact_xgb", "linear_interval", "binary_harmonised"]]
    _forest(axs[0], it, "A  Hierarchical minus allele-level features,\n    same learner (post hoc)", "Δ balanced accuracy", (-0.06, 0.08))
    it = [("allele: vs regression, as exact", "RQ4_locked_test_reg_exact_xgb", PAL[0]), ("allele: vs linear interval", "RQ4_locked_test_linear_interval", PAL[0]),
          ("allele: vs binary CLSI 2026", "RQ4_locked_test_binary_harmonised", PAL[0]), ("allele: vs AMRFinderPlus rule", "RQ4_locked_test_amrfinder_rule", PAL[0]),
          ("hier.: vs regression, as exact", "A1_main_locked_test_reg_exact_hier", PAL[1]), ("hier.: vs linear interval", "A1_main_locked_test_linear_interval_hier", PAL[1]),
          ("hier.: vs binary CLSI 2026", "A1_main_locked_test_binary_harmonised_hier", PAL[1]), ("hier.: vs logistic regression", "A1_main_locked_test_logistic_hier", PAL[1])]
    _forest(axs[1], it, "B  AFT minus other learners,\n    matched features", "Δ balanced accuracy", (-0.06, 0.11)); axs[1].set_xticks([-0.05, 0, 0.05, 0.1])
    save(fig, "Figure5_features_vs_learners")

def fig5_portability():
    fig, ax = plt.subplots(figsize=(120 * MM, 50 * MM)); it = []
    for k, lab in [("CLSI2020_to_CLSI2026", "CLSI 2020 → CLSI 2026"), ("CLSI2026_to_EUCAST2026", "CLSI 2026 → EUCAST 2026"), ("EUCAST2026_to_CLSI2026", "EUCAST 2026 → CLSI 2026")]:
        it.append((f"{lab}: vs classifier left on source", f"RQ3_locked_test_{k}", PAL[1]))
    for k, lab in [("CLSI2026", "CLSI 2026"), ("EUCAST2026", "EUCAST 2026")]: it.append((f"{lab}: vs classifier retrained", f"RQ3ref_locked_test_{k}", PAL[0]))
    _forest(ax, it, "Re-thresholded AFT MIC predictions vs binary classifiers (locked test)", "Δ balanced accuracy, AFT minus classifier (genus-level 95% t-interval)")
    save(fig, "Figure6_portability")

def fig6_errors():
    fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 62 * MM), gridspec_kw=dict(wspace=0.55, width_ratios=[1.1, 1, 0.9]))
    ax = axs[0]
    for k, m in enumerate(["aft_xgb", "aft_hier"]):
        e = pd.DataFrame(json.load(open("results/a7/safety_v7.json"))["errors"][m]["by_distance"])   # corrected truth (scripts/a7_safety_v7.py)
        ax.plot(e.dist + (k - 0.5) * 0.12, e.error_rate, marker="os"[k], ms=3.5, lw=1.2, color=PAL[k], label=METHOD_LABEL[m])
    ax.axvline(0.5, color=GREY, lw=0.6, ls="--")
    ax.set_xlabel("Observed MIC minus susceptible breakpoint\n(dilution steps; ±4 includes further)"); ax.set_ylabel("Categorical error rate (locked test)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1); ax.set_title("A", loc="left", fontweight="bold")
    ax = axs[1]; M = json.load(open("results/a7/safety_v7.json"))["method_summary"]["locked_test"]   # corrected truth, VME = NS called S
    for k, m in enumerate(["amrfinder_rule", "aft_xgb", "reg_exact_xgb", "linear_interval", "binary_harmonised", "aft_hier", "binary_harmonised_hier", "logistic_hier"]):
        x = M[m]; ax.plot(x["me_pooled"], x["vme_pooled"], "osD^v<>p"[k], color=PAL[k], ms=4.5, label=METHOD_LABEL[m])
    ax.axhline(0.015, color=GREY, lw=0.6, ls=":"); ax.axvline(0.03, color=GREY, lw=0.6, ls=":")
    ax.set_xlabel("Major-error rate (pooled)"); ax.set_ylabel("Very-major-error rate (pooled)"); ax.set_xlim(0, None); ax.set_ylim(0, None)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=2, fontsize=5.2); ax.set_title("B", loc="left", fontweight="bold")
    ax = axs[2]; Sh = pd.read_csv("results/shap_top10_aft_hier_v2.csv"); Sh = Sh[Sh.determinant != "N:n_tokens"]
    sh = Sh.groupby("task").apply(lambda g: (g.mean_abs_log2 * g.subclass_covers_drug).sum() / g.mean_abs_log2.sum())
    ax.hist(sh, bins=np.linspace(0, 1, 11), color=PAL[0], edgecolor="white"); ax.axvline(sh.median(), color=PAL[1], lw=1.2)
    ax.set_xlabel("Share of top-10 |SHAP| on\ndrug-relevant determinants (AFT-hier)"); ax.set_ylabel("Tasks (n)"); ax.set_title("C", loc="left", fontweight="bold")
    save(fig, "Figure7_errors_and_determinants")

def figS1_mechanism():
    R = pd.read_csv("results/mechanism_censoring_v2.csv"); J = json.load(open("results/mechanism_censoring_v2.json"))
    fig, axs = plt.subplots(1, 2, figsize=(180 * MM, 66 * MM), sharey=True, gridspec_kw=dict(wspace=0.12))
    for ax, (col, key, xl) in zip(axs, [("ambiguous_censoring", "ambiguous", "Share of training MICs censored within one dilution\nof the susceptible breakpoint"), ("right_censored", "right", "Share of right-censored (> x) training MICs")]):
        for ts, mk, c in [("main53", "o", PAL[0]), ("fresh16", "s", PAL[1])]:
            g = R[(R.pair == "aft_xgb-reg_exact_xgb") & (R.task_set == ts)]; j = J[f"{ts}|aft_xgb-reg_exact_xgb"]
            ax.scatter(g[col], g.gain, marker=mk, s=10, color=c, alpha=0.8, linewidths=0, label=f"{'53 main' if ts == 'main53' else '15 A1'} tasks (ρ = {j['rho_' + key]:.2f}, p = {j['p_' + key]:.2f})")
        ax.axhline(0, color=GREY, lw=0.6, ls="--"); ax.set_xlabel(xl); ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.25)); ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    axs[0].set_ylabel("Δ balanced accuracy, AFT minus\ncensored-as-exact regression")
    save(fig, "FigureS1_mechanism_exploratory")

def fig7_a3():
    """Amendment A3 (TRAIN-only cross-validation): (A) controlled re-censoring, interval likelihood minus collapse-to-exact; (B) size-matched discard control;
    (C) determinant MIC shifts: attenuation under collapse vs share of carriers right-censored. Species-cluster bootstrap 95% CIs."""
    A3 = json.load(open("results/a3/statistics_a3.json")); W4 = json.load(open("results/a7/w4_s2.json"))   # A7/W4: E1 under corrected truth, genus-level t-intervals
    fig = plt.figure(figsize=(180 * MM, 128 * MM)); gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], width_ratios=[1.25, 1.0], hspace=0.62, wspace=0.42)
    ax = fig.add_subplot(gs[0, :]); sides = ["right", "left", "both"]; fr = [0.1, 0.25, 0.4]; off = dict(bacc=-0.12, ea_exact=0.12)
    lab = dict(bacc="balanced accuracy (CLSI 2026)", ea_exact="essential agreement on exact MICs")
    for met, c, mk in [("bacc", PAL[0], "o"), ("ea_exact", PAL[1], "s")]:
        for i, (sd, f) in enumerate([(a, b) for a in sides for b in fr]):
            r = W4[f"all|{sd}{int(f * 100)}"][met]
            ax.plot([i + off[met]] * 2, r["t_ci95"], color=c, lw=1.3); ax.plot(i + off[met], r["mean_of_genus_means"], mk, color=c, ms=3.8, label=lab[met] if i == 0 else None)
    for st, mk, lab2 in [("indeterminate", "^", "bAcc, limit leaves readings indeterminate (task mean, no interval)"), ("determinate", "v", "bAcc, readings determinate (task mean, no interval)")]:
        xs, ys = [], []
        for i, (sd, f) in enumerate([(a, b) for a in sides for b in fr]):
            k = f"{st}|{sd}{int(f * 100)}"
            if k in W4: xs.append(i - 0.3); ys.append(W4[k]["mean_d_bacc"])
        ax.plot(xs, ys, mk, mfc="none", mec=PAL[2] if st == "indeterminate" else GREY, ms=4, ls="none", label=lab2)
    ax.axhline(0, color=GREY, lw=0.6, ls="--"); rf = W4["realised_frac"]
    ax.set_xticks(range(9), [f"{a}\n{rf[f'{a}{int(b * 100)}']:.0%}" for a in sides for b in fr])
    for x in (2.5, 5.5): ax.axvline(x, color="#dddddd", lw=0.6)
    ax.set_xlabel("Synthetic censoring: side and realised share of training MICs censored"); ax.set_ylabel("Interval likelihood minus\ncollapse-to-exact")
    ax.legend(loc="lower left", ncol=2, fontsize=5.3); ax.set_title(f"A  Re-censoring, train CV ({W4['n_tasks']} tasks; straddling {W4['indeterminate']['bacc']['n_tasks']})", loc="left", fontsize=7, fontweight="bold")
    ax = fig.add_subplot(gs[1, 0]); E2 = A3["E2"]["bacc"]
    w2 = json.load(open("results/a7/statistics_a7.json"))["W2_sym"]["all_minus_exact_only|bacc"]   # R51-6: own-tuned arms, corrected truth (text value)
    items = [("all − exact only; own tuning, corrected truth", dict(mean=w2["mean_of_genus_means"], ci95=w2["t_ci95"])),
             ("all records − exact only [v2]", E2["all - exact_only"]), ("size-matched subsample − exact only [v2]", E2["size_matched - exact_only"]),
             ("size- and class-matched − exact only [v2]", E2["size_class_matched - exact_only"]),
             ("size- and submitter-matched − exact only [v2]", json.load(open("results/a4/statistics_a4.json"))["S3"]["bacc"]["within_submitter_selection"]),
             ("all records − size-matched subsample [v2]", E2["all - size_matched"])]
    for i, (l, r) in enumerate(items):
        ax.barh(i, r["mean"], color=[PAL[3], PAL[0], PAL[2], PAL[2], PAL[2], PAL[1]][i], height=0.6)
        ax.plot(r["ci95"], [i, i], color=INK, lw=0.9)
    ax.axhline(0.5, color=GREY, lw=0.6, ls=":")
    ax.set_yticks(range(len(items)), [l for l, _ in items]); ax.invert_yaxis(); ax.set_xlabel("Δ balanced accuracy (AFT, real censoring)")
    sh = E2["share_of_penalty_explained_by_size"]
    ax.set_title("B  Discarding censored MICs", loc="left", fontsize=7, fontweight="bold")   # size share ({sh['estimate']:.0%}) is given in the caption
    ax = fig.add_subplot(gs[1, 1]); W = pd.read_csv("results/a3/e9_family_level.csv")
    ax.scatter(W.rc, W.att_collapse, s=7, color=PAL[1], alpha=0.65, linewidths=0, label="collapse to exact")
    ax.scatter(W.rc, W.att_exact, s=7, color=PAL[6], alpha=0.5, linewidths=0, marker="^", label="exact records only")
    ax.axhline(0, color=GREY, lw=0.6, ls="--"); ax.set_xlabel("Share of determinant carriers right-censored"); ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_ylabel("Shift minus interval shift\n(log2 dilutions)"); ax.legend(loc="lower left")
    e9 = A3["E9"]; sim = json.load(open("results/a7/statistics_a7.json"))["W3"]["rc>=0.5"]["bias_collapse"]["mean_of_genus_means"]
    ax.set_title("C  Determinant MIC shifts", loc="left", fontsize=7, fontweight="bold")   # families, tasks and simulated collapse bias ({sim:.1f}) are given in the caption
    save(fig, "Figure3_censoring_mechanism")

if __name__ == "__main__":
    names = dict(fig1="fig1_overview", fig2="fig2_audit", fig3="fig3_censoring", fig4="fig4_features", fig5="fig5_portability", fig6="fig6_errors", figS1="figS1_mechanism", fig7="fig7_a3")
    for w in (sys.argv[1:] or list(names)): globals()[names.get(w, w)]()
