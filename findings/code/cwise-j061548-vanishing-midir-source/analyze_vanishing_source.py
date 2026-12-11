"""Reproduce the calibrated 2010-2024 vanishing W1/W2 decay curve and 2010 4-band SED of CWISE J061548.83+163513.3."""

from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    frames = list(csv.DictReader((HERE / "allsky_2010_4band_exposures.csv").open()))
    w1 = sorted(float(r["w1"]) for r in frames)
    w2 = sorted(float(r["w2"]) for r in frames)
    w3 = sorted(float(r["w3"]) for r in frames)
    w4 = sorted(float(r["w4"]) for r in frames)
    med = lambda a: 0.5 * (a[len(a) // 2 - 1] + a[len(a) // 2]) if len(a) % 2 == 0 else a[len(a) // 2]
    m1, m2, m3, m4 = med(w1), med(w2), med(w3), med(w4)
    f1, f4 = 309.54 * 10 ** (-0.4 * m1), 8.36 * 10 ** (-0.4 * m4)
    alpha = (math.log10(f4 / 22.09) - math.log10(f1 / 3.35)) / (math.log10(22.09) - math.log10(3.35))
    print(f"2010 March 4-band WISE median SED (n={len(frames)}): W1={m1:.3f}, W2={m2:.3f}, W3={m3:.3f}, W4={m4:.3f}, alpha(3.4-22)={alpha:+.2f}")

    print("\nTemplate-subtracted unWISE W2 light curve (relative to 2021-2024 baseline):")
    for r in csv.DictReader((HERE / "template_diff_lightcurve.csv").open()):
        val = f"{float(r['w2_mag']):.3f} +/- {float(r['w2_err']):.3f}" if r["w2_mag"] else f">{float(r['w2_lim3']):.2f} (3-sigma lim)"
        print(f"  {r['epoch']:9s}: dF={float(r['df_target']):+8.1f} +/- {float(r['err_target']):5.1f} (SNR={float(r['snr_target']):+5.1f})  W2={val}")


if __name__ == "__main__":
    main()
