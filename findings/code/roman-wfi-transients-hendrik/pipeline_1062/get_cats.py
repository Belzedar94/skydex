import json, sys, os, subprocess, re, time
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
prog=sys.argv[1]; OUT=f'roman/cats/{prog}'; os.makedirs(OUT,exist_ok=True)
import gzip; k=[(l.strip(),0) for l in gzip.open(os.path.join(os.path.dirname(__file__),'../meta/catkeys.txt.gz'),'rt')]
cats=[x for x,_ in k if x.startswith(f'roman/public/{prog}/L4/r0') and x.endswith('_cat.parquet') and '_wfi' in x]
COLS=['label','ra','dec','x_centroid','y_centroid','segment_area','semimajor','semiminor','fwhm','ellipticity','orientation_pix','det_significance','sharpness','roundness1','is_extended','aper02_flux','psf_flux','psf_flux_err','kron_flux','kron_abmag','kron_abmag_err','warning_flags','image_flags','psf_flags','psf_gof']
def one(key):
    fn=OUT+'/'+key.split('/')[-1]
    if os.path.exists(fn.replace('.parquet','.small.parquet')): return
    for i in range(5):
        if subprocess.run(['curl','-sf','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key]).returncode==0: break
        time.sleep(3)
    try:
        d=pd.read_parquet(fn,columns=COLS)
        m=re.search(r'/r(\d{19})_(\d{4})_wfi(\d\d)_(\w+?)_cat',key)
        d['visit']=m.group(1); d['exp']=int(m.group(2)); d['det']=int(m.group(3)); d['filt']=m.group(4)
        d.to_parquet(fn.replace('.parquet','.small.parquet'))
    except Exception as e: print('ERR',key,e,flush=True)
    os.remove(fn)
with ThreadPoolExecutor(int(os.environ.get("NTHR","12"))) as ex: list(ex.map(one,cats))
print('DONE',prog,len(cats),flush=True)
