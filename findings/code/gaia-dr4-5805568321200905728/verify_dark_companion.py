#!/usr/bin/env python3
"""Offline verification for Gaia DR4 5805568321200905728 (pure Python stdlib)."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "astrometry_fit.csv").open()))
data = json.loads((HERE / "nss_orbit_and_verdict.json").read_text())
orb = data["nss_orbit"]
v = data["verdict"]

rms_single = math.sqrt(sum(float(x["single_resid"]) ** 2 for x in rows) / len(rows))
rms_orbit = math.sqrt(sum(float(x["orbit_resid"]) ** 2 for x in rows) / len(rows))

plx_corr = data["parallax_mas"] - data["tentative_parallax_bias_mas"]
p_yr = orb["period_d"] / 365.25
f_m = (orb["semi_major_axis_mas"] / plx_corr) ** 3 / (p_yr ** 2)
m1 = v["stellar_fit"]["mass"]
# Solve M2^3 / (M1 + M2)^2 = f_m via Newton/bisection
lo, hi = 0.1, 20.0
for _ in range(80):
    mid = 0.5 * (lo + hi)
    if (mid ** 3) / ((m1 + mid) ** 2) < f_m:
        lo = mid
    else:
        hi = mid
m2 = 0.5 * (lo + hi)

print(f"Target: Gaia DR4 {data['source_id']} ({v['name']})")
print(f"NSS transits: {len(rows)} | Single-star RMS = {rms_single:.4f} mas -> Orbital RMS = {rms_orbit:.4f} mas ({rms_single/rms_orbit:.1f}x reduction)")
print(f"5-fold CV RMS: 5p={v['epoch_cross_validation']['rms_5p']:.3f}, 5p+scan3={v['epoch_cross_validation']['rms_5p_scan3']:.3f}, 5p+orbit={v['epoch_cross_validation']['rms_5p_orbit']:.3f} mas")
print(f"Orbit: P = {orb['period_d']:.2f} +/- {orb['period_err_d']:.2f} d, e = {orb['eccentricity']:.3f} +/- {orb['eccentricity_err']:.3f}, a0 = {orb['semi_major_axis_mas']:.3f} +/- {orb['semi_major_axis_err_mas']:.3f} mas, i = {orb['inclination_deg']:.1f} deg")
print(f"Parallax (bias-corrected): {plx_corr:.4f} mas (d = {1000.0/plx_corr:.0f} pc) -> f(M) = {f_m:.3f} Msun -> M2 = {m2:.2f} Msun (for M1 = {m1:.2f} Msun; sensitivity {v['companion_mass']['m2_sensitivity'][0]:.2f}-{v['companion_mass']['m2_sensitivity'][1]:.2f} Msun)")
print(f"AMRF = {v['companion_mass']['amrf']:.2f} vs MS-pair ceiling = {v['companion_mass']['ms_pair_ceiling']:.2f}")
vg = v["visibility_group_test"]
print(f"RVS Ca II triplet ({v['single_transit_test']['n_spectra']} spectra, {vg['groups']} groups): K_best = {vg['K_best']:+.0f} km/s (pred +{v['single_transit_test']['K_pred']:.1f}), grouped perm p = {vg['permutation_p']:.4f} (Bonferroni 7-target p = {vg['permutation_p']*7:.4f})")
print(f"GALEX: NUV = {v['galex_matches'][0]['NUV_ab']:.2f} +/- {v['galex_matches'][0]['NUV_error']:.2f} AB; FUV 95% upper limit > {v['galex_apertures'][1]['upper_ab_6arcsec']:.2f} AB")
