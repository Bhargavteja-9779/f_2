# Re-score stored v2 locked-test predictions (no refit) on independence subsets. CLSI 2026, thr 0.5.
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/f_2/src'); sys.path.insert(0,'/home/user/f_2/scripts')
import os; os.chdir('/home/user/f_2')
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.metrics import binary_metrics
SC='/tmp/claude-0/-home-user-f-2/7a8e1c58-716d-5d0f-9fde-d823f7dae0d4/scratchpad/r25'
d=pd.read_parquet('data/frozen/mic_long_v2.parquet'); sp=pd.read_csv(f'{SC}/splits_alias.csv')
meta=d.drop_duplicates('biosample').set_index('biosample')
spi=sp.set_index('biosample')
# bioproject overlap per species
dd=d.merge(sp[['biosample','split']],on='biosample')
trbp=dd[dd.split=='train'].groupby('species').bioproject.apply(set)
trgeno=dd[dd.split=='train'].drop_duplicates('biosample').assign(g=lambda x:x.AMR_genotypes.fillna('').map(lambda s:','.join(sorted(str(s).split(','))))).groupby('species').g.apply(set)
lt=sp[sp.split=='locked_test'].set_index('biosample')
m=meta.reindex(lt.index)
lt['bp_in_train']=[b in trbp.get(s,set()) for s,b in zip(lt.species,m.bioproject)]
lt['geno_in_train']=[','.join(sorted(str(g if isinstance(g,str) else '').split(','))) in trgeno.get(s,set()) for s,g in zip(lt.species,m.AMR_genotypes)]
lt['plat']=m.laboratory_typing_platform.fillna('none').str.lower().values
lt['host']=m.host.fillna('').str.lower().values
subsets={
 'all': lt.index,
 'no_alias': lt.index[~lt.ov_g1.astype(bool)],
 'no_alias_no_bp_no_cluster': lt.index[~lt.ov_g1.astype(bool) & ~lt.bp_in_train & ~lt.cluster_in_train.astype(bool)],
 'novel_genotype': lt.index[~lt.geno_in_train],
}
for k,v in subsets.items(): print(k,len(v),flush=True)
lt.to_csv(f'{SC}/lt_flags.csv')
ts=pd.read_csv('data/splits/task_selection.csv').query('selected')
methods=['aft_xgb','abl_aft_drop_censored','amrfinder_rule','reg_exact_xgb','binary_harmonised','binary_harmonised_hier','majority']
ed='CLSI 2026'; rows=[]
for r in ts.itertuples():
    task=f"{r.species.replace(' ','_')}__{r.drug.replace(' ','_')}"
    bp=E.lookup(r.species,r.drug,ed)
    for meth in methods:
        for f in sorted(glob.glob(f'results/runs_v2/{task}__{meth}/*/seed_*/predictions.parquet')):
            seed=int(f.split('seed_')[1].split('/')[0])
            P=pd.read_parquet(f); P=P[P.set=='locked_test']
            c=np.array([categorise(l,h,bp['S'],bp['R'],'CLSI') for l,h in zip(P.lo,P.hi)])
            y=np.where(c=='S',0.,np.where(np.isin(c,['I','R']),1.,np.nan))
            for sn,idx in subsets.items():
                k=P.biosample.isin(idx).values & ~np.isnan(y)
                if k.sum()<10 or len(np.unique(y[k]))<2: continue
                b=binary_metrics(y[k],P['p_ns_CLSI_2026'].values[k],0.5)
                rows.append(dict(task=task,species=r.species,method=meth,seed=seed,subset=sn,bacc=b['bacc'],n=int(k.sum()),npos=int(y[k].sum())))
    print(task,flush=True)
R=pd.DataFrame(rows); R.to_csv(f'{SC}/rescore_seed.csv',index=False)
