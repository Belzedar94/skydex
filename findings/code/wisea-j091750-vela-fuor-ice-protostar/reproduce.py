#!/usr/bin/env python3
"""
Deterministic, zero-dependency reproduction script for WISEA J091750.25-482635.0
(CWISE J091750.25-482635.1; Skydex finding: wisea-j091750-vela-fuor-ice-protostar).

Reads only the bundled public-archive derived tables (`lightcurve.csv`,
`single_exposures.csv`, `spherex_l2_spectrum.csv`, `spherex_cube_spectrum.csv`,
`controls_and_sed.json`) using Python 3 stdlib only, and deterministically recomputes
every quoted FUor outburst step metric, AllWISE SED spectral slope, native 6.15"/px
SPHEREx DR1 Level-2 H2O/CO2 solid-ice optical depth, and interactive plot series.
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

    # 1. NEOWISE-R FUor step-outburst metrics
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
    r_w1w2 = round(pearson_r(w1s, w2s), 4)
    lag1_w2 = round(pearson_r(w2s[:-1], w2s[1:]), 3)
    split_w1 = [round(max(w1_odd) - min(w1_odd), 3), round(max(w1_even) - min(w1_even), 3)]
    split_w2 = [round(max(w2_odd) - min(w2_odd), 3), round(max(w2_even) - min(w2_even), 3)]

    # Quiescent plateau (2013.9-2016.9) vs outburst plateau (2018.3-2023.4)
    q_vis = [r for r in nw if float(r["year"]) < 2017.0]
    o_vis = [r for r in nw if 2018.2 <= float(r["year"]) <= 2023.8]
    q_w1 = round(statistics.median([float(r["w1_mag"]) for r in q_vis]), 3)
    q_w2 = round(statistics.median([float(r["w2_mag"]) for r in q_vis]), 3)
    q_col = round(statistics.median([float(r["w1_mag"]) - float(r["w2_mag"]) for r in q_vis]), 3)
    o_w1 = round(statistics.median([float(r["w1_mag"]) for r in o_vis]), 3)
    o_w2 = round(statistics.median([float(r["w2_mag"]) for r in o_vis]), 3)
    o_col = round(statistics.median([float(r["w1_mag"]) - float(r["w2_mag"]) for r in o_vis]), 3)

    # 2. AllWISE SED (strictly honor ph_qual upper limits!)
    aw = meta["allwise_sed"]
    pq = str(aw.get("ph_qual", ""))
    alpha_3_12 = None
    alpha_3_22 = None
    if len(pq) >= 3 and pq[0] in "ABC" and pq[2] in "ABC" and aw.get("w1mpro") and aw.get("w3mpro"):
        f1 = 309.540 * 10 ** (-0.4 * aw["w1mpro"])
        f3 = 31.674 * 10 ** (-0.4 * aw["w3mpro"])
        alpha_3_12 = round(math.log10((f3 / 11.56) / (f1 / 3.35)) / math.log10(11.56 / 3.35), 3)
        if len(pq) >= 4 and pq[3] in "ABC" and aw.get("w4mpro"):
            f4 = 8.363 * 10 ** (-0.4 * aw["w4mpro"])
            alpha_3_22 = round(math.log10((f4 / 22.09) / (f1 / 3.35)) / math.log10(22.09 / 3.35), 3)

    # 3. Native 6.15"/px SPHEREx DR1 Level-2 spectrum (86 frames, 1.6-5.0 um)
    l2 = [
        {
            "obs_id": r["obs_id"],
            "mjd": float(r["mjd"]),
            "wl_um": float(r["wl_um"]),
            "flux_mjy": float(r["flux_mjy"]),
            "err_mjy": float(r["err_mjy"]),
            "centroid_off_as": float(r["centroid_off_as"]) if r["centroid_off_as"] else None,
        }
        for r in l2_raw
    ]
    # 3.05 um H2O ice trough (2.85-3.25 um vs log-linear 2.35-2.75 & 3.80-4.10 um)
    f_b, e_b, n_b, c_b = weighted_band(l2, 2.35, 2.75)
    f_r, e_r, n_r, c_r = weighted_band(l2, 3.80, 4.10)
    f_h2o, e_h2o, n_h2o, c_h2o = weighted_band(l2, 2.85, 3.25)
    t_h = (math.log(3.05) - math.log(2.55)) / (math.log(3.95) - math.log(2.55))
    f_cont_h2o = math.exp((1.0 - t_h) * math.log(f_b) + t_h * math.log(f_r))
    e_cont_h2o = f_cont_h2o * math.hypot((1.0 - t_h) * e_b / f_b, t_h * e_r / f_r)
    tau_h2o_l2 = round(-math.log(f_h2o / f_cont_h2o), 3)
    snr_h2o_l2 = round((f_cont_h2o - f_h2o) / math.hypot(e_h2o, e_cont_h2o), 1)

    # 4.27 um CO2 ice absorption (band-averaged 4.20-4.32 um AND razor-sharp core 4.25-4.27 um!)
    f_c1, e_c1, n_c1, c_c1 = weighted_band(l2, 3.88, 4.15)
    f_c2, e_c2, n_c2, c_c2 = weighted_band(l2, 4.40, 4.62)
    f_co2, e_co2, n_co2, c_co2 = weighted_band(l2, 4.20, 4.32)
    f_core, e_core, n_core, c_core = weighted_band(l2, 4.24, 4.28)
    t_c = (4.27 - 4.02) / (4.51 - 4.02)
    f_cont_co2 = math.exp((1.0 - t_c) * math.log(f_c1) + t_c * math.log(f_c2))
    e_cont_co2 = f_cont_co2 * math.hypot((1.0 - t_c) * e_c1 / f_c1, t_c * e_c2 / f_c2)
    tau_co2_l2 = round(-math.log(f_co2 / f_cont_co2), 3)
    snr_co2_l2 = round((f_cont_co2 - f_co2) / math.hypot(e_co2, e_cont_co2), 1)
    tau_co2_core = round(-math.log(f_core / f_cont_co2), 3)
    snr_co2_core = round((f_cont_co2 - f_core) / math.hypot(e_core, e_cont_co2), 1)

    # Continuum peak at 4.90-4.99 um
    f_495, e_495, n_495, c_495 = weighted_band(l2, 4.90, 4.99)
    co2_min_row = min([r for r in l2 if 4.24 <= r["wl_um"] <= 4.28], key=lambda x: x["flux_mjy"])
    cont_max_row = max([r for r in l2 if 4.90 <= r["wl_um"] <= 4.99], key=lambda x: x["flux_mjy"])

    # 4. Norder5 cube cross-check
    cb = [
        {"wl_um": float(r["wl_um"]), "flux_mjy": float(r["flux_mjy"]), "err_mjy": float(r["err_mjy"])}
        for r in cb_raw
        if r["flux_mjy"] and r["err_mjy"] and float(r["err_mjy"]) > 0
    ]

    # 5. Interactive Skydex viewer_data.plot series (all 86 native 6.15"/px L2 points!)
    pts_l2 = [[round(r["wl_um"], 4), round(r["flux_mjy"], 3), round(r["err_mjy"], 3)] for r in sorted(l2, key=lambda x: x["wl_um"])]

    return {
        "designation": meta["designation"],
        "cwise_id": "CWISE J091750.25-482635.1",
        "ra_deg": meta["ra_deg"],
        "dec_deg": meta["dec_deg"],
        "glon_deg": meta["glon_deg"],
        "glat_deg": meta["glat_deg"],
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
            "corr_w1_w2": r_w1w2,
            "lag1_w2": lag1_w2,
            "split_half_dw1": split_w1,
            "split_half_dw2": split_w2,
            "quiescent_w1": q_w1, "quiescent_w2": q_w2, "quiescent_col": q_col, "quiescent_n": len(q_vis),
            "outburst_w1": o_w1, "outburst_w2": o_w2, "outburst_col": o_col, "outburst_n": len(o_vis),
            "plateau_jump_w1": round(q_w1 - o_w1, 3),
            "plateau_jump_w2": round(q_w2 - o_w2, 3),
        },
        "allwise_sed": {
            "w1": aw.get("w1mpro"), "w1_err": aw.get("w1sigmpro"),
            "w2": aw.get("w2mpro"), "w2_err": aw.get("w2sigmpro"),
            "w3": aw.get("w3mpro"), "w3_err": aw.get("w3sigmpro"),
            "w4": aw.get("w4mpro"), "w4_err": aw.get("w4sigmpro"),
            "ph_qual": pq,
            "alpha_3p4_12": alpha_3_12,
            "alpha_3p4_22": alpha_3_22,
        },
        "spherex_l2": {
            "n_frames_total": len(l2),
            "h2o_flux_mjy": round(f_h2o, 3), "h2o_err_mjy": round(e_h2o, 3),
            "h2o_cont_mjy": round(f_cont_h2o, 3), "h2o_n": n_h2o, "h2o_centroid_as": round(c_h2o, 2),
            "tau_h2o_l2": tau_h2o_l2, "snr_h2o_l2": snr_h2o_l2,
            "co2_flux_mjy": round(f_co2, 3), "co2_err_mjy": round(e_co2, 3),
            "co2_cont_mjy": round(f_cont_co2, 3), "co2_n": n_co2, "co2_centroid_as": round(c_co2, 2),
            "tau_co2_l2": tau_co2_l2, "snr_co2_l2": snr_co2_l2,
            "co2_core_flux_mjy": round(f_core, 3), "co2_core_err_mjy": round(e_core, 3),
            "co2_core_n": n_core, "co2_core_centroid_as": round(c_core, 2),
            "tau_co2_core": tau_co2_core, "snr_co2_core": snr_co2_core,
            "co2_min_obs": co2_min_row["obs_id"], "co2_min_wl": round(co2_min_row["wl_um"], 4), "co2_min_flux": round(co2_min_row["flux_mjy"], 3),
            "cont_max_obs": cont_max_row["obs_id"], "cont_max_wl": round(cont_max_row["wl_um"], 4), "cont_max_flux": round(cont_max_row["flux_mjy"], 3),
            "cont_495_mjy": round(f_495, 3), "cont_495_err": round(e_495, 3), "cont_495_centroid_as": round(c_495, 2),
            "cont_to_co2_ratio": round(cont_max_row["flux_mjy"] / max(co2_min_row["flux_mjy"], 1e-6), 2),
        },
        "spherex_cube": {
            "npix": meta["spherex_cube_summary"]["npix"],
            "n_valid_channels": len(cb),
            "syn_w1": meta["spherex_cube_summary"]["synthetic_w1_mag"],
            "syn_w2": meta["spherex_cube_summary"]["synthetic_w2_mag"],
            "snr_w2": meta["spherex_cube_summary"]["snr_w2"],
            "tau_h2o_cube": meta["spherex_cube_summary"]["tau_h2o_3p05"],
            "snr_h2o_cube": meta["spherex_cube_summary"]["snr_h2o_dip"],
            "tau_co2_cube": meta["spherex_cube_summary"]["tau_co2_4p27"],
            "snr_co2_cube": meta["spherex_cube_summary"]["snr_co2_dip"],
        },
        "controls": {
            "unwise_ratio": meta["unwise_audit"]["flux_ratio_max_min"],
            "unwise_dmag": meta["unwise_audit"]["unwise_delta_w2_mag"],
            "unwise_centroid_as": meta["unwise_audit"]["bright_centroid_offset_as"],
            "shuffled_p": meta["shuffled_null_500"]["p_value"],
            "shuffled_med_dw2": meta["shuffled_null_500"]["median_sim_dw2"],
            "neowise_neighbor_controls": meta["neowise_neighbor_controls"],
            "spherex_null_20stars": meta["spherex_null_20stars"],
        },
        "plot_points_l2": pts_l2,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    res = compute_all()
    if args.json:
        print(json.dumps(res, indent=2))
        return
    nw, aw, l2, cb, ct = res["neowise"], res["allwise_sed"], res["spherex_l2"], res["spherex_cube"], res["controls"]
    print(f"=== {res['designation']} (RA={res['ra_deg']}, Dec={res['dec_deg']:+.6f}; l={res['glon_deg']}, b={res['glat_deg']}) ===")
    print(f"AllWISE ({aw['ph_qual']}): W1={aw['w1']} W2={aw['w2']} W3={aw['w3']} W4={aw['w4']} | alpha(3.4-12)={aw['alpha_3p4_12']}, alpha(3.4-22)={aw['alpha_3p4_22']}")
    print(f"NEOWISE-R FUor step ({nw['n_visits']} visits, {nw['n_single_exposures']} frames): quiescence W1={nw['quiescent_w1']}/W2={nw['quiescent_w2']} -> plateau W1={nw['outburst_w1']}/W2={nw['outburst_w2']} | dW1={nw['delta_w1']}, dW2={nw['delta_w2']}, r={nw['corr_w1_w2']}, lag1={nw['lag1_w2']}")
    print(f"unWISE real FITS (cumulative neo11/neo3): ratio={ct['unwise_ratio']}x ({ct['unwise_dmag']} mag), centroid={ct['unwise_centroid_as']}\" | 500-trial shuffled p={ct['shuffled_p']}")
    print(f"SPHEREx DR1 Native L2 ({l2['n_frames_total']} frames, 6.15\"/px): tau_H2O(3.05)={l2['tau_h2o_l2']} ({l2['snr_h2o_l2']}sig) | tau_CO2(4.27 band)={l2['tau_co2_l2']} ({l2['snr_co2_l2']}sig) | CO2 core (4.24-4.28um, n={l2['co2_core_n']}): {l2['co2_core_flux_mjy']}+/-{l2['co2_core_err_mjy']} vs {l2['co2_cont_mjy']} mJy (tau={l2['tau_co2_core']}, {l2['snr_co2_core']}sig, c={l2['co2_core_centroid_as']}\")")
    print(f"SPHEREx L2 image contrast: {l2['co2_min_wl']}um ({l2['co2_min_flux']} mJy) vs {l2['cont_max_wl']}um ({l2['cont_max_flux']} mJy) -> {l2['cont_to_co2_ratio']}x")


if __name__ == "__main__":
    main()
