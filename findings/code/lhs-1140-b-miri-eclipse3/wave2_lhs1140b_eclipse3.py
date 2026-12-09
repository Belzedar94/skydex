import os
#!/usr/bin/env python3
"""Wave-2 W2-1: LHS 1140 b Rocky Worlds DDT Eclipse 3 reduction + joint 3-eclipse fit.

Stage 1 (photometry from the 12 calints cubes) lives in wave2_lhs1140b_extract.py and is run
from here if its cache is missing.  This script then:
  * derives the eclipse shape/ephemeris from the HLSP batman eclipse models (E1, E2);
  * E3: systematics grid (burn-in trims x ramp family x centroid decorrelation), AIC/BIC,
    time-averaging (Allan) beta, aperture/annulus robustness, comparison with STScI phot.ecsv,
    flare search, prayer-bead;
  * E1/E2 from HLSP rawFlux: flare modelled (impulsive two-exponential) or masked;
  * per-eclipse and joint emcee fits with linear systematics marginalised analytically and
    beta-inflated white noise;
  * brightness temperature from the measured HLSP stellar absFlux, and comparison with
    bare-rock and thick-atmosphere predictions.
Outputs: results/wave2_lhs1140b_eclipse3.json, figures/wave2_lhs1140b_eclipse3.png
"""
from __future__ import annotations

import itertools
import json
import subprocess
import sys
from pathlib import Path

import emcee
import h5py
import numpy as np
from astropy.table import Table
from scipy.optimize import least_squares, minimize

ROOT = Path(os.environ.get("EXO_ROOT", Path(__file__).resolve().parent))
RW = ROOT / "data/lane10_frontier2026/rocky_worlds_ddt"
HLSP = RW / "hlsp/JWST/LHS1140b"
PHOT = ROOT / "results/wave2_lhs1140b_eclipse3_phot.npz"
OUTJ = ROOT / "results/wave2_lhs1140b_eclipse3_parametric.json"  # stage 2; final merged JSON from wave2_lhs1140b_final.py
FIG = ROOT / "figures/wave2_lhs1140b_eclipse3.png"
FIG_PARAM = ROOT / "figures/wave2_lhs1140b_eclipse3_parametric.png"
EARTH = ROOT / "data/lane10_frontier2026/zenodo/earth_moon_dayside_emission_2026"

RNG = np.random.default_rng(20261111)
P_ORB = 24.73723  # d (NASA Exoplanet Archive pscomppars, local lane1 copy)
HLSP_REF_ECL = 2458412.29896  # HLSP catalogue eclipseTime (fixed in their fits)
MIN = 1.0 / 1440.0

# ------------------------------------------------------------------ geometry


def overlap_frac(z, p):
    """Fraction of a uniform planet disk (radius p) hidden behind the star (radius 1)."""
    z = np.asarray(z, float)
    f = np.zeros_like(z)
    f[z <= 1 - p] = 1.0
    m = (z > 1 - p) & (z < 1 + p)
    zz = z[m]
    k0 = np.arccos(np.clip((zz**2 + p**2 - 1) / (2 * zz * p), -1, 1))
    k1 = np.arccos(np.clip((zz**2 + 1 - p**2) / (2 * zz), -1, 1))
    sq = np.sqrt(np.clip((-zz + p + 1) * (zz + p - 1) * (zz - p + 1) * (zz + p + 1), 0, None))
    f[m] = (p**2 * k0 + k1 - 0.5 * sq) / (np.pi * p**2)
    return f


def eclipse_frac(t, tmid, ars, b, p):
    ph = 2 * np.pi * (t - tmid) / P_ORB
    inc = np.arccos(b / ars)
    z = ars * np.sqrt(np.sin(ph) ** 2 + (np.cos(inc) * np.cos(ph)) ** 2)
    return overlap_frac(z, p)


# ------------------------------------------------------------------ data


def load_hlsp(tag, ver):
    fn = HLSP / tag / f"hlsp_rocky-worlds_jwst_miri_lhs1140b-{tag}_f1500w_{ver}_lc.h5"
    with h5py.File(fn) as f:
        d = {k: f[k][()] for k in ["time"]}
        for k in ["rawFlux", "rawFluxErr", "astroModel", "eclipseModel", "noiseModel", "fullModel",
                  "centroid_x", "centroid_y", "centroid_sx", "centroid_sy"]:
            d[k] = f[k][0]
    cat = HLSP / tag / f"hlsp_rocky-worlds_jwst_miri_lhs1140b-{tag}_f1500w_{ver}_eclipse-cat.h5"
    with h5py.File(cat) as f:
        d["cat"] = {k: float(f[k][0]) for k in ["eclipseDepth", "eclipseDepthError", "absFlux", "absFluxError"]}
    return d


def fit_hlsp_shape(e1, e2):
    """Fit uniform-disk eclipse shape to the HLSP batman eclipse models -> tmid1, a/Rs, b, p."""
    out = {}
    m1 = np.isfinite(e1["eclipseModel"])
    t1, y1 = e1["time"][m1], e1["eclipseModel"][m1]
    D1 = e1["cat"]["eclipseDepth"] * 1e-6

    def res(q):
        tm, ars, b, p = q
        return (1 + D1 - D1 * eclipse_frac(t1, tm, ars, b, p)) - y1 - (np.nanmax(y1) - 1 - D1)

    q0 = [2461232.3450, 95.0, 0.2, 0.074]
    r = least_squares(res, q0, x_scale=[1e-3, 1, 0.05, 0.003],
                      bounds=([2461232.30, 50, 0.0, 0.03], [2461232.40, 150, 0.9, 0.12]))
    tm, ars, b, p = r.x
    out["tmid_e1"] = tm
    out["ars"], out["b"], out["p"] = ars, b, p
    out["shape_rms_ppm"] = float(np.std(res(r.x)) * 1e6)
    # ephemeris check vs E2 HLSP model (negative depth -> check the step locations)
    m2 = np.isfinite(e2["eclipseModel"])
    t2, y2 = e2["time"][m2], e2["eclipseModel"][m2]
    D2 = e2["cat"]["eclipseDepth"] * 1e-6
    n12 = round((np.median(t2) - tm) / P_ORB)
    pred2 = 1 + D2 - D2 * eclipse_frac(t2, tm + n12 * P_ORB, ars, b, p)
    out["e2_epoch_offset"] = int(n12)
    out["e2_shape_rms_ppm"] = float(np.std((pred2 - np.median(pred2)) - (y2 - np.median(y2))) * 1e6)
    out["n_from_hlsp_ref"] = (tm - HLSP_REF_ECL) / P_ORB
    t14 = P_ORB / np.pi * np.arcsin(np.sqrt((1 + p) ** 2 - b**2) / ars / np.sin(np.arccos(b / ars)))
    out["T14_h"] = float(t14 * 24)
    return out


class Visit:
    """A light curve with a library of systematics regressors."""

    def __init__(self, name, t, f, cen, t_exp_start, tmid, shape, flare_peak=None, base_err=None):
        o = np.argsort(t)
        self.name = name
        self.t_all = t[o]
        self.f_all = f[o] / np.nanmedian(f[o])
        self.cen_all = {k: v[o] for k, v in cen.items()}
        self.t0exp = t_exp_start
        self.tmid = tmid
        self.shape = shape
        self.flare_peak = flare_peak
        self.base_err = base_err
        self.set_trim(0.0)

    def set_trim(self, trim_min, extra_mask=None):
        ok = np.isfinite(self.f_all) & (self.t_all >= self.t0exp + trim_min * MIN)
        for v in self.cen_all.values():
            ok &= np.isfinite(v)
        if extra_mask is not None:
            ok &= ~extra_mask
        self.ok = ok
        self.trim = trim_min
        self.t = self.t_all[ok]
        self.y = self.f_all[ok]
        self.n = len(self.t)
        self.ecl = eclipse_frac(self.t, self.tmid, self.shape["ars"], self.shape["b"], self.shape["p"])
        tc = self.t - self.t.mean()
        self.tn = tc / np.ptp(tc)
        self.dt = self.t - self.t0exp  # days since exposure start
        self.cen = {}
        for k, v in self.cen_all.items():
            vv = v[ok]
            self.cen[k] = (vv - vv.mean()) / (vv.std() if vv.std() > 0 else 1)


def design(v, spec, nl):
    """Linear design matrix (systematics + flare amplitudes) for nonlinear params nl.
    spec: dict(poly=1|2|3, nexp=0|1|2, cen=()|('x','y')|('x','y','sx','sy'), flare=bool)
    nl layout: [log tau_1..tau_nexp (days)] + [tp, log rise, log tau_f1, log tau_f2] if flare."""
    cols = [np.ones(v.n)]
    for k in range(1, spec["poly"] + 1):
        cols.append(v.tn**k)
    i = 0
    for _ in range(spec["nexp"]):
        cols.append(np.exp(-v.dt / np.exp(nl[i])))
        i += 1
    for c in spec["cen"]:
        cols.append(v.cen[c])
    if spec.get("flare"):
        tp, lr, l1, l2 = nl[i:i + 4]
        x = v.t - tp
        rise = np.exp(-0.5 * (x / np.exp(lr)) ** 2)
        for lt in (l1, l2):
            g = np.where(x < 0, rise, np.exp(-np.clip(x, 0, None) / np.exp(lt)))
            cols.append(g)
    return np.vstack(cols).T


def n_nl(spec):
    return spec["nexp"] + (4 if spec.get("flare") else 0)


def linsolve(A, y, w=None):
    c, *_ = np.linalg.lstsq(A, y, rcond=None)
    return c


def profile_fit(v, spec, nl0_list):
    """Minimise RSS over nonlinear params with eclipse depth included as a linear term."""
    best = None

    def rss(nl):
        A = np.column_stack([design(v, spec, nl), -v.ecl])
        c = linsolve(A, v.y)
        r = v.y - A @ c
        return r, c, A

    def obj(nl):
        if spec["nexp"] and (np.any(np.array(nl[:spec["nexp"]]) < np.log(1 * MIN))
                             or np.any(np.array(nl[:spec["nexp"]]) > np.log(0.5))):
            return 1e9
        if spec["nexp"] == 2 and nl[0] >= nl[1]:
            return 1e9
        if spec.get("flare"):
            i = spec["nexp"]
            tp, lr, l1, l2 = nl[i:i + 4]
            if not (np.log(0.05 * MIN) < lr < np.log(30 * MIN) and np.log(0.5 * MIN) < l1 < l2 < np.log(0.5)
                    and abs(tp - v.flare_peak) < 30 * MIN):
                return 1e9
        return float(np.sum(rss(nl)[0] ** 2))

    if n_nl(spec) == 0:
        r, c, A = rss([])
        best = ([], r, c, A)
    else:
        for nl0 in nl0_list:
            res = minimize(obj, nl0, method="Nelder-Mead",
                           options=dict(maxiter=4000, xatol=1e-6, fatol=1e-14, adaptive=True))
            if best is None or res.fun < best[0]:
                best = (res.fun, res.x)
        nl = best[1]
        r, c, A = rss(nl)
        best = (list(nl), r, c, A)
    nl, r, c, A = best
    n = v.n
    k = A.shape[1] + n_nl(spec)
    rssv = float(np.sum(r**2))
    sig = np.sqrt(rssv / (n - k))
    cov = np.linalg.inv(A.T @ A) * sig**2
    return dict(nl=nl, depth_ppm=float(c[-1] * 1e6), depth_err_white_ppm=float(np.sqrt(cov[-1, -1]) * 1e6),
                rms_ppm=float(np.std(r) * 1e6), sigma=sig, k=k, n=n,
                bic=float(n * np.log(rssv / n) + k * np.log(n)), aic=float(n * np.log(rssv / n) + 2 * k),
                resid=r, model=A @ c, coef=c)


def nl_starts(spec, v):
    starts = []
    exp_opts = {0: [[]], 1: [[np.log(x * MIN)] for x in (5, 15, 45, 120)],
                2: [[np.log(a * MIN), np.log(b * MIN)] for a, b in ((3, 40), (8, 90), (15, 200))]}
    fl_opts = [[]]
    if spec.get("flare"):
        fl_opts = [[v.flare_peak, np.log(1 * MIN), np.log(a * MIN), np.log(b * MIN)]
                   for a, b in ((4, 40), (10, 90), (2, 25))]
    for a in exp_opts[spec["nexp"]]:
        for b in fl_opts:
            starts.append(list(a) + list(b))
    return starts


def time_avg_beta(resid, dt_s, bins_min=(5, 10, 15, 20, 30, 45, 60)):
    """Winn+2008 / Pont+2006 time-averaging beta and Allan-style curve."""
    s1 = np.std(resid)
    curve, betas = [], []
    for N in np.unique(np.round(np.logspace(0, np.log10(len(resid) / 8), 25)).astype(int)):
        M = len(resid) // N
        b = resid[: M * N].reshape(M, N).mean(1)
        sN = np.std(b)
        exp = s1 / np.sqrt(N) * np.sqrt(M / (M - 1))
        curve.append((int(N), float(sN * 1e6), float(exp * 1e6)))
    for bm in bins_min:
        N = max(1, int(round(bm * 60 / dt_s)))
        M = len(resid) // N
        if M < 5:
            continue
        b = resid[: M * N].reshape(M, N).mean(1)
        betas.append(np.std(b) / (s1 / np.sqrt(N) * np.sqrt(M / (M - 1))))
    return max(1.0, float(np.median(betas))), curve, [float(x) for x in betas]


# ------------------------------------------------------------------ MCMC with analytic marginalisation


def lnmarg(v, spec, nl, depth, sigma):
    y = v.y + depth * v.ecl
    A = design(v, spec, nl)
    ATA = A.T @ A
    ATy = A.T @ y
    try:
        L = np.linalg.cholesky(ATA)
    except np.linalg.LinAlgError:
        return -np.inf
    z = np.linalg.solve(L, ATy)
    chi2 = (y @ y - z @ z) / sigma**2
    logdet = 2 * np.sum(np.log(np.diag(L))) - 2 * A.shape[1] * np.log(sigma)
    return -0.5 * chi2 - 0.5 * logdet


def in_prior(v, spec, nl):
    ne = spec["nexp"]
    if ne:
        lt = np.array(nl[:ne])
        if np.any(lt < np.log(1 * MIN)) or np.any(lt > np.log(0.5)):
            return False
        if ne == 2 and lt[0] >= lt[1]:
            return False
    if spec.get("flare"):
        tp, lr, l1, l2 = nl[ne:ne + 4]
        if not (np.log(0.05 * MIN) < lr < np.log(30 * MIN) and np.log(0.5 * MIN) < l1 < l2 < np.log(0.5)
                and abs(tp - v.flare_peak) < 30 * MIN):
            return False
    return True


def run_mcmc(visits, specs, sigmas, nl_best, depth0, common=True, nwalk=64, nstep=4000, burn=1500):
    """Sample depth(s) + all nonlinear params; linear coefficients marginalised analytically."""
    sizes = [n_nl(s) for s in specs]
    nd = 1 if common else len(visits)

    def unpack(th):
        ds = [th[0]] * len(visits) if common else list(th[:nd])
        out, i = [], nd
        for s in sizes:
            out.append(th[i:i + s])
            i += s
        return ds, out

    def lnp(th):
        ds, nls = unpack(th)
        if np.any(np.abs(np.array(ds)) > 3e-3):
            return -np.inf
        lp = 0.0
        for v, sp, nl, d, sg in zip(visits, specs, nls, ds, sigmas):
            if not in_prior(v, sp, nl):
                return -np.inf
            lp += lnmarg(v, sp, nl, d, sg)
        return lp

    p0c = ([depth0] if common else list(np.atleast_1d(depth0))) + [x for nl in nl_best for x in nl]
    p0c = np.array(p0c, float)
    ndim = len(p0c)
    nwalk = max(nwalk, 2 * ndim + 2)
    scale = np.array([2e-5] * nd + [0.02] * (ndim - nd))
    # flare peak time is in days: smaller jitter
    i = nd
    for sp, s in zip(specs, sizes):
        if sp.get("flare"):
            scale[i + sp["nexp"]] = 0.3 * MIN
        i += s
    p0 = p0c + scale * RNG.standard_normal((nwalk, ndim))
    for w in range(nwalk):
        tries = 0
        while not np.isfinite(lnp(p0[w])) and tries < 200:
            p0[w] = p0c + 0.3 * scale * RNG.standard_normal(ndim)
            tries += 1
    sampler = emcee.EnsembleSampler(nwalk, ndim, lnp)
    sampler.run_mcmc(p0, nstep, progress=False)
    ch = sampler.get_chain(discard=burn, flat=True)
    try:
        tau = sampler.get_autocorr_time(discard=burn, quiet=True)
        tau_max = float(np.nanmax(tau))
    except Exception:
        tau_max = float("nan")
    return ch[:, :nd] * 1e6, dict(acceptance=float(np.mean(sampler.acceptance_fraction)),
                                  autocorr_max=tau_max, n_samples=int(len(ch)), ndim=ndim,
                                  nwalkers=nwalk, nsteps=nstep, burn=burn)


def summ(x):
    q = np.percentile(x, [2.5, 16, 50, 84, 97.5])
    return dict(median=float(q[2]), lo=float(q[2] - q[1]), hi=float(q[3] - q[2]),
                std=float(np.std(x)), p2_5=float(q[0]), p97_5=float(q[4]))


# ------------------------------------------------------------------ physics

H, C, KB = 6.62607015e-34, 2.99792458e8, 1.380649e-23
RSUN, REARTH, PC = 6.957e8, 6.3781e6, 3.0856775814913673e16


def bnu(T, lam_um):
    nu = C / (lam_um * 1e-6)
    x = H * nu / (KB * np.asarray(T, float))
    return 2 * H * nu**3 / C**2 / np.expm1(x)


def tb_from_bnu(B, lam_um):
    nu = C / (lam_um * 1e-6)
    return H * nu / KB / np.log1p(2 * H * nu**3 / C**2 / np.asarray(B, float))


def band_avg(fn, lam):
    return np.trapezoid(fn(lam), lam) / np.ptp(lam)


def earth_tb_ratio():
    """15-um (F1500W tophat 13.5-16.6 um) band brightness temperature of real Earth dayside
    vs the zero-albedo instant-reradiation bare rock at Earth's insolation (Wachiraphan+ 2026)."""
    lam = np.linspace(13.5, 16.6, 400)

    def tb_band(fn):
        tab = np.loadtxt(EARTH / fn, delimiter=",", skiprows=1)
        w, F = tab[:, 1], tab[:, 2]  # wavelength (um), dayside TOA flux (W m-2 um-1)
        Fb = np.trapezoid(np.interp(lam, w, F), lam) / np.ptp(lam)
        # invert blackbody band flux (pi*B_lambda) for T
        def bl(T):
            lm = lam * 1e-6
            return np.trapezoid(np.pi * 2 * H * C**2 / lm**5 / np.expm1(H * C / (lm * KB * T)) * 1e-6, lam) / np.ptp(lam)
        lo, hi = 50.0, 800.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if bl(mid) < Fb else (lo, mid)
        return 0.5 * (lo + hi)

    te = tb_band("Earth_dayside.csv")
    t0 = tb_band("Instant_0albedo_dayside.csv")
    return dict(earth_tb15=te, instant0_tb15=t0, ratio=te / t0)


def physics(depth_samples_ppm, fstar_mjy, fstar_err):
    lam = 15.0  # um; HLSP absFlux is the F1500W stellar flux density
    rp = 1.730 * REARTH
    rp_err = 0.025 * REARTH
    d = 1000.0 / 66.6996 * PC
    teff, rs, ars = 3096.0, 0.2159, 95.34
    n = len(depth_samples_ppm)
    fs = (fstar_mjy + fstar_err * RNG.standard_normal(n)) * 1e-29  # W m-2 Hz-1
    rps = rp + rp_err * RNG.standard_normal(n)
    fp = depth_samples_ppm * 1e-6 * fs
    Bp = fp / (np.pi * (rps / d) ** 2)
    tb = np.full(n, np.nan)
    pos = Bp > 0
    tb[pos] = tb_from_bnu(Bp[pos], lam)
    # star 15-um brightness temperature from the measured flux
    Bs = fstar_mjy * 1e-29 / (np.pi * (rs * RSUN / d) ** 2)
    tstar15 = float(tb_from_bnu(Bs, lam))

    def depth_for_planet_flux(fp_si):
        return fp_si / (fstar_mjy * 1e-29) * 1e6

    omega = np.pi * (rp / d) ** 2
    mu = np.linspace(1e-4, 1, 4000)

    def bare_rock(A):  # instant re-radiation, Lambertian, viewed at full phase
        T0 = teff * np.sqrt(1 / ars) * (1 - A) ** 0.25
        I = 2 * np.trapezoid(bnu(T0 * mu**0.25, lam) * mu, mu)  # disk-averaged intensity
        return depth_for_planet_flux(omega * I), float(tb_from_bnu(I, lam))

    def iso(T):
        return depth_for_planet_flux(omega * bnu(T, lam))

    models = {}
    for A in (0.0, 0.1, 0.2, 0.3):
        dpt, tbm = bare_rock(A)
        models[f"bare_rock_AB{A:.1f}"] = dict(depth_ppm=float(dpt), tb_K=tbm,
                                              note="instant re-radiation (no redistribution), A_B=%.1f" % A)
    teq_full = teff * np.sqrt(1 / (2 * ars))
    for A in (0.0, 0.3):
        T = teq_full * (1 - A) ** 0.25
        models[f"full_redistribution_AB{A:.1f}"] = dict(depth_ppm=float(iso(T)), tb_K=float(T),
                                                        note="isothermal dayside = global T_eq (thick atmosphere, no 15um band)")
        Ts = T * 2 ** -0.25
        models[f"thick_CO2_skin_AB{A:.1f}"] = dict(
            depth_ppm=float(iso(Ts)), tb_K=float(Ts),
            note="15um CO2 band emits from optically thin upper atmosphere at skin temperature T_eq*2^-1/4 (semi-grey)")
    er = earth_tb_ratio()
    tb_e = models["bare_rock_AB0.0"]["tb_K"] * er["ratio"]
    models["earth_analog_scaled"] = dict(
        depth_ppm=float(iso(tb_e)), tb_K=float(tb_e),
        note="real Earth dayside F1500W T_b / zero-albedo bare-rock T_b at Earth (%.1f/%.1f K, Wachiraphan+2026) applied to LHS 1140 b bare-rock T_b"
        % (er["earth_tb15"], er["instant0_tb15"]))
    return dict(tb_samples=tb, tstar15_K=tstar15, models=models, earth_ratio=er,
                inputs=dict(lambda_um=lam, Rp_Rearth=1.730, Rp_err=0.025, d_pc=1000 / 66.6996, Teff=teff,
                            Rs_Rsun=rs, a_Rs=ars, Fstar_mJy=fstar_mjy, Fstar_err_mJy=fstar_err,
                            source="NEA pscomppars (local lane1 copy) + HLSP absFlux"))


# ------------------------------------------------------------------ main


def stage_grid():
    if not PHOT.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/wave2_lhs1140b_extract.py")])
    R = dict(meta=dict(script="scripts/wave2_lhs1140b_eclipse3.py + scripts/wave2_lhs1140b_extract.py",
                       random_seed=20261111))
    e1 = load_hlsp("ecl001", "v1.0.1")
    e2 = load_hlsp("ecl002", "v1.0")
    shape = fit_hlsp_shape(e1, e2)
    R["shape"] = shape
    print("shape", shape)
    tm1 = shape["tmid_e1"]

    # ---------------- E3 photometry
    ph = np.load(PHOT)
    pmeta = json.loads(str(ph["meta"]))
    t3 = ph["t"]
    tm3 = tm1 + round((t3.mean() - tm1) / P_ORB) * P_ORB
    R["e3_epoch_from_e1"] = int(round((t3.mean() - tm1) / P_ORB))
    R["e3_tmid_pred"] = tm3
    cen3 = dict(x=ph["xc"], y=ph["yc"], sx=ph["sx"], sy=ph["sy"])
    radii, annuli = pmeta["radii"], pmeta["annuli"]
    R["e3_extraction"] = dict(cleaning=pmeta["cleaning"], radii=radii, annuli=annuli,
                              cal_ver=pmeta["cal_ver"], crds_ctx=pmeta["crds_ctx"], nints=pmeta["nints"])
    dt_s = float(np.median(np.diff(t3)) * 86400)

    def e3_visit(j, k, kind="flux_track"):
        return Visit("E3", t3, ph[kind][:, j, k], cen3, t3[0] - 0.5 * dt_s / 86400, tm3, shape)

    # aperture choice on a reference systematics model (lin + exp + x,y) at 30-min trim
    ref = dict(poly=1, nexp=1, cen=("x", "y"))
    aper = []
    for kind in ("flux_track", "flux_fixed"):
        for j, r in enumerate(radii):
            for k, a in enumerate(annuli):
                v = e3_visit(j, k, kind)
                v.set_trim(30)
                fr = profile_fit(v, ref, nl_starts(ref, v))
                aper.append(dict(kind=kind, r=r, annulus=a, rms_ppm=fr["rms_ppm"], depth_ppm=fr["depth_ppm"],
                                 err_white_ppm=fr["depth_err_white_ppm"]))
    aper.sort(key=lambda d: d["rms_ppm"])
    R["e3_aperture_grid"] = aper
    deps = np.array([a["depth_ppm"] for a in aper])
    R["e3_aperture_spread"] = dict(n=len(aper), depth_min=float(deps.min()), depth_max=float(deps.max()),
                                   depth_std=float(deps.std()),
                                   top10_depth_std=float(np.std(deps[:10])), top10_depths=[float(x) for x in deps[:10]])
    # Fiducial aperture chosen a priori: STScI tso3 radius (5.694 px ~ 1.3 FWHM), far sky annulus 20-35 px,
    # centroid-tracked.  The min-rms aperture (r=4) is tested below and rejected (aperture-differential test).
    kb = [list(a) for a in annuli].index([20.0, 35.0])
    kindb = "flux_track"
    jb = radii.index(5.694402)
    bestA = [a for a in aper if a["kind"] == kindb and a["r"] == radii[jb] and list(a["annulus"]) == annuli[kb]][0]
    R["e3_min_rms_aperture"] = aper[0]
    R["e3_fiducial_aperture"] = bestA
    print("fiducial aperture", bestA, "min-rms", aper[0])
    # aperture-differential test: eclipse fit to F(r)/F(r_ref) measures D(r)-D(r_ref) with shared noise cancelled
    spd = dict(poly=1, nexp=1, cen=("x", "y", "sx", "sy"))
    diff = {}
    Fa = ph["flux_track"][:, :, kb]
    for ref_j in (radii.index(4.0), jb):
        rows = {}
        for j, r in enumerate(radii):
            if j == ref_j:
                continue
            v = Visit("ratio", t3, Fa[:, j] / Fa[:, ref_j], cen3, t3[0] - 0.5 * dt_s / 86400, tm3, shape)
            v.set_trim(30)
            fr = profile_fit(v, spd, nl_starts(spd, v))
            rows[f"{r:.2f}"] = dict(D_r_minus_D_ref_ppm=fr["depth_ppm"], err_ppm=fr["depth_err_white_ppm"],
                                    z=fr["depth_ppm"] / fr["depth_err_white_ppm"])
        diff[f"ref_r{radii[ref_j]:.2f}"] = rows
    R["e3_aperture_differential"] = diff
    # depth vs radius (far annulus, tracked) with PSF-width regressors -> aperture systematic
    dr = []
    for j, r in enumerate(radii):
        v = e3_visit(j, kb, "flux_track")
        v.set_trim(30)
        fr = profile_fit(v, spd, nl_starts(spd, v))
        dr.append(dict(r=r, depth_ppm=fr["depth_ppm"], err_white_ppm=fr["depth_err_white_ppm"], rms_ppm=fr["rms_ppm"]))
    sel = [d["depth_ppm"] for d in dr if 3.0 <= d["r"] <= 8.0]
    R["e3_depth_vs_radius_psfwidth_model"] = dict(rows=dr, std_r3_to_r8_ppm=float(np.std(sel)),
                                                 range_r3_to_r8_ppm=[float(min(sel)), float(max(sel))])
    # background-only eclipse test (a real eclipse cannot appear in the sky annulus)
    bt = {}
    for k, a in enumerate(annuli):
        b = ph["bkg"][:, k]
        v = Visit("bkg", t3, b, cen3, t3[0] - 0.5 * dt_s / 86400, tm3, shape)
        v.set_trim(30)
        fr = profile_fit(v, ref, nl_starts(ref, v))
        scale = np.median(b) * np.median(ph["area"][:, jb]) / np.median(Fa[:, jb])
        bt[f"{a[0]:.1f}-{a[1]:.1f}"] = dict(equiv_star_depth_ppm=fr["depth_ppm"] * scale,
                                            err_ppm=fr["depth_err_white_ppm"] * scale)
    R["e3_background_eclipse_test"] = bt

    # STScI phot.ecsv comparison
    st = Table.read(RW / "mast_raw/jw12498-o003_t001_miri_f1500w-sub256_phot.ecsv")
    sflux = np.array(st["net_aperture_sum"], float)
    vS = Visit("E3_stsci", np.array(st["BJD_TDB"], float) + 2400000.5, sflux,
               dict(x=np.array(st["centroid_x"], float), y=np.array(st["centroid_y"], float)),
               t3[0] - 0.5 * dt_s / 86400, tm3, shape)
    vS.set_trim(30)
    frS = profile_fit(vS, ref, nl_starts(ref, vS))
    # same after 5-sigma clipping of outliers (STScI tso3 has no temporal CR rejection)
    rr = frS["resid"]
    clip = np.zeros(len(vS.t_all), bool)
    idx = np.where(vS.ok)[0]
    clip[idx[np.abs(rr) > 5 * 1.4826 * np.median(np.abs(rr))]] = True
    vS.set_trim(30, extra_mask=clip)
    frS2 = profile_fit(vS, ref, nl_starts(ref, vS))
    R["e3_stsci_comparison"] = dict(
        raw=dict(rms_ppm=frS["rms_ppm"], depth_ppm=frS["depth_ppm"], err_white_ppm=frS["depth_err_white_ppm"]),
        clipped5sigma=dict(n_clipped=int(clip.sum()), rms_ppm=frS2["rms_ppm"], depth_ppm=frS2["depth_ppm"],
                           err_white_ppm=frS2["depth_err_white_ppm"]),
        ours_same_model=dict(rms_ppm=bestA["rms_ppm"], depth_ppm=bestA["depth_ppm"],
                             err_white_ppm=bestA["err_white_ppm"]))

    # ---------------- E3 systematics grid
    v3 = e3_visit(jb, kb, kindb)
    specs = {}
    for poly, nexp, cen in itertools.product((1, 2, 3), (0, 1, 2), ((), ("x", "y"), ("x", "y", "sx", "sy"))):
        specs[f"poly{poly}_exp{nexp}_cen{len(cen)}"] = dict(poly=poly, nexp=nexp, cen=cen)
    grid = {}
    for trim in (0, 15, 30, 45, 60, 90):
        v3.set_trim(trim)
        rows = {}
        for nm, sp in specs.items():
            fr = profile_fit(v3, sp, nl_starts(sp, v3))
            beta, _, _ = time_avg_beta(fr["resid"], dt_s)
            rows[nm] = dict(depth_ppm=fr["depth_ppm"], err_white_ppm=fr["depth_err_white_ppm"],
                            beta=beta, err_red_ppm=fr["depth_err_white_ppm"] * beta,
                            rms_ppm=fr["rms_ppm"], bic=fr["bic"], aic=fr["aic"], k=fr["k"], n=fr["n"],
                            taus_min=[float(np.exp(x) / MIN) for x in fr["nl"][:sp["nexp"]]])
        bmin = min(r["bic"] for r in rows.values())
        amin = min(r["aic"] for r in rows.values())
        for r in rows.values():
            r["dBIC"] = r["bic"] - bmin
            r["dAIC"] = r["aic"] - amin
        grid[trim] = rows
        bb = min(rows, key=lambda m: rows[m]["bic"])
        print(f"trim {trim}: best BIC {bb} depth {rows[bb]['depth_ppm']:.1f} +- {rows[bb]['err_red_ppm']:.1f}")
    R["e3_systematics_grid"] = {str(k): v for k, v in grid.items()}

    # BIC-weighted model average within each trim (Bayesian model averaging approx)
    bma = {}
    for trim, rows in grid.items():
        w = np.array([np.exp(-0.5 * r["dBIC"]) for r in rows.values()])
        w /= w.sum()
        d = np.array([r["depth_ppm"] for r in rows.values()])
        e = np.array([r["err_red_ppm"] for r in rows.values()])
        mu = float(np.sum(w * d))
        var = float(np.sum(w * (e**2 + (d - mu) ** 2)))
        top = sorted(zip(rows, w), key=lambda x: -x[1])[:3]
        bma[str(trim)] = dict(depth_ppm=mu, err_ppm=float(np.sqrt(var)), top_models=[(m, float(x)) for m, x in top])
    R["e3_bic_model_average"] = bma

    # choose fiducial: the trim at which the BIC-best model's depth is stable against further trims
    trims = sorted(grid)
    best_by_trim = {t: min(grid[t], key=lambda m: grid[t][m]["bic"]) for t in trims}
    R["e3_best_model_by_trim"] = {str(t): best_by_trim[t] for t in trims}

    # ---------------- flare search on E3 (matched filter on the fiducial residuals)
    FID_TRIM = 30
    v3.set_trim(FID_TRIM)
    sp_fid = specs[best_by_trim[FID_TRIM]]
    fr_fid = profile_fit(v3, sp_fid, nl_starts(sp_fid, v3))
    res = fr_fid["resid"]
    flsearch = []
    for tau_m in (5, 15, 30, 60):
        kern = np.exp(-np.arange(0, 6 * tau_m * 60 / dt_s) * dt_s / 60 / tau_m)
        best = (0, None)
        for i0 in range(0, v3.n - 5):
            k = kern[: v3.n - i0]
            a = np.dot(res[i0:i0 + len(k)], k) / np.dot(k, k)
            snr = a / (fr_fid["sigma"] / np.sqrt(np.dot(k, k)))
            if snr > best[0]:
                best = (snr, i0, a)
        flsearch.append(dict(tau_min=tau_m, max_snr_white=float(best[0]),
                             t_bjd=float(v3.t[best[1]]) if best[1] is not None else None,
                             amp_ppm=float(best[2] * 1e6) if best[1] is not None else None))
    R["e3_flare_search"] = flsearch

    # ---------------- prayer bead on E3 fiducial
    model_fid = fr_fid["model"]
    pb = []
    for s in range(0, v3.n, max(1, v3.n // 150)):
        vv = Visit("pb", v3.t, model_fid + np.roll(res, s), {k: v3.cen_all[k][v3.ok] for k in v3.cen_all},
                   v3.t0exp, tm3, shape)
        vv.set_trim(0)
        vv.y = model_fid + np.roll(res, s)  # keep absolute normalisation
        pb.append(profile_fit(vv, sp_fid, [fr_fid["nl"]] if sp_fid["nexp"] else [[]])["depth_ppm"])
    pb = np.array(pb)
    beta3, curve3, betas3 = time_avg_beta(res, dt_s)
    R["e3_fiducial"] = dict(trim_min=FID_TRIM, model=best_by_trim[FID_TRIM], depth_ppm=fr_fid["depth_ppm"],
                            err_white_ppm=fr_fid["depth_err_white_ppm"], beta=beta3, betas_by_bin=betas3,
                            rms_ppm=fr_fid["rms_ppm"], allan_curve=curve3,
                            prayer_bead=dict(n=len(pb), std_ppm=float(np.std(pb)), median_ppm=float(np.median(pb))))
    print("E3 fiducial", R["e3_fiducial"]["depth_ppm"], fr_fid["depth_err_white_ppm"], beta3, np.std(pb))

    # ---------------- E1 / E2 (HLSP rawFlux)
    def hlsp_visit(name, e, tmid):
        cen = dict(x=e["centroid_x"], y=e["centroid_y"], sx=e["centroid_sx"], sy=e["centroid_sy"])
        flare_model = e["astroModel"] - e["eclipseModel"]
        tp = e["time"][np.nanargmax(flare_model)]
        dts = float(np.median(np.diff(e["time"])))
        v = Visit(name, e["time"], e["rawFlux"], cen, e["time"][0] - 0.5 * dts, tmid, shape, flare_peak=tp)
        return v, flare_model

    v1, fm1 = hlsp_visit("E1", e1, tm1)
    v2, fm2 = hlsp_visit("E2", e2, tm1 + shape["e2_epoch_offset"] * P_ORB)
    R["hlsp_catalogue"] = dict(E1=e1["cat"], E2=e2["cat"])
    R["flares"] = dict(E1=dict(peak_bjd=float(v1.flare_peak), hlsp_peak_ppm=float(np.nanmax(fm1) * 1e6),
                               peak_minus_eclipse_mid_h=float((v1.flare_peak - tm1) * 24)),
                       E2=dict(peak_bjd=float(v2.flare_peak), hlsp_peak_ppm=float(np.nanmax(fm2) * 1e6),
                               peak_minus_eclipse_mid_h=float((v2.flare_peak - v2.tmid) * 24)))

    hl = {}
    for v, fm in ((v1, fm1), (v2, fm2)):
        rows = {}
        for poly, nexp, cen in itertools.product((1, 2), (0, 1, 2), ((), ("x", "y"), ("x", "y", "sx", "sy"))):
            sp = dict(poly=poly, nexp=nexp, cen=cen, flare=True)
            v.set_trim(0)
            fr = profile_fit(v, sp, nl_starts(sp, v))
            beta, _, _ = time_avg_beta(fr["resid"], dt_s)
            rows[f"poly{poly}_exp{nexp}_cen{len(cen)}_flare"] = dict(
                spec=sp, depth_ppm=fr["depth_ppm"], err_white_ppm=fr["depth_err_white_ppm"], beta=beta,
                err_red_ppm=fr["depth_err_white_ppm"] * beta, bic=fr["bic"], rms_ppm=fr["rms_ppm"], nl=fr["nl"],
                sigma=fr["sigma"])
        bmin = min(r["bic"] for r in rows.values())
        for r in rows.values():
            r["dBIC"] = r["bic"] - bmin
        # flare-masked variants (window from HLSP flare model) with the BIC-best non-flare systematics
        bestnm = min(rows, key=lambda m: rows[m]["bic"])
        masks = {}
        for thr in (100, 30, 10):
            mk = np.zeros(len(v.t_all), bool)
            o = np.argsort(v.t_all)
            fmo = fm[o]
            pk = np.nanargmax(fmo)
            above = np.where(np.nan_to_num(fmo) > thr * 1e-6)[0]
            mk[max(above.min() - 5, 0):above.max() + 1] = True
            sp = dict(rows[bestnm]["spec"])
            sp["flare"] = False
            v.set_trim(0, extra_mask=mk)
            n_in = int(np.sum(v.ecl > 0.999))
            if n_in < 10:
                masks[f"mask_gt{thr}ppm"] = dict(n_in_eclipse=n_in, note="too few in-eclipse points")
                continue
            fr = profile_fit(v, sp, nl_starts(sp, v))
            beta, _, _ = time_avg_beta(fr["resid"], dt_s)
            masks[f"mask_gt{thr}ppm"] = dict(depth_ppm=fr["depth_ppm"], err_white_ppm=fr["depth_err_white_ppm"],
                                             beta=beta, err_red_ppm=fr["depth_err_white_ppm"] * beta,
                                             n_in_eclipse=n_in, n=fr["n"],
                                             masked_h=float((v.t_all[mk].max() - v.t_all[mk].min()) * 24))
        v.set_trim(0)
        hl[v.name] = dict(flare_model_grid={k: {kk: vv for kk, vv in r.items() if kk not in ("spec", "nl", "sigma")}
                                            for k, r in rows.items()},
                          best=bestnm, mask_variants=masks, rows=rows)
        print(v.name, "best", bestnm, rows[bestnm]["depth_ppm"], rows[bestnm]["err_red_ppm"], masks)
    R["e1e2_fits"] = {k: {kk: vv for kk, vv in d.items() if kk != "rows"} for k, d in hl.items()}

    # ---------------- MCMC: individual + joint
    v3.set_trim(FID_TRIM)
    fr3 = profile_fit(v3, sp_fid, nl_starts(sp_fid, v3))
    b3, _, _ = time_avg_beta(fr3["resid"], dt_s)
    cfg = [(v1, hl["E1"]["rows"][hl["E1"]["best"]]), (v2, hl["E2"]["rows"][hl["E2"]["best"]])]
    for v, _ in cfg:
        v.set_trim(0)
    visits = [v1, v2, v3]
    vspecs = [cfg[0][1]["spec"], cfg[1][1]["spec"], sp_fid]
    sig = [cfg[0][1]["sigma"] * cfg[0][1]["beta"], cfg[1][1]["sigma"] * cfg[1][1]["beta"], fr3["sigma"] * b3]
    nlb = [cfg[0][1]["nl"], cfg[1][1]["nl"], fr3["nl"]]
    d0 = [cfg[0][1]["depth_ppm"] * 1e-6, cfg[1][1]["depth_ppm"] * 1e-6, fr3["depth_ppm"] * 1e-6]
    mc = {}
    ind_samples = {}
    for i, nm in enumerate(("E1", "E2", "E3")):
        s, info = run_mcmc([visits[i]], [vspecs[i]], [sig[i]], [nlb[i]], d0[i], common=True)
        ind_samples[nm] = s[:, 0]
        mc[nm] = dict(depth=summ(s[:, 0]), sampler=info, sigma_ppm=sig[i] * 1e6, spec=str(vspecs[i]))
        print("MCMC", nm, mc[nm]["depth"])
    sj, info = run_mcmc(visits, vspecs, sig, nlb, float(np.mean(d0)), common=True, nstep=6000, burn=2000)
    mc["joint3"] = dict(depth=summ(sj[:, 0]), sampler=info)
    s12, info12 = run_mcmc(visits[:2], vspecs[:2], sig[:2], nlb[:2], float(np.mean(d0[:2])), common=True,
                           nstep=5000, burn=2000)
    mc["joint12"] = dict(depth=summ(s12[:, 0]), sampler=info12)
    print("JOINT3", mc["joint3"]["depth"])
    R["mcmc"] = mc

    # consistency tests
    def chi2_consistency(mu, sd):
        mu, sd = np.array(mu), np.array(sd)
        w = 1 / sd**2
        m = np.sum(w * mu) / np.sum(w)
        chi2 = float(np.sum(w * (mu - m) ** 2))
        from scipy.stats import chi2 as C2
        return dict(weighted_mean=float(m), err=float(np.sqrt(1 / np.sum(w))), chi2=chi2, dof=len(mu) - 1,
                    p=float(C2.sf(chi2, len(mu) - 1)))

    ours = [mc[k]["depth"] for k in ("E1", "E2", "E3")]
    R["consistency"] = dict(
        ours_E1E2=chi2_consistency([o["median"] for o in ours[:2]], [o["std"] for o in ours[:2]]),
        ours_E1E2E3=chi2_consistency([o["median"] for o in ours], [o["std"] for o in ours]),
        hlsp_E1E2=chi2_consistency([e1["cat"]["eclipseDepth"], e2["cat"]["eclipseDepth"]],
                                   [e1["cat"]["eclipseDepthError"], e2["cat"]["eclipseDepthError"]]),
        hlsp_E1E2_plus_ourE3=chi2_consistency(
            [e1["cat"]["eclipseDepth"], e2["cat"]["eclipseDepth"], ours[2]["median"]],
            [e1["cat"]["eclipseDepthError"], e2["cat"]["eclipseDepthError"], ours[2]["std"]]),
        E3_vs_E1_sigma=float((ours[2]["median"] - ours[0]["median"]) / np.hypot(ours[2]["std"], ours[0]["std"])),
        E3_vs_E2_sigma=float((ours[2]["median"] - ours[1]["median"]) / np.hypot(ours[2]["std"], ours[1]["std"])),
    )

    # ---------------- physics
    fst = 0.5 * (e1["cat"]["absFlux"] + e2["cat"]["absFlux"])
    fst_e = max(e1["cat"]["absFluxError"], e2["cat"]["absFluxError"])
    phys = physics(sj[:, 0], fst, fst_e)
    tb = phys["tb_samples"]
    jd = sj[:, 0]
    comp = {}
    for nm, m in phys["models"].items():
        comp[nm] = dict(depth_ppm=m["depth_ppm"], tb_K=m["tb_K"], note=m["note"],
                        z_sigma=float((jd.mean() - m["depth_ppm"]) / jd.std()),
                        frac_posterior_below=float(np.mean(jd < m["depth_ppm"])))
    R["physics"] = dict(inputs=phys["inputs"], tstar15_K=phys["tstar15_K"], earth_ratio=phys["earth_ratio"],
                        models=comp,
                        tb_joint=dict(frac_depth_le0=float(np.mean(jd <= 0)),
                                      **summ(tb[np.isfinite(tb)])),
                        depth_upper_95_ppm=float(np.percentile(jd, 95)),
                        depth_upper_99_7_ppm=float(np.percentile(jd, 99.865)))
    # Bayes factors (Savage-Dickey style, Gaussian approx of the joint posterior) bare rock vs atmospheres
    mu, sd = jd.mean(), jd.std()
    L = {nm: float(np.exp(-0.5 * ((mu - m["depth_ppm"]) / sd) ** 2)) for nm, m in phys["models"].items()}
    R["physics"]["likelihood_ratio_vs_bare_rock_AB0"] = {nm: L[nm] / L["bare_rock_AB0.0"] for nm in L}
    print(json.dumps(R["physics"]["models"], indent=1))

    # ---------------- figure
    make_figure(R, v1, v2, v3, vspecs, nlb, ind_samples, sj[:, 0], curve3, phys)
    # strip non-serialisable
    with open(OUTJ, "w") as fh:
        json.dump(R, fh, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o))
    print("wrote", OUTJ)


def make_figure(R, v1, v2, v3, specs, nlb, ind, joint, curve3, phys):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(15, 11))
    gs = fig.add_gridspec(3, 3, hspace=0.42, wspace=0.28)
    cols = ["#2a6fbb", "#c0532b", "#2b8a3e"]
    for i, (v, sp, nl) in enumerate(zip((v1, v2, v3), specs, nlb)):
        ax = fig.add_subplot(gs[0, i])
        A = np.column_stack([design(v, sp, nl), -v.ecl])
        c = np.linalg.lstsq(A, v.y, rcond=None)[0]
        sysm = A[:, :-1] @ c[:-1]
        det = v.y - sysm + 1
        nb = 40
        m = v.n // nb * nb
        xb = ((v.t[:m] - v.tmid) * 24).reshape(-1, nb).mean(1)
        yb = det[:m].reshape(-1, nb).mean(1)
        eb = det[:m].reshape(-1, nb).std(1) / np.sqrt(nb)
        ax.plot((v.t - v.tmid) * 24, (det - 1) * 1e6, ",", color="0.75")
        ax.errorbar(xb, (yb - 1) * 1e6, eb * 1e6, fmt="o", ms=3, color=cols[i])
        d = R["mcmc"][v.name]["depth"]["median"] * 1e-6
        ax.plot((v.t - v.tmid) * 24, -d * v.ecl * 1e6, "k-", lw=1.5)
        ax.set_ylim(-800, 800)
        ax.set_title(f"{v.name}: systematics(+flare)-removed, 40-int bins")
        ax.set_xlabel("hours from mid-eclipse")
        ax.set_ylabel("ppm")
    # depth posteriors
    ax = fig.add_subplot(gs[1, 0:2])
    bins = np.linspace(-400, 500, 181)
    for i, nm in enumerate(("E1", "E2", "E3")):
        ax.hist(ind[nm], bins, density=True, histtype="step", color=cols[i], lw=1.5,
                label=f"{nm}: {R['mcmc'][nm]['depth']['median']:.0f} ± {R['mcmc'][nm]['depth']['std']:.0f} ppm")
    ax.hist(joint, bins, density=True, histtype="stepfilled", color="k", alpha=0.25,
            label=f"joint 3-eclipse: {R['mcmc']['joint3']['depth']['median']:.0f} ± {R['mcmc']['joint3']['depth']['std']:.0f} ppm")
    for nm, ls in (("bare_rock_AB0.0", "-"), ("bare_rock_AB0.2", "--"), ("full_redistribution_AB0.0", "-."),
                   ("thick_CO2_skin_AB0.3", ":"), ("earth_analog_scaled", (0, (1, 3)))):
        m = phys["models"][nm]
        ax.axvline(m["depth_ppm"], color="purple", ls=ls, lw=1.2, label=f"{nm} ({m['depth_ppm']:.0f} ppm)")
    ax.set_xlabel("15 µm eclipse depth (ppm)")
    ax.legend(fontsize=7, ncol=2)
    ax.set_title("LHS 1140 b F1500W eclipse depth posteriors (emcee, linear systematics marginalised)")
    # trim/model grid
    ax = fig.add_subplot(gs[1, 2])
    g = R["e3_systematics_grid"]
    for nm, mk in (("poly1_exp0_cen0", "o"), ("poly1_exp1_cen2", "s"), ("poly1_exp2_cen2", "^"),
                   ("poly2_exp0_cen2", "v"), ("poly3_exp0_cen4", "D")):
        x = [int(t) for t in g]
        y = [g[t][nm]["depth_ppm"] for t in g]
        e = [g[t][nm]["err_red_ppm"] for t in g]
        ax.errorbar(np.array(x) + 1.5 * ["poly1_exp0_cen0", "poly1_exp1_cen2", "poly1_exp2_cen2",
                                          "poly2_exp0_cen2", "poly3_exp0_cen4"].index(nm), y, e, fmt=mk, ms=4,
                    label=nm, capsize=2)
    bb = R["e3_best_model_by_trim"]
    ax.plot([int(t) for t in g], [g[t][bb[t]]["depth_ppm"] for t in g], "k*", ms=12, label="BIC-best")
    ax.set_xlabel("E3 burn-in trim (min)")
    ax.set_ylabel("depth (ppm)")
    ax.legend(fontsize=6)
    ax.set_title("E3 ramp-model × trim grid")
    # Allan
    ax = fig.add_subplot(gs[2, 0])
    cv = np.array(curve3)
    ax.loglog(cv[:, 0] * 14.4 / 60, cv[:, 1], "o-", label="E3 residual rms")
    ax.loglog(cv[:, 0] * 14.4 / 60, cv[:, 2], "k--", label="white expectation")
    ax.set_xlabel("bin (min)")
    ax.set_ylabel("rms (ppm)")
    ax.legend(fontsize=8)
    ax.set_title(f"E3 time-averaging, β={R['e3_fiducial']['beta']:.2f}")
    # aperture grid
    ax = fig.add_subplot(gs[2, 1])
    ag = R["e3_aperture_grid"]
    for kind, mk in (("flux_track", "o"), ("flux_fixed", "x")):
        for ia, an in enumerate(R["e3_extraction"]["annuli"]):
            sel = [a for a in ag if a["kind"] == kind and list(a["annulus"]) == list(an)]
            ax.plot([a["r"] for a in sel], [a["depth_ppm"] for a in sel], mk, color=cols[ia],
                    label=f"{kind[5:]} ann {an[0]:.0f}-{an[1]:.0f}")
    ax.set_xlabel("aperture radius (px)")
    ax.set_ylabel("E3 depth (ppm), ref model")
    ax.legend(fontsize=6)
    ax.set_title("E3 aperture/annulus robustness")
    # Tb
    ax = fig.add_subplot(gs[2, 2])
    tb = phys["tb_samples"]
    ax.hist(tb[np.isfinite(tb)], np.linspace(0, 450, 91), color="k", alpha=0.4, density=True)
    for nm, m in phys["models"].items():
        if nm in ("bare_rock_AB0.0", "bare_rock_AB0.2", "full_redistribution_AB0.0", "thick_CO2_skin_AB0.3",
                  "earth_analog_scaled"):
            ax.axvline(m["tb_K"], color="purple", ls="--", lw=1)
            ax.text(m["tb_K"], ax.get_ylim()[1] * 0.9, nm.replace("_", " "), rotation=90, fontsize=6, va="top")
    ax.set_xlabel("15 µm brightness temperature (K), joint")
    ax.set_title(f"T_b (depth>0 samples; P(depth≤0)={R['physics']['tb_joint']['frac_depth_le0']:.2f})")
    fig.suptitle("LHS 1140 b — Rocky Worlds DDT MIRI F1500W: Eclipse 3 (jw12498003001) reduction + joint 3-eclipse fit",
                 fontsize=12)
    fig.savefig(FIG_PARAM, dpi=110, bbox_inches="tight")


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    here = Path(__file__).parent
    if stage in ("extract", "all"):
        subprocess.check_call([sys.executable, str(here / "wave2_lhs1140b_extract.py")])
    if stage in ("grid", "all"):
        stage_grid()
    if stage in ("gp", "all"):
        subprocess.check_call([sys.executable, str(here / "wave2_lhs1140b_gp.py")])
    if stage in ("final", "all"):
        import wave2_lhs1140b_final
        wave2_lhs1140b_final.main()


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    main()
