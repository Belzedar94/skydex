import json, sys
sys.argv=['x']
src=open('coverage.py').read().split("jobs=[")[0]
src=src.replace("R=json.load(open('pointings.json')); EX=json.load(open('exps.json'))","R=[];EX={}")
src=src.replace("C={'F'","C={'AGN':(294.79814,46.38084),'F'")
exec(src)
H=json.load(open('./work/agn/hdr_1043.json'))
H=[h for h in H if h['filt']=='f062' and sep(h['target_ra'],h['target_dec'],294.79814,46.38084)<0.8]
print(len(H),flush=True)
def one(h):
    ra,de=C['AGN']
    for d in range(1,19):
        res=inside(key('1043',h['visit'],h['exp'],d,'f062'),ra,de)
        if res:
            hh,x,y=res; return dict(cid='AGN',key=hh['key'],prog='1043',visit=h['visit'],exp=h['exp'],det=d,filt='f062',start=hh['start'],x=x,y=y,exptime=hh['exptime'])
    return None
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(12) as ex: out=[o for o in ex.map(one,H) if o]
json.dump(out,open('work/coverage.json','w'),indent=0)
import collections; print(len(out),sorted(collections.Counter(o['start'][:10] for o in out).items()))
