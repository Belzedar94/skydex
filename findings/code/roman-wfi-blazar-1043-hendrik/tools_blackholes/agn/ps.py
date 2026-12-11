"""ps.py prog f1,f2,.. [shuf]: variable POINT sources, >=3 epochs, >=2 filters, correlated"""
import pandas as pd, numpy as np, sys, os
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
prog=sys.argv[1]; F=sys.argv[2].split(','); suf='_shuf' if len(sys.argv)>3 else ''
Os={f:pd.read_parquet(f'stats_{prog}_{f}.parquet') for f in F}
Es={f:pd.read_parquet(f'ep_{prog}_{f}{suf}.parquet') for f in F}
allt=np.sort(np.concatenate([E.t.values for E in Es.values()])); br=np.r_[0,np.cumsum(np.diff(allt)>1.5)]
gep=lambda t: br[np.searchsorted(allt,t)]
M=pd.concat([Os[f][(Os[f].nep>=3)&(Os[f].ext<0.2)][['ra','dec','flux']].assign(f=f) for f in F]).reset_index()
ra0,dec0=M.ra.median(),M.dec.median(); X=np.c_[(M.ra-ra0)*np.cos(np.radians(dec0))*3600,(M.dec-dec0)*3600]
P=cKDTree(X).query_pairs(0.2,output_type='ndarray'); n=len(M)
nc,lab=connected_components(coo_matrix((np.ones(len(P)),(P[:,0],P[:,1])),shape=(n,n)),directed=False); M['g']=lab
nob=M.groupby(['g','f']).size(); bad=set(nob[nob>1].index.get_level_values(0)); M=M[~M.g.isin(bad)]
A=pd.concat([Es[f].assign(f=f).merge(M[M.f==f][['obj','g']],on='obj') for f in F])
A['ge']=gep(A.t.values); A=A[A.se>0]
A['dev']=(A.m-1)/A.se
# per (g,f,pt): chi2 and rms
def red(x): return pd.Series({'chi2':((x.m-np.average(x.m,weights=1/x.se**2))**2/x.se**2).sum()/max(len(x)-1,1),'rms':np.std(-2.5*np.log10(x.m)),'nep':len(x),'n3':(abs(x.dev)>3).sum()})
S=A.groupby(['g','f','pt']).apply(red).reset_index()
S=S[(S.nep>=3)]
V=S[(S.chi2>5)&(S.rms>0.05)&(S.n3>=2)]
# need >=2 filters variable in the same pointing with correlated epoch pattern
out=[]
cand=V.groupby(['g','pt']).f.nunique(); cand=cand[cand>=2].index
for g,pt in cand:
    G=A[(A.g==g)&(A.pt==pt)].pivot_table(index='ge',columns='f',values='m')
    fs=[f for f in V[(V.g==g)&(V.pt==pt)].f]
    G=G[fs].dropna()
    if len(G)<3: continue
    C=np.corrcoef(G.values.T); r=C[np.triu_indices(len(fs),1)].min()
    if r>0.7:
        amp=float((-2.5*np.log10(G.min()/G.max())).max())
        out.append(dict(g=g,pt=pt,nf=len(fs),nep=len(G),rmin=r,amp=amp,filts=','.join(fs)))
O=pd.DataFrame(out)
if len(O):
    O=O.join(M.groupby('g')[['ra','dec']].median(),on='g').join(M.groupby('g').flux.median(),on='g')
    O=O.sort_values('amp',ascending=False).drop_duplicates('g')
O.to_parquet(f'ps_{prog}{suf}.parquet'); M.to_parquet(f'psM_{prog}{suf}.parquet'); A.to_parquet(f'psA_{prog}{suf}.parquet')
print(prog,suf or 'real','point groups',M.g.nunique(),'variable f-pt',len(V),'candidates',len(O))
