# Build North-up/East-left per-day median stacks of candidate F (1042 K1 = group 20661) from saved 80x80 cal cutouts.
import json, numpy as np, pandas as pd, sys, os
from scipy.ndimage import map_coordinates
T2=os.environ.get('T2','review/T2/')
RA,DEC=268.437769,64.894942
H=28; SC=0.11   # half-size in output px, arcsec/px
def stacks(filt,cutdir):
    meta=json.load(open(T2+f'meta_{filt and "1042_"+filt}.json')); RA0,DE0=meta['RA0'],meta['DE0']; cd=np.cos(np.radians(DE0))
    X0=((RA-RA0+180)%360-180)*cd*3600; Y0=(DEC-DE0)*3600
    FR=pd.read_parquet(T2+f'frames_1042_{filt}.parquet')
    M=[m for m in json.load(open(T2+cutdir+'/meta.json')) if 'tag' in m]
    jj,ii=np.meshgrid(np.arange(2*H),np.arange(2*H))
    Xe=-(jj-H+0.5)*SC; Yn=(H-0.5-ii)*SC          # east to the left, north up
    out={}
    for m in M:
        r=FR[(FR.visit==m['visit'])&(FR.exp==m['exp'])&(FR.det==m['det'])]
        if len(r)!=1: print('no affine',m['tag']); continue
        r=r.iloc[0]
        X=X0+Xe; Y=Y0+Yn
        xa=r.cx0*X+r.cx1*Y+r.cx2; ya=r.cy0*X+r.cy1*Y+r.cy2
        # anchor on the WCS-derived centre stored with the cutout (affine only supplies orientation/scale)
        xa=xa-(r.cx0*X0+r.cx1*Y0+r.cx2)+m['x']; ya=ya-(r.cy0*X0+r.cy1*Y0+r.cy2)+m['y']
        d=np.load(f"{T2}{cutdir}/{m['tag']}.npy").astype(float); q=np.load(f"{T2}{cutdir}/{m['tag']}_dq.npy")
        if d.shape!=(80,80): continue
        d[(q&(1|2048|4096))>0]=np.nan
        d=d-np.nanmedian(d)
        col=xa-(round(m['x'])-40); row=ya-(round(m['y'])-40)
        good=np.isfinite(d); dd=np.where(good,d,0)
        img=map_coordinates(dd,[row,col],order=1,mode='constant',cval=np.nan)
        w=map_coordinates(good.astype(float),[row,col],order=1,mode='constant',cval=0)
        img[w<0.99]=np.nan
        out.setdefault(m['start'][:10],[]).append(img)
    S={k:np.nanmedian(v,0) for k,v in out.items()}
    N={k:len(v) for k,v in out.items()}
    return S,N
if __name__=='__main__':
    res={}
    for filt,cd in [('f062','cut_g20661'),('f146','cut_g20661_f146'),('f184','cut_g20661_f184')]:
        S,N=stacks(filt,cd); res[filt]=(S,N); print(filt,N)
    np.save('stacks.npy',res,allow_pickle=True)
