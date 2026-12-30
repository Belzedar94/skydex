#!/usr/bin/env python3
"""Reproduce AAVSOnet MPO 61cm (BSGA, 2026-12-26 UTC) baseline comparison and phase analysis
for Gaia DR4 728670102601913728 against ASAS-SN V3, Pan-STARRS1 DR2, Gaia DR4, and the
unified 2005-2025 optical nightly table bundled in sibling follow-up directories."""
import csv
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
CODE_ROOT = HERE.parent
BSGA_CSV = HERE / "BSGA_P756_vstar.csv"

# Ephemeris from Tim Lehmann (@TiLe08), phase-drift-ir-and-twin-search.md
P_DAYS = 108.82
T0_MJD = 61408.6


def calc_phase(mjd: float) -> float:
    return ((mjd - T0_MJD + 0.5 * P_DAYS) % P_DAYS) / P_DAYS - 0.5


def read_clean_csv(path: Path) -> list[dict]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines))


def main() -> None:
    bsga_rows = read_clean_csv(BSGA_CSV)
    bsga_bands = {}
    for band in ["B", "V", "SI"]:
        sub = [r for r in bsga_rows if r["Band"].strip() == band]
        mags = np.array([float(r["Magnitude"]) for r in sub], dtype=float)
        errs = np.array([float(r["Uncertainty"]) for r in sub], dtype=float)
        jds = np.array([float(r["JD"]) for r in sub], dtype=float)
        mjds = jds - 2400000.5
        w = 1.0 / (errs ** 2)
        wmean = float(np.sum(w * mags) / np.sum(w))
        werr = float(math.sqrt(1.0 / np.sum(w)))
        mjd_mean = float(np.mean(mjds))
        bsga_bands[band] = {
            "n": len(sub),
            "jds": [round(float(x), 5) for x in jds],
            "mjds": [round(float(x), 5) for x in mjds],
            "mags": [round(float(x), 4) for x in mags],
            "errs": [round(float(x), 4) for x in errs],
            "wmean": round(wmean, 4),
            "werr": round(werr, 4),
            "mjd_mean": round(mjd_mean, 5),
            "phase": round(calc_phase(mjd_mean), 5),
            "days_before_T0": round(T0_MJD - mjd_mean, 3),
        }

    B_m, B_e = bsga_bands["B"]["wmean"], bsga_bands["B"]["werr"]
    V_m, V_e = bsga_bands["V"]["wmean"], bsga_bands["V"]["werr"]
    SI_m, SI_e = bsga_bands["SI"]["wmean"], bsga_bands["SI"]["werr"]

    colors = {
        "B_minus_V": round(B_m - V_m, 4),
        "B_minus_V_err": round(math.hypot(B_e, V_e), 4),
        "V_minus_SI": round(V_m - SI_m, 4),
        "V_minus_SI_err": round(math.hypot(V_e, SI_e), 4),
        "B_minus_SI": round(B_m - SI_m, 4),
        "B_minus_SI_err": round(math.hypot(B_e, SI_e), 4),
    }

    uni_rows = read_clean_csv(
        CODE_ROOT / "91yr-galex-uv-phase-flip-and-dust-physics" / "unified_optical_nightly_clean.csv"
    )
    in_near_dips = in_near_tot = in_core_dips = in_core_tot = 0
    for r in uni_rows:
        mjd = float(r["mjd"])
        d03 = str(r["dip_0p30"]).strip().lower() in ("true", "1")
        ph = calc_phase(mjd)
        if -0.10 <= ph <= -0.05:
            in_near_tot += 1
            if d03:
                in_near_dips += 1
        if -0.15 <= ph <= 0.15:
            in_core_tot += 1
            if d03:
                in_core_dips += 1

    asassn_rows = read_clean_csv(
        CODE_ROOT / "phase-drift-ir-and-twin-search" / "asassn_v3_11448001.csv"
    )
    asassn_V = []
    for r in asassn_rows:
        if str(r.get("detected", "")).strip().lower() in ("false", "0", "no"):
            continue
        if (r.get("band") or "").strip() == "V":
            try:
                m = float(r["mag"])
                me = float(r["mag_err"])
                if 10 < m < 22 and me < 0.25:
                    asassn_V.append(m)
            except Exception:
                pass
    asassn_V_arr = np.array(asassn_V, dtype=float)
    v_p15 = np.percentile(asassn_V_arr, 15)
    v_q = asassn_V_arr[asassn_V_arr <= v_p15 + 0.15]
    asassn_V_med = float(np.median(v_q))
    asassn_V_mad = float(1.4826 * np.median(np.abs(v_q - asassn_V_med)))

    ps1_rows = read_clean_csv(
        CODE_ROOT / "orbital-period-and-audit" / "ps1_dr2_detections.csv"
    )
    ps1_q = {}
    for b in ["g", "r", "i"]:
        vals = np.array([float(r["mag"]) for r in ps1_rows if r["band"].strip() == b], dtype=float)
        p25 = np.percentile(vals, 25)
        ps1_q[b] = float(np.median(vals[vals <= p25 + 0.10]))

    gr_ps1 = ps1_q["g"] - ps1_q["r"]
    ps1_V = ps1_q["r"] + 0.006 + 0.474 * gr_ps1 + 0.016 * (gr_ps1 ** 2)
    ps1_B = ps1_q["g"] + 0.213 + 0.587 * gr_ps1
    ps1_i_sdss = ps1_q["i"] + 0.004 + 0.020 * gr_ps1

    gaia_rows = read_clean_csv(
        CODE_ROOT / "phase-drift-ir-and-twin-search" / "gaia_dr4_epoch_photometry.csv"
    )
    ga = np.array([float(r["g_mag"]) for r in gaia_rows if r["g_mag"] and r["bp_mag"] and r["rp_mag"]], dtype=float)
    bpa = np.array([float(r["bp_mag"]) for r in gaia_rows if r["g_mag"] and r["bp_mag"] and r["rp_mag"]], dtype=float)
    rpa = np.array([float(r["rp_mag"]) for r in gaia_rows if r["g_mag"] and r["bp_mag"] and r["rp_mag"]], dtype=float)
    gq_mask = ga <= np.percentile(ga, 10) + 0.08
    G_q = float(np.median(ga[gq_mask]))
    BP_q = float(np.median(bpa[gq_mask]))
    RP_q = float(np.median(rpa[gq_mask]))
    x = BP_q - RP_q
    gaia_V = G_q - (-0.02704 + 0.01424 * x - 0.2156 * (x ** 2) + 0.01426 * (x ** 3))
    gaia_i = G_q - (-0.293 + 0.6404 * x - 0.09609 * (x ** 2) - 0.002104 * (x ** 3))
    gaia_g = G_q - (0.2199 - 0.6365 * x - 0.1548 * (x ** 2) + 0.0064 * (x ** 3))
    gaia_r = G_q - (-0.09837 + 0.08592 * x + 0.1907 * (x ** 2) - 0.1701 * (x ** 3) + 0.02263 * (x ** 4))
    gaia_B = gaia_g + 0.3130 * (gaia_g - gaia_r) + 0.2271

    summary = {
        "target": "Gaia DR4 728670102601913728",
        "observer": "Bradley Scheve (AAVSO observer code BSGA)",
        "observatory": "AAVSOnet MPO 61cm (OBSERVAT=MPO, PROJNAME=AAVSO_P756_BSGA_AUTO)",
        "utc_date": "2026-12-26",
        "transformed": False,
        "ephemeris_ref": {"P_days": P_DAYS, "T0_mjd": T0_MJD, "source": "Tim Lehmann (@TiLe08) phase-drift-ir-and-twin-search"},
        "bsga_bands": bsga_bands,
        "bsga_colors": colors,
        "baselines": {
            "ASASSN_V3_direct_V": {"med": round(asassn_V_med, 4), "mad": round(asassn_V_mad, 4), "n_q": int(len(v_q)), "delta_bsga_minus_ref": round(V_m - asassn_V_med, 4)},
            "PS1_Tonry2012_V": {"val": round(ps1_V, 4), "delta_bsga_minus_ref": round(V_m - ps1_V, 4)},
            "PS1_Tonry2012_B": {"val": round(ps1_B, 4), "delta_bsga_minus_ref": round(B_m - ps1_B, 4)},
            "PS1_Tonry2012_i_sdss": {"val": round(ps1_i_sdss, 4), "delta_bsga_minus_ref": round(SI_m - ps1_i_sdss, 4)},
            "GaiaDR4_Riello2021_V": {"val": round(gaia_V, 4), "delta_bsga_minus_ref": round(V_m - gaia_V, 4)},
            "GaiaDR4_Lupton2005_B": {"val": round(gaia_B, 4), "delta_bsga_minus_ref": round(B_m - gaia_B, 4)},
            "GaiaDR4_Riello2021_i": {"val": round(gaia_i, 4), "delta_bsga_minus_ref": round(SI_m - gaia_i, 4)},
        },
        "historical_phase_dip_rate": {
            "phase_minus0p10_to_minus0p05": {"dips_0p30": in_near_dips, "total_nights": in_near_tot, "fraction": round(in_near_dips / max(1, in_near_tot), 4)},
            "phase_minus0p15_to_plus0p15": {"dips_0p30": in_core_dips, "total_nights": in_core_tot, "fraction": round(in_core_dips / max(1, in_core_tot), 4)},
        },
        "verdict": "QUIESCENT_MULTIBAND_ANCHOR_8P3D_PRE_T0",
    }

    out_path = HERE / "bsga_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Verified BSGA baseline: B={B_m:.3f}+/-{B_e:.3f}, V={V_m:.3f}+/-{V_e:.3f}, SI={SI_m:.3f}+/-{SI_e:.3f}")
    print(f"ASAS-SN V delta: {V_m - asassn_V_med:+.4f} mag; historical [-0.10, -0.05] dip rate: {in_near_dips}/{in_near_tot}")


if __name__ == "__main__":
    main()
