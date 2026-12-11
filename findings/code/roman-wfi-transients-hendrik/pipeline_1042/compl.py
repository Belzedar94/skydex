# compl.py prog filt : local completeness test of absence units for refined candidates
import sys,numpy as np,pandas as pd
from scipy.spatial import cKDTree
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
Z=np.load(f'{W}mat_{prog}_{filt}.npz'); ND,COV,MG,X,Y,t,pa=[Z[k] for k in ('ND','COV','MG','X','Y','t','pa')]
MINP=2
Pm=(ND>=MINP)&(ND>=0.6*COV)&(COV>=MINP); cov=COV>=2
stable=(Pm.sum(1)>=0.9*cov.sum(1))&(cov.sum(1)>=5)
mref=np.nanmedian(np.where(Pm,MG,np.nan),1)
tr=cKDTree(np.c_[X,Y])
s=pd.read_pickle(f'{W}ref_{prog}_{filt}.pkl')
res=[]
for r in s.itertuples():
    m=r.mid; mm=r.m
    nb=np.array(tr.query_ball_point([X[m],Y[m]],90)); nb=nb[nb!=m]
    nb=nb[stable[nb]&(np.abs(mref[nb]-mm)<0.5)]
    A=np.where((ND[m]==0)&cov[m])[0]; P=np.where(Pm[m])[0]
    comp=[]
    for u in A:
        k=nb[cov[nb,u]]
        comp.append((len(k), (ND[k,u]>=1).mean() if len(k) else np.nan))
    cA=np.array([c[1] for c in comp]); nA=np.array([c[0] for c in comp])
    res.append(dict(mid=m,nref=int(np.median(nA)) if len(nA) else 0,cmin=float(np.nanmin(cA)) if len(cA) else np.nan,cmed=float(np.nanmedian(cA)) if len(cA) else np.nan,
                    nA_good=int(np.sum((cA>=0.95)&(nA>=5)))))
C=pd.DataFrame(res); s=s.merge(C,on='mid')
s.to_pickle(f'{W}comp_{prog}_{filt}.pkl')
g=s[(s.nA_good>=2)]
print('refined',len(s),'with >=2 absence units at >=95% local completeness',len(g))
pd.set_option('display.width',250)
print(g[['mid','ra','dec','m','pat','nPday','nPpos','tr','nref','cmin','nA_good']].sort_values('m').to_string())
