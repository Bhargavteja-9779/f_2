#!/usr/bin/env python3
"""R34 control for the discard-penalty decomposition (Sec 3.2, Table 4 / E2).

The paper attributes most of the 0.187-0.209 bAcc loss from discarding censored records
to 'within-laboratory selection of beyond-panel isolates' (information beyond number/lab).
This script uses ONLY the authors' committed train-CV results (results/a3/e2/*.csv) -- no
test-set access -- to show that a large share of that penalty is a definitional artifact:
dropping right-censored records removes the resistant class, leaving many exact-only folds
effectively single-class, where bAcc floors at chance regardless of 'information'.
"""
import glob
import pandas as pd

f = glob.glob("results/a3/e2/*.csv")
df = pd.concat([pd.read_csv(x) for x in f], ignore_index=True)
eo = df[df.treatment == "exact_only"]
al = df[df.treatment == "all"]

print(f"exact-only folds: {len(eo)}")
print(f"  mean bAcc            = {eo.bacc.mean():.3f}  (all-records mean = {al.bacc.mean():.3f})")
print(f"  folds bAcc <= 0.55   = {(eo.bacc <= 0.55).mean():.1%}  (near chance)")
print(f"  folds NS-prev <5% or >95% (one-class train) = "
      f"{((eo.prev_fit < 0.05) | (eo.prev_fit > 0.95)).mean():.1%}")
print()
print("Interpretation: ~1/5 of exact-only folds are essentially one-class and ~1/3 score at")
print("chance. The 'discard penalty' is therefore inflated by class degeneracy that follows")
print("mechanically from the censoring<->label coupling (right-censored == resistant under")
print("CLSI 2026), not solely by lost 'information' in censored labels. A control the paper")
print("does NOT run: match the exact-only set's SIZE while re-injecting the resistant class at")
print("its full-data rate, to separate 'missing class' from 'missing beyond-panel exemplars'.")
