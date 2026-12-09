#!/usr/bin/env python3
"""Offline verification for CWISE J021322.97+383204.1 (pure Python stdlib)."""
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ua = json.loads((HERE / "uhs_astrometry.json").read_text())
um = json.loads((HERE / "unwise_models.json").read_text())
ch = json.loads((HERE / "characterization.json").read_text())

j = ua["epochs"]["J"]
h = ua["epochs"]["H"]
dt = h["epoch"] - j["epoch"]
cosd = math.cos(math.radians(0.5 * (j["dec"] + h["dec"])))
dE = (h["ra"] - j["ra"]) * 3600.0 * cosd
dN = (h["dec"] - j["dec"]) * 3600.0
disp = math.hypot(dE, dN)
pmE, pmN = dE / dt, dN / dt
pm_tot = disp / dt
pm_err = ua["uhs_only_pm"]["pm_err_per_axis"]
disp_sig = disp / (pm_err * dt)

print(f"Target: CWISE J021322.97+383204.1")
print(f"UHS J ({j['epoch']:.3f}): RA={j['ra']:.7f}, Dec={j['dec']:.7f}, J={j['mag']:.2f} +/- {j['magerr']:.2f} ({j['n_frames']} pawprints)")
print(f"UHS H ({h['epoch']:.3f}): RA={h['ra']:.7f}, Dec={h['dec']:.7f}, H={h['mag']:.2f} +/- {h['magerr']:.2f} ({h['n_frames']} pawprints)")
print(f"Baseline: {dt:.4f} yr | Displacement: {disp:.3f} arcsec ({disp_sig:.1f} sigma)")
print(f"UHS-only PM: mu_alpha* = {pmE:+.3f}, mu_delta = {pmN:+.3f} (+/- {pm_err:.3f} arcsec/yr), total = {pm_tot:.3f} arcsec/yr")
print(f"Cross-emptiness: J-pos in H frames nearest={ua['cross_emptiness']['Jpos_in_Hframes']['nearest_sep_arcsec']:.2f} arcsec; H-pos in J frames nearest={ua['cross_emptiness']['Hpos_in_Jframes']['nearest_sep_arcsec']:.2f} arcsec")

print("\nunWISE W2 scene models (24 visits, N=1104 pixels):")
for name, m in um["W2"]["models"].items():
    print(f"  {name:30s} chi2={m['chi2']:7.2f}  dChi2={m['dChi2_vs_B_static']:+7.2f}  dBIC={m['dBIC_vs_B_static']:+7.2f}")

d_pc = ch["distance_pc"]["SpT->M_ch2"]
vt = ch["vtan_kms"]
teff = ch["teff_from_spt"]
print(f"\nPhotometric characterization (Kirkpatrick+2021):")
print(f"  SpT = {ch['spt_adopted']['label']} ({ch['spt_adopted']['label_range']})")
print(f"  Teff = {teff['median']:.0f} K (68%: {teff['lo']:.0f}-{teff['hi']:.0f} K)")
print(f"  Distance = {d_pc['median']:.1f} pc ({d_pc['lo']:.1f}-{d_pc['hi']:.1f} pc) = {d_pc['median']*3.26156:.0f} ly")
print(f"  v_tan = {vt['median']:.0f} km/s (68%: {vt['lo']:.0f}-{vt['hi']:.0f} km/s)")
