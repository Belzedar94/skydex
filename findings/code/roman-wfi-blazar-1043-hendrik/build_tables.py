#!/usr/bin/env python3
"""Rebuild lightcurve_blazar_1043_42467.csv, plot_points_blazar.json and
known_checks/blazar_catalog_lookups.json for 1043_42467 (stdlib only, offline).
Plot points come from lc_1043_42467.csv (dmag with per-point 1-sigma error).
Usage: python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py"""
import csv, json, os
from datetime import datetime
H = os.path.dirname(os.path.abspath(__file__))
bh = json.load(open(os.path.join(H, "raw_results/blackholes_result.json")))
blz = [c for c in bh["kandidaten"] if abs(c["ra"] - 294.79814) < 1e-4][0]
T0 = datetime(2026, 10, 18)
rows = []
for f, d in blz["mag"]["lichtkurve_delta_mag"].items():
    for t, dm in d.items():
        x = round((datetime.strptime(t, "%Y-%m-%d %H:%M") - T0).total_seconds() / 86400, 3)
        rows.append([f.upper(), t, x, dm])
with open(os.path.join(H, "lightcurve_blazar_1043_42467.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["filter", "utc", "days_since_2026-10-18", "delta_mag_vs_median_nucleus_r0.4arcsec"])
    w.writerows(sorted(rows))
plot = {}
for r in csv.DictReader(open(os.path.join(H, "lc_1043_42467.csv"))):
    x = round((datetime.strptime(r["datum_utc"], "%Y-%m-%d %H:%M") - T0).total_seconds() / 86400, 3)
    plot.setdefault(r["filter"], []).append([x, float(r["dmag_rel_median"]), float(r["dmag_fehler"])])
for v in plot.values():
    v.sort()
json.dump(plot, open(os.path.join(H, "plot_points_blazar.json"), "w"))
json.dump({"object": "1043_42467", "ra": blz["ra"], "dec": blz["dec"], "checked_2026-12-10": blz["bekannt"]},
          open(os.path.join(H, "known_checks/blazar_catalog_lookups.json"), "w"), indent=1, ensure_ascii=False)
print("ok:", len(rows), "light-curve rows,", sum(map(len, plot.values())), "plot points")
