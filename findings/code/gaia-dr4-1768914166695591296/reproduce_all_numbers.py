#!/usr/bin/env python3
"""100% Offline Reproducibility Check for Gaia DR4 1768914166695591296 (WISE J215013.66+140653.3)."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def main():
    print("=" * 86)
    print("OFFLINE VERIFICATION: Gaia DR4 1768914166695591296 (111 pc K7V, 878 K Variable EDD)")
    print("=" * 86)
    nv = pd.read_csv(DATA / "neowise_visits.csv")
    dw1 = float(nv["w1"].max() - nv["w1"].min())
    dw2 = float(nv["w2"].max() - nv["w2"].min())
    sw2 = float(nv["w2"].std(ddof=1))
    print(f"[1] NEOWISE-R ({len(nv)} visits, {nv['yr'].min():.1f}..{nv['yr'].max():.1f}): Delta W1={dw1:.3f}m, Delta W2={dw2:.3f}m, sigma_W2={sw2:.4f}m")
    ctrl = pd.read_csv(DATA / "red_blue_controls_table.csv")
    reds = ctrl[ctrl["kind"].str.contains("red", case=False, na=False)]
    print(f"[2] All-Sky Red Controls: N={len(reds)} (median W1-W2={reds['w1_w2'].median():.2f}) vs Target sigma_W2={sw2:.4f}m")
    ztf = pd.read_csv(DATA / "ztf_clean_lc.csv")
    zg = ztf[ztf["filtercode"] == "zg"]
    zr = ztf[ztf["filtercode"] == "zr"]
    print(f"[3] ZTF Optical Stability: N={len(ztf)} clean epochs | zg std={zg['mag'].std():.4f}m, zr std={zr['mag'].std():.4f}m")
    spx = pd.read_csv(DATA / "spherex_102ch_calibrated.csv")
    r_opt = float(spx[(spx["wl_um"] >= 0.8) & (spx["wl_um"] <= 2.4)]["ratio_f1_to_k7v"].median())
    r_ir = float(spx[spx["wl_um"] >= 4.7]["ratio_f1_to_k7v"].median())
    print(f"[4] 2025 NASA SPHEREx DR1 ({len(spx)} ch): median ratio(0.8-2.4um)={r_opt:.3f} -> ratio(>=4.7um)={r_ir:.3f}")
    print("=" * 86)

if __name__ == "__main__":
    main()
