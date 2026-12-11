import gzip,re,sys,subprocess,json,os
from concurrent.futures import ThreadPoolExecutor
prog=sys.argv[1]
keys=[l.strip() for l in gzip.open('./roman-scan/time/meta/catkeys.txt.gz','rt') if l.startswith(f'roman/public/{prog}/L4/r0') and '_cat.parquet' in l]
ve={}
for k in keys:
    m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_(\w+?)_cat',k)
    ve.setdefault((m.group(1),m.group(2),m.group(4)),[]).append(m.group(3))
def one(it):
    (v,e,f),dets=it; det=sorted(dets)[0]
    key=f'roman/public/{prog}/L2/r{v}_{e}_wfi{det}_{f}_cal.asdf'
    b=subprocess.run(['curl','-s','-r','0-300000','https://stpubdata.s3.amazonaws.com/'+key],capture_output=True).stdout.decode('latin1')
    r={'visit':v,'exp':e,'filt':f}
    m=re.search(r'start_time: !time/time-\S+ (\S+)',b); r['start']=m.group(1) if m else None
    for k in ['ra_v1','dec_v1','pa_aperture','target_ra','target_dec']:
        m=re.search(k+r': ([-0-9.eE+]+)',b); r[k]=float(m.group(1)) if m else None
    return r
with ThreadPoolExecutor(16) as ex: R=list(ex.map(one,ve.items()))
json.dump(R,open(f'hdr_{prog}.json','w')); print(prog,len(R),sum(r['start'] is None for r in R))
