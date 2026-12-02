import os,sys,json
os.environ["OMP_NUM_THREADS"]="1"; os.chdir("/home/user/f_2"); sys.path.insert(0,"src")
import numpy as np, pandas as pd, multiprocessing as mp
from bpdrift import experiment as E
from bpdrift.metrics import essential_agreement
from bpdrift.mic import step_interval
d0=pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp=pd.read_csv("data/splits/isolate_splits.csv")
ts=pd.read_csv("data/splits/task_selection.csv"); ts=ts[ts.selected]
def run(a):
    species,drug=a; task=f"{species.replace(' ','_')}__{drug.replace(' ','_')}"
    d=d0[(d0.species==species)&(d0.drug==drug)].merge(sp[["biosample","split"]],on="biosample"); tr=d[d.split=="train"].reset_index(drop=True)
    ba=json.load(open(f"results/runs_v2/{task}__aft_xgb/tuning.json"))["best"]
    res={}
    for sc in [0.1,0.25]:
        st=[];lo=[];hi=[];P=[];Y=[]
        for a_,b_ in E.inner_folds(tr,5):
            A,B=tr.iloc[a_],tr.iloc[b_]; Xa,Xb,_=E.features(A,B,"aft_xgb")
            q=E.fit_predict("aft_xgb",dict(ba,scale=sc),0,Xa,A,Xb,B,species,drug)
            y,bp=E.truth_ns(B,species,drug,"CLSI 2026"); P+=list(q.p_ns(bp["S"],bp["R"],"CLSI")); Y+=list(y)
            st+=list(q.step); lo+=list(B.lo); hi+=list(B.hi)
        s=np.array([step_interval(l,h) for l,h in zip(lo,hi)]); Y=np.array(Y);P=np.array(P);k=~np.isnan(Y)
        yh=P[k]>=0.5; yy=Y[k]==1
        res[sc]=dict(eaex=essential_agreement(np.array(st),s[:,0],s[:,1],True)[0],eaint=essential_agreement(np.array(st),s[:,0],s[:,1])[0],bacc=0.5*((yh&yy).sum()/yy.sum()+(~yh&~yy).sum()/(~yy).sum()))
    return task,res
if __name__=="__main__":
    with mp.Pool(4) as p: r=p.map(run,[(x.species,x.drug) for x in ts.itertuples()])
    json.dump(r,open(sys.argv[1],"w"))
