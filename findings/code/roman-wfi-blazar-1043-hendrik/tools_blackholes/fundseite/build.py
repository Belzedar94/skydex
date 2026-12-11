"""build.py CID : resample exposures per day, median frames, photometry, GIF + sheet."""
import json, sys, os, collections, numpy as np, rio, warnings, io
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import map_coordinates
from PIL import Image, ImageDraw, ImageFont
warnings.filterwarnings('ignore')
CID = sys.argv[1]
OID = os.environ.get('OUTID') or CID
OUT = os.environ.get('OUTDIR') or './roman-scan/time/results/gifs'; os.makedirs(OUT, exist_ok=True)
WORK = './work/vn/work'; CUT = WORK + '/cuts'; os.makedirs(CUT, exist_ok=True)
C = {'AGN':(294.79814,46.38084),'F':(268.43777,64.89494),'G':(267.90123,64.85345),'D':(263.03982,73.05540),'E':(263.74868,72.99875),
     'C':(140.68692,27.09360),'A':(58.33089,-49.66409),'B':(58.92129,-49.44007)}
RA0, DE0 = C[CID]
SC = 0.055; N = 145; H = (N - 1) / 2
cov = [r for r in json.load(open(WORK + '/coverage.json')) if r['cid'] == CID]
# filter choice: most distinct days; tie -> f158, f106, then others
days = collections.defaultdict(set)
for r in cov: days[r['filt']].add(r['start'][:10])
pref = ['f158', 'f106']
nexp = collections.Counter(r['filt'] for r in cov)
filt = os.environ.get('FILT') or sorted(days, key=lambda f: (-len(days[f]), pref.index(f) if f in pref else 9, -nexp[f], f))[0]
sel = sorted([r for r in cov if r['filt'] == filt], key=lambda r: r['start'])
print(CID, 'filter', filt, {f: len(v) for f, v in days.items()}, len(sel), 'exposures', flush=True)

# sky grid: north up, east left
c_ = np.arange(N); X, Y = np.meshgrid(c_, c_)
xi = np.radians(-(X - H) * SC / 3600); eta = np.radians((H - Y) * SC / 3600)
a0, d0 = np.radians(RA0), np.radians(DE0)
rho = np.hypot(xi, eta); cc = np.arctan(rho)
with np.errstate(invalid='ignore', divide='ignore'):
    dec = np.arcsin(np.cos(cc) * np.sin(d0) + np.where(rho > 0, eta * np.sin(cc) * np.cos(d0) / rho, 0))
    ra = a0 + np.arctan2(xi * np.sin(cc), rho * np.cos(d0) * np.cos(cc) - eta * np.sin(d0) * np.sin(cc))
GRA, GDE = np.degrees(ra), np.degrees(dec)

def resample(r):
    fn = f"{CUT}/{CID}_{r['key'].split('/')[-1][:-5]}.npz"
    if os.path.exists(fn):
        z = np.load(fn); return z['im'], float(z['ps'])
    h = rio.header(r['key']); w = h['wcs']
    gx, gy = w.invert(GRA.ravel(), GDE.ravel()); gx = np.asarray(gx).reshape(N, N); gy = np.asarray(gy).reshape(N, N)
    d, q = rio.data_dq(r['key'], h)
    x0, y0 = int(np.nanmin(gx)) - 3, int(np.nanmin(gy)) - 3; x1, y1 = int(np.nanmax(gx)) + 4, int(np.nanmax(gy)) + 4
    X0, Y0 = max(x0, 0), max(y0, 0); X1, Y1 = min(x1, 4088), min(y1, 4088)
    sub = np.full((y1 - y0, x1 - x0), np.nan, np.float32)
    s = d[Y0:Y1, X0:X1].astype(np.float32).copy(); s[q[Y0:Y1, X0:X1] != 0] = np.nan
    sub[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] = s
    im = map_coordinates(sub, [gy - y0, gx - x0], order=1, cval=np.nan, mode='constant').astype(np.float32)
    xc, yc = r['x'], r['y']
    p1 = np.array(w(xc, yc)); p2 = np.array(w(xc + 1, yc))
    ps = np.hypot((p2[0] - p1[0]) * np.cos(np.radians(DE0)), p2[1] - p1[1]) * 3600
    np.savez_compressed(fn, im=im, ps=ps)
    return im, ps

with ThreadPoolExecutor(4) as ex: res = list(ex.map(resample, sel))
PS = float(np.median([p for _, p in res]))
byday = collections.OrderedDict()
for r, (im, ps) in zip(sel, res): byday.setdefault(r['start'][:10], []).append((r, im))
frames, info = [], []
for day, lst in byday.items():
    stack = np.array([im - np.nanmedian(im) for _, im in lst])
    fr = np.nanmedian(stack, axis=0)
    frames.append(fr)
    info.append(dict(day=day, n_exp=len(lst), visits=sorted(set(r['visit'] for r, _ in lst)),
                     dets=sorted(set(r['det'] for r, _ in lst)), nan_frac=float(np.isnan(fr).mean())))
F = np.array(frames)
RAP = 3 * PS / SC  # aperture radius in grid px (3 original px)
R = np.hypot(X - H, Y - H); AP = R <= RAP
# frames without valid data in the aperture are defective for this purpose -> dropped, reported
defekt = [info[i]['day'] for i in range(len(F)) if np.isfinite(F[i][AP]).mean() < 0.8]
keep = [i for i in range(len(F)) if info[i]['day'] not in defekt]
F = F[keep]; info = [info[i] for i in keep]; NF = len(F)

def phot(diff):
    f = np.nansum(diff[AP]) if np.isfinite(diff[AP]).mean() > 0.8 else np.nan
    sums = []
    st = int(2 * RAP + 1)
    for cy in np.arange(RAP + 1, N - RAP - 1, st):
        for cx in np.arange(RAP + 1, N - RAP - 1, st):
            if np.hypot(cx - H, cy - H) < 3 * RAP: continue
            m = np.hypot(X - cx, Y - cy) <= RAP
            v = diff[m]
            if np.isfinite(v).all(): sums.append(v.sum())
    sums = np.array(sums)
    sig = 1.4826 * np.median(np.abs(sums - np.median(sums))) if len(sums) > 5 else np.nan
    return f, sig, len(sums)

def all_snr(ref):
    out = []
    for fr in F:
        f, s, n = phot(fr - ref); out.append((f, s, n, f / s if s > 0 else np.nan))
    return out
# reference: leading frames without source; iterate until stable
ref_idx = [0]
for it in range(10):
    ph = all_snr(np.nanmedian(F[ref_idx], axis=0))
    lead = [0]
    for i in range(1, NF):
        if ph[i][3] < 5: lead.append(i)
        else: break
    # drop from the reference any frame that itself shows the source vs. the others
    if lead == ref_idx: break
    ref_idx = lead
REF = np.nanmedian(F[ref_idx], axis=0)
snr = [round(float(p[3]), 1) if np.isfinite(p[3]) else None for p in ph]
# direct (non-difference) aperture S/N on each frame, background from annulus
ANN = (R > 2 * RAP) & (R <= 3.5 * RAP)
dir_ = []
for fr in F:
    b = np.nanmedian(fr[ANN]); f, s, n = phot(fr - b); dir_.append(round(float(f / s), 1) if s > 0 and np.isfinite(f) else None)
snr_basis = ['diff'] * NF
if ref_idx == [0] and dir_[0] is not None and dir_[0] >= 5:
    snr[0] = dir_[0]; snr_basis[0] = 'direkt (Frame ist selbst die Referenz)'
vis = [s is not None and s >= 5 for s in snr]
ddmm = lambda d: f"{d[8:10]}.{d[5:7]}."
dates = [ddmm(i['day']) for i in info]

# ---------- rendering ----------
allv = F[np.isfinite(F)]
sig = 1.4826 * np.median(np.abs(allv - np.median(allv)))
lo = -2 * sig
# top level: brightest pixel near the object over all frames or 99.7 percentile, whichever larger
core = F[:, (R <= RAP)]
hi = max(np.nanpercentile(allv, 99.7), np.nanmax(core) if np.isfinite(core).any() else 0)
A = 3 * sig
def stretch(a):
    v = np.arcsinh((np.nan_to_num(a, nan=0.0) - lo) / A) / np.arcsinh((hi - lo) / A)
    return np.clip(v, 0, 1)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
fsm = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
BAR = 24; MK = (255, 210, 0)
def render(i, levels, S):
    g = stretch(F[i])
    g = np.round(g * (levels - 1)) / (levels - 1)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((S, S), Image.BILINEAR).convert('RGB')
    canvas = Image.new('RGB', (S, S + BAR), (0, 0, 0)); canvas.paste(im, (0, 0))
    dr = ImageDraw.Draw(canvas)
    cx = cy = (H + 0.5) * S / N
    gap = 9 * S / N; ln = 10 * S / N   # ~0.5" gap, 0.55" tick
    dr.line([(cx, cy - gap - ln), (cx, cy - gap)], fill=MK, width=2)
    dr.line([(cx - gap - ln, cy), (cx - gap, cy)], fill=MK, width=2)
    t = f'{i + 1}/{NF}'; tw = dr.textlength(t, font=font)
    dr.text((S - tw - 6, 4), t, fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
    dr.text((6, S + 3), f'{dates[i]}  {filt.upper()}   N oben, O links, 8″ Feld', fill=(255, 255, 255), font=font)
    return canvas
pal = []
for k in range(248): v = round(k * 255 / 247); pal += [v, v, v]
pal += list(MK) + [255, 255, 255] + [0, 0, 0] * 6
PIMG = Image.new('P', (1, 1)); PIMG.putpalette(pal)
def make_gif(levels, S):
    ims = [render(i, levels, S).quantize(palette=PIMG, dither=Image.Dither.NONE) for i in range(NF)]
    dur = [700] * NF; dur[-1] = 1500
    bio = io.BytesIO()
    ims[0].save(bio, 'GIF', save_all=True, append_images=ims[1:], duration=dur, loop=0, optimize=False, disposal=1)
    return bio.getvalue()
done = False
for S, levels in [(360,256),(360,128),(360,64),(330,64),(300,64),(360,32),(330,32),(300,32),(360,16),(270,32),(270,16),(240,16)]:
    data = make_gif(levels, S)
    if len(data) < 500_000: break
open(f'{OUT}/{OID}.gif', 'wb').write(data)
print('gif', len(data), 'bytes, levels', levels, 'px', S)

# contact sheet: row1 frames, row2 difference images
T = 150
dmax = max(5 * sig, np.nanpercentile(np.abs(F - REF), 99.9))
cols = NF; sheet = Image.new('RGB', (cols * (T + 4) + 4, 2 * (T + 30) + 40), (25, 25, 25))
dr = ImageDraw.Draw(sheet)
dr.text((6, 4), f'{CID}  RA {RA0} Dec {DE0}  {filt.upper()}  oben: Tagesmedian (gemeinsame asinh-Streckung), unten: Differenz zur Referenz ({", ".join(dates[j] for j in ref_idx)}), Kreis-r=3px orig.',
        fill=(230, 230, 230), font=fsm)
for i in range(NF):
    x = 4 + i * (T + 4)
    a = Image.fromarray((stretch(F[i]) * 255).astype(np.uint8)).resize((T, T), Image.BILINEAR).convert('RGB')
    dd = np.clip(0.5 + (np.nan_to_num(F[i] - REF)) / (2 * dmax), 0, 1)
    b = Image.fromarray((dd * 255).astype(np.uint8)).resize((T, T), Image.BILINEAR).convert('RGB')
    sheet.paste(a, (x, 24)); sheet.paste(b, (x, 24 + T + 30))
    c = (H + 0.5) * T / N; rr = RAP * T / N
    for yy in (24, 24 + T + 30):
        ImageDraw.Draw(sheet).ellipse((x + c - rr, yy + c - rr, x + c + rr, yy + c + rr), outline=(255, 80, 80))
    dr.text((x + 2, 24 + T + 2), f"{dates[i]} n={info[i]['n_exp']}", fill=(255, 255, 255), font=fsm)
    s = snr[i]; col = (120, 255, 120) if vis[i] else (200, 200, 200)
    dr.text((x + 2, 24 + 2 * T + 32), f"S/N={s}" + (" (direkt)" if snr_basis[i] != 'diff' else ""), fill=col, font=fsm)
sheet.save(f'{OUT}/sheet_{OID}.png', optimize=True)

vi = [i for i in range(NF) if vis[i]]
import datetime as dt
D = lambda s: dt.date.fromisoformat(s)
rec = dict(id=OID, ra=RA0, dec=DE0, gif=f'{OID}.gif', sheet=f'sheet_{OID}.png', filter=filt, frames=NF, frames_sichtbar=len(vi),
           erste_sichtbar=dates[vi[0]] if vi else None, letzte_sichtbar=dates[vi[-1]] if vi else None,
           zeitraum_tage=(D(info[vi[-1]]['day']) - D(info[vi[0]]['day'])).days if vi else 0,
           beobachtet_tage=(D(info[-1]['day']) - D(info[0]['day'])).days,
           verschwunden=bool(vi) and not vis[-1], daten=dates, snr=snr,
           fluss_ap=[round(float(p[0]), 4) for p in ph], rauschen_ap=[round(float(p[1]), 4) for p in ph],
           referenz=[dates[j] for j in ref_idx], snr_direkt=dir_, snr_basis=snr_basis, belichtungen=[i['n_exp'] for i in info],
           visits=[i['visits'] for i in info], detektoren=[i['dets'] for i in info],
           nan_anteil=[round(i['nan_frac'], 3) for i in info], defekt_weggelassen=[ddmm(d) for d in defekt], pixscale_orig=round(PS, 4), ap_radius_gridpx=round(RAP, 2),
           filter_tage={f: len(v) for f, v in sorted(days.items())}, gif_bytes=len(data), graustufen=levels, gif_px=S)
json.dump(rec, open(f'{WORK}/rec_{OID}.json', 'w'), indent=1)
print(json.dumps({k: rec[k] for k in ('filter', 'frames', 'daten', 'snr', 'belichtungen', 'referenz', 'nan_anteil')}))

# ---------- vorher/nachher panel ----------
if os.environ.get('VN'):
    di = [i for i in range(NF) if snr_basis[i] == 'diff' and snr[i] is not None]
    best = max(di, key=lambda i: snr[i]) if di else NF - 1
    cand = [j for j in ref_idx if j != best] or [0]
    left = max(cand, key=lambda j: info[j]['n_exp'])
    P = 360
    def tile(a, lab, sub):
        im = Image.fromarray((a * 255).astype(np.uint8)).resize((P, P), Image.BILINEAR).convert('RGB')
        c = Image.new('RGB', (P, P + 44), (0, 0, 0)); c.paste(im, (0, 0)); d = ImageDraw.Draw(c)
        cx = cy = (H + 0.5) * P / N; gap = 9 * P / N; ln = 10 * P / N
        d.line([(cx, cy - gap - ln), (cx, cy - gap)], fill=MK, width=2); d.line([(cx - gap - ln, cy), (cx - gap, cy)], fill=MK, width=2)
        d.text((6, P + 3), lab, fill=(255, 255, 255), font=font); d.text((6, P + 23), sub, fill=(200, 200, 200), font=fsm)
        return c
    # local stretch on the two frames around the object (inner 4")
    inner = R <= 36
    vv = np.concatenate([F[left][inner], F[best][inner]]); vv = vv[np.isfinite(vv)]
    lo2 = -2 * sig; hi2 = max(np.nanmax(F[best][R <= RAP]), np.percentile(vv, 99.5)); A2 = 2 * sig
    st2 = lambda a: np.clip(np.arcsinh((np.nan_to_num(a, nan=0) - lo2) / A2) / np.arcsinh((hi2 - lo2) / A2), 0, 1)
    dd = F[best] - REF; dm = max(np.nanmax(dd[R <= RAP]), 5 * sig)
    dimg = np.clip(0.5 + np.nan_to_num(dd) / (2 * dm), 0, 1)
    lt = os.environ.get('LEFTLBL') or ('ohne neuen Punkt' if snr_basis[left] == 'diff' and (snr[left] is None or snr[left] < 5) else 'Punkt schon da (frühester Tag)')
    t1 = tile(st2(F[left]), f'{dates[left]} {filt.upper()}: {lt}', f"n={info[left]['n_exp']} Belichtungen")
    t2 = tile(st2(F[best]), f'{dates[best]} {filt.upper()}: max. S/N {snr[best]}', f"n={info[best]['n_exp']} Belichtungen")
    t3 = tile(dimg, f'Differenz {dates[best]} − Referenz', 'Referenz: ' + (dates[ref_idx[0]] if len(ref_idx) == 1 else f'Median {len(ref_idx)} Tage {dates[ref_idx[0]]}–{dates[ref_idx[-1]]}'))
    W = Image.new('RGB', (3 * P + 16, P + 44 + 30), (20, 20, 20)); W.paste(t1, (0, 30)); W.paste(t2, (P + 8, 30)); W.paste(t3, (2 * P + 16, 30))
    ImageDraw.Draw(W).text((6, 6), f'{OID}  RA {RA0} Dec {DE0}   Nord oben, Ost links, Feld 8″, Markierung = Position', fill=(255, 255, 255), font=font)
    W.save(f'{OUT}/vn_{OID}.png', optimize=True)
    rec['vn'] = f'vn_{OID}.png'; rec['vn_links'] = dates[left]; rec['vn_rechts'] = dates[best]
    json.dump(rec, open(f'{WORK}/rec_{OID}.json', 'w'), indent=1)
