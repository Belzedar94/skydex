#!/usr/bin/env python3
"""Rebuild every number quoted in findings/cep-ob3b-yso-j22572702.md.

Inputs are the CSV files in this directory (public archive extracts, see README.md).
Run:  python3 findings/code/cep-ob3b-yso-j22572702/analyze.py
Writes results.json next to this script and prints it.
"""
import json
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRIMARY = "2207244033419010432"
SECONDARY = "2207244033419010304"


def year(mjd):
    return 2018.0 + (np.asarray(mjd) - 58119.0) / 365.25


def gaia_year(t):
    # Gaia obs time is TCB days since 2010-01-01T00:00
    return 2010.0 + np.asarray(t) / 365.25


out = {}

# ---- ZTF DR24 ---------------------------------------------------------
z = pd.read_csv(HERE / "ztf_dr24_lightcurve.csv")
z["yr"] = np.floor(year(z.mjd)).astype(int)
out["ztf_n_epochs"] = {k: int(v) for k, v in z.groupby("filtercode").size().items()}
main = z[z.oid == 831209300011348]
second = z[z.oid == 1861201300002565]
gband = z[z.filtercode == "zg"]
ry = main.groupby("yr").mag.agg(["count", "median", "min", "max"]).round(3)
gy = gband.groupby("yr").mag.agg(["count", "median"]).round(3)
out["ztf_r_yearly"] = {int(k): dict(n=int(v["count"]), median=v["median"], min=v["min"], max=v["max"]) for k, v in ry.iterrows()}
out["ztf_g_yearly"] = {int(k): dict(n=int(v["count"]), median=v["median"]) for k, v in gy.iterrows()}
out["ztf_r_rise_2019_to_2025_mag"] = round(float(ry.loc[2019, "median"] - ry.loc[2025, "median"]), 3)
out["ztf_g_rise_2019_to_2025_mag"] = round(float(gy.loc[2019, "median"] - gy.loc[2025, "median"]), 3)
out["ztf_g_minus_r_yearly"] = {int(y): round(float(gy.loc[y, "median"] - ry.loc[y, "median"]), 3) for y in ry.index if y in gy.index}
# linear slope of r band after the 2019 minimum
m = main[main.mjd > 58700]
slope, icpt = np.polyfit(year(m.mjd), m.mag, 1)
out["ztf_r_slope_mag_per_yr_after_2019.6"] = round(float(slope), 4)
# split-half: does the rise show in both halves of the post-minimum window?
mid = np.median(m.mjd)
h1, h2 = m[m.mjd <= mid], m[m.mjd > mid]
out["split_half_r_slope_mag_per_yr"] = [round(float(np.polyfit(year(h.mjd), h.mag, 1)[0]), 4) for h in (h1, h2)]
# second ZTF field (independent reference image and calibration)
s2 = second.groupby("yr").mag.median().round(3)
out["ztf_r_second_field_yearly_median"] = {int(k): float(v) for k, v in s2.items()}

# ---- neighbours (control: same CCD, same nights) ------------------------
nb = pd.read_csv(HERE / "ztf_neighbours_yearly.csv")
others = nb[nb.oid != 831209300011348]
delta = others["r_med_2019"] - others["r_med_2025"]
out["neighbours"] = dict(
    n=int(len(others)),
    median_change_2019_to_2025_mag=round(float(delta.median()), 3),
    max_abs_change_mag=round(float(delta.abs().max()), 3),
    target_change_mag=round(float((nb[nb.oid == 831209300011348]["r_med_2019"] - nb[nb.oid == 831209300011348]["r_med_2025"]).iloc[0]), 3),
)

# ---- NEOWISE ------------------------------------------------------------
w = pd.read_csv(HERE / "neowise_single_exposure.csv")
w["visit"] = np.round((w.mjd - w.mjd.min()) / 182.6).astype(int)
v = w.groupby("visit").agg(mjd=("mjd", "mean"), w1=("w1mpro", "median"), w2=("w2mpro", "median"), n=("mjd", "size"))
v["yr"] = year(v.mjd)
out["neowise_visits"] = [dict(year=round(float(r.yr), 2), w1=round(float(r.w1), 3), w2=round(float(r.w2), 3), n=int(r.n)) for r in v.itertuples()]
pre = v[(v.yr > 2015.0) & (v.yr < 2017.8)]
low = v[(v.yr > 2018.4) & (v.yr < 2019.2)]
late = v[v.yr > 2021.5]
out["neowise_w1_median_2015_2017"] = round(float(pre.w1.median()), 3)
out["neowise_w1_median_2018.5_2019.1"] = round(float(low.w1.median()), 3)
out["neowise_w1_median_after_2021.5"] = round(float(late.w1.median()), 3)
out["neowise_w1_drop_mag"] = round(float(low.w1.median() - pre.w1.median()), 3)
out["neowise_w1_minus_w2"] = dict(pre=round(float((pre.w1 - pre.w2).median()), 3), low=round(float((low.w1 - low.w2).median()), 3), late=round(float((late.w1 - late.w2).median()), 3))

# ---- Gaia DR4 epoch photometry -----------------------------------------
for tag, sid in (("primary", PRIMARY), ("secondary", SECONDARY)):
    g = pd.read_csv(HERE / f"gaia_dr4_epoch_{sid}.csv").dropna(subset=["g_mag"])
    g["yr"] = gaia_year(g.g_obs_time)
    g["half"] = np.floor(g.yr * 2) / 2
    hy = g.groupby("half").g_mag.agg(["count", "median"]).round(3)
    out[f"gaia_dr4_{tag}"] = dict(
        source_id=sid, n_g=int(len(g)), first=round(float(g.yr.min()), 2), last=round(float(g.yr.max()), 2),
        g_min=round(float(g.g_mag.min()), 3), g_max=round(float(g.g_mag.max()), 3),
        half_year_median_g={str(k): dict(n=int(r["count"]), g=r["median"]) for k, r in hy.iterrows()},
    )
gp = pd.read_csv(HERE / f"gaia_dr4_epoch_{PRIMARY}.csv").dropna(subset=["g_mag"])
gp["yr"] = gaia_year(gp.g_obs_time)
out["gaia_primary_g_median_before_2017.9"] = round(float(gp[gp.yr < 2017.9].g_mag.median()), 3)
out["gaia_primary_g_median_after_2018.0"] = round(float(gp[gp.yr >= 2018.0].g_mag.median()), 3)
out["gaia_primary_g_fade_mag"] = round(out["gaia_primary_g_median_after_2018.0"] - out["gaia_primary_g_median_before_2017.9"], 3)
out["gaia_primary_last_bright_epoch_yr"] = round(float(gp[gp.g_mag < 18.3].yr.max()), 3)
out["gaia_primary_first_faint_epoch_yr"] = round(float(gp[(gp.g_mag > 18.8) & (gp.yr > 2017)].yr.min()), 3)

# ---- blind sweep recovery ------------------------------------------------
sw = pd.read_csv(HERE / "sweep_isolated_candidates.csv").fillna("")
out["sweep"] = dict(
    isolated_candidates=int(len(sw)),
    lookup_errors=int((sw.simbad_err.astype(str) == "True").sum() + (sw.vsx_err.astype(str) == "True").sum()),
    in_vsx=int((sw.vsx_name != "").sum()),
    mira_or_lpv=int((sw.vsx_type.isin(["M", "M:", "SR|M", "SRB", "L"]) | sw.simbad_otype.isin(["Mi*", "LP*"])).sum()),
    known_eruptive_or_yso_recovered=sorted(set(sw[sw.vsx_type.isin(["FUOR", "EXOR", "YSO", "CTTS", "INS"])].vsx_name)),
    no_simbad_no_vsx=int(((sw.simbad_id == "") & (sw.vsx_name == "")).sum()),
)

(HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
