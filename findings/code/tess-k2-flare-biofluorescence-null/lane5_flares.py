"""Lane 5 / Experiment 1: flare detection + planetary orbital-phase biofluorescence tests."""
from __future__ import annotations

import numpy as np
from scipy import stats

import lane5_common as C

# ----------------------------------------------------------------- flare finding


def detect_flares(lc: C.LC, window_days: float = 0.25, n_min: int = 3, peak_sig: float = 3.5,
                  run_sig: float = 2.5, int_sig: float = 5.0, gap_days: float | None = None):
    """Return list of flare dicts + per-cadence arrays (resid_frac, sigma_frac, active mask)."""
    t, f = lc.t, lc.f
    cad = lc.cadence_s
    gap = gap_days if gap_days is not None else max(0.05, 10 * cad / 86400.0)
    resid = np.full(len(t), np.nan)
    sig = np.full(len(t), np.nan)
    seg_id = np.full(len(t), -1)
    flares = []
    for si, sl in enumerate(C.split_segments(t, gap)):
        tt, ff = t[sl], f[sl]
        if len(tt) < 60 or (tt[-1] - tt[0]) < 2 * window_days:
            continue
        trend, good = C.running_median_detrend(tt, ff, window_days, cad)
        r = ff / trend - 1.0
        s = C.robust_std(r[good])
        resid[sl] = r
        sig[sl] = s
        seg_id[sl] = si
        z = r / s
        above = z > run_sig
        # runs of consecutive points above run_sig
        d = np.diff(np.concatenate([[0], above.astype(int), [0]]))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]  # ends exclusive
        runs = [(a, b) for a, b in zip(starts, ends) if b - a >= n_min]
        # merge runs separated by <= 3 cadences
        merged = []
        for a, b in runs:
            if merged and a - merged[-1][1] <= 3:
                merged[-1] = (merged[-1][0], b)
            else:
                merged.append((a, b))
        for a, b in merged:
            zz = z[a:b]
            if zz.max() < peak_sig or zz.sum() / np.sqrt(b - a) < int_sig:
                continue
            # extend boundaries
            i0 = a
            while i0 > 0 and z[i0 - 1] > 1.0 and a - i0 < 5:
                i0 -= 1
            i1 = b  # exclusive
            while i1 < len(z) - 1 and not (z[i1] < 0.5 and z[i1 + 1] < 0.5):
                i1 += 1
            if i0 == 0 or i1 >= len(z) - 2:
                continue  # touches a segment edge: cannot characterise
            # reject cadence gaps inside event (quality-masked dumps etc.)
            if np.any(np.diff(tt[i0:i1 + 1]) > 1.5 * cad / 86400.0):
                continue
            ip = i0 + int(np.argmax(r[i0:i1]))
            if ip == i1 - 1 and i1 - i0 > 2:
                continue  # monotonic rise to end => not flare-shaped
            dt = cad
            amp = r[ip]
            ed = float(np.sum(r[i0:i1]) * dt)
            # decay to amp/e and amp/2
            post = r[ip:i1]
            below_e = np.where(post < amp / np.e)[0]
            t_e = (below_e[0] if len(below_e) else len(post)) * dt
            fwhm = float(np.sum(r[i0:i1] > amp / 2) * dt)
            n = i1 - i0
            ntail = max(3 * n, int(round(1800 / dt)))
            j1 = min(len(r), i1 + ntail)
            k0 = max(0, i0 - ntail)
            ww = np.clip(r[i0:i1], 0, None)
            t_cent = float(np.sum(ww * (tt[i0:i1] - tt[ip])) / np.sum(ww) * 86400.0) if ww.sum() > 0 else 0.0
            tail = r[i1:j1]
            pre = r[k0:i0]
            tail_ed = float(np.sum(tail) * dt)
            pre_ed = float(np.sum(pre) * dt)
            flares.append(dict(
                target=lc.target, mission=lc.mission, sector=lc.sector, cadence_s=cad,
                t_start=float(tt[i0]), t_peak=float(tt[ip]), t_end=float(tt[i1 - 1]),
                n_points=int(n), amp=float(amp), peak_sigma=float(z[ip]), ed_s=ed,
                ed_err_s=float(s * dt * np.sqrt(n)), fwhm_s=fwhm, t_decay_e_s=float(t_e),
                tail_ed_s=tail_ed, pre_ed_s=pre_ed, tail_n=int(len(tail)),
                tail_snr=float(np.mean(tail) / (s / np.sqrt(max(len(tail), 1)))) if len(tail) else np.nan,
                sigma_frac=float(s), t_centroid_minus_peak_s=t_cent,
                _gidx=(sl.start + i0, sl.start + i1, sl.start + j1),
            ))
    active = np.zeros(len(t), bool)
    tailmask = np.zeros(len(t), bool)
    for fl in flares:
        a, b, c = fl["_gidx"]
        active[a:b] = True
        tailmask[b:c] = True
    # remove overlapping tails that are themselves flares
    tailmask &= ~active
    return flares, resid, sig, active, tailmask


# ----------------------------------------------------------------- phase statistics


def _ols_slope(x, y):
    x = x - x.mean()
    den = np.sum(x * x, axis=-1)
    return np.sum(x * (y - y.mean(axis=-1, keepdims=True)), axis=-1) / den


def flare_stats(phi, Phi, logED, tailfrac, logdecay, amp_norm):
    """Statistics comparing 'full' (0.25<phi<0.75) vs 'new' phases and continuous trends."""
    full = (phi > 0.25) & (phi < 0.75)
    new = ~full
    out = {}
    if full.sum() >= 2 and new.sum() >= 2:
        out["dmed_logED"] = np.median(logED[full]) - np.median(logED[new])
        out["dmean_tailfrac"] = np.mean(tailfrac[full]) - np.mean(tailfrac[new])
        out["dmed_logdecay"] = np.median(logdecay[full]) - np.median(logdecay[new])
    else:
        out["dmed_logED"] = out["dmean_tailfrac"] = out["dmed_logdecay"] = np.nan
    out["beta_lnED_vs_Phi"] = float(_ols_slope(Phi, np.log(10) * logED)) if Phi.std() > 0 else np.nan
    out["beta_tailfrac_vs_Phi"] = float(_ols_slope(Phi, tailfrac)) if Phi.std() > 0 else np.nan
    out["spearman_ED_Phi"] = stats.spearmanr(Phi, logED).statistic if len(Phi) > 3 else np.nan
    out["n_full"] = int(full.sum())
    out["n_new"] = int(new.sum())
    return out


def vector_null_flare(tpk, logED, tailfrac, logdecay, P, T0s, Ps, incl):
    """Vectorised random-period null for beta, dmed_logED, dmean_tailfrac (shape: ntrial)."""
    phi = ((tpk[None, :] - T0s[:, None]) / Ps[:, None]) % 1.0
    Phi = C.lambert_phase_function(phi, incl)
    lnED = np.log(10) * logED
    beta = _ols_slope(Phi, np.broadcast_to(lnED, Phi.shape))
    beta_tail = _ols_slope(Phi, np.broadcast_to(tailfrac, Phi.shape))
    full = (phi > 0.25) & (phi < 0.75)
    dmed = np.full(len(Ps), np.nan)
    dtail = np.full(len(Ps), np.nan)
    ddec = np.full(len(Ps), np.nan)
    for k in range(len(Ps)):
        m = full[k]
        if m.sum() >= 2 and (~m).sum() >= 2:
            dmed[k] = np.median(logED[m]) - np.median(logED[~m])
            dtail[k] = tailfrac[m].mean() - tailfrac[~m].mean()
            ddec[k] = np.median(logdecay[m]) - np.median(logdecay[~m])
    return dict(beta_lnED_vs_Phi=beta, beta_tailfrac_vs_Phi=beta_tail, dmed_logED=dmed,
                dmean_tailfrac=dtail, dmed_logdecay=ddec)


def rate_and_episode_stats(phi_cad, Phi_cad, resid, active, tailmask, ampnorm_cad, phi_fl, live_s):
    """Flare-rate ratio full/new and flare-episode vs quiescent Lambert-amplitude regression."""
    full_c = (phi_cad > 0.25) & (phi_cad < 0.75)
    full_f = (phi_fl > 0.25) & (phi_fl < 0.75)
    T_full = full_c.sum() * live_s
    T_new = (~full_c).sum() * live_s
    n_f, n_n = full_f.sum(), (~full_f).sum()
    lnrate = np.log((n_f + 0.5) / T_full) - np.log((n_n + 0.5) / T_new)

    def amp_fit(mask, y):
        x = Phi_cad[mask]
        yy = y[mask]
        if len(x) < 10 or x.std() == 0:
            return np.nan
        return float(_ols_slope(x, yy))

    ep = active | tailmask
    A_flare = amp_fit(ep, resid)
    A_flare_norm = amp_fit(ep, ampnorm_cad)
    A_quiet = amp_fit(~ep, resid)
    A_tail = amp_fit(tailmask, resid)
    return dict(ln_rate_ratio_full_new=lnrate, A_flare_episode=A_flare,
                A_flare_episode_ampnorm=A_flare_norm, A_quiescent=A_quiet,
                A_tail_only=A_tail, dA_episode_minus_quiet=A_flare - A_quiet)


def random_periods(P, n, rng, avoid=()):
    """log-uniform in [0.5P, 2P] excluding +-5% of P and of any 'avoid' period/harmonic."""
    out = []
    bad = [P] + list(avoid)
    while len(out) < n:
        x = P * np.exp(rng.uniform(np.log(0.5), np.log(2.0), 4 * n))
        ok = np.ones(len(x), bool)
        for b in bad:
            for h in (0.5, 1.0, 2.0):
                ok &= np.abs(x / (b * h) - 1) > 0.05
        out.extend(x[ok].tolist())
    return np.array(out[:n])


def pvalue_two_sided(obs, null):
    null = np.asarray(null)
    null = null[np.isfinite(null)]
    if not np.isfinite(obs) or len(null) == 0:
        return np.nan
    c = np.median(null)
    return float((1 + np.sum(np.abs(null - c) >= abs(obs - c))) / (1 + len(null)))


def bh_qvalues(p):
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank in range(n, 0, -1):
        i = o[rank - 1]
        prev = min(prev, p[i] * n / rank)
        q[i] = prev
    return q
