import sys,json,numpy as np,pandas as pd
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
v=pd.read_pickle(f'{W}var3_{prog}_{filt}.pkl'); v=v[v.kind=='B']
mt=json.load(open(f'{W}meta_{prog}_{filt}.json')); cd=np.cos(np.radians(mt['DE0']))
v['ra']=mt['RA0']+v.X/3600/cd; v['dec']=mt['DE0']+v.Y/3600
G=pd.read_csv(f'{W}gaia_bright_{prog}.csv')
def gq(r):
    d=np.hypot((G.ra-r.ra)*np.cos(np.radians(r.dec)),G.dec-r.dec)*3600; rl=15*10**(0.2*(14-G.phot_g_mean_mag)); return float((d/rl).min())
v['gq']=v.apply(gq,axis=1)
def cons(seq):
    from collections import defaultdict
    D=defaultdict(list)
    for x in seq.split():
        p,t,c=x.split(':'); D[round(float(t))].append(float(c))
    return max([max(a)-min(a) for a in D.values() if len(a)>1] or [0])
v['daydiff']=v.seq.map(cons)
M=pd.read_parquet(f'{W}master_{prog}_{filt}.parquet')[['fwhm','ell','ext']]
v=v.merge(M,left_on='mid',right_index=True,how='left')
g=v[(v.gq>1)&(v.daydiff<0.6)&(v.npa>=2)]
g2=v[(v.gq>1)&(v.daydiff<0.6)&(v.npa<2)]
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',300)
print(filt,'B total',len(v),'gaia+daycons multiPA',len(g),'singlePA',len(g2))
print(g[['mid','ra','dec','mref','s','fwhm','seq']].to_string())
print(g2[['mid','ra','dec','mref','s','fwhm','seq']].to_string())
