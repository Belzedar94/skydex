import json,subprocess,os,asdf,numpy as np,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
k=json.load(open('roman/index_all.json'))
ws=[x for x,_ in k if x.startswith('roman/public/1084/L2/') and x.endswith('_wcs.asdf')]
print(len(ws))
def one(key):
    fn='review/T1084/wcs/'+key.split('/')[-1]
    try:
        if not os.path.exists(fn):
            subprocess.run(['curl','-sf','--retry','4','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key],check=True)
        af=asdf.open(fn); w=af['roman']['wcs_l2']
        s=np.linspace(0,4087,9); E=20
        xs=np.r_[s,np.full(9,4087-E),s[::-1],np.full(9,E)]; ys=np.r_[np.full(9,E),s,np.full(9,4087-E),s[::-1]]
        xs=np.clip(xs,E,4087-E); ys=np.clip(ys,E,4087-E)
        ra,dec=w(xs,ys); af.close()
        return key.split('/')[-1],[list(map(float,ra)),list(map(float,dec))]
    except Exception as e: return key.split('/')[-1],repr(e)
from multiprocessing import Pool
if __name__=='__main__':
  with Pool(4,maxtasksperchild=100) as P: R=dict(P.imap_unordered(one,ws,chunksize=20))
  json.dump(R,open('review/T1084/footprints.json','w'))
  print(sum(isinstance(v,str) for v in R.values()),'errors'); print([v for v in R.values() if isinstance(v,str)][:3])
