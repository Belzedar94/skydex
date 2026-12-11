import json,re,subprocess,os,collections
from concurrent.futures import ThreadPoolExecutor
k=json.load(open('roman/index_all.json'))
cal=[x for x,_ in k if x.startswith('roman/public/1084/L2/') and x.endswith('_cal.asdf')]
by=collections.defaultdict(list)
for x in cal:
    m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_(\w+?)_cal',x); by[(m.group(1),m.group(2),m.group(4))].append(x)
print(len(cal),len(by))
def one(item):
    (v,e,f),keys=item; key=sorted(keys)[0]
    out=subprocess.run(['curl','-sf','-r','0-400000','https://stpubdata.s3.amazonaws.com/'+key],capture_output=True).stdout
    t=out.decode('latin1')
    m=re.search(r'\n      start_time: !time/time-[0-9.]+ ([0-9T:.\-]+)',t)
    return dict(visit=v,exp=e,filt=f,key=key,start=m.group(1) if m else None)
with ThreadPoolExecutor(24) as ex: R=list(ex.map(one,sorted(by.items())))
json.dump(R,open('review/T1084/exptimes.json','w'),indent=0)
print(sum(r['start'] is None for r in R),'missing')
