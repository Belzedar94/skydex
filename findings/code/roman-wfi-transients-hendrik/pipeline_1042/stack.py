# stack.py cutdir out.png : median-stack per unit (ep,pa), show stacks + diff vs first unit; photometry in r=3px aperture
import sys,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import shift as nshift
D=sys.argv[1]; M=[m for m in json.load(open(D+'/meta.json')) if 'tag' in m]
U={}
for m in M:
    d=np.load(f"{D}/{m['tag']}.npy"); q=np.load(f"{D}/{m['tag']}_dq.npy")
    if d.shape!=(80,80): continue
    dx=m['x']-round(m['x']); dy=m['y']-round(m['y'])
    d=np.where((q&(1|2048|4096))>0,np.nan,d)
    d=d-np.nanmedian(d)
    U.setdefault((m['ep'],m['pa'],m['start'][:10]),[]).append(nshift(np.nan_to_num(d),(-dy,-dx),order=1))
keys=sorted(U); S=[np.median(U[k],0) for k in keys]
yy,xx=np.mgrid[:80,:80]; ap=np.hypot(xx-40,yy-40)<=3; an=(np.hypot(xx-40,yy-40)>8)&(np.hypot(xx-40,yy-40)<14)
ph=[float(s[ap].sum()-ap.sum()*np.median(s[an])) for s in S]
rng=np.random.default_rng(1)
def noise(s):
    v=[]
    for _ in range(300):
        cx,cy=rng.integers(8,72,2)
        a=np.hypot(xx-cx,yy-cy)<=3; v.append(s[a].sum()-a.sum()*np.median(s))
    return float(1.4826*np.median(np.abs(np.array(v)-np.median(v))))
sig=[noise(s) for s in S]
n=len(S); fig,ax=plt.subplots(2,n,figsize=(1.9*n,4),squeeze=False)
lo,hi=np.percentile(S[0][20:60,20:60],[5,99.5])
for i,(k,s) in enumerate(zip(keys,S)):
    ax[0,i].imshow(s,origin='lower',cmap='gray',vmin=lo,vmax=hi); ax[0,i].set_title(f"{k[2][5:]} pa{k[1]} n{len(U[k])}\nF={ph[i]:.1f}",fontsize=6)
    ref=[S[j] for j in range(n) if keys[j][1]==k[1]][0]
    df=s-ref; ax[1,i].imshow(df,origin='lower',cmap='gray',vmin=-hi/2,vmax=hi/2); ax[1,i].set_title('diff vs first same PA',fontsize=5)
for a in ax.ravel(): a.axis('off'); a.plot(40,40,'r+',ms=6,alpha=.4)
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=100)
print(json.dumps([dict(day=k[2],pa=k[1],n=len(U[k]),F=round(p,2),eF=round(e,2)) for k,p,e in zip(keys,ph,sig)]))
