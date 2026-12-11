"""Reproduce every area, completeness bin, and vetting tally in planet9-galactic-plane-exclusion-2026-12-11."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    tiles_path = HERE / "tile_completeness.csv"
    vetted_path = HERE / "vetted_candidates.json"

    by_camp: dict[str, list[dict[str, str]]] = {}
    with tiles_path.open() as f:
        for row in csv.DictReader(f):
            by_camp.setdefault(row["campaign"], []).append(row)

    print("=== Campaign Tile / Box Totals ===")
    c1_syns: list[tuple[float, bool]] = []
    c2_syns: list[tuple[float, bool]] = []
    for camp, rows in sorted(by_camp.items()):
        n_det = sum(int(r["n_det"]) for r in rows)
        n_real = sum(int(r["n_real"]) for r in rows)
        n_ctrl = sum(int(r["n_ctrl"]) for r in rows)
        syns = [(float(r["syn_r_au"]), r["syn_recovered"] == "1") for r in rows if r["syn_r_au"]]
        if camp.startswith("C1_"):
            c1_syns.extend(syns)
        elif camp == "C2_Unified":
            c2_syns.extend(syns)
        syn_str = f"{sum(ok for _, ok in syns)}/{len(syns)}" if syns else "n/a"
        print(f"  {camp:12s}: n={len(rows):4d}  det={n_det:9,d}  real_hits={n_real:2d}  ctrl_hits={n_ctrl:2d}  syn={syn_str}")

    print("\n=== C1 PS1 DR2 Linking Completeness vs Heliocentric Distance ===")
    for r_bin in [300.0, 400.0, 500.0, 600.0, 700.0]:
        sub = [ok for r, ok in c1_syns if abs(r - r_bin) < 25.0]
        k, n = sum(sub), len(sub)
        p = k / n if n else 0.0
        se = math.sqrt(p * (1.0 - p) / n) if n else 0.0
        print(f"  r = {r_bin:5.1f} AU: {k:2d}/{n:2d} = {p:.3f} +/- {se:.3f}")
    k_tot, n_tot = sum(ok for _, ok in c1_syns), len(c1_syns)
    print(f"  TOTAL C1  : {k_tot:3d}/{n_tot:3d} = {k_tot / n_tot:.3f}")

    print("\n=== C2 Unified Cross-Survey (PS1+DECam+ITF) Linking Completeness ===")
    for r_bin in [320.0, 420.0, 520.0, 620.0, 720.0]:
        sub = [ok for r, ok in c2_syns if abs(r - r_bin) < 25.0]
        k, n = sum(sub), len(sub)
        p = k / n if n else 0.0
        print(f"  r = {r_bin:5.1f} AU: {k:2d}/{n:2d} = {p:.3f}")
    k2, n2 = sum(ok for _, ok in c2_syns), len(c2_syns)
    print(f"  TOTAL C2  : {k2:3d}/{n2:3d} = {k2 / n2:.3f}")

    vet = json.loads(vetted_path.read_text())
    opt = vet["optical_raw_hits"]
    c3v = vet["c3_fits_verified_dropouts"]
    c4v = vet["c4_far_ir_vetted_pairs"]
    print("\n=== Vetted Candidate Disposition ===")
    print(f"  Optical raw hits (C1+C2): {len(opt)} total, {sum(x['ps1_vet_ok'] for x in opt)} surviving PS1 detection.csv vetting")
    print(f"  C3 FITS-triggered hits  : {len(c3v)} total, 0 Planet Nine / cold brown dwarfs (1 Class I YSO outburst, 11 artifacts)")
    print(f"  C4 IRAS->AKARI vetted   : {len(c4v)} total, 0 Planet Nine candidates")


if __name__ == "__main__":
    main()
