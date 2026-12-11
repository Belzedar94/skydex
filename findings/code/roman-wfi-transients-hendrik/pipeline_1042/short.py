# short.py prog filt : final strict shortlist from comp_<prog>_<filt>.pkl
import sys,numpy as np,pandas as pd
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
T0=float(sys.argv[3]) if len(sys.argv)>3 else 270  # ignore transitions involving units before T0 (1043: 20./21.9 PSF/WCS issues)
s=pd.read_pickle(f'{W}comp_{prog}_{filt}.pkl')
B=pd.read_parquet(f'{W}bright_{prog}_{filt}.parquet')
def f(r):
    lc=sorted(r.lc,key=lambda u:u['t']); MINP=2
    st=[('P' if (u['ncov']>=MINP and u['ndet']>=max(MINP,0.6*u['ncov'])) else 'A' if (u['ndet']==0 and u['ncov']>=2) else '?') for u in lc]
    seq=[(u,s) for u,s in zip(lc,st) if s!='?']
    same=[(a,b) for a,b in zip(seq,seq[1:]) if a[1]!=b[1] and a[0]['pa']==b[0]['pa'] and a[0]['t']>=T0]
    P=[u for u,s in seq if s=='P']; mags=[u['mag'] for u in P if u['mag']]
    span=P[-1]['t']-P[0]['t']; dm=max(mags)-min(mags) if mags else 0
    bb=B[B.m<13]; dmin=np.hypot(bb.X-r.X,bb.Y-r.Y).min() if len(bb) else 999
    return pd.Series(dict(ok_same=len(same)>0,span=span,dm=dm,dbright13=dmin))
s=s.join(pd.read_pickle(f'{W}cand_{prog}_{filt}.pkl').set_index('mid')[['X','Y']],on='mid')
s=pd.concat([s,s.apply(f,axis=1)],axis=1)
g=s[s.ok_same&(s.nA_good>=2)&(s.bright.map(len)==0)&(s.dbright13>40)]
print('same-PA transition after T0 + completeness + no bright',len(g))
g=g[~((g.span>30)&(g.dm<0.5))]; print(' not constant long-lived',len(g))
pd.set_option('display.width',250)
print(g[['mid','ra','dec','m','pat','span','dm','tr']].sort_values('m').to_string())
g.to_pickle(f'{W}short_{prog}_{filt}.pkl')
