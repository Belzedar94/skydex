import pandas as pd, numpy as np, sys
from scipy.spatial import cKDTree
prog,filt=sys.argv[1],sys.argv[2]
for m in ['real','shuf','split']:
    W=pd.read_parquet(f'two_{prog}_{filt}_{m}.parquet').dropna(subset=['dm'])
    cd=np.cos(np.radians(W.dec.median())); X=np.c_[W.ra*cd,W.dec]
    k=min(60,len(W)-1); d,i=cKDTree(X).query(X,k+1)
    dm=W.dm.values; nb=dm[i[:,1:]]
    med=np.median(nb,1); mad=1.4826*np.median(np.abs(nb-med[:,None]),1)
    # also scale by own error
    W['dmc']=dm-med; W['zc']=W.dmc/np.hypot(mad,np.abs(W.dm/W.z))
    sel=(abs(W.zc)>5)&(abs(W.dmc)>0.15)&(np.sign(W.zh0)==np.sign(W.z))&(np.sign(W.zh1)==np.sign(W.z))&(abs(W.zh0)>3)&(abs(W.zh1)>3)&(W.nv0>=2)&(W.nv1>=2)&(np.sign(W.dmc)==np.sign(W.dm))
    W['sel']=sel; W.to_parquet(f'twoc_{prog}_{filt}_{m}.parquet')
    print(prog,m,'galaxies',len(W),'neighbor-corrected candidates',int(sel.sum()),'brighter',int((sel&(W.dmc<0)).sum()),'fainter',int((sel&(W.dmc>0)).sum()))
