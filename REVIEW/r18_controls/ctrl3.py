import os,sys,json
os.environ["OMP_NUM_THREADS"]="1"; os.chdir("/home/user/f_2"); sys.path.insert(0,"src")
import numpy as np, pandas as pd, multiprocessing as mp
from bpdrift import experiment as E
d0=pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp=pd.read_csv("data/splits/isolate_splits.csv")
ts=pd.read_csv("data/splits/task_selection.csv"); ts=ts[ts.selected]
def run(a):
    species,drug=a; task=f"{species.replace(' ','_')}__{drug.replace(' ','_')}"
    d=d0[(d0.species==species)&(d0.drug==drug)].merge(sp[["biosample","split"]],on="biosample"); tr=d[d.split=="train"].reset_index(drop=True)
    hA=json.load(open(f"results/runs_v2/{task}__aft_xgb/tuning.json"))["history"]
    folds=E.inner_folds(tr,5); out=[]
    for h in hA:
        sc=[]
        for a_,b_ in folds:
            A,B=tr.iloc[a_],tr.iloc[b_]; Xa,Xb,_=E.features(A,B,"abl_aft_exactified")
            pb=E.fit_predict("abl_aft_exactified",h["config"],0,Xa,A,Xb,B,species,drug)
            ev=E.evaluate(pb,B,species,drug,editions=["CLSI 2026"])
            if "CLSI 2026" in ev: sc.append(ev["CLSI 2026"]["bacc"])
        out.append((h["inner_bacc"],float(np.mean(sc)) if sc else float("nan")))
    return task,out
if __name__=="__main__":
    with mp.Pool(4) as p: r=p.map(run,[(x.species,x.drug) for x in ts.itertuples()])
    json.dump(r,open(sys.argv[1],"w"))
