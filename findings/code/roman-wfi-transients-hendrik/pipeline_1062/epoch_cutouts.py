"""For candidate positions, make side-by-side cutouts (epoch0 | epoch1) from cal images.
usage: epoch_cutouts.py all.parquet top.parquet outdir [filter-preference...]"""
import pandas as pd, numpy as np, sys, os, subprocess, asdf, json, collections, warnings
from scipy.spatial import cKDTree
from PIL import Image, ImageDraw
warnings.filterwarnings('ignore')
A=pd.read_parquet(sys.argv[1]); T=pd.read_parquet(sys.argv[2]).reset_index(); OUT=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
prog=A.visit.iloc[0][2:6].lstrip('0') if False else sys.argv[4]
pref=sys.argv[5:] or ['f158','f129','f184','f106','f087','f062']
ra0,dec0=A.ra.median(),A.dec.median()
need=collections.defaultdict(list)   # calkey -> [(cand idx, epoch)]
for i,c in T.iterrows():
    fl=[f for f in pref if f in c.filts.split(',')] or pref
    f=fl[0]
    for ep in (0,1):
        S=A[(A.filt==f)&(A.epoch==ep)&(abs(A.ra-c.ra)<3/3600/np.cos(np.radians(c.dec)))&(abs(A.dec-c.dec)<3/3600)]
        if len(S)==0:
            S=A[(A.filt==f)&(A.epoch==ep)&(abs(A.ra-c.ra)<10/3600/np.cos(np.radians(c.dec)))&(abs(A.dec-c.dec)<10/3600)]
        if len(S)==0: continue
        s=S.iloc[0]
        key=f"roman/public/{prog}/L2/r{s.visit}_{s.exp:04d}_wfi{s.det:02d}_{f}_cal.asdf"
        need[key].append((i,ep,f))
print(len(need),'cal files needed',flush=True)
tiles={}
for key,items in need.items():
    fn=OUT+'/tmp.asdf'
    subprocess.run(['curl','-sf','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key])
    af=asdf.open(fn); r=af['roman']; d=np.asarray(r['data'],dtype=np.float32); w=r['meta']['wcs']
    for i,ep,f in items:
        c=T.loc[i]
        x,y=w.world_to_pixel_values(c.ra,c.dec) if hasattr(w,'world_to_pixel_values') else w.invert(c.ra,c.dec)
        x,y=int(round(float(x))),int(round(float(y))); h=40
        t=np.full((2*h,2*h),np.nan,np.float32)
        y0,y1,x0,x1=max(0,y-h),min(d.shape[0],y+h),max(0,x-h),min(d.shape[1],x+h)
        if y1>y0 and x1>x0: t[y0-(y-h):y1-(y-h), x0-(x-h):x1-(x-h)]=d[y0:y1,x0:x1]
        tiles[(i,ep)]=(t,f,key.split('/')[-1][:30])
    af.close(); os.remove(fn)
np.save(OUT+'/tiles.npy',{k:v for k,v in tiles.items()},allow_pickle=True)
# render: each candidate one row: ep0 | ep1, common stretch
rows=[]
for i,c in T.iterrows():
    a=tiles.get((i,0)); b=tiles.get((i,1))
    arrs=[x[0] for x in (a,b) if x is not None]
    if not arrs: continue
    allv=np.concatenate([x[np.isfinite(x)].ravel() for x in arrs]) if any(np.isfinite(x).any() for x in arrs) else np.array([0.])
    med=np.median(allv); sd=np.median(np.abs(allv-med))*1.48+1e-6
    ims=[]
    for x in (a,b):
        if x is None: ims.append(Image.new('RGB',(240,240),(60,0,0))); continue
        v=np.arcsinh((np.nan_to_num(x[0],nan=med)-med)/(2*sd))/np.arcsinh(200)
        im=Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)[::-1]).resize((240,240),Image.NEAREST).convert('RGB')
        dr=ImageDraw.Draw(im); dr.ellipse((108,108,132,132),outline=(255,60,60))
        ims.append(im)
    row=Image.new('RGB',(484,262),(30,30,30)); row.paste(ims[0],(0,20)); row.paste(ims[1],(244,20))
    dr=ImageDraw.Draw(row); dr.text((2,3),f"#{c.grp} ep{c.epochs} m={c.mag:.1f} {c.filts} ext={c.ext:.1f}  [{(a or b)[1]}]",fill=(255,255,120))
    rows.append(row)
for k in range(0,len(rows),8):
    sub=rows[k:k+8]; cols=2; M=Image.new('RGB',(cols*488,((len(sub)+1)//2)*266),(0,0,0))
    for j,rw in enumerate(sub): M.paste(rw,((j%2)*488,(j//2)*266))
    M.save(f'{OUT}/sheet_{k//8:02d}.png')
print('done',len(rows))
