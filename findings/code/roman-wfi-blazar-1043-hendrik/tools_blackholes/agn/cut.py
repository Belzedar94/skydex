import pandas as pd, numpy as np, sys
prog=sys.argv[1]
for s in ['','_shuf']:
    O=pd.read_parquet(f'comb_{prog}{s}.parquet')
    for nf in [2,3]:
      for z in [4,6,10]:
        c=O[(O.nf>=nf)&(O.zmin>z)&(abs(O.dm)<1.5)&O.samepa]
        print(prog,s or 'real','nf>=',nf,'z>',z,len(c))
