import sys,numpy as np,pandas as pd
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
M=pd.read_parquet(f'{W}master_{prog}_{filt}.parquet')[['fwhm','ell','ext']]
st=M.fwhm.median()
g=pd.read_pickle(f'{W}short_{prog}_{filt}.pkl'); g=g.merge(M,left_on='mid',right_index=True,how='left')
g['nPA']=g.Ppa.map(len)
mlim=float(np.nanpercentile(pd.read_parquet(f'{W}master_{prog}_{filt}.parquet').m,90))-0.7
G=pd.read_csv(f'{W}gaia_bright_{prog}.csv')
def gb(r):
    d=np.hypot((G.ra-r.ra)*np.cos(np.radians(r.dec)),G.dec-r.dec)*3600
    rl=15*10**(0.2*(14-G.phot_g_mean_mag))
    k=np.argmin(d/rl); return pd.Series(dict(gd=round(float(d.iloc[k]),1),gG=round(float(G.phot_g_mean_mag.iloc[k]),1),gq=float((d/rl).iloc[k])))
g=pd.concat([g,g.apply(gb,axis=1)],axis=1)
def daycons(lc):
    from collections import defaultdict
    D=defaultdict(set)
    for u in lc:
        st='P' if (u['ncov']>=2 and u['ndet']>=max(2,0.6*u['ncov'])) else 'A' if (u['ndet']==0 and u['ncov']>=2) else '?'
        D[round(u['t'])].add(st)
    return not any({'P','A'}<=v for v in D.values())
g['daycons']=g.lc.map(daycons)
# same-day other-PA flux contradiction: P units on a day where another PA unit has much fainter (>1 mag) mag
def daymag(lc):
    from collections import defaultdict
    D=defaultdict(list)
    for u in lc:
        if u['mag'] is not None and u['ndet']>=2: D[round(u['t'])].append(u['mag'])
    return max([max(v)-min(v) for v in D.values() if len(v)>1] or [0])
g['daydm']=g.lc.map(daymag)
h=g[g.daycons&(g.daydm<0.75)&(g.gq>1)&(g.nPA>=2)&(g.fwhm<0.6)&(g.ell<0.45)&(g.m<mlim)]
print(filt,'short',len(g),'multiPA+pointlike+m<%.1f'%mlim,len(h))
pd.set_option('display.width',250)
print(h[['mid','ra','dec','m','pat','span','dm','tr','fwhm','ell','gd','gG']].sort_values('m').to_string())
h.to_pickle(f'{W}final_{prog}_{filt}.pkl')
