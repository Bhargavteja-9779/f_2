# Subgroup re-score of stored predictions (no refit): host class and platform. CLSI 2026, thr 0.5, locked test.
import sys, glob, numpy as np, pandas as pd, os
os.chdir('/home/user/f_2'); sys.path.insert(0,'src')
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.metrics import binary_metrics
SC='/tmp/claude-0/-home-user-f-2/7a8e1c58-716d-5d0f-9fde-d823f7dae0d4/scratchpad/r25'
d=pd.read_parquet('data/frozen/mic_long_v2.parquet')
m=d.drop_duplicates('biosample').set_index('biosample')
h=m.host.fillna('').str.lower(); iso=m.isolation_source.fillna('').str.lower()
hum=h.str.contains("homo sapiens|human") | iso.str.contains("human|patient|clinical|blood|urine|sputum|wound")
dog=h.str.contains('canis|felis')
hc=pd.Series('nonhuman',index=m.index); hc[hum]='human_true'; hc[hum&dog]='human_label_dog'
ts=pd.read_csv('data/splits/task_selection.csv').query('selected'); rows=[]
for r in ts.itertuples():
    task=f"{r.species.replace(' ','_')}__{r.drug.replace(' ','_')}"; bp=E.lookup(r.species,r.drug,'CLSI 2026')
    tp=d[(d.species==r.species)&(d.drug==r.drug)].set_index('biosample').laboratory_typing_platform.fillna('none').str.lower()
    tp=tp[~tp.index.duplicated()]
    for meth in ['aft_xgb','amrfinder_rule']:
        for f in sorted(glob.glob(f'results/runs_v2/{task}__{meth}/*/seed_*/predictions.parquet')):
            seed=int(f.split('seed_')[1].split('/')[0])
            if meth=='amrfinder_rule' and seed>0: continue
            P=pd.read_parquet(f); P=P[P.set=='locked_test']
            c=np.array([categorise(l,h_,bp['S'],bp['R'],'CLSI') for l,h_ in zip(P.lo,P.hi)])
            y=np.where(c=='S',0.,np.where(np.isin(c,['I','R']),1.,np.nan))
            grp={'host':hc.reindex(P.biosample).values,'plat':tp.reindex(P.biosample).values}
            for gname,gv in grp.items():
                for lev in pd.unique(gv):
                    k=(gv==lev)&~np.isnan(y)
                    if k.sum()<10 or len(np.unique(y[k]))<2: continue
                    b=binary_metrics(y[k],P['p_ns_CLSI_2026'].values[k],0.5)
                    rows.append(dict(task=task,species=r.species,method=meth,seed=seed,g=gname,lev=lev,bacc=b['bacc'],n=int(k.sum()),npos=int(y[k].sum())))
    print(task,flush=True)
pd.DataFrame(rows).to_csv(f'{SC}/rescore_sub.csv',index=False)
