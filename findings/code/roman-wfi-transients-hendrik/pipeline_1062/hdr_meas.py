"""pt_meas.py name ra dec ra_core dec_core keysfile outjson : download each key, cutout + photometry"""
import sys,json,os,subprocess,numpy as np,asdf,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
name,ra,dec,rac,decc,kf,out=sys.argv[1],*map(float,sys.argv[2:6]),sys.argv[6],sys.argv[7]
keys=open(kf).read().split()
D='review/pt2/tmp_'+name; os.makedirs(D,exist_ok=True)
def phot(d,x,y,r=2.0,r1=4,r2=7):
    X0,Y0=int(x)-10,int(y)-10
    if X0<0 or Y0<0 or X0+21>d.shape[1] or Y0+21>d.shape[0]: return float('nan'),float('nan')
    s=d[Y0:Y0+21,X0:X0+21]; Y,X=np.mgrid[Y0:Y0+21,X0:X0+21]; R=np.hypot(X-x,Y-y)
    ap=R<=r; an=(R>r1)&(R<=r2)
    bg=np.nanmedian(s[an]); return float(np.nansum(s[ap]-bg)), float(bg)
def one(k):
    fn=D+'/'+k.split('/')[-1]
    for i in range(4):
        if subprocess.run(['curl','-sf','--retry','3','-r','0-90000000','-o',fn,'https://stpubdata.s3.amazonaws.com/'+k]).returncode==0: break
    try:
        af=asdf.open(fn,lazy_load=True); r=af['roman']; w=r['meta']['wcs']
        d=np.asarray(r['data'],dtype=np.float32); q=np.asarray(r['dq'])
        x,y=[float(v) for v in w.invert(ra,dec)]; xc,yc=[float(v) for v in w.invert(rac,decc)]
        X,Y=int(round(x)),int(round(y)); h=30
        if not (h<=X<4088-h and h<=Y<4088-h): af.close(); os.remove(fn); return None
        t=d[Y-h:Y+h+1,X-h:X+h+1].copy(); tq=q[Y-h:Y+h+1,X-h:X+h+1].copy()
        # local peak near expected pos (within 3px) -> centroid
        s=d[Y-3:Y+4,X-3:X+4]; iy,ix=np.unravel_index(np.nanargmax(s),s.shape); px,py=X-3+ix,Y-3+iy
        ss=d[py-1:py+2,px-1:px+2]-np.nanmedian(d[Y-8:Y+9,X-8:X+9]); ss=np.clip(ss,0,None)
        cx=px+(ss.sum(0)@np.arange(-1,2))/max(ss.sum(),1e-6); cy=py+(ss.sum(1)@np.arange(-1,2))/max(ss.sum(),1e-6)
        cra,cdec=[float(v) for v in w(cx,cy)]
        fp,bp=phot(d,x,y); fc,bc=phot(d,xc,yc)
        meta=r['meta']; res=dict(key=k,start=str(meta['exposure']['start_time']),filt=str(meta['instrument']['optical_element']),
            exptime=float(meta['exposure'].get('exposure_time',0) or 0),x=x,y=y,xc=xc,yc=yc,flux_pt=fp,flux_core=fc,
            peak_pt=float(d[py,px]),dq_pt=int(np.bitwise_or.reduce(q[Y-2:Y+3,X-2:X+3].ravel())),cen_ra=cra,cen_dec=cdec,
            dpix=float(np.hypot(cx-x,cy-y)))
        np.save(fn.replace('_cal.asdf','.npy'),t); np.save(fn.replace('_cal.asdf','_dq.npy'),tq)
        af.close(); os.remove(fn); return res
    except Exception as e:
        if os.path.exists(fn): os.remove(fn)
        return dict(key=k,error=repr(e))
with ThreadPoolExecutor(5) as ex: res=[r for r in ex.map(one,keys) if r]
json.dump(res,open(out,'w'),indent=1); print(len(res))
