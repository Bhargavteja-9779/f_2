#!/usr/bin/env python3
"""E.6.4 gate: compare our rubric scores (latest row of benchmark/our_scores.csv, or --version) against the reference set."""
import sys, pandas as pd, datetime
ITEMS=['novelty','gap','datasets','baselines','ablation','statistics','robustness_error','interpretability','reproducibility','significance','clarity']
ref=pd.read_csv("benchmark/rubric_scores.csv"); ours=pd.read_csv("benchmark/our_scores.csv")
ver=sys.argv[sys.argv.index("--version")+1] if "--version" in sys.argv else ours.version.iloc[-1]
o=ours[ours.version==ver].iloc[-1]
med=ref[ITEMS].median(); q75=ref[ITEMS].quantile(.75)
rows=[]; 
for it in ITEMS:
    rows.append(dict(item=it,ours=o[it],ref_median=med[it],ref_q75=q75[it],ref_max=ref[it].max(),ge_median=o[it]>=med[it],ge_q75=o[it]>=q75[it]))
t=pd.DataFrame(rows)
c1=t.ge_median.all(); c2=bool(t.loc[t.item=="novelty","ge_q75"].iloc[0]) and (t[t.item!="novelty"].ge_q75.sum()>=2)
tot_ref=ref[ITEMS].sum(1); tot=o[ITEMS].sum()
rank=(tot_ref<tot).mean()
L=[f"# Benchmark report {ver} ({o['stage']})",f"Generated {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')} by scripts/benchmark_compare.py. Reference set: {len(ref)} Frontiers in Microbiology Original Research papers (benchmark/reference_set.csv), full-text scored (benchmark/rubric_scores.csv). Scorer of our paper: {o['scorer']}.","",
t.to_markdown(index=False),"",f"Total: ours {tot} vs reference median {tot_ref.median()} (max {tot_ref.max()}); ours exceeds {rank:.0%} of reference papers.","",
f"- Condition 1 (every item ≥ reference median): {'PASS' if c1 else 'FAIL'}",f"- Condition 2 (novelty ≥ 75th percentile AND ≥2 other items ≥ 75th percentile): {'PASS' if c2 else 'FAIL'}",
"- Condition 3 (no reference paper with the same task makes the contribution redundant): assessed manually below.","",f"**Automatic verdict: {'PASS' if (c1 and c2) else 'FAIL'}** (conditions 1–2)."]
print("\n".join(L)); 
if "--write" in sys.argv: open(f"benchmark/benchmark_report_{ver}.md","w").write("\n".join(L)+"\n")
