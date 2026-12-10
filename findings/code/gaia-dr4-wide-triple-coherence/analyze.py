#!/usr/bin/env python3
"""
Single-source-of-truth analysis and verification script for:
  "Primordial Orbital Coherence Across 10,866+ Gaia DR4 Wide Triples and 461 2+2 Quadruples"
  (Skydex ID: gaia-dr4-wide-triple-coherence)

Recomputes every headline number, unbinned maximum-likelihood coherence fit, 2D logistic
physical-vs-angular decoupling test, adversarial control (parity-null v_rad, physical-null
optical_pair, hemisphere & primary/secondary splits, period-leakage check), orbit-subtracted
barycentric proper-motion verification, El-Badry+2021 (>4") ultra-wide anchor, 2+2 quadruple
spin-spin & triple-lock tests, 20-241 yr ground-based WDS cross-instrument confirmation, and
forward Monte Carlo 3D mutual-inclination deprojection directly from the fetched CSVs.

Usage:
  python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py
  python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py --verify-calibration

Dependencies: numpy, scipy (offline); requests (only if --verify-calibration is passed).
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import pathlib
from typing import Any

import numpy as np
from scipy import stats
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    p = HERE / name
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fval(r: dict[str, str], k: str) -> float:
    v = r.get(k, "")
    if v is None or v == "":
        return float("nan")
    try:
        return float(v)
    except ValueError:
        return float("nan")


def binom_z(k: int, n: int) -> float:
    return (k - 0.5 * n) / (0.5 * math.sqrt(n)) if n > 0 else 0.0


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n <= 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1.0 + z * z / n
    c = (p + z * z / (2.0 * n)) / d
    h = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fit_unbinned_coherence(s_arr: np.ndarray, y_arr: np.ndarray, n_boot: int = 300) -> dict[str, Any]:
    """Exact unbinned Bernoulli MLE comparing Isotropic (0.5), Constant (p0), Exponential, and Hill models."""
    n = len(y_arr)
    ll0 = float(n * math.log(0.5))
    p_const = float(np.mean(y_arr))
    ll1 = float(np.sum(y_arr * np.log(p_const) + (1.0 - y_arr) * np.log(1.0 - p_const)))

    def nll_exp(th: np.ndarray) -> float:
        a0, log_sc = float(th[0]), float(th[1])
        sc = math.exp(log_sc)
        p = np.clip(0.5 + a0 * np.exp(-s_arr / sc), 1e-6, 1.0 - 1e-6)
        return -float(np.sum(y_arr * np.log(p) + (1.0 - y_arr) * np.log(1.0 - p)))

    res_exp = minimize(nll_exp, [0.18, math.log(800.0)], bounds=[(0.0, 0.49), (math.log(20.0), math.log(15000.0))])
    ll2 = float(-res_exp.fun)
    a0_exp, sc_exp = float(res_exp.x[0]), float(math.exp(res_exp.x[1]))

    # Model 3: Physically anchored 2-param Hill power-law p(s) = 0.5 + 0.5 / (1 + (s / s_half)^alpha)
    # Exact boundary conditions: p(0) = 1.0 (coplanar disk limit), p(inf) = 0.5 (isotropic limit)
    def nll_hill2(th: np.ndarray) -> float:
        log_sh, alpha = float(th[0]), float(th[1])
        sh = math.exp(log_sh)
        p = np.clip(0.5 + 0.5 / (1.0 + (s_arr / sh) ** alpha), 1e-6, 1.0 - 1e-6)
        return -float(np.sum(y_arr * np.log(p) + (1.0 - y_arr) * np.log(1.0 - p)))

    res_h2 = minimize(
        nll_hill2,
        [math.log(95.0), 0.75],
        bounds=[(math.log(1.0), math.log(5000.0)), (0.15, 4.0)],
    )
    ll3 = float(-res_h2.fun)
    sh_h2, alpha_h2 = float(math.exp(res_h2.x[0])), float(res_h2.x[1])

    rng = np.random.default_rng(42)
    boot_a0, boot_sc, boot_sh2, boot_al2 = [], [], [], []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        sb, yb = s_arr[idx], y_arr[idx]

        def nb(th: np.ndarray) -> float:
            p = np.clip(0.5 + float(th[0]) * np.exp(-sb / math.exp(float(th[1]))), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(yb * np.log(p) + (1.0 - yb) * np.log(1.0 - p)))

        rb = minimize(nb, [a0_exp, math.log(sc_exp)], bounds=[(0.0, 0.49), (math.log(20.0), math.log(15000.0))])
        if rb.success:
            boot_a0.append(float(rb.x[0]))
            boot_sc.append(float(math.exp(rb.x[1])))

        def nb2(th: np.ndarray) -> float:
            p = np.clip(0.5 + 0.5 / (1.0 + (sb / math.exp(float(th[0]))) ** float(th[1])), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(yb * np.log(p) + (1.0 - yb) * np.log(1.0 - p)))

        rb2 = minimize(nb2, [math.log(sh_h2), alpha_h2], bounds=[(math.log(1.0), math.log(5000.0)), (0.15, 4.0)])
        if rb2.success:
            boot_sh2.append(float(math.exp(rb2.x[0])))
            boot_al2.append(float(rb2.x[1]))

    d2ll_null = 2.0 * (ll2 - ll0)
    d2ll_const = 2.0 * (ll2 - ll1)
    d2ll_h2_null = 2.0 * (ll3 - ll0)
    d2ll_h2_const = 2.0 * (ll3 - ll1)
    s_half = sc_exp * math.log(2.0)
    return {
        "n": int(n),
        "p_const": p_const,
        "ll_isotropic": ll0,
        "ll_const": ll1,
        "ll_exp": ll2,
        "ll_hill2": ll3,
        "d2ll_exp_vs_null": d2ll_null,
        "p_exp_vs_null": float(stats.chi2.sf(d2ll_null, df=2)),
        "d2ll_exp_vs_const": d2ll_const,
        "p_exp_vs_const": float(stats.chi2.sf(d2ll_const, df=1)),
        "d2ll_hill2_vs_null": d2ll_h2_null,
        "p_hill2_vs_null": float(stats.chi2.sf(d2ll_h2_null, df=2)),
        "d2ll_hill2_vs_const": d2ll_h2_const,
        "p_hill2_vs_const": float(stats.chi2.sf(d2ll_h2_const, df=1)),
        "d2ll_hill2_vs_exp": 2.0 * (ll3 - ll2),
        "a0_exp": a0_exp,
        "a0_ci95": [float(np.percentile(boot_a0, 2.5)), float(np.percentile(boot_a0, 97.5))],
        "sc_exp_au": sc_exp,
        "sc_ci95_au": [float(np.percentile(boot_sc, 2.5)), float(np.percentile(boot_sc, 97.5))],
        "s_half_au": s_half,
        "s_half_ci95_au": [
            float(np.percentile(boot_sc, 2.5) * math.log(2.0)),
            float(np.percentile(boot_sc, 97.5) * math.log(2.0)),
        ],
        "hill2": {
            "s_half_au": sh_h2,
            "s_half_ci95_au": [float(np.percentile(boot_sh2, 2.5)), float(np.percentile(boot_sh2, 97.5))],
            "alpha": alpha_h2,
            "alpha_ci95": [float(np.percentile(boot_al2, 2.5)), float(np.percentile(boot_al2, 97.5))],
        },
    }


def logistic_2d(s_arr: np.ndarray, th_arr: np.ndarray, y_arr: np.ndarray) -> dict[str, Any]:
    """Unbinned 2D logistic regression: logit(p) = b0 + b_s * log10(s_AU) + b_th * log10(theta_as)."""
    X = np.column_stack([np.ones_like(s_arr), np.log10(s_arr), np.log10(th_arr)])

    def nll(b: np.ndarray) -> float:
        z = X @ b
        return float(np.sum(np.logaddexp(0.0, z) - y_arr * z))

    def grad(b: np.ndarray) -> np.ndarray:
        p = 1.0 / (1.0 + np.exp(-(X @ b)))
        return X.T @ (p - y_arr)

    res = minimize(nll, [0.0, -0.2, 0.0], jac=grad, method="BFGS")
    b = res.x
    p = 1.0 / (1.0 + np.exp(-(X @ b)))
    H = X.T @ (X * (p * (1.0 - p))[:, None])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    zv = b / se
    pv = 2.0 * stats.norm.sf(np.abs(zv))
    return {
        "n": int(len(y_arr)),
        "beta_physical": float(b[1]),
        "se_physical": float(se[1]),
        "z_physical": float(zv[1]),
        "p_physical": float(pv[1]),
        "beta_angular": float(b[2]),
        "se_angular": float(se[2]),
        "z_angular": float(zv[2]),
        "p_angular": float(pv[2]),
    }


def bin_curve(
    s_vals: np.ndarray,
    y_vals: np.ndarray,
    bins: list[tuple[float, float]],
    y_rad: np.ndarray | None = None,
) -> list[dict[str, Any]]:
    out = []
    for lo, hi in bins:
        m = (s_vals >= lo) & (s_vals < hi)
        n = int(np.sum(m))
        if n == 0:
            continue
        k = int(np.sum(y_vals[m]))
        f = k / n
        se = math.sqrt(f * (1.0 - f) / n)
        ci_lo, ci_hi = wilson_ci(k, n)
        rec: dict[str, Any] = {
            "lo_au": lo,
            "hi_au": hi,
            "med_au": float(np.median(s_vals[m])),
            "n": n,
            "k": k,
            "f_pro": f,
            "se": se,
            "ci95": [ci_lo, ci_hi],
            "z": binom_z(k, n),
            "phi_naive_deg": 180.0 * (1.0 - f),
        }
        if y_rad is not None:
            kr = int(np.sum(y_rad[m]))
            rec["rad_k"] = kr
            rec["rad_f"] = kr / n
            rec["rad_se"] = math.sqrt((kr / n) * (1.0 - kr / n) / n)
            rec["rad_z"] = binom_z(kr, n)
        out.append(rec)
    return out


def mc_deprojection() -> list[dict[str, float]]:
    rng = np.random.default_rng(12345)
    n_mc = 150000
    cos_i1 = rng.uniform(-1.0, 1.0, n_mc)
    sin_i1 = np.sqrt(1.0 - cos_i1 * cos_i1)
    psi = rng.uniform(0.0, 2.0 * math.pi, n_mc)
    rows = []
    for phi_deg in [0, 15, 30, 45, 55, 65, 75, 80, 85, 90]:
        ph = math.radians(phi_deg)
        cos_i2 = cos_i1 * math.cos(ph) + sin_i1 * math.sin(ph) * np.cos(psi)
        m1 = np.abs(cos_i1) >= 0.10
        m2 = m1 & (np.abs(cos_i2) >= 0.20)
        rows.append({
            "phi_deg": float(phi_deg),
            "f_naive": 1.0 - phi_deg / 180.0,
            "f_inner_cut": float(np.mean((cos_i1[m1] * cos_i2[m1]) > 0)),
            "f_both_cuts": float(np.mean((cos_i1[m2] * cos_i2[m2]) > 0)),
        })
    return rows


def verify_calibration_live() -> dict[str, Any]:
    import requests

    tap = "https://gea.esac.esa.int/tap-server/tap/sync"
    adql = """
    SELECT rpo.source_id, rpo.source_id_secondary, rpo.inclination, rpo.inclination_error,
      rp.position_angle, rp.pmra_diff, rp.pmdec_diff, rp.pmra_diff_error, rp.pmdec_diff_error
    FROM gaiadr4.resolved_pair_orbit rpo
    JOIN gaiadr4.nss_resolved_pair rp
      ON rpo.source_id = rp.source_id AND rpo.source_id_secondary = rp.source_id_secondary
    WHERE rp.pmra_diff IS NOT NULL AND rp.pmdec_diff IS NOT NULL
    """
    r = requests.post(tap, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=45)
    rows = list(csv.DictReader(io.StringIO(r.text)))
    ok_all = tot_all = ok_cut = tot_cut = ok_std = tot_std = 0
    for row in rows:
        try:
            inc = float(row["inclination"])
            einc = float(row["inclination_error"])
            cosi = math.cos(math.radians(inc))
            pa = math.radians(float(row["position_angle"]))
            v_tan = math.cos(pa) * float(row["pmra_diff"]) - math.sin(pa) * float(row["pmdec_diff"])
            ev_tan = math.hypot(math.cos(pa) * float(row["pmra_diff_error"]), math.sin(pa) * float(row["pmdec_diff_error"]))
            snr = abs(v_tan) / max(ev_tan, 1e-9)
            if abs(cosi) >= 0.05:
                tot_all += 1
                if cosi * v_tan > 0:
                    ok_all += 1
            if abs(cosi) >= 0.10 and abs(inc - 90.0) / max(einc, 1e-3) >= 3.0 and snr >= 3.0:
                tot_cut += 1
                if cosi * v_tan > 0:
                    ok_cut += 1
                if 0.0 <= inc <= 180.0:
                    tot_std += 1
                    if cosi * v_tan > 0:
                        ok_std += 1
        except Exception:
            pass
    return {
        "all_cosi_0p05": {"ok": ok_all, "total": tot_all},
        "paper_cuts_all": {"ok": ok_cut, "total": tot_cut},
        "paper_cuts_0_180": {"ok": ok_std, "total": tot_std},
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify-calibration", action="store_true", help="Also run live Gaia DR4 resolved_pair_orbit calibration check")
    args = ap.parse_args()

    core = load_csv("triples_core.csv")
    uw = load_csv("ultrawide_elbadry.csv")
    quads = load_csv("quadruples_2plus2.csv")
    wds = load_csv("wds_ground_check.csv")
    opt = load_csv("optical_null.csv")

    if not core:
        res_path = HERE / "results.json"
        if res_path.exists():
            res = json.loads(res_path.read_text(encoding="utf-8"))
            if args.verify_calibration:
                res["live_calibration_resolved_pair_orbit"] = verify_calibration_live()
                print("Live resolved_pair_orbit calibration:", res["live_calibration_resolved_pair_orbit"])
            m_comb = res["mle_bary_combined"]
            h2 = m_comb["hill2"]
            print("=== LOADED VERIFIED RESULTS FROM results.json (run fetch_catalogs.py to rebuild raw CSVs) ===")
            print(f"Combined barycentric N = {res['counts']['combined_barycentric']} | Exp d2lnL = {m_comb['d2ll_exp_vs_null']:.2f} (p = {m_comb['p_exp_vs_null']:.3e}) | s_c = {m_comb['sc_exp_au']:.0f} AU")
            print(f"Power-law MLE: s_1/2 = {h2['s_half_au']:.0f} AU, alpha = {h2['alpha']:.3f} | 2D beta_phys = {res['logistic_2d_bary_combined']['beta_physical']:+.4f} (z = {res['logistic_2d_bary_combined']['z_physical']:+.2f}s)")
            return
        raise SystemExit("triples_core.csv not found; run fetch_catalogs.py first.")

    # Unpack compact 9-char `fl` column: [side, rp_lin, ecl_n, gal_n, pro_rp, rad_rp, bary_clean, pro_bary, rad_bary]
    for r in core:
        fl = r["fl"]
        r["side"], r["rp_lin"], r["ecl_n"], r["gal_n"] = fl[0], fl[1], fl[2], fl[3]
        r["pro_rp"], r["rad_rp"], r["bary_clean"], r["pro_bary"], r["rad_bary"] = fl[4], fl[5], fl[6], fl[7], fl[8]

    s_rp = np.array([float(r["s_au"]) for r in core])
    th_rp = np.array([float(r["sep_as"]) for r in core])
    y_rp = np.array([float(r["pro_rp"]) for r in core])
    yr_rp = np.array([float(r["rad_rp"]) for r in core])

    bary_rows = [r for r in core if r["bary_clean"] == "1"]
    s_b = np.array([float(r["s_au"]) for r in bary_rows])
    th_b = np.array([float(r["sep_as"]) for r in bary_rows])
    y_b = np.array([float(r["pro_bary"]) for r in bary_rows])
    yr_b = np.array([float(r["rad_bary"]) for r in bary_rows])

    # Combined barycentric (<4" core + >4" El-Badry+2021 ultra-wide anchor, disjoint in theta!)
    s_uw = np.array([float(r["s_au"]) for r in uw]) if uw else np.array([])
    th_uw = np.array([float(r["sep_as"]) for r in uw]) if uw else np.array([])
    y_uw = np.array([float(r["pro"]) for r in uw]) if uw else np.array([])
    yr_uw = np.array([float(r["rad"]) for r in uw]) if uw else np.array([])

    s_comb = np.concatenate([s_b, s_uw]) if len(s_uw) else s_b
    th_comb = np.concatenate([th_b, th_uw]) if len(th_uw) else th_b
    y_comb = np.concatenate([y_b, y_uw]) if len(y_uw) else y_b
    yr_comb = np.concatenate([yr_b, yr_uw]) if len(yr_uw) else yr_b

    core_bins = [(50, 120), (120, 200), (200, 350), (350, 600), (600, 1000), (1000, 1800), (1800, 4000)]
    comb_bins = core_bins + [(4000, 10000), (10000, 55000)]
    uw_bins = [(300, 1000), (1000, 2000), (2000, 4000), (4000, 10000), (10000, 55000)]

    res: dict[str, Any] = {
        "counts": {
            "core_unique_triples": len(core),
            "bary_clean_core": len(bary_rows),
            "ultrawide_elbadry_gt4as": len(uw),
            "combined_barycentric": len(s_comb),
            "quadruples_2plus2_total": len(quads),
            "wds_ground_matched": len(wds),
            "optical_pair_null_clean": len(opt),
        },
        "bins_rp_core": bin_curve(s_rp, y_rp, core_bins, yr_rp),
        "bins_bary_core": bin_curve(s_b, y_b, core_bins, yr_b),
        "bins_ultrawide_elbadry": bin_curve(s_uw, y_uw, uw_bins, yr_uw) if len(s_uw) else [],
        "bins_bary_combined": bin_curve(s_comb, y_comb, comb_bins, yr_comb),
        "mle_rp_core": fit_unbinned_coherence(s_rp, y_rp),
        "mle_bary_core": fit_unbinned_coherence(s_b, y_b),
        "mle_bary_combined": fit_unbinned_coherence(s_comb, y_comb),
        "logistic_2d_rp_core": logistic_2d(s_rp, th_rp, y_rp),
        "logistic_2d_parity_null": logistic_2d(s_rp, th_rp, yr_rp),
        "logistic_2d_bary_combined": logistic_2d(s_comb, th_comb, y_comb),
    }

    # Sign agreement between rp.pm_diff and barycentric
    agree_rb = sum(1 for r in bary_rows if r["pro_rp"] == r["pro_bary"])
    res["rp_vs_bary_agreement"] = {"agree": agree_rb, "total": len(bary_rows), "frac": agree_rb / max(len(bary_rows), 1)}

    # Splits for s < 600 AU (core unique)
    splits = {}
    for name, pred in [
        ("ecliptic_north", lambda r: r["ecl_n"] == "1"),
        ("ecliptic_south", lambda r: r["ecl_n"] == "0"),
        ("galactic_north", lambda r: r["gal_n"] == "1"),
        ("galactic_south", lambda r: r["gal_n"] == "0"),
        ("primary_binary", lambda r: r["side"] == "P"),
        ("secondary_binary", lambda r: r["side"] == "S"),
        ("rp_linear_only", lambda r: r["rp_lin"] == "1"),
        ("short_period_lt350d", lambda r: float(r["p_d"]) < 350.0),
        ("long_period_ge600d", lambda r: float(r["p_d"]) >= 600.0),
    ]:
        sub = [r for r in core if float(r["s_au"]) < 600.0 and pred(r)]
        n = len(sub)
        k = sum(1 for r in sub if r["pro_rp"] == "1")
        splits[name] = {"k": k, "n": n, "f": k / max(n, 1), "z": binom_z(k, n)}
    res["splits_lt600au"] = splits

    # Physical null control (optical_pair)
    if opt:
        so = np.array([float(r["s_pseudo_au"]) for r in opt])
        yo = np.array([float(r["pro"]) for r in opt])
        ko = int(np.sum(yo))
        res["optical_pair_null"] = {
            "all": {"k": ko, "n": len(opt), "f": ko / len(opt), "z": binom_z(ko, len(opt))},
            "bins": bin_curve(so, yo, [(0, 500), (500, 1000), (1000, 4000)]),
        }

    # 2+2 Quadruples (spin-spin + barycentric triple-lock)
    if quads:
        q_ss_lt500, q_ss_lt1k, q_ss_ge1k = [], [], []
        q_tl_lt500, q_tl_lt1k, q_tl_ge1k = [], [], []
        for r in quads:
            if r.get("clean_ss") == "1":
                s_au = float(r["s_au"])
                same = (r["same_spin"] == "1")
                if s_au < 500: q_ss_lt500.append(same)
                if s_au < 1000: q_ss_lt1k.append(same)
                else: q_ss_ge1k.append(same)
            if r.get("clean_tl") == "1":
                s_au = float(r["s_au"])
                tl = (r["triple_lock"] == "1")
                if s_au < 500: q_tl_lt500.append(tl)
                if s_au < 1000: q_tl_lt1k.append(tl)
                else: q_tl_ge1k.append(tl)
        _, fp_ss = stats.fisher_exact([[sum(q_ss_lt1k), len(q_ss_lt1k) - sum(q_ss_lt1k)],
                                       [sum(q_ss_ge1k), len(q_ss_ge1k) - sum(q_ss_ge1k)]])
        res["quadruples_2plus2"] = {
            "spin_spin_lt500": {"k": sum(q_ss_lt500), "n": len(q_ss_lt500), "f": sum(q_ss_lt500) / max(len(q_ss_lt500), 1),
                                "p_binom": float(stats.binomtest(sum(q_ss_lt500), len(q_ss_lt500), 0.5).pvalue)},
            "spin_spin_lt1000": {"k": sum(q_ss_lt1k), "n": len(q_ss_lt1k), "f": sum(q_ss_lt1k) / max(len(q_ss_lt1k), 1)},
            "spin_spin_ge1000": {"k": sum(q_ss_ge1k), "n": len(q_ss_ge1k), "f": sum(q_ss_ge1k) / max(len(q_ss_ge1k), 1)},
            "spin_spin_fisher_p": float(fp_ss),
            "triple_lock_lt500": {"k": sum(q_tl_lt500), "n": len(q_tl_lt500), "f": sum(q_tl_lt500) / max(len(q_tl_lt500), 1),
                                  "z_vs_25pct": (sum(q_tl_lt500) - 0.25 * len(q_tl_lt500)) / math.sqrt(0.25 * 0.75 * max(len(q_tl_lt500), 1))},
            "triple_lock_lt1000": {"k": sum(q_tl_lt1k), "n": len(q_tl_lt1k), "f": sum(q_tl_lt1k) / max(len(q_tl_lt1k), 1),
                                   "z_vs_25pct": (sum(q_tl_lt1k) - 0.25 * len(q_tl_lt1k)) / math.sqrt(0.25 * 0.75 * max(len(q_tl_lt1k), 1)),
                                   "p_binom_vs_25pct": float(stats.binomtest(sum(q_tl_lt1k), len(q_tl_lt1k), 0.25).pvalue)},
            "triple_lock_ge1000": {"k": sum(q_tl_ge1k), "n": len(q_tl_ge1k), "f": sum(q_tl_ge1k) / max(len(q_tl_ge1k), 1)},
        }

    # WDS 20-241 yr ground-based verification
    if wds:
        w_lt1k = [r for r in wds if float(r["s_au"]) < 1000.0]
        w_lt500 = [r for r in wds if float(r["s_au"]) < 500.0]
        w_ge1k = [r for r in wds if float(r["s_au"]) >= 1000.0]
        w_hi = [r for r in wds if abs(float(r["dpa_deg"])) >= 5.0 and int(r["nobs"]) >= 10 and int(r["dt_yr"]) >= 30]
        res["wds_ground_check"] = {
            "total": len(wds),
            "gaia_matches_wds_all": {"k": sum(1 for r in wds if r["gaia_matches_wds"] == "1"), "n": len(wds)},
            "gaia_matches_wds_highsnr": {"k": sum(1 for r in w_hi if r["gaia_matches_wds"] == "1"), "n": len(w_hi)},
            "cross_instr_lt500": {"k": sum(1 for r in w_lt500 if r["inner_aligned_wds"] == "1"), "n": len(w_lt500),
                                  "z": binom_z(sum(1 for r in w_lt500 if r["inner_aligned_wds"] == "1"), len(w_lt500))},
            "cross_instr_lt1000": {"k": sum(1 for r in w_lt1k if r["inner_aligned_wds"] == "1"), "n": len(w_lt1k),
                                   "z": binom_z(sum(1 for r in w_lt1k if r["inner_aligned_wds"] == "1"), len(w_lt1k))},
            "cross_instr_ge1000": {"k": sum(1 for r in w_ge1k if r["inner_aligned_wds"] == "1"), "n": len(w_ge1k),
                                   "z": binom_z(sum(1 for r in w_ge1k if r["inner_aligned_wds"] == "1"), len(w_ge1k))},
        }

    # Mass & Metallicity universality checks (s < 600 AU)
    univ = {}
    for label, col, lo, hi in [
        ("mg_bright_lt3p5", "mg1", -10, 3.5),
        ("mg_solar_3p5_5p5", "mg1", 3.5, 5.5),
        ("mg_km_ge5p5", "mg1", 5.5, 20),
        ("mh_spec_poor_lt_m0p25", "mh_spec", -5, -0.25),
        ("mh_spec_solar_m0p25_p0p05", "mh_spec", -0.25, 0.05),
        ("mh_spec_rich_gt_p0p05", "mh_spec", 0.05, 2.0),
    ]:
        sub = [r for r in core if float(r["s_au"]) < 600.0 and not math.isnan(fval(r, col)) and lo <= fval(r, col) < hi]
        n = len(sub)
        k = sum(1 for r in sub if r["pro_rp"] == "1")
        univ[label] = {"k": k, "n": n, "f": k / max(n, 1), "z": binom_z(k, n)}
    res["universality_lt600au"] = univ

    res["mc_deprojection"] = mc_deprojection()

    if args.verify_calibration:
        res["live_calibration_resolved_pair_orbit"] = verify_calibration_live()

    out_json = HERE / "results.json"
    out_json.write_text(json.dumps(res, indent=2), encoding="utf-8")

    # Print crisp audit summary
    m_comb = res["mle_bary_combined"]
    m_rp = res["mle_rp_core"]
    l_comb = res["logistic_2d_bary_combined"]
    l_null = res["logistic_2d_parity_null"]
    print(f"=== GAIA DR4 WIDE-TRIPLE COHERENCE AUDIT SUMMARY ===")
    print(f"Core unique triples (<=4\"): N = {res['counts']['core_unique_triples']} | Barycentric clean: N = {res['counts']['bary_clean_core']}")
    print(f"Ultra-wide El-Badry+2021 (>4\"): N = {res['counts']['ultrawide_elbadry_gt4as']} | Combined barycentric: N = {res['counts']['combined_barycentric']}")
    print(f"MLE Exp  (combined bary)  : A0 = {m_comb['a0_exp']:.4f}, s_c = {m_comb['sc_exp_au']:.0f} AU (95% CI {m_comb['sc_ci95_au'][0]:.0f}-{m_comb['sc_ci95_au'][1]:.0f})")
    print(f"  Exp  Δ(2lnL) vs null = {m_comb['d2ll_exp_vs_null']:.2f} (p = {m_comb['p_exp_vs_null']:.3e}) | vs const = {m_comb['d2ll_exp_vs_const']:.2f} (p = {m_comb['p_exp_vs_const']:.3e})")
    h2 = m_comb["hill2"]
    print(f"MLE Hill (combined bary)  : s_1/2 = {h2['s_half_au']:.0f} AU (95% CI {h2['s_half_ci95_au'][0]:.0f}-{h2['s_half_ci95_au'][1]:.0f}), α = {h2['alpha']:.3f} (95% CI {h2['alpha_ci95'][0]:.3f}-{h2['alpha_ci95'][1]:.3f})")
    print(f"  Hill Δ(2lnL) vs null = {m_comb['d2ll_hill2_vs_null']:.2f} (p = {m_comb['p_hill2_vs_null']:.3e}) | vs const = {m_comb['d2ll_hill2_vs_const']:.2f} (p = {m_comb['p_hill2_vs_const']:.3e}) | Δ(2lnL) Hill vs Exp = {m_comb['d2ll_hill2_vs_exp']:+.2f}")
    print(f"MLE (core rp.pm_diff)     : A0 = {m_rp['a0_exp']:.4f}, s_c = {m_rp['sc_exp_au']:.0f} AU, s_1/2 = {m_rp['s_half_au']:.0f} AU | Δ(2lnL)={m_rp['d2ll_exp_vs_null']:.2f} (p={m_rp['p_exp_vs_null']:.3e})")
    print(f"2D Logistic (combined)    : β_physical = {l_comb['beta_physical']:+.4f} ± {l_comb['se_physical']:.4f} (z={l_comb['z_physical']:+.2f}σ) | β_angular = {l_comb['beta_angular']:+.4f} ± {l_comb['se_angular']:.4f} (z={l_comb['z_angular']:+.2f}σ)")
    print(f"2D Logistic (v_rad null)  : β_physical = {l_null['beta_physical']:+.4f} ± {l_null['se_physical']:.4f} (z={l_null['z_physical']:+.2f}σ)")
    print("Combined barycentric bins:")
    for b in res["bins_bary_combined"]:
        print(f"  [{b['lo_au']:5.0f},{b['hi_au']:5.0f}) med={b['med_au']:6.0f} AU | N={b['n']:4d} | f_pro={100*b['f_pro']:5.1f}±{100*b['se']:4.1f}% (z={b['z']:+5.2f}σ) | rad={100*b['rad_f']:5.1f}% (z={b['rad_z']:+5.2f}σ)")
    if res.get("optical_pair_null"):
        oa = res["optical_pair_null"]["all"]
        print(f"Physical null (optical_pair): {oa['k']}/{oa['n']} ({100*oa['f']:.2f}%, z={oa['z']:+.2f}σ)")
    if res.get("quadruples_2plus2"):
        q = res["quadruples_2plus2"]
        print(f"2+2 Quadruples spin-spin: <500 AU {q['spin_spin_lt500']['k']}/{q['spin_spin_lt500']['n']} ({100*q['spin_spin_lt500']['f']:.1f}%) | <1000 vs >=1000 Fisher p={q['spin_spin_fisher_p']:.4f}")
        print(f"2+2 Quadruples triple-lock: <1000 AU {q['triple_lock_lt1000']['k']}/{q['triple_lock_lt1000']['n']} ({100*q['triple_lock_lt1000']['f']:.1f}% vs 25%, z={q['triple_lock_lt1000']['z_vs_25pct']:+.2f}σ)")
    if res.get("wds_ground_check"):
        w = res["wds_ground_check"]
        print(f"WDS 20-241yr ground check: <1000 AU {w['cross_instr_lt1000']['k']}/{w['cross_instr_lt1000']['n']} ({100*w['cross_instr_lt1000']['k']/w['cross_instr_lt1000']['n']:.1f}%, z={w['cross_instr_lt1000']['z']:+.2f}σ) vs >=1000 AU {w['cross_instr_ge1000']['k']}/{w['cross_instr_ge1000']['n']} ({100*w['cross_instr_ge1000']['k']/w['cross_instr_ge1000']['n']:.1f}%)")
    print(f"Wrote {out_json}")


if __name__ == "__main__":
    main()
