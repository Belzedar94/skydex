import pandas as pd, numpy as np, sys
prog=sys.argv[1]; filts=sys.argv[2].split(',')
for f in filts:
  for s in ['','_shuf']:
    O=pd.read_parquet(f'stats_{prog}_{f}{s}.parquet')
    g=O[(O.nep>=3)&(O.ext>0.5)]
    for th in [5,8,12]:
        print(f,s or 'real','gal',len(g),'sig>%d'%th,((g.sigd>th)&(abs(g.dm)>0.1)).sum(), 'stars',((O.nep>=3)&(O.ext<0.2)&(O.sigd>th)&(abs(O.dm)>0.1)).sum())
