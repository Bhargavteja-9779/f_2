#!/usr/bin/env python3
"""Review cycle 5 (R49-4): CLSI M100 states that, for Salmonella, aminoglycosides and first/second-generation cephalosporins and cephamycins
may appear active in vitro but are not clinically effective and should not be reported as susceptible. Two main tasks (Salmonella enterica
with gentamicin and with cefoxitin) were labelled with Enterobacterales breakpoints. Sensitivity: genus-level F1-F4 locked/external contrasts
with and without these two tasks, from the stored task-level A7 re-scoring (results/a7/rescore_task_level.csv; one logged access).
Output: results/a7/c5_salmonella_sens.json"""
import sys, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import pandas as pd
from genus_inference import genus_level
from access_log import log_access

DROP = {"Salmonella_enterica__gentamicin", "Salmonella_enterica__cefoxitin"}
log_access("all_main_tasks", "aft_xgb+abl_aft_drop_censored+amrfinder_rule+binary_harmonised", "Cycle 5 R49-4: Salmonella gentamicin/cefoxitin sensitivity (stored task-level A7 metrics)")
d = pd.read_csv("results/a7/rescore_task_level.csv"); d = d[d.subset == "all"]
C = dict(F1=("locked_test", "aft_xgb", "abl_aft_drop_censored"), F2=("external_temporal", "aft_xgb", "abl_aft_drop_censored"),
         F3=("locked_test", "aft_xgb", "amrfinder_rule"), F4=("locked_test", "aft_xgb", "binary_harmonised"))
R = {}
for k, (ev, a, b) in C.items():
    x = d[d.eval_set == ev].pivot_table(index=["task", "species"], columns="method", values="bacc_t05_v7").reset_index().dropna(subset=[a, b])
    for lab, y in [("all", x), ("without_two", x[~x.task.isin(DROP)])]:
        o = genus_level((y[a] - y[b]).values, y.species.values)
        R[f"{k}_{lab}"] = dict(g=o["mean_of_genus_means"], lo=o["t_ci95"][0], hi=o["t_ci95"][1], p=o["t_p"], n=o["n_tasks"])
json.dump(R, open("results/a7/c5_salmonella_sens.json", "w"), indent=1, default=float)
for k, v in R.items(): print(k, {a: round(b, 4) if isinstance(b, float) else b for a, b in v.items()})
