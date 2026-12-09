#!/usr/bin/env python3
"""Offline verification for COSMOS2025 665004 (pure Python stdlib)."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "prism_spectrum_and_bobcat.csv").open()))
chi2 = sum(((float(x["flux_nJy"]) - float(x["bobcat_850K_logg5p25_mh_m0p5_nJy"])) / float(x["err_nJy"])) ** 2 for x in rows)
dof = len(rows) - 4

v = json.loads((HERE / "verdict_summary.json").read_text())
pm = v["proper_motion_mas_yr"]
mu = math.hypot(pm["mu_alpha_cos_delta"], pm["mu_delta"])
mu_sig = mu / pm["total_sigma_diagonal"]
bp = v["best_fit_params"]
ms = v["metallicity_significance"]

print(f"Target: COSMOS2025 665004 ({v['target']})")
print(f"NIRSpec PRISM channels: {len(rows)} (0.71-5.19 um)")
print(f"Sonora Bobcat (850 K, log g=5.25, [M/H]=-0.5): chi2 = {chi2:.2f} / {dof} dof = {chi2/dof:.3f}")
print(f"15-yr HST+JWST proper motion: mu_a* = {pm['mu_alpha_cos_delta']:.2f} +/- {pm['sigma_ra']:.2f}, mu_d = {pm['mu_delta']:.2f} +/- {pm['sigma_dec']:.2f} mas/yr (total {mu:.2f} mas/yr, {mu_sig:.1f} sigma)")
print(f"Distance (Bobcat R={bp['radius_Rj']:.3f} Rj, NIRCam-scaled): {bp['distance_pc']:.1f} pc (z_sun = +{bp['height_pc_relative_sun']:.1f} pc, v_tan = {bp['vtan_km_s']:.1f} km/s)")
print(f"Conditional 68% CI (ages <= 13.8 Gyr): d = {bp['conditional_percentiles_16_50_84']['distance_pc'][0]:.0f}-{bp['conditional_percentiles_16_50_84']['distance_pc'][2]:.0f} pc, v_tan = {bp['conditional_percentiles_16_50_84']['vtan_km_s'][0]:.0f}-{bp['conditional_percentiles_16_50_84']['vtan_km_s'][2]:.0f} km/s")
print(f"Metallicity test ([M/H] < -0.5 vs solar): dChi2 = {ms['solar_vs_strict_low_grid_profile_delta_chi2']:.2f}, block-bootstrap p = {ms['block_null_p']:.3f} ({ms['one_sided_sigma_equivalent_conditional']:.2f} sigma equiv; best grid node is -0.5)")
