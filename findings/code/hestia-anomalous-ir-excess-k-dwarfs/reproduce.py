"""Recompute the numbers quoted for Project Hestia from the attached tables (no network).

hestia1_ztf_clean.csv : ZTF DR light curve of Hestia-1 (catflags == 0 only), columns mjd, mag, magerr, filtercode.
hestia2_spherex_ratio.csv : SPHEREx DR1+QR3 forced-photometry spectrum of Hestia-2 divided by a colour-matched
photospheric template built from control stars run through the same pipeline, normalised at 0.9-1.6 um.
"""
from pathlib import Path
import csv
import statistics as st

HERE = Path(__file__).parent


def read(name):
    with open(HERE / name) as f:
        return list(csv.DictReader(f))


lc = read("hestia1_ztf_clean.csv")
for band in ("zg", "zr"):
    m = sorted(float(r["mag"]) for r in lc if r["filtercode"] == band)
    print(f"Hestia-1 ZTF {band}: n={len(m)} median={st.median(m):.2f} brightest={m[0]:.2f} faintest={m[-1]:.2f} "
          f"depth(faintest-median)={m[-1]-st.median(m):.2f} mag")

sp = read("hestia2_spherex_ratio.csv")
for lo, hi in ((0.9, 1.6), (3.3, 3.7), (4.3, 4.7), (4.8, 5.05)):
    v = [float(r["R"]) for r in sp if lo <= float(r["lam"]) <= hi]
    print(f"Hestia-2 SPHEREx ratio {lo}-{hi} um: median {st.median(v):.2f} (n={len(v)})")
