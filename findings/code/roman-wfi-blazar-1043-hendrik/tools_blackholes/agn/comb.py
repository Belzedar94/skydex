"""comb.py prog f1,f2,.. [shuf] : cross-filter coherent nuclear variability of extended objects"""
import pandas as pd, numpy as np, sys, itertools
from scipy.spatial import cKDTree
prog=sys.argv[1]; F=sys.argv[2].split(','); suf='_shuf' if len(sys.argv)>3 else ''
ZS=float(__import__('os').environ.get('ZS','4')); DM=float(__import__('os').environ.get('DM','0.05'))
Os={f:pd.read_parquet(f'stats_{prog}_{f}.parquet') for f in F}
Es={f:pd.read_parquet(f'ep_{prog}_{f}{suf}.parquet') for f in F}
# global epochs
allt=np.sort(np.concatenate([E.t.values for E in Es.values()]))
br=np.r_[0,np.cumsum(np.diff(allt)>1.5)]; 
def gep(t): return br[np.searchsorted(allt,t)]
ref=F[0]; R=Os[ref]; R=R[(R.nep>=2)&(R.ext>0.5)]
ra0,dec0=R.ra.median(),R.dec.median()
def xy(O): return np.c_[(O.ra-ra0)*np.cos(np.radians(dec0))*3600,(O.dec-dec0)*3600]
# master = union of extended objects of all filters, matched within 0.25"
M=pd.concat([Os[f][(Os[f].nep>=2)&(Os[f].ext>0.5)][['ra','dec']].assign(f=f) for f in F]).reset_index()
T=cKDTree(xy(M)); P=T.query_pairs(0.25,output_type='ndarray')
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
n=len(M); nc,lab=connected_components(coo_matrix((np.ones(len(P)),(P[:,0],P[:,1])),shape=(n,n)),directed=False); M['g']=lab
nobj=M.groupby(['g','f']).size(); badg=set(nobj[nobj>1].index.get_level_values(0))
M=M[~M.g.isin(badg)]
rows=[]
for f in F:
    E=Es[f].copy(); E['ge']=gep(E.t.values); E['f']=f
    m=M[M.f==f][['obj','g']]
    rows.append(E.merge(m,on='obj'))
A=pd.concat(rows)
A=A.groupby(['g','f','ge','pt']).agg(m=('m','mean'),se=('se','min'),n=('n','sum'),pa=('pa','median'),t=('t','mean')).reset_index()
A=A[A.se>0]
A=A[A.groupby('g').f.transform('nunique')>=2]
B=A.merge(A,on=['g','f','pt'],suffixes=('1','2')); B=B[B.ge1<B.ge2]
B['z']=(B.m2-B.m1)/np.hypot(B.se1,B.se2); B['dmag']=-2.5*np.log10(B.m2/B.m1)
B['dpa']=abs(((B.pa1-B.pa2+180)%360)-180)
B['sgn']=np.sign(B.z); B['ok']=(abs(B.z)>ZS)&(abs(B.dmag)>DM)
K=B[B.ok].groupby(['g','ge1','ge2','sgn']).agg(nf=('f','nunique'),zmin=('z',lambda x:abs(x).min()),dm=('dmag','mean'),filts=('f',lambda x:','.join(sorted(x))),dpa=('dpa','max')).reset_index()
K=K[K.nf>=2]; K['samepa']=K.dpa<5
K=K.sort_values('zmin',ascending=False)
out=[]
for g,G in K.groupby('g'):
    r=G.iloc[0].to_dict(); r['npairs']=len(G); r['samepa_any']=bool(G.samepa.any()); out.append(r)
O=pd.DataFrame(out)
if len(O):
    pos=M.groupby('g')[['ra','dec']].median(); O=O.join(pos,on='g')
O.to_parquet(f'comb_{prog}{suf}.parquet'); A.to_parquet(f'combA_{prog}{suf}.parquet'); M.to_parquet(f'combM_{prog}{suf}.parquet')
print(prog,suf or 'real','groups',nc,'candidates',len(O), 'samepa_any',int(O.samepa_any.sum()) if len(O) else 0, 'nf3',int((O.nf>=3).sum()) if len(O) else 0)
