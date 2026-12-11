#!/usr/bin/env python3
"""Rebuild every table quoted in findings/roman-wfi-transients-hendrik.md from the raw result files
in raw_results/ (stdlib only, no network).

    python3 findings/code/roman-wfi-transients-hendrik/build_tables.py

Writes lightcurve_F.csv, lightcurve_G.csv and plot_points_F.json next to this script and prints
the numbers used in the write-up.

Unit conventions (from the pipelines in pipeline_1042/ and pipeline_timelapse/):
  * pipeline_1042 difference fluxes dF are sums of L2 cal pixels (MJy/sr) in an r = 3 px aperture on the
    native 0.11" grid  ->  1 unit = 1 MJy/sr * (0.11")^2 = 0.2844 uJy;  AB = 23.9 - 2.5 log10(uJy).
    No aperture correction (the pipeline notes estimate a systematic of about +-0.4 mag).
  * the time-lapse pipeline (pipeline_timelapse/) resamples to a 0.055" grid, so its aperture sums
    ("fluss_ap") are in MJy/sr * (0.055")^2 = 0.07110 uJy.
"""
import csv, json, math, os, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw_results")
SR_PER_ARCSEC2 = (1 / 206264.806) ** 2
U1042 = 1e12 * SR_PER_ARCSEC2 * 0.11 ** 2     # uJy per MJy/sr*px (0.11")
UTL = 1e12 * SR_PER_ARCSEC2 * 0.055 ** 2      # uJy per MJy/sr*px (0.055")
T0 = dt.date(2026, 10, 24)                     # day 0 of the plot (first 1042 epoch)


def day(iso):
    return (dt.date.fromisoformat(iso) - T0).days


def ab(ujy):
    return 23.9 - 2.5 * math.log10(ujy) if ujy > 0 else None


def lightcurve(key_prefix, name, extra_tl=None):
    lc = json.load(open(os.path.join(RAW, "prog1042_lightcurves.json")))
    rows = []
    for filt in ("f062", "f146", "f184"):
        for r in lc[f"{key_prefix}_{filt}"]["rows"]:
            rows.append(dict(object=name, filter=filt.upper(), date_utc=r["datum"], day=day(r["datum"]),
                             pa_deg=r["pa"], n_exp=r["n_exp"], programme="1042", pipeline="pipeline_1042",
                             dflux_native=r["dF"], dflux_err_native=r["err"],
                             dflux_uJy=round(r["dF"] * U1042, 3), dflux_err_uJy=round(r["err"] * U1042, 3),
                             snr=round(r["dF"] / r["err"], 1) if r["err"] else None,
                             mag_ab=r["mag"], mag_err=r["mag_err"], limit_3sigma_ab=r["mag_obergrenze_3sigma"]))
    if extra_tl:
        tl = {g["id"]: g for g in json.load(open(os.path.join(RAW, "timelapse_per_epoch_photometry.json")))["gifs"]}[name]
        for d, f, e, s, n in zip(tl["daten"], tl["fluss_ap"], tl["rauschen_ap"], tl["snr"], tl["belichtungen"]):
            iso = f"2026-{d[3:5]}-{d[0:2]}"
            if iso not in extra_tl:
                continue
            uj = f * UTL
            rows.append(dict(object=name, filter=tl["filter"].upper(), date_utc=iso, day=day(iso), pa_deg=None,
                             n_exp=n, programme="1096", pipeline="pipeline_timelapse",
                             dflux_native=f, dflux_err_native=e, dflux_uJy=round(uj, 3), dflux_err_uJy=round(e * UTL, 3),
                             snr=s, mag_ab=round(ab(uj), 2) if s and s >= 5 else None,
                             mag_err=round(1.0857 / s, 2) if s and s >= 5 else None, limit_3sigma_ab=None))
    rows.sort(key=lambda r: (r["filter"], r["day"], r["programme"]))
    return rows


def write(rows, fn):
    with open(os.path.join(HERE, fn), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print("wrote", fn, len(rows), "rows")


F = lightcurve("20661", "F", extra_tl={"2026-11-28", "2026-11-29"})
G = lightcurve("9295", "G")
write(F, "lightcurve_F.csv"); write(G, "lightcurve_G.csv")

# plot points for viewer_data (difference flux in uJy, every epoch incl. non-detections)
plot = {}
for r in F:
    lab = f"F {r['filter']}" + (" (prog 1096)" if r["programme"] == "1096" else "")
    plot.setdefault(lab, []).append([r["day"], round(r["dflux_uJy"], 2), round(r["dflux_err_uJy"], 2)])
json.dump(plot, open(os.path.join(HERE, "plot_points_F.json"), "w"), indent=1)
for k, v in plot.items():
    print(k, v)

# summary numbers quoted in the write-up
for r in F:
    if r["mag_ab"] is not None:
        print("F", r["filter"], r["date_utc"], r["programme"], "AB", r["mag_ab"], "+-", r["mag_err"], "S/N", r["snr"])
tl = {g["id"]: g for g in json.load(open(os.path.join(RAW, "timelapse_per_epoch_photometry.json")))["gifs"]}
for k in "DEGCBAF":
    g = tl[k]
    print(k, g["filter"], list(zip(g["daten"], g["snr"])))
