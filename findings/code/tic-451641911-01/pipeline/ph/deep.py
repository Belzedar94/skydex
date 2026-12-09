"""Second-stage vetting for the few signals that survive the automated cuts."""
import io
import urllib.parse
import urllib.request

import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.timeseries import BoxLeastSquares

from . import data, lc
from .search import box_depth, phase_dist

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"


def _hidden_depth_test(t, f, dy, period, t0, dur, rng, n_null=2000):
    """Depth S/N at the predicted times vs. the same measurement at random phases."""
    intr = np.abs(phase_dist(t, period, t0)) < dur / 2
    if intr.sum() < 3:
        return None
    d, e = box_depth(f, dy, intr)
    null = []
    for _ in range(n_null):
        m = np.abs(phase_dist(t, period, t0 + rng.uniform(dur, period - dur))) < dur / 2
        if m.sum() >= 3:
            dd, ee = box_depth(f, dy, m)
            null.append(dd / ee)
    null = np.array(null)
    snr = d / e
    return {"depth_ppm": d * 1e6, "err_ppm": e * 1e6, "snr": snr, "n_in": int(intr.sum()),
            "p_value": float((np.sum(null >= snr) + 1) / (null.size + 1)), "null_max": float(null.max())}


def holdout_blind(lcd, products, sig, tol=0.003, seed=0):
    """Leak-free held-out tests (no knowledge of the reported period is used to make
    any prediction):

    hide-one:       blind full-range search of all years except one; if the strongest
                    peak there IS the reported signal, its training-only ephemeris
                    predicts the hidden year, where the dip is then measured.
    discover-in-one: blind search of a single year; if it finds the signal, its
                    ephemeris predicts all the other years.
    A split whose training data cannot find the signal on its own is 'inconclusive'."""
    from . import search as srch
    t, f, dy = lcd["t"], lcd["f"].astype(float), lcd["dy"].astype(float)
    season, prod = lcd["season"].astype(int), lcd["prod"].astype(int)
    P = sig["period"]
    rng = np.random.default_rng(seed)
    out = []
    for mode in ("hide-one", "discover-in-one"):
        for s in np.unique(season):
            train = (season != s) if mode == "hide-one" else (season == s)
            test = ~train
            if train.sum() < 300 or test.sum() < 50:
                continue
            sub = {"t": t[train], "f": f[train], "dy": dy[train], "prod": prod[train], "season": season[train],
                   "raw": f[train], "products": products}
            try:
                best = srch.search(sub, max_signals=1)[0][0]
            except Exception as e:  # e.g. too short a baseline for the period range
                out.append({"mode": mode, "season": int(s), "status": f"search failed: {e}"})
                continue
            ratio = best["period"] / P
            hit = abs(ratio - 1) < tol
            row = {"mode": mode, "season": int(s), "train_top_period": best["period"], "train_top_sde": best["sde"],
                   "train_top_snr": best["snr_red"]}
            if not hit:
                row["status"] = "inconclusive: training data alone does not single out this signal"
                out.append(row)
                continue
            res = _hidden_depth_test(t[test], f[test], dy[test], best["period"], best["t0"], best["duration_h"] / 24, rng)
            row["status"] = "tested" if res else "no predicted transits in the hidden data"
            if res:
                row.update(res)
            out.append(row)
    return out


def pipeline_crosscheck(tic, sig, sectors):
    """Measure the dip at the found ephemeris in *both* the TESS-SPOC and the
    QLP light curve of every sector where both exist (independent photometry)."""
    P, D, t0 = sig["period"], sig["duration_h"] / 24, sig["t0"]
    out = []
    for sec in sectors:
        for prov, key in (("TESS-SPOC", data.tessspoc_key(tic, sec) if sec <= 81 else None),
                          ("QLP", data.qlp_key(tic, sec) if sec <= 98 else None)):
            if key is None:
                continue
            path = data.fetch(key)
            if not path:
                continue
            p = data.load_product(path)
            if p is None:
                continue
            tb, fb = lc.bin_lc(p["t"], p["f"], p["cadence_min"])
            resid = fb / lc.biweight_trend(tb, fb)
            sig_w = lc.robust_std(resid)
            m = np.abs(phase_dist(tb, P, t0)) < D / 2
            d, e = box_depth(resid, np.full(resid.size, sig_w), m)
            out.append({"sector": int(sec), "prov": prov, "depth_ppm": d * 1e6, "err_ppm": e * 1e6,
                        "n_in": int(m.sum()), "rms_ppm": sig_w * 1e6})
    return out


def centroid_test(tic, sig, sectors):
    """In-transit minus out-of-transit flux-weighted centroid (TESS-SPOC FFI files),
    in arcsec. A shift much larger than its error means the dip comes from a
    neighbour. Local out-of-transit windows (1-3 durations from mid-transit)."""
    P, D, t0 = sig["period"], sig["duration_h"] / 24, sig["t0"]
    res = []
    for sec in sectors:
        if sec > 81:
            continue
        path = data.fetch(data.tessspoc_key(tic, sec))
        if not path:
            continue
        with fits.open(path, memmap=False) as h:
            d = h[1].data
            ok = (d["QUALITY"] == 0) & np.isfinite(d["MOM_CENTR1"]) & np.isfinite(d["MOM_CENTR2"])
            t, c1, c2 = d["TIME"][ok], d["MOM_CENTR1"][ok].astype(float), d["MOM_CENTR2"][ok].astype(float)
        if t.size < 100:
            continue
        x = np.abs(phase_dist(t, P, t0))
        # remove slow drifts with the same biweight used on the flux
        c1 = c1 - lc.biweight_trend(t, c1)
        c2 = c2 - lc.biweight_trend(t, c2)
        intr, oot = x < D / 2, (x > D) & (x < 3 * D)
        if intr.sum() < 3 or oot.sum() < 10:
            continue
        s1, s2 = lc.robust_std(c1[oot]), lc.robust_std(c2[oot])
        n = intr.sum()
        dx, dyy = (c1[intr].mean() - c1[oot].mean()) * 21.0, (c2[intr].mean() - c2[oot].mean()) * 21.0
        ex, ey = s1 * 21.0 / np.sqrt(n), s2 * 21.0 / np.sqrt(n)
        res.append({"sector": int(sec), "dx_arcsec": dx, "dy_arcsec": dyy, "ex": ex, "ey": ey,
                    "sigma": float(np.hypot(dx / ex, dyy / ey)), "n_in": int(n)})
    return res


def gaia_neighbours(ra, dec, radius_arcsec=150, gmag_target=None):
    q = (f"SELECT source_id, ra, dec, phot_g_mean_mag, parallax, ruwe, "
         f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec}))*3600 AS sep "
         f"FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS', ra, dec), "
         f"CIRCLE('ICRS', {ra}, {dec}, {radius_arcsec / 3600.0})) ORDER BY sep")
    url = GAIA_TAP + "?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q})
    with urllib.request.urlopen(url, timeout=120) as r:
        tab = Table.read(io.BytesIO(r.read()), format="csv")
    return tab


def blend_budget(tab, depth_ppm, target_g=None):
    """For each Gaia neighbour: the eclipse depth it would need to mimic the observed
    dip if it were the true source (needs < 100% to be possible)."""
    if len(tab) == 0:
        return []
    g = np.array(tab["phot_g_mean_mag"], float)
    tg = target_g if target_g is not None else np.nanmin(g[np.array(tab["sep"]) < 3]) if np.any(np.array(tab["sep"]) < 3) else np.nanmin(g)
    out = []
    for row, gi in zip(tab, g):
        if not np.isfinite(gi):
            continue
        need = depth_ppm * 1e-6 * (1 + 10 ** (-0.4 * (gi - tg))) / 10 ** (-0.4 * (gi - tg))
        out.append({"source_id": int(row["source_id"]), "sep_arcsec": float(row["sep"]), "G": float(gi),
                    "dG": float(gi - tg), "depth_needed": float(need), "ruwe": float(row["ruwe"]) if row["ruwe"] is not np.ma.masked else np.nan})
    return out
