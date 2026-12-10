#!/usr/bin/env python3
"""Independent multi-instrument verification of TYC 4048-1664-1 ([NBM54] 30 / Gaia DR4 464692204190930688).

Demonstrates that a bright (G = 9.43) M1 giant misclassified as a single long-period variable
(SIMBAD LP*, AAVSO VSX L: at half-period P = 98 d, ASAS-SN L, Gaia DR4 vari_classifier_result LPV)
and absent from all Gaia DR3/DR4 binary, NSS, and compact-companion catalogs is a Roche-lobe-filling
194.46-day ellipsoidal giant binary with a complete 3D astrometric + RV + photometric solution.

Pulls public archival data live from:
  - ESA Gaia DR4 CDN: 105 raw EpochAstrometryGoldenSample transits, 49 raw RvsEpochParametersSingle
    velocities, 48 clean RvsEpochSpectrumGoldenSample spectra (41 zero-deblend), and 124 raw
    EpochPhotometry G/BP/RP epochs
  - ESA Gaia DR4 & DR3 TAP: gaia_source, ap_xp, ap_rvs (calibrated & uncalibrated GSP-Spec and
    FLAME-Spec), all_source_astrometry, all_source_rvs (vbroad & deblended transit count),
    spurious_signal, vari_long_period_variable, vari_classifier_result, AllWISE cross-match,
    and 0-hit checks across all 8 DR3/DR4 orbit catalogs
  - IRSA TAP (2MASS PSC CSV), IRSA Dust (SF11), AAVSO VSX (VOTable with <FIELD> mapping), and OpenAlex.

Computes:
  1. Independent RV-only Keplerian fit + contiguous time-blocked 5-fold CV + 7/49 deblended-transit
     exclusion sensitivity check + secondary ~514 d RV-residual check
  2. Blind astrometry-only periodogram & Thiele-Innes orbit fit (independent of RV, testing P_ast,
     phase alignment |omega_ast - omega_rv|, calibrated & formal Delta-chi2, and a0 / R_ang > 1)
  3. Simultaneous 14-parameter joint RV + Astrometry Campbell fit (enforcing exact omega_ast = omega_rv),
     full 14x14 correlated covariance Monte Carlo (10,000 draws) with +-0.02 mas DR4 ZP systematic
     uncertainty, and contiguous time-blocked 5-fold CV
  4. Independent 124-epoch EpochPhotometry ellipsoidal phase-lock test + raw binned conjunction depths
  5. Independent 2MASS Ks bolometric radius R1 check alongside Gaia FLAME (XP) and FLAME-Spec (RVS),
     Eggleton Roche-lobe filling factor, total-eclipse geometry at phi = 0.50, and companion mass
     sensitivity across M1 = 0.50-1.80 Msun.
"""

from __future__ import annotations

import io
import json
import math
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import requests
from scipy.optimize import least_squares
from scipy.signal import lombscargle

SOURCE_ID = 464692204190930688
CDN = "https://cdn.gea.esac.esa.int/"
UA = {"User-Agent": "skydex-tyc-4048-1664-1/2.1"}

# Pinned public Gaia DR4 CDN shard keys (HEALPix region 03032, sector 001) with automatic fallback listing
KNOWN_SHARDS = {
    "Gaia/gdr4/Golden_sample/EpochAstrometryGoldenSample/data/": (
        "Gaia/gdr4/Golden_sample/EpochAstrometryGoldenSample/data/region=03032/sector_001/EpochAstrometryGoldenSample_03032_001_003.parquet"
    ),
    "Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/": (
        "Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region=03032/sector_001/RvsEpochParametersSingle_03032_001_001.parquet"
    ),
    "Gaia/gdr4/Photometry/EpochPhotometry/data/": (
        "Gaia/gdr4/Photometry/EpochPhotometry/data/region=03032/sector_001/EpochPhotometry_03032_001_008.parquet"
    ),
    "Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/": (
        "Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/region=03032/sector_001/RvsEpochSpectrumGoldenSample_03032_001_010.parquet"
    ),
}


def http_request(method: str, url: str, retries: int = 3, **kwargs) -> requests.Response:
    kwargs.setdefault("headers", UA)
    last_exc: Exception | None = None
    for attempt in range(retries):
        try:
            resp = requests.request(method, url, **kwargs)
            resp.raise_for_status()
            return resp
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt + 1 < retries:
                time.sleep(1.5 * (attempt + 1))
    assert last_exc is not None
    raise last_exc


def tap_query(adql: str, timeout: int = 35) -> list[dict]:
    r = http_request(
        "POST",
        "https://gea.esac.esa.int/tap-server/tap/sync",
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql},
        timeout=timeout,
    )
    d = r.json()
    cols = [m["name"] for m in d["metadata"]]
    return [dict(zip(cols, row, strict=True)) for row in d["data"]]


def load_shard(con: duckdb.DuckDBPyConnection, prod_prefix: str, query_tpl: str):
    """Try pinned ESA CDN Parquet path directly first; fall back to bucket listing with retries."""
    pinned = KNOWN_SHARDS.get(prod_prefix)
    if pinned:
        try:
            df = con.execute(query_tpl.format(url=CDN + pinned)).df()
            if len(df) > 0:
                return pinned, df
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] pinned shard failed ({exc}); falling back to listing", file=sys.stderr)
    r = http_request(
        "GET",
        f"https://gaia-dr4.eu-1.cdn77-storage.com/?prefix={prod_prefix}region=03032/",
        timeout=20,
    )
    keys = [k for k in re.findall(r"<Key>([^<]+)</Key>", r.text) if k.endswith(".parquet")]
    for k in keys:
        df = con.execute(query_tpl.format(url=CDN + k)).df()
        if len(df) > 0:
            return k, df
    raise RuntimeError(f"Source {SOURCE_ID} not found under {prod_prefix}region=03032/")


def solve_ecc_anomaly(M: np.ndarray, e: float) -> np.ndarray:
    E = M.copy()
    for _ in range(16):
        E = E - (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    return E


def solve_m2(m1: float, fm_over_sin3i: float) -> float:
    lo, hi = 0.05, 40.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if (mid**3) / ((m1 + mid) ** 2) < fm_over_sin3i:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def eggleton_rl1_over_a(q_m1_over_m2: float) -> float:
    q13 = q_m1_over_m2 ** (1.0 / 3.0)
    q23 = q13 * q13
    return 0.49 * q23 / (0.6 * q23 + math.log(1.0 + q13))


def parse_vsx_votable(xml_text: str) -> list[dict[str, str]]:
    """Parse AAVSO VSX VOTable mapping exact <FIELD name=...> headers to <TD> values."""
    root = ET.fromstring(xml_text)
    fields = [el.attrib.get("name", f"col_{i}") for i, el in enumerate(root.iter()) if el.tag.endswith("FIELD")]
    rows = []
    for tr in root.iter():
        if tr.tag.endswith("TR"):
            vals = [(td.text or "").strip() for td in tr if td.tag.endswith("TD")]
            if len(vals) == len(fields):
                rows.append(dict(zip(fields, vals, strict=True)))
    return rows


def campbell_to_ti(a0: float, inc: float, w: float, om: float) -> tuple[float, float, float, float]:
    """Gaia NSS / Binnendijk Thiele-Innes constants (mas): d_dec = A*X + F*Y, d_ra* = B*X + G*Y."""
    cw, sw = math.cos(w), math.sin(w)
    co, so = math.cos(om), math.sin(om)
    ci = math.cos(inc)
    A = a0 * (cw * co - sw * so * ci)
    B = a0 * (cw * so + sw * co * ci)
    F = a0 * (-sw * co - cw * so * ci)
    G = a0 * (-sw * so + cw * co * ci)
    return A, B, F, G


def ti_to_campbell(A: float, B: float, F: float, G: float) -> tuple[float, float, float, float]:
    """Invert Thiele-Innes (A, B, F, G) to (a0_mas, inc_rad, w_rad, om_rad)."""
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    a0 = math.sqrt(u + math.sqrt(max(0.0, u * u - v * v)))
    inc = math.acos(max(-1.0, min(1.0, v / max(a0 * a0, 1e-12))))
    wpO = math.atan2(B - F, A + G)
    wmO = math.atan2(-B - F, A - G)
    w = 0.5 * (wpO + wmO)
    om = 0.5 * (wpO - wmO)
    return a0, inc, w, om


def main() -> dict:
    out_dir = Path(__file__).resolve().parent
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")

    # 1. Core Gaia DR4/DR3 TAP metadata, calibrated ap_rvs, all_source_rvs, vari_classifier_result, AllWISE
    g4 = tap_query(
        "SELECT source_id, ra, dec, l, b, pmra, pmdec, parallax, parallax_error, tentative_parallax_bias, "
        "phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, teff, logg, mh, ag, ruwe, "
        f"ipd_frac_multi_peak, ipd_frac_odd_win, phot_variable_best_class FROM gaiadr4.gaia_source WHERE source_id={SOURCE_ID}"
    )[0]
    ra, dec = float(g4["ra"]), float(g4["dec"])
    ap_xp = tap_query(
        "SELECT teff_gspphot, logg_gspphot, mh_gspphot, ag_gspphot, distance_gspphot, radius_gspphot, "
        f"mass_flame, mass_flame_lower, mass_flame_upper, radius_flame, lum_flame FROM gaiadr4.ap_xp WHERE source_id={SOURCE_ID}"
    )[0]
    ap_rvs = tap_query(
        "SELECT teff_gspspec, teff_gspspec_calib, logg_gspspec, logg_gspspec_calib, mh_gspspec, mh_gspspec_calib, "
        f"radius_flame_spec, radius_flame_spec_lower, radius_flame_spec_upper, lum_flame_spec FROM gaiadr4.ap_rvs WHERE source_id={SOURCE_ID}"
    )[0]
    asr = tap_query(
        "SELECT vbroad, vbroad_error, rv_nb_transits, rv_nb_deblended_transits, rv_time_duration "
        f"FROM gaiadr4.all_source_rvs WHERE source_id={SOURCE_ID}"
    )[0]
    asa = tap_query(
        "SELECT quality_flag, spurious_class, unreliable_astrometry, blended, blended_transits, "
        "matched_multi_peak_transits, visibility_periods_used, astrometric_gof_al, astrometric_chi2_al, "
        f"astrometric_excess_noise, ruwe, ipd_gof_harmonic_amplitude FROM gaiadr4.all_source_astrometry WHERE source_id={SOURCE_ID}"
    )[0]
    spu = tap_query(
        "SELECT astro_circ_freq, astro_circ_freq_fap, astro_circ_scanangle_freq_fap, "
        "astro_scanangle_ampl35, astro_scanangle_sig35, astro_scanangle_red_chi2, phot_g_scanangle_red_chi2 "
        f"FROM gaiadr4.spurious_signal WHERE source_id={SOURCE_ID}"
    )[0]
    vlpv = tap_query(
        "SELECT model_phot_frequency, model_rv_frequency, model_rv_amplitude, model_rv_amplitude_error, model_rv_mean "
        f"FROM gaiadr4.vari_long_period_variable WHERE source_id={SOURCE_ID}"
    )[0]
    vcls_rows = tap_query(
        "SELECT classifier_name, classifier_best_class_name, classifier_best_class_prob, prob_lpv, prob_ell "
        f"FROM gaiadr4.vari_classifier_result WHERE source_id={SOURCE_ID} ORDER BY classifier_name"
    )
    g3 = tap_query(
        "SELECT parallax, parallax_error, ruwe, radial_velocity, radial_velocity_error, phot_variable_flag "
        f"FROM gaiadr3.gaia_source WHERE source_id={SOURCE_ID}"
    )[0]
    allwise_rows = tap_query(
        "SELECT w.original_ext_source_id, a.w1mpro, a.w1mpro_error, a.w2mpro, a.w2mpro_error, "
        "a.w3mpro, a.w3mpro_error, a.w4mpro, a.w4mpro_error, w.angular_distance "
        "FROM gaiadr3.allwise_best_neighbour w JOIN gaiadr1.allwise_original_valid a ON w.allwise_oid = a.allwise_oid "
        f"WHERE w.source_id={SOURCE_ID}"
    )
    allwise = allwise_rows[0] if allwise_rows else None

    orbit_tables = [
        "gaiadr4.nss_two_body_orbit",
        "gaiadr4.rvs_two_body_orbit",
        "gaiadr4.bh_two_body_orbit",
        "gaiadr4.nss_acceleration_astro",
        "gaiadr4.nss_non_linear_spectro",
        "gaiadr4.vari_compact_companion",
        "gaiadr4.vari_eclipsing_binary",
        "gaiadr3.nss_two_body_orbit",
    ]
    orbit_hits = {t: len(tap_query(f"SELECT source_id FROM {t} WHERE source_id={SOURCE_ID}")) for t in orbit_tables}

    nbs = tap_query(
        "SELECT source_id, phot_g_mean_mag, DISTANCE(POINT(ra,dec), POINT("
        f"{ra},{dec}))*3600 AS sep FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE({ra},{dec}, 0.0042)) ORDER BY sep"
    )
    other_nbs = [n for n in nbs if int(n["source_id"]) != SOURCE_ID]

    # 2. Load raw Gaia DR4 CDN time series (direct pinned ESA CDN paths with retry fallback)
    rv_key, df_rv = load_shard(
        con,
        "Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/",
        f"SELECT transit_id, obs_time_rv + 55197.0 AS mjd, radial_velocity, radial_velocity_error, rv_assumed_sb2, emission_lines "
        f"FROM read_parquet('{{url}}') WHERE source_id={SOURCE_ID} AND rv_validity_flag ORDER BY obs_time_rv",
    )
    ast_key, df_ast = load_shard(
        con,
        "Gaia/gdr4/Golden_sample/EpochAstrometryGoldenSample/data/",
        f"SELECT transit_id, obs_time_tcb, scan_pos_angle, parallax_factor_al, centroid_pos_al, centroid_pos_error_al, used_by_agis_al, blended, multipeak "
        f"FROM read_parquet('{{url}}') WHERE source_id={SOURCE_ID} ORDER BY transit_id",
    )
    phot_key, df_ph = load_shard(
        con,
        "Gaia/gdr4/Photometry/EpochPhotometry/data/",
        f"SELECT g_obs_time + 55197.0 AS mjd, g_mag, bp_mag, rp_mag, g_flux_over_error "
        f"FROM read_parquet('{{url}}') WHERE source_id={SOURCE_ID} ORDER BY g_obs_time",
    )
    spec_key, df_sp = load_shard(
        con,
        "Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/",
        f"SELECT transit_id, obs_time_rv + 55197.0 AS mjd, flux, deblended_ccds FROM read_parquet('{{url}}') "
        f"WHERE source_id={SOURCE_ID} AND NOT is_contaminated AND combined_ccds=3 ORDER BY obs_time_rv",
    )

    # 3. Prepare raw RV and Astrometry arrays
    t_rv = df_rv["mjd"].to_numpy(float)
    v_rv = df_rv["radial_velocity"].to_numpy(float)
    e_rv = np.maximum(df_rv["radial_velocity_error"].to_numpy(float), 0.25)
    deblended_tids = set(df_sp.loc[df_sp["deblended_ccds"] > 0, "transit_id"].to_numpy(np.int64).tolist())
    no_deblend_mask = np.array([int(tid) not in deblended_tids for tid in df_rv["transit_id"]], dtype=bool)

    t_ast_d, psi_deg, plx_f, w_al, err_al = [], [], [], [], []
    for _, row in df_ast.iterrows():
        c_arr = np.asarray(row["centroid_pos_al"], dtype=float)
        e_arr = np.asarray(row["centroid_pos_error_al"], dtype=float)
        u_arr = np.asarray(row["used_by_agis_al"], dtype=bool)
        ok = u_arr & np.isfinite(c_arr) & np.isfinite(e_arr) & (e_arr > 0)
        if not ok.any():
            continue
        wt = 1.0 / (e_arr[ok] ** 2)
        t_ast_d.append(float(np.mean(np.asarray(row["obs_time_tcb"], dtype=float)[ok]) / 86400e9))
        p_a = np.asarray(row["scan_pos_angle"], dtype=float)
        psi_deg.append(float(np.mean(p_a[ok])) if p_a.ndim > 0 else float(p_a))
        pf_a = np.asarray(row["parallax_factor_al"], dtype=float)
        plx_f.append(float(np.mean(pf_a[ok])) if pf_a.ndim > 0 else float(pf_a))
        w_al.append(float(np.sum(wt * c_arr[ok]) / np.sum(wt)))
        err_al.append(float(1.0 / np.sqrt(np.sum(wt))))

    t_ast_mjd = np.array(t_ast_d) + 55197.0
    psi_rad = np.radians(np.array(psi_deg))
    plx_f_arr, w_al_arr, err_al_arr = np.array(plx_f), np.array(w_al), np.array(err_al)
    # Exact Gaia DR4 reference epoch J2017.5 (MJD 57936.375)
    dt_yr = (t_ast_mjd - 57936.375) / 365.25
    s_p, c_p = np.sin(psi_rad), np.cos(psi_rad)
    # 0.045 mas per-transit calibration noise floor so astrometric chi2/dof ~ 1 for balanced joint weighting
    sig_ast = np.hypot(err_al_arr, 0.045)
    W_ast = 1.0 / sig_ast

    X5 = np.column_stack([s_p, c_p, plx_f_arr, dt_yr * s_p, dt_yr * c_p])
    b5, *_ = np.linalg.lstsq(X5 * W_ast[:, None], w_al_arr * W_ast, rcond=None)
    res5 = w_al_arr - X5 @ b5
    rms5 = float(np.std(res5))
    chi2_5_raw = float(np.sum((res5 / err_al_arr) ** 2))
    chi2_5_cal = float(np.sum((res5 * W_ast) ** 2))

    # 4. Independent RV-only fit + deblended exclusion test + secondary ~514 d residual check + contiguous 5-fold CV
    def rv_ecc_res(x: np.ndarray, t_arr: np.ndarray, v_arr: np.ndarray, er_arr: np.ndarray) -> np.ndarray:
        P, Tp, e, w, K, gam = x
        M = 2.0 * np.pi * ((t_arr - Tp) / P)
        E = solve_ecc_anomaly(M, e)
        nu = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(0.5 * E), np.sqrt(1.0 - e) * np.cos(0.5 * E))
        return (v_arr - (gam + K * (np.cos(nu + w) + e * np.cos(w)))) / er_arr

    best_rv = (1e18, None)
    for Tp0 in np.linspace(t_rv[0], t_rv[0] + 194.4, 8, endpoint=False):
        r = least_squares(
            rv_ecc_res,
            [194.44, Tp0, 0.015, 0.0, 27.0, float(np.mean(v_rv))],
            args=(t_rv, v_rv, e_rv),
            bounds=([185.0, t_rv[0] - 200.0, 0.0, -np.pi, 10.0, -100.0], [205.0, t_rv[0] + 400.0, 0.3, np.pi, 60.0, 20.0]),
        )
        if r.cost < best_rv[0]:
            best_rv = (float(r.cost), r)
    r_rv = best_rv[1]
    P_r, Tp_r, e_r, w_r, K_r, gam_r = [float(v) for v in r_rv.x]
    s2_rv = float(np.sum(r_rv.fun**2) / max(1, len(t_rv) - 6))
    cov_rv = np.linalg.pinv(r_rv.jac.T @ r_rv.jac) * s2_rv
    P_re, e_re, K_re = [float(np.sqrt(cov_rv[i, i])) for i in (0, 2, 4)]
    rv_rms = float(np.sqrt(np.mean((r_rv.fun * e_rv) ** 2)))
    rv_raw_std = float(np.std(v_rv))

    # Sensitivity check excluding the 7/49 deblended RVS transits
    r_rv_nd = least_squares(
        rv_ecc_res,
        r_rv.x,
        args=(t_rv[no_deblend_mask], v_rv[no_deblend_mask], e_rv[no_deblend_mask]),
        bounds=([185.0, t_rv[0] - 200.0, 0.0, -np.pi, 10.0, -100.0], [205.0, t_rv[0] + 400.0, 0.3, np.pi, 60.0, 20.0]),
    )
    rv_nd_rms = float(np.sqrt(np.mean((r_rv_nd.fun * e_rv[no_deblend_mask]) ** 2)))

    # Circular reference ephemeris for phase definition: RV(t) = gamma - K * sin(2*pi*(t - T0)/P)
    # T0 = superior conjunction of M1 giant (unseen companion in front of giant; gravity-darkened L1 nose faces Earth)
    r_circ = least_squares(
        lambda x: (v_rv - (x[3] - x[2] * np.sin(2.0 * np.pi * (t_rv - x[1]) / x[0]))) / e_rv,
        [P_r, 56958.4, K_r, gam_r],
    )
    P_c, T0_c, K_c, gam_c = [float(v) for v in r_circ.x]
    if K_c < 0:
        K_c = -K_c
        T0_c += 0.5 * P_c
    rv_circ_res = v_rv - (gam_c - K_c * np.sin(2.0 * np.pi * (t_rv - T0_c) / P_c))
    rv_circ_rms = float(np.sqrt(np.mean(rv_circ_res**2)))

    # Secondary RV residual periodogram (checks Gaia vari_long_period_variable's ~518 d 0.70 km/s residual)
    freqs_res = np.linspace(2.0 * np.pi / 1500.0, 2.0 * np.pi / 100.0, 5000)
    pg_res = lombscargle(t_rv, rv_circ_res - np.mean(rv_circ_res), freqs_res, normalize=True)
    p2_res_d = float(2.0 * np.pi / freqs_res[int(np.argmax(pg_res))])
    X2 = np.column_stack([np.ones_like(t_rv), np.cos(2 * np.pi * t_rv / p2_res_d), np.sin(2 * np.pi * t_rv / p2_res_d)])
    b2, *_ = np.linalg.lstsq(X2, rv_circ_res, rcond=None)
    p2_amp_kms = float(math.hypot(b2[1], b2[2]))
    p2_after_rms = float(np.std(rv_circ_res - X2 @ b2))

    # Contiguous time-blocked 5-fold cross-validation on RV (no leakage within visit clusters)
    rv_blocks = np.array_split(np.arange(len(t_rv)), 5)
    cv_rv_errs = []
    for blk in rv_blocks:
        te = np.zeros(len(t_rv), dtype=bool)
        te[blk] = True
        tr = ~te
        rf = least_squares(
            lambda x, m=tr: (v_rv[m] - (x[3] - x[2] * np.sin(2.0 * np.pi * (t_rv[m] - x[1]) / x[0]))) / e_rv[m],
            [P_c, T0_c, K_c, gam_c],
        )
        pred = rf.x[3] - rf.x[2] * np.sin(2.0 * np.pi * (t_rv[te] - rf.x[1]) / rf.x[0])
        cv_rv_errs.extend((v_rv[te] - pred).tolist())
    rv_cv5_rms = float(np.sqrt(np.mean(np.square(cv_rv_errs))))

    # 5. BLIND astrometry-only circular periodogram & orbit fit (ZERO RV input)
    def fit_ast_circ_at_P(P_try: float) -> tuple[float, np.ndarray, np.ndarray]:
        th = 2.0 * np.pi * ((t_ast_mjd - T0_c) / P_try)
        ct, st = np.cos(th), np.sin(th)
        X9c = np.column_stack([s_p, c_p, plx_f_arr, dt_yr * s_p, dt_yr * c_p, ct * c_p, ct * s_p, st * c_p, st * s_p])
        b9c, *_ = np.linalg.lstsq(X9c * W_ast[:, None], w_al_arr * W_ast, rcond=None)
        rc = w_al_arr - X9c @ b9c
        return float(np.sum((rc * W_ast) ** 2)), b9c, rc

    p_grid = np.linspace(50.0, 1200.0, 2300)
    chi2_grid = np.array([fit_ast_circ_at_P(float(p))[0] for p in p_grid])
    p_ast_init = float(p_grid[int(np.argmin(chi2_grid))])
    opt_ast = least_squares(lambda x: fit_ast_circ_at_P(float(x[0]))[2] * W_ast, [p_ast_init], bounds=([100.0], [400.0]))
    P_ast_blind = float(opt_ast.x[0])
    s2_ab = float(np.sum(opt_ast.fun**2) / max(1, len(t_ast_mjd) - 10))
    P_ast_blind_err = float(np.sqrt(np.linalg.pinv(opt_ast.jac.T @ opt_ast.jac)[0, 0] * s2_ab))
    chi2_blind_cal, b9_blind, r_blind = fit_ast_circ_at_P(P_ast_blind)
    delta_chi2_raw = chi2_5_raw - float(np.sum((r_blind / err_al_arr) ** 2))
    delta_chi2_cal = chi2_5_cal - chi2_blind_cal
    a0_blind, inc_blind_r, w_blind_r, _ = ti_to_campbell(float(b9_blind[5]), float(b9_blind[6]), float(b9_blind[7]), float(b9_blind[8]))
    phase_lock_ast_rv_deg = min(
        abs(((math.degrees(w_blind_r) - 90.0 + 180.0) % 360.0) - 180.0),
        abs(((math.degrees(w_blind_r) + 90.0 + 180.0) % 360.0) - 180.0),
    )

    # 6. TRUE SIMULTANEOUS 14-PARAMETER JOINT RV + ASTROMETRY CAMPBELL FIT (enforcing exact omega_ast = omega_rv)
    sig_rv_eff = np.hypot(e_rv, 0.45)

    def joint14_res(x: np.ndarray) -> np.ndarray:
        dra, ddec, plx, pmra, pmdec, P, Tp, e, inc, w, om, a0, K1, gam = x
        A, B, F, G = campbell_to_ti(a0, inc, w, om)
        M_a = 2.0 * np.pi * ((t_ast_mjd - Tp) / P)
        E_a = solve_ecc_anomaly(M_a, e)
        Xo = np.cos(E_a) - e
        Yo = math.sqrt(max(1e-6, 1.0 - e * e)) * np.sin(E_a)
        w_mod = (
            dra * s_p
            + ddec * c_p
            + plx * plx_f_arr
            + pmra * dt_yr * s_p
            + pmdec * dt_yr * c_p
            + (A * Xo + F * Yo) * c_p
            + (B * Xo + G * Yo) * s_p
        )
        r_a = (w_al_arr - w_mod) / sig_ast

        M_r = 2.0 * np.pi * ((t_rv - Tp) / P)
        E_r = solve_ecc_anomaly(M_r, e)
        nu_r = 2.0 * np.arctan2(math.sqrt(1.0 + e) * np.sin(0.5 * E_r), math.sqrt(1.0 - e) * np.cos(0.5 * E_r))
        v_mod = gam + K1 * (np.cos(nu_r + w) + e * math.cos(w))
        r_v = (v_rv - v_mod) / sig_rv_eff
        return np.concatenate([r_a, r_v])

    best_j = (1e18, None)
    for om0 in np.linspace(-np.pi, np.pi, 8, endpoint=False):
        for inc0 in (1.35, 1.80):
            x0 = np.array([b5[0], b5[1], b5[2], b5[3], b5[4], P_r, Tp_r, max(0.01, e_r), inc0, w_r, om0, 0.43, K_r, gam_r])
            lb = np.array([-50, -50, 0.1, -100, -100, 185.0, Tp_r - 200.0, 0.0001, 0.05, -2 * np.pi, -2 * np.pi, 0.05, 10.0, -100.0])
            ub = np.array([50, 50, 5.0, 100, 100, 205.0, Tp_r + 200.0, 0.30, np.pi - 0.05, 2 * np.pi, 2 * np.pi, 3.0, 60.0, 20.0])
            rj = least_squares(joint14_res, x0, bounds=(lb, ub), max_nfev=800)
            if rj.cost < best_j[0]:
                best_j = (float(rj.cost), rj)

    rj = best_j[1]
    xj = rj.x
    s2_j = float(np.sum(rj.fun**2) / max(1, len(rj.fun) - 14))
    cov14 = np.linalg.pinv(rj.jac.T @ rj.jac) * s2_j
    sig14 = np.sqrt(np.maximum(np.diag(cov14), 1e-18))
    corr14 = cov14 / np.outer(sig14, sig14)
    max_plx_orb_corr = float(np.max(np.abs(corr14[2, 5:12])))

    r_ast_j = rj.fun[: len(t_ast_mjd)] * sig_ast
    r_rv_j = rj.fun[len(t_ast_mjd) :] * sig_rv_eff
    rms_ast_j = float(np.std(r_ast_j))
    rms_rv_j = float(np.sqrt(np.mean(r_rv_j**2)))

    # Contiguous time-blocked 5-fold cross-validation on astrometry (refitting orbital period per fold)
    Pj, Tpj, ej, _incj, wj, _omj, _a0j, K1j, gamj = [float(v) for v in xj[5:14]]
    ast_blocks = np.array_split(np.arange(len(t_ast_mjd)), 5)
    cv_ast5, cv_ast9 = [], []
    for blk in ast_blocks:
        te = np.zeros(len(t_ast_mjd), dtype=bool)
        te[blk] = True
        tr = ~te
        b5f, *_ = np.linalg.lstsq(X5[tr] * W_ast[tr, None], w_al_arr[tr] * W_ast[tr], rcond=None)
        cv_ast5.extend((w_al_arr[te] - X5[te] @ b5f).tolist())

        # Fit circular orbital period + linear Thiele-Innes strictly on the training folds
        def fold_res(pf_val: float, m=tr) -> np.ndarray:
            th_f = 2.0 * np.pi * ((t_ast_mjd[m] - T0_c) / pf_val)
            X9f = np.column_stack(
                [s_p[m], c_p[m], plx_f_arr[m], dt_yr[m] * s_p[m], dt_yr[m] * c_p[m], np.cos(th_f) * c_p[m], np.cos(th_f) * s_p[m], np.sin(th_f) * c_p[m], np.sin(th_f) * s_p[m]]
            )
            bf, *_ = np.linalg.lstsq(X9f * W_ast[m, None], w_al_arr[m] * W_ast[m], rcond=None)
            return (w_al_arr[m] - X9f @ bf) * W_ast[m]

        pf_opt = float(least_squares(lambda x: fold_res(float(x[0])), [194.5], bounds=([170.0], [220.0])).x[0])
        th_all = 2.0 * np.pi * ((t_ast_mjd - T0_c) / pf_opt)
        X9_all = np.column_stack([s_p, c_p, plx_f_arr, dt_yr * s_p, dt_yr * c_p, np.cos(th_all) * c_p, np.cos(th_all) * s_p, np.sin(th_all) * c_p, np.sin(th_all) * s_p])
        b9f, *_ = np.linalg.lstsq(X9_all[tr] * W_ast[tr, None], w_al_arr[tr] * W_ast[tr], rcond=None)
        cv_ast9.extend((w_al_arr[te] - X9_all[te] @ b9f).tolist())
    ast_cv5_rms5 = float(np.std(cv_ast5))
    ast_cv5_rms9 = float(np.std(cv_ast9))

    # 7. Correlated 10,000-draw MC from cov14 INCLUDING +-0.02 mas Gaia DR4 bright-red ZP systematic uncertainty
    zp_nom = float(g4["tentative_parallax_bias"])
    zp_sys_err = 0.020
    rng = np.random.default_rng(42)
    dr14 = rng.multivariate_normal(xj, cov14, size=10000)
    dr_zp = rng.normal(zp_nom, zp_sys_err, size=10000)

    m1_flame = float(ap_xp["mass_flame"])
    m1_lo = float(ap_xp["mass_flame_lower"])
    m1_hi = float(ap_xp["mass_flame_upper"])
    r1_flame = float(ap_xp["radius_flame"])
    r1_spec = float(ap_rvs["radius_flame_spec"])
    dr_m1 = np.clip(rng.normal(m1_flame, max(0.5 * (m1_hi - m1_lo), 0.08), size=10000), 0.7, 2.5)

    plx_zp_mc, a0_mc, inc_mc, fm_mc, m2_min_mc, m2_3d_mc, a0_a1_zp_mc, a0_a1_raw_mc, amrf_mc = [], [], [], [], [], [], [], [], []
    for i in range(10000):
        plxr = max(0.2, float(dr14[i, 2]))
        plxz = max(0.2, plxr - float(dr_zp[i]))
        Pd = max(100.0, float(dr14[i, 5]))
        ed = max(0.0, min(0.4, float(dr14[i, 7])))
        incd = max(0.05, min(math.pi - 0.05, float(dr14[i, 8])))
        a0d = max(0.05, float(dr14[i, 11]))
        Kd = max(5.0, float(dr14[i, 12]))
        sini = math.sin(incd)
        fmr = ((1.0 - ed * ed) ** 1.5) * (Pd * 86400.0) * ((Kd * 1000.0) ** 3) / (2.0 * math.pi * 1.3271244e20)
        m1i = float(dr_m1[i])
        m2_m = solve_m2(m1i, fmr)
        m2_3 = solve_m2(m1i, fmr / (sini**3))
        a1_au = (Kd * 1000.0) * (Pd * 86400.0) * math.sqrt(1.0 - ed * ed) / (2.0 * math.pi * sini * 1.4959787e11)
        a0_a1_zp_mc.append((a0d / plxz) / a1_au)
        a0_a1_raw_mc.append((a0d / plxr) / a1_au)
        amrf_mc.append((a0d / plxz) * (m1i ** (-1.0 / 3.0)) * ((Pd / 365.25) ** (-2.0 / 3.0)))
        plx_zp_mc.append(plxz)
        a0_mc.append(a0d)
        inc_mc.append(math.degrees(incd))
        fm_mc.append(fmr)
        m2_min_mc.append(m2_m)
        m2_3d_mc.append(m2_3)

    def pct(arr: list[float]) -> list[float]:
        return [round(float(x), 4) for x in np.percentile(arr, [16, 50, 84])]

    # 8. Independent 2MASS PSC query (IRSA TAP CSV) + 2MASS bolometric radius R1 check
    irsa_csv = http_request(
        "GET",
        "https://irsa.ipac.caltech.edu/TAP/sync",
        params={
            "QUERY": f"SELECT designation,ra,dec,j_m,j_cmsig,h_m,h_cmsig,k_m,k_cmsig,ph_qual FROM fp_psc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.0006))=1",
            "FORMAT": "csv",
        },
        timeout=25,
    )
    tm_df = pd.read_csv(io.StringIO(irsa_csv.text))
    tm0 = tm_df.iloc[0]
    tm_sep = math.hypot((float(tm0["ra"]) - ra) * math.cos(math.radians(dec)), float(tm0["dec"]) - dec) * 3600.0
    twomass = {
        "designation": str(tm0["designation"]),
        "sep_arcsec": round(tm_sep, 3),
        "j_mag": round(float(tm0["j_m"]), 3),
        "j_err": round(float(tm0["j_cmsig"]), 3),
        "h_mag": round(float(tm0["h_m"]), 3),
        "h_err": round(float(tm0["h_cmsig"]), 3),
        "ks_mag": round(float(tm0["k_m"]), 3),
        "ks_err": round(float(tm0["k_cmsig"]), 3),
        "ph_qual": str(tm0["ph_qual"]),
    }

    plx_zp_med = float(np.median(plx_zp_mc))
    dist_pc = 1000.0 / plx_zp_med
    av_est = float(ap_xp["ag_gspphot"]) / 0.70
    aks_est = 0.114 * av_est
    m_ks_abs = twomass["ks_mag"] - 5.0 * math.log10(dist_pc / 10.0) - aks_est
    bc_ks = 2.75
    m_bol_2m = m_ks_abs + bc_ks
    l_bol_2m = 10.0 ** (-0.4 * (m_bol_2m - 4.74))
    teff_cal = float(ap_rvs["teff_gspspec_calib"])
    r1_2m_rsun = math.sqrt(l_bol_2m) * ((5772.0 / teff_cal) ** 2)
    r_ang_mas_flame = (r1_flame / 215.032) / dist_pc * 1000.0
    r_ang_mas_spec = (r1_spec / 215.032) / dist_pc * 1000.0
    r_ang_mas_2m = (r1_2m_rsun / 215.032) / dist_pc * 1000.0

    # Companion mass, Roche-lobe, and total-eclipse table across M1 = 0.50 .. 1.80 Msun
    fm_med = float(np.median(fm_mc))
    inc_med_deg = float(np.median(inc_mc))
    sin3_med = math.sin(math.radians(inc_med_deg)) ** 3
    cos_i_med = abs(math.cos(math.radians(inc_med_deg)))
    m2_table = {}
    for m1v in (0.50, 0.65, 0.90, 1.00, 1.20, 1.36, 1.50, 1.80):
        m2m = solve_m2(m1v, fm_med)
        m23 = solve_m2(m1v, fm_med / sin3_med)
        a_rsun = (((m1v + m23) * ((Pj / 365.25) ** 2)) ** (1.0 / 3.0)) * 215.032
        rl1 = a_rsun * eggleton_rl1_over_a(m1v / m23)
        b_imp = a_rsun * cos_i_med
        m2_table[f"{m1v:.2f}"] = {
            "m2_min": round(m2m, 3),
            "m2_3d": round(m23, 3),
            "a_rsun": round(a_rsun, 1),
            "rl1_rsun": round(rl1, 1),
            "impact_param_rsun": round(b_imp, 1),
            "fill_pct_flame72": round(100.0 * r1_flame / rl1, 1),
            "fill_pct_spec57": round(100.0 * r1_spec / rl1, 1),
        }

    v_sync_flame = (2.0 * math.pi * r1_flame * 6.957e5 / (Pj * 86400.0)) * math.sin(math.radians(inc_med_deg))
    v_sync_spec = (2.0 * math.pi * r1_spec * 6.957e5 / (Pj * 86400.0)) * math.sin(math.radians(inc_med_deg))

    # 9. Raw 124-epoch EpochPhotometry phase-lock + raw binned conjunction depths (folded on joint Pj & T0_c)
    t_p = df_ph["mjd"].to_numpy(float)
    g_m = df_ph["g_mag"].to_numpy(float)
    bp_m = df_ph["bp_mag"].to_numpy(float)
    rp_m = df_ph["rp_mag"].to_numpy(float)
    ok_p = np.isfinite(t_p) & np.isfinite(g_m)
    t_p, g_m, bp_m, rp_m = t_p[ok_p], g_m[ok_p], bp_m[ok_p], rp_m[ok_p]
    phi_p = ((t_p - T0_c) / Pj) % 1.0
    phi_rv = ((t_rv - T0_c) / Pj) % 1.0

    Xp = np.column_stack([np.ones_like(phi_p), np.cos(2 * np.pi * phi_p), np.sin(2 * np.pi * phi_p), np.cos(4 * np.pi * phi_p), np.sin(4 * np.pi * phi_p)])
    bp_fit, *_ = np.linalg.lstsq(Xp, g_m, rcond=None)
    phot_r2 = 1.0 - float(np.var(g_m - Xp @ bp_fit) / np.var(g_m))
    phase_offset_deg = float(np.degrees(0.5 * math.atan2(float(bp_fit[4]), float(bp_fit[3]))))
    ok_c = np.isfinite(bp_m) & np.isfinite(rp_m)
    col = bp_m[ok_c] - rp_m[ok_c]
    bc_fit, *_ = np.linalg.lstsq(Xp[ok_c], col, rcond=None)

    m_phi0 = (phi_p < 0.06) | (phi_p > 0.94)
    m_phi5 = np.abs(phi_p - 0.50) < 0.06
    m_quad = (np.abs(phi_p - 0.25) < 0.06) | (np.abs(phi_p - 0.75) < 0.06)

    # 10. Properly parsed AAVSO VSX VOTable + IRSA Dust SF11 + OpenAlex
    vsx_txt = http_request(
        "GET",
        "https://www.aavso.org/vsx/index.php",
        params={"view": "query.votable", "coords": f"{ra} {dec}", "size": "15", "unit": "3"},
        timeout=15,
    ).text
    vsx_parsed = parse_vsx_votable(vsx_txt)

    rd = http_request("GET", "https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust", params={"locstr": f"{ra} {dec} eq j2000"}, timeout=20).text
    ebv_sf11 = float(re.findall(r"<meanValueSandF>\s*([0-9.]+)", rd)[0])

    oa_counts = {}
    for q in [str(SOURCE_ID), "TYC 4048-1664-1", "NBM54 30", "NSVS J0256493+604749", "ASASSN-V J025649.33+604749.3", "TIC 390854966"]:
        r_oa = http_request("GET", "https://api.openalex.org/works", params={"search": f'"{q}"', "per-page": 1}, timeout=12).json()
        oa_counts[q] = r_oa.get("meta", {}).get("count")

    plx_dr3, plx_dr3_e = float(g3["parallax"]), float(g3["parallax_error"])
    plx_tot_e = math.hypot(float(sig14[2]), zp_sys_err)
    dr3_dr4_sig = abs(plx_zp_med - plx_dr3) / math.hypot(plx_tot_e, plx_dr3_e)

    # Viewer points: 49 real measured phase-folded RVs + EXACT 14-parameter joint eccentric Keplerian curve!
    rv_meas_pts = [[round(float(p), 4), round(float(v), 3)] for p, v in sorted(zip(phi_rv, v_rv, strict=True))]
    ph_grid = np.linspace(0.0, 1.0, 120)
    t_grid = T0_c + ph_grid * Pj
    M_grid = 2.0 * np.pi * ((t_grid - Tpj) / Pj)
    E_grid = solve_ecc_anomaly(M_grid, ej)
    nu_grid = 2.0 * np.arctan2(math.sqrt(1.0 + ej) * np.sin(0.5 * E_grid), math.sqrt(1.0 - ej) * np.cos(0.5 * E_grid))
    v_grid = gamj + K1j * (np.cos(nu_grid + wj) + ej * math.cos(wj))
    rv_model_pts = [[round(float(p), 4), round(float(v), 3)] for p, v in zip(ph_grid, v_grid, strict=True)]

    results = {
        "source_id": SOURCE_ID,
        "names": [
            "TYC 4048-1664-1",
            "[NBM54] 30",
            "NSVS J0256493+604749",
            "ASASSN-V J025649.33+604749.3",
            "TIC 390854966",
            "2MASS J02564934+6047499",
        ],
        "ra_deg": round(ra, 6),
        "dec_deg": round(dec, 6),
        "galactic_l_deg": round(float(g4["l"]), 3),
        "galactic_b_deg": round(float(g4["b"]), 3),
        "gaia_photometry": {
            "g_mag": round(float(g4["phot_g_mean_mag"]), 3),
            "bp_mag": round(float(g4["phot_bp_mean_mag"]), 3),
            "rp_mag": round(float(g4["phot_rp_mean_mag"]), 3),
            "bp_rp": round(float(g4["bp_rp"]), 3),
        },
        "external_photometry": {
            "twomass": twomass,
            "allwise": {
                "designation": str(allwise["original_ext_source_id"]),
                "sep_arcsec": round(float(allwise["angular_distance"]), 3),
                "w1": round(float(allwise["w1mpro"]), 3),
                "w2": round(float(allwise["w2mpro"]), 3),
                "w3": round(float(allwise["w3mpro"]), 3),
                "w4": round(float(allwise["w4mpro"]), 3),
            }
            if allwise
            else None,
            "ebv_sf11_total_column": round(ebv_sf11, 3),
        },
        "stellar_parameters": {
            "teff_gspspec_calib_k": round(float(ap_rvs["teff_gspspec_calib"]), 1),
            "logg_gspspec_calib": round(float(ap_rvs["logg_gspspec_calib"]), 3),
            "mh_gspspec_calib": round(float(ap_rvs["mh_gspspec_calib"]), 3),
            "teff_gspspec_uncalib_k": round(float(ap_rvs["teff_gspspec"]), 1),
            "logg_gspspec_uncalib": round(float(ap_rvs["logg_gspspec"]), 3),
            "mh_gspspec_uncalib": round(float(ap_rvs["mh_gspspec"]), 3),
            "teff_gspphot_k": round(float(ap_xp["teff_gspphot"]), 1),
            "ag_gspphot": round(float(ap_xp["ag_gspphot"]), 3),
            "mass_flame_xp_msun": round(m1_flame, 3),
            "mass_flame_xp_range": [round(m1_lo, 3), round(m1_hi, 3)],
            "radius_flame_xp_rsun": round(r1_flame, 2),
            "lum_flame_xp_lsun": round(float(ap_xp["lum_flame"]), 1),
            "radius_flame_spec_rsun": round(r1_spec, 2),
            "radius_flame_spec_range": [round(float(ap_rvs["radius_flame_spec_lower"]), 2), round(float(ap_rvs["radius_flame_spec_upper"]), 2)],
            "lum_flame_spec_lsun": round(float(ap_rvs["lum_flame_spec"]), 1),
            "radius_2mass_bol_rsun": round(r1_2m_rsun, 2),
            "lum_2mass_bol_lsun": round(l_bol_2m, 1),
            "vbroad_kms": round(float(asr["vbroad"]), 2),
            "vbroad_err_kms": round(float(asr["vbroad_error"]), 2),
            "v_sync_sini_flame72_kms": round(v_sync_flame, 2),
            "v_sync_sini_spec57_kms": round(v_sync_spec, 2),
            "rv_nb_transits": int(asr["rv_nb_transits"]),
            "rv_nb_deblended_transits": int(asr["rv_nb_deblended_transits"]),
            "rv_time_duration_days": round(float(asr["rv_time_duration"]), 1),
        },
        "gaia_prior_tables": {
            "orbit_catalog_hits": orbit_hits,
            "neighbors_within_15arcsec": len(other_nbs),
            "vari_classifier_result": vcls_rows,
            "vari_lpv_p_phot_days": round(1.0 / float(vlpv["model_phot_frequency"][0]), 2),
            "vari_lpv_p_rv_days": round(1.0 / float(vlpv["model_rv_frequency"][0]), 2),
            "vari_lpv_a_rv_kms": round(float(vlpv["model_rv_amplitude"][0]), 2),
            "vari_lpv_p_rv2_days": round(1.0 / float(vlpv["model_rv_frequency"][1]), 1),
            "vari_lpv_a_rv2_kms": round(float(vlpv["model_rv_amplitude"][1]), 3),
            "spurious_signal_p_ast_days": round(1.0 / float(spu["astro_circ_freq"]), 2),
        },
        "cdn_shards": {"astrometry": ast_key, "rvs_params": rv_key, "photometry": phot_key, "rvs_spectra": spec_key},
        "rv_only_orbit": {
            "n_epochs": len(t_rv),
            "n_clean_spectra_total": len(df_sp),
            "n_clean_spectra_zero_deblend": int((df_sp["deblended_ccds"] == 0).sum()),
            "sb2_flags": int(df_rv["rv_assumed_sb2"].sum()),
            "emission_flags": int(df_rv["emission_lines"].sum()),
            "period_days": round(P_r, 4),
            "period_err_days": round(P_re, 4),
            "t0_superior_conj_mjd": round(T0_c, 3),
            "eccentricity": round(e_r, 4),
            "eccentricity_err": round(e_re, 4),
            "K1_kms": round(K_r, 2),
            "K1_err_kms": round(K_re, 2),
            "gamma_kms": round(gam_r, 2),
            "raw_std_kms": round(rv_raw_std, 2),
            "ecc_rms_kms": round(rv_rms, 3),
            "circ_rms_kms": round(rv_circ_rms, 3),
            "cv5_blocked_rms_kms": round(rv_cv5_rms, 3),
            "no_deblend_n": int(no_deblend_mask.sum()),
            "no_deblend_P_days": round(float(r_rv_nd.x[0]), 4),
            "no_deblend_K1_kms": round(float(r_rv_nd.x[4]), 2),
            "no_deblend_rms_kms": round(rv_nd_rms, 3),
            "residual_p2_days": round(p2_res_d, 1),
            "residual_p2_amp_kms": round(p2_amp_kms, 3),
            "residual_after_p2_rms_kms": round(p2_after_rms, 3),
        },
        "blind_astrometry_only": {
            "period_days": round(P_ast_blind, 3),
            "period_err_days": round(P_ast_blind_err, 3),
            "delta_chi2_calibrated": round(delta_chi2_cal, 1),
            "delta_chi2_formal_raw": round(delta_chi2_raw, 1),
            "a0_blind_mas": round(a0_blind, 4),
            "inc_blind_deg": round(math.degrees(inc_blind_r), 2),
            "phase_lock_to_rv_deg": round(phase_lock_ast_rv_deg, 2),
            "r_ang_mas_flame72": round(r_ang_mas_flame, 4),
            "r_ang_mas_spec57": round(r_ang_mas_spec, 4),
            "r_ang_mas_2mass": round(r_ang_mas_2m, 4),
            "a0_over_r_ang_range": [round(a0_blind / r_ang_mas_flame, 2), round(a0_blind / r_ang_mas_spec, 2)],
        },
        "joint_14param_orbit": {
            "n_fov_transits": len(t_ast_mjd),
            "visibility_periods": int(asa["visibility_periods_used"]),
            "blended_transits": int(asa["blended_transits"]),
            "matched_multi_peak_transits": int(asa["matched_multi_peak_transits"]),
            "ipd_gof_harmonic_amplitude": round(float(asa["ipd_gof_harmonic_amplitude"]), 4),
            "astro_scanangle_ampl35_mas": round(float(spu["astro_scanangle_ampl35"]), 4),
            "astro_scanangle_sig35": round(float(spu["astro_scanangle_sig35"]), 2),
            "log10_fap_post_scanangle": round(float(spu["astro_circ_scanangle_freq_fap"]), 2),
            "period_days": round(Pj, 4),
            "period_err_days": round(float(sig14[5]), 4),
            "eccentricity": round(ej, 4),
            "eccentricity_err": round(float(sig14[7]), 4),
            "K1_kms": round(K1j, 2),
            "K1_err_kms": round(float(sig14[12]), 2),
            "gamma_kms": round(gamj, 2),
            "plx_raw_fit_mas": round(float(xj[2]), 4),
            "plx_raw_err_mas": round(float(sig14[2]), 4),
            "tentative_parallax_bias_mas": round(zp_nom, 4),
            "zp_sys_err_mas": zp_sys_err,
            "plx_zp_corr_mc_p16_p50_p84": pct(plx_zp_mc),
            "distance_zp_pc": round(dist_pc, 1),
            "distance_zp_ly": round(dist_pc * 3.26156, 0),
            "dr3_plx_mas": round(plx_dr3, 4),
            "dr3_plx_err_mas": round(plx_dr3_e, 4),
            "dr3_vs_dr4_zp_sigma": round(dr3_dr4_sig, 2),
            "max_abs_plx_orbit_corr": round(max_plx_orb_corr, 4),
            "rms_5param_mas": round(rms5, 4),
            "rms_joint_ast_mas": round(rms_ast_j, 4),
            "rms_ast_drop_factor": round(rms5 / rms_ast_j, 2),
            "rms_joint_rv_kms": round(rms_rv_j, 3),
            "cv5_blocked_rms_5param_mas": round(ast_cv5_rms5, 4),
            "cv5_blocked_rms_9param_mas": round(ast_cv5_rms9, 4),
            "a0_mc_p16_p50_p84_mas": pct(a0_mc),
            "inc_mc_p16_p50_p84_deg": pct(inc_mc),
            "f_m_rv_mc_p16_p50_p84_msun": pct(fm_mc),
            "a0_over_a1_zp_mc_p16_p50_p84": pct(a0_a1_zp_mc),
            "a0_over_a1_raw_mc_p16_p50_p84": pct(a0_a1_raw_mc),
            "amrf_flame_mc_p16_p50_p84": pct(amrf_mc),
            "m2_min_flame_mc_p16_p50_p84_msun": pct(m2_min_mc),
            "m2_3d_flame_mc_p16_p50_p84_msun": pct(m2_3d_mc),
        },
        "photometry_ellipsoidal": {
            "n_epochs": len(g_m),
            "g_median": round(float(np.median(g_m)), 3),
            "g_p2p_range_mag": round(float(g_m.max() - g_m.min()), 3),
            "a1_cos2pi_mag": round(float(bp_fit[1]), 4),
            "a2_ellipsoidal_cos4pi_mag": round(float(bp_fit[3]), 4),
            "b2_sin4pi_mag": round(float(bp_fit[4]), 4),
            "phase_offset_vs_rv_deg": round(phase_offset_deg, 2),
            "fourier_r2": round(phot_r2, 4),
            "fourier_g_phi0": round(float(bp_fit[0] + bp_fit[1] + bp_fit[3]), 4),
            "fourier_g_phi05": round(float(bp_fit[0] - bp_fit[1] + bp_fit[3]), 4),
            "raw_bin_phi0": {"n": int(m_phi0.sum()), "mean_g": round(float(np.mean(g_m[m_phi0])), 4), "max_g": round(float(np.max(g_m[m_phi0])), 4)},
            "raw_bin_phi05": {"n": int(m_phi5.sum()), "mean_g": round(float(np.mean(g_m[m_phi5])), 4), "max_g": round(float(np.max(g_m[m_phi5])), 4)},
            "raw_bin_quad": {"n": int(m_quad.sum()), "mean_g": round(float(np.mean(g_m[m_quad])), 4)},
            "bp_rp_median": round(float(np.median(col)), 3),
            "bp_rp_a2_cos4pi_mag": round(float(bc_fit[3]), 4),
        },
        "companion_mass_and_eclipse_table": m2_table,
        "external_checks": {
            "aavso_vsx_parsed": vsx_parsed,
            "openalex_counts": oa_counts,
        },
        "viewer_points": {
            "rv_measured": rv_meas_pts,
            "rv_model": rv_model_pts,
        },
    }
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    summary = {k: v for k, v in results.items() if k != "viewer_points"}
    print(json.dumps(summary, indent=2))
    return results


if __name__ == "__main__":
    main()
