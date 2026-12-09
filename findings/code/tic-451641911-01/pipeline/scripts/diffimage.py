"""Difference imaging: which pixels lose light during the transits?

For every sector: download an 11x11-pixel TESScut cutout of the full-frame images,
and for every transit fit a straight line per pixel to the frames just before and
after it (excluding the transit) to predict the out-of-transit brightness during
the transit. Difference = predicted − observed (positive = light lost). Averaging
over transits gives the difference image; its flux-weighted centroid is compared
with the out-of-transit (direct) image centroid and with Gaia neighbours. Errors
come from bootstrapping the individual transits.

Usage: python diffimage.py <TIC> [signal_number]
Writes results/deep/TIC<tic>_diffimage.png and _diffimage.json
"""
import io
import json
import os
import sys
import urllib.parse
import urllib.request
import zipfile

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import deep  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402

CUT = os.path.join(WORK, "tesscut")
os.makedirs(CUT, exist_ok=True)
tic_id = int(sys.argv[1])
k = int(sys.argv[2]) if len(sys.argv) > 2 else 1
fit = json.load(open(os.path.join(RESULTS, "deep", f"TIC{tic_id}_s{k}_fit.json")))
P, T0, T14 = fit["P"]["median"], fit["t0_btjd"]["median"], fit["T14_h"]["median"] / 24
star = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID").loc[tic_id]
sectors = json.load(urllib.request.urlopen(
    f"https://mast.stsci.edu/tesscut/api/v0.1/sector?ra={star.ra}&dec={star.dec}&radius=0.001", timeout=60))["results"]


def cutout(sector, size=11):
    path = os.path.join(CUT, f"tic{tic_id}_s{int(sector):04d}_{size}px.fits")
    if not os.path.exists(path):
        q = urllib.parse.urlencode({"ra": star.ra, "dec": star.dec, "y": size, "x": size, "units": "px", "sector": int(sector)})
        blob = urllib.request.urlopen("https://mast.stsci.edu/tesscut/api/v0.1/astrocut?" + q, timeout=900).read()
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            name = [n for n in z.namelist() if n.endswith(".fits")][0]
            open(path, "wb").write(z.read(name))
    return path


def centroid(img, mask):
    yy, xx = np.indices(img.shape)
    w = np.where(mask, np.clip(img, 0, None), 0)
    return np.array([np.sum(w * xx) / np.sum(w), np.sum(w * yy) / np.sum(w)])


results, panels = [], []
for s in sectors:
    sec = int(s["sector"])
    try:
        path = cutout(sec)
    except Exception as e:
        print(f"S{sec}: cutout failed ({e})")
        continue
    with fits.open(path) as h:
        d = h[1].data
        wcs = WCS(h[2].header)
        t, flux, q = d["TIME"], d["FLUX"].astype(float), d["QUALITY"]
    good = (q == 0) & np.isfinite(t) & np.all(np.isfinite(flux), axis=(1, 2))
    t, flux = t[good], flux[good]
    if t.size < 100 or np.nanmedian(flux) == 0:
        print(f"S{sec}: no usable pixels (star off the detector?)")
        continue
    direct = np.nanmedian(flux, axis=0)
    ty, tx = np.unravel_index(np.nanargmax(direct[3:8, 3:8]), (5, 5))
    ty, tx = ty + 3, tx + 3                                  # brightest pixel near the centre = target
    ep = np.round((t - T0) / P)
    diffs, wts = [], []
    for e in np.unique(ep):
        tc = T0 + e * P
        intr = np.abs(t - tc) < 0.5 * T14
        side = (np.abs(t - tc) > 0.75 * T14) & (np.abs(t - tc) < 0.75 * T14 + 0.25)
        if intr.sum() < 2 or side.sum() < 6 or np.sum(side & (t < tc)) < 3 or np.sum(side & (t > tc)) < 3:
            continue
        A = np.vstack([np.ones(side.sum()), t[side] - tc]).T
        coef, *_ = np.linalg.lstsq(A, flux[side].reshape(side.sum(), -1), rcond=None)
        pred = (np.vstack([np.ones(intr.sum()), t[intr] - tc]).T @ coef).reshape(-1, *direct.shape)
        dimg = np.mean(pred - flux[intr], axis=0)
        resid = flux[side].reshape(side.sum(), -1) - A @ coef
        var = np.median(np.var(resid, axis=0)) / intr.sum()
        diffs.append(dimg)
        wts.append(1 / var)
    if len(diffs) < 2:
        print(f"S{sec}: fewer than 2 usable transits")
        continue
    diffs, wts = np.array(diffs), np.array(wts)
    dmean = np.average(diffs, axis=0, weights=wts)
    yy, xx = np.indices(direct.shape)
    mask = (xx - tx) ** 2 + (yy - ty) ** 2 <= 2.5 ** 2
    c_direct = centroid(direct, mask)
    c_diff = centroid(dmean, mask)
    rng = np.random.default_rng(sec)
    boots = []
    for _ in range(500):
        sel = rng.integers(0, len(diffs), len(diffs))
        try:
            boots.append(centroid(np.average(diffs[sel], axis=0, weights=wts[sel]), mask) - c_direct)
        except ZeroDivisionError:
            pass
    boots = np.array(boots)
    off = c_diff - c_direct
    err = np.nanstd(boots, axis=0)
    depth_pix = dmean[mask].sum() / direct[mask].sum()
    snr_img = dmean[mask].sum() / np.sqrt(np.sum(1 / wts) / len(wts) ** 2 * mask.sum()) if len(wts) else np.nan
    sig = float(np.hypot(*(off / err)))
    results.append({"sector": sec, "n_transits": int(len(diffs)), "offset_px": off.tolist(), "err_px": err.tolist(),
                    "offset_arcsec": float(np.hypot(*off) * 21.0), "err_arcsec": float(np.hypot(*err) * 21.0),
                    "sigma": sig, "depth_in_mask_ppm": float(depth_pix * 1e6)})
    panels.append((sec, direct, dmean, wcs, (tx, ty), c_direct, c_diff))
    print(f"S{sec}: {len(diffs)} transits; difference-image centroid offset from the star "
          f"{np.hypot(*off) * 21:.1f}\" ± {np.hypot(*err) * 21:.1f}\" ({sig:.1f}σ); depth in aperture {depth_pix * 1e6:.0f} ppm")

# combine sectors: inverse-variance weighted offset in arcsec (pixel axes differ per sector, so combine magnitudes conservatively)
if results:
    o = np.array([r["offset_arcsec"] for r in results]); e = np.array([max(r["err_arcsec"], 1e-3) for r in results])
    print(f"\nAll sectors: weighted mean |offset| {np.sum(o / e ** 2) / np.sum(1 / e ** 2):.1f}\" "
          f"(typical error {np.median(e):.1f}\"); sectors with offset > 3σ: {[r['sector'] for r in results if r['sigma'] > 3]}")

# neighbours to overplot
tab = deep.gaia_neighbours(star.ra, star.dec, radius_arcsec=150)
nb = tab[np.array(tab["phot_g_mean_mag"], float) < 19.5]

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from ph import plots  # noqa: E402,F401

n = len(panels)
if n:
    fig, axs = plt.subplots(2, n, figsize=(2.9 * n, 6.2), squeeze=False)
    for j, (sec, direct, dmean, wcs, (tx, ty), cd, cf) in enumerate(panels):
        for row, (img, title) in enumerate(((direct, f"S{sec} direct image"), (dmean, f"S{sec} light lost in transit"))):
            ax = axs[row, j]
            ax.imshow(img, origin="lower", cmap="Greys" if row == 0 else "Blues", interpolation="nearest")
            ax.grid(False)
            px, py = wcs.world_to_pixel_values(np.array(nb["ra"], float), np.array(nb["dec"], float))
            inside = (px > -0.5) & (px < img.shape[1] - 0.5) & (py > -0.5) & (py < img.shape[0] - 0.5)
            ax.plot(px[inside], py[inside], "o", ms=4, mfc="none", mec=plots.ORANGE, mew=1.0)
            ax.plot(*cd, "+", ms=12, color=plots.INK, mew=1.5)
            if row == 1:
                ax.plot(*cf, "x", ms=10, color=plots.ORANGE, mew=2)
            ax.set_title(title, fontsize=8.5)
            ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle(f"TIC {tic_id}: '+' = star (direct-image centroid), 'x' = where the transit light loss is centred, "
                 f"circles = Gaia stars G < 19.5", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(RESULTS, "deep", f"TIC{tic_id}_diffimage.png"), dpi=110)
json.dump(results, open(os.path.join(RESULTS, "deep", f"TIC{tic_id}_diffimage.json"), "w"), indent=1)
