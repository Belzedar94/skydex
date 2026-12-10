#!/usr/bin/env python3
"""100% Offline Verification for HD 150698 & HD 326267 Close Stellar Flyby (-198 kyr)."""
import math
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def to_xv(row):
    ra_r, dec_r = math.radians(row["ra"]), math.radians(row["dec"])
    d_pc = 1000.0 / float(row["parallax"])
    k = 4.740470463533348
    r_hat = np.array([math.cos(dec_r)*math.cos(ra_r), math.cos(dec_r)*math.sin(ra_r), math.sin(dec_r)])
    e_ra = np.array([-math.sin(ra_r), math.cos(ra_r), 0.0])
    e_dec = np.array([-math.sin(dec_r)*math.cos(ra_r), -math.sin(dec_r)*math.sin(ra_r), math.cos(dec_r)])
    pos = d_pc * r_hat
    vel_k = float(row["radial_velocity"]) * r_hat + (k * float(row["pmra"]) * d_pc / 1000.0) * e_ra + (k * float(row["pmdec"]) * d_pc / 1000.0) * e_dec
    return pos, vel_k, vel_k * 1.022712165e-6

def main():
    print("=" * 86)
    print("OFFLINE VERIFICATION: HD 150698 (HIP 81910) & HD 326267 (HIP 82434) Flyby")
    print("=" * 86)
    g4 = pd.read_csv(DATA / "gaia4.csv")
    rA = g4[g4["source_id"] == 6034115964943993472].iloc[0]
    rC = g4[g4["source_id"] == 5964441012608792192].iloc[0]
    pA, vAk, vA = to_xv(rA)
    pC, vCk, vC = to_xv(rC)
    dr, dv = pC - pA, vC - vA
    t_star = -float(np.dot(dr, dv) / np.dot(dv, dv))
    d_min = float(np.linalg.norm(dr + t_star * dv))
    print(f"[1] Gaia DR4 6D Current Separation: {np.linalg.norm(dr):.3f} pc | v_rel = {np.linalg.norm(vCk - vAk):.2f} km/s")
    print(f"[2] Rectilinear Closest Approach:   t = {t_star/1000:.2f} kyr | d_min = {d_min:.4f} pc ({d_min*206265:,.0f} AU)")
    sc = pd.read_csv(DATA / "scenarios.csv")
    sub = sc[(sc["target"] == "A") & (sc["subset"] == "all")]
    print(f"[3] Monte Carlo Scenarios (N={len(sub)}): median d_min = {sub['d_pc_median'].min():.3f}..{sub['d_pc_median'].max():.3f} pc, epoch = -{sub['time_kyr_median'].median():.2f} kyr")
    tb = pd.read_csv(DATA / "three-body.csv")
    print(f"[4] DOP853 3-Body Integrator Check ({len(tb)} runs): max diff = {tb['diff_au'].max():.3f} AU")
    print("=" * 86)

if __name__ == "__main__":
    main()
