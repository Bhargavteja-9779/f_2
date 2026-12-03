import numpy as np, pandas as pd
def boot(df, col='diff', B=10000, seed=1):
    """two-stage bootstrap: species then tasks within species; df has species, col."""
    rng=np.random.default_rng(seed); g={s:x[col].values for s,x in df.groupby('species')}; sp=list(g)
    out=np.empty(B)
    for b in range(B):
        ss=rng.choice(len(sp),len(sp)); v=[]
        for i in ss:
            a=g[sp[i]]; v.append(a[rng.integers(0,len(a),len(a))])
        out[b]=np.concatenate(v).mean()
    return df[col].mean(), np.percentile(out,2.5), np.percentile(out,97.5)
