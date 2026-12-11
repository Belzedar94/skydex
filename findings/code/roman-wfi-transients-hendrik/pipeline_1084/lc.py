# group candidates across filters/pairs, then build catalog light curves for each group
import pandas as pd,numpy as np,glob,sys,json
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components
import scipy.sparse as sp
exec(open('review/T1084/post.py').read().split("if __name__")[0])
R=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob('review/T1084/trans_f*[0-9].parquet'))],ignore_index=True)
print(len(R)); R=R[(R.fwhm>0.27)&(R.mag>17)&(R.xc>30)&(R.xc<4058)&(R.yc>30)&(R.yc<4058)]; print('after fwhm/mag/edge cut',len(R))
dec0=R.dec.median(); ra0=R.ra.median()
R['X']=(R.ra-ra0)*np.cos(np.radians(dec0))*3600; R['Y']=(R.dec-dec0)*3600
pr=cKDTree(R[['X','Y']].values).query_pairs(0.5,output_type='ndarray'); n=len(R)
_,lab=connected_components(sp.coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n)),directed=False); R['grp']=lab
G=R.groupby('grp').agg(ra=('ra','median'),dec=('dec','median'),nfilt=('filt','nunique'),filts=('filt',lambda s:','.join(sorted(set(s)))),
   npair=('ra','size'),daysA=('dayA',lambda s:','.join(map(str,sorted(set(s))))),daysB=('dayB',lambda s:','.join(map(str,sorted(set(s))))),
   mag=('mag','median'),ext=('ext','mean'),nexp=('nexp','max'),npt=('npt','max'),sharp=('sharp','median'),fwhm=('fwhm','median'))
G['ndA']=G.daysA.str.count(',')+1
R.to_parquet('review/T1084/trans_all.parquet'); G.to_parquet('review/T1084/groups.parquet')
print(len(R),'rows',len(G),'groups'); print(G.nfilt.value_counts().sort_index()); print(G.ndA.value_counts().sort_index())
pd.set_option('display.width',250)
print(G.sort_values(['nfilt','ndA','nexp'],ascending=False).head(40).to_string())
