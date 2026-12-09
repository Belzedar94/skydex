"""Light-curve cleaning: trim overlaps, bin to a common cadence, remove slow
stellar/instrumental trends with a robust sliding biweight, clip flares."""
import numpy as np

from .data import PRIORITY, load_product

BIN_MIN = 10.0        # common cadence (minutes) for the search; 30-min FFI data stay 30-min
WINDOW_D = 0.75       # biweight window (days): ~3x the longest transit we search for


def robust_std(x):
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) if x.size else np.nan


def segments(t, gap=0.5):
    """Index arrays of contiguous stretches separated by gaps > `gap` days."""
    return np.split(np.arange(t.size), np.where(np.diff(t) > gap)[0] + 1)


def bin_lc(t, f, cadence_min, bin_min=BIN_MIN):
    """Average onto a fixed absolute time grid; drop bins less than half filled."""
    if cadence_min >= 0.9 * bin_min:
        return t, f
    size = bin_min / 1440.0
    idx = np.floor(t / size).astype(np.int64)
    _, inv, cnt = np.unique(idx, return_inverse=True, return_counts=True)
    keep = cnt >= max(1, 0.5 * bin_min / cadence_min)
    tb = np.bincount(inv, weights=t) / cnt
    fb = np.bincount(inv, weights=f) / cnt
    return tb[keep], fb[keep]


def biweight_trend(t, f, window=WINDOW_D, c=5.0, iters=10):
    """Time-windowed Tukey biweight location (as in Hippke et al. 2019, 'wotan'),
    computed per contiguous segment; robust against transits shorter than ~window/3."""
    trend = np.empty_like(f)
    for seg in segments(t):
        ts, fs = t[seg], f[seg]
        lo = np.searchsorted(ts, ts - window / 2, "left")
        hi = np.searchsorted(ts, ts + window / 2, "right")
        width = int((hi - lo).max())
        idx = lo[:, None] + np.arange(width)[None, :]
        valid = idx < hi[:, None]
        vals = np.where(valid, fs[np.minimum(idx, ts.size - 1)], np.nan)
        loc = np.nanmedian(vals, axis=1)
        for _ in range(iters):
            dev = vals - loc[:, None]
            mad = np.nanmedian(np.abs(dev), axis=1)
            u = dev / (c * np.where(mad > 0, mad, np.inf))[:, None]
            w = np.where(valid & (np.abs(u) < 1), (1 - u ** 2) ** 2, 0.0)
            new = np.sum(w * np.nan_to_num(vals), axis=1) / np.maximum(np.sum(w, axis=1), 1e-300)
            done = np.nanmax(np.abs(new - loc)) < 1e-7
            loc = new
            if done:
                break
        trend[seg] = loc
    return trend


def prepare_star(paths_by_priority, invert=False):
    """Load chosen products (best first), trim overlaps, bin, detrend, clip.

    invert=True turns every light curve upside down *before* any cleaning, so the
    false-alarm (null) test sees exactly the same processing as the real search.

    Returns dict with concatenated arrays t, f (detrended, ~1), dy (per-point
    noise = robust scatter of that product), prod (product index), plus a list
    of per-product metadata dicts."""
    loaded = [p for p in (load_product(x) for x in paths_by_priority) if p is not None]
    loaded.sort(key=lambda p: PRIORITY[p["prov"]])
    covered, parts, meta = [], [], []
    for p in loaded:
        t, f = p["t"], (2.0 - p["f"]) if invert else p["f"]
        if covered:  # drop cadences already supplied by a better product
            inside = np.zeros(t.size, bool)
            for a, b in covered:
                inside |= (t >= a) & (t <= b)
            t, f = t[~inside], f[~inside]
        if t.size < 100:
            continue
        for s in segments(t, gap=1.0):
            covered.append((t[s[0]] - 0.01, t[s[-1]] + 0.01))
        tb, fb = bin_lc(t, f, p["cadence_min"])
        if tb.size < 50:
            continue
        resid = fb / biweight_trend(tb, fb)
        sig = robust_std(resid)
        good = resid < 1 + 4 * sig                      # flares / upward outliers
        # isolated single-cadence dips deeper than 10 sigma are cosmic rays / glitches
        lowish = resid < 1 - 10 * sig
        isolated = lowish & ~np.roll(lowish, 1) & ~np.roll(lowish, -1)
        good &= ~isolated
        tb, fb, resid = tb[good], fb[good], resid[good]
        sig = robust_std(resid)
        k = len(meta)
        parts.append((tb, resid, np.full(tb.size, sig), np.full(tb.size, k), fb))
        meta.append({"prov": p["prov"], "sector": p["sector"], "camera": p["camera"],
                     "ccd": p["ccd"], "cadence_min": p["cadence_min"], "crowdsap": p["crowdsap"],
                     "file": p["file"], "n": int(tb.size), "rms_ppm": float(sig * 1e6),
                     "tmin": float(tb.min()), "tmax": float(tb.max())})
    if not parts:
        return None
    t, f, dy, prod, raw = (np.concatenate(z) for z in zip(*parts))
    o = np.argsort(t)
    t, f, dy, prod, raw = t[o], f[o], dy[o], prod[o].astype(int), raw[o]
    season = np.concatenate([[0], np.cumsum(np.diff(t) > 60.0)])   # observing years
    return {"t": t, "f": f, "dy": dy, "prod": prod, "raw": raw, "season": season, "products": meta}
