# var2.py prog filt : variability with local per-unit zero-point correction
import sys,numpy as np,pandas as pd
from scipy.spatial import cKDTree
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'
Z=np.load(f'{W}mat_{prog}_{filt}.npz'); ND,COV,MG,X,Y,t,pa=[Z[k] for k in ('ND','COV','MG','X','Y','t','pa')]
MINP=int(sys.argv[3]) if len(sys.argv)>3 else 2
ok=(ND>=MINP)&(ND>=0.6*COV)
mg=np.where(ok,MG,np.nan)
with np.errstate(all='ignore'):
    mref=np.nanmedian(mg,1); D=mg-mref[:,None]
stable=(ok.sum(1)>=0.9*(COV>=2).sum(1))&(ok.sum(1)>=5)&(mref<23)&(mref>17)
tr=cKDTree(np.c_[X[stable],Y[stable]]); sidx=np.where(stable)[0]
nU=len(t)
# local ZP: median delta of stable neighbours within 60"
cand=np.where((ok.sum(1)>=3)&(np.nanmax(np.abs(D),1)>=0.8))[0]
print('pre',len(cand))
out=[]
for m in cand:
    nb=sidx[tr.query_ball_point([X[m],Y[m]],60)]; nb=nb[nb!=m]
    if len(nb)<5: continue
    with np.errstate(all='ignore'):
        zp=np.nanmedian(D[nb],0)
        sc=np.nanstd(D[nb],0)
    c=D[m]-zp
    good=~np.isnan(c)
    if good.sum()<4: continue
    base=np.nanmedian(c)
    cc=c-base
    br=(cc<=-1.0)&good    # brighter by >=1 mag than own median
    fa=(cc>=1.0)&good
    # need >=2 units in deviation, contiguous in time among good units
    idx=np.where(good)[0]; s=''.join('B' if br[i] else 'F' if fa[i] else '.' for i in idx)
    for ch in 'BF':
        if s.count(ch)>=2:
            blk=s.strip('.').replace(ch,'')
            first=s.index(ch); last=s.rindex(ch)
            contig = set(s[first:last+1])=={ch}
            pas={int(pa[idx[i]]) for i,x in enumerate(s) if x==ch}
            out.append(dict(mid=int(m),ra=None,X=X[m],Y=Y[m],mref=float(mref[m]),kind=ch,s=s,contig=contig,npa=len(pas),
                            nbase=s.count('.'),seq=' '.join(f"{int(pa[i])}:{t[i]:.0f}:{cc[i]:+.1f}" for i in idx)))
O=pd.DataFrame(out)
print('dev>=1mag in >=2 units after local ZP',len(O))
if len(O):
    O=O[O.contig&(O.nbase>=3)]; print(' contiguous, >=3 baseline units',len(O))
    O.to_pickle(f'{W}var2_{prog}_{filt}.pkl')
    pd.set_option('display.width',300); pd.set_option('display.max_colwidth',300)
    print(O.groupby(['kind','npa']).size())
    print(O[O.kind=='B'].sort_values('mref')[['mid','mref','npa','s','seq']].head(60).to_string())
