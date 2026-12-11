"""stats.py prog filt [shuffle] -> per-object epoch stats"""
import pandas as pd, numpy as np, sys
prog,filt=sys.argv[1],sys.argv[2]; shuf=len(sys.argv)>3
D=pd.read_parquet(f'det_{prog}_{filt}.parquet')
D=D[(D.ncat>=3)&((D.image_flags.astype('int64') & (1|2|2048|4096|(1<<30)))==0)]
if shuf:  # control: permute epoch labels of detections within each object
    rng=np.random.default_rng(1)
    tm=D.groupby('ep').t.mean(); pm=D.groupby('ep').pa_aperture.median()
    D=D.sort_values(['obj','pt']); 
    # permute epoch labels within object (vectorised: random key sort within obj)
    D['k']=rng.random(len(D)); ep_sorted=D.ep.values.copy()
    D=D.sort_values(['obj','pt','k']); D['ep']=ep_sorted
    D['t']=D.ep.map(tm); D['pa_aperture']=D.ep.map(pm)
med=D.groupby('obj').fn.transform('median'); D['rel']=D.fn/med
# empirical floor: per-detection relative scatter vs SNR for all objects
D['snr']=D.fn/D.fne
D['sb']=pd.cut(np.log10(D.snr.clip(1,1e5)),np.arange(0,5.01,0.25))
mad=D.groupby('sb',observed=True).rel.apply(lambda x:1.4826*np.median(np.abs(x-1)))
D['sig']=D.sb.map(mad).astype(float)
E=D.groupby(['obj','ep','pt']).agg(n=('rel','size'),m=('rel','mean'),s=('sig','first'),t=('t','mean'),pa=('pa_aperture','median'),nd=('det','nunique')).reset_index()
E['se']=E.s/np.sqrt(E.n)
O=D.groupby('obj').agg(ra=('ra','median'),dec=('dec','median'),ncat=('rel','size'),ext=('is_extended','mean'),fwhm=('fwhm','median'),
   flux=('fn','median'),kron=('kron_flux','median'),area=('segment_area','median'),nep=('ep','nunique'))
g=E.groupby('obj')
imax=E.loc[g.m.idxmax()].set_index('obj'); imin=E.loc[g.m.idxmin()].set_index('obj')
O['dm']=-2.5*np.log10(imin.m/imax.m)  # positive = brightened from min to max
O['sigd']=(imax.m-imin.m)/np.hypot(imax.se,imin.se)
O['tmax']=imax.t; O['tmin']=imin.t; O['nmax']=imax.n; O['nmin']=imin.n
O['chi2']=g.apply(lambda e: (((e.m-np.average(e.m,weights=1/e.se**2))/e.se)**2).sum()/max(len(e)-1,1))
O.to_parquet(f'stats_{prog}_{filt}{"_shuf" if shuf else ""}.parquet'); E.to_parquet(f'ep_{prog}_{filt}{"_shuf" if shuf else ""}.parquet')
print(prog,filt,'shuf' if shuf else '', 'objs',len(O), 'nep>=3',(O.nep>=3).sum())
print(mad.round(4).to_dict())
