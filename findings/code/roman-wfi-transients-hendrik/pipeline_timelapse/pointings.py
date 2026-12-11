import os,json,gzip,collections,rio,numpy as np
from concurrent.futures import ThreadPoolExecutor
M=os.environ.get('META','meta')+'/'
V=json.load(gzip.open(M+'visit_hdr.json.gz')); known=set(v['prog'] for v in V)
exps=collections.defaultdict(set)   # visit -> set((exp,filt))
for l in gzip.open(M+'catkeys.txt.gz','rt'):
    fn=l.strip().split('/')[-1]; p=fn.split('_')
    exps[p[0][1:]].add((p[1],p[3]))
json.dump({k:sorted(v) for k,v in exps.items()},open('exps.json','w'))
rows=[dict(prog=v['prog'],visit=v['visit'],filt=v['filt'],start=v['start'],tra=float(v['tra']),tdec=float(v['tdec'])) for v in V]
todo=[]
for vis,s in exps.items():
    prog=str(int(vis[1:5]))
    if prog in known: continue
    e,f=sorted(s)[0]
    todo.append((prog,vis,f,f'roman/public/{prog}/L2/r{vis}_{e}_wfi01_{f}_cal.asdf'))
print(len(todo))
def one(t):
    try:
        h=rio.header(t[3])
        if h is None: return None
        return dict(prog=t[0],visit=t[1],filt=t[2],start=h['start'],tra=float(h['pointing']['target_ra']),tdec=float(h['pointing']['target_dec']))
    except Exception as ex: print('ERR',t,ex); return None
with ThreadPoolExecutor(12) as ex:
    for r in ex.map(one,todo):
        if r: rows.append(r)
json.dump(rows,open('pointings.json','w'))
print(len(rows))
