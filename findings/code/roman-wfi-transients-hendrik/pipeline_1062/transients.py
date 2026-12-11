import pandas as pd, numpy as np, sys
from scipy.spatial import cKDTree
src=sys.argv[1]; out=sys.argv[2]
d=pd.read_parquet(src)
ra0,dec0=d.ra.median(),d.dec.median()
d['X']=(d.ra-ra0)*np.cos(np.radians(dec0))*3600; d['Y']=(d.dec-dec0)*3600
d['expid']=d.visit+'_'+d.exp.astype(str)
res=[]
for f,g in d.groupby('filt'):
    g=g[np.isfinite(g.X)&np.isfinite(g.Y)]
    for ep in (0,1):
        A=g[g.epoch==ep]; B=g[g.epoch!=ep]
        tB=cKDTree(B[['X','Y']].values); tA=cKDTree(A[['X','Y']].values)
        strong=A[(A.det_significance>12)&(A.kron_abmag<25.5)&(A.warning_flags==0)]
        P=strong[['X','Y']].values
        nB=np.array([len(x) for x in tB.query_ball_point(P,0.5)])
        cov=np.array([len(x) for x in tB.query_ball_point(P,10.0)])
        sameA=tA.query_ball_point(P,0.15)
        expsA=A.expid.values
        nexpA=np.array([len(set(expsA[i])) for i in sameA])
        sel=(nB==0)&(nexpA>=3)
        c=strong[sel].copy(); c['nexp_same']=nexpA[sel]
        # robust coverage: number of epoch-B exposures that have neighbours in all 4 quadrants within 8"
        Bx=B.X.values; By=B.Y.values; Be=B.expid.values
        good=[]
        for (x,y),idx in zip(c[['X','Y']].values, tB.query_ball_point(c[['X','Y']].values,8.0)):
            idx=np.array(idx,dtype=int)
            if len(idx)==0: good.append(0); continue
            q=(Bx[idx]>x).astype(int)*2+(By[idx]>y).astype(int)
            ok=0
            for e in np.unique(Be[idx]):
                m=Be[idx]==e
                if len(np.unique(q[m]))==4: ok+=1
            good.append(ok)
        c['cov']=good
        c=c[c['cov']>=3]
        c['present_epoch']=ep
        res.append(c)
        print(f,ep,len(A),'strong',len(strong),'cands',len(c),flush=True)
R=pd.concat(res)
R.to_parquet(out)
