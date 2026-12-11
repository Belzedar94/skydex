import pandas as pd, numpy as np, sys
prog=sys.argv[1]; suf=sys.argv[2] if len(sys.argv)>2 else ''
O=pd.read_parquet(f'comb_{prog}{suf}.parquet'); A=pd.read_parquet(f'combA_{prog}{suf}.parquet')
c=O[(O.nf>=3)&(O.zmin>6)&(abs(O.dm)<1.5)&O.samepa].sort_values('zmin',ascending=False)
for _,r in c.head(int(sys.argv[3]) if len(sys.argv)>3 else 20).iterrows():
    G=A[A.g==r.g]
    print(int(r.g), f"{r.ra:.5f} {r.dec:.5f} z={r.zmin:.1f} dm={r.dm:.2f} e{int(r.ge1)}->{int(r.ge2)} {r.filts}")
    for pt,H in G.groupby('pt'):
        P=H.pivot_table(index='ge',columns='f',values='m')
        print('   ',pt,' '.join(f"e{e}:"+'/'.join(f"{v:.2f}" for v in P.loc[e].values) for e in P.index), list(P.columns))
