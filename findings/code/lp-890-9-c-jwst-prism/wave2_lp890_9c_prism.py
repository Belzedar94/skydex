#!/usr/bin/env python3
"""Wave-2 W2-2: LP 890-9 c JWST NIRSpec PRISM (GO 7073) multi-visit transmission spectroscopy.

Inputs: data/wave2_lp890_9c/<visit>_reduced.npz from wave2_lp890_9c_fetch.py (real MAST level-3 x1dints).
Stages
  1. Joint white-light fit (0.6-5.3 um): shared a/Rs, b, quadratic LD; per-visit Tc, Rp/Rs, quadratic baseline.
     Flare / LP 890-9 b overlap / ramp diagnostics per visit.
  2. Spectroscopic light curves (0.1-um bins, 0.7-5.0 um), divide-white common-mode correction, joint
     per-bin fit with shared LD and per-visit Rp/Rs + linear baseline. Inverse-variance stack + visit chi2.
  3. Model comparison: flat / H2-rich (grid of metallicity x cloud top) / secondary (mu scan) / TLS
     (BT-Settl spots+faculae). Molecular + BVOC matched-filter residual tests (stack + per visit).
  4. Morning-vs-evening chromatic limb asymmetry from ingress-minus-egress residuals, calibrated with a
     two-semicircle planet model.
Outputs: results/wave2_lp890_9c.json, figures/wave2_lp890_9c_spectrum.png
"""
from __future__ import annotations

import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
from scipy.stats import chi2 as chi2dist, norm

ROOT = Path(os.environ.get("EXO_ROOT", Path(__file__).resolve().parent))
DATA = ROOT / "data" / "wave2_lp890_9c"
VISITS_C = ["o051", "o052", "o059", "o063", "o066", "o055", "o062", "o057", "o077",
          "o060", "o061", "o065", "o068", "o058", "o064", "o056", "o054"]
VISITS_B = ["o041", "o042", "o043", "o044", "o045", "o046", "o047", "o048"]
# Delrez et al. 2022 ephemerides. W2_PLANET=b runs the same pipeline on LP 890-9 b as a same-star control.
import os
PLANET = os.environ.get("W2_PLANET", "c")
EPH = {"c": (8.457463, 2459520.70598, 55.94, 0.697, 0.9593 / 24), "b": (2.7299025, 2459447.82637, 26.32, 0.15, 0.8457 / 24)}
P_C, T0_C, ARS0, B0, _ = EPH[PLANET]           # target planet
P_B, T0_B, _, _, DUR_B = EPH["b" if PLANET == "c" else "c"]  # other planet (masked)
VISITS = VISITS_C if PLANET == "c" else VISITS_B
SUFFIX = "" if PLANET == "c" else "_bcontrol"
RS_KM = 0.1556 * 695700.0
RE_KM = 6371.0
TBIN = 3          # x 10-int bins -> 30 integrations (~34 s)
TRIM_MIN = 15.0   # minutes trimmed at exposure start (settling ramp)
EDGES = np.round(np.linspace(0.7, 5.0, 44), 4)  # 43 bins, 0.1 um

# ----------------------------------------------------------------------------------------------
# transit models
NR = 1500
RG = (np.arange(NR) + 0.5) / NR
DR = 1.0 / NR
MU = np.sqrt(1 - RG ** 2)


def q2u(q1, q2):
    s = np.sqrt(q1)
    return 2 * s * q2, s * (1 - 2 * q2)


def occult(z, p, u1, u2):
    I = 1 - u1 * (1 - MU) - u2 * (1 - MU) ** 2
    norm_ = np.sum(I * 2 * np.pi * RG) * DR
    out = np.ones_like(z)
    m = z < 1 + p
    if m.any():
        zz = z[m][:, None]
        r = RG[None, :]
        c = (r ** 2 + zz ** 2 - p ** 2) / (2 * r * np.maximum(zz, 1e-12))
        th = np.arccos(np.clip(c, -1, 1))
        inside = (r + zz) <= p
        outside = np.abs(r - zz) >= p
        th = np.where(inside, np.pi, np.where(outside, 0.0, th))
        out[m] = 1 - (I * 2 * th * r).sum(1) * DR / norm_
    return out


def zpos(t, tc, ars, b, P=None):
    P = P_C if P is None else P
    ph = 2 * np.pi * (t - tc) / P
    inc_cos = b / ars
    x = ars * np.sin(ph)
    y = ars * inc_cos * np.cos(ph)
    z = np.sqrt(x ** 2 + y ** 2)
    return np.where(np.cos(ph) > 0, z, 1e3), x, y


# two-semicircle (leading = morning, trailing = evening) planet on a polar grid
NRHO, NTH = 60, 120


def occult_asym(t, tc, ars, b, pm, pe, u1, u2):
    _, X, Y = zpos(t, tc, ars, b)
    I = lambda r: np.where(r < 1, 1 - u1 * (1 - np.sqrt(np.clip(1 - r ** 2, 0, 1))) - u2 * (1 - np.sqrt(np.clip(1 - r ** 2, 0, 1))) ** 2, 0.0)
    norm_ = np.sum((1 - u1 * (1 - MU) - u2 * (1 - MU) ** 2) * 2 * np.pi * RG) * DR
    th = (np.arange(NTH) + 0.5) / NTH * 2 * np.pi
    lead = np.cos(th) > 0  # +x is direction of motion
    out = np.ones_like(t)
    for half, p in ((lead, pm), (~lead, pe)):
        rho = (np.arange(NRHO) + 0.5) / NRHO * p
        w = rho[:, None] * (p / NRHO) * (2 * np.pi / NTH) * np.ones((1, half.sum()))
        px = rho[:, None] * np.cos(th[half])[None, :]
        py = rho[:, None] * np.sin(th[half])[None, :]
        for i in range(len(t)):
            if abs(X[i]) > 1.2:
                continue
            r = np.hypot(X[i] + px, Y[i] + py)
            out[i] -= np.sum(w * I(r)) / norm_
    return out


# ----------------------------------------------------------------------------------------------
def load_visit(v):
    d = np.load(DATA / f"{v}_reduced.npz")
    t, w, we = d["t"], d["white"], d["white_err"]
    tb10, fb, eb, wl, colbad = d["tb"], d["fb"].astype(float), d["eb"].astype(float), d["wl"], d["col_bad"]
    nb = len(tb10) // TBIN
    tb = tb10[: nb * TBIN].reshape(nb, TBIN).mean(1)
    fb = fb[: nb * TBIN].reshape(nb, TBIN, -1).mean(1)
    eb = np.sqrt((eb[: nb * TBIN].reshape(nb, TBIN, -1) ** 2).sum(1)) / TBIN
    K = 10 * TBIN
    nw = len(t) // K
    tw = t[: nw * K].reshape(nw, K).mean(1)
    fw = w[: nw * K].reshape(nw, K).mean(1)
    ew = np.sqrt((we[: nw * K].reshape(nw, K) ** 2).sum(1)) / K
    n = min(nb, nw)
    tw, fw, ew, tb, fb, eb = tw[:n], fw[:n], ew[:n], tb[:n], fb[:n], eb[:n]
    keep = tw > t[0] + TRIM_MIN / 1440
    # gross white-light outliers (e.g. corrupted final integrations): >15 robust sigma from a running median
    from scipy.ndimage import median_filter as _mf
    rmed = _mf(fw, size=15, mode="constant", cval=float(np.median(fw)))
    dev = fw - rmed
    keep &= np.abs(dev) < 15 * 1.4826 * np.median(np.abs(dev - np.median(dev)))
    # LP 890-9 b transit overlap mask
    nB = np.round((tw.mean() - T0_B) / P_B)
    tcb = T0_B + nB * P_B
    bmask = np.abs(tw - tcb) < 0.6 * DUR_B + 0.25 / 24
    keep &= ~bmask
    med = np.median(fw[keep])
    return dict(visit=v, t=tw[keep], f=fw[keep] / med, e=ew[keep] / med, tb=tb[keep], fb=fb[keep], eb=eb[keep],
                wl=wl, colbad=colbad, tcb=float(tcb), b_in_window=bool(bmask.any()), n_bmask=int(bmask.sum()),
                meta=json.loads(str(d["meta"])))


def box_tc(V):
    nC = np.round((V["t"].mean() - T0_C) / P_C)
    tcp = T0_C + nC * P_C
    grid = tcp + np.linspace(-0.12, 0.12, 2401)
    best, bt = -1, tcp
    for tc in grid:
        m = np.abs(V["t"] - tc) < 0.35 / 24
        if m.sum() < 5:
            continue
        s = 1 - V["f"][m].mean()
        if s > best:
            best, bt = s, tc
    return bt, tcp


def beta_factor(res, sig, maxn=15):
    bs = []
    for n in range(4, maxn + 1):
        m = len(res) // n
        if m < 8:
            break
        rb = res[: m * n].reshape(m, n).mean(1)
        expect = sig / np.sqrt(n) * np.sqrt(m / (m - 1))
        bs.append(np.std(rb) / expect)
    return float(max(1.0, np.median(bs))) if bs else 1.0


# ----------------------------------------------------------------------------------------------
def white_fit(Vs):
    nv = len(Vs)
    for V in Vs:
        V["tc0"], V["tcpred"] = box_tc(V)
        V["tm"] = V["t"].mean()
        V["trel"] = V["t"] - V["tc0"]  # relative time: avoids float64 precision loss at BJD ~2.46e6
    # params: ars, b, q1, q2 | per visit: dtc(min), p, c0, c1, c2
    ng, npv = 4, 5
    x0 = [ARS0, B0, 0.4, 0.3]
    lo = [20, 0.0, 0.0, 0.0]
    hi = [120, 0.98, 1.0, 1.0]
    for V in Vs:
        x0 += [0.0, 0.082, 1.0, 0.0, 0.0]
        lo += [-15, 0.04, 0.9, -1, -10]
        hi += [15, 0.13, 1.1, 1, 10]
    x0, lo, hi = map(np.array, (x0, lo, hi))
    sig = [V["e"].copy() for V in Vs]
    masks = [np.ones(len(V["t"]), bool) for V in Vs]

    def model_v(x, i):
        V = Vs[i]
        ars, b, q1, q2 = x[:4]
        dtc, p, c0, c1, c2 = x[ng + npv * i: ng + npv * (i + 1)]
        u1, u2 = q2u(q1, q2)
        z, _, _ = zpos(V["trel"], dtc / 1440, ars, b)
        dt = V["t"] - V["tm"]
        return occult(z, p, u1, u2) * (c0 + c1 * dt + c2 * dt ** 2)

    def resid(x):
        return np.concatenate([((V["f"] - model_v(x, i)) / sig[i])[masks[i]] for i, V in enumerate(Vs)])

    def sparsity():
        rows = sum(int(m.sum()) for m in masks)
        S = lil_matrix((rows, len(x0)), dtype=int)
        r0 = 0
        for i, m in enumerate(masks):
            n = int(m.sum())
            S[r0:r0 + n, :ng] = 1
            S[r0:r0 + n, ng + npv * i: ng + npv * (i + 1)] = 1
            r0 += n
        return S

    sol = least_squares(resid, x0, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    # noise re-estimation + flare clipping (positive 4-sigma runs) + beta
    flares = {}
    betas = []
    for it in range(2):
        for i, V in enumerate(Vs):
            r = V["f"] - model_v(sol.x, i)
            s = 1.4826 * np.median(np.abs(r - np.median(r)))
            # rolling 5-bin mean to catch flares
            k = 5
            rm = np.convolve(r, np.ones(k) / k, mode="same")
            fl = rm > 4.0 * s / np.sqrt(k)
            # grow flare mask by 10 bins after (decay)
            grown = fl.copy()
            for j in np.where(fl)[0]:
                grown[j: j + 10] = True
            pt = np.abs(r) > 5 * s
            masks[i] = ~(grown | pt)
            flares[V["visit"]] = dict(n_flare_bins=int(grown.sum()), max_roll_sigma=float((rm / (s / np.sqrt(k))).max()),
                                      t_flare=[float(x) for x in V["t"][fl][:5]])
            sig[i] = np.full(len(r), np.std(r[masks[i]]))
        sol = least_squares(resid, sol.x, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    betas = []
    for i, V in enumerate(Vs):
        r = (V["f"] - model_v(sol.x, i))[masks[i]]
        bf = beta_factor(r, np.std(r))
        betas.append(bf)
        sig[i] = sig[i] * bf
    sol = least_squares(resid, sol.x, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    J = sol.jac.toarray() if hasattr(sol.jac, "toarray") else sol.jac
    cov = np.linalg.pinv(J.T @ J)
    err = np.sqrt(np.diag(cov))
    x = sol.x
    out = dict(ars=x[0], ars_err=err[0], b=x[1], b_err=err[1], q1=x[2], q2=x[3])
    u1, u2 = q2u(x[2], x[3])
    out.update(u1=u1, u2=u2)
    per = []
    for i, V in enumerate(Vs):
        dtc, p = x[ng + npv * i], x[ng + npv * i + 1]
        r = (V["f"] - model_v(x, i))[masks[i]]
        tc = V["tc0"] + dtc / 1440
        V["tc"] = tc
        V["wmodel_transit"] = occult(zpos(V["trel"], dtc / 1440, x[0], x[1])[0], p, u1, u2)
        V["wsys"] = V["f"] / V["wmodel_transit"]
        V["wmask"] = masks[i]
        per.append(dict(visit=V["visit"], tc_bjd=tc, tc_err_min=err[ng + npv * i], o_minus_c_min=(tc - V["tcpred"]) * 1440,
                        rprs=p, rprs_err=err[ng + npv * i + 1], depth_ppm=p ** 2 * 1e6, depth_err_ppm=2 * p * err[ng + npv * i + 1] * 1e6,
                        rms_ppm=float(np.std(r) * 1e6), photon_ppm=float(np.median(V["e"]) * 1e6), beta=betas[i],
                        n_pts=int(masks[i].sum()), b_transit_in_window=V["b_in_window"], b_masked_bins=V["n_bmask"],
                        b_tc_offset_h=(V["tcb"] - tc) * 24, flare=flares[V["visit"]], date=V["meta"].get("DATE-BEG")))
    out["visits"] = per
    out["chi2_red"] = float(np.sum(sol.fun ** 2) / (len(sol.fun) - len(x)))
    return out


# ----------------------------------------------------------------------------------------------
def spec_lightcurves(Vs, edges):
    for V in Vs:
        wl, cb = V["wl"], V["colbad"]
        lcs, errs = [], []
        for lo_, hi_ in zip(edges[:-1], edges[1:]):
            m = (wl >= lo_) & (wl < hi_) & ~cb
            s = V["fb"][:, m].sum(1)
            e = np.sqrt((V["eb"][:, m] ** 2).sum(1))
            # divide-white common mode (white-light systematics)
            sc = s / V["wsys"]
            med = np.median(sc)
            lcs.append(sc / med)
            errs.append(e / V["wsys"] / med)
        V["slc"] = np.array(lcs)
        V["slc_e"] = np.array(errs)
        V["dtm"] = V["t"] - V["t"].mean()


_G = {}


def _init(Vs, ars, b, ld=None):
    _G["ld"] = ld
    _G["Vs"] = Vs
    _G["ars"] = ars
    _G["b"] = b
    _G["z"] = [zpos(V["t"] - V["tc"], 0.0, ars, b)[0] for V in Vs]


def fit_bin(k):
    Vs = _G["Vs"]
    nv = len(Vs)
    masks = [V["wmask"].copy() for V in Vs]
    sig = [V["slc_e"][k].copy() for V in Vs]

    ld = _G.get("ld")

    def model_v(x, i):
        u1, u2 = (ld[0][k], ld[1][k]) if ld is not None else q2u(x[0], x[1])
        p, c0, c1 = x[2 + 3 * i: 5 + 3 * i]
        return occult(_G["z"][i], p, u1, u2) * (c0 + c1 * Vs[i]["dtm"])

    def resid(x):
        return np.concatenate([((V["slc"][k] - model_v(x, i)) / sig[i])[masks[i]] for i, V in enumerate(Vs)])

    def sparsity():
        rows = sum(int(m.sum()) for m in masks)
        S = lil_matrix((rows, 2 + 3 * nv), dtype=int)
        r0 = 0
        for i, m in enumerate(masks):
            n = int(m.sum())
            S[r0:r0 + n, :2] = 1
            S[r0:r0 + n, 2 + 3 * i: 5 + 3 * i] = 1
            r0 += n
        return S

    x0 = np.array([0.3, 0.3] + [0.082, 1.0, 0.0] * nv)
    lo = np.array([0, 0] + [0.0, 0.9, -1] * nv)
    hi = np.array([1, 1] + [0.2, 1.1, 1] * nv)
    sol = least_squares(resid, x0, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    for i, V in enumerate(Vs):
        r = V["slc"][k] - model_v(sol.x, i)
        s = np.std(r[masks[i]])
        masks[i] &= np.abs(r) < 5 * s
        sig[i] = np.full(len(r), np.std(r[masks[i]]))
    sol = least_squares(resid, sol.x, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    betas = []
    for i, V in enumerate(Vs):
        r = (V["slc"][k] - model_v(sol.x, i))[masks[i]]
        bf = beta_factor(r, np.std(r))
        betas.append(bf)
        sig[i] = sig[i] * bf
    sol = least_squares(resid, sol.x, bounds=(lo, hi), jac_sparsity=sparsity(), x_scale="jac")
    J = sol.jac.toarray()
    cov = np.linalg.pinv(J.T @ J)
    err = np.sqrt(np.diag(cov))
    p = sol.x[2::3]
    pe = err[2::3]
    resids = [(Vs[i]["slc"][k] - model_v(sol.x, i)) for i in range(nv)]
    u1, u2 = (ld[0][k], ld[1][k]) if ld is not None else q2u(sol.x[0], sol.x[1])
    return dict(k=k, q1=sol.x[0], q2=sol.x[1], u1=u1, u2=u2, p=p.tolist(), pe=pe.tolist(), betas=betas,
                rms=[float(np.std(r[m])) for r, m in zip(resids, masks)],
                resid=[r.tolist() for r in resids], masks=[m.tolist() for m in masks])


def ivw(d, e):
    d, e = np.asarray(d), np.asarray(e)
    w = 1 / e ** 2
    mu = np.sum(w * d) / np.sum(w)
    s = np.sqrt(1 / np.sum(w))
    c2 = float(np.sum(((d - mu) / e) ** 2))
    dof = len(d) - 1
    return mu, s, c2, dof


# ----------------------------------------------------------------------------------------------
# Atmosphere models
KB, AMU = 1.380649e-23, 1.66054e-27
TEQ = 272.0
MP_ME = 2.7  # assumed (Chen & Kipping 2017 for 1.37 Re; archive gives only M < 25 Me)
RP_KM = 1.367 * RE_KM
G = 9.81 * MP_ME / 1.367 ** 2
AMAGAT = 2.6867811e19
TPL = np.load(ROOT / "data/lane3_jwst_bvoc/opacity/templates_lane3.npz")
TWL = TPL["wl"]


def xs(sp):
    s = np.nan_to_num(np.asarray(TPL[sp], float))
    return np.clip(s, 0, None)


def rayleigh_H2(wl_um):
    la = wl_um * 1e4
    return 8.14e-13 / la ** 4 + 1.28e-6 / la ** 6 + 1.61 / la ** 8


def transmission(mix: dict, mu: float, p_cloud_bar: float = 10.0, bg="H2"):
    """Isothermal layered transmission depth (ppm relative, arbitrary offset) on the template grid."""
    H = KB * TEQ / (mu * AMU * G)  # m
    Hcm = H * 100
    R0 = RP_KM * 1e5
    n0 = p_cloud_bar * 1e5 / (KB * TEQ) / 1e6  # cm^-3 at cloud top / reference level
    z = np.linspace(0, 50 * Hcm, 1500)
    n = n0 * np.exp(-z / Hcm)
    sig = np.zeros_like(TWL)
    for sp, x in mix.items():
        sig += x * xs(sp)
    ray = rayleigh_H2(TWL) * (1.0 if bg == "H2" else (4.6 if bg == "N2" else 10.0))
    sig += ray
    tau = np.outer(sig, n) * np.sqrt(2 * np.pi * R0 * Hcm)
    if bg == "H2":
        k_cia = xs("CIA_H2H2") / AMAGAT ** 2  # cm^5
        xh2 = 0.85
        tau += np.outer(k_cia * xh2 ** 2, n ** 2) * np.sqrt(np.pi * R0 * Hcm)
    r = R0 + z
    A = 2 * np.trapezoid(r[None, :] * (1 - np.exp(-tau)), z, axis=1)
    depth = (R0 ** 2 + A) / (RS_KM * 1e5) ** 2
    return depth * 1e6


def bin_model(m_ppm, edges):
    out = []
    for lo_, hi_ in zip(edges[:-1], edges[1:]):
        s = (TWL >= lo_) & (TWL < hi_)
        out.append(np.mean(m_ppm[s]))
    return np.array(out)


def fit_offset(d, e, m):
    """chi2 of data vs model shape with free additive offset."""
    w = 1 / e ** 2
    off = np.sum(w * (d - m)) / np.sum(w)
    return float(np.sum(((d - m - off) / e) ** 2)), off


def tls_models(edges, wl_c):
    S = np.load(DATA / "btsettl" / "btsettl_logg5_R1000.npz")
    swl = S["wl"]

    def binS(T):
        f = S[str(int(T))]
        return np.array([np.mean(f[(swl >= a) & (swl < b_)]) for a, b_ in zip(edges[:-1], edges[1:])])

    phot = binS(2900) * 0.5 + binS(2800) * 0.5  # Teff 2850 K
    out = []
    for T in [2300, 2400, 2500, 2600, 2700, 3000, 3100, 3200, 3300, 3400, 3500, 3600]:
        het = binS(T)
        ratio = het / phot
        out.append((T, ratio))
    return out


def fit_tls(d, e, ratios):
    """depth_obs = D0 / (1 - f (1 - S_het/S_phot)). Grid over T_het, f; free D0 (analytic)."""
    best = (np.inf, None)
    grid = []
    for T, ratio in ratios:
        for f in np.linspace(0.0, 0.6, 121):
            eps = 1 / (1 - f * (1 - ratio))
            w = eps ** 2 / e ** 2
            D0 = np.sum(w * d / eps) / np.sum(w)
            c2 = float(np.sum(((d - D0 * eps) / e) ** 2))
            grid.append((T, f, c2, D0))
            if c2 < best[0]:
                best = (c2, (T, f, D0))
    return best, grid


def mf_template(sp, vmr, mu, bg, edges, window=None):
    mb = bin_model(transmission({sp: vmr}, mu, 1.0, bg), edges)
    m0 = bin_model(transmission({}, mu, 1.0, bg), edges)
    sh = np.clip(mb - m0, 0, None)
    if window is not None:
        c = 0.5 * (edges[:-1] + edges[1:])
        sh = np.where((c >= window[0]) & (c <= window[1]), sh, 0.0)
    return sh


def matched_filter(d, e, shape):
    """Fit d = c + A*shape/max(shape); return A (ppm at template peak), sigma."""
    if np.max(shape) <= 0:
        return np.nan, np.nan
    s = shape / np.max(shape)
    X = np.vstack([np.ones_like(s), s]).T
    W = 1 / e ** 2
    C = np.linalg.inv(X.T @ (X * W[:, None]))
    beta = C @ (X.T @ (W * d))
    return float(beta[1]), float(np.sqrt(C[1, 1]))


# ----------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------
def toi700_whitelight():
    """GO 6193 (PI Pass) NIRISS SOSS pipeline white-light tables (order 1) for TOI-700 d (o001) and e (o002)."""
    from astropy.table import Table
    eph = {"o001": ("TOI-700 d", 37.423457, 2460763.01612, 0.02559, 3.3029),
           "o002": ("TOI-700 e", 27.810124, 2460772.46343, 0.02053, 3.0593)}
    out = {}
    for o, (name, P, T0, k0, dur) in eph.items():
        t = Table.read(DATA / "toi700" / f"jw06193-{o}_whtlt.ecsv")
        tt = np.array(t["BJD_TDB"]) + 2400000.5
        f = np.array(t["whitelight_flux_order_1"], float)
        g = np.isfinite(f) & (tt > tt[0] + 30 / 1440)
        tt, f = tt[g], f[g] / np.median(f[g])
        tm = tt.mean()
        trel = tt - T0
        def model(x):
            dtc, k, ars, b, c0, c1, c2 = x
            z = zpos(trel, dtc / 1440, ars, b, P)[0]
            dt = tt - tm
            return occult(z, k, 0.25, 0.25) * (c0 + c1 * dt + c2 * dt ** 2)
        ars0 = P / np.pi / (dur / 24) * np.sqrt((1 + k0) ** 2 - 0.25 ** 2)
        x0 = [0, k0, ars0, 0.25, 1, 0, 0]
        lo = [-60, 0.005, 10, 0, 0.9, -1, -10]
        hi = [60, 0.06, 300, 0.95, 1.1, 1, 10]
        sig = np.full(len(f), np.std(np.diff(f)) / np.sqrt(2))
        for it in range(2):
            sol = least_squares(lambda x: (f - model(x)) / sig, x0, bounds=(lo, hi), x_scale="jac", diff_step=1e-4)
            r = f - model(sol.x)
            sig = np.full(len(f), np.std(r))
            x0 = sol.x
        bf = beta_factor(r, np.std(r), 30)
        sig *= bf
        sol = least_squares(lambda x: (f - model(x)) / sig, x0, bounds=(lo, hi), x_scale="jac", diff_step=1e-4)
        J = sol.jac
        err = np.sqrt(np.diag(np.linalg.pinv(J.T @ J)))
        k, ke = sol.x[1], err[1]
        # predicted H2-rich / secondary feature amplitude (ppm per scale height) for spectroscopy feasibility
        Rs_km = 0.4183 * 695700
        Rp_km = k * Rs_km
        Mp = 1.57 if "d" in name else 0.818  # Chen&Kipping-like guesses for 1.14 / 0.95 Re
        g_ = 9.81 * Mp / (Rp_km / RE_KM) ** 2
        Teq = 268.8 if "d" in name else 272.9
        H_h2 = KB * Teq / (2.34 * AMU * g_) / 1e3
        ppmH = 2 * Rp_km * H_h2 / Rs_km ** 2 * 1e6
        n_in = int(np.sum(np.abs(trel - sol.x[0] / 1440) < dur / 48))
        out[name] = dict(visit=f"jw06193-{o}", n_pts=int(len(f)), span_h=float((tt[-1] - tt[0]) * 24),
                         tc_bjd=float(T0 + sol.x[0] / 1440), o_minus_c_min=float(sol.x[0]), o_minus_c_err_min=float(err[0]),
                         rprs=float(k), rprs_err=float(ke), depth_ppm=float(k ** 2 * 1e6), depth_err_ppm=float(2 * k * ke * 1e6),
                         ars=float(sol.x[2]), b=float(sol.x[3]), rms_ppm_27s=float(np.std(r) * 1e6), beta=bf,
                         archive_rprs=k0, ppm_per_H2_scale_height=float(ppmH), H2_feature_3H_ppm=float(3 * ppmH),
                         predicted_20bin_err_ppm=float(2 * k * ke * 1e6 * np.sqrt(20)),
                         note="Ephemeris reference T0 (Pass et al. 2026, AJ 172, 175) coincides with this JWST visit -> already published; exomoon-search program.")
        print(name, json.dumps(out[name], default=float), flush=True)
    return out

def main():
    visits = [v for v in VISITS if (DATA / f"{v}_reduced.npz").exists()]
    print("visits:", visits, flush=True)
    Vs = [load_visit(v) for v in visits]
    W = white_fit(Vs)
    # exclude visits whose white-light depth is unconstrained (e.g. other-planet transit overlapping and masked)
    med_err = np.median([pv["depth_err_ppm"] for pv in W["visits"]])
    excluded = [dict(visit=pv["visit"], reason="white-light depth unconstrained (err %.0f ppm vs median %.0f); other-planet transit in window=%s, offset %.2f h"
                     % (pv["depth_err_ppm"], med_err, pv["b_transit_in_window"], pv["b_tc_offset_h"]))
                for pv in W["visits"] if pv["depth_err_ppm"] > 5 * med_err]
    if excluded:
        bad = {x["visit"] for x in excluded}
        print("excluding", excluded, flush=True)
        Vs = [V for V in Vs if V["visit"] not in bad]
        visits = [V["visit"] for V in Vs]
        W = white_fit(Vs)
    W["excluded_visits"] = excluded
    print(json.dumps({k: v for k, v in W.items() if k != "visits"}, default=float), flush=True)
    for pv in W["visits"]:
        print(pv["visit"], f"depth {pv['depth_ppm']:.0f}+-{pv['depth_err_ppm']:.0f} O-C {pv['o_minus_c_min']:.1f} min rms {pv['rms_ppm']:.0f} beta {pv['beta']:.2f} flare {pv['flare']['n_flare_bins']} bwin {pv['b_transit_in_window']}", flush=True)

    # visit quality cuts: white-light depth outliers (>4 sigma from IVW) or b-transit overlapping c transit
    dws = np.array([pv["depth_ppm"] for pv in W["visits"]])
    dwe = np.array([pv["depth_err_ppm"] for pv in W["visits"]])
    mu_w, s_w, c2_w, dof_w = ivw(dws, dwe)
    W["white_depth_ivw_ppm"], W["white_depth_ivw_err_ppm"], W["white_depth_chi2"], W["white_depth_dof"] = mu_w, s_w, c2_w, dof_w
    W["white_depth_p"] = float(chi2dist.sf(c2_w, dof_w))

    spec_lightcurves(Vs, EDGES)
    nb = len(EDGES) - 1
    # optional injection-recovery: W2_INJECT=<amp_ppm> injects H2O (1.2-3.0 um) and CO2 (4.1-4.5 um) template
    # features (each scaled to amp_ppm at peak) into every visit's spectroscopic light curves before fitting.
    inj_amp = float(os.environ.get("W2_INJECT", "0"))
    inj = np.zeros(nb)
    if inj_amp > 0:
        for sp_, win_ in (("H2O", (1.2, 3.0)), ("CO2", (4.1, 4.5))):
            sh_ = mf_template(sp_, 1e-2, 28.0, "N2", EDGES, win_)
            inj += sh_ / sh_.max() * inj_amp
        p0 = np.sqrt(W["white_depth_ivw_ppm"] / 1e6)
        for V in Vs:
            z_ = zpos(V["t"] - V["tc"], 0.0, W["ars"], W["b"])[0]
            base_ = occult(z_, p0, W["u1"], W["u2"])
            for k in range(nb):
                if inj[k] > 0:
                    V["slc"][k] = V["slc"][k] * occult(z_, np.sqrt(p0 ** 2 + inj[k] / 1e6), W["u1"], W["u2"]) / base_
    wlc = 0.5 * (EDGES[:-1] + EDGES[1:])
    # pass 1: free quadratic LD per bin (shared across visits)
    with Pool(min(32, nb), initializer=_init, initargs=(Vs, W["ars"], W["b"])) as pool:
        bins_free = pool.map(fit_bin, range(nb))
    # pass 2 (adopted): LD fixed to a smooth quadratic-in-wavelength fit of the pass-1 coefficients.
    # Free per-bin LD is degenerate with depth at b~0.68 (corr(depth,u1)~0.75 in pass 1).
    u1f = np.array([b_["u1"] for b_ in bins_free])
    u2f = np.array([b_["u2"] for b_ in bins_free])
    u1s = np.polyval(np.polyfit(wlc, u1f, 2), wlc)
    u2s = np.polyval(np.polyfit(wlc, u2f, 2), wlc)
    with Pool(min(32, nb), initializer=_init, initargs=(Vs, W["ars"], W["b"], (u1s, u2s))) as pool:
        bins = pool.map(fit_bin, range(nb))
    free_ld_depth = []
    for k in range(nb):
        dd = [bins_free[k]["p"][i] ** 2 * 1e6 for i in range(len(Vs))]
        ee = [2 * bins_free[k]["p"][i] * bins_free[k]["pe"][i] * 1e6 for i in range(len(Vs))]
        mu_, s_, c2_, dof_ = ivw(dd, ee)
        free_ld_depth.append((mu_, s_ * max(1, np.sqrt(c2_ / dof_))))
    nv = len(Vs)
    Dv = np.array([[b_["p"][i] ** 2 * 1e6 for b_ in bins] for i in range(nv)])  # visit x bin
    Ev = np.array([[2 * b_["p"][i] * b_["pe"][i] * 1e6 for b_ in bins] for i in range(nv)])
    stack, stack_e, stack_e_infl, chi2v, pv_ = [], [], [], [], []
    for k in range(nb):
        mu, s, c2, dof = ivw(Dv[:, k], Ev[:, k])
        stack.append(mu)
        stack_e.append(s)
        stack_e_infl.append(s * max(1.0, np.sqrt(c2 / dof)))
        chi2v.append(c2)
        pv_.append(float(chi2dist.sf(c2, dof)))
    stack, stack_e, stack_e_infl = map(np.array, (stack, stack_e, stack_e_infl))
    print("stack ppm:", np.round(stack).astype(int).tolist(), flush=True)
    print("err ppm:", np.round(stack_e_infl).astype(int).tolist(), flush=True)
    tot_c2, tot_dof = float(np.sum(chi2v)), nb * (nv - 1)

    # per-visit spectral consistency: chi2 of each visit spectrum vs stack (after removing its own offset)
    visit_consistency = []
    for i in range(nv):
        c2, off = fit_offset(Dv[i], Ev[i], stack)
        blue = (wlc < 1.5)
        red = (wlc > 2.5)
        slope = np.mean(Dv[i][blue] - stack[blue]) - np.mean(Dv[i][red] - stack[red])
        slope_e = np.sqrt(np.sum(Ev[i][blue] ** 2) / blue.sum() ** 2 + np.sum(Ev[i][red] ** 2) / red.sum() ** 2)
        visit_consistency.append(dict(visit=Vs[i]["visit"], chi2_vs_stack=c2, dof=nb - 1, p=float(chi2dist.sf(c2, nb - 1)),
                                      offset_ppm=off, blue_minus_red_ppm=float(slope), blue_minus_red_err_ppm=float(slope_e),
                                      blue_minus_red_sigma=float(slope / slope_e)))

    # ------------------------------------------------------------------ model comparison
    d, e = stack, stack_e_infl
    flat_c2_raw, _ = fit_offset(d, e, np.zeros(nb))
    # conservative: inflate errors so the flat line has chi2_red = 1 if it is > 1 (unmodelled common-mode
    # systematics e.g. LD treatment); all model comparisons / matched filters below use the inflated errors.
    err_scale = float(np.sqrt(max(1.0, flat_c2_raw / (nb - 1))))
    e = e * err_scale
    flat_c2, flat_off = fit_offset(d, e, np.zeros(nb))
    models = {"flat": dict(chi2=flat_c2, k=1, chi2_raw=flat_c2_raw, err_scale=err_scale)}
    curves = {}
    # H2-rich grid: metallicity (scales H2O, CH4, NH3, CO2) x cloud top
    h2 = {}
    for Z, mu in [(1, 2.34), (10, 2.5), (100, 3.9), (300, 6.0)]:
        mix = {"H2O": 5e-4 * Z, "CH4": 4.5e-4 * Z, "NH3": 1.2e-4 * Z, "CO2": 1e-7 * Z ** 2, "CO": 1e-8 * Z}
        for pc in [1.0, 0.1, 1e-2, 1e-3, 1e-4]:
            m = bin_model(transmission(mix, mu, pc, "H2"), EDGES)
            c2, off = fit_offset(d, e, m)
            curves[f"H2_Z{Z}_pc{pc:g}"] = (m + off).tolist()
            amp = float(m.max() - m.min())
            h2[f"Z{Z}_pc{pc:g}"] = dict(chi2=c2, dchi2_vs_flat=c2 - flat_c2, amp_ppm=amp,
                                        sigma_excl=float(np.sqrt(max(c2 - flat_c2, 0))))
    models["H2_rich_grid"] = h2
    # mu scan for a 'wet & carbon-rich' secondary atmosphere: 1% H2O, 1% CH4, 1% CO2 in variable background
    mus = {}
    for mu in [2.3, 3, 4, 5, 6, 8, 10, 12, 15, 20, 28, 44]:
        bg = "H2" if mu < 4 else "N2"
        m = bin_model(transmission({"H2O": 1e-2, "CH4": 1e-2, "CO2": 1e-2}, mu, 1.0, bg), EDGES)
        c2, off = fit_offset(d, e, m)
        curves[f"mu{mu}"] = (m + off).tolist()
        mus[str(mu)] = dict(chi2=c2, dchi2_vs_flat=c2 - flat_c2, amp_ppm=float(m.max() - m.min()))
    models["mu_scan_1pct_H2O_CH4_CO2"] = mus
    # secondary atmospheres (Earth-like-ish / Archean / CO2 / Venus-like)
    sec = {}
    for name, mix, mu in [("N2_1pctCO2_1e-3CH4_H2O", {"CO2": 1e-2, "CH4": 1e-3, "H2O": 1e-3}, 28.2),
                          ("Archean_N2_1pctCO2_5e-3CH4", {"CO2": 1e-2, "CH4": 5e-3, "H2O": 1e-3}, 28.3),
                          ("CO2_dominated", {"CO2": 0.95, "H2O": 1e-4}, 43.5),
                          ("modern_Earth", {"H2O": 3e-3, "CO2": 4e-4, "CH4": 1.8e-6, "O3": 1e-6, "N2O": 3e-7}, 28.97),
                          ("Earth_plus_biogenic_1e-4_isoprene_DMS", {"H2O": 3e-3, "CO2": 4e-4, "CH4": 1.8e-6, "O3": 1e-6, "C5H8": 1e-4, "DMS": 1e-4}, 28.97)]:
        m = bin_model(transmission(mix, mu, 1.0, "N2"), EDGES)
        c2, off = fit_offset(d, e, m)
        curves[name] = (m + off).tolist()
        sec[name] = dict(chi2=c2, dchi2_vs_flat=c2 - flat_c2, amp_ppm=float(m.max() - m.min()))
    models["secondary"] = sec
    # TLS
    ratios = tls_models(EDGES, wlc)
    (tls_c2, (tT, tf, tD0)), grid = fit_tls(d, e, ratios)
    curves["TLS_best"] = (tD0 / (1 - tf * (1 - dict(ratios)[tT]))).tolist()
    models["TLS_best"] = dict(chi2=tls_c2, T_het=tT, f_het=tf, D0_ppm=tD0, dchi2_vs_flat=tls_c2 - flat_c2, k=3)
    # TLS upper limits: max spot (T<2850) and facula (T>2850) coverage at dchi2 < 9 vs best
    lim = {}
    gmin = min(g[2] for g in grid)
    for T, ratio in ratios:
        ok = [g[1] for g in grid if g[0] == T and g[2] - gmin < 9]
        lim[str(T)] = float(max(ok)) if ok else 0.0
    models["TLS_3sigma_max_unocculted_fraction_by_Thet"] = lim
    for mname in ["flat"]:
        models[mname]["BIC"] = models[mname]["chi2"] + models[mname]["k"] * np.log(nb)
    models["TLS_best"]["BIC"] = tls_c2 + 3 * np.log(nb)

    # ------------------------------------------------------------------ matched filters
    tests = {}
    specs = [("CO2_4.3um", "CO2", (4.1, 4.5)), ("CH4_3.3um", "CH4", (3.0, 3.6)), ("CH4_all", "CH4", None),
             ("H2O_1.4um", "H2O", (1.25, 1.55)), ("H2O_1.9um", "H2O", (1.75, 2.05)), ("H2O_2.7um", "H2O", (2.5, 3.0)),
             ("H2O_all", "H2O", None), ("isoprene_C5H8_3.27um", "C5H8", (3.1, 3.6)), ("DMS_3.4um", "DMS", (3.2, 3.6)),
             ("O3_4.7um", "O3", (4.5, 4.9)), ("N2O_4.5um", "N2O", (4.4, 4.6)), ("CO_4.6um", "CO", (4.5, 4.9))]
    for name, sp, win in specs:
        # shape template from N2-background 1% (weak shape); amplitude free
        shape = mf_template(sp, 1e-2, 28.0, "N2", EDGES, win)
        A, sA = matched_filter(d, e, shape)
        perv = [matched_filter(Dv[i], Ev[i], shape) for i in range(nv)]
        Av = np.array([a for a, _ in perv])
        sAv = np.array([s for _, s in perv])
        mu, s, c2, dof = ivw(Av, sAv)
        tests[name] = dict(amp_ppm=A, err_ppm=sA, snr=A / sA, upper3sig_ppm=max(A, 0) + 3 * sA,
                           pervisit_ivw_ppm=mu, pervisit_chi2=c2, pervisit_dof=dof, pervisit_p=float(chi2dist.sf(c2, dof)),
                           n_visits_gt2sig=int(np.sum(Av / sAv > 2)), n_visits_lt_m2sig=int(np.sum(Av / sAv < -2)),
                           template_peak_bin_um=float(wlc[np.argmax(shape)]))
    # CH4 vs isoprene joint fit (degeneracy at PRISM resolution)
    s1 = mf_template("CH4", 1e-2, 28.0, "N2", EDGES, (3.0, 3.6))
    s2 = mf_template("C5H8", 1e-2, 28.0, "N2", EDGES, (3.0, 3.6))
    X = np.vstack([np.ones(nb), s1 / s1.max(), s2 / s2.max()]).T
    Wt = 1 / e ** 2
    C = np.linalg.inv(X.T @ (X * Wt[:, None]))
    bb = C @ (X.T @ (Wt * d))
    corr = C[1, 2] / np.sqrt(C[1, 1] * C[2, 2])
    tests["joint_CH4_isoprene"] = dict(CH4_amp=float(bb[1]), CH4_err=float(np.sqrt(C[1, 1])), C5H8_amp=float(bb[2]),
                                       C5H8_err=float(np.sqrt(C[2, 2])), correlation=float(corr))
    # Scale height in ppm for reference
    Hkm = KB * TEQ / (2.34 * AMU * G) / 1e3
    ppm_per_H = 2 * RP_KM * Hkm / RS_KM ** 2 * 1e6

    # ------------------------------------------------------------------ limb asymmetry
    ars, b = W["ars"], W["b"]
    dur14 = P_C / np.pi * np.arcsin(np.sqrt((1 + 0.082) ** 2 - b ** 2) / ars)
    dur23 = P_C / np.pi * np.arcsin(np.sqrt(max((1 - 0.082) ** 2 - b ** 2, 0)) / ars)
    lim_out = []
    # response of statistic to delta = pm - pe (white-light geometry)
    tt = np.linspace(-dur14, dur14, 801)
    u1w, u2w = W["u1"], W["u2"]
    pw = np.sqrt(W["white_depth_ivw_ppm"] / 1e6)
    dlt = 0.002
    asym = occult_asym(tt, 0.0, ars, b, pw + dlt / 2, pw - dlt / 2, u1w, u2w) - occult_asym(tt, 0.0, ars, b, pw, pw, u1w, u2w)
    ing = (tt > -dur14 / 2) & (tt < -dur23 / 2)
    egr = (tt > dur23 / 2) & (tt < dur14 / 2)
    resp = (asym[ing].mean() - asym[egr].mean()) / dlt  # flux per unit delta-p
    for k, b_ in enumerate(bins):
        vals_i, vals_e = [], []
        for i, V in enumerate(Vs):
            r = np.array(b_["resid"][i])
            m = np.array(b_["masks"][i])
            ph = V["t"] - V["tc"]
            vi = r[m & (ph > -dur14 / 2) & (ph < -dur23 / 2)]
            ve = r[m & (ph > dur23 / 2) & (ph < dur14 / 2)]
            vals_i.append(vi)
            vals_e.append(ve)
        ai = np.concatenate(vals_i)
        ae = np.concatenate(vals_e)
        sig_ = np.median(b_["rms"]) * np.median(b_["betas"])
        stat = ai.mean() - ae.mean()
        stat_e = sig_ * np.sqrt(1 / len(ai) + 1 / len(ae))
        dp = stat / resp
        dp_e = abs(stat_e / resp)
        # morning - evening limb-radius difference in km and in depth-equivalent ppm
        lim_out.append(dict(wl=float(wlc[k]), ingress_minus_egress_ppm=float(stat * 1e6), err_ppm=float(stat_e * 1e6),
                            delta_rprs=float(dp), delta_rprs_err=float(dp_e), delta_km=float(dp * RS_KM),
                            delta_km_err=float(dp_e * RS_KM), n_ing=int(len(ai)), n_egr=int(len(ae))))
    la = np.array([x["delta_km"] for x in lim_out])
    lae = np.array([x["delta_km_err"] for x in lim_out])
    mu_a, s_a, c2_a, dof_a = ivw(la, lae)
    c2_zero = float(np.sum((la / lae) ** 2))
    # morning-evening chromatic structure tests in bands
    def band_asym(lo_, hi_):
        m = (wlc >= lo_) & (wlc < hi_)
        mu_, s_, _, _ = ivw(la[m], lae[m])
        return dict(delta_km=mu_, err_km=s_, sigma=mu_ / s_)
    limb = dict(response_flux_per_drprs=float(resp), dur14_h=dur14 * 24, dur23_h=dur23 * 24,
                bins=lim_out, ivw_delta_km=mu_a, ivw_err_km=s_a, chi2_vs_const=c2_a, dof_const=dof_a,
                p_const=float(chi2dist.sf(c2_a, dof_a)), chi2_vs_zero=c2_zero, p_zero=float(chi2dist.sf(c2_zero, len(la))),
                bands={"0.7-1.5": band_asym(0.7, 1.5), "1.5-2.5": band_asym(1.5, 2.5), "2.5-3.5": band_asym(2.5, 3.5),
                       "3.5-5.0": band_asym(3.5, 5.0), "CO2_4.1-4.5": band_asym(4.1, 4.5), "CH4_3.1-3.6": band_asym(3.1, 3.6)},
                note="Tc fixed per visit from white light, so this measures CHROMATIC morning-minus-evening (leading-minus-trailing) limb radius differences relative to the white-light limb asymmetry.",
                H_km_H2=Hkm)

    # transit timing: linear ephemeris refit + O-C scatter (published TTV ~35 s peak-to-peak for c)
    tcs = np.array([pv["tc_bjd"] for pv in W["visits"]])
    tce = np.array([pv["tc_err_min"] for pv in W["visits"]]) / 1440
    ep = np.round((tcs - T0_C) / P_C)
    ep = ep - ep.min()
    A = np.vstack([np.ones_like(ep), ep]).T
    Wt = 1 / tce ** 2
    Cv = np.linalg.inv(A.T @ (A * Wt[:, None]))
    bt = Cv @ (A.T @ (Wt * tcs))
    oc = (tcs - A @ bt) * 86400
    ttv = dict(T0_bjd=float(bt[0]), T0_err_d=float(np.sqrt(Cv[0, 0])), P_d=float(bt[1]), P_err_d=float(np.sqrt(Cv[1, 1])),
               epochs=ep.astype(int).tolist(), o_minus_c_s=oc.tolist(), err_s=(tce * 86400).tolist(),
               chi2=float(np.sum((oc / (tce * 86400)) ** 2)), dof=len(oc) - 2,
               p=float(chi2dist.sf(np.sum((oc / (tce * 86400)) ** 2), len(oc) - 2)),
               peak_to_peak_s=float(oc.max() - oc.min()), rms_s=float(np.std(oc)),
               delrez_offset_min=float(np.median([pv["o_minus_c_min"] for pv in W["visits"]])))

    res = dict(
        target="LP 890-9 c", program="JWST GO 7073 (PI Lustig-Yaeger), NIRSpec PRISM/CLEAR SUB512 NRSRAPID",
        data_products="MAST level-3 *_x1dints.fits (CAL_VER %s)" % Vs[0]["meta"].get("CAL_VER"),
        visits=visits, n_visits=nv, white=W,
        spectrum=dict(wl_lo=EDGES[:-1].tolist(), wl_hi=EDGES[1:].tolist(), wl=wlc.tolist(), depth_ppm=stack.tolist(),
                      err_ppm=stack_e.tolist(), err_infl_ppm=stack_e_infl.tolist(), visit_chi2=chi2v, visit_p=pv_,
                      u1=[b_["u1"] for b_ in bins], u2=[b_["u2"] for b_ in bins],
                      ld_treatment="quadratic LD fixed to smooth quadratic-in-lambda fit of free per-bin LD (pass 1)",
                      freeLD_u1=u1f.tolist(), freeLD_u2=u2f.tolist(),
                      freeLD_depth_ppm=[x[0] for x in free_ld_depth], freeLD_err_ppm=[x[1] for x in free_ld_depth],
                      corr_freeLD_depth_u1=float(np.corrcoef([x[0] for x in free_ld_depth], u1f)[0, 1]),
                      per_visit_depth_ppm=Dv.tolist(), per_visit_err_ppm=Ev.tolist(),
                      total_visit_chi2=tot_c2, total_visit_dof=tot_dof, total_visit_p=float(chi2dist.sf(tot_c2, tot_dof)),
                      median_err_ppm=float(np.median(stack_e_infl))),
        visit_consistency=visit_consistency,
        models=models, flat=dict(chi2=flat_c2, dof=nb - 1, p=float(chi2dist.sf(flat_c2, nb - 1)), mean_ppm=flat_off),
        tests=tests, ppm_per_H2_scale_height=ppm_per_H, H_km_H2=Hkm, assumed_mass_Me=MP_ME, g_ms2=G,
        limb_asymmetry=limb, timing=ttv, model_curves=curves,
    )
    if PLANET == "c":
        res["toi700_go6193_whitelight"] = toi700_whitelight()
    else:
        res["target"] = "LP 890-9 b (same-star control)"
    if inj_amp > 0:
        res["injected_ppm"] = inj.tolist()
        out = ROOT / "results" / f"wave2_lp890_9c{SUFFIX}_inject{int(inj_amp)}.json"
        out.write_text(json.dumps(res, indent=1, default=float))
        print("wrote", out)
        return
    out = ROOT / "results" / f"wave2_lp890_9c{SUFFIX}.json"
    out.write_text(json.dumps(res, indent=1, default=float))
    np.savez_compressed(DATA / f"analysis_cache{SUFFIX}.npz", **{f"t_{V['visit']}": V["t"] for V in Vs},
                        **{f"f_{V['visit']}": V["f"] for V in Vs}, **{f"wsys_{V['visit']}": V["wsys"] for V in Vs},
                        **{f"tc_{V['visit']}": np.array([V["tc"]]) for V in Vs})
    print("wrote", out)


if __name__ == "__main__":
    main()
