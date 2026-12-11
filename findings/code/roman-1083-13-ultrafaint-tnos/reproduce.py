#!/usr/bin/env python3
"""Offline reproduction for roman-1083-13-ultrafaint-tnos (zero network calls)."""
from pathlib import Path
import math
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    novel = pd.read_csv(HERE / "ROMAN_ALL18_NOVEL_CATALOG.csv")
    full = pd.read_csv(HERE / "ROMAN_ALL18_FULL_AUDIT.csv")
    ast = pd.read_csv(HERE / "roman_13_novel_astrometry.csv")
    inj1 = pd.read_csv(HERE / "wfi01_injection_recovery.csv")
    inj8 = pd.read_csv(HERE / "wfi08_injection_recovery.csv")
    ades_lines = [
        ln for ln in (HERE / "NMSR_ALL13_ades.psv").read_text(encoding="utf-8").splitlines()
        if ln.startswith("NMSR")
    ]

    assert len(full) == 46
    assert int((~full["novel_vs_all_prior"]).sum()) == 33
    assert int(full["novel_vs_all_prior"].sum()) == 13 and len(novel) == 13
    assert int(inj1["recovered"].sum()) == 10 and int(inj8["recovered"].sum()) == 10
    assert len(ades_lines) == len(ast) == 66

    tier_a = novel[novel["tier_class"].str.startswith("Tier A")]
    tier_b = novel[novel["tier_class"].str.startswith("Tier B")]
    tier_c = novel[novel["tier_class"].str.startswith("Tier C")]
    assert len(tier_a) == 8 and len(tier_b) == 2 and len(tier_c) == 3

    area_deg2 = 0.10468 + 0.16347
    ul95 = 2.99573 / area_deg2
    print(f"18/18 SCAs ({area_deg2:.5f} deg^2) | Blind Sednoid gate: 20/20 | 95% CL limit: <{ul95:.2f} deg^-2")
    print(f"Confirmed: 46 total (33 prior <=0.1\", 13 novel: {len(tier_a)} Tier-A L2-TNOs, {len(tier_b)} Tier-B, {len(tier_c)} Tier-C)")
    for _, r in novel.iterrows():
        sub = ast[ast["designation"] == r["designation"]]
        t_hr = (sub["mjd"].to_numpy(float) - sub["mjd"].to_numpy(float).mean()) * 24.0
        dec0 = math.radians(float(sub["dec_deg"].mean()))
        x = (sub["ra_deg"].to_numpy(float) - sub["ra_deg"].mean()) * math.cos(dec0) * 3600.0
        y = (sub["dec_deg"].to_numpy(float) - sub["dec_deg"].mean()) * 3600.0
        vx, ax = np.polyfit(t_hr, x, 1)
        vy, ay = np.polyfit(t_hr, y, 1)
        rms_mas = float(np.sqrt(np.mean((x - (vx * t_hr + ax))**2 + (y - (vy * t_hr + ay))**2)) * 1000.0)
        dchi2 = f"{r['dchi2_in_minus_out']:+6.1f}" if pd.notna(r["dchi2_in_minus_out"]) else "   N/A"
        print(f"  {r['designation']} ({r['detector']}) F146={r['f146_mag']:.2f} r_out={r['r_outer_au']:4.1f} AU dchi2={dchi2} ep={len(sub)} rms={rms_mas:4.1f} mas")
    print("PASS")


if __name__ == "__main__":
    main()
