# dl.py prog filt : download exposure catalogs (L4 *_wfiNN_<filt>_cat.parquet), lean columns -> review/T2/cat_<prog>_<filt>.parquet
import json,sys,os,subprocess,re,time,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
prog,filt=sys.argv[1],sys.argv[2]; EXCL={'0104302013001001001'}
D=f'review/T2/tmp_{prog}_{filt}'; os.makedirs(D,exist_ok=True)
C=[x for x,s in json.load(open('roman/index_all.json')) if x.startswith(f'roman/public/{prog}/L4/r0') and x.endswith(f'_{filt}_cat.parquet') and not any(v in x for v in EXCL) and re.search(r'/r\d{19}_\d{4}_wfi\d\d_',x)]
COLS=['ra','dec','x_centroid','y_centroid','det_significance','kron_abmag','kron_abmag_err','warning_flags','image_flags','is_extended','fwhm','sharpness','ellipticity']
def one(key):
    fn=D+'/'+key.split('/')[-1]
    for i in range(5):
        if subprocess.run(['curl','-sf','--retry','3','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key]).returncode==0: break
        time.sleep(3)
    try: d=pd.read_parquet(fn,columns=COLS)
    except Exception as e: print('ERR',key,e,flush=True); d=None
    if os.path.exists(fn): os.remove(fn)
    if d is None: return None
    d=d[d.det_significance>=4].copy()
    m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_',key)
    for c in COLS[2:]:
        if d[c].dtype==np.float64: d[c]=d[c].astype(np.float32)
    d['warning_flags']=d.warning_flags.astype(np.int32); d['image_flags']=d.image_flags.astype(np.int32)
    d['visit']=m.group(1); d['exp']=np.int16(int(m.group(2))); d['det']=np.int8(int(m.group(3)))
    return d
with ThreadPoolExecutor(16) as ex: L=[d for d in ex.map(one,C) if d is not None]
d=pd.concat(L,ignore_index=True); d['visit']=d.visit.astype('category')
d.to_parquet(f'review/T2/cat_{prog}_{filt}.parquet'); os.rmdir(D)
print('DONE',prog,filt,len(C),'files',len(L),'ok',len(d),'rows',flush=True)
