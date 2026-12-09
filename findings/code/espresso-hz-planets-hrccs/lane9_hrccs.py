"""Lane 9 — High-resolution cross-correlation (HRCCS) search for reflected light, planetary O2 (A & B bands)
and chlorophyll-fluorescence signatures in public ESO/ESPRESSO spectra of nearby temperate-planet hosts.

Pipeline (per target; all inputs are real ESO Phase 3 ESPRESSO S1D products, range-sliced 640-790 nm):
  1. resample every spectrum onto a common log-lambda grid (0.5 km/s px) in the *stellar* rest frame
     (barycentric WAVE / (1 + QC CCF RV / c));
  2. iterative stellar-master + telluric model: star = median in stellar frame; tellurics = per-pixel
     linear-in-airmass fit + SysRem in the *Earth* frame (shift = BERV - RV); continuum re-normalisation
     excluding telluric pixels; deep (T<0.3) telluric cores, emission lines (Ha, HeI) and bad pixels masked;
  3. SysRem detrending of the stellar-frame log residuals (N components);
  4. planet-frame cross-correlation via FFT against templates built from the data themselves:
       full  : reflected stellar spectrum x Earth-like O2 (P = S * T_O2, T_O2 = 2-airmass empirical Earth O2)
       o2    : O2-only absorption (S * (T_O2 - 1)) restricted to the A (759-771 nm) and B (686-696 nm) bands
       star  : reflected stellar lines only, per window (fluorescence windows 680-690 / 730-745 nm and controls)
     combined over epochs into a maximum-likelihood contrast eps(Kp, Vsys) with Lambert phase weights
     (sin i = Kp / v_orb), giving formal and empirical S/N maps;
  5. injection-recovery of a full planet model into the raw spectra to measure pipeline throughput and
     3-sigma contrast limits;
  6. low-resolution band-index tests on the un-normalised fluxes: phase-folded red-edge step
     (710-750 / 650-680 nm), fluorescence-window excess vs H-alpha flare index.

usage: lane9_hrccs.py <target> [--sysrem N] [--quick]
"""
import argparse
import multiprocessing as mp
import glob
import json
import pathlib
import time

import numpy as np
from astropy.io import fits
from scipy import stats
from scipy.signal import fftconvolve

C = 299792.458
DV = 0.5  # km/s per grid pixel
LMIN, LMAX = 6420.0, 7880.0  # Angstrom (stellar rest frame grid)
ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane9_hrccs"
R_EARTH_KM, AU_KM = 6371.0, 1.495978707e8

# Ephemerides: Proxima from NASA Exoplanet Archive (Suarez Mascareno+2025, consistent with Damasso+2020 Tc);
# others are re-derived from the downloaded ESPRESSO QC CCF RVs (see fit_ephemeris) seeded by literature P.
TARGETS = {
    "proxima": dict(dir="espresso_proxima", planet="Proxima Cen b", P=11.18465, Tc=2460548.59,
                    eph_ref="Suarez Mascareno et al. 2025, A&A 700, A11 (T0, e=0)", Mstar=0.1221, a_au=0.04848,
                    msini=1.055, dist_pc=1.301, refit=False),
    "ross128": dict(dir="espresso_ross128", planet="Ross 128 b", P=9.8658, Tc=None,
                    eph_ref="P from Bonfils et al. 2018; Tc fitted here to ESPRESSO QC RVs", Mstar=0.168,
                    a_au=0.0496, msini=1.40, dist_pc=3.375, refit=True),
    "gj887": dict(dir="espresso_gj887", planet="GJ 887 c", P=21.7952, Tc=2456177.42,
                  eph_ref="Harada et al. 2025, AJ 170, 343 (P, Tc)", Mstar=0.489, a_au=0.1330,
                  msini=10.2, dist_pc=3.287, refit=False, rv_sys=9.6, other=[(9.26177, 2455197.14)]),
    "hd20794": dict(dir="espresso_hd20794", planet="HD 20794 d", P=89.68, Tc=2460356.2,
                    eph_ref="Nari et al. 2025, A&A 693, A297", Mstar=0.79, a_au=0.3625, msini=2.98,
                    dist_pc=6.003, refit=False, rv_sys=87.9),
}
WINDOWS = {  # nm, stellar-line ("star") template windows
    "fluor_red_680_690": (680.0, 690.0), "fluor_farred_730_745": (730.0, 745.0),
    "ctrl_650_680": (650.0, 680.0), "ctrl_700_728": (700.0, 728.0), "ctrl_745_758": (745.0, 758.0),
    "O2A_band_759_771": (759.0, 771.0), "O2B_band_686_696": (686.0, 696.0)}
EMISSION_MASK_NM = [(655.6, 657.0), (667.6, 668.0), (706.3, 706.7)]  # H-alpha, He I 667.8, He I 706.5 (vac)


# ----------------------------------------------------------------------------------------------- I/O
def load_target(cfg, min_snr=10.0):
    files = sorted(glob.glob(str(DATA / cfg["dir"] / "*.fits")))
    n = int(np.ceil(np.log(LMAX / LMIN) / (DV / C)))
    xg = np.log(LMIN) + np.arange(n) * DV / C
    meta, raw = [], []
    for f in files:
        with fits.open(f) as h:
            H, d = h[0].header, h[1].data
            w = np.asarray(d["WAVE"], float).ravel()
            fl = np.asarray(d["FLUX"], float).ravel()
            er = np.asarray(d["ERR"], float).ravel()
            q = np.asarray(d["QUAL"]).ravel()
        am = [H[k] for k in H if "AIRM START" in k and "TEL" in k] + [H[k] for k in H if "AIRM END" in k and "TEL" in k]
        snr = float(H.get("SNR", np.nan))
        mjd0 = float(H["MJD-OBS"])
        mjd_mid = 0.5 * (mjd0 + float(H.get("MJD-END", mjd0 + H["EXPTIME"] / 86400)))
        if "HIERARCH ESO QC BERV" in H:
            berv, bjd = float(H["HIERARCH ESO QC BERV"]), float(H["HIERARCH ESO QC BJD"])
            berv_src = "QC"
        else:  # combined (NCOMBINE>1) products carry no QC BERV: compute it for Paranal at mid-exposure
            berv, bjd = barycorr(H["RA"], H["DEC"], mjd_mid)
            berv_src = "astropy"
        rec = dict(file=pathlib.Path(f).name, bjd=bjd, mjd=mjd0, mjd_mid=mjd_mid, exptime=float(H["EXPTIME"]),
                   berv=berv, berv_src=berv_src, ncombine=int(H.get("NCOMBINE", 1)),
                   rv=float(H.get("HIERARCH ESO QC CCF RV", np.nan)),
                   rv_err=float(H.get("HIERARCH ESO QC CCF RV ERROR", np.nan)),
                   airmass=float(np.mean(am)) if am else np.nan, snr=snr, mode=H.get("HIERARCH ESO INS MODE", ""),
                   prog=H.get("HIERARCH ESO OBS PROG ID", H.get("PROG_ID", "")))
        raw.append((w, fl, er, q))
        if not np.isfinite(rec["airmass"]) or not (snr >= min_snr) or rec["mode"] not in ("SINGLEHR", "SINGLEUHR"):
            continue
        meta.append(rec)
    keep = [i for i, r in enumerate(meta) if np.isfinite(r["airmass"]) and r["snr"] >= min_snr
            and r["mode"] in ("SINGLEHR", "SINGLEUHR")]
    meta, raw = [meta[i] for i in keep], [raw[i] for i in keep]
    rv_qc = np.array([r["rv"] for r in meta])
    rv0 = np.nanmedian(rv_qc) if np.isfinite(rv_qc).any() else cfg["rv_sys"]
    for r in meta:
        r["rv_used"] = r["rv"] if np.isfinite(r["rv"]) else rv0

    def resample(rvs):
        F, E, M = [], [], []
        for (w, fl, er, q), rv in zip(raw, rvs):
            bad = (q != 0) | ~np.isfinite(fl) | (fl <= 0) | ~np.isfinite(er) | (er <= 0)
            xs = np.log(w / (1 + rv / C))
            good = ~bad
            F.append(np.interp(xg, xs[good], fl[good], left=np.nan, right=np.nan))
            E.append(np.interp(xg, xs[good], (er / np.where(fl > 0, fl, 1))[good], left=np.nan, right=np.nan))
            M.append(np.interp(xg, xs, bad.astype(float), left=1, right=1) < 0.01)
        return np.array(F), np.array(E), np.array(M)

    F, E, M = resample([r["rv_used"] for r in meta])
    # refine stellar-frame alignment by cross-correlating each spectrum with the median (650-680 nm, few tellurics)
    lam_nm = np.exp(xg) / 10
    sel = (lam_nm > 650) & (lam_nm < 686) & ~((lam_nm > 655.6) & (lam_nm < 657.0))
    fn = F[:, sel] / np.nanmedian(F[:, sel], axis=1)[:, None]
    ref = nanmedian0(fn)
    lags = np.arange(-30, 31)
    dv_fit = []
    for i in range(len(meta)):
        a = np.nan_to_num(fn[i] - np.nanmean(fn[i]))
        b = np.nan_to_num(ref - np.nanmean(ref))
        cc = np.array([np.sum(a[30:-30] * np.roll(b, k)[30:-30]) for k in lags])
        k = int(np.argmax(cc))
        k = min(max(k, 1), lags.size - 2)
        d = 0.5 * (cc[k - 1] - cc[k + 1]) / (cc[k - 1] - 2 * cc[k] + cc[k + 1])
        dv_fit.append((lags[k] + d) * DV)  # spectrum shifted by +dv relative to ref
    dv_fit = np.array(dv_fit) - np.median(dv_fit)
    for r, d in zip(meta, dv_fit):
        r["rv_used"] = r["rv_used"] + d
        r["rv_refine_kms"] = float(d)
    F, E, M = resample([r["rv_used"] for r in meta])
    M &= np.isfinite(F) & np.isfinite(E)
    lam_nm = np.exp(xg) / 10
    for a, b in EMISSION_MASK_NM:
        M[:, (lam_nm > a) & (lam_nm < b)] = False
    return xg, F, E, M, meta


# ------------------------------------------------------------------------------------------ helpers
def barycorr(ra, dec, mjd):
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time
    import astropy.units as u
    loc = EarthLocation.from_geodetic(-70.4045 * u.deg, -24.6272 * u.deg, 2635 * u.m)  # Paranal
    sc = SkyCoord(ra * u.deg, dec * u.deg)
    t = Time(mjd, format="mjd", scale="utc", location=loc)
    berv = sc.radial_velocity_correction("barycentric", obstime=t).to(u.km / u.s).value
    bjd = (t.tdb + t.light_travel_time(sc, "barycentric")).jd
    return float(berv), float(bjd)


def nanmedian0(A):
    """Fast NaN-aware median along axis 0 (sort-based)."""
    A = np.where(np.isfinite(A), A, np.inf)
    As = np.sort(A, axis=0)
    n = np.isfinite(A).sum(0)
    lo = np.clip((n - 1) // 2, 0, A.shape[0] - 1)
    hi = np.clip(n // 2, 0, A.shape[0] - 1)
    cols = np.arange(A.shape[1])
    med = 0.5 * (As[lo, cols] + As[hi, cols])
    return np.where(n > 0, med, np.nan)


def shift_rows(A, shifts_px, fill=np.nan):
    """out[i](j) = A[i](j + s_i) with linear interpolation (s_i in pixels)."""
    j = np.arange(A.shape[1], dtype=float)
    out = np.empty_like(A)
    for i, s in enumerate(shifts_px):
        row = A[i]
        ok = np.isfinite(row)
        out[i] = np.interp(j + s, j[ok], row[ok], left=fill, right=fill) if ok.sum() > 10 else fill
        if (~ok).any():  # propagate gaps
            gap = np.interp(j + s, j, (~ok).astype(float), left=1, right=1) > 0.01
            out[i][gap] = fill
    return out


def binned_smooth(y, mask, width=1200):
    """Robust low-frequency trend: median in bins of `width` px, linearly interpolated."""
    n = y.size
    edges = np.arange(0, n + width, width)
    xc, yc = [], []
    for a in edges[:-1]:
        sl = slice(a, min(a + width, n))
        m = mask[sl]
        if m.sum() > width * 0.15:
            xc.append(a + width / 2)
            yc.append(np.median(y[sl][m]))
    if len(xc) < 2:
        return np.full(n, np.median(y[mask]) if mask.any() else 0.0)
    return np.interp(np.arange(n), xc, yc)


def sysrem(R, W, n_comp, n_iter=15):
    R = np.where(W > 0, R, 0.0).copy()
    for _ in range(n_comp):
        a = np.ones(R.shape[0])
        for _ in range(n_iter):
            c = (R * W * a[:, None]).sum(0) / ((W * a[:, None] ** 2).sum(0) + 1e-30)
            a = (R * W * c[None]).sum(1) / ((W * c[None] ** 2).sum(1) + 1e-30)
        R -= np.outer(a, c)
    return R


def lambert(alpha):
    return (np.sin(alpha) + (np.pi - alpha) * np.cos(alpha)) / np.pi


# --------------------------------------------------------------------------------------- reduction
def reduce(xg, F, E, M, meta, n_sysrem=2, inject=None, return_model=False):
    """Return dict with log residual matrix R (stellar frame), weights W, master S (log), Earth-frame tau."""
    nspec, npx = F.shape
    X = np.array([m["airmass"] for m in meta])
    dpx = np.array([np.log((1 + m["berv"] / C) / (1 + m["rv_used"] / C)) / (DV / C) for m in meta])  # star->earth px
    F = F.copy()
    if inject is not None:  # multiplicative injection of eps*g_i*P(x - v_i)/S(x) on the raw resampled fluxes
        F *= 1 + inject
    f = F / np.nanmedian(np.where(M, F, np.nan), axis=1)[:, None]
    L = np.log(np.where(M, f, np.nan))
    cont = np.zeros_like(L)
    Tm = np.zeros_like(L)
    tell_ok = np.ones(npx, bool)
    tau = np.zeros(npx)
    for it in range(4):
        Lc = L - cont
        S = nanmedian0(Lc - Tm)
        D = Lc - S
        De = shift_rows(D, dpx)  # Earth frame
        Me = np.isfinite(De)
        # per-pixel weighted linear fit De = a_j + b_j * X_i
        Xm = np.where(Me, X[:, None], 0.0)
        Dm = np.where(Me, De, 0.0)
        n = Me.sum(0)
        sx, sy, sxx, sxy = Xm.sum(0), Dm.sum(0), (Xm ** 2).sum(0), (Xm * Dm).sum(0)
        den = n * sxx - sx ** 2
        b = np.where((n > 5) & (den > 0), (n * sxy - sx * sy) / np.where(den > 0, den, 1), 0.0)
        a = np.where(n > 5, (sy - b * sx) / np.maximum(n, 1), 0.0)
        Te = a[None] + b[None] * X[:, None]
        Re = np.where(Me, De - Te, 0.0)
        Te = Te + (De - Te - sysrem(Re, Me.astype(float), 2)) * Me if it >= 1 else Te
        Te = np.where(Me, Te, a[None] + b[None] * X[:, None])
        tau_raw = -b
        # remove the broadband (extinction/colour) part of the airmass slope: baseline from pixels outside the
        # strong O2/H2O bands, so `tau` keeps only narrow telluric absorption lines
        lam_nm = np.exp(xg) / 10
        band = np.zeros(npx, bool)
        for lo_, hi_ in ((686.0, 700.0), (715.0, 736.0), (759.0, 772.0)):
            band |= (lam_nm > lo_) & (lam_nm < hi_)
        tau = tau_raw - binned_smooth(tau_raw, ~band & (n > 5), width=2400)
        Tm = shift_rows(Te, -dpx, fill=0.0)
        tell_ok = (tau * X.max() < 0.01)  # Earth-frame pixels essentially free of tellurics
        tell_ok_star = shift_rows(np.tile(tell_ok.astype(float), (nspec, 1)), -dpx, fill=0.0) > 0.99
        # re-derive continuum on telluric-free pixels of the residual
        Rr = L - S - Tm
        cont = np.array([binned_smooth(np.nan_to_num(Rr[i] + cont[i]), np.isfinite(Rr[i]) & tell_ok_star[i])
                         for i in range(nspec)])
    deep = shift_rows(np.tile(tau, (nspec, 1)), -dpx, fill=9.0) * X[:, None] > -np.log(0.3)
    R = L - cont - S - Tm
    W0 = np.isfinite(R) & ~deep
    # high-pass residual rows (remove any leftover low-frequency structure)
    for i in range(nspec):
        R[i] -= binned_smooth(np.nan_to_num(R[i]), W0[i], width=600)
    R = np.where(W0, R, 0.0)
    # noise model: outer product of per-spectrum and per-pixel robust scatter
    def wstd(A, Wm, axis):
        return np.sqrt(np.nansum(np.where(Wm, A ** 2, np.nan), axis=axis) / np.maximum(Wm.sum(axis), 1))
    Rs = sysrem(R, W0.astype(float), n_sysrem) if n_sysrem else R
    Rs = np.where(W0, Rs, 0.0)
    # clip 5-sigma outliers (cosmics/flare lines)
    for _ in range(2):
        sp, sj = wstd(Rs, W0, 1), wstd(Rs, W0, 0)
        sglob = np.sqrt(np.sum(np.where(W0, Rs ** 2, 0.0)) / max(W0.sum(), 1))
        sig = np.outer(sp, sj) / sglob  # sigma_ij = sigma_i * sigma_j / sigma_global
        sig = np.maximum(sig, 0.7 * np.nan_to_num(E))  # never below ~photon noise
        bad = np.abs(Rs) > 5 * sig
        W0 &= ~bad
        Rs = np.where(W0, Rs, 0.0)
    Wt = np.where(W0, 1.0 / np.where(sig > 0, sig, np.inf) ** 2, 0.0)
    out = dict(R=Rs, W=Wt, S=S, tau=tau, X=X, dpx=dpx, npix_used=int(W0.sum()))
    if return_model:
        out["Tm"] = Tm
    return out


# --------------------------------------------------------------------------------------- templates
def build_templates(xg, S, tau):
    lam_nm = np.exp(xg) / 10
    Slin = np.exp(S - np.nanmedian(S))
    Slin = np.nan_to_num(Slin, nan=1.0)
    # Earth-like planetary O2: 2 airmasses of Paranal O2 (empirical zenith optical depth), only in O2 bands
    o2win = ((lam_nm > 759) & (lam_nm < 771)) | ((lam_nm > 686) & (lam_nm < 696))
    tau_o2 = np.where(o2win, np.clip(tau, 0, 4.0), 0.0)
    T_o2 = np.exp(-2 * tau_o2)
    P = Slin * T_o2  # reflected spectrum of an Earth-like planet (continuum ~ 1)
    hp = lambda y: y - binned_smooth(y, np.ones(y.size, bool), width=600)
    return dict(P=P, Slin=Slin, T_o2=T_o2, full=hp(P - 1), o2=hp(Slin * (T_o2 - 1)) * o2win,
                star=hp(Slin - 1), lam_nm=lam_nm, o2win=o2win)


def ccf_epochs(R, W, Sdiv, U, kmax):
    """num_i(k) = sum_j R_ij W_ij/S_j U(j-k); den_i(k) = sum_j W_ij/S_j^2 U(j-k)^2, k in [-kmax, kmax]."""
    npx = R.shape[1]
    A = R * W / Sdiv[None]
    B = W / Sdiv[None] ** 2
    Ur, U2r = U[::-1], (U ** 2)[::-1]
    ks = np.arange(-kmax, kmax + 1)
    num = np.empty((R.shape[0], ks.size))
    den = np.empty_like(num)
    for i in range(R.shape[0]):
        cn = fftconvolve(A[i], Ur, mode="full")
        cd = fftconvolve(B[i], U2r, mode="full")
        idx = npx - 1 + ks  # full-conv index for lag k: sum_j a_j U(j-k)
        num[i], den[i] = cn[idx], cd[idx]
    return ks * DV, num, den


def kp_vsys_map(vgrid, num, den, phases, kps, vsys, v_orb, use_phase=True):
    eps = np.zeros((kps.size, vsys.size))
    sig = np.zeros_like(eps)
    s2p = np.sin(2 * np.pi * phases)
    c2p = np.cos(2 * np.pi * phases)
    for a, kp in enumerate(kps):
        sini = min(kp / v_orb, 1.0)
        g = lambert(np.arccos(np.clip(-sini * c2p, -1, 1))) if use_phase else np.ones_like(phases)
        vp = vsys[None, :] + kp * s2p[:, None]  # (nspec, nvsys)
        fi = np.clip((vp - vgrid[0]) / (vgrid[1] - vgrid[0]), 0, vgrid.size - 1.000001)
        i0 = fi.astype(int)
        fr = fi - i0
        nn = np.take_along_axis(num, i0, 1) * (1 - fr) + np.take_along_axis(num, i0 + 1, 1) * fr
        dd = np.take_along_axis(den, i0, 1) * (1 - fr) + np.take_along_axis(den, i0 + 1, 1) * fr
        Nsum = (g[:, None] * nn).sum(0)
        Dsum = (g[:, None] ** 2 * dd).sum(0)
        eps[a] = Nsum / Dsum
        sig[a] = 1 / np.sqrt(Dsum)
    return eps, sig


def injection_model(xg, tmpl, phases, kp, vsys, eps, v_orb):
    """Fractional flux to inject: eps * g_i * P(x - v_i)/S(x) (planet continuum included; removed by HP)."""
    sini = min(kp / v_orb, 1.0)
    g = lambert(np.arccos(np.clip(-sini * np.cos(2 * np.pi * phases), -1, 1)))
    j = np.arange(xg.size, dtype=float)
    out = np.empty((phases.size, xg.size))
    for i, ph in enumerate(phases):
        v = vsys + kp * np.sin(2 * np.pi * ph)
        Pv = np.interp(j - v / DV, j, tmpl["P"], left=1, right=1)
        out[i] = eps * g[i] * Pv / tmpl["Slin"]
    return out


def emp_snr(eps, sig, vsys, excl=15.0):
    snr = eps / sig
    far = np.abs(vsys) > excl
    s = np.std(snr[:, far])
    return snr / s, s


# ------------------------------------------------------------------------------- ephemeris refit
def fit_ephemeris(meta, P, Tc_guess=None, extra=()):
    """Circular-orbit fit of ESPRESSO QC CCF RVs at fixed P (+other planets), offsets pre/post 2019-06 fibre
    upgrade and post-2023 intervention; returns Tc nearest data mid-point, K and uncertainty."""
    meta = [m for m in meta if np.isfinite(m["rv"])]
    if len(meta) < 10:
        return dict(n=len(meta), note="too few QC CCF RVs for an ephemeris fit")
    t = np.array([m["bjd"] for m in meta])
    rv = np.array([m["rv"] for m in meta]) * 1e3
    er = np.array([m["rv_err"] for m in meta]) * 1e3
    er = np.sqrt(er ** 2 + 1.0 ** 2)  # 1 m/s jitter floor
    mjd = t - 2400000.5
    groups = np.digitize(mjd, [58660.0, 60130.0])
    cols = [(groups == g).astype(float) for g in np.unique(groups)]
    t0 = np.median(t)
    for Pp in [P] + [e[0] for e in extra]:
        cols += [np.sin(2 * np.pi * (t - t0) / Pp), np.cos(2 * np.pi * (t - t0) / Pp)]
    A = np.array(cols).T / er[:, None]
    coef, *_ = np.linalg.lstsq(A, rv / er, rcond=None)
    cov = np.linalg.inv(A.T @ A)
    k0 = len(np.unique(groups))
    s, c = coef[k0], coef[k0 + 1]
    K = np.hypot(s, c)
    # star RV = -K sin(2pi(t-Tc)/P) => s = -K cos(phi0'), c = K sin(...): solve phase of -sin
    # -K sin(w(t-Tc)) = -K sin(w(t-t0)) cos(w(t0-Tc)) - K cos(w(t-t0)) sin(w(t0-Tc))
    th = np.arctan2(-c, -s)  # = w (t0 - Tc)
    Tc = t0 - th / (2 * np.pi) * P
    # MC uncertainty on Tc
    draws = np.random.default_rng(1).multivariate_normal(coef, cov, 4000)
    thd = np.arctan2(-draws[:, k0 + 1], -draws[:, k0])
    dth = np.angle(np.exp(1j * (thd - th)))
    sK = np.std(np.hypot(draws[:, k0], draws[:, k0 + 1]))
    return dict(Tc=float(Tc), Tc_err_d=float(np.std(dth) / (2 * np.pi) * P), K_ms=float(K), K_err_ms=float(sK),
                n=int(t.size), rms_ms=float(np.std(rv - (A * er[:, None]) @ coef)))


# ------------------------------------------------------------------------------------ band indices
def band_tests(xg, F, M, meta, phases, v_orb, tau):
    lam = np.exp(xg) / 10
    X = np.array([m["airmass"] for m in meta])
    dpx = np.array([np.log((1 + m["berv"] / C) / (1 + m["rv_used"] / C)) / (DV / C) for m in meta])
    tclean = shift_rows(np.tile((tau < 0.03).astype(float), (len(meta), 1)), -dpx, fill=0) > 0.99  # <3% zenith depth
    Mm = M & tclean

    def band(a, b):
        sel = (lam > a) & (lam < b)
        return np.array([np.mean(F[i, sel][Mm[i, sel]]) if Mm[i, sel].sum() > 50 else np.nan for i in range(len(meta))])

    blue, red = band(650, 680), band(710, 750)
    f685, f740 = band(680, 690), band(730, 745)
    c_lo, c_hi = band(670, 680), band(745, 758)
    ha_core = np.array([np.mean(F[i, (lam > 656.20) & (lam < 656.36)]) for i in range(len(meta))])
    ha_ref = np.array([np.mean(F[i, ((lam > 655.0) & (lam < 655.4)) | ((lam > 657.2) & (lam < 657.6))])
                       for i in range(len(meta))])
    ha = ha_core / ha_ref
    res = {}
    for name, idx in {"red_edge_710_750_over_650_680": red / blue,
                      "fluor685_over_670_680": f685 / c_lo, "fluor740_over_745_758": f740 / c_hi}.items():
        y = np.log(idx)
        ok = np.isfinite(y) & np.isfinite(X)
        best = None
        for incl in (30, 60, 90):
            g = lambert(np.arccos(np.clip(-np.sin(np.radians(incl)) * np.cos(2 * np.pi * phases), -1, 1)))
            A = np.vstack([np.ones(ok.sum()), X[ok], g[ok]]).T
            if ok.sum() < 8:
                res.setdefault(name, {})["note"] = f"only {int(ok.sum())} epochs with clean band flux"
                continue
            coef, *_ = np.linalg.lstsq(A, y[ok], rcond=None)
            r = y[ok] - A @ coef
            s2 = np.sum(r ** 2) / max(ok.sum() - 3, 1)
            cov = s2 * np.linalg.pinv(A.T @ A)
            res.setdefault(name, {})[f"i{incl}"] = dict(amp=float(coef[2]), amp_err=float(np.sqrt(cov[2, 2])),
                                                         snr=float(coef[2] / np.sqrt(cov[2, 2])),
                                                         upper3sig=float(abs(coef[2]) + 3 * np.sqrt(cov[2, 2])))
        res.setdefault(name, {})["n_epochs"] = int(ok.sum())
        if ok.sum() < 8:
            continue
        resid = y[ok] - np.polyval(np.polyfit(X[ok], y[ok], 1), X[ok])
        hr = ha[ok]
        rr = stats.spearmanr(hr, resid)
        res[name]["airmass_detrended_rms"] = float(np.std(resid))
        res[name]["spearman_vs_Halpha"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))
    res["Halpha_index"] = dict(median=float(np.nanmedian(ha)), min=float(np.nanmin(ha)), max=float(np.nanmax(ha)),
                               n_flaring_gt_1p5x_median=int(np.sum(ha > 1.5 * np.nanmedian(ha))))
    per_epoch = dict(red_edge=(red / blue).tolist(), f685=(f685 / c_lo).tolist(), f740=(f740 / c_hi).tolist(),
                     halpha=ha.tolist())
    return res, per_epoch


# ------------------------------------------------------------------------------------------- main
_G = {}


def _inj_worker(job):
    name, kp_inj, eps_inj = job
    g = _G
    model = injection_model(g["xg"], g["tm"], g["phases"], kp_inj, 0.0, eps_inj, g["v_orb"])
    r2 = reduce(g["xg"], g["F"], g["E"], g["M"], g["meta"], n_sysrem=g["n_sysrem"], inject=model)
    U = g["tm"]["full"] if name == "full" else g["tm"]["o2"]
    vg, num, den = ccf_epochs(r2["R"], r2["W"], g["tm"]["Slin"], U, g["kmax"])
    kps, vsys = g["kps"], g["vsys"]
    eps, sig = kp_vsys_map(vg, num, den, g["phases"], kps, vsys, g["v_orb"])
    snr_e, scale = emp_snr(eps, sig, vsys)
    a = int(np.argmin(np.abs(kps - kp_inj)))
    b = int(np.argmin(np.abs(vsys)))
    thr = float(eps[a, b] / eps_inj)
    sig_e = float(sig[a, b] * scale)
    ipk = np.unravel_index(np.argmax(snr_e), snr_e.shape)
    d = dict(template=name, kp_inj=float(kp_inj), eps_inj=float(eps_inj), eps_rec=float(eps[a, b]), throughput=thr,
             snr_at_injection=float(snr_e[a, b]), sigma_eps_emp=sig_e,
             peak=dict(kp=float(kps[ipk[0]]), vsys=float(vsys[ipk[1]]), snr=float(snr_e[ipk])),
             eps_3sigma_limit=float(3 * sig_e / max(thr, 1e-6)))
    return d, eps, snr_e


def run(target, n_sysrem=2, quick=False):
    t_start = time.time()
    cfg = TARGETS[target]
    xg, F, E, M, meta = load_target(cfg)
    lam = np.exp(xg) / 10
    print(f"[{target}] loaded {len(meta)} spectra, grid {xg.size} px", flush=True)
    G, Mstar = 6.674e-20, cfg["Mstar"] * 1.989e30  # km^3 kg^-1 s^-2
    v_orb = np.sqrt(G * Mstar / (cfg["a_au"] * AU_KM))
    eph = None
    if cfg["refit"]:
        eph = fit_ephemeris(meta, cfg["P"], extra=cfg.get("other", []))
        Tc = eph["Tc"]
    else:
        Tc = cfg["Tc"]
        eph = fit_ephemeris(meta, cfg["P"])  # consistency check only
        if "Tc" in eph:
            eph["Tc_lit_minus_fit_cycles"] = float(((cfg["Tc"] - eph["Tc"]) / cfg["P"] + 0.5) % 1 - 0.5)
    bjd = np.array([m["bjd"] for m in meta])  # QC BJD is already mid-exposure (checked: MJD-OBS+450s+LTT)
    phases = ((bjd - Tc) / cfg["P"]) % 1.0
    print(f"[{target}] v_orb={v_orb:.1f} km/s, Tc={Tc:.3f}, RV-fit {eph}", flush=True)

    red = reduce(xg, F, E, M, meta, n_sysrem=n_sysrem)
    tm = build_templates(xg, red["S"], red["tau"])
    kmax = int(160 / DV)
    kps = np.arange(0, 101, 1.0)
    vsys = np.arange(-40, 40.01, 0.5)
    tmpl_masks = {"full": np.ones(xg.size, bool), "o2": tm["o2win"]}
    results = dict(target=target, planet=cfg["planet"], n_spectra=len(meta), ephemeris=dict(P=cfg["P"], Tc=Tc,
                   ref=cfg["eph_ref"], rv_fit=eph), v_orb_kms=float(v_orb), n_sysrem=n_sysrem,
                   time_span_d=float(bjd.max() - bjd.min()), total_exptime_h=float(sum(m["exptime"] for m in meta) / 3600),
                   median_snr=float(np.median([m["snr"] for m in meta])), airmass_range=[float(red["X"].min()), float(red["X"].max())],
                   berv_range=[float(min(m["berv"] for m in meta)), float(max(m["berv"] for m in meta))],
                   phase_coverage=dict(n_bins_10_filled=int(np.unique((phases * 10).astype(int)).size),
                                       phases=phases.round(4).tolist()),
                   o2_template=dict(A_band_mean_depth_2am=float(1 - tm["T_o2"][(lam > 759) & (lam < 771)].mean()),
                                    B_band_mean_depth_2am=float(1 - tm["T_o2"][(lam > 686) & (lam < 696)].mean()),
                                    A_band_max_tau_zenith=float(red["tau"][(lam > 759) & (lam < 771)].max())),
                   npix_used=red["npix_used"])
    maps = {}
    ccf_store = {}
    expected_kp = v_orb * np.sin(np.radians(60))
    sel_kp = int(np.argmin(np.abs(kps - expected_kp)))
    def zm(U, m):  # zero-mean template inside its window (avoid DC correlation with residual offsets)
        return np.where(m, U - U[m].mean(), 0.0)

    for name, U in [("full", tm["full"]), ("o2", tm["o2"])] + \
            [(f"star_{w}", zm(tm["star"], (lam > a) & (lam < b))) for w, (a, b) in WINDOWS.items()]:
        vg, num, den = ccf_epochs(red["R"], red["W"], tm["Slin"], U, kmax)
        eps, sig = kp_vsys_map(vg, num, den, phases, kps, vsys, v_orb)
        snr_e, scale = emp_snr(eps, sig, vsys)
        phys = (kps[:, None] >= 5) & (kps[:, None] <= v_orb * 1.02) & (np.abs(vsys[None]) <= 3)
        ib = np.unravel_index(np.argmax(np.where(phys, snr_e, -np.inf)), snr_e.shape)
        ig = np.unravel_index(np.argmax(np.abs(snr_e)), snr_e.shape)
        sig_emp = sig * scale
        maps[name] = dict(eps=eps, snr=snr_e)
        # phase-shuffle null: permute epoch phases, recompute max S/N in the physical box (same noise scale)
        rng = np.random.default_rng(42)
        kps_p = kps[(kps >= 5) & (kps <= v_orb * 1.02)]
        vs_p = vsys[np.abs(vsys) <= 3]
        null_max = []
        for _ in range(300 if not quick else 50):
            e0, s0 = kp_vsys_map(vg, num, den, rng.permutation(phases), kps_p, vs_p, v_orb)
            null_max.append(np.max(e0 / s0 / scale))
        null_max = np.array(null_max)
        fap = float((np.sum(null_max >= snr_e[ib]) + 1) / (null_max.size + 1))
        # cyclic-ephemeris null: shift all phases by the same offset (keeps season/BERV-phase correlations)
        cyc_max = []
        for dph in np.linspace(0.1, 0.9, 161):
            e0, s0 = kp_vsys_map(vg, num, den, (phases + dph) % 1, kps_p, vs_p, v_orb)
            cyc_max.append(np.max(e0 / s0 / scale))
        cyc_max = np.array(cyc_max)
        fap_cyc = float((np.sum(cyc_max >= snr_e[ib]) + 1) / (cyc_max.size + 1))
        a_km = cfg["a_au"] * AU_KM
        rp_implied = a_km * np.sqrt(max(eps[ib], 0) / 0.3) / R_EARTH_KM
        ccf_store[name] = (num, den)
        results.setdefault("ccf", {})[name] = dict(
            noise_scale_emp_over_formal=float(scale),
            best_physical=dict(kp=float(kps[ib[0]]), vsys=float(vsys[ib[1]]), snr=float(snr_e[ib]), eps=float(eps[ib]),
                               fap_phase_shuffle=fap, null_max_snr_median=float(np.median(null_max)),
                               null_max_snr_p99=float(np.percentile(null_max, 99)),
                               fap_cyclic_ephemeris=fap_cyc, cyclic_max_snr_median=float(np.median(cyc_max)),
                               implied_radius_Re_if_real_Ag0p3=float(rp_implied)),
            global_max_abs=dict(kp=float(kps[ig[0]]), vsys=float(vsys[ig[1]]), snr=float(snr_e[ig])),
            sigma_eps_emp_at_kp_sin60=float(np.median(sig_emp[sel_kp, np.abs(vsys) <= 3])),
            frac_map_abs_snr_gt3=float(np.mean(np.abs(snr_e) > 3)),
            sigma_eps_emp_vs_kp=[float(np.median(sig_emp[a, np.abs(vsys) <= 3])) for a in range(0, kps.size, 10)])
        print(f"[{target}] {name}: best-phys SNR {snr_e[ib]:.2f} @Kp={kps[ib[0]]} Vsys={vsys[ib[1]]}; "
              f"FAP shuffle {fap:.3f} (null med {np.median(null_max):.2f}) cyclic {fap_cyc:.3f}; Rp_impl {rp_implied:.0f} Re; sigma_eps(Kp~{expected_kp:.0f})={results['ccf'][name]['sigma_eps_emp_at_kp_sin60']:.2e}", flush=True)

    # ---------------- SysRem-depth sensitivity (full template, no injection) ----------------
    sweep = {}
    for ns in (0, 1, 2, 4, 6):
        rr = red if ns == n_sysrem else reduce(xg, F, E, M, meta, n_sysrem=ns)
        vg_, nu_, de_ = ccf_epochs(rr["R"], rr["W"], tm["Slin"], tm["full"], kmax)
        e_, s_ = kp_vsys_map(vg_, nu_, de_, phases, kps, vsys, v_orb)
        z_, sc_ = emp_snr(e_, s_, vsys)
        phys = (kps[:, None] >= 5) & (kps[:, None] <= v_orb * 1.02) & (np.abs(vsys[None]) <= 3)
        sweep[str(ns)] = dict(best_phys_snr=float(np.max(np.where(phys, z_, -np.inf))),
                              sigma_eps_emp=float(np.median((s_ * sc_)[sel_kp, np.abs(vsys) <= 3])))
    results["sysrem_sweep_full"] = sweep
    print(f"[{target}] sysrem sweep {sweep}", flush=True)
    np.savez_compressed(DATA / f"ccf_{target}.npz", vgrid=vg, phases=phases,
                        **{f"{k}_num": v[0] for k, v in ccf_store.items()},
                        **{f"{k}_den": v[1] for k, v in ccf_store.items()})

    # ---------------- injection-recovery (full pipeline re-run, parallel) ----------------
    _G.update(xg=xg, F=F, E=E, M=M, meta=meta, tm=tm, phases=phases, kps=kps, vsys=vsys, v_orb=v_orb,
              n_sysrem=n_sysrem, kmax=kmax)
    kp_list = [expected_kp] if quick else [expected_kp, v_orb * np.sin(np.radians(30)), v_orb]
    jobs = [(name, float(kp), 8 * results["ccf"][name]["sigma_eps_emp_at_kp_sin60"]) for kp in kp_list
            for name in ("full", "o2")]
    ctx = mp.get_context("fork")
    with ctx.Pool(min(len(jobs), 3)) as pool:
        out = pool.map(_inj_worker, jobs)
    inj = []
    for (name, kp_inj, eps_inj), (d, eps, snr_e) in zip(jobs, out):
        inj.append(d)
        if name == "full" and kp_inj == float(expected_kp):
            maps["inj_full"] = dict(eps=eps, snr=snr_e)
        print(f"[{target}] inject {name} Kp={kp_inj:.1f} eps={eps_inj:.2e}: throughput {d['throughput']:.2f}, "
              f"SNR {d['snr_at_injection']:.1f}, peak {d['peak']}, 3sig lim {d['eps_3sigma_limit']:.2e}", flush=True)
    # verification injections at the derived 3-sigma limits (expected Kp)
    lim_full = [d for d in inj if d["template"] == "full" and d["kp_inj"] == float(expected_kp)][0]["eps_3sigma_limit"]
    lim_o2c = [d for d in inj if d["template"] == "o2" and d["kp_inj"] == float(expected_kp)][0]["eps_3sigma_limit"]
    with ctx.Pool(2) as pool:
        chk = pool.map(_inj_worker, [("full", float(expected_kp), lim_full), ("o2", float(expected_kp), lim_o2c)])
    results["injection_at_limit_check"] = {
        "full": dict(eps_inj=lim_full, snr_recovered=chk[0][0]["snr_at_injection"]),
        "o2": dict(eps_inj=lim_o2c, snr_recovered=chk[1][0]["snr_at_injection"])}
    print(f"[{target}] check injections at 3-sig limit -> {results['injection_at_limit_check']}", flush=True)
    results["injection_recovery"] = inj

    # ---------------- photon-noise-limited sensitivity (DRS ERR arrays, same pixel mask) ----------------
    Wph = np.where(red["W"] > 0, 1.0 / np.where(np.isfinite(E) & (E > 0), E, np.inf) ** 2, 0.0)
    phot = {}
    for name in ("full", "o2"):
        U = tm["full"] if name == "full" else tm["o2"]
        vg_, nu_, de_ = ccf_epochs(np.zeros_like(red["R"]), Wph, tm["Slin"], U, kmax)
        _, s_ = kp_vsys_map(vg_, nu_, de_, phases, np.array([expected_kp]), np.array([0.0]), v_orb)
        phot[name] = float(s_[0, 0])
    results["photon_noise_sigma_eps_at_kp_sin60"] = phot

    # ---------------- band-index (low-resolution) tests ----------------
    bres, per_epoch = band_tests(xg, F, M, meta, phases, v_orb, red["tau"])
    results["band_tests"] = bres

    # ---------------- expectations & ELT/ANDES projection ----------------
    rp_re = cfg["msini"] ** 0.27 if cfg["msini"] < 2 else min(cfg["msini"] ** 0.27, 1.8)
    ratio = (rp_re * R_EARTH_KM / (cfg["a_au"] * AU_KM)) ** 2
    eps_exp = 0.3 * ratio
    lim_full_best = min(d["eps_3sigma_limit"] for d in inj if d["template"] == "full")
    lim_o2 = [d for d in inj if d["template"] == "o2" and d["kp_inj"] == expected_kp][0]["eps_3sigma_limit"]
    T_arch_h = results["total_exptime_h"]
    area_ratio = 978.0 / 50.3  # ELT / VLT-UT collecting area
    proj = {"assumptions": "T = T_archive * (sigma_now / (eps_expected/5))^2 / (A_ELT/A_VLT=19.4) * leak / 0.8; "
                           "leak = stellar flux fraction at planet position (1 = seeing-limited, no spatial "
                           "separation; 1e-2..1e-4 = ELT AO/coronagraphic suppression at ~10 lambda/D); "
                           "'empirical' uses the injection-calibrated archive limit, 'photon' the DRS photon "
                           "noise of the same pixels (systematics-free ideal)"}
    for leak in (1.0, 1e-2, 1e-3, 1e-4):
        for label, sig_now in (("full_empirical", lim_full_best / 3), ("o2_empirical", lim_o2 / 3),
                               ("full_photon", phot["full"]), ("o2_photon", phot["o2"])):
            T = T_arch_h * (sig_now / (eps_exp / 5)) ** 2 / area_ratio * leak / 0.8
            proj[f"{label}_leak{leak:g}_hours"] = float(T)
    sep_mas = cfg["a_au"] / cfg["dist_pc"] * 1e3
    results["expectation"] = dict(Rp_assumed_Re=float(rp_re), Ag=0.3, eps_full_phase_expected=float(eps_exp),
                                  ang_sep_mas=float(sep_mas), sep_lambda_over_D_ELT_760nm=float(sep_mas / (0.76e-6 / 39 * 206265e3)),
                                  archive_3sig_limit_full=float(lim_full_best), archive_3sig_limit_o2=float(lim_o2),
                                  factor_above_expected_full=float(lim_full_best / eps_exp),
                                  factor_above_expected_o2=float(lim_o2 / eps_exp))
    results["elt_andes_projection_hours_for_5sigma"] = proj
    results["runtime_s"] = time.time() - t_start
    np.savez_compressed(DATA / f"maps_{target}.npz", kps=kps, vsys=vsys, phases=phases,
                        **{f"{k}_{q}": v[q] for k, v in maps.items() for q in v}, lam_nm=lam, tau=red["tau"],
                        S=red["S"], T_o2=tm["T_o2"], **{f"band_{k}": np.array(v) for k, v in per_epoch.items()},
                        airmass=red["X"], bjd=bjd)
    json.dump(results, open(DATA / f"results_{target}.json", "w"), indent=1)
    print(f"[{target}] done in {results['runtime_s']:.0f}s", flush=True)
    return results


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--sysrem", type=int, default=2)
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    run(a.target, a.sysrem, a.quick)
