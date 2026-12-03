"""R33 control 10: which isolates does discarding censored records remove? Uses committed training-CV results
results/a3/e2_task_level.csv (E2: AFT on all records vs exact-only vs size-matched vs size+class-matched) and the training
data. Classifies each task by whether the exact-only training set is depleted of non-susceptible isolates (prev_exact < prev_all,
right-censoring dominated) or depleted of SUSCEPTIBLE isolates (prev_exact > prev_all, left-censoring dominated), and by
whether it is near single-class (minority share < 5%). Reports the E2 penalty (all - exact_only) and the size share in each group.
Training data / committed CV results only."""
import pandas as pd, numpy as np
e = pd.read_csv("results/a3/e2_task_level.csv")
p = e.pivot_table(index=["task","species"], columns="treatment", values=["bacc","prev_fit","n_fit"]).dropna()
df = pd.DataFrame({
  "pen": p["bacc"]["all"]-p["bacc"]["exact_only"],
  "size_part": p["bacc"]["all"]-p["bacc"]["size_matched"],
  "prev_all": p["prev_fit"]["all"], "prev_exact": p["prev_fit"]["exact_only"], "n_exact": p["n_fit"]["exact_only"]}).reset_index()
df["direction"] = np.where(df.prev_exact > df.prev_all + 0.05, "exact set depleted of S (left-censored lost)",
                   np.where(df.prev_exact < df.prev_all - 0.05, "exact set depleted of NS (right-censored lost)", "balanced (|diff|<=0.05)"))
df["degenerate"] = np.minimum(df.prev_exact, 1-df.prev_exact) < 0.05
rng = np.random.default_rng(0)
def boot(g, f, B=3000):
    sp = g.species.unique(); out=[]
    for _ in range(B):
        s = rng.choice(sp, len(sp)); h = pd.concat([g[g.species==x].sample(frac=1, replace=True, random_state=int(rng.integers(1e9))) for x in s])
        out.append(f(h))
    return np.round(np.percentile(out,[2.5,97.5]),3)
pd.set_option("display.width",200)
print(df.sort_values("pen", ascending=False).round(3).to_string())
print()
tot = df.pen.sum()
for k, g in df.groupby("direction"):
    print(f"{k:50s} tasks={len(g):2d} mean_pen={g.pen.mean():.3f} share_of_total_penalty={g.pen.sum()/tot:.2f} size_share={(g.size_part.mean()/g.pen.mean()):.2f}")
for k, g in df.groupby("degenerate"):
    print(f"exact-only set minority<5%={k}: tasks={len(g)} mean_pen={g.pen.mean():.3f} share_of_total_penalty={g.pen.sum()/tot:.2f}")
nd = df[~df.degenerate]
print(f"\nNon-degenerate tasks: n={len(nd)}, penalty={nd.pen.mean():.3f} CI{boot(nd, lambda h: h.pen.mean())}, size share={nd.size_part.mean()/nd.pen.mean():.2f}")
print(f"All tasks: n={len(df)}, penalty={df.pen.mean():.3f}, size share={df.size_part.mean()/df.pen.mean():.2f}")
print("Median per-task size share (tasks with pen>0.05):", round(((df.size_part/df.pen)[df.pen>0.05]).median(),2))
df.to_csv("REVIEW/r33_controls/c10_discard_direction.csv", index=False)
