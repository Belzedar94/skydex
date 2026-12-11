import pandas as pd,numpy as np,glob
from scipy.spatial import cKDTree
R=pd.read_parquet('review/T1084/trans_all.parquet'); G=pd.read_parquet('review/T1084/groups.parquet')
# bright stars from a deep f158 day
fs=sorted(glob.glob('roman/cats/1084/*_f158_cat.small.parquet'))
S=pd.concat([pd.read_parquet(f,columns=['ra','dec','kron_abmag','is_extended','image_flags','segment_area']) for f in fs[::3]])
S=S[(S.kron_abmag<17)|(S.segment_area>3000)]
dec0=G.dec.median(); c=np.cos(np.radians(dec0))
tS=cKDTree(np.c_[S.ra*c,S.dec]*3600)
d,i=tS.query(np.c_[G.ra*c,G.dec]*3600,k=20)
# star influence: within radius r(m)=10"*10**(-0.2*(m-17)) i.e. 17mag->10", 12mag->100"
m=S.kron_abmag.values[i]; rr=10*10**(-0.2*(np.nan_to_num(m,nan=17)-17))
G['nearstar']=(d<rr).any(1); G['dstar']=d[:,0]; G['mstar']=m[:,0]
pat=[]
for g,r in R.groupby('grp'):
    pres=set(r.dayA); absn=set(r.dayB)
    if max(pres)<min(absn): p='fade'
    elif max(absn)<min(pres): p='rise'
    else: p='mixed'
    pat.append((g,p))
G['pattern']=pd.Series(dict(pat))
G.to_parquet('review/T1084/groups_ranked.parquet')
print(pd.crosstab(G.pattern,G.nearstar))
H=G[(G.pattern!='mixed')&(~G.nearstar)].sort_values(['nfilt','ndA','nexp'],ascending=False)
pd.set_option('display.width',250)
print(len(H)); print(H.head(50).to_string())
H.to_parquet('review/T1084/groups_mono.parquet')
# isolation: other groups (any pattern) within 60" sharing an absent (filt,day)
R['fdB']=R.filt+'_'+R.dayB.astype(str)
sets=R.groupby('grp').fdB.apply(set)
t=cKDTree(np.c_[G.ra*c,G.dec]*3600)
iso=[]
for g,r in G.iterrows():
    nb=[G.index[j] for j in t.query_ball_point([r.ra*c*3600,r.dec*3600],60) if G.index[j]!=g]
    iso.append(sum(len(sets[g]&sets[n])>0 for n in nb))
G['ncrowd']=iso
G.to_parquet('review/T1084/groups_ranked.parquet')
H=G[(G.pattern!='mixed')&(~G.nearstar)&(G.ncrowd==0)].sort_values(['nfilt','ndA','nexp'],ascending=False)
print('isolated monotonic',len(H)); print(H.head(60).to_string())
H.to_parquet('review/T1084/groups_mono.parquet')
