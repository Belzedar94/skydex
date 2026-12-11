import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, json
ra,dec=294.79814,46.38084
F=['f062','f087','f106','f129','f146','f158','f184','f213']
cols=dict(zip(F,plt.cm.viridis(np.linspace(0,0.95,8))))
fig,ax=plt.subplots(figsize=(9,5)); out={}
for f in F:
    fn=f'det_1043_{f}.parquet' if f in ('f087','f158') else f'det_1043x_{f}.parquet'
    D=pd.read_parquet(fn,columns=['ra','dec','t','fn','fne','visit','det','image_flags'])
    d=np.hypot((D.ra-ra)*np.cos(np.radians(dec)),D.dec-dec)*3600; S=D[d<0.15].copy()
    S['day']=np.floor(S.t*4)/4
    g=S.groupby('day').agg(t=('t','mean'),f=('fn','median'),s=('fn','std'),n=('fn','size'),det=('det','first'))
    ref=g.f.median(); g['m']=-2.5*np.log10(g.f/ref); g['e']=1.0857*g.s/np.sqrt(g.n)/g.f
    ax.errorbar(g.t-61300,g.m,yerr=g.e,fmt='o-',ms=4,lw=1,color=cols[f],label=f.upper())
    out[f]={str(pd.Timestamp('1858-11-17')+pd.Timedelta(days=t))[:16]:round(float(m),3) for t,m in zip(g.t,g.m)}
ax.invert_yaxis(); ax.set_xlabel('MJD - 61300 (Okt.-Dez. 2026)'); ax.set_ylabel('Δmag Kernapertur (r=0,4") rel. Median')
ax.set_title('Roman 1043: Kandidat AGN/Blazar RA 294.79814 Dec +46.38084'); ax.legend(ncol=4,fontsize=8); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig('./roman-scan/time/results/blackholes/png/agn_1043_42467_lc.png',dpi=110)
json.dump(out,open('lc42467.json','w'),indent=0); print(json.dumps(out)[:1500])
