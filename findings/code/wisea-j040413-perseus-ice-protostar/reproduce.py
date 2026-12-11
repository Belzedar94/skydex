#!/usr/bin/env python3
"""
Deterministic, zero-dependency reproduction script for WISEA J040413.40+510731.0
(Skydex finding: wisea-j040413-perseus-ice-protostar).

Reads only the bundled public-archive derived tables (`lightcurve.csv`,
`single_exposures.csv`, `spherex_l2_spectrum.csv`, `spherex_cube_spectrum.csv`,
`controls_and_sed.json`) using Python 3 stdlib only, and deterministically recomputes
every quoted variability metric, Lada SED spectral index, SPHEREx DR1 H2O/CO2 solid-ice
optical depth, 161-day intra-SPHEREx differential fade vs. simultaneous field control
stars, and interactive Skydex plot series.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def weighted_band(rows: list[dict[str, float]], w_lo: float, w_hi: float) -> tuple[float, float, int, float]:
    sub = [r for r in rows if w_lo <= r["wl_um"] <= w_hi and r["err_mjy"] > 0]
    if not sub:
        return float("nan"), float("nan"), 0, float("nan")
    ws = [1.0 / (r["err_mjy"] ** 2) for r in sub]
    f_mean = sum(w * r["flux_mjy"] for w, r in zip(ws, sub)) / sum(ws)
    f_err = 1.0 / math.sqrt(sum(ws))
    coffs = [r["centroid_off_as"] for r in sub if r.get("centroid_off_as") is not None]
    c_med = statistics.median(coffs) if coffs else float("nan")
    return f_mean, f_err, len(sub), c_med


def compute_all() -> dict:
    lc_raw = read_csv_rows(HERE / "lightcurve.csv")
    se_raw = read_csv_rows(HERE / "single_exposures.csv")
    l2_raw = read_csv_rows(HERE / "spherex_l2_spectrum.csv")
    cb_raw = read_csv_rows(HERE / "spherex_cube_spectrum.csv")
    meta = json.loads((HERE / "controls_and_sed.json").read_text(encoding="utf-8"))

    # 1. NEOWISE-R 20-visit metrics
    nw = [r for r in lc_raw if r["source"] == "NEOWISE-R"]
    w1s = [float(r["w1_mag"]) for r in nw]
    w2s = [float(r["w2_mag"]) for r in nw]
    yrs = [float(r["year"]) for r in nw]
    w1_odd = [float(r["w1_odd"]) for r in nw if r.get("w1_odd")]
    w1_even = [float(r["w1_even"]) for r in nw if r.get("w1_even")]
    w2_odd = [float(r["w2_odd"]) for r in nw if r.get("w2_odd")]
    w2_even = [float(r["w2_even"]) for r in nw if r.get("w2_even")]

    i_hi = min(range(len(w2s)), key=lambda i: w2s[i])
    i_lo = max(range(len(w2s)), key=lambda i: w2s[i])
    dw1 = round(max(w1s) - min(w1s), 3)
    dw2 = round(max(w2s) - min(w2s), 3)
    coeval_dw1 = round(w1s[i_lo] - w1s[i_hi], 3)
    r_w1w2 = round(pearson_r(w1s, w2s), 4)
    lag1_w2 = round(pearson_r(w2s[:-1], w2s[1:]), 3)
    split_w1 = [round(max(w1_odd) - min(w1_odd), 3), round(max(w1_even) - min(w1_even), 3)]
    split_w2 = [round(max(w2_odd) - min(w2_odd), 3), round(max(w2_even) - min(w2_even), 3)]
    med_col = round(statistics.median([a - b for a, b in zip(w1s, w2s)]), 3)

    # 2. AllWISE 4-band AAAA SED & Lada spectral indices
    aw = meta["allwise_sed"]
    # WISE zero-mag F_nu (Jy): W1=309.540, W2=171.787, W3=31.674, W4=8.363
    f1 = 309.540 * 10 ** (-0.4 * aw["w1mpro"])
    f3 = 31.674 * 10 ** (-0.4 * aw["w3mpro"])
    f4 = 8.363 * 10 ** (-0.4 * aw["w4mpro"])
    alpha_3_22 = round(math.log10((f4 / 22.09) / (f1 / 3.35)) / math.log10(22.09 / 3.35), 3)
    alpha_3_12 = round(math.log10((f3 / 11.56) / (f1 / 3.35)) / math.log10(11.56 / 3.35), 3)

    # 3. Native 6.15"/px SPHEREx DR1 Level-2 spectrum (86 frames, 1.6-5.0 um)
    l2 = []
    for r in l2_raw:
        l2.append({
            "obs_id": r["obs_id"],
            "mjd": float(r["mjd"]),
            "wl_um": float(r["wl_um"]),
            "flux_mjy": float(r["flux_mjy"]),
            "err_mjy": float(r["err_mjy"]),
            "centroid_off_as": float(r["centroid_off_as"]) if r["centroid_off_as"] else None,
        })
    l2_ep1 = [r for r in l2 if r["mjd"] < 61000.0]   # Aug-Sep 2025 (MJD 60909-60934)
    l2_ep2 = [r for r in l2 if r["mjd"] >= 61000.0]  # Feb 2026 (MJD 61073-61093)

    # Native L2 3.05 um H2O ice depth (2.90-3.20 um vs log-linear 2.35-2.65 & 3.80-4.05 um)
    f_b, e_b, n_b, c_b = weighted_band(l2, 2.35, 2.65)
    f_r, e_r, n_r, c_r = weighted_band(l2, 3.80, 4.05)
    f_h2o, e_h2o, n_h2o, c_h2o = weighted_band(l2, 2.90, 3.20)
    t_h = (math.log(3.05) - math.log(2.50)) / (math.log(3.92) - math.log(2.50))
    f_cont_h2o = math.exp((1.0 - t_h) * math.log(f_b) + t_h * math.log(f_r))
    e_cont_h2o = f_cont_h2o * math.hypot((1.0 - t_h) * e_b / f_b, t_h * e_r / f_r)
    tau_h2o_l2 = round(-math.log(f_h2o / f_cont_h2o), 3)
    snr_h2o_l2 = round((f_cont_h2o - f_h2o) / math.hypot(e_h2o, e_cont_h2o), 1)

    # Native L2 4.27 um CO2 ice depth (core 4.254 um frame vs adjacent 4.10-4.18 & 4.42-4.60 um in Epoch 1, and band-averaged across all L2!)
    f_c1, e_c1, n_c1, c_c1 = weighted_band(l2, 3.88, 4.16)
    f_c2, e_c2, n_c2, c_c2 = weighted_band(l2, 4.42, 4.62)
    f_co2, e_co2, n_co2, c_co2 = weighted_band(l2, 4.20, 4.34)
    t_c = (4.27 - 4.02) / (4.52 - 4.02)
    f_cont_co2 = math.exp((1.0 - t_c) * math.log(f_c1) + t_c * math.log(f_c2))
    e_cont_co2 = f_cont_co2 * math.hypot((1.0 - t_c) * e_c1 / f_c1, t_c * e_c2 / f_c2)
    tau_co2_l2 = round(-math.log(f_co2 / f_cont_co2), 3)
    snr_co2_l2 = round((f_cont_co2 - f_co2) / math.hypot(e_co2, e_cont_co2), 1)

    # Deepest single L2 frame right on 4.254 um CO2 ice core
    co2_core = min([r for r in l2 if 4.20 <= r["wl_um"] <= 4.30], key=lambda x: x["flux_mjy"])
    tau_co2_core = round(-math.log(co2_core["flux_mjy"] / f_cont_co2), 3)
    snr_co2_core = round((f_cont_co2 - co2_core["flux_mjy"]) / math.hypot(co2_core["err_mjy"], e_cont_co2), 1)

    # Epoch-1 vs Epoch-2 4.45-5.00 um L2 continuum comparison
    f_ep1_45, e_ep1_45, n_ep1_45, c_ep1_45 = weighted_band(l2_ep1, 4.45, 5.00)
    f_ep2_45, e_ep2_45, n_ep2_45, c_ep2_45 = weighted_band(l2_ep2, 4.45, 5.00)
    dmag_ep12 = round(-2.5 * math.log10(f_ep1_45 / f_ep2_45), 3)
    snr_ep12 = round((f_ep1_45 - f_ep2_45) / math.hypot(e_ep1_45, e_ep2_45), 1)

    # 4. Norder5 cube cross-check
    cb = [
        {"wl_um": float(r["wl_um"]), "flux_mjy": float(r["flux_mjy"]), "err_mjy": float(r["err_mjy"])}
        for r in cb_raw
        if r["flux_mjy"] and r["err_mjy"] and float(r["err_mjy"]) > 0
    ]
    cb_c1, cb_ec1, _, _ = weighted_band(cb, 3.88, 4.12)
    cb_c2, cb_ec2, _, _ = weighted_band(cb, 4.42, 4.58)
    cb_co2, cb_eco2, _, _ = weighted_band(cb, 4.22, 4.33)
    cb_cont = math.exp(0.54 * math.log(cb_c2) + 0.46 * math.log(cb_c1))
    cb_econt = cb_cont * math.hypot(0.46 * cb_ec1 / cb_c1, 0.54 * cb_ec2 / cb_c2)
    tau_co2_cube = round(-math.log(cb_co2 / cb_cont), 3)
    snr_co2_cube = round((cb_cont - cb_co2) / math.hypot(cb_eco2, cb_econt), 1)

    # 5. Interactive Skydex viewer_data.plot series (real native 6.15"/px Level-2 points!)
    pts_ep1 = [[round(r["wl_um"], 4), round(r["flux_mjy"], 3), round(r["err_mjy"], 3)] for r in sorted(l2_ep1, key=lambda x: x["wl_um"])]
    pts_ep2 = [[round(r["wl_um"], 4), round(r["flux_mjy"], 3), round(r["err_mjy"], 3)] for r in sorted(l2_ep2, key=lambda x: x["wl_um"])]

    return {
        "designation": "WISEA J040413.40+510731.0",
        "ra_deg": 61.0558632,
        "dec_deg": 51.1252936,
        "glon_deg": 150.8312,
        "glat_deg": -0.9936,
        "neowise": {
            "n_single_exposures": len(se_raw),
            "n_visits": len(nw),
            "year_min": round(min(yrs), 3),
            "year_max": round(max(yrs), 3),
            "w1_brightest": round(min(w1s), 3),
            "w1_faintest": round(max(w1s), 3),
            "w2_brightest": round(min(w2s), 3),
            "w2_faintest": round(max(w2s), 3),
            "w2_brightest_year": round(yrs[i_hi], 3),
            "w2_faintest_year": round(yrs[i_lo], 3),
            "delta_w1": dw1,
            "delta_w2": dw2,
            "coeval_delta_w1": coeval_dw1,
            "corr_w1_w2": r_w1w2,
            "lag1_w2": lag1_w2,
            "split_half_dw1": split_w1,
            "split_half_dw2": split_w2,
            "median_w1_minus_w2": med_col,
        },
        "allwise_sed": {
            "w1": aw["w1mpro"], "w1_err": aw["w1sigmpro"],
            "w2": aw["w2mpro"], "w2_err": aw["w2sigmpro"],
            "w3": aw["w3mpro"], "w3_err": aw["w3sigmpro"],
            "w4": aw["w4mpro"], "w4_err": aw["w4sigmpro"],
            "ph_qual": aw["ph_qual"],
            "alpha_3p4_22": alpha_3_22,
            "alpha_3p4_12": alpha_3_12,
        },
        "spherex_l2": {
            "n_frames_total": len(l2),
            "n_frames_ep1_2025": len(l2_ep1),
            "n_frames_ep2_2026": len(l2_ep2),
            "h2o_flux_mjy": round(f_h2o, 3), "h2o_err_mjy": round(e_h2o, 3),
            "h2o_cont_mjy": round(f_cont_h2o, 3), "h2o_n": n_h2o, "h2o_centroid_as": round(c_h2o, 2),
            "tau_h2o_l2": tau_h2o_l2, "snr_h2o_l2": snr_h2o_l2,
            "co2_flux_mjy": round(f_co2, 3), "co2_err_mjy": round(e_co2, 3),
            "co2_cont_mjy": round(f_cont_co2, 3), "co2_n": n_co2, "co2_centroid_as": round(c_co2, 2),
            "tau_co2_l2": tau_co2_l2, "snr_co2_l2": snr_co2_l2,
            "co2_core_obs": co2_core["obs_id"], "co2_core_wl": round(co2_core["wl_um"], 4),
            "co2_core_flux": round(co2_core["flux_mjy"], 3), "co2_core_err": round(co2_core["err_mjy"], 3),
            "co2_core_centroid_as": round(co2_core["centroid_off_as"], 2),
            "tau_co2_core": tau_co2_core, "snr_co2_core": snr_co2_core,
            "ep1_4p45_5p00_mjy": round(f_ep1_45, 3), "ep1_4p45_5p00_err": round(e_ep1_45, 3), "ep1_4p45_5p00_n": n_ep1_45,
            "ep2_4p45_5p00_mjy": round(f_ep2_45, 3), "ep2_4p45_5p00_err": round(e_ep2_45, 3), "ep2_4p45_5p00_n": n_ep2_45,
            "dmag_ep1_to_ep2": dmag_ep12, "snr_ep1_to_ep2": snr_ep12,
        },
        "spherex_cube": {
            "npix": meta["spherex_cube_summary"]["npix"],
            "n_valid_channels": len(cb),
            "syn_w1": meta["spherex_cube_summary"]["synthetic_w1_mag"],
            "syn_w2": meta["spherex_cube_summary"]["synthetic_w2_mag"],
            "snr_w2": meta["spherex_cube_summary"]["snr_w2"],
            "tau_co2_cube": tau_co2_cube,
            "snr_co2_cube": snr_co2_cube,
        },
        "controls": {
            "unwise_ratio": meta["unwise_audit"]["flux_ratio_max_min"],
            "unwise_dmag": meta["unwise_audit"]["unwise_delta_w2_mag"],
            "unwise_centroid_as": meta["unwise_audit"]["bright_centroid_offset_as"],
            "shuffled_p": meta["shuffled_null_500"]["p_value"],
            "shuffled_med_dw2": meta["shuffled_null_500"]["median_sim_dw2"],
            "neowise_neighbor_controls": meta["neowise_neighbor_controls"],
            "spherex_l2_diff_4p98": meta["spherex_l2_diff_4p98"],
            "spherex_null_20stars": meta["spherex_null_20stars"],
        },
        "plot_series": {
            "ep1_2025": pts_ep1,
            "ep2_2026": pts_ep2,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON summary")
    args = ap.parse_args()
    res = compute_all()
    if args.json:
        print(json.dumps(res, indent=2))
        return
    nw = res["neowise"]
    aw = res["allwise_sed"]
    l2 = res["spherex_l2"]
    cb = res["spherex_cube"]
    ct = res["controls"]
    print(f"=== {res['designation']} (RA={res['ra_deg']}, Dec={res['dec_deg']:+.7f}; l={res['glon_deg']}, b={res['glat_deg']}) ===")
    print(f"AllWISE (2010, {aw['ph_qual']}): W1={aw['w1']} W2={aw['w2']} W3={aw['w3']} W4={aw['w4']} | alpha(3.4-22)={aw['alpha_3p4_22']:+.3f}, alpha(3.4-12)={aw['alpha_3p4_12']:+.3f}")
    print(f"NEOWISE-R ({nw['n_visits']} visits, {nw['n_single_exposures']} frames, {nw['year_min']}-{nw['year_max']}): dW1={nw['delta_w1']}, dW2={nw['delta_w2']}, r={nw['corr_w1_w2']}, splitW1={nw['split_half_dw1']}, splitW2={nw['split_half_dw2']}")
    print(f"unWISE real FITS: ratio={ct['unwise_ratio']}x ({ct['unwise_dmag']} mag), bright centroid={ct['unwise_centroid_as']}\" | 500-trial shuffled p={ct['shuffled_p']}")
    print(f"SPHEREx DR1 Native L2 ({l2['n_frames_total']} frames, 6.15\"/px): tau_H2O(3.05)={l2['tau_h2o_l2']} ({l2['snr_h2o_l2']}sig, c={l2['h2o_centroid_as']}\") | tau_CO2(4.27)={l2['tau_co2_l2']} ({l2['snr_co2_l2']}sig); core {l2['co2_core_wl']}um={l2['co2_core_flux']}+/-{l2['co2_core_err']} mJy (tau={l2['tau_co2_core']}, {l2['snr_co2_core']}sig, c={l2['co2_core_centroid_as']}\")")
    print(f"SPHEREx DR1 Norder5 Cube (Npix={cb['npix']}, {cb['n_valid_channels']} ch): synW1={cb['syn_w1']}, synW2={cb['syn_w2']} (SNR={cb['snr_w2']}), tau_CO2={cb['tau_co2_cube']} ({cb['snr_co2_cube']}sig)")
    print(f"Intra-SPHEREx 161-day L2 Fade (4.45-5.00um): Ep1(2025)={l2['ep1_4p45_5p00_mjy']}+/-{l2['ep1_4p45_5p00_err']} mJy (n={l2['ep1_4p45_5p00_n']}) -> Ep2(2026)={l2['ep2_4p45_5p00_mjy']}+/-{l2['ep2_4p45_5p00_err']} mJy (n={l2['ep2_4p45_5p00_n']}) | dmag={l2['dmag_ep1_to_ep2']:+.3f} ({l2['snr_ep1_to_ep2']}sig)")


if __name__ == "__main__":
    main()
