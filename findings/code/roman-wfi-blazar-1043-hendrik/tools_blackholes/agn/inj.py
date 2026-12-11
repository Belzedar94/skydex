import pandas as pd, numpy as np, json
rng=np.random.default_rng(7)
M=pd.read_parquet('combM_1043.parquet'); C=pd.read_parquet('comb_1043.parquet')
gg=M.groupby('g').f.nunique(); good=gg[gg==2].index.difference(C.g)  # galaxies in both filters, not already flagged
sel=rng.choice(good,600,replace=False); amps=np.repeat([0.05,0.1,0.2,0.3,0.5,1.0],100)
I=pd.DataFrame({'g':sel,'A':amps})
dets={f:pd.read_parquet(f'det_1043_{f}.parquet') for f in ['f087','f158']}
# epoch of injection: one random day of the f158 detections of that object
m158=M[(M.f=='f158')&M.g.isin(sel)].set_index('g').obj
D=dets['f158']; days=D[D.obj.isin(m158.values)].groupby('obj').t.apply(lambda t: np.unique(np.floor(t)))
I['day']=[rng.choice(days[m158[g]]) if m158[g] in days.index else -1 for g in I.g]
for f,D in dets.items():
    mm=M[(M.f==f)&M.g.isin(sel)][['obj','g']].merge(I,on='g')
    X=D.merge(mm[['obj','A','day']],on='obj',how='left')
    hit=(np.floor(X.t)==X.day); X['aper04_flux']=X.aper04_flux.astype('float64')
    X.loc[hit,'aper04_flux']*=1+X.A[hit]; X.loc[hit,'fn']*=1+X.A[hit]
    X.drop(columns=['A','day']).to_parquet(f'det_1043inj_{f}.parquet'); print(f,hit.sum())
I.to_parquet('inj_1043.parquet')
