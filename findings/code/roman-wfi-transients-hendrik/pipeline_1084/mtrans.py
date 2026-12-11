# Multi-epoch transient search for 1084, per filter, epochs = observing days
import pandas as pd, numpy as np, glob, json, re, sys, gc
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components
import scipy.sparse as sp
filt=sys.argv[1]
T=pd.DataFrame(json.load(open('review/T1084/exptimes.json')))
T['t']=pd.to_datetime(T.start)
T['t']=T.groupby(['visit','filt']).t.transform(lambda s:s.fillna(s.median()))
T['mjd']=(T.t-pd.Timestamp('2026-01-01')).dt.total_seconds()/86400
tmap={(r.visit,int(r.exp)):r.mjd for r in T[T.filt==filt].itertuples()}
COLS=['ra','dec','x_centroid','y_centroid','det_significance','kron_abmag','warning_flags','is_extended','fwhm','sharpness','ellipticity','visit','exp','det']
fs=sorted(glob.glob(f'roman/cats/1084/*_{filt}_cat.small.parquet'))
L=[]
for f in fs:
    d=pd.read_parquet(f,columns=COLS)
    for c in ['ra','dec']: d[c]=d[c].astype(np.float64)
    for c in ['x_centroid','y_centroid','det_significance','kron_abmag','fwhm','sharpness','ellipticity']: d[c]=d[c].astype(np.float32)
    v,e=d.visit.iloc[0],int(d.exp.iloc[0])
    d['mjd']=tmap.get((v,e),np.nan); d['expid']=np.int64(int(v[4:])*100+e)
    d=d.drop(columns=['visit','exp']); d['det']=d.det.astype(np.int8)
    L.append(d)
d=pd.concat(L,ignore_index=True); del L; gc.collect()
print(filt,len(fs),'cats',len(d),'rows; no time:',d.mjd.isna().sum(),flush=True)
d=d[np.isfinite(d.ra)&np.isfinite(d.dec)&d.mjd.notna()].reset_index(drop=True)
d['day']=np.floor(d.mjd).astype(int)
ra0,dec0=d.ra.median(),d.dec.median()
d['X']=(d.ra-ra0)*np.cos(np.radians(dec0))*3600; d['Y']=(d.dec-dec0)*3600
days=sorted(d.day.unique()); print('days',days,flush=True)
D={dy:d[d.day==dy].reset_index(drop=True) for dy in days}; del d; gc.collect()
trees={dy:cKDTree(D[dy][['X','Y']].values) for dy in days}
res=[];var=[]
for A in days:
    a=D[A]
    s=a[(a.det_significance>12)&(a.kron_abmag<25.5)&(a.warning_flags==0)]
    if len(s)==0: continue
    t=cKDTree(s[['X','Y']].values); pr=t.query_pairs(0.15,output_type='ndarray')
    n=len(s); M=sp.coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n)); _,lab=connected_components(M,directed=False)
    s=s.assign(g=lab,pk=s.det.astype(np.int64)*10**8+(s.x_centroid//25).astype(np.int64)*10**4+(s.y_centroid//25).astype(np.int64))
    O=s.groupby('g').agg(X=('X','median'),Y=('Y','median'),ra=('ra','median'),dec=('dec','median'),nexp=('expid','nunique'),mag=('kron_abmag','median'),
        sig=('det_significance','median'),ext=('is_extended','mean'),fwhm=('fwhm','median'),sharp=('sharpness','median'),ell=('ellipticity','median'),
        ndet=('det','nunique'),xc=('x_centroid','median'),yc=('y_centroid','median'),xsd=('x_centroid','std'),npt=('pk','nunique'),t0=('mjd','min'),t1=('mjd','max'))
    O=O[(O.nexp>=3)&(O.ell<0.6)&(O.npt>=2)]
    P=O[['X','Y']].values
    for B in days:
        if abs(B-A)<5: continue
        b=D[B]; tB=trees[B]
        nB=np.array([len(x) for x in tB.query_ball_point(P,0.5)])
        # variability: matches within 0.3"
        mt=tB.query_ball_point(P,0.3)
        bm=b.kron_abmag.values; be=b.expid.values
        for i in np.where(nB>0)[0]:
            j=np.array(mt[i],dtype=int)
            if len(j)==0 or len(np.unique(be[j]))<3: continue
            mB=np.nanmedian(bm[j])
            if abs(mB-O.mag.values[i])>=1.0:
                var.append(dict(O.iloc[i].to_dict(),dayA=A,dayB=B,magB=mB,nexpB=len(np.unique(be[j]))))
        nB=np.array([len(x) for x in tB.query_ball_point(P,1.0)])
        sel=np.where(nB==0)[0]
        # reject if a B source of similar brightness sits within 2.5" (centroid/deblend shift)
        if len(sel):
            near=tB.query_ball_point(P[sel],2.5); keep=[]
            for i,j in zip(sel,near):
                j=np.array(j,dtype=int)
                if len(j) and np.any(np.abs(bm[j]-O.mag.values[i])<0.75): continue
                keep.append(i)
            sel=np.array(keep,dtype=int)
        if len(sel)==0: continue
        # flux conservation within 2.5": total flux in A must exceed B by >=50% of the source flux
        tA=trees[A]; am=a.kron_abmag.values; ae=a.expid.values; keep=[]
        def tot(tr,mm,ee,p):
            j=np.array(tr.query_ball_point(p,2.5),dtype=int)
            if len(j)==0: return 0.0
            f=np.nan_to_num(10**(-0.4*(mm[j]-25)))
            return float(np.median(pd.Series(f).groupby(ee[j]).sum().values))
        for i in sel:
            fs=10**(-0.4*(O.mag.values[i]-25)); fa=tot(tA,am,ae,P[i]); fb=tot(tB,bm,be,P[i])
            if fa-fb>0.5*fs: keep.append(i)
        sel=np.array(keep,dtype=int)
        if len(sel)==0: continue
        Bx=b.X.values;By=b.Y.values
        for i,ix in zip(sel,tB.query_ball_point(P[sel],8.0)):
            ix=np.array(ix,dtype=int); ok=0
            if len(ix):
                x,y=P[i]; q=(Bx[ix]>x).astype(int)*2+(By[ix]>y).astype(int)
                for e in np.unique(be[ix]):
                    if len(np.unique(q[be[ix]==e]))==4: ok+=1
            if ok>=3:
                res.append(dict(O.iloc[i].to_dict(),dayA=A,dayB=B,covB=ok))
    print(filt,'day',A,'objs',len(O),'cands so far',len(res),'var',len(var),flush=True)
pd.DataFrame(res).assign(filt=filt).to_parquet(f'review/T1084/trans_{filt}.parquet')
pd.DataFrame(var).assign(filt=filt).to_parquet(f'review/T1084/var_{filt}.parquet')
print('DONE',filt,len(res),len(var))
