"""Light-curve loading for HD 241325 (TIC 367308226).
All functions return dicts sector -> (time [BTJD d], relative flux [ppm, zero mean], label).
Raw files are read from a data directory given by the caller (untrusted downloads; run with python -I)."""
import glob, os
import numpy as np
from astropy.io import fits

SECTORS = [19, 43, 44, 59, 71, 73, 86]

def _clean(t, f, q=None):
    m = np.isfinite(t) & np.isfinite(f)
    if q is not None:
        m &= q == 0
    t, f = t[m], f[m]
    o = np.argsort(t)
    return t[o], f[o]

def _rel(f):
    return (f / np.nanmedian(f) - 1.0) * 1e6

def sigma_clip(t, f, n=5.0, win=0.5):
    """Remove isolated outliers vs. a running median of width `win` days (keeps multi-day signals)."""
    keep = np.ones(len(t), bool)
    for it in range(2):
        med = np.empty(len(t))
        j0 = 0
        j1 = 0
        for i in range(len(t)):
            while t[j0] < t[i] - win / 2: j0 += 1
            while j1 < len(t) and t[j1] <= t[i] + win / 2: j1 += 1
            med[i] = np.median(f[j0:j1])
        r = f - med
        mad = 1.4826 * np.median(np.abs(r[keep]))
        keep &= np.abs(r) < n * mad
    return keep

def load_qlp(d, kind="SAP_FLUX"):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, "**/hlsp_qlp_*367308226*_llc.fits"), recursive=True)):
        h = fits.open(f)
        s = h[0].header["SECTOR"]
        x = h[1].data
        col = kind
        if kind == "DET":
            col = "KSPSAP_FLUX" if "KSPSAP_FLUX" in x.columns.names else "DET_FLUX"
        t, fl = _clean(x["TIME"].astype(float), x[col].astype(float), x["QUALITY"])
        out[s] = (t, _rel(fl), f"QLP {col}")
    return out

def load_spoc(d, kind="PDCSAP_FLUX"):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, "**/hlsp_tess-spoc_*367308226*_lc.fits"), recursive=True)):
        h = fits.open(f)
        s = h[0].header["SECTOR"]
        x = h[1].data
        t, fl = _clean(x["TIME"].astype(float), x[kind].astype(float), x["QUALITY"])
        out[s] = (t, _rel(fl), f"TESS-SPOC {kind}")
    return out

def tesscut_phot(fn, rad=2.0, return_aux=False):
    """Simple aperture photometry on a TESScut 15x15 cube.
    Aperture: pixels within `rad` px of the target pixel that are above 3% of peak median flux.
    Background: per-cadence median of pixels in the outer ring with flux below the 30th percentile."""
    h = fits.open(fn)
    x = h[1].data
    t = x["TIME"].astype(float)
    cube = x["FLUX"].astype(float)
    q = x["QUALITY"]
    med = np.nanmedian(cube, axis=0)
    ny, nx = med.shape
    yy, xx = np.mgrid[:ny, :nx]
    cy, cx = np.unravel_index(np.nanargmax(np.where((abs(yy - ny // 2) <= 2) & (abs(xx - nx // 2) <= 2), med, -np.inf)), med.shape)
    r = np.hypot(yy - cy, xx - cx)
    ring = (r > 5)
    bkgpix = ring & (med < np.nanpercentile(med[ring], 30))
    bkg = np.nanmedian(cube[:, bkgpix], axis=1)
    sub = cube - bkg[:, None, None]
    medsub = np.nanmedian(sub, axis=0)
    ap = (r <= rad + 0.01) & (medsub > 0.03 * medsub[cy, cx])
    flux = np.nansum(sub[:, ap], axis=1)
    # centroids for diagnostics/decorrelation
    w = np.clip(sub[:, ap], 0, None)
    cenx = (w * xx[ap]).sum(1) / w.sum(1)
    ceny = (w * yy[ap]).sum(1) / w.sum(1)
    m = np.isfinite(t) & np.isfinite(flux) & (q == 0) & (flux > 0)
    # TESScut quality flags can be sparse; also drop cadences with crazy background
    bm = np.nanmedian(bkg[m]); bs = 1.4826 * np.nanmedian(np.abs(bkg[m] - bm))
    m &= bkg < bm + 20 * bs
    res = (t[m], flux[m], bkg[m], cenx[m], ceny[m], int(ap.sum()))
    return res

def load_tesscut(d, rad=2.0, decor=False):
    out = {}
    for fn in sorted(glob.glob(os.path.join(d, "tess-s*_astrocut.fits"))):
        s = int(os.path.basename(fn)[6:10])
        t, fl, bkg, cx, cy, nap = tesscut_phot(fn, rad)
        o = np.argsort(t); t, fl, bkg, cx, cy = t[o], fl[o], bkg[o], cx[o], cy[o]
        lab = f"own TESScut ap ({nap} px)"
        if decor:
            # linear decorrelation against background and centroid only (no time-domain smoothing)
            A = np.vstack([np.ones_like(t), bkg - bkg.mean(), cx - cx.mean(), cy - cy.mean()]).T
            c, *_ = np.linalg.lstsq(A, fl, rcond=None)
            fl = fl - A[:, 1:] @ c[1:]
            lab += " decor"
        out[s] = (t, _rel(fl), lab)
    return out

def bin_to(t, f, dt):
    """Bin to cadence dt (days); returns bin-centre times and mean flux."""
    k = np.floor((t - t[0]) / dt).astype(int)
    n = np.bincount(k)
    ok = n > 0
    tb = np.bincount(k, t)[ok] / n[ok]
    fb = np.bincount(k, f)[ok] / n[ok]
    return tb, fb
