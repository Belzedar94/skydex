# evalc.py prog filt : strict scoring of candidates from cand_<prog>_<filt>.pkl
import sys,json,numpy as np,pandas as pd
from scipy.spatial import cKDTree
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
MINP=int(sys.argv[3]) if len(sys.argv)>3 else 2   # min detections for P unit
R=pd.read_pickle(f'{W}cand_{prog}_{filt}.pkl')
B=pd.read_parquet(f'{W}bright_{prog}_{filt}.parquet'); tb=cKDTree(B[['X','Y']].values)
def near_bright(X,Y):
    out=[]
    for lim,rr in ((12,30),(14,15),(16,8),(17,4)):
        b=B[B.m<lim]; 
        if len(b)==0: continue
        dd=np.hypot(b.X-X,b.Y-Y); j=dd.idxmin()
        if dd[j]<rr: out.append((round(float(dd[j]),1),round(float(b.m[j]),1)))
    return out
T=[];VV=[]
for r in R.itertuples():
    lc=sorted(r.lc,key=lambda u:u['t'])
    st=[]
    for u in lc:
        if u['ncov']>=MINP and u['ndet']>=max(MINP,0.6*u['ncov']): s='P'
        elif u['ndet']==0 and u['ncov']>=2: s='A'
        else: s='?'
        st.append(s)
    pat=''.join(st)
    if r.trans:
        Pt=[u['t'] for u,s in zip(lc,st) if s=='P']; At=[u['t'] for u,s in zip(lc,st) if s=='A']
        if not Pt or not At: continue
        if max(min(abs(a-p) for p in Pt) for a in At)<5: continue
        npd=len(set(int(t) for t in Pt))
        core=pat.replace('?','')
        blocks=sum(1 for i,c in enumerate(core) if c=='P' and (i==0 or core[i-1]!='P'))
        Ppos={(u['det'],u['x']//30,u['y']//30) for u,s in zip(lc,st) if s=='P'}
        Ppa={u['pa'] for u,s in zip(lc,st) if s=='P'}; Apa={u['pa'] for u,s in zip(lc,st) if s=='A'}
        wf=[u['wf'] for u,s in zip(lc,st) if s=='P']
        mags=[u['mag'] for u,s in zip(lc,st) if s=='P']
        T.append(dict(mid=r.mid,ra=r.ra,dec=r.dec,m=round(float(np.nanmedian(mags)),2),pat=pat,nPday=npd,blocks=blocks,nPpos=len(Ppos),
                      Ppa=sorted(Ppa),samePA_A=bool(Ppa&Apa),wf_bad=sum(w!=0 for w in wf),bright=near_bright(r.X,r.Y),lc=lc))
    if r.var:
        u2=[u for u in lc if u['ndet']>=3 and u['mag'] is not None and u['ndet']>=0.6*u['ncov']]
        if len(u2)<3: continue
        m=np.array([u['mag'] for u in u2]); pa=np.array([u['pa'] for u in u2])
        # largest change within same PA
        best=0
        for p in set(pa):
            mm=m[pa==p]
            if len(mm)>=2: best=max(best,mm.max()-mm.min())
        VV.append(dict(mid=r.mid,ra=r.ra,dec=r.dec,mmin=float(m.min()),mmax=float(m.max()),dm_samePA=round(float(best),2),
                       bright=near_bright(r.X,r.Y),seq=' '.join(f"{u['pa']}:{u['mag']:.1f}" for u in u2),lc=lc))
T=pd.DataFrame(T); VV=pd.DataFrame(VV)
print('trans after pattern:',len(T))
if len(T):
    s1=T[T.nPday>=2]; print(' >=2 P days',len(s1))
    s2=s1[s1.blocks==1]; print(' one contiguous P block',len(s2))
    s3=s2[s2.wf_bad==0]; print(' no warning flags in P',len(s3))
    s4=s3[s3.bright.map(len)==0]; print(' not near bright star',len(s4))
    s5=s4[(s4.nPpos>=2)|(s4.samePA_A)]; print(' >=2 pixel positions or same-PA absence',len(s5))
    s5.to_pickle(f'{W}strict_{prog}_{filt}.pkl'); T.to_pickle(f'{W}trans_{prog}_{filt}.pkl')
    pd.set_option('display.width',250); pd.set_option('display.max_colwidth',60)
    print(s5[['mid','ra','dec','m','pat','nPday','nPpos','Ppa','samePA_A']].to_string())
print('var:',len(VV))
if len(VV):
    v1=VV[(VV.dm_samePA>=1)&(VV.bright.map(len)==0)]; print(' dm>=1 same PA, not near bright',len(v1))
    v1.to_pickle(f'{W}vstrict_{prog}_{filt}.pkl')
    print(v1[['mid','ra','dec','mmin','mmax','dm_samePA','seq']].head(60).to_string())
