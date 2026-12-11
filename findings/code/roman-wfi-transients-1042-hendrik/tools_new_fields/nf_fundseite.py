"""Discovery-page images in the format of results/gifs (tools/build.py there):
  vn_<ID>.png  3 panels (reference | maximum | difference), 3x360 px + labels, same asinh stretch for the two image panels
  zr_<ID>.gif  time lapse of all observing days in one filter, date shown, 360x384
plus a 'fundseite' record (days observed / visible, first visible day, duration, filter).
Input: north-up 80x80 stamps (0.11"/px, 8.8" field, object at the centre) and photometry from nf_lc.py.
A day = all exposures of one observing epoch in the filter (epochs crossing midnight count once; 11-06 02h and 16h are one day); its image is the mean of the
stamps of all covering exposures, converted to uJy/px with each exposure's zero point.
'Visible' = |aperture difference flux vs. reference| / error >= 5 (aperture-corrected, r = 3 px, from the light-curve csv).
usage: nf_fundseite.py lcdir pngdir ID filt ref_eps(comma) out.json"""
import sys, json, io, datetime as dt
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont

LCD, PNG, OID, FILT = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
REFEP = [int(x) for x in sys.argv[5].split(',')]; OUTJ = sys.argv[6]
d = json.load(open(f'{LCD}/{OID}.json')); M = pd.DataFrame(d['meas']); Z = np.load(f'{LCD}/{OID}_stamps.npz')
RA0, DE0 = round(d['cand']['ra'], 5), round(d['cand']['dec'], 5)
DAYEP = {0: 0, 1: 1, 2: 2, 3: 3, 4: 3, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9}     # observing day = epoch; 11-06 02h+16h one day
M = M[(M.filt == FILT) & ~M.bad_near].copy(); M['dkey'] = M.ep.map(DAYEP)
M['day'] = M.groupby('dkey').start.transform('min').str[:10]
N = 80; C = N / 2
Y, X = np.mgrid[0:N, 0:N]; R = np.hypot(X - (C - 0.5), Y - (C - 0.5))

frames, days, nexp, eps_of_day = [], [], [], []
for day, g in M.groupby('day'):
    st = []
    for r in g.itertuples():
        a = Z[f'{r.slot}|{r.ep}'].astype(float).copy()
        a[Z[f'{r.slot}|{r.ep}|bad'] > 0.5] = np.nan     # bad mask was interpolated onto the stamp grid
        a = (a - np.nanmedian(a[R > 25])) * 10 ** (-0.4 * (r.zp - 23.9))      # uJy per pixel
        st.append(a)
    frames.append(np.nanmean(st, 0)); days.append(day); nexp.append(len(g)); eps_of_day.append(sorted(set(g.ep)))
F = np.array(frames); NF = len(F)
ddmm = lambda s: f'{s[8:10]}.{s[5:7]}.'
dates = [ddmm(s) for s in days]
ref_idx = [i for i in range(NF) if set(eps_of_day[i]) & set(REFEP)]
REF = np.nanmedian(F[ref_idx], 0)

# photometry per day from the light-curve csv (written by nf_png.py)
L = pd.read_csv(f'{PNG}/{OID}_lichtkurve.csv'); L = L[L.filt == FILT].copy()
L['day'] = L.ep.map(DAYEP).map(dict(zip(M.dkey, M.day)))
P = L.groupby('day').apply(lambda g: pd.Series(dict(f=np.average(g.dujy, weights=1 / g.edujy ** 2), e=1 / np.sqrt((1 / g.edujy ** 2).sum()))), include_groups=False)
refd = [days[i] for i in ref_idx]
f_ref = np.average(P.loc[refd, 'f'], weights=1 / P.loc[refd, 'e'] ** 2); e_ref = 1 / np.sqrt((1 / P.loc[refd, 'e'] ** 2).sum())
snr = [round(float((P.loc[s, 'f'] - f_ref) / np.hypot(P.loc[s, 'e'], e_ref)), 1) if s in P.index else None for s in days]
vis = [s is not None and abs(s) >= 5 and i not in ref_idx for i, s in enumerate(snr)]
best = max(range(NF), key=lambda i: abs(snr[i]) if snr[i] is not None and i not in ref_idx else -1)
left = max(ref_idx, key=lambda j: nexp[j])

# common asinh stretch (as in gifs/tools/build.py)
sig = 1.4826 * np.nanmedian(np.abs(F[:, R > 20] - np.nanmedian(F[:, R > 20])))
lo = -2 * sig; hi = max(np.nanpercentile(F, 99.7), np.nanmax(F[:, R <= 3])); A = 3 * sig
stretch = lambda a: np.clip(np.arcsinh((np.nan_to_num(a, nan=0.0) - lo) / A) / np.arcsinh((hi - lo) / A), 0, 1)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
fsm = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
BAR = 24; MK = (255, 210, 0)


def marker(dr, S):
    cx = cy = S / 2; gap = 5 * S / N; ln = 5 * S / N     # ~0.55" gap and tick
    dr.line([(cx, cy - gap - ln), (cx, cy - gap)], fill=MK, width=2); dr.line([(cx - gap - ln, cy), (cx - gap, cy)], fill=MK, width=2)


def render(i, levels, S=360):
    g = np.round(stretch(F[i]) * (levels - 1)) / (levels - 1)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((S, S), Image.BILINEAR).convert('RGB')
    cv = Image.new('RGB', (S, S + BAR), (0, 0, 0)); cv.paste(im, (0, 0)); dr = ImageDraw.Draw(cv); marker(dr, S)
    t = f'{i + 1}/{NF}'; tw = dr.textlength(t, font=font)
    dr.text((S - tw - 6, 4), t, fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
    dr.text((6, S + 3), f'{dates[i]}  {FILT.upper()}   N oben, O links, 8.8″ Feld', fill=(255, 255, 255), font=font)
    return cv


pal = []
for k in range(248): v = round(k * 255 / 247); pal += [v, v, v]
pal += list(MK) + [255, 255, 255] + [0, 0, 0] * 6
PIMG = Image.new('P', (1, 1)); PIMG.putpalette(pal)
ims = [render(i, 256).quantize(palette=PIMG, dither=Image.Dither.NONE) for i in range(NF)]
dur = [700] * NF; dur[-1] = 1500
ims[0].save(f'{PNG}/zr_{OID}.gif', save_all=True, append_images=ims[1:], duration=dur, loop=0, optimize=False, disposal=1)

# vn panel
S = 360
def tile(a, lab, sub):
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((S, S), Image.BILINEAR).convert('RGB')
    c = Image.new('RGB', (S, S + 44), (0, 0, 0)); c.paste(im, (0, 0)); dr = ImageDraw.Draw(c); marker(dr, S)
    dr.text((6, S + 3), lab, fill=(255, 255, 255), font=font); dr.text((6, S + 23), sub, fill=(200, 200, 200), font=fsm)
    return c
dd = F[best] - REF; dm = max(np.nanmax(np.abs(dd[R <= 3])), 5 * sig)
dimg = np.clip(0.5 + np.nan_to_num(dd) / (2 * dm), 0, 1)
reft = dates[ref_idx[0]] if len(ref_idx) == 1 else f'Median {len(ref_idx)} Tage {dates[ref_idx[0]]}–{dates[ref_idx[-1]]}'
lt = 'Referenz (schwächster Zustand)' if days[left] > days[best] else 'ohne neuen Punkt / Ruhezustand'
t1 = tile(stretch(F[left]), f'{dates[left]} {FILT.upper()}: {lt}', f'n={nexp[left]} Belichtungen')
t2 = tile(stretch(F[best]), f'{dates[best]} {FILT.upper()}: max. |S/N| {abs(snr[best])}', f'n={nexp[best]} Belichtungen')
t3 = tile(dimg, f'Differenz {dates[best]} − Referenz', f'Referenz: {reft}')
W = Image.new('RGB', (3 * S + 16, S + 44 + 30), (20, 20, 20)); W.paste(t1, (0, 30)); W.paste(t2, (S + 8, 30)); W.paste(t3, (2 * S + 16, 30))
ImageDraw.Draw(W).text((6, 6), f'{OID}  RA {RA0} Dec {DE0}   Nord oben, Ost links, Feld 8.8″, Markierung = Position', fill=(255, 255, 255), font=font)
W.save(f'{PNG}/vn_{OID}.png', optimize=True)

D = lambda s: dt.date.fromisoformat(s)
vi = [i for i in range(NF) if vis[i]]
rec = dict(filter=FILT.upper(), aufnahmetage_gesamt=NF, tage_sichtbar=len(vi), erster_tag_sichtbar=dates[vi[0]] + days[vi[0]][:4] if vi else None,
           letzter_tag_sichtbar=dates[vi[-1]] + days[vi[-1]][:4] if vi else None,
           dauer_tage=(D(days[vi[-1]]) - D(days[vi[0]])).days if vi else 0, beobachtet_tage=(D(days[-1]) - D(days[0])).days,
           referenz=[dates[j] for j in ref_idx], daten=dates, snr_diff=snr, belichtungen=nexp,
           sichtbar_kriterium='|Differenzfluss zur Referenz| / Fehler >= 5 (Apertur r=3 px)',
           vn=f'png/vn_{OID}.png', zr=f'png/zr_{OID}.gif', vn_links=dates[left], vn_mitte=dates[best])
try: allrec = json.load(open(OUTJ))
except FileNotFoundError: allrec = {}
allrec[OID] = rec; json.dump(allrec, open(OUTJ, 'w'), indent=1, ensure_ascii=False)
print(OID, json.dumps({k: rec[k] for k in ('aufnahmetage_gesamt', 'tage_sichtbar', 'erster_tag_sichtbar', 'dauer_tage', 'daten', 'snr_diff', 'belichtungen')}, ensure_ascii=False))
