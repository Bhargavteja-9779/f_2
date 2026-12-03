"""R33 control 3: size of the 'independent' and other S7 subsets per task, from committed results/a4/rescore_task_level.csv
(stored scores only; nothing re-evaluated)."""
import pandas as pd, numpy as np
r = pd.read_csv("results/a4/rescore_task_level.csv")
a = r[r.method=="aft_xgb"] if "aft_xgb" in set(r.method) else r
print(sorted(r.method.unique()))
m = [x for x in r.method.unique() if x.startswith("aft") and "hier" not in x and "drop" not in x and "exact" not in x][0]
print("method used:", m)
x = r[(r.method==m)]
for (es, sub), g in x.groupby(["eval_set","subset"]):
    g = g.copy(); g["n_neg"] = g.n_cat - g.n_pos
    mino = np.minimum(g.n_pos, g.n_neg)
    print(f"{es:18s} {sub:15s} tasks={len(g):3d} isolates_sum={int(g.n.sum()):6d} median_n={g.n.median():6.0f} median_minority={mino.median():5.0f} tasks_minority<10={int((mino<10).sum())} tasks_minority<5={int((mino<5).sum())}")
ind = x[(x.eval_set=="locked_test")&(x.subset=="independent")].copy(); ind["n_neg"]=ind.n_cat-ind.n_pos
ind["minority"]=np.minimum(ind.n_pos, ind.n_neg)
print(ind.groupby("species").agg(tasks=("task","size"), n=("n","median"), minority=("minority","median")).to_string())
