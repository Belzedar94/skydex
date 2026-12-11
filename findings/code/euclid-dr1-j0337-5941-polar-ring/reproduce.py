#!/usr/bin/env python3
"""Deterministic reproduction script for Euclid DR1 polar-ring galaxy candidate.

Reads sibling derived measurement tables (measurements.csv, controls.csv,
catalogue_rows.json, known_check.json) via relative paths and emits every
quoted number, summary table, and viewer_data.plot series deterministically.
Requires Python 3.9+ standard library only.
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_json(name: str):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def load_csv(name: str):
    with (HERE / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def compute() -> dict:
    cat = load_json("catalogue_rows.json")
    kc = load_json("known_check.json")
    pa_rows = load_csv("measurements.csv")
    ctrl_rows = load_csv("controls.csv")

    bands = {}
    for row in pa_rows:
        b = row["band"]
        bands.setdefault(b, []).append({
            "r_mid_as": float(row["r_mid_as"]),
            "pa_deg": float(row["pa_deg"]),
            "pa_err": float(row["pa_err"]),
            "ba": float(row["ba"]),
        })

    band_stats = cat["band_summary"]
    vis = band_stats["VIS"]
    nir_h = band_stats["NIR-H"]
    des_r = band_stats["DES-R"]
    des_i = band_stats["DES-I"]

    # Control sample polar ΔPA check (16 matched Euclid DR1 galaxies)
    ctrl_dpas = [float(r["delta_pa_deg"]) for r in ctrl_rows if r["delta_pa_deg"]]
    ctrl_fp = sum(
        1 for r in ctrl_rows
        if r["delta_pa_deg"] and r["outer_ba"]
        and float(r["delta_pa_deg"]) >= 70.0 and float(r["outer_ba"]) < 0.70
    )
    ctrl_med_dpa = round(statistics.median(ctrl_dpas), 2)

    def to_pts(band_key: str):
        return [[round(p["r_mid_as"], 2), round(p["pa_deg"], 2), round(p["pa_err"], 2)] for p in bands.get(band_key, [])]

    plot_series = [
        {"label": "Euclid DR1 VIS (0.1 arcsec/px)", "color": "#2563eb", "style": "line+points", "points": to_pts("VIS")},
        {"label": "Euclid DR1 NIR-H (1.6 um)", "color": "#dc2626", "style": "line+points", "points": to_pts("NIR-H")},
        {"label": "DES r (MER grid)", "color": "#d97706", "style": "line+points", "points": to_pts("DES-R")},
        {"label": "DES i (MER grid)", "color": "#059669", "style": "line+points", "points": to_pts("DES-I")},
    ]

    scales = cat["physical_scales"]
    outer_span_arcsec = 14.4  # 2 x 7.2" outer moment extent (traced to ~7.2" radius in VIS)
    inner_diam_arcsec = 2.4   # 2 x 1.2" inner host core
    outer_span_kpc_med = round(outer_span_arcsec * scales["kpc_per_arcsec_med"], 1)
    outer_span_kpc_lo = round(outer_span_arcsec * scales["kpc_per_arcsec_lo"], 1)
    outer_span_kpc_hi = round(outer_span_arcsec * scales["kpc_per_arcsec_hi"], 1)
    inner_diam_kpc_med = round(inner_diam_arcsec * scales["kpc_per_arcsec_med"], 1)

    return {
        "id": cat["finding_id"],
        "name": cat["eucl_name"],
        "ra_deg": round(float(cat["ra_deg"]), 7),
        "dec_deg": round(float(cat["dec_deg"]), 7),
        "tile_index": int(cat["tile_index"]),
        "object_id": int(cat["object_id"]),
        "vis_total_mag": round(float(cat["euclid_mer"]["vis_tot"]), 2),
        "vis_2fwhm_mag": round(float(cat["euclid_mer"]["vis_2f"]), 2),
        "y_2fwhm_mag": round(float(cat["euclid_mer"]["y_2f"]), 2),
        "j_2fwhm_mag": round(float(cat["euclid_mer"]["j_2f"]), 2),
        "h_2fwhm_mag": round(float(cat["euclid_mer"]["h_2f"]), 2),
        "morph": cat["euclid_morph"],
        "phz_median": round(float(cat["phz"]["phz_median"]), 3),
        "phz_70_lo": round(float(cat["phz"]["phz_70_int"][0]), 3),
        "phz_70_hi": round(float(cat["phz"]["phz_70_int"][1]), 3),
        "des_dr2": cat["des_dr2"],
        "allwise": cat["allwise"],
        "gz_desi": cat["gz_desi"],
        "polar_geometry": {
            "vis_inner_pa": vis["inner_0_1p2as"]["pa_deg"],
            "vis_inner_ba": vis["inner_0_1p2as"]["ba"],
            "vis_outer_pa": vis["outer_2p2_7p2as"]["pa_deg"],
            "vis_outer_ba": vis["outer_2p2_7p2as"]["ba"],
            "vis_delta_pa": vis["delta_pa_deg"],
            "nir_h_delta_pa": nir_h["delta_pa_deg"],
            "des_r_delta_pa": des_r["delta_pa_deg"],
            "des_i_delta_pa": des_i["delta_pa_deg"],
            "outer_span_arcsec": outer_span_arcsec,
            "outer_span_kpc_med": outer_span_kpc_med,
            "outer_span_kpc_range": [outer_span_kpc_lo, outer_span_kpc_hi],
            "inner_diam_kpc_med": inner_diam_kpc_med,
            "lookback_gyr_med": round(scales["lookback_gyr_med"], 2),
        },
        "band_summary": band_stats,
        "controls": {
            "n_controls": len(ctrl_rows),
            "n_polar_false_positives": ctrl_fp,
            "median_delta_pa_deg": ctrl_med_dpa,
        },
        "known_check_summary": {
            "date": kc["date"],
            "n_sources": len(kc["checks"]),
            "jhmw_nearest_arcsec": kc["jhmw_nearest_arcsec"],
        },
        "viewer_plot_series": plot_series,
    }


def main():
    out = compute()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return
    g = out["polar_geometry"]
    print(f"=== {out['name']} ({out['id']}) ===")
    print(f"ICRS: RA={out['ra_deg']:.7f}, Dec={out['dec_deg']:+.7f} | tile={out['tile_index']} | oid={out['object_id']}")
    print(f"Euclid MER VIS_tot={out['vis_total_mag']} | phz={out['phz_median']} (70%: {out['phz_70_lo']}-{out['phz_70_hi']})")
    print(f"VIS PA jump: inner {g['vis_inner_pa']} deg (b/a={g['vis_inner_ba']}) -> outer {g['vis_outer_pa']} deg (b/a={g['vis_outer_ba']}) | dPA={g['vis_delta_pa']} deg")
    print(f"Multi-band dPA: NIR-H={g['nir_h_delta_pa']} deg, DES-r={g['des_r_delta_pa']} deg, DES-i={g['des_i_delta_pa']} deg")
    print(f"Outer polar ring span: ~{g['outer_span_arcsec']} arcsec (~{g['outer_span_kpc_med']} kpc; {g['outer_span_kpc_range'][0]}-{g['outer_span_kpc_range'][1]} kpc)")
    ct = out["controls"]
    print(f"Matched controls: {ct['n_polar_false_positives']}/{ct['n_controls']} false positives (control median dPA={ct['median_delta_pa_deg']} deg)")
    print(f"Plot points: {[len(s['points']) for s in out['viewer_plot_series']]}")


if __name__ == "__main__":
    main()
