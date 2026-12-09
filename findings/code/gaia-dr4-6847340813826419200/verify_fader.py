#!/usr/bin/env python3
"""Offline verification for Gaia DR4 6847340813826419200 (pure Python stdlib)."""
import csv
import json
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent
g_rows = list(csv.DictReader((HERE / "gaia_dr4_epochs.csv").open()))
opt_rows = list(csv.DictReader((HERE / "resolved_optical.csv").open()))
w_rows = list(csv.DictReader((HERE / "neowise_differential.csv").open()))
v = json.loads((HERE / "verdict_summary.json").read_text())

pre_g = [float(x["g_mag"]) for x in g_rows if float(x["mjd"]) < 58484.0]
post_g = [float(x["g_mag"]) for x in g_rows if float(x["mjd"]) >= 58484.0]
base_g = statistics.median(pre_g)
std_g = statistics.stdev(pre_g)
max_g = max(post_g)
depth = max_g - base_g

pre_col = [float(x["bp_mag"]) - float(x["rp_mag"]) for x in g_rows if float(x["mjd"]) < 58484.0 and x["bp_mag"] and x["rp_mag"]]
dec19_col = [float(x["bp_mag"]) - float(x["rp_mag"]) for x in g_rows if float(x["mjd"]) >= 58818.0 and x["bp_mag"] and x["rp_mag"]]

print("Target: Gaia DR4 6847340813826419200 (2MASS J20185485-2608470)")
print(f"Gaia DR4 pre-event ({len(pre_g)} transits): median G = {base_g:.4f}, sample std = {std_g:.4f} mag, median BP-RP = {statistics.median(pre_col):.2f}")
print(f"Gaia DR4 fade ({len(post_g)} transits): peak G = {max_g:.3f} (depth {depth:.3f} mag, {10**(0.4*depth):.1f}x dimmer); Dec 2019 BP-RP = {statistics.median(dec19_col):.2f}")

decam_r = [x for x in opt_rows if x["survey"] == "DECam" and x["band"] == "r"]
ps1_r = v["ps1_pre_event"]["r"]
print(f"Pre-event PS1 r = {ps1_r:.3f}; latest DECam r (2025 Sep): {float(decam_r[-2]['mag']):.2f} and {float(decam_r[-1]['mag']):.2f} ({float(decam_r[-2]['mag'])-ps1_r:+.2f}, {float(decam_r[-1]['mag'])-ps1_r:+.2f} mag)")

for band in ("W1", "W2"):
    sub = [x for x in w_rows if x["band"] == band]
    pre_raw = statistics.median(float(x["mag"]) for x in sub if float(x["mjd"]) < 58484.0)
    post_raw = statistics.median(float(x["mag"]) for x in sub if float(x["mjd"]) >= 58585.0)
    pre_rel = statistics.median(float(x["rel"]) for x in sub if float(x["mjd"]) < 58484.0)
    post_rel = statistics.median(float(x["rel"]) for x in sub if float(x["mjd"]) >= 58585.0)
    d_rel = post_rel - pre_rel
    print(f"NEOWISE {band} (21 visits): raw {post_raw-pre_raw:+.3f} mag | diff vs 6 controls {d_rel:+.3f} mag ({(10**(-0.4*d_rel)-1)*100:+.1f}% flux) | Legacy Tractor forced {v['infrared'][band]['forced_change_mag']:+.3f} mag")
