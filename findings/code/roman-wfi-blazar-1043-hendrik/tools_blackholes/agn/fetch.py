"""fetch.py prog filt [maxrows-filter] -> cats_<prog>_<filt>.parquet (column subset, sig>5)"""
import pyarrow.parquet as pq, fsspec, gzip, re, sys, os, pandas as pd, numpy as np, time
from concurrent.futures import ThreadPoolExecutor
prog,filt=sys.argv[1],sys.argv[2]
keys=[l.strip() for l in gzip.open('./roman-scan/time/meta/catkeys.txt.gz','rt') if l.startswith(f'roman/public/{prog}/L4/r0') and l.strip().endswith(f'_{filt}_cat.parquet') and '_wfi' in l]
if len(sys.argv)>3 and sys.argv[3].startswith('@'): ks=set(open(sys.argv[3][1:]).read().split()); keys=[k for k in keys if k in ks]
elif len(sys.argv)>3: keys=[k for k in keys if re.search(sys.argv[3],k)]
BOX=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
COLS=['ra','dec','x_centroid','y_centroid','aper02_flux','aper04_flux','aper04_flux_err','aper08_flux','psf_flux','kron_flux','is_extended','fwhm','segment_area','warning_flags','image_flags','det_significance','sharpness']
fs=fsspec.filesystem('https', client_kwargs={'trust_env':True})
def one(k):
    for i in range(4):
        try:
            with fs.open('https://stpubdata.s3.amazonaws.com/'+k,'rb',block_size=2**20,cache_type='none') as f:
                T=pq.ParquetFile(f).read(columns=COLS).to_pandas()
            break
        except Exception as e:
            err=e; time.sleep(2)
    else:
        print('ERR',k,err,flush=True); return None
    T=T[T.det_significance>5]
    if BOX: T=T[(T.ra>BOX[0])&(T.ra<BOX[1])&(T.dec>BOX[2])&(T.dec<BOX[3])]
    for c in T.columns:
        if T[c].dtype==np.float64 and c not in ('ra','dec'): T[c]=T[c].astype(np.float32)
    m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_',k)
    T['visit']=m.group(1); T['exp']=np.int16(int(m.group(2))); T['det']=np.int8(int(m.group(3)))
    return T
with ThreadPoolExecutor(16) as ex: R=[r for r in ex.map(one,keys) if r is not None]
D=pd.concat(R,ignore_index=True); D['filt']=filt
D.to_parquet(f'cats_{prog}_{filt}.parquet') if len(sys.argv)<=5 else D.to_parquet(f'cats_{sys.argv[5]}_{filt}.parquet'); print(prog,filt,len(keys),len(D),flush=True)
