"""Stage 4: PNG stamps (before | after | difference, north up, east left) and light curve for one candidate.
usage: nf_png.py lcdir name outpng_prefix baseline_eps(comma) peak_ep [slot]
Baseline = epochs in which the candidate is absent (from the difference detections); per slot the baseline image is
the mean of its baseline epochs, the light curve is flux - baseline (aperture r=3 px, aperture-corrected)."""
import sys, json, os
import numpy as np, pandas as pd
from PIL import Image, ImageDraw
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

APCOR = {'f062': 0.73, 'f146': 0.65, 'f184': 0.64}   # fraction of total flux in r=3 px (empirical PSF, +-0.05)
COL = {'f062': '#1f6fd1', 'f146': '#2a9d4b', 'f184': '#c0392b'}
LCD, name, pref = sys.argv[1], sys.argv[2], sys.argv[3]
base = [int(x) for x in sys.argv[4].split(',')]; peak = int(sys.argv[5]); want = sys.argv[6] if len(sys.argv) > 6 else None
d = json.load(open(f'{LCD}/{name}.json')); M = pd.DataFrame(d['meas']); Z = np.load(f'{LCD}/{name}_stamps.npz')
M['date'] = pd.to_datetime(M.start)
M['ujy_per_dn'] = 0.0
# zero point -> microJansky: m = zp - 2.5 log10(DN/s); 1 uJy <-> 23.9 AB
M['ujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.flux_direct / M.filt.map(APCOR)
M['eujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.err / M.filt.map(APCOR)
rows = []
for s, g in M.groupby('slot'):
    b = g[g.ep.isin(base) & ~g.bad_near]
    if len(b) == 0:   # slot without baseline epoch: filter-wide baseline from the other slots (marked in csv)
        b = M[(M.filt == g.filt.iloc[0]) & M.ep.isin(base) & ~M.bad_near]
        if len(b) == 0: continue
        g = g.assign(base_from='filter')
    else:
        g = g.assign(base_from='slot')
    g = g.copy(); g['dujy'] = g.ujy - b.ujy.mean(); g['edujy'] = np.hypot(g.eujy, b.eujy.mean() / np.sqrt(len(b)))
    g['is_base'] = g.ep.isin(base)
    rows.append(g)
L = pd.concat(rows) if rows else M.assign(dujy=np.nan, edujy=np.nan, is_base=False)
L = L[~L.bad_near]
L.drop(columns=['dxy']).to_csv(f'{pref}_lichtkurve.csv', index=False)

# light curve plot
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=110)
for f, g in L.groupby('filt'):
    ax.errorbar(g.date, g.dujy, g.edujy, fmt='o', ms=4, color=COL[f], label=f.upper(), alpha=0.85)
ax.axhline(0, color='gray', lw=0.6)
ax.set_ylabel('Differenzfluss [µJy] (r=3 px, aperturkorr.)'); ax.legend(fontsize=8, frameon=False)
ax.set_title(f"{d['cand']['name']}  RA {d['cand']['ra']:.5f}  Dec {d['cand']['dec']:+.5f}", fontsize=9)
fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(f'{pref}_lichtkurve.png'); plt.close(fig)

# stamps: choose slot with both peak epoch and a baseline epoch, prefer requested / most epochs
cands = []
for s, g in M.groupby('slot'):
    if peak in g.ep.values and any(e in g.ep.values for e in base):
        cands.append((s != want, -len(g), s))
if cands:
    s = sorted(cands)[0][2]
    g = M[M.slot == s]
    bimg = np.nanmean([Z[f'{s}|{e}'] for e in g.ep if e in base], 0)
    aimg = Z[f'{s}|{peak}']; dimg = aimg - bimg
    def date(e): return str(g[g.ep == e].date.iloc[0])[:10]
    bdates = ', '.join(sorted({date(e) for e in g.ep if e in base}))
    v = np.concatenate([bimg[np.isfinite(bimg)], aimg[np.isfinite(aimg)]])
    med = np.median(v); sd = 1.4826 * np.median(np.abs(v - med)) + 1e-6
    def toim(a, lo, hi, txt, asinh=True):
        x = np.nan_to_num(a, nan=med)
        y = np.arcsinh((x - lo) / (3 * sd)) / np.arcsinh((hi - lo) / (3 * sd)) if asinh else (x - lo) / (hi - lo)
        im = Image.fromarray((np.clip(y, 0, 1) * 255).astype(np.uint8)).resize((400, 400), Image.NEAREST).convert('RGB')
        dr = ImageDraw.Draw(im); dr.ellipse((180, 180, 220, 220), outline=(255, 80, 80))
        dr.text((5, 386), txt, fill=(255, 255, 140))
        return im
    hi = np.nanpercentile(v, 99.7)
    ims = [toim(bimg, med - 2 * sd, hi, f'vorher {bdates}'), toim(aimg, med - 2 * sd, hi, f'nachher {date(peak)}'),
           toim(dimg, -6 * sd, 6 * sd, f'Differenz', asinh=False)]
    W = Image.new('RGB', (3 * 400 + 8, 400), (0, 0, 0))
    for i, im in enumerate(ims): W.paste(im, (i * 404, 0))
    dr = ImageDraw.Draw(W); dr.text((5, 3), f"{s.split('_')[1].upper()}  N oben, O links, 8.8\"", fill=(200, 200, 200))
    W.save(f'{pref}_stempel.png')
    print('stamp slot', s)
print(L.groupby(['filt', 'ep']).dujy.mean().round(2).unstack(0).to_string())
