import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
res=np.load('stacks.npy',allow_pickle=True).item()
OUT=os.environ.get('OUT','findings/assets/roman-wfi-transients-hendrik/')
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
except Exception: font=ImageFont.load_default()
def render(img,lo,hi,text,fn,diff=False):
    if diff: v=np.clip((np.nan_to_num(img)-lo)/(hi-lo),0,1)
    else: v=np.arcsinh(np.clip((np.nan_to_num(img,nan=0)-lo)/(hi-lo),0,None)*8)/np.arcsinh(8); v=np.clip(v,0,1)
    im=Image.fromarray((v*255).astype(np.uint8)).resize((512,512),Image.BICUBIC).convert('RGB')
    d=ImageDraw.Draw(im); c=256; g=34; L=40; col=(255,150,40)
    d.line((c-g-L,c,c-g,c),fill=col,width=4); d.line((c,c+g,c,c+g+L),fill=col,width=4)
    # compass N up, E left
    d.line((470,490,470,440),fill=(200,200,200),width=3); d.text((462,412),'N',fill=(200,200,200),font=font)
    d.line((470,490,420,490),fill=(200,200,200),width=3); d.text((396,478),'E',fill=(200,200,200),font=font)
    # 1 arcsec bar (1/0.11 px * 512/56)
    bl=(1/0.11)*512/56; d.line((20,490,20+bl,490),fill=(200,200,200),width=4); d.text((20,458),'1"',fill=(200,200,200),font=font)
    d.text((14,10),text,fill=(255,255,255),font=font)
    im.save(OUT+fn,'WEBP',quality=82,method=6); print(fn,os.path.getsize(OUT+fn))
for filt,days in [('f062',['2026-11-18','2026-11-30','2026-12-06']),('f146',['2026-11-18','2026-12-06'])]:
    S,N=res[filt]
    allv=np.concatenate([S[k].ravel() for k in days]); allv=allv[np.isfinite(allv)]
    sd=1.4826*np.median(np.abs(allv-np.median(allv)))
    lo=-1*sd; hi=np.nanpercentile(S['2026-12-06'],99.9)
    for k in days:
        render(S[k],lo,hi,f"{filt.upper()}  {k}  (median of {N[k]})",f"F_{filt}_{k}.webp")
    df=S['2026-12-06']-S['2026-11-18']; m=np.nanmax(df[20:36,20:36])
    render(df,-0.35*m,0.6*m,f"{filt.upper()}  12-06 minus 11-18",f"F_{filt}_diff.webp",diff=True)
