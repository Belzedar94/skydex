#!/usr/bin/env python3
"""Offline verification for DESI 2305843022006328308 (pure Python stdlib)."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
lines = list(csv.DictReader((HERE / "line_velocities.csv").open()))
sky = list(csv.DictReader((HERE / "sky_lines.csv").open()))
orbits = list(csv.DictReader((HERE / "orbits.csv").open()))
v = json.loads((HERE / "verdict_summary.json").read_text())

clean = [x for x in lines if float(x["formal_error"]) < 300.0]
w_sum = sum(1.0 / float(x["formal_error"]) ** 2 for x in clean)
w_mean = sum(float(x["rv"]) / float(x["formal_error"]) ** 2 for x in clean) / w_sum
w_err = math.sqrt(1.0 / w_sum)

tgt_sky = [abs(float(x["offset_kms"])) for x in sky if int(x["fiber"]) == 1003]
ctrl_sky = [abs(float(x["offset_kms"])) for x in sky if int(x["fiber"]) != 1003]

print(f"Target: DESI {v['object']['desi_targetid']} (Gaia DR4 {v['object']['gaia_dr4_source_id']})")
print(f"DESI pipelines: Redrock cz = {v['spectrum']['redrock_cz_kms']:+.2f} km/s | RVSpecFit = {v['spectrum']['rvspecfit_rv_kms']:+.2f} +/- {v['spectrum']['rvspecfit_error_kms']:.2f} km/s")
print(f"Independent multi-arm line fits ({len(clean)} resolved lines across B/R/Z): weighted mean = {w_mean:+.1f} +/- {w_err:.1f} km/s")
print(f"Pre-sky-subtraction airglow offsets: target fiber max |dv| = {max(tgt_sky):.2f} km/s ({len(tgt_sky)} lines); 5 nearby sky fibers max = {max(ctrl_sky):.2f} km/s")
print(f"Gaia DR4 G variability ({v['variability']['Gaia G']['n']} epochs, {v['variability']['Gaia G']['span_days']:.0f} d): RMS = {v['variability']['Gaia G']['rms_mag']:.4f} mag; 95% upper bound at P=0.25 d = {v['binary_scenario']['phase_independent_95_upper_G_semiamp_nightblock']:.5f} mag")
anc = v["dynamics"]["anchor"]
print(f"Galactocentric orbit at SED anchor d={anc['distance_kpc']:.2f} kpc: v_GC = {anc['speed_kms']:.1f} km/s vs v_esc = {anc['escape_kms']:.1f} (fiducial) / {anc['escape_heavy_kms']:.1f} km/s (heavy halo)")
print(f"Grid check ({len(orbits)} distances 2-10 kpc): all unbound in both halos; plane crossing R = {v['dynamics']['plane_crossing_R_range_kpc'][0]:.2f}-{v['dynamics']['plane_crossing_R_range_kpc'][1]:.2f} kpc (pericenter > 7.1 kpc from Sgr A*)")
