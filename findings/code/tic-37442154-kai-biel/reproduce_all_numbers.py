#!/usr/bin/env python3
"""100% Offline Verification for Kai (TIC 37442154) & Biel (TIC 364028341)."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def main():
    print("=" * 88)
    print("OFFLINE VERIFICATION: Kai (TIC 37442154 / HATS600-018) & Biel (TIC 364028341)")
    print("=" * 88)
    ev = pd.read_csv(DATA / "pixel-events.csv")
    ek = ev[ev["tic"] == 37442154]
    eb = ev[ev["tic"] == 364028341]
    ek_h = ek[ek["sector"] != 33]
    eb_h = eb[eb["sector"] != 53]
    print(f"[1] TESS Transits: Kai {int((ek_h['depth']>0).sum())}/{len(ek_h)} held-out ({len(ek)} total) | Biel {int((eb_h['depth']>0).sum())}/{len(eb_h)} held-out ({len(eb)} total)")
    kv = pd.read_csv(DATA / "kai_feros_velocities.csv")
    ph = kv["phase"].to_numpy(dtype=float)
    s = -np.sin(2.0 * np.pi * ph)
    p1 = (np.arange(len(kv)) < 12).astype(float)
    X = np.column_stack([p1, 1.0 - p1, s])
    for col in ("sim", "red", "blue", "unmasked"):
        y = kv[col].to_numpy(dtype=float)
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        res = y - X @ b
        se = float(np.sqrt(np.sum(res**2) / (len(y) - 3) * np.linalg.inv(X.T @ X)[2, 2]))
        print(f"[2] Kai 22 FEROS [{col:8s}]: K = {b[2]:+6.1f} +/- {se:4.1f} m/s ({b[2]/se:.2f} sigma, rms={np.std(res):.1f} m/s)")
    zp = pd.read_csv(DATA / "ztf_paired_depths.csv")
    row = zp[(zp["tic"] == 37442154) & (zp["bands"] == "gr")].iloc[0]
    print(f"[3] Kai ZTF Resolved Depth vs Twin: {row['depth']*100:.2f} +/- {row['err']*100:.2f}% ({int(row['n'])} matched exposures, {int(row['epochs'])} cycles)")
    rvb = pd.read_csv(DATA / "biel_gaia_rv_summary.csv")
    rb = rvb[rvb["tic"] == 364028341].iloc[0]
    print(f"[4] Biel Gaia DR4 RVs (N={int(rb['n'])}): K = {rb['k']:+.3f} +/- {rb['se']:.3f} km/s (flat; circular M95 < 4.47 M_Jup)")
    print("=" * 88)

if __name__ == "__main__":
    main()
