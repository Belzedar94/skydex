"""Lane 5 / Experiment 2: orbit-to-orbit phase-curve amplitude/asymmetry variability
("seasonal phenology / rotational continent contrast") in TESS & Kepler photometry."""
from __future__ import annotations

import json
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from astropy.timeseries import LombScargle
from scipy import stats

import lane5_common as C
import lane5_flares as F

SEED = 7242026
N_NULL = 400

# key -> (data dir, kind, planet, orbits per epoch, harmonics, poly order per segment, bin [min], control?)
TARGETS = {
    "HAT-P-7 b (Kepler)": ("HAT-P-7", "kepler_lc", "HAT-P-7 b", 5, 2, 3, 29.4, True),
    "KELT-9 b (TESS)": ("KELT-9", "120", "KELT-9 b", 4, 2, 3, 30.0, True),
    "TOI-700 d (TESS)": ("TOI-700", "120", "TOI-700 d", 1, 1, 0, 120.0, False),
    "TOI-700 e (TESS)": ("TOI-700", "120", "TOI-700 e", 1, 1, 0, 120.0, False),
    "LHS 1140 b (TESS)": ("LHS1140", "120", "LHS 1140 b", 1, 1, 0, 120.0, False),
    "Kepler-62 e (Kepler)": ("Kepler-62", "kepler_lc", "Kepler-62 e", 1, 1, 0, 120.0, False),
    "Kepler-62 f (Kepler)": ("Kepler-62", "kepler_lc", "Kepler-62 f", 1, 1, 0, 120.0, False),
    "Kepler-186 f (Kepler)": ("Kepler-186", "kepler_lc", "Kepler-186 f", 1, 1, 0, 120.0, False),
    "Kepler-442 b (Kepler)": ("Kepler-442", "kepler_lc", "Kepler-442 b", 1, 1, 0, 120.0, False),
}


def prep(host, kind, eph, bin_min, is_hj):
    lcs = C.load_target(host, kind)
    T, Fx, S = [], [], []
    seg = 0
    for lc in lcs:
        for sl in C.split_segments(lc.t, 0.5):
            t, f = lc.t[sl], lc.f[sl]
            if len(t) < 20:
                continue
            f = f / np.median(f)
            # outlier/flare clip relative to 0.5-d running median (does not alter the trend)
            trend, good = C.running_median_detrend(t, f, 0.5, lc.cadence_s, clip_hi=4.0, clip_lo=5.0)
            m = good.copy()
            for pn in C.HOST_PLANETS[host]:
                e = eph.get(pn, {})
                if e.get("transiting") and e.get("P"):
                    hw = 0.75 * (e.get("T14_h") or 3.0) / 24.0
                    ph = ((t - e["T0"]) / e["P"] + 0.5) % 1 - 0.5
                    m &= np.abs(ph * e["P"]) > hw
                    if is_hj:  # secondary eclipse
                        ph2 = ((t - e["T0"]) / e["P"]) % 1 - 0.5
                        m &= np.abs(ph2 * e["P"]) > hw
            t, f = t[m], f[m]
            if len(t) < 10:
                continue
            nb = max(1, int(round(bin_min * 60 / lc.cadence_s)))
            n = (len(t) // nb) * nb
            if n == 0:
                continue
            # bin by consecutive cadences, drop bins spanning gaps
            tb = t[:n].reshape(-1, nb)
            fb = f[:n].reshape(-1, nb)
            ok = (tb[:, -1] - tb[:, 0]) < 1.5 * nb * lc.cadence_s / 86400
            T.append(tb[ok].mean(1))
            Fx.append(fb[ok].mean(1))
            S.append(np.full(ok.sum(), seg))
            seg += 1
    return np.concatenate(T), np.concatenate(Fx) - 1.0, np.concatenate(S)


def design(t, segs, phi, nharm, order):
    cols = []
    for s in np.unique(segs):
        m = segs == s
        tt = t[m]
        x = (tt - tt.mean()) / max((tt.max() - tt.min()) / 2, 1e-6)
        for k in range(order + 1):
            c = np.zeros(len(t))
            c[m] = np.polynomial.legendre.legval(x, [0] * k + [1])
            cols.append(c)
    npoly = len(cols)
    for n in range(1, nharm + 1):
        cols.append(np.cos(2 * np.pi * n * phi))
        cols.append(np.sin(2 * np.pi * n * phi))
    return np.vstack(cols).T, npoly


def fit(t, y, segs, phi, nharm, order):
    X, npoly = design(t, segs, phi, nharm, order)
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ coef
    dof = max(len(y) - X.shape[1], 1)
    s2 = np.sum(r ** 2) / dof
    try:
        cov = np.linalg.inv(X.T @ X) * s2
    except np.linalg.LinAlgError:
        cov = np.linalg.pinv(X.T @ X) * s2
    h = coef[npoly:]
    hc = cov[npoly:, npoly:]
    A1 = -h[0]  # peak at phi=0.5 (dayside)
    sA1 = np.sqrt(hc[0, 0])
    B1 = h[1]
    offset_deg = np.degrees(np.arctan2(B1, A1))  # >0: peak before superior conjunction
    out = dict(A1=A1, sA1=sA1, B1=B1, sB1=np.sqrt(hc[1, 1]), offset_deg=offset_deg, rms=np.sqrt(s2), n=len(y))
    if nharm >= 2:
        out.update(A2=-h[2], sA2=np.sqrt(hc[2, 2]))
    # stellar activity proxy: rms of 1-d binned residuals + polynomial part variance
    out["activity_rms"] = float(np.std(X[:, :npoly] @ coef[:npoly])) if npoly else 0.0
    return out


def epoch_fits(t, y, segs, P, T0, n_orb, nharm, order, min_cov=0.6):
    phi = ((t - T0) / P) % 1.0
    ep = np.floor((t - T0) / (P * n_orb)).astype(int)
    rows = []
    for k in np.unique(ep):
        m = ep == k
        cov = len(np.unique(np.floor(phi[m] * 20))) / 20.0
        if cov < min_cov or m.sum() < 8 * (nharm * 2 + 2):
            continue
        # segments in this epoch; also split segments at epoch boundaries automatically
        r = fit(t[m], y[m], segs[m], phi[m], nharm, order)
        if not np.isfinite(r["sA1"]) or r["sA1"] <= 0:
            continue
        r.update(epoch=int(k), t_mid=float(np.median(t[m])), coverage=cov)
        rows.append(r)
    return rows


def var_stats(rows):
    # drop near-degenerate epochs (formal error > 5x median); applied identically to data & null
    if rows:
        ms = np.median([r["sA1"] for r in rows])
        rows = [r for r in rows if r["sA1"] <= 5 * ms]
    if len(rows) < 3:
        return dict(n_epochs=len(rows))
    A = np.array([r["A1"] for r in rows])
    s = np.array([r["sA1"] for r in rows])
    w = 1 / s ** 2
    Am = np.sum(w * A) / w.sum()
    chi2 = float(np.sum((A - Am) ** 2 * w))
    off = np.array([r["offset_deg"] for r in rows])
    B = np.array([r["B1"] for r in rows])
    sB = np.array([r["sB1"] for r in rows])
    wB = 1 / sB ** 2
    Bm = np.sum(wB * B) / wB.sum()
    act = np.array([r["activity_rms"] for r in rows])
    z = (A - Am) / s
    zB = (B - Bm) / sB
    return dict(n_epochs=len(rows), A_wmean=float(Am), A_wmean_err=float(1 / np.sqrt(w.sum())),
                A_std=float(np.std(A)), A_rstd=float(C.robust_std(A)), z_rstd_A=float(C.robust_std(z)),
                z_rstd_B=float(C.robust_std(zB)), chi2_A=chi2, dof=len(rows) - 1,
                p_chi2_naive=float(stats.chi2.sf(chi2, len(rows) - 1)),
                chi2_B=float(np.sum((B - Bm) ** 2 * wB)), B_wmean=float(Bm),
                offset_deg_median=float(np.median(off)),
                spearman_A_vs_activity=float(stats.spearmanr(A, act).statistic) if np.std(act) > 0 else None)


def run_target(key):
    host, kind, pn, n_orb, nharm, order, bin_min, control = TARGETS[key]
    eph = C.get_ephemerides()
    e = eph[pn]
    P, T0 = e["P"], e["T0"]
    t, y, segs = prep(host, kind, eph, bin_min, control)
    rng = np.random.default_rng(SEED + zlib.crc32(key.encode()) % 10000)
    obs_rows = epoch_fits(t, y, segs, P, T0, n_orb, nharm, order)
    obs = var_stats(obs_rows)
    glob = fit(t, y, segs, ((t - T0) / P) % 1.0, nharm, order)

    others = [eph[q]["P"] for q in C.HOST_PLANETS[host] if q != pn and eph.get(q, {}).get("P")]
    Ps = []
    while len(Ps) < N_NULL:
        x = P * np.exp(rng.uniform(np.log(0.7), np.log(1.4)))
        if all(abs(x / (b * h) - 1) > 0.03 for b in [P] + others for h in (0.5, 1, 2)):
            Ps.append(x)
    # Remove the time-averaged phase curve at the TRUE period before building the null, so the
    # real (constant) signal cannot beat against trial periods and inflate the null scatter.
    phi0 = ((t - T0) / P) % 1.0
    X0, np0 = design(t, segs, phi0, nharm, order)
    c0, *_ = np.linalg.lstsq(X0, y, rcond=None)
    y0 = y - X0[:, np0:] @ c0[np0:]
    null = []
    nullA = []
    T0s = []
    for Pn in Ps:
        T0n = T0 + rng.uniform(0, Pn)
        T0s.append(T0n)
        rr = epoch_fits(t, y0, segs, Pn, T0n, n_orb, nharm, order)
        v = var_stats(rr)
        if v.get("n_epochs", 0) >= 3:
            null.append(v)
        g = fit(t, y0, segs, ((t - T0n) / Pn) % 1.0, nharm, order)
        nullA.append(g["A1"])
    nullA = np.array(nullA)
    res = dict(key=key, planet=pn, P=P, control=control, n_points=len(t), span_days=float(t.max() - t.min()),
               orbits_per_epoch=n_orb, n_harmonics=nharm, poly_order_per_segment=order, bin_min=bin_min,
               epochs=obs_rows, variability=obs, n_null_valid=len(null))
    # global amplitude significance vs random periods
    res["global_fit"] = dict(A1_ppm=glob["A1"] * 1e6, sA1_formal_ppm=glob["sA1"] * 1e6,
                             A2_ppm=glob.get("A2", np.nan) * 1e6, offset_deg=glob["offset_deg"],
                             null_A1_std_ppm=float(np.std(nullA) * 1e6),
                             p_A1_random_period=F.pvalue_two_sided(glob["A1"], nullA),
                             A1_UL95_ppm=float((max(glob["A1"], 0) + 1.645 * np.std(nullA)) * 1e6))
    if obs.get("n_epochs", 0) >= 3 and null:
        for k in ("chi2_A", "A_std", "chi2_B", "A_rstd", "z_rstd_A", "z_rstd_B"):
            nv = np.array([v[k] for v in null])
            res["variability"][f"p_{k}_random_period"] = float((1 + np.sum(nv >= obs[k])) / (1 + len(nv)))
            res["variability"][f"null_{k}_median"] = float(np.median(nv))
        nv = np.array([v["A_rstd"] for v in null])
        res["variability"]["A_rms_intrinsic_UL95_ppm"] = float(
            np.sqrt(max(obs["A_rstd"] ** 2 - np.percentile(nv, 5) ** 2, 0)) * 1e6)
        res["variability"]["null_A_rstd_p95_ppm"] = float(np.percentile(nv, 95) * 1e6)
        # injection-recovery into NOISE realisations: inject at trial (fake) periods into the
        # mean-phase-curve-removed light curve; epoch amplitudes ~ U[0, 2*A0] ('seasons/continents').
        inj = []
        p95 = np.percentile(nv, 95)
        n_rep = 8
        for A0 in np.logspace(0, 4, 13) * 1e-6:
            det = 0
            for rep in range(n_rep):
                Pi, T0i = Ps[rep], T0s[rep]
                rr = np.random.default_rng(1000 * rep + 1)
                ep = np.floor((t - T0i) / (Pi * n_orb)).astype(int)
                ue = np.unique(ep)
                amps = dict(zip(ue, rr.uniform(0, 2 * A0, len(ue))))
                yi = y0 - np.array([amps[k] for k in ep]) * np.cos(2 * np.pi * ((t - T0i) / Pi))
                v = var_stats(epoch_fits(t, yi, segs, Pi, T0i, n_orb, nharm, order))
                det += v.get("A_rstd", 0) > p95
            inj.append(dict(A0_ppm=A0 * 1e6, rms_injected_ppm=A0 / np.sqrt(3) * 1e6, recovered_frac=det / n_rep))
        res["injection_recovery"] = inj
        thr = [r for r in inj if r["recovered_frac"] >= 0.8]
        res["variability"]["inj_A0_80pct_detect_ppm"] = thr[0]["A0_ppm"] if thr else None
        res["variability"]["inj_rms_80pct_detect_ppm"] = thr[0]["rms_injected_ppm"] if thr else None
    # Lomb-Scargle of the baseline-removed light curve at the orbital frequency and harmonics
    Xp, npoly = design(t, segs, np.zeros(len(t)), 0, order)
    cp, *_ = np.linalg.lstsq(Xp, y, rcond=None)
    rlc = y - Xp @ cp
    ls = LombScargle(t, rlc)
    fr = rng.uniform(0.5 / P, 2.0 / P, 3000)
    fr = fr[np.all([np.abs(fr * P - h) > 0.05 for h in (1, 2)], axis=0)]
    pn_ = ls.power(fr)
    res["lomb_scargle"] = {f"P/{h}": dict(power=float(ls.power(h / P)),
                                          empirical_FAP=float(np.mean(pn_ >= ls.power(h / P))))
                           for h in (1, 2)}
    g = C.geom_factor(e)
    res["physics"] = dict(geom_Rp_over_a_sq=g, predicted_reflected_semi_amp_ppm_Ag0p3=0.3 * g / 2 * 1e6,
                          A_g_UL95_from_A1=(res["global_fit"]["A1_UL95_ppm"] * 1e-6 * 2 / g) if g else None,
                          delta_A_g_rms_UL95=(res["variability"].get("A_rms_intrinsic_UL95_ppm", np.nan) * 1e-6 * 2 / g)
                          if g else None)
    res["_curve"] = dict(t=t, y=y, segs=segs)
    return res


def run():
    with ProcessPoolExecutor(len(TARGETS)) as ex:
        out = list(ex.map(run_target, TARGETS))
    curves = {r["key"]: r.pop("_curve") for r in out}
    return dict(targets=out, settings=dict(n_null=N_NULL, seed=SEED)), curves


if __name__ == "__main__":
    out, _ = run()
    (C.RESULTS / "lane5_exp2_raw.json").write_text(json.dumps(C.jsonable(out), indent=1))
    for r in out["targets"]:
        v, gf = r["variability"], r["global_fit"]
        print(r["key"], "N_ep", v.get("n_epochs"), "A1=%.1f±%.1f ppm (null std %.1f) p=%.4f" % (
            gf["A1_ppm"], gf["sA1_formal_ppm"], gf["null_A1_std_ppm"], gf["p_A1_random_period"]),
            "chi2/dof=%s/%s p_naive=%s p_rand=%s" % (round(v.get("chi2_A", np.nan), 1), v.get("dof"),
                                                    v.get("p_chi2_naive"), v.get("p_chi2_A_random_period")),
            "rmsUL=%s inj80=%s" % (v.get("A_rms_intrinsic_UL95_ppm"), v.get("inj_A0_80pct_detect_ppm")),
            "pred=%.2e ppm" % r["physics"]["predicted_reflected_semi_amp_ppm_Ag0p3"])
