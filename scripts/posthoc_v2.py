#!/usr/bin/env python3
"""POST HOC, descriptive comparisons on the stored A2 (v2) predictions; no new model fitting and no new test-set access.
Labelled post hoc in the manuscript. Holm correction within each post hoc family.
 PH1 'representation': each learner with hierarchical features vs the same learner with allele-level features (bAcc, CLSI 2026).
 PH2 'vs rule': hierarchical learners vs the corrected AMRFinderPlus class rule on balanced accuracy and on the standard VME rate.
Output: results/posthoc_v2.json"""
import json
src = open("scripts/statistics_v2.py").read().split("\nS = {}")[0]; exec(src)
from statsmodels.stats.multitest import multipletests
def fam(rows):
    ok = [r for r in rows if "p_wilcoxon" in r]; p = multipletests([r["p_wilcoxon"] for r in ok], method="holm")[1]
    for r, q in zip(ok, p): r["p_holm"] = float(q)
    return rows
P = {}
for ev in ["locked_test", "external_temporal"]:
    P[f"PH1_{ev}"] = fam([one("main", ev, "CLSI 2026", "bacc", h, b) for h, b in [("aft_hier", "aft_xgb"), ("reg_exact_hier", "reg_exact_xgb"), ("linear_interval_hier", "linear_interval"), ("binary_harmonised_hier", "binary_harmonised")]])
    P[f"PH2_{ev}_bacc"] = fam([one("main", ev, "CLSI 2026", "bacc", h, "amrfinder_rule") for h in ["aft_hier", "binary_harmonised_hier", "logistic_hier", "aft_xgb"]])
    P[f"PH2_{ev}_vme"] = fam([one("main", ev, "CLSI 2026", "vme_std", h, "amrfinder_rule") for h in ["aft_hier", "binary_harmonised_hier", "logistic_hier", "aft_xgb"]])
json.dump(P, open("results/posthoc_v2.json", "w"), indent=1, default=float)
for k, v in P.items():
    for r in v: print(k, r["prop"], r["comparator"], r.get("n_tasks"), round(r.get("mean_diff", 0), 4), r.get("wins"), r.get("losses"), round(r.get("p_holm", 1), 4))
