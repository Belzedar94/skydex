import pandas as pd,numpy as np,sys,json
exec(open('review/T1084/post.py').read().split("if __name__")[0])
G=pd.read_parquet(sys.argv[1]); out=sys.argv[2]
cache={}
def cat(k):
    if k not in cache: cache[k]=pd.read_parquet('roman/cats/1084/'+k.replace('_wcs.asdf','_cat.small.parquet'),columns=['ra','dec','kron_abmag','det_significance','is_extended','fwhm','x_centroid','y_centroid','warning_flags','segment_area'])
    return cache[k]
res={}
for gid,g in G.iterrows():
    rows=[]
    for (f,day),_ in FP[FP.filt!='prism'].groupby(['filt','day']):
        n,keys=ncover(f,day,g.ra,g.dec)
        if n==0: continue
        det=[];mags=[];pix=[];host=[]
        for k in keys:
            c=cat(k); dd=np.hypot((c.ra-g.ra)*np.cos(np.radians(g.dec)),c.dec-g.dec)*3600
            i=int(dd.argmin())
            if dd.iloc[i]<0.3: det.append(1); mags.append(float(c.kron_abmag.iloc[i])); pix.append((k[21:25]+k[29:31],int(c.x_centroid.iloc[i]),int(c.y_centroid.iloc[i])))
            else: det.append(0)
            j=np.where((dd>0.3)&(dd<3)&(c.is_extended.values))[0]
            if len(j): jj=j[np.argmin(dd.values[j])]; host.append((round(float(dd.iloc[jj]),2),round(float(c.kron_abmag.iloc[jj]),2)))
        rows.append(dict(filt=f,day=int(day),ncov=n,ndet=int(sum(det)),mag=float(np.nanmedian(mags)) if mags else None,pix=pix[:4],host=host[:1]))
    res[str(gid)]=dict(ra=g.ra,dec=g.dec,lc=rows)
    print(gid, ' '.join(f"{r['filt'][1:]}/{r['day']}:{r['ndet']}/{r['ncov']}" + (f"({r['mag']:.1f})" if r['mag'] else '') for r in sorted(rows,key=lambda r:(r['filt'],r['day']))),flush=True)
json.dump(res,open(out,'w'),indent=0)
