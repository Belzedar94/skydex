"""Turn raw search output into physically-interpreted, flagged signals.

Each flag is a concrete way the signal could be something other than a
planet (or not real at all). A clean candidate is one with no flags."""
import numpy as np
from scipy import stats as sstats

R_EARTH_PER_RSUN = 109.076
TESS_ORBIT_D = 13.7


def central_duration_h(period_d, rstar, mstar):
    """Transit duration (hours) for a central transit of a small planet on a circular orbit."""
    a_au = (mstar * (period_d / 365.25) ** 2) ** (1 / 3)
    a_over_r = a_au * 215.032 / rstar
    return 24 * period_d / np.pi * np.arcsin(min(1.0, 1.0 / a_over_r))


def transit_consistency(sig):
    """Chi-square of individual transit depths about their mean (errors inflated by the
    red-noise factor). Real transits agree; systematics produce a few deep 'events' and
    many empty ones. Returns (chi2/dof, p-value)."""
    tr = sig["transits"]
    d, e, fr = (np.array(tr[k], float) for k in ("depth_ppm", "err_ppm", "frac"))
    ok = (fr >= 0.5) & np.isfinite(d) & (e > 0)
    if ok.sum() < 3:
        return np.nan, np.nan
    e = e[ok] * max(1.0, sig.get("beta") or 1.0)
    w = 1 / e ** 2
    mean = np.sum(w * d[ok]) / np.sum(w)
    chi2 = float(np.sum(w * (d[ok] - mean) ** 2))
    dof = int(ok.sum() - 1)
    return chi2 / dof, float(1 - sstats.chi2.cdf(chi2, dof))


def edge_share(sig, t):
    """Share of the signal (sum of per-transit S/N^2) from transits within 1 d after the
    start or 0.5 d before the end of a data segment, where TESS photometry ramps."""
    if t is None or not sig["transits"]["epoch"]:
        return np.nan
    brk = np.where(np.diff(t) > 0.5)[0]
    starts = np.r_[t[0], t[brk + 1]]
    ends = np.r_[t[brk], t[-1]]
    tt = sig["t0"] + np.array(sig["transits"]["epoch"]) * sig["period"]
    near = np.array([np.any((x - starts > -0.1) & (x - starts < 1.0)) or np.any((ends - x > -0.1) & (ends - x < 0.5))
                     for x in tt])
    d = np.clip(np.array(sig["transits"]["depth_ppm"], float), 0, None)
    e = np.array(sig["transits"]["err_ppm"], float)
    chi = np.where(e > 0, d ** 2 / e ** 2, 0)
    return float(chi[near].sum() / chi.sum()) if chi.sum() > 0 else np.nan


def interpret(sig, star_row, sde_threshold, snr_threshold=7.0, t=None):
    r = float(star_row.get("rad", np.nan))
    m = float(star_row.get("mass", np.nan))
    if not np.isfinite(m) and np.isfinite(r):
        m = r  # rough main-sequence fallback
    depth = max(sig["depth_ppm"], 0) * 1e-6
    out = {
        "rp_earth": float(np.sqrt(depth) * r * R_EARTH_PER_RSUN) if np.isfinite(r) else np.nan,
        "dur_expected_h": central_duration_h(sig["period"], r, m) if np.isfinite(r) and np.isfinite(m) else np.nan,
    }
    out["dur_ratio"] = sig["duration_h"] / out["dur_expected_h"] if out["dur_expected_h"] else np.nan
    p_season = (1 - sstats.chi2.cdf(sig["season_chi2"], sig["season_dof"])) if sig["season_dof"] > 0 else np.nan
    out["season_p"] = float(p_season)

    flags = []
    if sig["sde"] < sde_threshold:
        flags.append("weak_sde")
    if sig["snr_red"] < snr_threshold:
        flags.append("low_snr")
    if sig["n_transits"] < 3:
        flags.append("few_transits")
    if sig["single_frac"] > 0.5:
        flags.append("one_event_dominates")
    if sig["oddeven_sigma"] > 3:
        flags.append("odd_even_mismatch")        # eclipsing binary at twice the period
    if sig["secondary_sigma"] > 3:
        flags.append("secondary_eclipse")        # eclipsing binary
    if sig["harmonic_dll"] > 0:
        flags.append("sinusoidal")                # stellar variability, not a box-shaped dip
    if sig["secondary_sigma"] < -3:
        flags.append("brighter_at_half_phase")    # smooth variability (spots, ellipsoidal, blended contact binary)
    if sig["edge_frac"] > 0.5:
        flags.append("at_data_edges")            # instrumental ramps near gaps
    if np.isfinite(p_season) and p_season < 1e-3:
        flags.append("depth_varies_by_year")
    if np.isfinite(out["dur_ratio"]) and out["dur_ratio"] > 2.5:
        flags.append("too_long_for_star")        # blended binary / wrong star
    if np.isfinite(out["rp_earth"]) and out["rp_earth"] > 22:
        flags.append("too_big_for_planet")       # stellar companion
    # TESS's ~13.7-day orbit (12.6-14.8 d in practice) and its multiples/halves repeat
    # instrumental effects (orbit-start ramps, scattered light, momentum dumps)
    for k in (1, 2, 0.5):
        if 12.6 * k <= sig["period"] <= 14.8 * k:
            flags.append("near_tess_orbit_period")
            break
    if sig["depth_ppm"] <= 0:
        flags.append("no_dip")
    out["transit_chi2_dof"], out["transit_consistency_p"] = transit_consistency(sig)
    out["edge_share"] = edge_share(sig, t)
    if np.isfinite(out["transit_consistency_p"]) and out["transit_consistency_p"] < 1e-3:
        flags.append("transit_depths_inconsistent")
    if np.isfinite(out["edge_share"]) and out["edge_share"] > 0.5:
        flags.append("signal_from_segment_edges")
    out["flags"] = flags
    return out
