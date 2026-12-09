"""Coherent Box-Least-Squares transit search over every sector of a star at once,
plus the per-signal diagnostics used for vetting."""
import numpy as np
from astropy.timeseries import BoxLeastSquares

from .lc import robust_std, segments

DURATIONS_H = np.array([0.75, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0])
PMIN, PMAX = 0.4, 20.0


def period_grid(t, pmin=PMIN, pmax=PMAX, oversample=2.0):
    """Log-uniform grid fine enough that the shortest box drifts by at most
    1/oversample of its width across the full (multi-year) baseline."""
    span = t.max() - t.min()
    pmax = min(pmax, span / 2.0)
    step = (DURATIONS_H.min() / 24.0) / (oversample * span)
    return np.exp(np.arange(np.log(pmin), np.log(pmax), step))


def normalize_power(periods, power, nbins=200):
    """Signal Detection Efficiency against the *local* noise floor: BLS power
    rises with period, so subtract a running median and divide by a running
    robust scatter computed in log-period bins."""
    lp = np.log(periods)
    edges = np.searchsorted(lp, np.linspace(lp[0], lp[-1], nbins + 1))
    cen, med, sd = [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 20:
            continue
        x = power[a:b]
        m = np.median(x)
        cen.append(np.median(lp[a:b]))
        med.append(m)
        sd.append(1.4826 * np.median(np.abs(x - m)))
    if not cen:   # too few trial periods for local statistics: use global ones
        m = np.median(power)
        return (power - m) / max(1.4826 * np.median(np.abs(power - m)), 1e-12)
    sd = np.asarray(sd)
    floor = 0.1 * np.median(sd[sd > 0]) if np.any(sd > 0) else 1.0
    med_i = np.interp(lp, cen, med)
    sd_i = np.maximum(np.interp(lp, cen, sd), floor)
    return (power - med_i) / sd_i


def phase_dist(t, period, t0):
    """Signed time from the nearest predicted mid-transit (days)."""
    return (t - t0 + 0.5 * period) % period - 0.5 * period


def box_depth(f, dy, sel):
    """Weighted mean depth of in-transit points against the detrended baseline (=1)."""
    if not np.any(sel):
        return np.nan, np.nan
    w = 1.0 / dy[sel] ** 2
    return float(1.0 - np.sum(w * f[sel]) / np.sum(w)), float(1.0 / np.sqrt(np.sum(w)))


def red_noise_beta(t, f, dy, prod, intransit, duration):
    """Per product: scatter of duration-long bin means divided by the white-noise
    expectation (>= 1 when correlated noise is present)."""
    betas = {}
    for k in np.unique(prod):
        m = (prod == k) & ~intransit
        tk, fk = t[m], f[m]
        means, ns = [], []
        for seg in segments(tk):
            ts, fs = tk[seg], fk[seg]
            if ts.size < 4:
                continue
            idx = np.floor((ts - ts[0]) / duration).astype(int)
            cnt = np.bincount(idx)
            s = np.bincount(idx, weights=fs)
            ok = cnt >= max(2, 0.6 * np.median(cnt[cnt > 0]))
            means.append(s[ok] / cnt[ok])
            ns.append(cnt[ok])
        if not means:
            betas[k] = 1.0
            continue
        means, ns = np.concatenate(means), np.concatenate(ns)
        white = np.median(dy[prod == k]) / np.sqrt(np.median(ns))
        betas[k] = float(max(1.0, robust_std(means) / white)) if means.size > 8 else 1.0
    return betas


def describe_signal(star, period, duration, t0, power_peak, sde, bls):
    t, f, dy, prod, season = star["t"], star["f"], star["dy"], star["prod"], star["season"]
    st = bls.compute_stats(period, duration, t0)
    dph = phase_dist(t, period, t0)
    intr = np.abs(dph) < 0.5 * duration
    depth, depth_err = box_depth(f, dy, intr)

    # individual transits that actually have data
    cad = np.array([p["cadence_min"] for p in star["products"]])[prod] / 1440.0
    epoch = np.round((t - t0) / period).astype(int)
    tr_ep, tr_n, tr_frac, tr_depth, tr_err = [], [], [], [], []
    for e in np.unique(epoch[intr]):
        sel = intr & (epoch == e)
        exp_n = duration / np.median(np.maximum(cad[sel], 10.0 / 1440))
        d_e, s_e = box_depth(f, dy, sel)
        tr_ep.append(int(e)); tr_n.append(int(sel.sum())); tr_frac.append(float(sel.sum() / exp_n))
        tr_depth.append(d_e); tr_err.append(s_e)
    tr_frac = np.array(tr_frac)
    n_full = int(np.sum(tr_frac >= 0.5))
    tr_snr = np.array(tr_depth) / np.array(tr_err)
    chi_each = np.clip(np.array(tr_depth), 0, None) ** 2 / np.array(tr_err) ** 2
    single_frac = float(chi_each.max() / chi_each.sum()) if chi_each.sum() > 0 else 1.0

    betas = red_noise_beta(t, f, dy, prod, np.abs(dph) < duration, duration)
    w = 1.0 / dy[intr] ** 2
    beta_eff = float(np.sum(w * np.array([betas[k] for k in prod[intr]])) / np.sum(w)) if intr.any() else np.nan

    # per observing season and per product (consistency across years / pipelines)
    per_season = []
    for s in np.unique(season):
        d_s, e_s = box_depth(f, dy, intr & (season == s))
        sel_s = season == s
        per_season.append({"season": int(s), "tmin": float(t[sel_s].min()), "tmax": float(t[sel_s].max()),
                           "depth": d_s, "err": e_s, "n_in": int(np.sum(intr & sel_s))})
    per_prod = []
    for k, p in enumerate(star["products"]):
        d_k, e_k = box_depth(f, dy, intr & (prod == k))
        per_prod.append({"k": k, "prov": p["prov"], "sector": p["sector"], "depth": d_k, "err": e_k,
                         "n_in": int(np.sum(intr & (prod == k)))})
    ds = np.array([x["depth"] for x in per_season if x["n_in"] > 0])
    es = np.array([x["err"] for x in per_season if x["n_in"] > 0])
    if ds.size > 1:
        wm = np.sum(ds / es ** 2) / np.sum(1 / es ** 2)
        season_chi2 = float(np.sum((ds - wm) ** 2 / es ** 2))
        season_dof = int(ds.size - 1)
    else:
        season_chi2, season_dof = np.nan, 0

    # in-transit points sitting right next to data gaps (classic systematics trap)
    edge = np.zeros(t.size, bool)
    for seg in segments(t):
        ts = t[seg]
        edge[seg] = (ts - ts[0] < 0.3) | (ts[-1] - ts < 0.3)
    edge_frac = float(edge[intr].mean()) if intr.any() else np.nan

    d_odd, e_odd = (float(x) for x in st["depth_odd"])
    d_even, e_even = (float(x) for x in st["depth_even"])
    d_sec, e_sec = (float(x) for x in st["depth_phased"])
    d_half, e_half = (float(x) for x in st["depth_half"])
    return {
        "period": float(period), "duration_h": float(duration * 24), "t0": float(t0),
        "depth_ppm": depth * 1e6, "depth_err_ppm": depth_err * 1e6,
        "snr_white": depth / depth_err, "beta": beta_eff, "snr_red": depth / depth_err / beta_eff,
        "bls_loglike": float(power_peak), "sde": float(sde),
        "n_transits": n_full, "n_transit_epochs": len(tr_ep), "single_frac": single_frac,
        "max_single_snr": float(np.nanmax(tr_snr)) if tr_snr.size else np.nan,
        "odd_ppm": d_odd * 1e6, "even_ppm": d_even * 1e6,
        "oddeven_sigma": abs(d_odd - d_even) / np.hypot(e_odd, e_even),
        "secondary_ppm": d_sec * 1e6, "secondary_sigma": d_sec / e_sec,
        "half_period_ppm": d_half * 1e6, "half_period_sigma": d_half / e_half,
        "harmonic_dll": float(st["harmonic_delta_log_likelihood"]),
        "season_chi2": season_chi2, "season_dof": season_dof, "edge_frac": edge_frac,
        "per_season": per_season, "per_product": per_prod,
        "transits": {"epoch": tr_ep, "n": tr_n, "frac": tr_frac.tolist(),
                     "depth_ppm": (np.array(tr_depth) * 1e6).tolist(),
                     "err_ppm": (np.array(tr_err) * 1e6).tolist()},
    }


def _power_duty_limited(bls, periods, max_duty):
    """BLS power where the box may last at most `max_duty` of the orbit (a transit across a
    dwarf star lasts < ~16% of even a very short orbit). Wider boxes at short periods only
    fit smooth stellar variability. Runs one BLS call per group of periods that share the
    same allowed duration list. max_duty=None reproduces the original behaviour
    (any duration below half the shortest period)."""
    if max_duty is None:
        durations = DURATIONS_H[DURATIONS_H / 24 < 0.5 * periods.min()] / 24
        r = bls.power(periods, durations, objective="likelihood")
        pw = np.asarray(r.power, float)
        return np.where(np.isfinite(pw) & (pw > 0), pw, 0.0), np.asarray(r.duration), np.asarray(r.transit_time)
    n_allowed = np.searchsorted(DURATIONS_H / 24, max_duty * periods, side="right")
    n_allowed = np.clip(n_allowed, 1, DURATIONS_H.size)
    power, dur, t0 = (np.zeros(periods.size) for _ in range(3))
    for n in np.unique(n_allowed):
        sel = n_allowed == n
        r = bls.power(periods[sel], DURATIONS_H[:n] / 24, objective="likelihood")
        pw = np.asarray(r.power, float)
        power[sel] = np.where(np.isfinite(pw) & (pw > 0), pw, 0.0)   # -inf = no valid dip at this period
        dur[sel], t0[sel] = r.duration, r.transit_time
    return power, dur, t0


def search(star, max_signals=3, keep_going_sde=7.0, oversample=2.0, pmin=PMIN, pmax=PMAX, max_duty=None):
    """Iterative search: find the strongest periodic dip, mask it, search again."""
    t_all = star["t"]
    mask = np.ones(t_all.size, bool)
    signals, spectra = [], []
    for _ in range(max_signals):
        if mask.sum() < max(500, 0.3 * t_all.size):   # masking ate most of the data: stop
            break
        sub = {k: (v[mask] if isinstance(v, np.ndarray) else v) for k, v in star.items()}
        t, f, dy = sub["t"], sub["f"], sub["dy"]
        periods = period_grid(t, pmin=pmin, pmax=pmax, oversample=oversample)
        if periods.size < 100:
            break
        bls = BoxLeastSquares(t, f, dy=dy)
        power, dur_best, t0_best = _power_duty_limited(bls, periods, max_duty)
        sde = normalize_power(periods, power)
        i = int(np.nanargmax(sde))
        sig = describe_signal(sub, periods[i], float(dur_best[i]), float(t0_best[i]), power[i], sde[i], bls)
        signals.append(sig)
        # keep a light, max-pooled copy of the spectrum for plotting
        n = 4000
        cut = np.array_split(np.arange(periods.size), n)
        spectra.append({"period": np.array([periods[c[np.argmax(sde[c])]] for c in cut]),
                        "sde": np.array([sde[c].max() for c in cut])})
        if sig["sde"] < keep_going_sde:
            break
        mask &= np.abs(phase_dist(t_all, sig["period"], sig["t0"])) > 1.0 * sig["duration_h"] / 24
    return signals, spectra
