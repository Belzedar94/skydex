"""cut.py name ra dec filt:day[,day..] [filt:day ...] [nper]: cutouts + aperture photometry from cal files (range request), deletes cal right away"""
import sys,os,json,subprocess,numpy as np,asdf,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
exec(open('review/T1084/post.py').read().split("if __name__")[0])
name=sys.argv[1]; ra=float(sys.argv[2]); dec=float(sys.argv[3]); specs=[a for a in sys.argv[4:] if ':' in a]
nper=int(sys.argv[-1]) if ':' not in sys.argv[-1] else 4
D=f'review/T1084/cut_{name}'; os.makedirs(D,exist_ok=True)
jobs=[]
for s in specs:
    f,days=s.split(':')
    for dy in days.split(','):
        n,keys=ncover(f,int(dy),ra,dec)
        for k in sorted(keys)[:nper]: jobs.append(k.replace('_wcs.asdf','_cal.asdf'))
def phot(d,x,y,r=2.5,r1=5,r2=9):
    Y,X=np.mgrid[0:d.shape[0],0:d.shape[1]]; R=np.hypot(X-x,Y-y)
    bg=np.nanmedian(d[(R>r1)&(R<=r2)]); return float(np.nansum(d[R<=r]-bg)), float(np.nanstd(d[(R>r1)&(R<=r2)]))
def one(fnk):
    key=f'roman/public/1084/L2/'+fnk; fn=D+'/'+fnk
    try:
        if not os.path.exists(fn.replace('_cal.asdf','.npy')):
            subprocess.run(['curl','-sf','--retry','3','-r','0-90000000','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key],check=True)
            af=asdf.open(fn,lazy_load=True); r=af['roman']; w=r['meta']['wcs']
            d=np.asarray(r['data'],dtype=np.float32); q=np.asarray(r['dq'])
            x,y=[float(v) for v in w.invert(ra,dec)]; X,Y=int(round(x)),int(round(y)); h=40
            t=np.full((2*h+1,2*h+1),np.nan,np.float32); tq=np.zeros((2*h+1,2*h+1),np.uint32)
            y0,y1,x0,x1=max(0,Y-h),min(4088,Y+h+1),max(0,X-h),min(4088,X+h+1)
            t[y0-(Y-h):y1-(Y-h),x0-(X-h):x1-(X-h)]=d[y0:y1,x0:x1]; tq[y0-(Y-h):y1-(Y-h),x0-(X-h):x1-(X-h)]=q[y0:y1,x0:x1]
            meta=dict(start=str(r['meta']['exposure']['start_time']),filt=str(r['meta']['instrument']['optical_element']),x=x,y=y,
                      pa=float(r['meta']['wcsinfo'].get('roll_ref',np.nan)) if 'wcsinfo' in r['meta'] else None)
            af.close(); os.remove(fn)
            np.save(fn.replace('_cal.asdf','.npy'),t); np.save(fn.replace('_cal.asdf','_dq.npy'),tq); json.dump(meta,open(fn.replace('_cal.asdf','.json'),'w'))
        t=np.load(fn.replace('_cal.asdf','.npy')); tq=np.load(fn.replace('_cal.asdf','_dq.npy')); meta=json.load(open(fn.replace('_cal.asdf','.json')))
        h=40; fx,fy=meta['x']-round(meta['x'])+h, meta['y']-round(meta['y'])+h
        fl,sd=phot(t,fx,fy); return dict(key=fnk,**meta,flux=fl,bgsd=sd,dq=int(np.bitwise_or.reduce(tq[h-2:h+3,h-2:h+3].ravel())),peak=float(np.nanmax(t[h-2:h+3,h-2:h+3])))
    except Exception as e:
        if os.path.exists(fn): os.remove(fn)
        return dict(key=fnk,error=repr(e))
with ThreadPoolExecutor(4) as ex: res=list(ex.map(one,jobs))
json.dump(res,open(D+'/phot.json','w'),indent=0)
for r in sorted(res,key=lambda r:r.get('start','')):
    if 'error' in r: print(r['key'],r['error']); continue
    print(r['start'][:16],r['filt'],r['key'][:36],f"flux={r['flux']:8.3f} bgsd={r['bgsd']:.3f} dq={r['dq']} x={r['x']:.0f} y={r['y']:.0f}")
