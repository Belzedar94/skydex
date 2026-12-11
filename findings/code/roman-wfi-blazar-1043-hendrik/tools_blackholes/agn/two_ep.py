"""two_ep.py prog filt mode  mode: real | shuf | split (within later epoch: first vs second half of its visits)
nuclear variability of extended objects between two epochs, single filter, with halving test"""
import pandas as pd, numpy as np, sys
prog,filt,mode=sys.argv[1],sys.argv[2],sys.argv[3]
D=pd.read_parquet(f'det_{prog}_{filt}.parquet',columns=['obj','ra','dec','t','ep','visit','exp','det','pt','fn','fne','is_extended','image_flags','ncat','x_centroid','y_centroid','aper04_flux'])
import os
if os.environ.get('EXCL'): D=D[~D.visit.str.match(os.environ['EXCL'])]
Z=pd.read_parquet(f'det_{prog}_{filt}.parquet',columns=['zp']).zp
D=D[(abs(Z.loc[D.index]-1)<0.1)]
D=D[(D.ncat>=4)&((D.image_flags.astype('int64')&(1|2|2048|4096|(1<<30)))==0)]
D=D[(D.x_centroid>40)&(D.x_centroid<4048)&(D.y_centroid>40)&(D.y_centroid<4048)]
ext=D.groupby('obj').is_extended.transform('mean'); D=D[ext>0.5]
# merge epochs into two groups: early vs late (gap largest)
ts=np.sort(D.t.unique()); gi=np.argmax(np.diff(ts)); tcut=(ts[gi]+ts[gi+1])/2
D['E']=(D.t>tcut).astype(int)
rng=np.random.default_rng(3)
if mode=='shuf':
    D=D.sort_values('obj'); e=D.E.values.copy(); D['k']=rng.random(len(D)); D=D.sort_values(['obj','k']); D['E']=e
elif mode=='split':
    L=D[D.E==1].copy(); vis=np.sort(L.visit.unique()); half=set(vis[:len(vis)//2])
    L['E']=L.visit.isin(half).astype(int); D=L
med=D.groupby('obj').fn.transform('median'); D['rel']=D.fn/med; D['snr']=D.fn/D.fne
D['sb']=pd.cut(np.log10(D.snr.clip(1,1e5)),np.arange(0,5.01,0.25))
mad=D.groupby('sb',observed=True).rel.apply(lambda x:1.4826*np.median(np.abs(x-1))); D['sig']=D.sb.map(mad).astype(float)
D=D.sort_values(['obj','E','t']); D['h']=D.groupby(['obj','E']).cumcount()%2
def agg(G):
    return G.groupby(['obj','E']).agg(m=('rel','mean'),s=('sig','first'),n=('rel','size'),nv=('visit','nunique')).reset_index()
A=agg(D); A['se']=A.s/np.sqrt(A.n)
W=A.pivot(index='obj',columns='E',values=['m','se','n','nv']).dropna()
W.columns=[f'{a}{b}' for a,b in W.columns]
W=W[(W.n0>=2)&(W.n1>=2)]
W['dm']=-2.5*np.log10(W.m1/W.m0); W['z']=(W.m1-W.m0)/np.hypot(W.se0,W.se1)
# halves
Hh=D.groupby(['obj','E','h']).agg(m=('rel','mean'),s=('sig','first'),n=('rel','size')).reset_index(); Hh['se']=Hh.s/np.sqrt(Hh.n)
zh=[]
for h in (0,1):
    X=Hh[Hh.h==h].pivot(index='obj',columns='E',values=['m','se'])
    X.columns=[f'{a}{b}' for a,b in X.columns]; zh.append(((X.m1-X.m0)/np.hypot(X.se0,X.se1)).rename(f'zh{h}'))
W=W.join(zh[0]).join(zh[1])
pos=D.groupby('obj').agg(ra=('ra','median'),dec=('dec','median'),flux=('aper04_flux','median'))
W=W.join(pos)
sel=(abs(W.z)>6)&(abs(W.dm)>0.1)&(abs(W.dm)<1.5)&(np.sign(W.zh0)==np.sign(W.z))&(np.sign(W.zh1)==np.sign(W.z))&(abs(W.zh0)>3)&(abs(W.zh1)>3)&(W.nv0>=2)&(W.nv1>=2)
W.to_parquet(f'two_{prog}_{filt}_{mode}.parquet')
print(prog,filt,mode,'galaxies with both epochs',len(W),'z>6&|dm|>0.1',int(((abs(W.z)>6)&(abs(W.dm)>0.1)).sum()),'+halves&>=2 visits each',int(sel.sum()))
