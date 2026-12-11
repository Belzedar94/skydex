import json,collections,rio,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import re
R=json.load(open('pointings.json')); EX=json.load(open('exps.json'))
C={'F':(268.43777,64.89494),'G':(267.90123,64.85345),'D':(263.03982,73.05540),'E':(263.74868,72.99875),'C':(140.68692,27.09360),'A':(58.33089,-49.66409),'B':(58.92129,-49.44007)}
def sep(a,d,ra,de):
  a,d,ra,de=map(np.radians,(a,d,ra,de)); return np.degrees(np.arccos(np.clip(np.sin(d)*np.sin(de)+np.cos(d)*np.cos(de)*np.cos(a-ra),-1,1)))
M=10
def sreg(key):
    fn=rio.tree_file(key)
    if fn is None: return None
    t=open(fn,'rb').read().decode('latin1')
    m=re.search(r's_region: POLYGON ICRS\s+([-\d.\s]+?)(,|\n\s*[a-z_]+:)',t)
    v=[float(x) for x in m.group(1).split()]
    return np.array(v).reshape(-1,2)
def inpoly(P,ra,de):
    x=(P[:,0]-ra+180)%360-180; x*=np.cos(np.radians(de)); y=P[:,1]-de
    c=False; n=len(x)
    for i in range(n):
        j=i-1
        if (y[i]>0)!=(y[j]>0) and 0 < x[i]+(0-y[i])*(x[j]-x[i])/(y[j]-y[i]): c=not c
    return c
def inside(key,ra,de):
    P=sreg(key)
    if P is None: return None
    if not inpoly(P,ra,de): return False
    h=rio.header(key)
    if h is None: return None
    x,y=[float(v) for v in h['wcs'].invert(ra,de)]
    ok=np.isfinite(x) and M<=x<4088-M and M<=y<4088-M
    return (h,x,y) if ok else False
def key(prog,vis,e,det,f): return f'roman/public/{prog}/L2/r{vis}_{e}_wfi{det:02d}_{f}_cal.asdf'
def do_visit(args):
    cid,r=args; ra,de=C[cid]; prog,vis,f=r['prog'],r['visit'],r['filt']
    es=sorted(set(e for e,ff in EX.get(vis,[]) if ff==f))
    if not es:  # probe
        es=[]; 
        for i in range(1,20):
            e=f'{i:04d}'
            if rio.tree_file(key(prog,vis,e,1,f)) is None: break
            es.append(e)
    out=[]; det=None
    for e in es:
        order=([det] if det else [])+[d for d in range(1,19) if d!=det]
        for d in order:
            res=inside(key(prog,vis,e,d,f),ra,de)
            if res:
                h,x,y=res; det=d
                out.append(dict(cid=cid,key=h['key'],prog=prog,visit=vis,exp=e,det=d,filt=f,start=h['start'],x=x,y=y,exptime=h['exptime']))
                break
            if det and d==det and res is None: pass
    return out
jobs=[(c,r) for c,(ra,de) in C.items() for r in R if r['filt'] not in('prism','grism') and sep(r['tra'],r['tdec'],ra,de)<0.7]
print(len(jobs),flush=True)
allr=[]
with ProcessPoolExecutor(12) as ex:
    for o in ex.map(do_visit,jobs,chunksize=4): allr+=o
json.dump(allr,open('coverage.json','w'),indent=0)
for c in C:
    S=[r for r in allr if r['cid']==c]
    print(c,sorted(collections.Counter((r['filt'],r['start'][5:10]) for r in S).items()))
