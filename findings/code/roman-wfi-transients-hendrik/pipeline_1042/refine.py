import sys,numpy as np,pandas as pd
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
T=pd.read_pickle(f'{W}trans_{prog}_{filt}.pkl')
SL=(prog=='1043')
def feat(r):
    lc=sorted(r.lc,key=lambda u:u['t']); MINP=2
    st=[('P' if (u['ncov']>=MINP and u['ndet']>=max(MINP,0.6*u['ncov'])) else 'A' if (u['ndet']==0 and u['ncov']>=2) else '?') for u in lc]
    seq=[(u,s) for u,s in zip(lc,st) if s!='?']
    trans=[(a[0],b[0]) for a,b in zip(seq,seq[1:]) if a[1]!=b[1]]
    same=[(a,b) for a,b in trans if a['pa']==b['pa'] and b['t']-a['t']>=0.5]
    Pt=[u['t'] for u,s in seq if s=='P']
    stray= SL and min(Pt)>=269.5 and max(Pt)<=287.5
    return pd.Series(dict(ntrans=len(trans),nsame=len(same),stray=stray,tr=';'.join(f"{a['t']:.0f}->{b['t']:.0f}@{a['pa']}" for a,b in same)))
F=T.apply(feat,axis=1); T=pd.concat([T,F],axis=1)
s=T[(T.nPday>=2)&(T.blocks==1)&(T.wf_bad==0)&(T.nsame>=1)&(~T.stray)]
print('same-PA transition',len(s)); s2=s[s.bright.map(len)==0]; print(' not near bright',len(s2))
pd.set_option('display.width',250)
print(s2[['mid','ra','dec','m','pat','nPday','nPpos','tr']].to_string())
s2.to_pickle(f'{W}ref_{prog}_{filt}.pkl')
print('near-bright ones:',len(s)-len(s2))
