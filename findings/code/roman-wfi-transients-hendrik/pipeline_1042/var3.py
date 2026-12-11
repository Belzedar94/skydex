import sys,numpy as np,pandas as pd
prog,filt=sys.argv[1],sys.argv[2]; W='review/T2/'; T0=float(sys.argv[3]) if len(sys.argv)>3 else 270
O=pd.read_pickle(f'{W}var2_{prog}_{filt}.pkl')
def ok(r):
    u=[x.split(':') for x in r.seq.split()]; u=[(int(a),float(b),float(c)) for a,b,c in u if float(b)>=T0]
    st=['D' if (c<=-1 if r.kind=='B' else c>=1) else '.' if abs(c)<0.4 else '?' for a,b,c in u]
    nD=st.count('D')
    if nD<2: return False
    # same-PA adjacency between D and '.'
    seq=[(x,s) for x,s in zip(u,st) if s!='?']
    same=any(a[1]!=b[1] and a[0][0]==b[0][0] for a,b in zip(seq,seq[1:]))
    return same
O['ok']=O.apply(ok,axis=1)
g=O[O.ok&(O.mref>17)]
print(filt,'var final',len(g))
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',300)
print(g[['mid','mref','kind','s','seq']].to_string())
g.to_pickle(f'{W}var3_{prog}_{filt}.pkl')
