import pandas as pd, sys
prog=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 30
c=pd.read_parquet(f'post2_{prog}.parquet'); A=pd.read_parquet(f'combA_{prog}.parquet')
ok=c[(c.npt>=2)&(c.pixshared==1)&(c.edge<0.5)].sort_values('zmin',ascending=False)
for _,r in ok.head(n).iterrows():
    G=A[A.g==r.g]
    print(int(r.g), f"{r.ra:.5f} {r.dec:.5f} z={r.zmin:.1f} dm={r.dm:.2f} e{int(r.ge1)}->{int(r.ge2)} {r.filts} npt={r.npt} imf={r.imf:.2f}")
    for pt,H in G.groupby('pt'):
        P=H.pivot_table(index='ge',columns='f',values='m')
        if len(P)>1 or abs(P.values-1).max()>0.05: print('   ',pt,' '.join(f"e{e}:"+'/'.join(f"{v:.2f}" for v in P.loc[e].values) for e in P.index), list(P.columns))
