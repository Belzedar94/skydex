"""mkstamp.py prog g name filt [ge1 ge2]  (uses post2/comb tables)"""
import pandas as pd, sys, subprocess
prog,g,name,f=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]
c=pd.read_parquet(f'comb_{prog}.parquet').set_index('g').loc[g]
e1,e2=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (int(c.ge1),int(c.ge2))
M=pd.read_parquet(f'combM_{prog}.parquet'); o=M[(M.g==g)&(M.f==f)].obj
D=pd.read_parquet(f'det_{prog}_{f}.parquet',filters=[('obj','in',list(map(int,o)))])
A=pd.read_parquet(f'combA_{prog}.parquet'); A=A[A.g==g]
allt=sorted(A.t.unique())
# map detections to global epochs by nearest A.t
import numpy as np
D['ge']=[A.iloc[np.argmin(abs(A.t.values-t))]['ge'] for t in D.t]
P=pd.read_parquet(f'combA_{prog}.parquet')
a=D[D['ge']==e1]; b=D[D['ge']==e2]
com=set(a.pt)&set(b.pt); pt=sorted(com)[0] if com else None
a=a[a.pt==pt].iloc[0] if pt else a.iloc[0]; b=b[b.pt==pt].iloc[0] if pt else b.iloc[0]
pg=prog.rstrip('ab')
key=lambda r:f"roman/public/{pg}/L2/r{r.visit}_{int(r.exp):04d}_wfi{int(r.det):02d}_{f}_cal.asdf"
subprocess.run(['python3','stamp.py',name,str(c.ra),str(c.dec),pg,f,key(a),key(b),str(a.zp),str(b.zp)])
