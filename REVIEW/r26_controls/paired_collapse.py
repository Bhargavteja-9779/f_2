# Training-CV only (no test access): AFT interval vs AFT collapsed, SAME hyperparameters (aft_xgb tuned config), same folds, seed 0.
import os, sys
for v in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"]: os.environ.setdefault(v,"1")
sys.path.insert(0,"/home/user/f_2/src"); os.chdir("/home/user/f_2")
import json, numpy as np, pandas as pd, multiprocessing as mp
from bpdrift import experiment as E, models as M
OUT=sys.argv[1]
def best(task,m): return json.load(open(f"results/runs_v2/{task}__{m}/tuning.json"))["best"]
def run(args):
    sp,dr=args; task=f"{sp.replace(' ','_')}__{dr.replace(' ','_')}"
    d=pd.read_parquet("data/frozen/mic_long_v2.parquet"); s=pd.read_csv("data/splits/isolate_splits.csv")
    d=d[(d.species==sp)&(d.drug==dr)].merge(s[["biosample","split"]],on="biosample"); tr=d[d.split=="train"].reset_index(drop=True)
    pa=best(task,"aft_xgb"); pe=best(task,"abl_aft_exactified"); out=[]
    for k,(a,b) in enumerate(E.inner_folds(tr,5)):
        A,B=tr.iloc[a].reset_index(drop=True),tr.iloc[b].reset_index(drop=True); Xa,Xb,_=E.features(A,B,"aft_xgb")
        for name,params,rows in [("interval_pa",pa,A),("collapse_pa",pa,E.exactify(A)),("collapse_pe",pe,E.exactify(A)),("interval_pe",pe,A)]:
            pb=M.AFTBoost(seed=0,**params).fit(Xa,rows).predict(Xb); ev=E.evaluate(pb,B,sp,dr,editions=["CLSI 2026"])
            out.append(dict(task=task,species=sp,fold=k,arm=name,bacc=ev.get("CLSI 2026",{}).get("bacc",np.nan),ea_exact=ev["EA"]["ea_exact"],ea_interval=ev["EA"]["ea_interval"]))
    return out
if __name__=="__main__":
    ts=pd.read_csv("data/splits/task_selection.csv"); ts=ts[ts.selected]
    res=[]
    with mp.Pool(4) as p:
        for o in p.imap_unordered(run,[(r.species,r.drug) for r in ts.itertuples()]): res+=o; print(o[0]["task"],flush=True)
    pd.DataFrame(res).to_csv(OUT,index=False)
