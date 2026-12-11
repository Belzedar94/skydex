# xmatch.py prog f1,f2,... : cross-filter coincidences among short lists (transients) and var3 'B'
import sys,numpy as np,pandas as pd
from scipy.spatial import cKDTree
prog=sys.argv[1]; FS=sys.argv[2].split(','); W='review/T2/'
G=pd.read_csv(f'{W}gaia_bright_{prog}.csv')
rows=[]
for f in FS:
    s=pd.read_pickle(f'{W}short_{prog}_{f}.pkl')
    for r in s.itertuples():
        P=[u['t'] for u in r.lc if u['ncov']>=2 and u['ndet']>=max(2,0.6*u['ncov'])]
        rows.append(dict(f=f,kind='T',mid=r.mid,ra=r.ra,dec=r.dec,m=r.m,t0=min(P),t1=max(P),pat=r.pat))
    try:
        v=pd.read_pickle(f'{W}var3_{prog}_{f}.pkl'); v=v[v.kind=='B']
        mt=__import__('json').load(open(f'{W}meta_{prog}_{f}.json'))
        for r in v.itertuples():
            ra=mt['RA0']+r.X/3600/np.cos(np.radians(mt['DE0'])); de=mt['DE0']+r.Y/3600
            ts=[float(x.split(':')[1]) for x,c in zip(r.seq.split(),r.s) ] 
            ts=[float(x.split(':')[1]) for x in r.seq.split() if float(x.split(':')[2])<=-1]
            rows.append(dict(f=f,kind='V',mid=r.mid,ra=ra,dec=de,m=r.mref,t0=min(ts),t1=max(ts),pat=r.s))
    except FileNotFoundError: pass
A=pd.DataFrame(rows)
def gq(r):
    d=np.hypot((G.ra-r.ra)*np.cos(np.radians(r.dec)),G.dec-r.dec)*3600; rl=15*10**(0.2*(14-G.phot_g_mean_mag)); return float((d/rl).min())
A['gq']=A.apply(gq,axis=1); A=A[A.gq>1].reset_index(drop=True)
cd=np.cos(np.radians(A.dec.median()))
t=cKDTree(np.c_[A.ra*cd*3600,A.dec*3600]); pr=t.query_pairs(0.4,output_type='ndarray')
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
n=len(A); nc,lab=connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n)),directed=False); A['grp']=lab
out=[]
for g,h in A.groupby('grp'):
    if h.f.nunique()<2: continue
    # time overlap of P intervals
    t0=h.t0.max(); t1=h.t1.min()
    out.append(dict(grp=g,nf=h.f.nunique(),filters=','.join(sorted(h.f.unique())),ra=h.ra.mean(),dec=h.dec.mean(),overlap=t1>=t0-1,
                    detail=' | '.join(f"{r.f}{r.kind}#{r.mid} m{r.m:.1f} {r.t0:.0f}-{r.t1:.0f} {r.pat}" for r in h.itertuples())))
O=pd.DataFrame(out); print('entries',len(A),'multi-filter groups',len(O),'with time overlap',O.overlap.sum() if len(O) else 0)
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',250)
if len(O): print(O[O.overlap].sort_values('nf',ascending=False).to_string()); O.to_pickle(f'{W}xm_{prog}.pkl')
