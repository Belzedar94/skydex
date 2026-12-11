"""Reproduce every light-curve amplitude, von Neumann eta, SED slope, and control metric for the 6 outer-GP YSOs."""

from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    cat = list(csv.DictReader((HERE / "catalog.csv").open()))
    lcs: dict[str, list[dict[str, str]]] = {}
    for row in csv.DictReader((HERE / "visit_lightcurves.csv").open()):
        lcs.setdefault(row["designation"], []).append(row)

    print("=== 6 Uncatalogued Outer Galactic Plane Eruptive & Fading Embedded YSOs ===")
    for r in cat:
        desig = r["designation"]
        vis = sorted(lcs[desig], key=lambda x: float(x["mjd"]))
        w2s = [float(v["w2_med"]) for v in vis]
        nw = [float(v["w2_med"]) for v in vis if v["survey"] == "NEOWISE_R"]
        amp = max(w2s) - min(w2s)
        mean_nw = sum(nw) / len(nw)
        eta = sum((nw[i + 1] - nw[i]) ** 2 for i in range(len(nw) - 1)) / max(1e-6, sum((x - mean_nw) ** 2 for x in nw))
        print(
            f"  WISEA {desig} ({r['sed_class']:13s}) | l={float(r['l_deg']):6.2f}° b={float(r['b_deg']):+5.2f}° "
            f"| visits={len(vis):2d} | W2={min(w2s):5.2f}..{max(w2s):5.2f} (amp={amp:.2f} mag) "
            f"| eta={eta:.3f} | alpha={r['alpha_34_22']} | nbr_sig={r['nbr_sigma']}σ | diff_sep={r['fits_diff_sep_as']} arcsec"
        )


if __name__ == "__main__":
    main()
