import os
#!/usr/bin/env python3
"""Wave-2 W2-1, stage 1: aperture photometry of LHS 1140 b Eclipse 3 (jw12498003001)
directly from the 12 MIRI F1500W SUB256 calints segments.

Steps
  1. Load every segment, keep an 85x85 cutout around the star (SCI, DQ), BJD_TDB mid-times.
  2. DQ DO_NOT_USE pixels -> NaN.
  3. Temporal outlier (cosmic ray / bad pixel) clipping: per pixel, running median over 21
     integrations; points > 5 sigma (MAD-based) from it are replaced by the running median.
     Pixels still NaN (persistently bad) are filled with the mean of their valid 8-neighbours.
  4. Per integration: sky from a sigma-clipped median of several annuli, iterated
     flux-weighted centroid (r<5 px), second-moment PSF widths, exact (10x oversampled)
     circular aperture sums for several radii, both centroid-tracked and fixed-centre.
Writes results/wave2_lhs1140b_eclipse3_phot.npz
"""
from __future__ import annotations

import glob
import json
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter

ROOT = Path(os.environ.get("EXO_ROOT", Path(__file__).resolve().parent))
RAW = ROOT / "data/lane10_frontier2026/rocky_worlds_ddt/mast_raw"
OUT = ROOT / "results/wave2_lhs1140b_eclipse3_phot.npz"

HALF = 42  # cutout half-size
RADII = np.array([3.0, 4.0, 5.0, 5.694402, 6.0, 7.0, 8.0, 10.0])  # 5.694 = STScI tso3 radius
ANNULI = [(8.62966, 11.451971), (12.0, 20.0), (20.0, 35.0)]  # first = STScI tso3 annulus
OVERS = 10
SUB = 13  # half-size of aperture sub-cutout (covers r<=10 +- 1.5 px of centroid jitter)


def load_cube():
    files = sorted(glob.glob(str(RAW / "jw12498003001_03101_00001-seg*_mirimage_calints.fits")))
    assert len(files) == 12, files
    sci_l, dq_l, t_l, intn = [], [], [], []
    hdr0 = None
    for fn in files:
        with fits.open(fn, memmap=False) as h:
            if hdr0 is None:
                hdr0 = dict(h[0].header)
                im = np.nanmedian(h["SCI"].data[5:40], axis=0)
                im = np.nan_to_num(im, nan=0.0)
                yy, xx = np.mgrid[:256, :256]
                core = np.hypot(yy - 128, xx - 128) < 30
                cy, cx = np.unravel_index(np.argmax(np.where(core, im, -np.inf)), im.shape)
            s = h["SCI"].data[:, cy - HALF:cy + HALF + 1, cx - HALF:cx + HALF + 1].astype(np.float64)
            d = h["DQ"].data[:, cy - HALF:cy + HALF + 1, cx - HALF:cx + HALF + 1]
            it = h["INT_TIMES"].data
            n0, n1 = h[0].header["INTSTART"], h[0].header["INTEND"]
            sel = (it["integration_number"] >= n0) & (it["integration_number"] <= n1)
            tt = it["int_mid_BJD_TDB"][sel]
            assert len(tt) == s.shape[0], (fn, len(tt), s.shape)
            sci_l.append(s)
            dq_l.append(d)
            t_l.append(tt)
            intn.append(it["integration_number"][sel])
    sci = np.concatenate(sci_l)
    dq = np.concatenate(dq_l)
    t = np.concatenate(t_l) + 2400000.5  # MJD-form BJD_TDB -> BJD_TDB
    return sci, dq, t, np.concatenate(intn), (int(cy), int(cx)), hdr0, files


def clean_cube(sci, dq):
    bad = (dq & 1).astype(bool) | ~np.isfinite(sci)
    sci = sci.copy()
    sci[bad] = np.nan
    n_dnu = int(bad.sum())
    # temporal running median, NaN-aware: fill NaN temporarily with per-pixel median
    pix_med = np.nanmedian(sci, axis=0)
    filled = np.where(np.isnan(sci), pix_med[None], sci)
    filled = np.nan_to_num(filled, nan=0.0)
    run = median_filter(filled, size=(21, 1, 1), mode="nearest")
    resid = filled - run
    mad = 1.4826 * np.median(np.abs(resid), axis=0)
    mad = np.where(mad > 0, mad, np.inf)
    out = (np.abs(resid) > 5.0 * mad[None]) & ~np.isnan(sci)
    n_cr = int(out.sum())
    sci[out] = run[out]
    # transient NaNs -> running median (if pixel otherwise good)
    trans = np.isnan(sci) & np.isfinite(pix_med)[None]
    sci[trans] = run[trans]
    # persistent bad pixels -> mean of valid neighbours, frame by frame
    pers = ~np.isfinite(pix_med)
    n_pers = int(pers.sum())
    if n_pers:
        ys, xs = np.where(pers)
        for y, x in zip(ys, xs):
            y0, y1, x0, x1 = max(y - 1, 0), min(y + 2, sci.shape[1]), max(x - 1, 0), min(x + 2, sci.shape[2])
            nb = sci[:, y0:y1, x0:x1].reshape(sci.shape[0], -1)
            sci[:, y, x] = np.nanmean(nb, axis=1)
    return sci, dict(n_do_not_use=n_dnu, n_temporal_outliers=n_cr, n_persistent_bad=n_pers,
                     frac_outliers=n_cr / sci.size)


def sigclip_median(v, n=3.0, it=5):
    v = v[np.isfinite(v)]
    for _ in range(it):
        m = np.median(v)
        s = 1.4826 * np.median(np.abs(v - m))
        keep = np.abs(v - m) < n * s
        if keep.all():
            break
        v = v[keep]
    return np.median(v), 1.4826 * np.median(np.abs(v - np.median(v))) / np.sqrt(len(v)) * 1.253


def aperture_weights(xc, yc, r, shape, x0, y0):
    """Exact-ish (OVERS x OVERS subsampled) aperture weights on a pixel grid.
    pixel (j,i) has centre (x0+i, y0+j)."""
    ny, nx = shape
    sub = (np.arange(OVERS) + 0.5) / OVERS - 0.5
    xs = (x0 + np.arange(nx))[:, None] + sub[None, :]
    ys = (y0 + np.arange(ny))[:, None] + sub[None, :]
    dx2 = (xs - xc) ** 2  # nx, OVERS
    dy2 = (ys - yc) ** 2  # ny, OVERS
    inside = (dy2[:, None, :, None] + dx2[None, :, None, :]) <= r * r
    return inside.mean(axis=(2, 3))


def main():
    sci, dq, t, intn, (cy, cx), hdr0, files = load_cube()
    nint = sci.shape[0]
    print("loaded", sci.shape, "star at", cy, cx, "t span", t[0], t[-1])
    sci, cstats = clean_cube(sci, dq)
    print("cleaning", cstats)
    yy, xx = np.mgrid[-HALF:HALF + 1, -HALF:HALF + 1].astype(float)
    rr0 = np.hypot(yy, xx)
    nb = len(ANNULI)
    bkg = np.zeros((nint, nb))
    bkg_err = np.zeros((nint, nb))
    xcen = np.zeros(nint)
    ycen = np.zeros(nint)
    sx = np.zeros(nint)
    sy = np.zeros(nint)
    nr = len(RADII)
    flux_track = np.zeros((nint, nr, nb))
    flux_fixed = np.zeros((nint, nr, nb))
    area_track = np.zeros((nint, nr))
    raw_track = np.zeros((nint, nr))
    # fixed centre: median centroid from a first pass (computed below)
    for i in range(nint):
        im = sci[i]
        for k, (ri, ro) in enumerate(ANNULI):
            m = (rr0 >= ri) & (rr0 < ro)
            bkg[i, k], bkg_err[i, k] = sigclip_median(im[m])
        imb = im - bkg[i, 2]
        xc, yc = 0.0, 0.0
        for _ in range(5):
            m = np.hypot(xx - xc, yy - yc) < 5.0
            w = np.clip(imb[m], 0, None)
            xc, yc = (w * xx[m]).sum() / w.sum(), (w * yy[m]).sum() / w.sum()
        m = np.hypot(xx - xc, yy - yc) < 5.0
        w = np.clip(imb[m], 0, None)
        sx[i] = np.sqrt((w * (xx[m] - xc) ** 2).sum() / w.sum())
        sy[i] = np.sqrt((w * (yy[m] - yc) ** 2).sum() / w.sum())
        xcen[i], ycen[i] = xc, yc
    xfix, yfix = np.median(xcen), np.median(ycen)
    sl = slice(HALF - SUB, HALF + SUB + 1)
    wfix = [aperture_weights(xfix, yfix, r, (2 * SUB + 1, 2 * SUB + 1), -SUB, -SUB) for r in RADII]
    for i in range(nint):
        stamp = sci[i, sl, sl]
        for j, r in enumerate(RADII):
            wt = aperture_weights(xcen[i], ycen[i], r, stamp.shape, -SUB, -SUB)
            a = wt.sum()
            s = (wt * stamp).sum()
            raw_track[i, j] = s
            area_track[i, j] = a
            sf = (wfix[j] * stamp).sum()
            af = wfix[j].sum()
            for k in range(nb):
                flux_track[i, j, k] = s - a * bkg[i, k]
                flux_fixed[i, j, k] = sf - af * bkg[i, k]
        if i % 400 == 0:
            print("int", i, "flux r5.69 ann0", flux_track[i, 3, 0])
    # absolute centroid in full-frame pixel coords (0-based)
    meta = dict(files=[Path(f).name for f in files], star_cutout_centre_yx=[cy, cx],
                radii=RADII.tolist(), annuli=[list(a) for a in ANNULI], cleaning=cstats,
                cal_ver=hdr0.get("CAL_VER"), crds_ctx=hdr0.get("CRDS_CTX"), effinttm=hdr0.get("EFFINTTM"),
                nints=int(nint), photmjsr_note="SCI in MJy/sr; relative photometry only")
    np.savez_compressed(OUT, t=t, intn=intn, flux_track=flux_track, flux_fixed=flux_fixed,
                        area=area_track, raw=raw_track, bkg=bkg, bkg_err=bkg_err,
                        xc=xcen + cx, yc=ycen + cy, sx=sx, sy=sy, meta=json.dumps(meta))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
