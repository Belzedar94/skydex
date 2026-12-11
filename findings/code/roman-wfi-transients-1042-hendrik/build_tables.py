#!/usr/bin/env python3
"""Rebuild catalog.csv, lightcurves_1042_f062.csv and plot_points_1042.json for the
programme-1042 transients S02, S03 (lead), T05 from raw_results/ (stdlib only, offline).
Light curve = F062 difference flux (uJy, relative to each slot's reference epochs),
averaged per visit day over all exposures/pointings covering the source;
error = sqrt(sum sigma_i^2)/n.
Usage: python3 findings/code/roman-wfi-transients-1042-hendrik/build_tables.py"""
import csv, json, os, math
from datetime import datetime
H = os.path.dirname(os.path.abspath(__file__))
nf = json.load(open(os.path.join(H, "raw_results/new_fields_result.json")))
T0 = datetime(2026, 10, 24)
NAMES = ["S03", "S02", "T05"]
lcrows, plot = [], {}
for n in NAMES:
    by = {}
    for r in csv.DictReader(open(os.path.join(H, "raw_results/%s_lichtkurve.csv" % n))):
        if r["filt"] != "f062":
            continue
        t = datetime.strptime(r["date"][:19], "%Y-%m-%d %H:%M:%S")
        by.setdefault(t.date(), []).append((t, float(r["dujy"]), float(r["edujy"])))
    pts = []
    for d in sorted(by):
        v = by[d]
        tm = sum((t - T0).total_seconds() for t, _, _ in v) / len(v) / 86400
        m = sum(x for _, x, _ in v) / len(v)
        e = math.sqrt(sum(s * s for _, _, s in v)) / len(v)
        pts.append([round(tm, 3), round(m, 3), round(e, 3)])
        lcrows.append([n, str(d), round(tm, 3), len(v), round(m, 3), round(e, 3)])
    plot[n] = pts
with open(os.path.join(H, "lightcurves_1042_f062.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "date_utc", "days_since_2026-10-24", "n_exposures", "f062_diff_flux_uJy", "err_uJy"])
    w.writerows(lcrows)
json.dump(plot, open(os.path.join(H, "plot_points_1042.json"), "w"))
cat = [["id", "ra_deg", "dec_deg", "programme", "filters", "change", "peak_or_max_change", "confidence"]]
EN = {"S03": ("lead: new point source ~1\" S of a small galaxy, quiet 10-24..11-30, new on 12-06", "medium-high (one epoch, 3 filters x 4 pointings on 4 detectors)"),
      "S02": ("nucleus of compact galaxy: rise from ~10-31, max ~11-15/18, fading to 12-06", "high that variability is real; nature open"),
      "T05": ("point source at end of elongated galaxy, F062 fading monotonically 10-24..12-06", "high that the fade is real; nature open")}
cand = {c["name"]: c for c in nf["kandidaten"]}
for n in NAMES:  # S01 = Skydex roman-wfi-transients-hendrik candidate F, not claimed again
    c = cand[n]; m = c["mag"].get("F062", {})
    cat.append([n, c["ra"], c["dec"], "1042", c["filt"], EN[n][0],
                "F062 dflux %+.2f uJy (%.2f AB) on %s" % (m.get("dfluss_uJy"), m.get("mag_AB_der_aenderung"), m.get("datum")), EN[n][1]])
with open(os.path.join(H, "catalog.csv"), "w", newline="") as fh:
    csv.writer(fh).writerows(cat)
print("ok:", len(lcrows), "light-curve rows,", len(cat) - 1, "catalogue rows")
