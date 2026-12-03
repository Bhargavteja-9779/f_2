import sys,glob,numpy as np,pandas as pd,os
os.chdir('/home/user/f_2'); sys.path.insert(0,'src')
from bpdrift import experiment as E
rows=[]
for f in glob.glob('results/a3/e1/*.csv'):
    x=pd.read_csv(f)
    if 'U' not in x: continue
    sp,dr=x.species.iloc[0],x.drug.iloc[0]; bp=E.lookup(sp,dr,'CLSI 2026')
    sS=np.log2(bp['S'])
    g=x.drop_duplicates(['fold','side','frac'])[['task','fold','side','frac','U','L','realised_frac']]
    g['bpS']=sS
    rows.append(g)
G=pd.concat(rows)
# right censor at '>2^U': indeterminate under CLSI if U < S-step (i.e. 2^U < S -> >2^U spans S)
G['U_below_bp']=G.U.notna() & (G.U< G.bpS)
G['L_above_bp']=G.L.notna() & (G.L> G.bpS)
print(G.groupby(['side','frac'])[['U_below_bp','L_above_bp','realised_frac']].mean().round(3))
print('tasks',G.task.nunique())
allx=[]
for f in glob.glob('results/a3/e1/*.csv'):
    x=pd.read_csv(f)
    if 'U' not in x: continue
    bp=E.lookup(x.species.iloc[0],x.drug.iloc[0],'CLSI 2026'); x['bpS']=np.log2(bp['S']); allx.append(x)
X=pd.concat(allx)
X=X[X.side.isin(['right','both'])]
k=['task','fold','side','frac']
a=X[X.treatment=='interval'].set_index(k); b=X[X.treatment=='collapse'].set_index(k)
w=a[['U','bpS']].copy(); w['gain_bacc']=a.bacc-b.bacc; w['gain_ea']=a.ea_exact-b.ea_exact; w=w.reset_index()
w['Ubelow']=w.U< w.bpS
t=w.groupby(['task','side','frac','Ubelow'])[['gain_bacc','gain_ea']].mean().reset_index()
print(t.groupby(['side','frac','Ubelow'])[['gain_bacc','gain_ea']].agg(['mean','count']).round(3))
# task-level: tasks where U never below bp
tt=w.groupby(['task','side','frac']).agg(g=('gain_bacc','mean'),anyb=('Ubelow','any')).reset_index()
print(tt.groupby(['side','frac','anyb']).g.agg(['mean','median','count']).round(3))
