#!/usr/bin/env python3
"""Deterministic reproduction script for Euclid DR1 collisional ring galaxy candidate.

Reads sibling derived measurement tables (measurements.csv, controls.csv,
catalogue_rows.json, known_check.json) via relative paths and emits every
quoted number, summary table, and viewer_data.plot series deterministically.
Requires Python 3.9+ standard library only.
"""
from __future__ import annotations

import csv
import json
import math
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
    prof_rows = load_csv("measurements.csv")
    ctrl_rows = load_csv("controls.csv")

    # Organize per-band radial profiles and band summary metrics
    bands = {}
    for row in prof_rows:
        b = row["band"]
        bands.setdefault(b, []).append({
            "r_arcsec": float(row["r_arcsec"]),
            "norm_I": float(row["norm_I"]),
            "norm_err": float(row["norm_err"]),
        })

    band_stats = cat["band_summary"]
    vis = band_stats["VIS"]
    nir_h = band_stats["NIR-H"]
    des_r = band_stats["DES-R"]

    # Matched control sample statistics (16 random Euclid DR1 galaxies)
    ctrl_ratios = [float(r["hole_to_ring_ratio"]) for r in ctrl_rows]
    ctrl_min_snrs = [float(r["min_sector_snr"]) for r in ctrl_rows]
    ctrl_fp = sum(1 for rat, snr in zip(ctrl_ratios, ctrl_min_snrs) if rat < 0.35 and snr >= 20.0)
    ctrl_med_ratio = round(statistics.median(ctrl_ratios), 3)

    # Build viewer_data.plot series (radius <= 5.0 arcsec)
    def to_pts(band_key: str, max_r: float = 5.0):
        pts = []
        for p in bands.get(band_key, []):
            if p["r_arcsec"] <= max_r + 1e-9:
                pts.append([round(p["r_arcsec"], 2), round(p["norm_I"], 4), round(p["norm_err"], 4)])
        return pts

    plot_series = [
        {"label": "Euclid DR1 VIS (0.1 arcsec/px)", "color": "#2563eb", "style": "line+points", "points": to_pts("VIS", 5.0)},
        {"label": "Euclid DR1 NIR-H (1.6 um)", "color": "#dc2626", "style": "line+points", "points": to_pts("NIR-H", 5.0)},
        {"label": "DES r (MER grid)", "color": "#d97706", "style": "line+points", "points": to_pts("DES-R", 5.0)},
        {"label": "16 Matched Euclid Controls (VIS median)", "color": "#64748b", "style": "line+points", "points": to_pts("CTRL_MED", 5.0)},
    ]

    # Physical scales from stored Planck18 conversion factors (computed at median & 70% photo-z)
    scales = cat["physical_scales"]
    ring_diam_arcsec = round(2.0 * vis["r_peak_arcsec"], 2)
    ring_diam_kpc_med = round(ring_diam_arcsec * scales["kpc_per_arcsec_med"], 1)
    ring_diam_kpc_lo = round(ring_diam_arcsec * scales["kpc_per_arcsec_lo"], 1)
    ring_diam_kpc_hi = round(ring_diam_arcsec * scales["kpc_per_arcsec_hi"], 1)
    comp = cat["companion"]
    comp_sep_kpc_med = round(comp["sep_arcsec"] * scales["kpc_per_arcsec_med"], 1)
    comp_sep_kpc_lo = round(comp["sep_arcsec"] * scales["kpc_per_arcsec_lo"], 1)
    comp_sep_kpc_hi = round(comp["sep_arcsec"] * scales["kpc_per_arcsec_hi"], 1)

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
        "companion": {
            "object_id": int(comp["object_id"]),
            "sep_arcsec": round(float(comp["sep_arcsec"]), 2),
            "vis_tot": round(float(comp["vis_tot"]), 2),
            "h_2f": round(float(comp["h_2f"]), 2),
            "phz_median": round(float(comp["phz_median"]), 3),
            "phz_70_lo": round(float(comp["phz_70_int"][0]), 3),
            "phz_70_hi": round(float(comp["phz_70_int"][1]), 3),
            "sep_kpc_med": comp_sep_kpc_med,
            "sep_kpc_range": [comp_sep_kpc_lo, comp_sep_kpc_hi],
        },
        "des_dr2": cat["des_dr2"],
        "allwise": cat["allwise"],
        "ring_geometry": {
            "r_peak_vis_arcsec": vis["r_peak_arcsec"],
            "ring_diam_arcsec": ring_diam_arcsec,
            "ring_diam_kpc_med": ring_diam_kpc_med,
            "ring_diam_kpc_range": [ring_diam_kpc_lo, ring_diam_kpc_hi],
            "cavity_drop_vis_pct": round((1.0 - vis["hole_to_ring_ratio"]) * 100.0, 1),
            "cavity_drop_h_pct": round((1.0 - nir_h["hole_to_ring_ratio"]) * 100.0, 1),
            "lookback_gyr_med": round(scales["lookback_gyr_med"], 2),
        },
        "band_summary": band_stats,
        "controls": {
            "n_controls": len(ctrl_rows),
            "n_ring_false_positives": ctrl_fp,
            "median_hole_to_ring_ratio": ctrl_med_ratio,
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
    print(f"=== {out['name']} ({out['id']}) ===")
    print(f"ICRS: RA={out['ra_deg']:.7f}, Dec={out['dec_deg']:+.7f} | tile={out['tile_index']} | oid={out['object_id']}")
    print(f"Euclid MER VIS_tot={out['vis_total_mag']} | phz={out['phz_median']} (70%: {out['phz_70_lo']}-{out['phz_70_hi']})")
    c = out["companion"]
    print(f"Companion: sep={c['sep_arcsec']} arcsec ({c['sep_kpc_med']} kpc), VIS_tot={c['vis_tot']}, phz={c['phz_median']} (70%: {c['phz_70_lo']}-{c['phz_70_hi']})")
    g = out["ring_geometry"]
    print(f"Ring diameter (ridge-to-ridge): {g['ring_diam_arcsec']} arcsec (~{g['ring_diam_kpc_med']} kpc; {g['ring_diam_kpc_range'][0]}-{g['ring_diam_kpc_range'][1]} kpc)")
    print(f"Central cavity drop: VIS {g['cavity_drop_vis_pct']}% (hole/ring={out['band_summary']['VIS']['hole_to_ring_ratio']}), "
          f"NIR-H {g['cavity_drop_h_pct']}% (hole/ring={out['band_summary']['NIR-H']['hole_to_ring_ratio']})")
    print(f"8-band azimuthal continuity: VIS min_sector={out['band_summary']['VIS']['min_sector_snr']}sig (8/8), "
          f"DES-R min_sector={out['band_summary']['DES-R']['min_sector_snr']}sig (8/8)")
    ct = out["controls"]
    print(f"Matched controls: {ct['n_ring_false_positives']}/{ct['n_controls']} false positives (control median hole/ring={ct['median_hole_to_ring_ratio']})")
    print(f"Plot points: {[len(s['points']) for s in out['viewer_plot_series']]}")


if __name__ == "__main__":
    main()
