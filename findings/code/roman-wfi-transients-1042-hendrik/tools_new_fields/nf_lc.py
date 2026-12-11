"""Stage 3: for candidate positions, local difference photometry in every exposure that covers the position
(all 10 epochs, 3 filters) and north-up before/after/difference stamps.
usage: nf_lc.py foot.json cands.json outdir
cands.json: [{"name":..,"ra":..,"dec":..}, ...]
Per slot (same pointing/filter/detector): 401x401 crops, aligned to the first epoch of the slot via WCS polynomial
plus a star-centroid offset measured in the crop, flux scale from bright stars in the crop.
Forced photometry: aperture r=3 px at the candidate position, local annulus background; difference flux relative to
every other epoch of the slot -> baseline chosen later (epochs without the source)."""
import sys, os, json, time, warnings
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
import diffpipe as dp
warnings.filterwarnings('ignore')

H = 200          # crop half size
STAMP = 80


def inside(poly, ra, dec):
    xs = np.array(poly[0::2]); ys = np.array(poly[1::2])
    xs = (xs - ra) * np.cos(np.radians(dec)); ys = ys - dec
    s = 0; n = len(xs)
    for i in range(n):
        x1, y1, x2, y2 = xs[i], ys[i], xs[(i + 1) % n], ys[(i + 1) % n]
        s += np.arctan2(x1 * y2 - x2 * y1, x1 * x2 + y1 * y2)
    return abs(s) > np.pi


def crop(a, x, y, h, fill=np.nan):
    X, Y = int(round(x)), int(round(y))
    c = np.full((2 * h + 1, 2 * h + 1), fill, np.float32)
    y0, y1, x0, x1 = max(0, Y - h), min(a.shape[0], Y + h + 1), max(0, X - h), min(a.shape[1], X + h + 1)
    if y1 > y0 and x1 > x0: c[y0 - (Y - h):y1 - (Y - h), x0 - (X - h):x1 - (X - h)] = a[y0:y1, x0:x1]
    return c, X - h, Y - h


def northup(img, ox, oy, w, ra, dec, size=STAMP):
    """img = crop whose pixel (0,0) is detector pixel (ox,oy) of wcs w."""
    s = 0.11 / 3600
    k = (np.arange(size) - size / 2 + 0.5) * s
    yy, xx = np.meshgrid(k[::-1], -k, indexing='ij')
    px, py = w.invert(ra + xx / np.cos(np.radians(dec)), dec + yy)
    return ndi.map_coordinates(np.nan_to_num(img), [np.asarray(py) - oy, np.asarray(px) - ox], order=1, cval=np.nan)


def phot(img, x, y, r=3.0, r1=6, r2=10):
    Y, X = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    R = np.hypot(X - x, Y - y)
    bg = np.nanmedian(img[(R > r1) & (R <= r2)])
    ap = R <= r
    return float(np.nansum(img[ap] - bg)), float(np.sqrt(ap.sum()) * 1.4826 * np.nanmedian(np.abs(img[(R > r1) & (R <= 25)] - bg)))


def do_slot(files, ra, dec):
    ims = []
    for f in sorted(files, key=lambda f: f['start']):
        o = dp.fetch(f['key']); o.update(f)
        o['bad'] = (o['dq'] & dp.BAD) > 0; del o['dq']
        x, y = o['wcs'].invert(ra, dec); o['xy'] = (float(x), float(y))
        ims.append(o)
    ref = ims[0]; rw = ref['wcs']
    rx, ry = ref['xy']
    big, bx, by = crop(ref['data'], rx, ry, 300)
    bbad, _, _ = crop(ref['bad'].astype(np.float32), rx, ry, 300, 1)
    bg0 = np.nanmedian(big); sig = dp.robust_sig(big)
    sx, sy = dp.find_stars(np.nan_to_num(big - bg0), bbad > 0, sig, nmax=60, lo=30, hi=300)
    rcx, rcy = dp.centroid(np.nan_to_num(big - bg0), sx, sy)
    rfl = dp.aper(np.nan_to_num(big - bg0), rcx, rcy, r=4)
    out = []
    Yg, Xg = np.mgrid[0:2 * H + 1, 0:2 * H + 1].astype(float)
    Xg += round(rx) - H; Yg += round(ry) - H      # ref detector coordinates of the output grid
    aligned = []
    for o in ims:
        if o is ref:
            a = crop(o['data'], rx, ry, H)[0]; b = crop(o['bad'].astype(np.float32), rx, ry, H, 1)[0] > 0
            dxy = (0.0, 0.0)
        else:
            mp = dp.mapping(rw, o['wcs'])
            # offset from stars
            px_, py_ = mp(rcx + bx, rcy + by)
            okp = np.isfinite(px_) & (px_ > 10) & (py_ > 10) & (px_ < 4078) & (py_ < 4078)
            if okp.sum() >= 3:
                mcx, mcy = dp.centroid(o['data'], np.round(px_[okp]).astype(int), np.round(py_[okp]).astype(int))
                dxy = (float(np.nanmedian(mcx - px_[okp])), float(np.nanmedian(mcy - py_[okp])))
                if not np.isfinite(dxy[0]): dxy = (0.0, 0.0)
            else:
                dxy = (0.0, 0.0)
            MX, MY = mp(Xg, Yg); MX = MX + dxy[0]; MY = MY + dxy[1]
            a = ndi.map_coordinates(np.where(o['bad'], 0, o['data']), [MY, MX], order=3, cval=np.nan)
            b = ndi.map_coordinates(o['bad'].astype(np.uint8), [MY, MX], order=0, cval=1) > 0
        a = a - np.nanmedian(np.where(b, np.nan, a))
        aligned.append(dict(a=a, b=b, o=o, dxy=dxy))
    # flux scale: bright stars within the crop (aperture ratio to ref)
    a0 = np.nan_to_num(aligned[0]['a'])
    s2x, s2y = dp.find_stars(a0, aligned[0]['b'], sig, nmax=40, lo=20, hi=300)
    c0x, c0y = dp.centroid(a0, s2x, s2y); f0 = dp.aper(a0, c0x, c0y, r=4)
    for al in aligned[1:]:
        f1 = dp.aper(np.nan_to_num(al['a']), c0x, c0y, r=4); rr = f0 / f1
        g = np.isfinite(rr) & (f0 > 0) & (f1 > 0)
        al['scale'] = float(np.median(rr[g])) if g.sum() >= 3 else 1.0
        al['a'] = al['a'] * al['scale']
    aligned[0]['scale'] = 1.0
    cx, cy = rx - (round(rx) - H), ry - (round(ry) - H)
    for i, al in enumerate(aligned):
        o = al['o']
        fd, ed = phot(np.where(al['b'], np.nan, al['a']), cx, cy)
        badc = bool(al['b'][int(round(cy)) - 2:int(round(cy)) + 3, int(round(cx)) - 2:int(round(cx)) + 3].any())
        out.append(dict(key=o['key'], ep=int(o['ep']), start=o['start'], filt=o['filt'], ptg=int(o['ptg']), det=int(o['det']),
                        x=o['xy'][0], y=o['xy'][1], flux_direct=fd, err=ed, zp=float(dp.ab_zp(o['conv'], o['pixar'])),
                        scale=al['scale'], dxy=al['dxy'], bad_near=badc))
    return out, aligned, (round(rx) - H, round(ry) - H, rw)


def main():
    foot = json.load(open(sys.argv[1])); cands = json.load(open(sys.argv[2])); OUT = sys.argv[3]; os.makedirs(OUT, exist_ok=True)
    for c in cands:
        fn = f"{OUT}/{c['name']}.json"
        if os.path.exists(fn): continue
        cov = [f for f in foot if len(f['poly']) == 8 and inside(f['poly'], c['ra'], c['dec'])]
        slots = {}
        for f in cov: slots.setdefault((f['ptg'], f['filt'], f['det']), []).append(f)
        res = []; st = {}
        for k, files in slots.items():
            try:
                r, al, (ox, oy, rw) = do_slot(files, c['ra'], c['dec'])
            except Exception as e:
                print(c['name'], k, 'ERR', repr(e), flush=True); continue
            for rr, a in zip(r, al):
                rr['slot'] = f'p{k[0]:02d}_{k[1]}_d{k[2]:02d}'
                st[f"{rr['slot']}|{rr['ep']}"] = northup(a['a'], ox, oy, rw, c['ra'], c['dec']).astype(np.float32)
                stb = northup(a['b'].astype(np.float32), ox, oy, rw, c['ra'], c['dec'])
                st[f"{rr['slot']}|{rr['ep']}|bad"] = (stb > 0.5)
            res += r
            print(c['name'], k, len(r), flush=True)
        np.savez_compressed(f"{OUT}/{c['name']}_stamps.npz", **st)
        json.dump(dict(cand=c, meas=res), open(fn, 'w'), indent=0)


if __name__ == '__main__':
    main()
