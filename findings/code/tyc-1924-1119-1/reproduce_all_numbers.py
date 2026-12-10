#!/usr/bin/env python3
"""100% Offline Verification for TYC 1924-1119-1 (TIC 393741761 / Gaia DR4 878865864858858752)."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent

def main():
    print("=" * 86)
    print("OFFLINE VERIFICATION: TYC 1924-1119-1 (200 pc Sun-Like Star · 284-430 K Excess)")
    print("=" * 86)
    sf = pd.read_csv(DATA / "stellar_fits.csv")
    s1 = sf[sf["case"] == "single"]
    w3 = s1[s1["band"] == "W3"]["obs"].iloc[0]
    w4 = s1[s1["band"] == "W4"]["obs"].iloc[0]
    s49 = s1[s1["band"] == "SPX4.8"]["obs"].iloc[0]
    print(f"[1] Observed/Photosphere Ratios: W3={w3:.3f}x, W4={w4:.3f}x, SPHEREx 4.90um={s49:.3f}x (WISE pred: 1.235x)")
    sm = pd.read_csv(DATA / "stellar_models.csv")
    for _, r in sm[sm["case"].isin(["star", "300K", "single"])].iterrows():
        print(f"[2] Model {r['case']:8s}: chi2={r['chi2']:6.2f} / dof={int(r['dof'])}")
    rv = pd.read_csv(DATA / "gaia_dr4_rv_summary.csv").iloc[0]
    print(f"[3] Gaia DR4 RVs: N={int(rv['n'])} over {rv['days']:.0f} d, mean={rv['mu']:.2f}+/-{rv['error']:.2f} km/s, p={rv['p']:.2f} (flat)")
    off = pd.read_csv(DATA / "allwise_w3_offsets.csv")
    r_off = np.hypot(off["east"], off["north"])
    print(f"[4] Control-Registered W3 Offsets ({len(off)} frames): median={np.median(r_off):.3f} arcsec (range {r_off.min():.3f}..{r_off.max():.3f} arcsec)")
    print("=" * 86)

if __name__ == "__main__":
    main()
