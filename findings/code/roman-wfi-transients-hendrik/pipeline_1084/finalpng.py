"""finalpng.py out.png ra dec filt keysBefore(comma) keysAfter(comma): north-up 80x80 px (0.11"/px) median stacks, left before, right after"""
import sys,os,subprocess,numpy as np,asdf,warnings,json
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
out,ra,dec,filt=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
KB=sys.argv[5].split(','); KA=sys.argv[6].split(',')
D=os.path.dirname(out)+'/tmp_png'; os.makedirs(D,exist_ok=True)
N=80; s=0.11/3600
g=(np.arange(N)-N/2+0.5)*s
GX,GY=np.meshgrid(g,g)  # x east->left handled below
RA=ra-GX/np.cos(np.radians(dec)); DE=dec+GY
def one(k):
    fn=D+'/'+k
    subprocess.run(['curl','-sf','--retry','3','-r','0-90000000','-o',fn,'https://stpubdata.s3.amazonaws.com/roman/public/1084/L2/'+k],check=True)
    af=asdf.open(fn,lazy_load=True); r=af['roman']; w=r['meta']['wcs']
    d=np.asarray(r['data'],dtype=np.float32); x,y=w.invert(RA.ravel(),DE.ravel())
    x=np.asarray(x).reshape(N,N); y=np.asarray(y).reshape(N,N)
    x0,x1,y0,y1=int(np.nanmin(x))-3,int(np.nanmax(x))+4,int(np.nanmin(y))-3,int(np.nanmax(y))+4
    sub=d[max(y0,0):y1,max(x0,0):x1]
    im=map_coordinates(sub,[y-max(y0,0),x-max(x0,0)],order=1,cval=np.nan)
    t=str(r['meta']['exposure']['start_time'])[:10]
    af.close(); os.remove(fn); return im,t
with ThreadPoolExecutor(4) as ex:
    B=list(ex.map(one,KB)); A=list(ex.map(one,KA))
def stack(L): 
    a=np.array([x[0] for x in L]); return np.nanmedian(a,0), L[0][1]
(b,tb),(a,ta)=stack(B),stack(A)
allv=np.concatenate([b[np.isfinite(b)],a[np.isfinite(a)]]); med=np.median(allv); sd=1.48*np.median(np.abs(allv-med))
hi=max(np.nanpercentile(a,99.8)-med,10*sd)
def render(im,lab):
    v=np.arcsinh((np.nan_to_num(im,nan=med)-med)/(1.5*sd))/np.arcsinh(hi/(1.5*sd))
    I=Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)[::-1]).convert('RGB')  # north up, east left
    P=Image.new('RGB',(N,N+12),(0,0,0)); P.paste(I,(0,0)); d=ImageDraw.Draw(P)
    try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',8)
    except Exception: f=ImageFont.load_default()
    d.text((2,N+1),lab,fill=(220,220,220),font=f); return P
O=Image.new('RGB',(2*N+2,N+12),(0,0,0)); O.paste(render(b,tb),(0,0)); O.paste(render(a,ta),(N+2,0)); O.save(out)
np.save(out.replace('.png','_stack.npy'),np.array([b,a])); print('ok',tb,ta,len(KB),len(KA))
