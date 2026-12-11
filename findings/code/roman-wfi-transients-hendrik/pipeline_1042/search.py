# search.py prog filt : appearance/disappearance + variability search on exposure catalogs
import sys,json,time,numpy as np,pandas as pd
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
d=pd.read_parquet(f'{W}cat_{prog}_{filt}.parquet'); d['visit']=d.visit.astype(str)
V=pd.read_pickle('review/Tbig/visits.pkl'); V=V[(V.prog==prog)&(V.filt==filt)].copy()
V['par']=(V.pa.round().astype(int) if prog=='1043' else ((V.pa/5).round()*5).astype(int))
d=d.merge(V[['visit','mjd','par','epoch']],on='visit',how='inner')
RA0,DE0=float(np.median(d.ra)),float(np.median(d.dec))
cd=np.cos(np.radians(DE0))
d['X']=((d.ra-RA0+180)%360-180)*cd*3600; d['Y']=(d.dec-DE0)*3600
d['fid']=d.groupby(['visit','exp','det'],observed=True).ngroup()   # frame id
d['eid']=d.groupby(['visit','exp'],observed=True).ngroup()        # exposure id
print('rows',len(d),'frames',d.fid.nunique(),'exposures',d.eid.nunique(),'epochs',d.epoch.nunique(),flush=True)
# --- per-frame affine sky->pixel for coverage
F={}
for fid,g in d[d.det_significance>10].groupby('fid'):
    A=np.c_[g.X,g.Y,np.ones(len(g))]
    cx=np.linalg.lstsq(A,g.x_centroid,rcond=None)[0]; cy=np.linalg.lstsq(A,g.y_centroid,rcond=None)[0]
    r=g.iloc[0]; F[fid]=(cx,cy,int(r.eid),int(r.epoch),int(r.par),r.mjd,r.visit,int(r.det))
FR=pd.DataFrame([dict(fid=k,cx0=v[0][0],cx1=v[0][1],cx2=v[0][2],cy0=v[1][0],cy1=v[1][1],cy2=v[1][2],eid=v[2],ep=v[3],pa=v[4],mjd=v[5],visit=v[6],det=v[7]) for k,v in F.items()])
FR=FR.merge(d[['fid','exp']].drop_duplicates(),on='fid'); FR.to_parquet(f'{W}frames_{prog}_{filt}.parquet')
# --- epoch objects: sig>=8, wf==0, linked 0.15", >=3 exposures (or >=2 for prog with single-exp visits)
MINEXP=3
q=d[(d.det_significance>=8)&(d.warning_flags==0)&(d.kron_abmag<25.5)]
objs=[]
for ep,g in q.groupby('epoch'):
    P=g[['X','Y']].values; t=cKDTree(P); pr=t.query_pairs(0.15,output_type='ndarray')
    n=len(P); M=coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n))
    nc,lab=connected_components(M,directed=False)
    gg=pd.DataFrame(dict(lab=lab,X=P[:,0],Y=P[:,1],eid=g.eid.values,m=g.kron_abmag.values))
    a=gg.groupby('lab').agg(X=('X','mean'),Y=('Y','mean'),nx=('eid','nunique'),m=('m','median'))
    a=a[a.nx>=MINEXP]; a['ep']=ep; objs.append(a)
O=pd.concat(objs,ignore_index=True)
# merge across epochs within 0.3"
P=O[['X','Y']].values; t=cKDTree(P); pr=t.query_pairs(0.3,output_type='ndarray'); n=len(P)
nc,lab=connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n)),directed=False)
O['mid']=lab
M=O.groupby('mid').agg(X=('X','mean'),Y=('Y','mean'),m=('m','median'),neps=('ep','nunique')).reset_index(drop=True)
print('epoch objects',len(O),'master',len(M),flush=True)
# --- assign all detections (sig>=4) to nearest master within 0.5"
tm=cKDTree(M[['X','Y']].values)
dist,idx=tm.query(d[['X','Y']].values,distance_upper_bound=0.5)
d['mid']=np.where(np.isfinite(dist),idx,-1)
a=d[d.mid>=0]
U=V.groupby(['epoch','par']).mjd.mean().reset_index().sort_values('mjd').reset_index(drop=True)  # units
U['uid']=range(len(U)); nU=len(U); nM=len(M)
uid_of={(r.epoch,r.par):r.uid for r in U.itertuples()}
a['uid']=pd.Series(list(zip(a.epoch,a.par)),index=a.index).map(uid_of).astype(int)
ND=np.zeros((nM,nU),np.int16); g=a[['mid','uid','eid']].drop_duplicates(); np.add.at(ND,(g.mid.values,g.uid.values),1)
MG=np.full((nM,nU),np.nan,np.float32); SG=MG.copy(); WF=np.zeros((nM,nU),np.int32)
h=a.groupby(['mid','uid']).agg(mag=('kron_abmag','median'),sig=('det_significance','median'),wf=('warning_flags','max'))
mi=h.index.get_level_values(0).values; ui=h.index.get_level_values(1).values
MG[mi,ui]=h.mag.values; SG[mi,ui]=h.sig.values; WF[mi,ui]=h.wf.values
# coverage per unit (exposures whose detector covers position, margin 40 px)
COV=np.zeros((nM,nU),np.int16); DET=np.zeros((nM,nU),np.int8); PX=np.zeros((nM,nU),np.int16); PY=np.zeros((nM,nU),np.int16)
Xm=M.X.values; Ym=M.Y.values
for fid,(cx,cy,eid,ep,par,mjd,vis,det) in F.items():
    x=cx[0]*Xm+cx[1]*Ym+cx[2]; y=cy[0]*Xm+cy[1]*Ym+cy[2]
    ok=np.where((x>40)&(x<4048)&(y>40)&(y<4048))[0]; u=uid_of[(ep,par)]
    COV[ok,u]+=1; DET[ok,u]=det; PX[ok,u]=x[ok]; PY[ok,u]=y[ok]
ND=np.minimum(ND,COV) if False else ND
tt=U.mjd.values
P_=(ND>=MINEXP); Z=(ND==0)&(COV>=3); dt=np.abs(tt[:,None]-tt[None,:])>=5
cand=np.where(((P_.astype(np.int32)@dt.astype(np.int32))*Z).sum(1)>0)[0]
okm=(ND>=MINEXP)&(ND>=0.6*COV)
mgv=np.where(okm,MG,np.nan)
with np.errstate(all='ignore'):
    rng=np.nanmax(mgv,1)-np.nanmin(mgv,1)
vcand=np.where((okm.sum(1)>=3)&(rng>=1))[0]
print('coarse trans',len(cand),'var',len(vcand),flush=True)
allids=np.unique(np.r_[cand,vcand]); sc=set(cand); sv=set(vcand)
rows=[]
for m in allids:
    lc=[]
    for u in range(nU):
        if COV[m,u]==0: continue
        lc.append(dict(ep=int(U.epoch[u]),pa=int(U.par[u]),t=round(float(tt[u]),2),ncov=int(COV[m,u]),ndet=int(ND[m,u]),
            mag=None if np.isnan(MG[m,u]) else round(float(MG[m,u]),2),sig=None if np.isnan(SG[m,u]) else round(float(SG[m,u]),1),
            wf=int(WF[m,u]),det=int(DET[m,u]),x=int(PX[m,u]),y=int(PY[m,u])))
    rows.append(dict(mid=int(m),X=Xm[m],Y=Ym[m],m=M.m[m],trans=m in sc,var=m in sv,lc=lc))
R=pd.DataFrame(rows)
R['ra']=RA0+R.X/3600/cd; R['dec']=DE0+R.Y/3600
R.to_pickle(f'{W}cand_{prog}_{filt}.pkl')
np.savez_compressed(f'{W}mat_{prog}_{filt}.npz',ND=ND,COV=COV,MG=MG,X=Xm,Y=Ym,t=tt,pa=U.par.values)
eps=sorted(V.epoch.unique())
# bright-star list for later proximity checks + extended-source list for hosts
br=d[(d.kron_abmag<17)&(d.det_significance>50)].groupby('mid').agg(X=('X','mean'),Y=('Y','mean'),m=('kron_abmag','median'))
br=br[br.index>=0]; br.to_parquet(f'{W}bright_{prog}_{filt}.parquet')
ex=a.groupby('mid').agg(X=('X','mean'),Y=('Y','mean'),m=('kron_abmag','median'),ext=('is_extended','mean'),fwhm=('fwhm','median'),ell=('ellipticity','median'),n=('eid','nunique'))
ex.to_parquet(f'{W}master_{prog}_{filt}.parquet')
json.dump(dict(RA0=RA0,DE0=DE0,units=U.to_dict('records')),open(f'{W}meta_{prog}_{filt}.json','w'))
print('saved',len(R),flush=True)
