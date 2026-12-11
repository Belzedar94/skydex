"""ps2.py prog [shuf]: from ps tables require correlated multi-filter variability in >=2 independent pointings"""
import pandas as pd, numpy as np, sys
prog=sys.argv[1]; suf='_shuf' if len(sys.argv)>2 else ''
A=pd.read_parquet(f'psA_{prog}{suf}.parquet'); M=pd.read_parquet(f'psM_{prog}{suf}.parquet')
def red(x): return pd.Series({'chi2':((x.m-np.average(x.m,weights=1/x.se**2))**2/x.se**2).sum()/max(len(x)-1,1),'rms':np.std(-2.5*np.log10(x.m)),'nep':len(x),'n3':(abs(x.dev)>3).sum()})
S=A.groupby(['g','f','pt']).apply(red).reset_index()
V=S[(S.nep>=3)&(S.chi2>5)&(S.rms>0.05)&(S.n3>=2)]
k=V.groupby(['g','pt']).f.nunique(); k=k[k>=2].reset_index()
ok=[]
for (g),G in k.groupby('g'):
    good=0
    for pt in G.pt:
        P=A[(A.g==g)&(A.pt==pt)].pivot_table(index='ge',columns='f',values='m')
        fs=list(V[(V.g==g)&(V.pt==pt)].f); P=P[fs].dropna()
        if len(P)>=3 and np.corrcoef(P.values.T)[np.triu_indices(len(fs),1)].min()>0.7: good+=1
    if good>=2: ok.append((g,good))
O=pd.DataFrame(ok,columns=['g','npt_var'])
if len(O): O=O.join(M.groupby('g')[['ra','dec','flux']].median(),on='g')
O.to_parquet(f'ps2_{prog}{suf}.parquet')
npt=A.groupby('g').pt.nunique()
print(prog,suf or 'real','point groups with >=2 pointings',int((npt>=2).sum()),'variable+correlated in >=2 pointings',len(O))
