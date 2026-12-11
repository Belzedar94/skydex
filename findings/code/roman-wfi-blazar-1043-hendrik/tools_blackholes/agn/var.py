"""var.py prog filt  -> obj_<prog>_<filt>.parquet (per-object stats) + det_<prog>_<filt>.parquet (detections with obj id, epoch, zp)"""
import pandas as pd, numpy as np, json, sys
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
prog,filt=sys.argv[1],sys.argv[2]
D=pd.read_parquet(f'cats_{prog}_{filt}.parquet')
H=pd.DataFrame(json.load(open(f'hdr_{prog}.json'))); H=H[H.filt==filt].dropna(subset=['start','pa_aperture','ra_v1'])
H['exp']=H.exp.astype(int).astype(np.int16); H['t']=(pd.to_datetime(H.start)-pd.Timestamp('1858-11-17')).dt.total_seconds()/86400  # MJD
H['pt']=(H.ra_v1.round(2).astype(str)+'_'+H.dec_v1.round(2).astype(str)+'_'+H.pa_aperture.round(0).astype(int).astype(str))
D=D.merge(H[['visit','exp','t','pa_aperture','pt']],on=['visit','exp'],how='left')
print('dets',len(D),'no time',D.t.isna().sum())
D=D[D.t.notna()&(D.warning_flags==0)&np.isfinite(D.aper04_flux)&(D.aper04_flux>0)].reset_index(drop=True)
# epochs: gap >1d
ts=np.sort(D.t.unique()); br=np.r_[0,np.cumsum(np.diff(ts)>1.0)]; emap=dict(zip(ts,br)); D['ep']=D.t.map(emap).astype(np.int16)
ra0,dec0=D.ra.median(),D.dec.median()
X=np.c_[(D.ra-ra0)*np.cos(np.radians(dec0))*3600,(D.dec-dec0)*3600]
D['cat']=D.visit+'_'+D.exp.astype(str)+'_'+D.det.astype(str)
def comps(X,r):
    if len(X)>4_000_000: return comps2(X,r)
    return comps1(X,r)
def comps2(X,r):
    # greedy incremental reference matching, catalog by catalog (memory-light)
    cats=D.cat.values; order=np.argsort(cats,kind='stable'); cu,start=np.unique(cats[order],return_index=True)
    bounds=list(start)+[len(order)]
    lab=np.full(len(X),-1,np.int64); refs=np.empty((0,2)); T=None; pend=[]; npend=0
    for k in range(len(cu)):
        idx=order[bounds[k]:bounds[k+1]]; P=X[idx]
        l=np.full(len(idx),-1,np.int64)
        if T is not None:
            d,i=T.query(P,distance_upper_bound=r); m=np.isfinite(d); l[m]=i[m]
        if npend:
            PP=np.vstack(pend); Tp=cKDTree(PP); um=l<0
            if um.any():
                d,i=Tp.query(P[um],distance_upper_bound=r); m=np.isfinite(d); w=np.where(um)[0]; l[w[m]]=len(refs)+i[m]
        um=l<0
        l[um]=len(refs)+npend+np.arange(um.sum()); pend.append(P[um]); npend+=um.sum()
        lab[idx]=l
        if npend>200000 or k==len(cu)-1:
            refs=np.vstack([refs]+pend); pend=[]; npend=0; T=cKDTree(refs)
    return len(refs),lab
def comps1(X,r):
    T=cKDTree(X); P=T.query_pairs(r,output_type='ndarray'); n=len(X)
    G=coo_matrix((np.ones(len(P),bool),(P[:,0],P[:,1])),shape=(n,n)); return connected_components(G,directed=False)
for it in range(2):
    nc,lab=comps(X,0.12)
    D['obj']=lab; D['x']=X[:,0]; D['y']=X[:,1]
    sz=D.groupby('obj').x.transform('size')
    dx=D.x-D.groupby('obj').x.transform('median'); dy=D.y-D.groupby('obj').y.transform('median')
    good=(sz>=5)&(D.det_significance>20)&(np.hypot(dx,dy)<0.1)
    off=pd.DataFrame({'dx':dx[good],'dy':dy[good],'cat':D.cat[good]}).groupby('cat').median()
    print('astrom offsets (arcsec) pct',np.percentile(np.hypot(off.dx,off.dy),[50,90,99]).round(3))
    X=X-np.c_[D.cat.map(off.dx).fillna(0),D.cat.map(off.dy).fillna(0)]
nc,lab=comps(X,0.12); D['obj']=lab; D['x']=X[:,0]; D['y']=X[:,1]
D['dist']=np.hypot(D.x-D.groupby('obj').x.transform('median'),D.y-D.groupby('obj').y.transform('median'))
# objects with >1 detection from same catalog = blended chain -> flag
D['dup']=D.groupby(['obj','cat']).x.transform('size')>1
D=D[(D.dist<0.1)&(~D.dup)].reset_index(drop=True)
print('objects',nc)
# ZP per catalog from bright, well measured, multiply detected objects
cnt=D.groupby('obj')['ra'].transform('size'); D['ncat']=cnt
snr=D.aper04_flux/D.aper04_flux_err
for it in range(2):
    zp=D.get('zp',pd.Series(1.0,index=D.index))
    D['fn']=D.aper04_flux/zp
    med=D.groupby('obj').fn.transform('median')
    r=D.aper04_flux/med
    sel=(cnt>=4)&(snr>30)&(D.image_flags==0)
    zc=r[sel].groupby(D.cat[sel]).median()
    D['zp']=D.cat.map(zc).fillna(1.0)
D['fn']=D.aper04_flux/D.zp; D['fne']=D.aper04_flux_err/D.zp
D.to_parquet(f'det_{prog}_{filt}.parquet')
print('zp spread',np.percentile(zc,[1,50,99]))
