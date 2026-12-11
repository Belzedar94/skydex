import json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
prog=sys.argv[1]
k=json.load(open('roman/index_all.json'))
cal=[x for x,_ in k if x.startswith(f'roman/public/{prog}/L2/') and x.endswith('_cal.asdf')]
uniq={}
for c in cal:
    m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_(\w+?)_cal',c)
    uniq.setdefault((m.group(1),m.group(2)),c)
def head(item):
    (v,e),key=item
    req=urllib.request.Request("https://stpubdata.s3.amazonaws.com/"+key,headers={'Range':'bytes=0-60000'})
    for i in range(5):
        try: t=urllib.request.urlopen(req,timeout=60).read().decode('latin1'); break
        except Exception: t=''
    g=lambda pat: (re.search(pat,t) or [None,None])[1]
    return dict(visit=v,exp=int(e),start=g(r"start_time: !time/time-1.\d.0 (\S+)"),exptime=g(r"exposure_time: ([\d.]+)"),
                ra=g(r"ra_ref: ([\-\d.]+)"),dec=g(r"dec_ref: ([\-\d.]+)"),pa=g(r"pa_aperture: ([\-\d.]+)"))
with ThreadPoolExecutor(16) as ex: res=list(ex.map(head,uniq.items()))
json.dump(res,open(f'roman/exptimes_{prog}.json','w'),indent=0)
res.sort(key=lambda r:r['start'] or '')
for r in res[:6]+res[-3:]: print(r)
print(len(res))
