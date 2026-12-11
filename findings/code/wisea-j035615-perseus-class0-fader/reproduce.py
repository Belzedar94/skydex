#!/usr/bin/env python3
"""
Deterministic, zero-dependency reproduction script for WISEA J035615.75+534127.1
(CWISE J035615.77+534127.1; Skydex finding: wisea-j035615-perseus-class0-fader).

Reads only the bundled public-archive derived tables (`lightcurve.csv`,
`single_exposures.csv`, `spherex_l2_spectrum.csv`, `controls_and_sed.json`)
using Python 3 stdlib only, and deterministically recomputes every quoted
mid-IR fading amplitude, Lada Class 0/I SED spectral index, SPHEREx DR1 native
6.15"/px Level-2 saturated 4.27 um CO2 and 4.67 um CO ice absorption depths,
and interactive Skydex plot series.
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
    meta = json.loads((HERE / "controls_and_sed.json").read_text(encoding="utf-8"))

    # 1. NEOWISE-R 13-visit light curve metrics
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
    peak_col = round(w1s[i_hi] - w2s[i_hi], 3)

    # 2. AllWISE AAAA 4-band SED & Lada spectral indices
    aw = meta["allwise_sed"]
    f1 = 309.540 * 10 ** (-0.4 * aw["w1mpro"])
    f3 = 31.674 * 10 ** (-0.4 * aw["w3mpro"])
    f4 = 8.363 * 10 ** (-0.4 * aw["w4mpro"])
    alpha_3_22 = round(math.log10((f4 / 22.09) / (f1 / 3.35)) / math.log10(22.09 / 3.35), 3)
    alpha_3_12 = round(math.log10((f3 / 11.56) / (f1 / 3.35)) / math.log10(11.56 / 3.35), 3)

    # 3. Native 6.15"/px SPHEREx DR1 Level-2 spectrum (88 frames, 1.6-5.0 um)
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
    # Short-wavelength total extinction (1.6-3.4 um)
    f_short, e_short, n_short, _ = weighted_band(l2, 1.60, 3.40)
    # Continuum blue of CO2 (4.05-4.19 um) and red of CO2 (4.32-4.55 um)
    f_c1, e_c1, n_c1, c_c1 = weighted_band(l2, 4.05, 4.19)
    f_c2, e_c2, n_c2, c_c2 = weighted_band(l2, 4.32, 4.55)
    f_co2_core, e_co2_core, n_co2_core, c_co2_core = weighted_band(l2, 4.21, 4.28)
    t_c = (4.26 - 4.12) / (4.44 - 4.12)
    f_cont_co2 = math.exp((1.0 - t_c) * math.log(f_c1) + t_c * math.log(f_c2))
    e_cont_co2 = f_cont_co2 * math.hypot((1.0 - t_c) * e_c1 / f_c1, t_c * e_c2 / f_c2)
    snr_co2_drop = round((f_cont_co2 - f_co2_core) / math.hypot(e_co2_core, e_cont_co2), 1)
    # 3-sigma upper limit on core flux if <=0 -> lower limit on tau_CO2!
    f_core_ul3 = max(f_co2_core, 0.0) + 3.0 * e_co2_core
    tau_co2_lower_3sig = round(-math.log(f_core_ul3 / f_cont_co2), 2)

    # 4.61-4.67 um solid CO ice dip vs 4.45-4.56 & 4.70-4.98 um continuum
    f_co_b, e_co_b, _, _ = weighted_band(l2, 4.42, 4.56)
    f_co_r, e_co_r, n_485, c_485 = weighted_band(l2, 4.70, 4.99)
    f_co_dip, e_co_dip, n_co_dip, c_co_dip = weighted_band(l2, 4.60, 4.68)
    f_cont_co = math.exp(0.5 * math.log(f_co_b) + 0.5 * math.log(f_co_r))
    e_cont_co = f_cont_co * math.hypot(0.5 * e_co_b / f_co_b, 0.5 * e_co_r / f_co_r)
    tau_co = round(-math.log(f_co_dip / f_cont_co), 3) if f_co_dip > 0 else 9.99
    snr_co_dip = round((f_cont_co - f_co_dip) / math.hypot(e_co_dip, e_cont_co), 1)

    # 2025-2026 synthetic W2 (4.30-4.99 um excluding CO2 core) vs 2015.66 peak (W2=11.285 -> 5.26 mJy)
    f_w2_l2, e_w2_l2, n_w2_l2, c_w2_l2 = weighted_band(l2, 4.30, 4.99)
    syn_w2_l2 = round(-2.5 * math.log10(f_w2_l2 / 171787.0), 3)
    snr_w2_l2 = round(f_w2_l2 / e_w2_l2, 1)
    f_peak_2015_mjy = round(171787.0 * 10 ** (-0.4 * min(w2s)), 3)
    fade_vs_2015_mag = round(syn_w2_l2 - min(w2s), 3)
    fade_vs_2015_ratio = round(f_peak_2015_mjy / f_w2_l2, 2)

    pts_l2 = [[round(r["wl_um"], 4), round(r["flux_mjy"], 3), round(r["err_mjy"], 3)] for r in sorted(l2, key=lambda x: x["wl_um"])]

    return {
        "designation": "WISEA J035615.75+534127.1",
        "cwise_id": "CWISE J035615.77+534127.1",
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
            "coeval_delta_w1": coeval_dw1,
            "corr_w1_w2": r_w1w2,
            "lag1_w2": lag1_w2,
            "split_half_dw1": split_w1,
            "split_half_dw2": split_w2,
            "median_w1_minus_w2": med_col,
            "peak_w1_minus_w2": peak_col,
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
            "short_flux_mjy": round(f_short, 3), "short_err_mjy": round(e_short, 3), "short_n": n_short,
            "co2_blue_mjy": round(f_c1, 3), "co2_blue_err": round(e_c1, 3),
            "co2_red_mjy": round(f_c2, 3), "co2_red_err": round(e_c2, 3),
            "co2_cont_mjy": round(f_cont_co2, 3),
            "co2_core_mjy": round(f_co2_core, 3), "co2_core_err": round(e_co2_core, 3), "co2_core_n": n_co2_core,
            "snr_co2_drop": snr_co2_drop, "tau_co2_lower_3sig": tau_co2_lower_3sig,
            "co_dip_mjy": round(f_co_dip, 3), "co_dip_err": round(e_co_dip, 3), "co_dip_n": n_co_dip,
            "co_cont_mjy": round(f_cont_co, 3), "tau_co": tau_co, "snr_co_dip": snr_co_dip,
            "red_4p7_5p0_mjy": round(f_co_r, 3), "red_4p7_5p0_err": round(e_co_r, 3), "red_4p7_5p0_n": n_485, "red_centroid_as": round(c_485, 2),
            "syn_w2_l2_mjy": round(f_w2_l2, 3), "syn_w2_l2_err": round(e_w2_l2, 3), "syn_w2_l2_mag": syn_w2_l2, "snr_w2_l2": snr_w2_l2,
            "peak_2015_w2_mjy": f_peak_2015_mjy, "fade_vs_2015_mag": fade_vs_2015_mag, "fade_vs_2015_ratio": fade_vs_2015_ratio,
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
    nw, aw, l2, ct = res["neowise"], res["allwise_sed"], res["spherex_l2"], res["controls"]
    print(f"=== {res['designation']} (RA={res['ra_deg']}, Dec={res['dec_deg']:+.7f}; l={res['glon_deg']}, b={res['glat_deg']}) ===")
    print(f"AllWISE ({aw['ph_qual']}): W1={aw['w1']} W2={aw['w2']} W3={aw['w3']} W4={aw['w4']} | alpha(3.4-22)={aw['alpha_3p4_22']:+.3f}, alpha(3.4-12)={aw['alpha_3p4_12']:+.3f}")
    print(f"NEOWISE-R ({nw['n_visits']} visits, {nw['n_single_exposures']} frames): dW1={nw['delta_w1']}, dW2={nw['delta_w2']}, r={nw['corr_w1_w2']}, splitW2={nw['split_half_dw2']}, W1-W2={nw['median_w1_minus_w2']} (peak {nw['peak_w1_minus_w2']})")
    print(f"unWISE real FITS: ratio={ct['unwise_ratio']}x ({ct['unwise_dmag']} mag), centroid={ct['unwise_centroid_as']}\" | 500-trial shuffled p={ct['shuffled_p']}")
    print(f"SPHEREx DR1 Native L2 ({l2['n_frames_total']} frames, 6.15\"/px): 4.7-5.0um={l2['red_4p7_5p0_mjy']}+/-{l2['red_4p7_5p0_err']} mJy (c={l2['red_centroid_as']}\") | W2_L2={l2['syn_w2_l2_mag']} ({l2['snr_w2_l2']}sig, -{l2['fade_vs_2015_mag']} mag / {l2['fade_vs_2015_ratio']}x below 2015 peak!)")
    print(f"SPHEREx L2 Ice: CO2 core (4.21-4.28um, n={l2['co2_core_n']})={l2['co2_core_mjy']}+/-{l2['co2_core_err']} vs {l2['co2_cont_mjy']} mJy ({l2['snr_co2_drop']}sig drop, tau_CO2 > {l2['tau_co2_lower_3sig']} 3sig) | CO dip (4.60-4.68um)={l2['co_dip_mjy']}+/-{l2['co_dip_err']} vs {l2['co_cont_mjy']} mJy (tau={l2['tau_co']}, {l2['snr_co_dip']}sig)")


if __name__ == "__main__":
    main()
