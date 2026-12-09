#!/usr/bin/env python3
"""Re-derive the numbers quoted for TIC 451641911.01 and TIC 26432942.01 from the files in this folder.

Standard library only, no downloads:  python3 verify.py

1. Verifies the SHA-256 receipt of the pre-registration document.
2. Re-applies the pre-registered rule to the never-used 2026 light curve of TIC 451641911.
3. Recomputes the in-transit depth of both candidates from the folded search photometry.
4. Rebuilds the binned points plotted on the Skydex page.
"""
import csv
import hashlib
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))


def path(name):
    return os.path.join(HERE, name)


def read_csv(name):
    with open(path(name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def box_depth(points):
    """Weighted mean depth (ppm) of (flux, err) points against the detrended baseline of 1."""
    w = [1.0 / e ** 2 for _, e in points]
    mean = sum(wi * f for wi, (f, _) in zip(w, points)) / sum(w)
    return (1.0 - mean) * 1e6, 1e6 / math.sqrt(sum(w))


def phase_dist(t, period, t0):
    """Signed time (days) from the nearest predicted mid-transit."""
    return (t - t0 + 0.5 * period) % period - 0.5 * period


print("== 1. Pre-registration receipt")
want = open(path("preregistration_2026.sha256"), encoding="utf-8").read().split()[0]
got = hashlib.sha256(open(path("preregistration_2026.md"), "rb").read()).hexdigest()
print("   sha256(preregistration_2026.md) =", got)
print("   matches recorded hash:", got == want)
assert got == want, "pre-registration document does not match its recorded hash"

print("\n== 2. Pre-registered test on never-used 2026 data (TIC 451641911, QLP sectors 99-100)")
reg = json.load(open(path("preregistration_2026.json"), encoding="utf-8"))["stars"]["451641911"]
P, T14 = reg["P"], reg["T14_h"] / 24.0
lc = [(float(r["time_btjd"]), float(r["flux_detrended"]), float(r["flux_err"])) for r in read_csv("TIC451641911_2026_blind_test_lightcurve.csv")]
expected_n = T14 / (10.0 / 1440.0)
covered, in_transit = [], set()
for pr in reg["predictions"]:
    idx = [i for i, (t, _, _) in enumerate(lc) if abs(t - pr["t_btjd"]) < T14 / 2]
    if len(idx) >= 0.5 * expected_n:          # rule 3: a transit counts if >= 50% of its points exist
        covered.append(pr["t_btjd"])
        in_transit.update(idx)
depth, err = box_depth([(lc[i][1], lc[i][2]) for i in sorted(in_transit)])
snr = depth / err
print(f"   {len(covered)} of {len(reg['predictions'])} predicted transits covered")
print(f"   depth at the predicted times: {depth:.1f} +/- {err:.1f} ppm  (S/N {snr:.2f}; expected ~{reg['expected_depth_ppm']} ppm)")
rng = random.Random(2026)                     # same test as rule 4, different random stream than the original run
null = []
for _ in range(2000):
    t0 = covered[0] + rng.uniform(T14, P - T14)
    sel = [(f, e) for t, f, e in lc if abs(phase_dist(t, P, t0)) < T14 / 2]
    if len(sel) >= 3:
        d, e = box_depth(sel)
        null.append(d / e)
p = (sum(1 for x in null if x >= snr) + 1) / (len(null) + 1)
print(f"   random-phase null: p = {p:.4f} (strongest of {len(null)} null S/N = {max(null):.2f})")
print("   verdict by the pre-registered rule:", "PASS" if (snr >= 3 and p < 0.01 and len(covered) >= 2) else "not PASS")

print("\n== 3. In-transit depth in the search photometry")
cat = {r["tic"]: r for r in read_csv("catalog.csv")}
folded = {}
for tic in ("451641911", "26432942"):
    rows = [(float(r["hours_from_midtransit"]), float(r["flux_detrended"]), float(r["flux_err"])) for r in read_csv(f"TIC{tic}_folded_near_transit.csv")]
    folded[tic] = rows
    t14 = float(cat[tic]["t14_h"])
    d, e = box_depth([(f, s) for x, f, s in rows if abs(x) < t14 / 2])
    print(f"   TIC {tic}: P = {float(cat[tic]['period_d']):.6f} d, T14 = {t14:.2f} h, {len(rows)} points within 5 h; "
          f"mean depth inside T14: {d:.0f} +/- {e:.0f} ppm")
print("   (the limb-darkened fit depths in the entry, ~611 and ~701 ppm, are mid-transit depths and are slightly larger)")


def binned(rows, width_h, lim_h=5.0):
    out, n = [], int(round(2 * lim_h / width_h))
    for k in range(n):
        a, b = -lim_h + k * width_h, -lim_h + (k + 1) * width_h
        sel = [(f, s) for x, f, s in rows if a <= x < b]
        if len(sel) < 3:
            continue
        d, e = box_depth(sel)
        out.append((0.5 * (a + b), -d, e, len(sel)))
    return out


print("\n== 4. Binned points plotted on the Skydex page  (hours from mid-transit, ppm, +/- ppm, n)")
t0_fit = float(cat["451641911"]["t0_bjd_tdb"]) - 2457000.0
blind = [(phase_dist(t, P, t0_fit) * 24.0, f, e) for t, f, e in lc]
for label, rows, width in (("TIC 451641911 search data, 20-min bins", folded["451641911"], 20 / 60.0),
                           ("TIC 451641911 never-used 2026 data, 30-min bins", [r for r in blind if abs(r[0]) < 5.0], 0.5),
                           ("TIC 26432942 search data, 30-min bins", folded["26432942"], 0.5)):
    print("  ", label)
    for x, y, e, n in binned(rows, width):
        print(f"      {x:+.4f}  {y:+8.1f}  {e:6.1f}  {n}")
