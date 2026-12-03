# TRAIN only. Known-truth check of E9: shifts fitted on exactly measured records (truth), then right-censor those records
# synthetically (top f of MICs -> '>limit') and refit with the interval likelihood and with collapse (>x -> 2x).
import os, sys
for v in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"]: os.environ.setdefault(v,"1")
sys.path.insert(0,"/home/user/f_2/src"); sys.path.insert(0,"/home/user/f_2/scripts"); os.chdir("/home/user/f_2")
import numpy as np, pandas as pd, multiprocessing as mp
import a3_determinants as D
from bpdrift import experiment as E
def run(args):
    sp,dr=args
    d=pd.read_parquet(D.DATA); s=pd.read_csv(D.SPLITS)
    d=d[(d.species==sp)&(d.drug==dr)].merge(s[["biosample","split"]],on="biosample")
    tr=d[(d.split=="train")&(d.lo==d.hi)].reset_index(drop=True)
    if len(tr)<200 or tr.submitter.nunique()<3: return []
    X,fams=D.det_matrix(tr,dr)
    if not fams: return []
    sub=tr.submitter.values; Xd=D.design(X,sub); nd=X.shape[1]
    w_true=D.fit_shift(Xd,tr,nd); k=np.round(np.log2(tr.lo.values)).astype(int); out=[]
    for f in [0.25,0.4]:
        u=np.unique(k); U=int(u[np.argmin([abs((k>x).mean()-f) for x in u])])
        r=tr.copy(); m=k>U; lo=r.lo.values.astype(float).copy(); hi=r.hi.values.astype(float).copy(); lo[m]=2.0**(U+1); hi[m]=np.inf; r["lo"]=lo; r["hi"]=hi
        wi=D.fit_shift(Xd,r,nd); wc=D.fit_shift(Xd,E.exactify(r),nd)
        for j,fa in enumerate(fams):
            c=X[:,j]==1
            out.append(dict(task=f"{sp}|{dr}",species=sp,family=fa,frac=f,true=w_true[j],interval=wi[j],collapse=wc[j],rc=float(m[c].mean()),n_carr=int(c.sum())))
    return out
if __name__=="__main__":
    ts=pd.read_csv(D.TASKS); ts=ts[ts.selected]; res=[]
    with mp.Pool(4) as p:
        for o in p.imap_unordered(run,[(r.species,r.drug) for r in ts.itertuples()]): res+=o
    R=pd.DataFrame(res); R.to_csv(sys.argv[1],index=False)
    R["err_int"]=R.interval-R.true; R["err_col"]=R.collapse-R.true
    for f,g in R.groupby("frac"):
        print("frac",f,"families",len(g),"tasks",g.task.nunique())
        for lab,mm in [("all",g.rc>=0),("rc>=0.5",g.rc>=0.5),("rc<0.25",g.rc<0.25)]:
            h=g[mm]; print(f"  {lab:8s} n={len(h):3d} interval err mean {h.err_int.mean():+.2f} median {h.err_int.median():+.2f} MAE {h.err_int.abs().mean():.2f} | collapse err mean {h.err_col.mean():+.2f} median {h.err_col.median():+.2f} MAE {h.err_col.abs().mean():.2f} | interval-collapse {(h.interval-h.collapse).mean():+.2f}")
