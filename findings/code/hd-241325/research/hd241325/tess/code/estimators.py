"""numax estimators applied identically to real and simulated light curves."""
import numpy as np
import psd as P, fit

GRID = np.arange(0.3, 20, 0.02)

def specs_from(segs, fmax=135.0, numin=0.7):
    """segs: list of (t_binned, f_detrended)."""
    out = []
    for t, f in segs:
        nu, pw = P.power_density(t, f, fmax_uhz=fmax, ofac=1.0)
        nyq = 0.5 / (np.median(np.diff(t)) * P.DAY) * 1e6
        m = nu >= numin
        out.append((nu[m], pw[m], nyq))
    return out

def smoothed_peak(segs, fwhm=1.0, lo=1.0, hi=8.0):
    """Peak of the sector-averaged PSD, smoothed with a Gaussian of given FWHM (uHz),
    after subtracting the white level (median 60-130 uHz)."""
    acc, W = [], []
    for t, f in segs:
        nu, pw = P.power_density(t, f, fmax_uhz=135, ofac=10)
        acc.append(np.interp(GRID, nu, pw)); W.append(np.median(pw[(nu > 60) & (nu < 130)]))
    m = np.mean(acc, 0) - np.mean(W)
    dg = GRID[1] - GRID[0]
    s = fwhm / 2.355 / dg
    k = np.exp(-0.5 * (np.arange(-int(4 * s), int(4 * s) + 1) / s) ** 2); k /= k.sum()
    ms = np.convolve(m, k, mode="same")
    i = (GRID > lo) & (GRID < hi)
    return float(GRID[i][np.argmax(ms[i])]), float(GRID[i][np.argmax((ms * GRID)[i])])

def all_estimators(segs, do_h2g=True):
    specs = specs_from(segs)
    r1 = fit.mle("h1g", specs)
    out = {"h1g": float(fit.unpack(r1.x, "h1g")[6]), "h1g_mlnL": float(r1.fun)}
    r0 = fit.mle("h1", specs)
    out["dlnL_h1"] = float(r0.fun - r1.fun)
    if do_h2g:
        r2 = fit.mle("h2g", specs)
        out["h2g"] = float(fit.unpack(r2.x, "h2g")[6])
    out["peakP"], out["peaknuP"] = smoothed_peak(segs)
    return out
