import os,sys,json
os.environ["OMP_NUM_THREADS"]="1"
os.chdir("/home/user/f_2"); sys.path.insert(0,"src")
import numpy as np, pandas as pd
from bpdrift import experiment as E, models as M
from bpdrift.metrics import binary_metrics
import multiprocessing as mp
d0=pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp=pd.read_csv("data/splits/isolate_splits.csv")
ts=pd.read_csv("data/splits/task_selection.csv"); ts=ts[ts.selected]
def best(task,m): return json.load(open(f"results/runs_v2/{task}__{m}/tuning.json"))["best"]
def run(args):
    species,drug=args; task=f"{species.replace(' ','_')}__{drug.replace(' ','_')}"
    d=d0[(d0.species==species)&(d0.drug==drug)].merge(sp[["biosample","split"]],on="biosample")
    tr=d[d.split=="train"].reset_index(drop=True)
    folds=E.inner_folds(tr,5); res=[]
    ba=best(task,"aft_xgb"); bb=best(task,"binary_harmonised"); br=best(task,"reg_exact_xgb")
    P={k:[] for k in ["y","c3","aft","bin","bin_w","rule","reg","prev","aftsteps","regsteps","lo","hi"]}
    for sc in [0.5,1.0,1.5,2.0,3.0]: P[f"aft_s{sc}"]=[]; P[f"aft_s{sc}_step"]=[]
    for a,b in folds:
        A,B=tr.iloc[a],tr.iloc[b]
        y,bp=E.truth_ns(B,species,drug,"CLSI 2026")
        Xa,Xb,_=E.features(A,B,"aft_xgb")
        pa=E.fit_predict("aft_xgb",ba,0,Xa,A,Xb,B,species,drug)
        pbn=E.fit_predict("binary_harmonised",bb,0,Xa,A,Xb,B,species,drug)
        ya=E.labels_for("binary_harmonised",A,species,drug); prev=np.nanmean(ya)
        kw=dict(bb); m=M.BinaryXGB(seed=0,**kw); 
        import xgboost as xgb
        keep=~np.isnan(ya); w=np.where(ya[keep]==1,(1-prev)/prev,1.0)
        clf=xgb.XGBClassifier(objective="binary:logistic",tree_method="hist",nthread=1,verbosity=0,random_state=0,max_depth=kw["max_depth"],n_estimators=kw["n_estimators"],min_child_weight=kw["min_child_weight"],reg_lambda=kw["reg_lambda"],subsample=kw["subsample"],learning_rate=kw["eta"],colsample_bytree=kw["colsample"])
        clf.fit(Xa[keep],ya[keep],sample_weight=w); pw=clf.predict_proba(Xb)[:,1]
        pr=E.fit_predict("reg_exact_xgb",br,0,Xa,A,Xb,B,species,drug)
        pru=E.fit_predict("amrfinder_rule",{},0,Xa,A,Xb,B,species,drug)
        from bpdrift.interpret import categorise
        c3=np.array([categorise(l,h,bp["S"],bp["R"],"CLSI") for l,h in zip(B.lo,B.hi)])
        P["y"]+=list(y); P["c3"]+=list(c3); P["aft"]+=list(pa.p_ns(bp["S"],bp["R"],"CLSI")); P["bin"]+=list(pbn.p_ns(bp["S"]))
        P["bin_w"]+=list(pw); P["rule"]+=list(pru.p_ns(bp["S"])); P["reg"]+=list(pr.p_ns(bp["S"],bp["R"],"CLSI")); P["prev"]+=[prev]*len(B)
        P["aftsteps"]+=list(pa.step); P["regsteps"]+=list(pr.step); P["lo"]+=list(B.lo); P["hi"]+=list(B.hi)
        for sc in [0.5,1.0,1.5,2.0,3.0]:
            p2=dict(ba,scale=sc); q=E.fit_predict("aft_xgb",p2,0,Xa,A,Xb,B,species,drug)
            P[f"aft_s{sc}"]+=list(q.p_ns(bp["S"],bp["R"],"CLSI")); P[f"aft_s{sc}_step"]+=list(q.step)
    df=pd.DataFrame(P); df["task"]=task; df["aft_scale_sel"]=ba["scale"]; df["aft_dist"]=ba["dist"]; df["bS"]=bp["S"]
    return df
if __name__=="__main__":
    tasks=[(r.species,r.drug) for r in ts.itertuples()]
    out=sys.argv[1]
    with mp.Pool(4) as p: dfs=p.map(run,tasks)
    pd.concat(dfs).to_parquet(out)
