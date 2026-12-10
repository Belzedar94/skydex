#!/usr/bin/env python3
"""100% Offline Verification for TIC 146909530 (Gaia DR4 2947636987257718400)."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def main():
    print("=" * 86)
    print("OFFLINE VERIFICATION: TIC 146909530 (82.3 pc · Simultaneous Optical/IR Reversals)")
    print("=" * 86)
    rep = pd.read_csv(DATA / "repeats.csv")
    disj = rep[rep["keep"] == 1]
    opp = disj[(disj["smag"] * disj["lmag"]) < 0]
    print(f"[1] SPHEREx Repeat Pairs: {len(rep)} total, {len(disj)} disjoint, {len(opp)} opposite-sign")
    for name, idx in [("Pair A", 0), ("Pair B", 1), ("Pair C", 2)]:
        r = rep.iloc[idx]
        print(f"    {name}: {r['wave']:.4f}um -> {r['sflux']:.3f}x ({(r['sflux']-1)*100:+.1f}%) | {r['long']:.4f}um -> {r['lflux']:.3f}x ({(r['lflux']-1)*100:+.1f}%) | ctrl=({r['sref']:.3f}, {r['lref']:.3f})")
    chk = pd.read_csv(DATA / "checks.csv")
    robust = chk[(chk["keep"] == 1) & (chk["opposite"] == 1)]
    print(f"[2] 5-Method Robust Opposite-Sign Disjoint Pairs (>=10% in both channels): {len(robust)}")
    print(f"[3] Max target centroid shift in Pairs A/B/C: {chk.iloc[:3][['soff','loff']].to_numpy().max():.4f} px")
    print("=" * 86)

if __name__ == "__main__":
    main()
