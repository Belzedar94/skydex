#!/usr/bin/env python3
"""Offline verification of 54-planet JWST/HST BVOC null, K2-18 b 9.9 um audit, and GJ 357 b eclipse."""
import csv, json, pathlib

here = pathlib.Path(__file__).resolve().parent
inv = list(csv.DictReader((here / "lane3_spectra_inventory.csv").open()))
planets = sorted({r["planet"] for r in inv})
print(f"Inventory: {len(inv)} spectra across {len(planets)} planets")

rt = json.loads((here / "k218b_gj357b_redteam.json").read_text())
k = rt["k218b"]
c = k["combined_unique_miri"]
print(f"K2-18 b: {k['n_datasets']} datasets -> {k['n_unique_miri']} unique MIRI reductions "
      f"(mean residual corr r={k['pipeline_residual_corr']['mean_offdiag']:.2f})")
print(f"K2-18 b 9.9 um combined: {c['amp_ppm']:.1f} +/- {c['stat_err_ppm']:.1f} (stat) +/- "
      f"{c['pipeline_sys_ppm']:.1f} (pipe) ppm -> {c['z']:.2f} sigma (naive indep: {c['naive_independent_z']:.2f} sigma)")

g = rt["gj357b"]
ad = g["adopted_depth"]
print(f"GJ 357 b independent depth: {ad['depth_ppm']:.1f} +/- {ad['err_ppm']:.1f} ppm")
for th in g["thermal_our_depth"]:
    if th["star_model"] == "BT-Settl" and "Oddo" in th["param_set"]:
        print(f"GJ 357 b thermal (Oddo, BT-Settl): R={th['R'][1]:.2f} +/- "
              f"{0.5*(th['R'][2]-th['R'][0]):.2f} (z_above_1={th['z_R_above_1']:+.2f})")
