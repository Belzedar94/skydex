"""Gaia XP blue-excess test for HD 241325 (Gaia DR4 180549365585406848), with control K giants.

    python -I xp_test.py --cache /path/outside/git [--out ..]

Reads what fetch.py downloaded. Writes ../results.json, ../fig-xp-test.png and ../data/*.csv (small).

Model.  data = a_g * G(Teff, A_V) + a_p * P(T_pair, A_V), evaluated on the XP sampling grid
(optionally plus broadband photometry). G: CK04 giant (log g 1.5, [M/H] from GSP-Spec), P: CK04 dwarf
(log g 4.0, solar) at the scenario's Teff. Both reddened with CCM89 (R_V = 3.1) and convolved with an
approximate XP line-spread function before sampling. a_g, a_p are solved linearly on a Teff x A_V grid.

Test.  (1) Fit every star with a single giant. (2) The mean fractional residual of the *other* controls is
the empirical calibration + model template; the rms of leave-one-out corrected residuals is the empirical
systematic floor. (3) Refit every star (target and each control) on template-corrected data with a free
pair amplitude -> beta_hat, the pair's share of the Gaia G-band flux. (4) Inject each scenario's pair into
each control (beta defined the same way) and recover it with the identical pipeline. (5) A scenario is
excluded at the level at which the target's beta_hat falls below the injected-control distribution.
"""
import argparse
import csv
import json
import math
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TARGET = 180549365585406848
RSUN_PC = 2.25461e-8
D_TARGET = 1034.49  # pc, key-numbers.json distance.distance_pc
G_TARGET = 8.61193

# ----------------------------------------------------------------------------- main-sequence relations
def ms_star(m):
    """Same relations as ../../reproduce.py (Eker et al. 2015, 2018). Returns L, Teff, R."""
    lm = math.log10(m)
    if m <= 1.05:
        lL = 4.841 * lm - 0.026
    elif m <= 2.4:
        lL = 4.328 * lm - 0.002
    else:
        lL = 3.962 * lm + 0.120
    if m >= 1.5:
        lT = -0.170 * lm ** 2 + 0.888 * lm + 3.671
    else:
        lT15 = -0.170 * math.log10(1.5) ** 2 + 0.888 * math.log10(1.5) + 3.671
        lT = 3.7613 + (lT15 - 3.7613) * lm / math.log10(1.5)
    T = 10 ** lT
    L = 10 ** lL
    return L, T, math.sqrt(L) / (T / 5772.0) ** 2


def ccm89(wave_A, Av, Rv=3.1):
    x = 1e4 / np.asarray(wave_A, float)
    a = np.zeros_like(x)
    b = np.zeros_like(x)
    ir = (x >= 0.3) & (x < 1.1)
    a[ir] = 0.574 * x[ir] ** 1.61
    b[ir] = -0.527 * x[ir] ** 1.61
    op = (x >= 1.1) & (x < 3.3)
    y = x[op] - 1.82
    a[op] = 1 + 0.17699 * y - 0.50447 * y ** 2 - 0.02427 * y ** 3 + 0.72085 * y ** 4 + 0.01979 * y ** 5 - 0.77530 * y ** 6 + 0.32999 * y ** 7
    b[op] = 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - 0.62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7
    uv = (x >= 3.3) & (x <= 8.0)
    xu = x[uv]
    a[uv] = 1.752 - 0.316 * xu - 0.104 / ((xu - 4.67) ** 2 + 0.341)
    b[uv] = -3.090 + 1.825 * xu + 1.206 / ((xu - 4.62) ** 2 + 0.263)
    return Av * (a + b / Rv)


# ----------------------------------------------------------------------------- inputs
def read_csv(p):
    return list(csv.DictReader(open(p)))


def read_tsv_rows(p):
    rows = []
    for line in open(p):
        if not line.strip() or line.startswith("#"):
            continue
        rows.append(line.rstrip("\n").split("\t"))
    return rows[3:] if len(rows) >= 3 else []  # header, units, dashes


def load_xp(cache, sid):
    lam, f, e = [], [], []
    for r in read_tsv_rows(cache / "vizier" / f"xpsample_{sid}.tsv"):
        if int(r[1]) != sid:
            continue
        lam.append(float(r[2]))
        f.append(float(r[3]))
        e.append(float(r[4]))
    o = np.argsort(lam)
    # W m^-2 nm^-1 -> erg s^-1 cm^-2 A^-1  (x 100)
    return np.array(lam)[o], np.array(f)[o] * 100.0, np.array(e)[o] * 100.0


def load_phot(cache, sid):
    out = {}
    specs = [("I_259_tyc2", [("Tycho BT", 1, 2), ("Tycho VT", 3, 4)]),
             ("II_246_out", [("2MASS J", 1, 2), ("2MASS H", 3, 4), ("2MASS Ks", 5, 6)]),
             ("II_328_allwise", [("WISE W3", 5, 6)])]
    for tag, bands in specs:
        rows = read_tsv_rows(cache / "vizier" / f"{sid}_{tag}.tsv")
        if not rows:
            continue
        r = rows[0]
        for name, i, j in bands:
            try:
                out[name] = (float(r[i]), float(r[j]) if r[j].strip() else 0.05)
            except (ValueError, IndexError):
                pass
    return out


class Filters:
    IDS = {"Tycho BT": "TYCHO_TYCHO.B", "Tycho VT": "TYCHO_TYCHO.V", "Gaia BP": "GAIA_GAIA3.Gbp",
           "Gaia G": "GAIA_GAIA3.G", "Gaia RP": "GAIA_GAIA3.Grp", "2MASS J": "2MASS_2MASS.J",
           "2MASS H": "2MASS_2MASS.H", "2MASS Ks": "2MASS_2MASS.Ks", "WISE W3": "WISE_WISE.W3"}

    def __init__(self, cache, wave_A):
        self.w = {}
        self.zp = {}
        for n, fid in self.IDS.items():
            s = (cache / "svo" / f"{fid}.xml").read_text()
            arr = np.array(re.findall(r"<TD>([^<]+)</TD>\s*<TD>([^<]+)</TD>", s), float)
            zp = float(re.search(r'name="ZeroPoint"[^>]*value="([^"]+)"', s).group(1))
            piv = float(re.search(r'name="WavelengthPivot"[^>]*value="([^"]+)"', s).group(1))
            T = np.interp(wave_A, arr[:, 0], arr[:, 1], left=0, right=0)
            wt = T * wave_A * np.gradient(wave_A)
            self.w[n] = wt / wt.sum()  # photon-weighted mean F_lambda
            self.zp[n] = zp * 1e-23 * 2.99792458e18 / piv ** 2


# ----------------------------------------------------------------------------- models
class Models:
    def __init__(self, cache):
        from astropy.io import fits
        self.fine = np.concatenate([np.arange(3000.0, 11000.0, 5.0), np.geomspace(11000.0, 300000.0, 1500)])
        self.node = {}
        for z in ("p00", "m05"):
            for t in range(3750, 10001, 250):
                with fits.open(cache / "ck04" / f"ck{z}_{t}.fits") as h:
                    d = h[1].data
                    w = np.array(d["WAVELENGTH"], float)
                    for g in ("g15", "g40"):
                        fl = np.array(d[g], float)
                        self.node[(z, t, g)] = np.interp(self.fine, w, fl)

    def surface(self, teff, grav, mh=0.0):
        mh = min(max(mh, -0.5), 0.0)
        out = []
        for z in ("m05", "p00"):
            ts = np.arange(3750, 10001, 250)
            t0 = ts[ts <= teff].max()
            t1 = ts[ts >= teff].min()
            f0, f1 = self.node[(z, t0, grav)], self.node[(z, t1, grav)]
            w = 0.0 if t1 == t0 else (teff - t0) / (t1 - t0)
            out.append((1 - w) * np.log10(np.maximum(f0, 1e-40)) + w * np.log10(np.maximum(f1, 1e-40)))
        wz = (mh + 0.5) / 0.5
        return 10 ** ((1 - wz) * out[0] + wz * out[1])


def lsf_matrix(lam_nm, fine_A):
    """Gaussian LSF with an approximate XP resolving power (BP below 640 nm, RP above)."""
    lam = np.asarray(lam_nm, float)
    Rbp = np.interp(lam, [330, 400, 500, 640], [70, 55, 38, 25])
    Rrp = np.interp(lam, [640, 800, 1050], [60, 48, 33])
    R = np.where(lam < 640, Rbp, Rrp)
    sig = lam / R / 2.3548 * 10.0  # A
    x = fine_A[None, :]
    M = np.exp(-0.5 * ((x - lam[:, None] * 10.0) / sig[:, None]) ** 2) * np.gradient(fine_A)[None, :]
    M[:, fine_A > 12000] = 0.0
    return M / M.sum(axis=1, keepdims=True)


# ----------------------------------------------------------------------------- one star's data vector
class Star:
    def __init__(self, sid, xp, phot, meta, models, filters, cfg):
        self.sid = sid
        lam, f, e = xp
        sel = (lam >= cfg["lam_min"]) & (lam <= cfg["lam_max"]) & (np.round(lam) % cfg["step"] == 0)
        self.lam = lam[sel]
        rows = [lsf_matrix(self.lam, models.fine)]
        d = list(f[sel])
        frac = np.where(self.lam < 360, cfg["sys_uv"], np.where(self.lam < 400, cfg["sys_blue"], cfg["sys"]))
        err = list(np.hypot(e[sel], frac * f[sel]))
        self.labels = [f"XP {l:.0f}" for l in self.lam]
        self.is_xp = [True] * len(self.lam)
        for b in cfg["bands"]:
            if b not in phot:
                continue
            m, em = phot[b]
            fl = filters.zp[b] * 10 ** (-0.4 * m)
            rows.append(filters.w[b][None, :])
            d.append(fl)
            err.append(fl * 0.4 * math.log(10) * math.hypot(em, cfg["sys_phot"]))
            self.labels.append(b)
            self.is_xp.append(False)
        self.D = np.vstack(rows)
        self.d = np.array(d)
        self.err = np.array(err)
        self.is_xp = np.array(self.is_xp)
        self.Gw = filters.w["Gaia G"]
        self.meta = meta
        self.models = models
        self.Fobs_G = filters.zp["Gaia G"] * 10 ** (-0.4 * float(meta["phot_g_mean_mag"]))

    def build(self, teffs, avs):
        """Model rows for every (Teff, A_V) on the grid, giant only."""
        mh = float(self.meta.get("mh_gspspec_calib") or 0.0)
        Fg = np.array([self.models.surface(t, "g15", mh) for t in teffs])  # (nT, nfine)
        self.teffs, self.avs = np.array(teffs), np.array(avs)
        self.ext = np.array([10 ** (-0.4 * ccm89(self.models.fine, a)) for a in avs])  # (nA, nfine)
        # (nA, nT, ndata)
        self.Mg = np.array([(self.D * e[None, :]) @ Fg.T for e in self.ext]).transpose(0, 2, 1)

    def pair_rows(self, tpair):
        Fp = self.models.surface(min(tpair, 10000), "g40", 0.0)
        Mp = (Fp[None, :] * self.ext) @ self.D.T  # (nA, ndata)
        Gp = (self.ext * Fp[None, :]) @ self.Gw  # (nA,)
        return Fp, Mp, Gp


def fit(star, data, sig, corr=None, pair=None, beta_fixed=None, teff_prior=None):
    """Grid over (A_V, Teff); linear amplitudes. Returns best dict.

    pair: (Mp, Gp) model rows of a pair at unit surface-flux scale.
    beta_fixed: if given, pair amplitude fixed so the pair carries this share of the observed G flux.
    """
    c = np.ones_like(data) if corr is None else corr
    w = 1.0 / sig ** 2
    Mg = star.Mg * c[None, None, :]
    nA, nT, n = Mg.shape
    best = None
    pen = np.zeros(nT) if teff_prior is None else ((star.teffs - teff_prior[0]) / teff_prior[1]) ** 2
    if pair is None or beta_fixed is not None:
        y = np.broadcast_to(data, (nA, nT, n)).copy()
        if pair is not None:
            Mp, Gp = pair
            ap = beta_fixed * star.Fobs_G / Gp  # (nA,)
            y = y - (ap[:, None] * Mp * c[None, :])[:, None, :]
        ag = np.sum(w * Mg * y, axis=2) / np.sum(w * Mg * Mg, axis=2)
        chi2 = np.sum(w * (y - ag[..., None] * Mg) ** 2, axis=2) + pen[None, :]
        k = np.unravel_index(np.argmin(chi2), chi2.shape)
        model = ag[k] * Mg[k]
        if pair is not None:
            model = model + ap[k[0]] * Mp[k[0]] * c
        best = dict(chi2=float(chi2[k]), av=float(star.avs[k[0]]), teff=float(star.teffs[k[1]]), ag=float(ag[k]),
                    model=model, beta=float(beta_fixed or 0.0))
        return best
    Mp, Gp = pair
    Mpc = Mp * c[None, :]  # (nA, n)
    # 2x2 normal equations for every grid point
    A11 = np.sum(w * Mg * Mg, axis=2)
    A12 = np.sum(w * Mg * Mpc[:, None, :], axis=2)
    A22 = np.sum(w * Mpc * Mpc, axis=1)[:, None]
    b1 = np.sum(w * Mg * data, axis=2)
    b2 = np.sum(w * Mpc * data, axis=1)[:, None]
    det = A11 * A22 - A12 ** 2
    ag = (A22 * b1 - A12 * b2) / det
    ap = (A11 * b2 - A12 * b1) / det
    resid = data[None, None, :] - ag[..., None] * Mg - ap[..., None] * Mpc[:, None, :]
    chi2 = np.sum(w * resid ** 2, axis=2) + pen[None, :]
    k = np.unravel_index(np.argmin(chi2), chi2.shape)
    beta = ap[k] * Gp[k[0]] / star.Fobs_G
    # formal 1-sigma on beta from the profile of chi2 over the grid is awkward; use the local curvature in ap
    s_ap = math.sqrt(A11[k] / det[k])
    return dict(chi2=float(chi2[k]), av=float(star.avs[k[0]]), teff=float(star.teffs[k[1]]), ag=float(ag[k]),
                ap=float(ap[k]), beta=float(beta), beta_err_formal=float(s_ap * Gp[k[0]] / star.Fobs_G),
                model=ag[k] * Mg[k] + ap[k] * Mpc[k[0]])


# ----------------------------------------------------------------------------- scenarios
def scenario_list():
    """Equal-mass inner pairs. M2 from key-numbers.json m2_vs_m1_table / scenarios (RV+i medians) and the
    TESS asteroseismic case (M1 = 2.5, M2 = 3.1)."""
    named = [("M1=1.5 (FLAME RVS): 2 x 1.31", 1.3099), ("M1=2.05 (FLAME XP): 2 x 1.50", 1.5005),
             ("M1=2.5 (TESS): 2 x 1.55", 1.55), ("M1=3.29 (nss_masses): 2 x 1.87", 1.8708),
             ("M1=4.5: 2 x 2.18", 2.1836)]
    grid = [("grid", round(m, 2)) for m in np.arange(1.2, 2.31, 0.1)]
    return named, grid


def pair_beta_physical(models, filters, mcomp, av, fobs_g, d_pc=D_TARGET):
    L, T, R = ms_star(mcomp)
    Fp = models.surface(min(T, 10000), "g40", 0.0) * (R * RSUN_PC / d_pc) ** 2 * 2
    ext = 10 ** (-0.4 * ccm89(models.fine, av))
    return T, R, float((Fp * ext) @ filters.w["Gaia G"] / fobs_g)


# ----------------------------------------------------------------------------- pipeline for one configuration
def stats_block(bt, null, inj, beta_pred):
    from scipy import stats
    n = len(null)
    z = (inj.mean() - bt) / inj.std(ddof=1)
    return {"n_controls": n, "controls_mean": float(null.mean()), "controls_sd": float(null.std(ddof=1)),
            "injected_mean": float(inj.mean()), "injected_sd": float(inj.std(ddof=1)),
            "recovery_slope": float((inj.mean() - null.mean()) / beta_pred),
            "z_excluded": float(z), "p_excluded_one_sided_t": float(stats.t.sf(z, df=n - 1)),
            "z_target_vs_controls": float((bt - null.mean()) / null.std(ddof=1)),
            "n_controls_at_or_above_target": int(np.sum(null >= bt)),
            "n_injected_at_or_below_target": int(np.sum(inj <= bt))}


def run_config(cfg, stars_meta, cache, models, filters, scen_named, scen_grid, core):
    teffs = np.arange(3800, 4701, 10)
    avs = np.round(np.arange(0.2, 2.21, 0.01), 3)
    S = {}
    for sid, meta in stars_meta.items():
        xp = load_xp(cache, sid)
        if len(xp[0]) < 300:
            print("  no XP spectrum:", sid)
            continue
        s = Star(sid, xp, load_phot(cache, sid), meta, models, filters, cfg)
        if len(s.labels) != len(s.lam) + len(cfg["bands"]):
            print("  missing photometry, dropped:", sid)
            continue
        s.build(teffs, avs)
        S[sid] = s
    ctrl = [k for k in S if k != TARGET]
    core_in = [k for k in ctrl if k in core]
    lab0 = S[TARGET].labels
    prior = lambda s: (float(s.meta["teff_gspspec_calib"]), cfg["teff_prior_sig"]) if cfg["teff_prior_sig"] else None

    # (1) single-giant fits, raw
    single = {k: fit(S[k], S[k].d, S[k].err, teff_prior=prior(S[k])) for k in S}
    resid = {k: S[k].d / single[k]["model"] - 1 for k in S}
    # (2) templates
    def template(excl):
        others = [resid[k] for k in ctrl if k not in excl]
        return np.mean(others, axis=0)
    loo = np.array([resid[k] - template({k}) for k in ctrl])
    floor = np.sqrt(np.mean(loo ** 2, axis=0) * len(ctrl) / (len(ctrl) - 1))
    tmpl_all = template(set())

    def corr_sig(k):
        t = template({k}) if k != TARGET else tmpl_all
        sig = np.hypot(S[k].err, floor * S[k].d)
        return 1 + t, sig

    out = {"config": {k: v for k, v in cfg.items()}, "controls_used": [str(k) for k in ctrl],
           "core_controls_used": [str(k) for k in core_in], "stars": {}, "scenarios": {}}
    corrected_single = {}
    for k in S:
        c, sig = corr_sig(k)
        r = fit(S[k], S[k].d, sig, corr=c, teff_prior=prior(S[k]))
        corrected_single[k] = r
        out["stars"][str(k)] = {
            "raw_single": {"teff": single[k]["teff"], "av": single[k]["av"], "chi2": single[k]["chi2"],
                           "n": int(len(S[k].d))},
            "corrected_single": {"teff": r["teff"], "av": r["av"], "chi2": r["chi2"]},
        }
    out["floor_frac"] = dict(zip(lab0, map(float, floor)))
    out["template"] = dict(zip(lab0, map(float, tmpl_all)))
    out["_resid"] = {str(k): resid[k].tolist() for k in S}
    out["_corr_resid_target"] = (S[TARGET].d / corrected_single[TARGET]["model"] - 1).tolist()
    out["_lam"] = [float(x) for x in S[TARGET].lam]
    out["_labels"] = lab0

    av_t = corrected_single[TARGET]["av"]
    for name, mcomp in scen_named + scen_grid:
        T, R, beta_pred = pair_beta_physical(models, filters, mcomp, av_t, S[TARGET].Fobs_G)
        rec = {"m_comp": mcomp, "teff_pair": T, "r_pair": R, "beta_G_pred": beta_pred}
        bh = {}
        for k in S:
            _, Mp, Gp = S[k].pair_rows(T)
            c, sig = corr_sig(k)
            bh[k] = fit(S[k], S[k].d, sig, corr=c, pair=(Mp, Gp), teff_prior=prior(S[k]))
        # injection: the pair, reddened with the control's own A_V, scaled to beta_pred of its observed G flux
        inj = {}
        for k in ctrl:
            Fp, Mp, Gp = S[k].pair_rows(T)
            ia = int(np.argmin(abs(S[k].avs - corrected_single[k]["av"])))
            add = beta_pred * S[k].Fobs_G / Gp[ia] * Mp[ia]
            c, sig = corr_sig(k)
            inj[k] = fit(S[k], S[k].d + add, sig, corr=c, pair=(Mp, Gp), teff_prior=prior(S[k]))["beta"]
        bt = bh[TARGET]["beta"]
        _, Mp, Gp = S[TARGET].pair_rows(T)
        ia = int(np.argmin(abs(S[TARGET].avs - av_t)))
        rec["_pair_over_model_target"] = (beta_pred * S[TARGET].Fobs_G / Gp[ia] * Mp[ia]
                                          / corrected_single[TARGET]["model"]).tolist()
        c, sig = corr_sig(TARGET)
        fx = fit(S[TARGET], S[TARGET].d, sig, corr=c, pair=(Mp, Gp), beta_fixed=beta_pred, teff_prior=prior(S[TARGET]))
        # does beta_hat of the controls track stellar parameters? linear regression, prediction for the target
        X = lambda k: [1.0] + [float(S[k].meta[q]) for q in ("teff_gspspec_calib", "mh_gspspec_calib",
                                                             "logg_gspspec_calib", "ag_gspphot")]
        A = np.array([X(k) for k in ctrl])
        yv = np.array([bh[k]["beta"] for k in ctrl])
        coef, *_ = np.linalg.lstsq(A, yv, rcond=None)
        rsd = np.std(yv - A @ coef, ddof=A.shape[1])
        rec.update({
            "target_beta_hat": bt, "target_beta_err_formal": bh[TARGET]["beta_err_formal"],
            "target_teff_av_with_free_pair": [bh[TARGET]["teff"], bh[TARGET]["av"]],
            "controls_beta_hat": {str(k): bh[k]["beta"] for k in ctrl},
            "injected_beta_hat": {str(k): inj[k] for k in ctrl},
            "all": stats_block(bt, np.array([bh[k]["beta"] for k in ctrl]), np.array([inj[k] for k in ctrl]), beta_pred),
            "core": stats_block(bt, np.array([bh[k]["beta"] for k in core_in]), np.array([inj[k] for k in core_in]), beta_pred),
            "regression": {"coef_[1,teff,mh,logg,ag]": coef.tolist(), "resid_sd": float(rsd),
                           "target_predicted": float(np.array(X(TARGET)) @ coef),
                           "z_target_vs_prediction": float((bt - np.array(X(TARGET)) @ coef) / rsd)},
            "target_dchi2_fixed_pair_vs_none": float(fx["chi2"] - corrected_single[TARGET]["chi2"]),
        })
        key = name if name != "grid" else f"grid m={mcomp:.2f}"
        out["scenarios"][key] = rec
    # beta upper limits for the target from the null distribution (scenario-independent shape: use T = 7000 K)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=str(HERE.parent))
    a = ap.parse_args()
    cache = Path(a.cache).resolve()
    out = Path(a.out).resolve()
    (out / "data").mkdir(parents=True, exist_ok=True)

    meta = {int(r["source_id"]): r for r in read_csv(cache / "tap" / "stars.csv")}
    ctl = read_csv(cache / "controls.csv")
    core = {int(r["source_id"]) for r in ctl if r["core"] == "1"}
    keep = {TARGET} | {int(r["source_id"]) for r in ctl}
    meta = {k: v for k, v in meta.items() if k in keep}
    for r in read_csv(cache / "tap" / "ap_rvs.csv"):
        if int(r["source_id"]) in meta:
            meta[int(r["source_id"])].update(r)
    models = Models(cache)
    filters = Filters(cache, models.fine)
    scen_named, scen_grid = scenario_list()

    base = dict(lam_min=340, lam_max=1000, step=10, sys=0.02, sys_blue=0.04, sys_uv=0.08, sys_phot=0.02,
                bands=[], teff_prior_sig=100.0)
    configs = {
        "A_xp_teffprior": dict(base),
        "B_xp_teff_free": dict(base, teff_prior_sig=0.0),
        "C_xp_phot_teffprior": dict(base, bands=["Tycho BT", "Tycho VT", "2MASS J", "2MASS H", "2MASS Ks"]),
        "D_xp_400plus_teffprior": dict(base, lam_min=400),
    }
    R = {"target": TARGET, "controls": [str(k) for k in meta if k != TARGET], "core_controls": [str(k) for k in core],
         "configs": {}}
    for name, cfg in configs.items():
        print("config", name, flush=True)
        R["configs"][name] = run_config(cfg, meta, cache, models, filters, scen_named, scen_grid, core)
        for sn, s in R["configs"][name]["scenarios"].items():
            if not sn.startswith("grid"):
                for grp in ("all", "core"):
                    g = s[grp]
                    print(f"  {sn:32s} {grp:4s} n={g['n_controls']:2d} beta_pred={s['beta_G_pred']:.3f} "
                          f"target={s['target_beta_hat']:+.4f} ctrl={g['controls_mean']:+.4f}+-{g['controls_sd']:.4f} "
                          f"inj={g['injected_mean']:.4f}+-{g['injected_sd']:.4f} z_excl={g['z_excluded']:.2f} "
                          f"z_excess={g['z_target_vs_controls']:.2f} nabove={g['n_controls_at_or_above_target']} "
                          f"zreg={s['regression']['z_target_vs_prediction']:.2f} dchi2={s['target_dchi2_fixed_pair_vs_none']:.1f}",
                          flush=True)

    # small data products
    with open(out / "data" / "xp_dr3_sampled_all_stars.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["source_id", "wavelength_nm", "flux_W_m2_nm", "flux_error_W_m2_nm"])
        for sid in meta:
            lam, f, e = load_xp(cache, sid)
            for x, y, z in zip(lam, f / 100, e / 100):
                w.writerow([sid, f"{x:.0f}", f"{y:.5e}", f"{z:.4e}"])
    with open(out / "data" / "stars.csv", "w", newline="") as fh:
        keys = ["source_id", "ra", "dec", "l", "b", "phot_g_mean_mag", "bp_rp", "ruwe", "parallax", "teff_gspphot",
                "logg_gspphot", "ag_gspphot", "teff_gspspec_calib", "logg_gspspec_calib", "mh_gspspec_calib"]
        w = csv.DictWriter(fh, fieldnames=keys + ["phot"], extrasaction="ignore")
        w.writeheader()
        for sid, m in meta.items():
            row = {k: m.get(k) for k in keys}
            row["phot"] = json.dumps(load_phot(cache, sid))
            w.writerow(row)
    json.dump(R, open(out / "data" / "full_results.json", "w"), separators=(",", ":"))
    print("written")


if __name__ == "__main__":
    main()
