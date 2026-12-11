import pandas as pd, numpy as np, sys
from scipy.spatial import cKDTree
A=pd.read_parquet(sys.argv[1]); OUT=sys.argv[2]
ra0,dec0=A.ra.median(),A.dec.median()
A['X']=(A.ra-ra0)*np.cos(np.radians(dec0))*3600; A['Y']=(A.dec-dec0)*3600
HOT=2048|4096|1  # hot, warm, do-not-use
A=A[(A.image_flags & HOT)==0]
A=A[(A.warning_flags==0)&np.isfinite(A.aper02_flux)&np.isfinite(A.X)]
rows=[]
for f,g in A.groupby('filt'):
    g0=g[g.epoch==0]; g1=g[g.epoch==1]
    # reference positions: sources detected in >=3 exposures of either epoch (cluster by rounding via KD-tree on epoch0+1 combined)
    P=g[['X','Y']].values; t=cKDTree(P)
    seeds=g[g.det_significance>10]
    seeds=seeds.sort_values('det_significance',ascending=False)
    used=np.zeros(len(g),bool); idx_of={i:k for k,i in enumerate(g.index)}
    out=[]
    for i,(x,y) in zip(seeds.index,seeds[['X','Y']].values):
        k=idx_of[i]
        if used[k]: continue
        nb=t.query_ball_point([x,y],0.25); used[nb]=True
        s=g.iloc[nb]
        e0=s[s.epoch==0]; e1=s[s.epoch==1]
        if len(e0)<3 or len(e1)<3: continue
        f0=np.median(e0.aper02_flux); f1=np.median(e1.aper02_flux)
        s0=1.4826*np.median(np.abs(e0.aper02_flux-f0))/np.sqrt(len(e0)) + 1e-9
        s1=1.4826*np.median(np.abs(e1.aper02_flux-f1))/np.sqrt(len(e1)) + 1e-9
        err=np.hypot(np.hypot(s0,s1), 0.02*max(f0,f1))  # 2% systematic floor
        out.append((f,np.median(s.ra),np.median(s.dec),x,y,f0,f1,(f1-f0)/err,len(e0),len(e1),s.is_extended.mean(),np.median(s.kron_abmag)))
    rows+=out; print(f,len(out),flush=True)
V=pd.DataFrame(rows,columns=['filt','ra','dec','X','Y','f0','f1','sig','n0','n1','ext','mag'])
V.to_parquet(OUT)
