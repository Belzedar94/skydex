"""post.py prog [suf]: reject pointing-inconsistent groups; count pointings confirming change"""
import pandas as pd, numpy as np, sys
prog=sys.argv[1]; suf=sys.argv[2] if len(sys.argv)>2 else ''
O=pd.read_parquet(f'comb_{prog}{suf}.parquet'); A=pd.read_parquet(f'combA_{prog}{suf}.parquet')
c=O[(O.nf>=2)&(O.zmin>6)&(abs(O.dm)<1.5)&O.samepa].copy()
A=A[A.g.isin(c.g)]
# 1) inconsistency between pointings in same epoch+filter
def incons(G):
    bad=0
    for (f,e),H in G.groupby(['f','ge']):
        if len(H)<2: continue
        z=(H.m.max()-H.m.min())/np.hypot(H.se.max(),H.se.min())
        if z>5 and abs(np.log(H.m.max()/H.m.min()))>0.08: bad+=1
    return bad
# 2) global level ratio: extreme values (>3x or <1/3) inside one pointing only -> artifact
def stats(G,r):
    inc=incons(G)
    # number of pointings showing the same-sign change between e1 and e2 (any filter) or levels consistent with it
    pts=G[G['ge'].isin([r.ge1,r.ge2])].pt.unique()
    nconf=0
    for p in pts:
        H=G[G.pt==p]
        a=H[H['ge']==r.ge1].set_index('f').m; b=H[H['ge']==r.ge2].set_index('f').m
        com=a.index.intersection(b.index)
        if len(com) and (np.sign(b[com]-a[com])==r.sgn).all() and (abs(np.log(b[com]/a[com]))>0.04).all(): nconf+=1
    # also epochs e1/e2 covered by other pointings: do they agree with level?
    ext=((G.m>3)|(G.m<1/3)).mean()
    return inc,nconf,ext
R=[stats(A[A.g==r.g],r) for _,r in c.iterrows()]
c['incons']=[x[0] for x in R]; c['nconf']=[x[1] for x in R]; c['extreme']=[x[2] for x in R]
c.to_parquet(f'post_{prog}{suf}.parquet')
ok=c[(c.incons==0)&(c.extreme==0)]
print(prog,suf or 'real','after z/dm/pa',len(c),'consistent',len(ok),'nf3',(ok.nf>=3).sum(),'nconf>=2',(ok.nconf>=2).sum(),'nf3&nconf2',((ok.nf>=3)&(ok.nconf>=2)).sum())
