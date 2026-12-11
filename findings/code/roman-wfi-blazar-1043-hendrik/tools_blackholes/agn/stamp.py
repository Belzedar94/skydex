"""stamp.py name ra dec prog filt keyA keyB [zpA zpB] -> png: before | after | diff (north up, east left)
keys: cal keys (roman/public/...cal.asdf). Downloads first 90 MB each (max 2 concurrently)."""
import sys, os, subprocess, numpy as np, asdf, warnings
from scipy.ndimage import map_coordinates
from PIL import Image, ImageDraw
warnings.filterwarnings('ignore')
name,ra,dec,prog,filt,kA,kB=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),*sys.argv[4:8]
zA=float(sys.argv[8]) if len(sys.argv)>8 else 1; zB=float(sys.argv[9]) if len(sys.argv)>9 else 1
OUT='./roman-scan/time/results/blackholes/png'
TMP='./work/agn/tmpcal'; os.makedirs(TMP,exist_ok=True)
N=81; s=0.11/3600
def get(k):
    fn=TMP+'/'+k.split('/')[-1]
    if not os.path.exists(fn):
        subprocess.run(['curl','-sf','--retry','3','-r','0-90000000','-o',fn,'https://stpubdata.s3.amazonaws.com/'+k])
    af=asdf.open(fn,lazy_load=True); r=af['roman']; w=r['meta']['wcs']
    d=np.asarray(r['data'],dtype=np.float32); q=np.asarray(r['dq']); t=str(r['meta']['exposure']['start_time'])[:16]
    j=(np.arange(N)-N//2)
    X,Y=np.meshgrid(j,j)  # X east->west? we want east left: RA decreases to the right
    R=ra-X*s/np.cos(np.radians(dec)); D=dec+Y*s
    px,py=w.invert(R,D)
    img=map_coordinates(d,[py,px],order=1,cval=np.nan)
    dq=map_coordinates(q.astype(float),[py,px],order=0,cval=0)
    x0,y0=[float(v) for v in w.invert(ra,dec)]
    af.close(); os.remove(fn)
    bg=np.nanmedian(img); return img[::-1]-bg, dq[::-1], t, (x0,y0)   # flip: north up
A,qa,ta,pa=get(kA); B,qb,tb,pb=get(kB)
A=A/zA; B=B/zB; Df=B-A
def tile(x,lo,hi,lab):
    v=np.clip((np.nan_to_num(x,nan=lo)-lo)/(hi-lo),0,1)
    im=Image.fromarray((v*255).astype(np.uint8)).resize((400,400),Image.NEAREST).convert('RGB')
    dr=ImageDraw.Draw(im); dr.ellipse((185,185,215,215),outline=(255,80,80)); dr.text((4,386),lab,fill=(255,255,120)); return im
both=np.concatenate([A[np.isfinite(A)],B[np.isfinite(B)]])
sd=1.4826*np.median(np.abs(both-np.median(both)))
lo,hi=-2*sd,np.nanpercentile(both,99.5)
dsd=1.4826*np.nanmedian(np.abs(Df-np.nanmedian(Df)))
M=Image.new('RGB',(1208,400),(0,0,0))
M.paste(tile(A,lo,hi,f'{filt} {ta}'),(0,0)); M.paste(tile(B,lo,hi,f'{filt} {tb}'),(404,0)); M.paste(tile(Df,-6*dsd,6*dsd,'Diff (nachher-vorher)'),(808,0))
dr=ImageDraw.Draw(M); dr.text((4,4),f'{name} N oben, O links, 9"x9"',fill=(255,255,255))
fn=f'{OUT}/agn_{name}_{filt}.png'; M.save(fn)
# nuclear photometry in r=3.6 px
yy,xx=np.mgrid[:N,:N]; ap=np.hypot(xx-N//2,yy-N//2)<=3.6
print(fn, 'apA',np.nansum(A[ap]),'apB',np.nansum(B[ap]),'diff',np.nansum(Df[ap]),'dqA',int(np.max(qa[ap])),'dqB',int(np.max(qb[ap])),'pixA',[round(v) for v in pa],'pixB',[round(v) for v in pb])
