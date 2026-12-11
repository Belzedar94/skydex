import pandas as pd, numpy as np, sys
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
R=pd.read_parquet(sys.argv[1])
t=cKDTree(R[['X','Y']].values); pairs=t.query_pairs(0.5,output_type='ndarray')
import scipy.sparse as sp
n=len(R); M=sp.coo_matrix((np.ones(len(pairs)),(pairs[:,0],pairs[:,1])),shape=(n,n))
_,lab=connected_components(M,directed=False); R['grp']=lab
G=R.groupby('grp').agg(ra=('ra','median'),dec=('dec','median'),X=('X','median'),Y=('Y','median'),nfilt=('filt','nunique'),filts=('filt',lambda s:','.join(sorted(set(s)))),
    ndet=('ra','size'),epochs=('present_epoch',lambda s:''.join(sorted(set(map(str,s))))),mag=('kron_abmag','median'),sig=('det_significance','median'),
    ext=('is_extended','mean'),ell=('ellipticity','median'),fwhm=('fwhm','median'),sharp=('sharpness','median'),cov=('cov','median'))
G=G.sort_values(['nfilt','ndet'],ascending=False)
G.to_parquet(sys.argv[2])
print(len(G),'groups'); print(G.nfilt.value_counts().sort_index())
pd.set_option('display.width',250); print(G.head(40).to_string())
