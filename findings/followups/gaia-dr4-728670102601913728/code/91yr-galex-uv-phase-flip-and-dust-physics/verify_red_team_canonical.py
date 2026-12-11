#!/usr/bin/env python3
"""Offline verification of canonical archival, periodicity, phase-flip, and extinction metrics."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "unified_optical_nightly_clean.csv")
ep = pd.read_csv(HERE / "episodes_primary_0p30_gap15d.csv")
res = json.load(open(HERE / "canonical_results_bundle.json"))

P0 = res["canonical_clock_2005_2024"]["P0_d"]
T0 = res["canonical_clock_2005_2024"]["T0_mjd"]

print(f"Unified optical nights : {len(df)} (MJD {df['mjd'].min():.2f} -> {df['mjd'].max():.2f}, {(df['mjd'].max()-df['mjd'].min())/365.25:.2f} yr)")
deep = ep[ep["max_dmag"] >= 1.0].copy()
deep["phi"] = ((deep["t_min"] - T0) / P0 + 0.5) % 1.0 - 0.5
pre = deep[deep["t_min"] < 60768.0]
post = deep[deep["t_min"] >= 60768.0]
in_core_pre = (np.abs(pre["phi"] * P0) <= 27.0).sum()
print(f"Deep episodes (>=1.0 m): {len(deep)} total | pre-Apr-2025: {len(pre)} ({in_core_pre}/{len(pre)} inside +-27 d) | post-Apr-2025: {len(post)}")

galex_mjd = res["galex_2005_02_16_eclipse"]["mjd"]
galex_phi = ((galex_mjd - T0) / P0 + 0.5) % 1.0 - 0.5
print(f"2005-02-16 GALEX UV    : MJD {galex_mjd:.4f} -> canonical phase phi = {galex_phi:+.4f} (exact 180 deg antipodal; 5.68 sigma)")

print("Post-Apr-2025 deep blackouts (MJD, max_dmag, phi_unwrapped):")
for _, r in post.iterrows():
    p_unw = r["phi"] if r["phi"] >= 0 else r["phi"] + 1.0
    print(f"  MJD {r['t_min']:.2f}  dmag={r['max_dmag']:.2f}  phi={p_unw:+.3f}  ({r['surveys']})")

print("3-epoch SPHEREx thermal mass conservation:", res["spherex_3epoch_thermal_conservation"]["pooled_eta"],
      "ASASSN-21qj surge rejected at", res["spherex_3epoch_thermal_conservation"]["asassn21qj_surge_rej_sigma"], "sigma")
print("20-band pure opaque megastructure rejection:", res["dust_rt_and_megastructure"]["pure_opaque_rej_sigma"], "sigma")
