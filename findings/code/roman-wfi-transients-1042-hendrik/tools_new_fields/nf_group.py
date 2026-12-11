"""Stage 2: quality cuts (calibrated on injected sources), grouping of difference-image detections into
candidates, control (14 h) and injection statistics.  usage: nf_group.py outdir resultdir"""
import sys, glob, json, os
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components
import scipy.sparse as sp

OUT = sys.argv[1]; RES = sys.argv[2]; os.makedirs(RES, exist_ok=True)
DAY = {0: '10-24', 1: '10-27', 2: '10-31', 3: '11-06', 4: '11-06', 5: '11-11', 6: '11-15', 7: '11-18', 8: '11-30', 9: '12-06'}
R_MATCH = 0.3   # arcsec

D = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f'{OUT}/det_*.parquet'))], ignore_index=True)
FK = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f'{OUT}/fk_*.parquet'))], ignore_index=True)
fakes = pd.DataFrame(json.load(open(f'{OUT}/fakes.json'))).set_index('fid')
nslots = len(glob.glob(f'{OUT}/meta_*.json'))
D['day'] = D.ep.map(DAY); D['sign'] = np.sign(D.sn).astype(int)
D['pix'] = D.ptg.astype(str) + '_' + D.det.astype(str)          # detector-pixel position identity
D['expo'] = D.slot + '_' + D.ep.astype(str)
dec0 = 64.2
D['X'] = (D.ra - 268.5) * np.cos(np.radians(dec0)) * 3600; D['Y'] = (D.dec - dec0) * 3600


def fof(df, r=R_MATCH):
    if len(df) == 0: return np.zeros(0, int)
    t = cKDTree(df[['X', 'Y']].values); pr = t.query_pairs(r, output_type='ndarray')
    n = len(df); M = sp.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(n, n))
    return connected_components(M, directed=False)[1]


# ---- 1) calibrate shape cuts on injected sources (inj-run detections at fake positions, positive)
inj = D[(D.run == 'inj') & (D.sn > 0)].copy()
F = FK.merge(fakes[['ra', 'dec', 'mag']], left_on='fid', right_index=True)
F['X'] = (F.ra - 268.5) * np.cos(np.radians(dec0)) * 3600; F['Y'] = (F.dec - dec0) * 3600
tI = cKDTree(inj[['X', 'Y']].values)
m = tI.query_ball_point(F[['X', 'Y']].values, R_MATCH)
F['hit'] = [any(inj.slot.values[j] == s and inj.ep.values[j] == e for j in js) for js, s, e in zip(m, F.slot, F.ep)]
hit_idx = sorted({j for js, s, e in zip(m, F.slot, F.ep) for j in js if inj.slot.values[j] == s and inj.ep.values[j] == e})
H = inj.iloc[hit_idx]
H = H[H.sn < 30]
cuts = dict(frac=(float(H.frac.quantile(0.005)), float(H.frac.quantile(0.995))),
            opp=float(H.opp.quantile(0.995)),
            mxx=(float(H.mxx.quantile(0.005)), float(H.mxx.quantile(0.995))),
            myy=(float(H.myy.quantile(0.005)), float(H.myy.quantile(0.995))))
print('cuts from', len(H), 'injected detections:', cuts)


def good(df):
    s = df.sign
    return ((df.frac > cuts['frac'][0]) & (df.frac < cuts['frac'][1]) & (df.opp < cuts['opp']) &
            (df.mxx > cuts['mxx'][0]) & (df.mxx < cuts['mxx'][1]) & (df.myy > cuts['myy'][0]) & (df.myy < cuts['myy'][1]))


D['good'] = good(D)


def candidates(df):
    """cluster good detections per (day, sign); require >=2 independent exposures."""
    out = []
    for (day, sg), g in df[df.good].groupby(['day', 'sign']):
        g = g.copy(); g['c'] = fof(g)
        for c, h in g.groupby('c'):
            nexp = h.expo.nunique()
            nind = (h.pix + '|' + h.filt).nunique()     # independent: other detector position or other filter (other ref)
            if nind < 2: continue
            out.append(dict(day=day, sign=sg, ra=h.ra.median(), dec=h.dec.median(), X=h.X.median(), Y=h.Y.median(),
                            nexp=nexp, nind=nind, npix=h.pix.nunique(), nfilt=h.filt.nunique(), filts=','.join(sorted(h.filt.unique())),
                            snmax=float(h.sn.abs().max()), snsum=float(np.sqrt((h.sn ** 2).sum())),
                            mag=float(h.mag.median()), fR=float(h.fR.median()), fI=float(h.fI.median()), rmax=float(h.rmax.max()),
                            eps=','.join(map(str, sorted(h.ep.unique()))), slots=','.join(sorted(h.slot.unique()))[:200]))
    return pd.DataFrame(out)


# ---- consistency within the epoch: same filter, other pointings minutes apart must also show the source
FOOT = json.load(open(os.path.join(OUT, '..', 'foot.json')))
sys.path.insert(0, os.path.dirname(__file__))
from nf_lc import inside


def consistency(Cdf, det):
    """for each cluster: exposures (same epoch(s), same filter) whose footprint contains the position but which have
    no detection of the same sign although the cluster S/N in that filter is >= 8 -> 'missing'."""
    miss, exp_n = [], []
    for _, c in Cdf.iterrows():
        eps = [int(e) for e in c.eps.split(',')]
        h = det[(det.day == c.day) & (det.sign == c.sign) & (np.hypot(det.X - c.X, det.Y - c.Y) < R_MATCH)]
        m = 0; n = 0
        for f, hf in h.groupby('filt'):
            if hf.sn.abs().max() < 8: continue
            got = set(hf.slot)
            for F_ in FOOT:
                if F_['ep'] in eps and F_['filt'] == f and len(F_['poly']) == 8 and inside(F_['poly'], c.ra, c.dec):
                    sl = f"p{F_['ptg']:02d}_{f}_d{F_['det']:02d}"
                    if not os.path.exists(f'{OUT}/meta_{sl}.json'): continue   # slot without reference epoch
                    n += 1
                    if sl not in got: m += 1
        miss.append(m); exp_n.append(n)
    Cdf['n_cover_strong'] = exp_n; Cdf['n_missing'] = miss
    return Cdf


sci = D[(D.run == 'sci') & (D.kind == 'sci')]
ctl = D[(D.run == 'sci') & (D.kind == 'ctl')]
C = candidates(sci); Cc = candidates(ctl)
if len(C): C = consistency(C, sci)
if len(Cc): Cc = consistency(Cc, ctl)
# fair comparison for the null test: science differences of the same day (11-06, eps 3/4) in the same slots
sci06 = sci[sci.ep.isin([3, 4])]
C06 = candidates(sci06)
print('science candidate clusters', len(C), ' control(14h)', len(Cc), ' science same day/slots (11-06)', len(C06))

# ---- 2) objects: merge clusters across days
if len(C):
    C['obj'] = fof(C, 0.4)
    O = C.groupby('obj').agg(ra=('ra', 'median'), dec=('dec', 'median'), ndays=('day', 'nunique'),
                             days_pos=('day', lambda s: ','.join(sorted(s[C.loc[s.index, 'sign'] > 0]))),
                             days_neg=('day', lambda s: ','.join(sorted(s[C.loc[s.index, 'sign'] < 0]))),
                             nexp=('nexp', 'sum'), npix=('npix', 'max'), nfilt=('nfilt', 'max'), snmax=('snmax', 'max'),
                             mag=('mag', 'min'), fR=('fR', 'median'), rmax=('rmax', 'max')).reset_index()
else:
    O = pd.DataFrame()
O.to_parquet(f'{RES}/objects.parquet'); C.to_parquet(f'{RES}/clusters.parquet'); Cc.to_parquet(f'{RES}/control_clusters.parquet')

# ---- 3) completeness through the whole chain (inj run grouped like science)
Ci = candidates(D[(D.run == 'inj') & (D.kind == 'sci')])
Fg = F.groupby('fid').agg(mag=('mag', 'first'), X=('X', 'first'), Y=('Y', 'first'), ep=('ep', 'first'),
                          nexp=('slot', 'nunique'), nind=('slot', lambda s_: s_.str.replace('_f\\d+', '', regex=True).nunique() + 0), filts=('filt', 'nunique')).reset_index()
Fg['day'] = Fg.ep.map(DAY)
rec = np.zeros(len(Fg), bool)
if len(Ci):
    Cip = Ci[Ci.sign > 0]
    for day, g in Fg.groupby('day'):
        c = Cip[Cip.day == day]
        if len(c) == 0: continue
        t = cKDTree(c[['X', 'Y']].values)
        d, _ = t.query(g[['X', 'Y']].values)
        rec[g.index] = d < R_MATCH
Fg['rec'] = rec
bins = np.arange(20.5, 27.0, 0.5)
comp = Fg[Fg.nexp >= 2].groupby(pd.cut(Fg[Fg.nexp >= 2].mag, bins), observed=False)['rec'].agg(['mean', 'size'])
comp1 = Fg.groupby(pd.cut(Fg.mag, bins), observed=False)['rec'].agg(['mean', 'size'])
single = F.groupby(pd.cut(F.mag, bins), observed=False)['hit'].agg(['mean', 'size'])
print(comp)
stats = dict(n_slots=nslots, n_det=int(len(D)), n_det_sci=int(len(sci)), cuts=cuts,
             n_clusters_sci=int(len(C)), n_clusters_ctl_14h=int(len(Cc)), n_clusters_sci_1106=int(len(C06)),
             n_objects=int(len(O)), sci_pos=int((C.sign > 0).sum()) if len(C) else 0, sci_neg=int((C.sign < 0).sum()) if len(C) else 0,
             ctl_pos=int((Cc.sign > 0).sum()) if len(Cc) else 0, ctl_neg=int((Cc.sign < 0).sum()) if len(Cc) else 0,
             completeness_ge2exp={str(k): [round(float(v['mean']), 3) if v['size'] else None, int(v['size'])] for k, v in comp.iterrows()},
             completeness_all_covered={str(k): [round(float(v['mean']), 3) if v['size'] else None, int(v['size'])] for k, v in comp1.iterrows()},
             single_exposure_5sigma={str(k): [round(float(v['mean']), 3) if v['size'] else None, int(v['size'])] for k, v in single.iterrows()},
             n_fakes_covered=int(len(Fg)), n_fakes_ge2exp=int((Fg.nexp >= 2).sum()))
json.dump(stats, open(f'{RES}/stats.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in stats.items() if 'compl' not in k and 'single' not in k}, indent=0))
