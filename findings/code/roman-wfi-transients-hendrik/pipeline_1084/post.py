import pandas as pd,numpy as np,json,re,sys
from matplotlib.path import Path
F=json.load(open('review/T1084/footprints.json'))
T=pd.DataFrame(json.load(open('review/T1084/exptimes.json'))); T['t']=pd.to_datetime(T.start)
T['t']=T.groupby(['visit','filt']).t.transform(lambda s:s.fillna(s.median()))
T['day']=np.floor((T.t-pd.Timestamp('2026-01-01')).dt.total_seconds()/86400).astype(int)
dmap={(r.visit,r.exp,r.filt):r.day for r in T.itertuples()}
fp=[]
for fn,v in F.items():
    if isinstance(v,str): continue
    m=re.match(r'r(\d{19})_(\d{4})_wfi(\d\d)_(\w+?)_wcs',fn)
    ra,dec=np.array(v[0]),np.array(v[1])
    fp.append(dict(fn=fn,visit=m.group(1),exp=m.group(2),det=int(m.group(3)),filt=m.group(4),day=dmap[(m.group(1),m.group(2),m.group(4))],
                   ra=ra,dec=dec,rac=ra.mean(),decc=dec.mean()))
FP=pd.DataFrame(fp)
def ncover(filt,day,ra,dec):
    g=FP[(FP.filt==filt)&(FP.day==day)]
    g=g[(np.abs(g.decc-dec)<0.15)&(np.abs((g.rac-ra)*np.cos(np.radians(dec)))<0.15)]
    n=0;keys=[]
    for r in g.itertuples():
        c=np.cos(np.radians(dec))
        P=Path(np.c_[(r.ra-ra)*c,r.dec-dec])
        if P.contains_point((0,0)): n+=1; keys.append(r.fn)
    return n,keys
if __name__=='__main__':
    filt=sys.argv[1]
    R=pd.read_parquet(f'review/T1084/trans_{filt}.parquet')
    # basic cuts: away from A detector edges, sane shapes
    R=R[(R.xc>30)&(R.xc<4058)&(R.yc>30)&(R.yc<4058)&(R.mag>16.5)]
    out=[]
    for r in R.itertuples():
        n,_=ncover(filt,r.dayB,r.ra,r.dec)
        out.append(n)
    R['ncovB']=out
    R.to_parquet(f'review/T1084/trans_{filt}_cov.parquet')
    print(filt,len(R),(R.ncovB>=1).sum(),(R.ncovB>=2).sum(),(R.ncovB>=3).sum())
