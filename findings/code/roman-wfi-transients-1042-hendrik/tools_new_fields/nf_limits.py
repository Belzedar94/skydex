"""Area with >=2 epochs (union of cal footprints of slots that were differenced) and the difference magnitude at
which the median single-exposure S/N of injected sources reaches 5 and 12, per filter. usage: nf_limits.py outdir foot.json out.json"""
import sys, glob, json, os
import numpy as np, pandas as pd
from matplotlib.path import Path
OUT, FOOT = sys.argv[1], json.load(open(sys.argv[2]))
slots = {os.path.basename(f)[5:-5] for f in glob.glob(f'{OUT}/meta_*.json')}
polys = [F for F in FOOT if len(F['poly']) == 8 and f"p{F['ptg']:02d}_{F['filt']}_d{F['det']:02d}" in slots]
dec0 = 64.6; ra0 = 268.0; c = np.cos(np.radians(dec0))
g = np.mgrid[-1.2:1.2:0.002, -1.2:1.2:0.002].reshape(2, -1).T          # deg, tangent-ish (x=dRA*cos, y=dDec)
inside = np.zeros(len(g), bool)
for F in polys:
    p = np.array(F['poly']).reshape(4, 2); xy = np.c_[(p[:, 0] - ra0) * c, p[:, 1] - dec0]
    inside |= Path(xy).contains_points(g)
area = inside.sum() * 0.002 ** 2
res = dict(area_deg2_ge2epochs=round(float(area), 4), n_slots=len(slots))
fk = pd.concat([pd.read_parquet(f) for f in glob.glob(f'{OUT}/fk_*.parquet')])
fakes = pd.DataFrame(json.load(open(f'{OUT}/fakes.json'))).set_index('fid')
fk = fk.merge(fakes[['mag']], left_on='fid', right_index=True)
for f, h in fk.groupby('filt'):
    b = h.groupby(pd.cut(h.mag, np.arange(20.5, 27.01, 0.25)), observed=True).snmax.median()
    mids = np.array([i.mid for i in b.index]); v = b.values
    def at(s):
        j = np.where(v < s)[0]
        if not len(j) or j[0] == 0: return None
        k = j[0]   # first bin below s; interpolate linearly between bins k-1 and k
        return round(float(np.interp(s, [v[k], v[k - 1]], [mids[k], mids[k - 1]])), 2)
    res[f'{f}_mag_at_median_SN5'] = at(5); res[f'{f}_mag_at_median_SN12'] = at(12)
print(res); json.dump(res, open(sys.argv[3], 'w'), indent=1)
