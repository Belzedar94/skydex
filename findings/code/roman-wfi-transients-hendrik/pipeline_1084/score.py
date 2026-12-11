import re,sys,numpy as np,json,pandas as pd
# parse lc lines "gid f/day:ndet/ncov(mag) ..."
rows=[]
for fn in sys.argv[1:]:
    for line in open(fn):
        if not re.match(r'^\d+ ',line): continue
        gid,*toks=line.split()
        E=[]
        for t in toks:
            m=re.match(r'(\d+)/(\d+):(\d+)/(\d+)(?:\(([\d.]+)\))?',t)
            if m: E.append((m.group(1),int(m.group(2)),int(m.group(3)),int(m.group(4)),float(m.group(5)) if m.group(5) else np.nan))
        E=pd.DataFrame(E,columns=['f','day','nd','nc','mag'])
        E=E[E.nc>=2]; E['fr']=E.nd/E.nc
        E['st']=np.where(E.fr>=0.75,1,np.where(E.fr<=0.1,0,-1))
        if (E.st==-1).sum()>0.25*len(E) or len(E)<4: continue
        D=E[E.st>=0]
        # per day consensus across filters
        days=D.groupby('day').st.agg(['min','max'])
        if (days['min']!=days['max']).any(): incons=int((days['min']!=days['max']).sum())
        else: incons=0
        on=sorted(days.index[days['max']==1]); off=sorted(days.index[days['min']==0])
        if not on or not off: continue
        rise=max(off)<min(on); fade=max(on)<min(off)
        # allow transient: off-on-off
        mid=(not rise and not fade) and all(d<min(on) or d>max(on) for d in off)
        if rise or fade or mid:
            rows.append(dict(gid=gid,typ='rise' if rise else 'fade' if fade else 'bump',non=len(on),noff=len(off),nfilt_on=E[E.st==1].f.nunique(),
                 incons=incons,on=','.join(map(str,on)),off=','.join(map(str,off)),mag=E[E.st==1].mag.median(),npos=int((E.st==1).sum())))
S=pd.DataFrame(rows).sort_values(['incons','nfilt_on','non','noff'],ascending=[True,False,False,False])
pd.set_option('display.width',250); print(len(S)); print(S.head(60).to_string())
S.to_csv('review/T1084/scored.csv',index=False)
