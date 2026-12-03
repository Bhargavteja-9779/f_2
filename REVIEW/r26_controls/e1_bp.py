import sys, glob, math; sys.path.insert(0,'src')
import pandas as pd, numpy as np
from bpdrift.breakpoints import lookup
fs=glob.glob('results/a3/e1/*.csv'); d=pd.concat([pd.read_csv(f) for f in fs])
d=d[d.get('skipped').isna()] if 'skipped' in d else d
d=d[d.frac>0]
kS={}
for (sp,dr) in d[['species','drug']].drop_duplicates().itertuples(index=False):
    kS[(sp,dr)]=round(math.log2(lookup(sp,dr,'CLSI 2026')['S']))
d['kS']=[kS[(a,b)] for a,b in zip(d.species,d.drug)]
# right limit U: censored '>2^U' ; category lost iff U < kS (some censored readings straddle S)
d['U_below_bp']=d.U.notna() & (d.U<d.kS)
# left limit L: '<=2^L' ambiguous iff L > kS
d['L_above_bp']=d.L.notna() & (d.L>d.kS)
d['crosses']=d.U_below_bp|d.L_above_bp
B=d.pivot_table(index=['task','species','side','frac','fold','crosses'],columns='treatment',values='bacc')
E=d.pivot_table(index=['task','species','side','frac','fold','crosses'],columns='treatment',values='ea_exact')
W=pd.DataFrame(dict(dbacc=B['interval']-B['collapse'],dea=E['interval']-E['collapse'])).reset_index()
print(W.groupby(['side','frac','crosses']).agg(n=('dbacc','size'),dbacc=('dbacc','mean'),dea=('dea','mean')).round(3).to_string())
print(W.groupby('crosses')[['dbacc','dea']].agg(['mean','median','size']).round(3))
# task-level (mean over folds), per side/frac, share of folds crossing
T=W.groupby(['task','species','side','frac']).agg(dbacc=('dbacc','mean'),cross=('crosses','mean')).reset_index()
from scipy.stats import spearmanr
for (s,f),g in T.groupby(['side','frac']): print(s,f,'share folds crossing',round(g.cross.mean(),2),'rho(cross,dbacc)',round(spearmanr(g.cross,g.dbacc)[0],2))
