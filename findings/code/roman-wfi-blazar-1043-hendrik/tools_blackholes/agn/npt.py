"""npt.py prog filts [suf]: for post candidates, count distinct pointings and pixel positions"""
import pandas as pd, numpy as np, sys
prog=sys.argv[1]; F=sys.argv[2].split(','); suf=sys.argv[3] if len(sys.argv)>3 else ''
c=pd.read_parquet(f'post_{prog}{suf}.parquet'); M=pd.read_parquet(f'combM_{prog}{suf}.parquet')
c=c[(c.incons==0)&(c.extreme==0)].copy()
mm=M[M.g.isin(c.g)]
rows=[]
for f in F:
    ids=mm[mm.f==f]
    if not len(ids): continue
    D=pd.read_parquet(f'det_{prog}_{f}.parquet',columns=['obj','pt','det','x_centroid','y_centroid','image_flags','t'],filters=[('obj','in',list(map(int,ids.obj)))])
    rows.append(D.merge(ids[['obj','g']],on='obj').assign(f=f))
D=pd.concat(rows)
D['pix']=D.det.astype(str)+'_'+(D.x_centroid//8).astype(int).astype(str)+'_'+(D.y_centroid//8).astype(int).astype(str)
S=D.groupby('g').agg(npt=('pt','nunique'),pix=('pix',lambda x:x.mode().iloc[0]),edge=('x_centroid',lambda x:((x<40)|(x>4048)).mean()),imf=('image_flags',lambda x:(x!=0).mean()))
ey=D.groupby('g').y_centroid.apply(lambda y:((y<40)|(y>4048)).mean()); S['edge']=np.maximum(S.edge,ey)
c=c.join(S,on='g')
# shared detector pixel among candidates at different sky positions
cnt=c.groupby('pix').g.transform('size'); c['pixshared']=cnt
c.to_parquet(f'post2_{prog}{suf}.parquet')
ok=c[(c.npt>=2)&(c.pixshared==1)&(c.edge<0.5)]
print(prog,suf or 'real','consistent',len(c),'npt>=2',(c.npt>=2).sum(),'pixshared>1',(c.pixshared>1).sum(),'edge',(c.edge>=0.5).sum(),'-> remaining',len(ok),'nf3',(ok.nf>=3).sum())
