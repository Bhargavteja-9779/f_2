import pandas as pd, re, json
s=pd.read_csv('/home/user/f_2/data/splits/isolate_splits.csv')
def t1(g):
    if g in ('FDA-CVM','FDA-CFSAN','FDA (unspecified centre)','us food and drug administration'): return 'FDA'
    if g in ('jcvi','j craig venter institute'): return 'JCVI'
    if 'louisiana' in g: return 'LSU/LADDL'
    if 'melbourne' in g: return 'UMelb'
    if 'larissa' in g: return 'Larissa'
    if 'sastra' in g: return 'SASTRA'
    if 'gamaleya' in g: return 'Gamaleya'
    if 'south dakota' in g or 'sdsu' in g: return 'SDSU'
    if 'ohio department of agriculture' in g: return 'OhioDA'
    return g
def t2(g):
    g1=t1(g)
    if 'vetlirn' in g: return 'VetLIRN'
    if 'narms' in g or g=='national antimicrobial resistance monitoring system': return 'NARMS'
    return g1
s['g1']=s.submitter.map(t1); s['g2']=s.submitter.map(t2)
res={}
for col in ['g1','g2']:
    tr=s[s.split=='train'].groupby('species')[col].apply(set)
    lt=s[s.split=='locked_test'].copy()
    lt['ov']=[g in tr.get(sp,set()) for sp,g in zip(lt.species,lt[col])]
    res[col]=lt.groupby('species').ov.mean().round(3).to_dict(); res[col]['ALL']=round(lt.ov.mean(),3); res[col+'_n']=int(lt.ov.sum())
    s.loc[lt.index,'ov_'+col]=lt.ov
print(json.dumps(res,indent=1))
s.to_csv('splits_alias.csv',index=False)
