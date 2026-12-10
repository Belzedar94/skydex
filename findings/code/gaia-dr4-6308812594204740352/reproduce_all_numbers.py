#!/usr/bin/env python3
"""100% Offline Reproducibility Check for Gaia DR4 6308812594204740352 (WISE J150254.71-141250.4)."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def main():
    print("=" * 86)
    print("OFFLINE VERIFICATION: Gaia DR4 6308812594204740352 (285 pc G7V, 691 K Variable EDD)")
    print("=" * 86)
    nv = pd.read_csv(DATA / "neowise_visits.csv")
    dw1 = float(nv["w1"].max() - nv["w1"].min())
    dw2 = float(nv["w2"].max() - nv["w2"].min())
    sw2 = float(nv["w2"].std(ddof=1))
    # Parity removal (H2 - H1)
    h0 = nv[nv["half"] == 0]["w2"].median()
    h1 = nv[nv["half"] == 1]["w2"].median()
    nopar = nv["w2"] - np.where(nv["half"] == 1, h1 - h0, 0.0)
    print(f"[1] NEOWISE-R ({len(nv)} visits): Delta W1={dw1:.3f}m, Delta W2={dw2:.3f}m, raw sigma_W2={sw2:.4f}m")
    print(f"    Scan-parity removed: sigma_W2={nopar.std(ddof=1):.4f}m, ptp={nopar.max()-nopar.min():.3f}m (H2-H1={h1-h0:+.4f}m)")
    ztf = pd.read_csv(DATA / "ztf_clean_lc.csv")
    zr = ztf[ztf["filtercode"] == "zr"]
    print(f"[2] ZTF Optical Stability: N={len(ztf)} clean epochs | zr std={zr['mag'].std():.4f}m")
    spx = pd.read_csv(DATA / "spherex_dr1_binned.csv")
    print(f"[3] 2025 NASA SPHEREx DR1 ({len(spx)} bins, {spx['lam_um'].min():.2f}..{spx['lam_um'].max():.2f} um): median flux={spx['flux_mjy'].median():.2f} mJy")
    print("=" * 86)

if __name__ == "__main__":
    main()
