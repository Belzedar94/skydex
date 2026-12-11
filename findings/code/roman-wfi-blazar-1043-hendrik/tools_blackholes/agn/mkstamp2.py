"""mkstamp2.py prog g name filt e1 e2 (point-source tables)"""
import pandas as pd, numpy as np, sys, subprocess
prog,g,name,f,e1,e2=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
M=pd.read_parquet(f'psM_{prog}.parquet'); A=pd.read_parquet(f'psA_{prog}.parquet')
o=M[(M.g==g)&(M.f==f)]; ra,dec=o.ra.iloc[0],o.dec.iloc[0]
D=pd.read_parquet(f'det_{prog}_{f}.parquet',filters=[('obj','==',int(o.obj.iloc[0]))])
Ag=A[A.g==g]; D['ge']=[Ag.iloc[np.argmin(abs(Ag.t.values-t))]['ge'] for t in D.t]
a=D[D['ge']==e1]; b=D[D['ge']==e2]; com=set(a.pt)&set(b.pt)
if com: p=sorted(com)[0]; a=a[a.pt==p]; b=b[b.pt==p]
a=a.iloc[0]; b=b.iloc[0]; pg=prog.rstrip('ab')
key=lambda r:f"roman/public/{pg}/L2/r{r.visit}_{int(r.exp):04d}_wfi{int(r.det):02d}_{f}_cal.asdf"
subprocess.run(['python3','stamp.py',name,str(ra),str(dec),pg,f,key(a),key(b),str(a.zp),str(b.zp)])
