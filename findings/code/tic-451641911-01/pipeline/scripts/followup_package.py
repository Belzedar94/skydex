"""Build a follow-up package for the best candidates: one summary per target with
ephemeris, stellar data, test results, and every upcoming transit that is
observable at night from common follow-up sites.

Usage: python followup_package.py
Writes claude/followup/ (markdown summaries, CSVs, plots).
"""
import json
import os
import shutil
import sys

import numpy as np
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun
from astropy.time import Time
import astropy.units as u

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph.config import PROJECT, RESULTS  # noqa: E402

OUT = os.path.join(PROJECT, "followup")
os.makedirs(OUT, exist_ok=True)
GEO = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)

TARGETS = {
    451641911: {
        "names": "2MASS J11281076-5354197; Gaia DR3 5348051255019179520",
        "ra": 172.0448, "dec": -53.9055, "pm": (-7.171, 54.0909), "dist": (41.139, 0.053),
        "mags": "TESS 10.93, Gaia G 12.00, V 12.82, J 9.62, H 8.99, Ks 8.75",
        "star": "M dwarf: Teff 3646 ± 157 K, R* 0.494 ± 0.015 Rsun, M* 0.492 ± 0.020 Msun (TIC v8.2); Gaia RUWE 0.98; TIC contamination ratio 0.46 (crowded field)",
        "sectors": "TESS sectors 10 (2019), 37 (2021), 63, 64 (2023), 90 (2025), 99, 100 (2026)",
        "sites": {"CTIO, Chile": (-30.169, -70.806, 2207), "SAAO, South Africa": (-32.380, 20.811, 1798),
                  "Siding Spring, Australia": (-31.273, 149.071, 1165)},
        "evidence": [
            "Box-search detection SDE 20.9 (above every vetted noise peak in a 700-star inverted-light-curve calibration); 29 transits 2019–2025.",
            "Pre-registered blind test on never-used 2026 data (TESS S99/S100): predictions hashed before download; dip at the predicted times 590 ± 77 ppm, S/N 7.6 (random-phase p = 0.0005; not a false-positive probability).",
            "Independently reproduced with separate code (Claude sub-agent audit; Codex review: 672 ± 107 ppm earlier data, 683 ± 127 ppm in 2026).",
            "Pixel-level source test (TESS FFI cutouts, all sectors): light loss centred on the target; every Gaia neighbour able to mimic the dip (G 15.9–20.4 at 11–25″) disfavoured by Δχ² = 38–131.",
            "Flat-bottomed (V-shape disfavoured, Δχ² 7.6); transit-derived stellar density 5.4 (+2.5/−3.9) g/cm³ vs catalogue 5.8 ± 0.6.",
            "Odd/even 1.8σ, no secondary; no rotation signal at the period (P_rot ≈ 9.4 d); on the empirical main sequence (+0.03 mag); no Gaia eclipsing binaries within 2′.",
        ],
        "caveats": [
            "Blend within ~1–2″ (undetected background eclipsing binary or bound companion) not excluded — needs high-resolution imaging.",
            "S100 QLP depth rises with aperture size (145 → 755 ppm); pixel-level test favours the target, attributed to a 1×1-aperture artefact, but worth a ground-based check.",
            "QLP S99–S104 timestamps carry a known barycentric-correction error (≲ 1–2 min in the files used).",
        ],
    },
    26432942: {
        "names": "2MASS J03463676+3110459; Gaia DR3 216387191178769152",
        "ra": 56.6531, "dec": 31.1793, "pm": (-174.688, -180.025), "dist": (34.340, 0.082),
        "mags": "TESS 10.95, Gaia G 12.09, V 13.09, J 9.48, H 8.90, Ks 8.64",
        "star": "M dwarf: Teff 3514 ± 157 K, R* 0.450 ± 0.013 Rsun, M* 0.446 ± 0.020 Msun (TIC v8.2); Gaia RUWE 1.65 (possible companion); Robo-AO contrast curve on ExoFOP (Lamman et al. 2020)",
        "sectors": "TESS sectors 18 (2019), 42, 43, 44 (2021), 58 (2022), 71 (2023), 86 (2024)",
        "sites": {"Teide, Canary Islands": (28.300, -16.511, 2390), "McDonald, Texas": (30.680, -104.015, 2070),
                  "Haleakala, Hawaii": (20.707, -156.257, 3055)},
        "evidence": [
            "Box-search detection SDE 15.5 (above every vetted noise peak in a 654-star inverted-light-curve calibration); 14 transits 2019–2024; not in TOI/CTOI/confirmed lists nor among 312,011 SPOC TCEs.",
            "Blind hide-one-year searches recover the period from the remaining years in 4 of 5 splits; the hidden years show the dip in 3 of 4 (consistency check — the star was selected using all years).",
            "Independent audit (separate code): 'probably real and astrophysical, not secure' (~80%, judgement).",
            "Pixel-level source test: light loss centred on the target; nearest neighbour (G 19.0, 20″) disfavoured by Δχ² = 54; no centroid shift in TESS-SPOC data.",
            "Flat-bottomed (V-shape disfavoured, Δχ² 11); transit-derived density consistent with the catalogue star; odd/even 0.1σ, no secondary; aperture-independent depth; on the empirical main sequence (+0.00 mag).",
        ],
        "caveats": [
            "Gaia RUWE 1.65 suggests an unresolved companion (Robo-AO excludes bright ones beyond ~0.2″): hierarchical-triple false positive possible; the planet radius would be larger if diluted.",
            "No unused TESS data available for a blind prediction test; S/N ≈ 9.",
        ],
    },
}


def geocentric_utc(bjd, coord):
    t = Time(bjd, format="jd", scale="tdb", location=GEO)
    t1 = t - t.light_travel_time(coord, kind="barycentric")
    return t - Time(t1, location=GEO).light_travel_time(coord, kind="barycentric")


summary_rows = []
for tic, info in TARGETS.items():
    fit = json.load(open(os.path.join(RESULTS, "deep", f"TIC{tic}_s1_fit.json")))
    P, sP = fit["P"]["median"], 0.5 * (fit["P"]["plus"] + fit["P"]["minus"])
    T0, sT0 = fit["t0_btjd"]["median"], 0.5 * (fit["t0_btjd"]["plus"] + fit["t0_btjd"]["minus"])
    T14 = fit["T14_h"]["median"]
    k, aR = fit["k"]["median"], fit["aR"]["median"]
    teff = float(info["star"].split("Teff ")[1].split(" ")[0])
    teq = teff * np.sqrt(1 / (2 * aR))
    s_earth = (teq / 278.3) ** 4
    coord = SkyCoord(info["ra"] * u.deg, info["dec"] * u.deg)
    # every transit from tomorrow to the end of 2026; check night-time visibility at each site
    start, end = Time("2026-10-11T00:00:00", scale="utc"), Time("2027-07-01T00:00:00", scale="utc")
    n0 = int(np.ceil((start.tdb.jd - 2457000 - T0) / P)); n1 = int(np.floor((end.tdb.jd - 2457000 - T0) / P))
    rows = []
    for n in range(n0, n1 + 1):
        bjd = T0 + n * P + 2457000
        sig_min = float(np.sqrt(sT0 ** 2 + (n * sP) ** 2) * 1440)
        mid = geocentric_utc(bjd, coord)
        half = (T14 / 2 * 60 + 3 * sig_min) * u.min       # transit +- 3 sigma timing
        grid = mid + np.linspace(-half.value - 60, half.value + 60, 25) * u.min   # plus 1 h baseline each side
        ok_sites = []
        for name, (lat, lon, h) in info["sites"].items():
            loc = EarthLocation(lat=lat * u.deg, lon=lon * u.deg, height=h * u.m)
            frame = AltAz(obstime=grid, location=loc)
            alt = coord.transform_to(frame).alt.deg
            sun = get_sun(grid).transform_to(frame).alt.deg
            if np.all(alt > 30) and np.all(sun < -12):
                ok_sites.append(name)
        rows.append({"mid_utc": mid.utc.iso[:16], "bjd_tdb": round(bjd, 5), "sigma_min": round(sig_min, 1),
                     "ingress_utc": (mid - T14 / 2 * u.hour).utc.iso[11:16], "egress_utc": (mid + T14 / 2 * u.hour).utc.iso[11:16],
                     "observable_from": "; ".join(ok_sites)})
    vis = [r for r in rows if r["observable_from"]]
    # write the summary
    lines = [f"# TIC {tic} — TESS planet candidate (community find, not yet followed up)", "",
             f"**Also known as:** {info['names']}  ",
             f"**Position (J2000, epoch 2015.5):** RA {coord.ra.to_string(u.hour, sep=':', precision=2)}, "
             f"Dec {coord.dec.to_string(sep=':', precision=1, alwayssign=True)}; proper motion {info['pm'][0]:+.1f}, {info['pm'][1]:+.1f} mas/yr  ",
             f"**Distance:** {info['dist'][0]:.2f} ± {info['dist'][1]:.2f} pc ({info['dist'][0] * 3.2616:.0f} light-years)  ",
             f"**Magnitudes:** {info['mags']}  ", f"**Star:** {info['star']}  ", f"**Data:** {info['sectors']}", "",
             "## Signal (limb-darkened transit fit, MCMC)", "",
             "| Quantity | Value |", "|---|---|",
             f"| Period | {P:.6f} ± {sP:.6f} d |",
             f"| Mid-transit epoch T0 | {T0 + 2457000:.5f} ± {sT0:.5f} BJD_TDB |",
             f"| Depth | ≈ {k ** 2 * 1e6:.0f} ppm (box depth {fit.get('box_depth_ppm', 0) or 0:.0f} ppm in the search)".replace(" (box depth 0 ppm in the search)", "") + " |",
             f"| Duration T14 | {T14:.2f} (+{fit['T14_h']['plus']:.2f}/−{fit['T14_h']['minus']:.2f}) h |",
             f"| Rp/R* | {k:.4f} (+{fit['k']['plus']:.4f}/−{fit['k']['minus']:.4f}) |",
             f"| Planet radius | {fit['rp_earth']['median']:.2f} (+{fit['rp_earth']['plus']:.2f}/−{fit['rp_earth']['minus']:.2f}) R⊕ (undiluted) |",
             f"| Impact parameter | {fit['b']['median']:.2f} (+{fit['b']['plus']:.2f}/−{fit['b']['minus']:.2f}) |",
             f"| a/R* | {aR:.1f} (+{fit['aR']['plus']:.1f}/−{fit['aR']['minus']:.1f}) |",
             f"| Equilibrium temperature (A=0) | ≈ {teq:.0f} K; insolation ≈ {s_earth:.0f} S⊕ |", "",
             "## Evidence", ""] + [f"- {e}" for e in info["evidence"]] + ["", "## Caveats", ""] + [f"- {c}" for c in info["caveats"]] + [
             "", "## Requested follow-up", "",
             "1. Seeing-limited ground-based photometry of a transit (ideally two bands) to confirm the event is on target and achromatic.",
             "2. High-resolution imaging (speckle / AO) to exclude companions and background stars within ~2″.",
             "3. Reconnaissance spectroscopy (spectroscopic binary check); eventually precise RVs for a mass.", "",
             f"## Upcoming transits observable at night (target altitude > 30°, Sun < −12° for the whole transit ± 3σ ± 1 h), "
             f"{start.iso[:10]} to {end.iso[:10]}", "",
             "Times are geocentric UTC (light-travel corrected from BJD_TDB).", "",
             "| Mid-transit (UTC) | ±1σ | Ingress–egress (UTC) | Observable from |", "|---|---|---|---|"] + [
             f"| {r['mid_utc']} | {r['sigma_min']:.0f} min | {r['ingress_utc']}–{r['egress_utc']} | {r['observable_from']} |" for r in vis] + [
             "" if vis else "None in this window from these sites.", "",
             "All upcoming transits (including daytime / low-altitude ones): see the CSV next to this file.", ""]
    open(os.path.join(OUT, f"TIC{tic}_summary.md"), "w", encoding="utf-8").write("\n".join(lines))
    import csv
    with open(os.path.join(OUT, f"TIC{tic}_transits_to_mid2027.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    for src, dst in ((os.path.join(RESULTS, "sheets", f"TIC{tic}_s1.png"), f"TIC{tic}_vetting_sheet.png"),
                     (os.path.join(RESULTS, "deep", f"TIC{tic}_s1_fit.png"), f"TIC{tic}_transit_fit.png")):
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, dst))
    summary_rows.append({"tic": tic, "period_d": P, "period_err": sP, "epoch_bjd": T0 + 2457000, "epoch_err": sT0,
                         "depth_ppm": k ** 2 * 1e6, "duration_h": T14, "rp_earth": fit["rp_earth"]["median"],
                         "teq_k": teq, "n_observable_transits_to_mid2027": len(vis)})
    print(f"TIC {tic}: {len(rows)} transits until 2027-07-01, {len(vis)} observable at night from the listed sites")
    for r in vis[:6]:
        print(f"   {r['mid_utc']} UTC ±{r['sigma_min']:.0f} min  ({r['ingress_utc']}–{r['egress_utc']})  {r['observable_from']}")
shutil.copy(os.path.join(RESULTS, "deep", "preregistered_2026_test.png"), os.path.join(OUT, "TIC451641911_preregistered_2026_test.png"))
import csv
with open(os.path.join(OUT, "candidates_ctoi_fields.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(summary_rows[0].keys())); w.writeheader(); w.writerows(summary_rows)
print("wrote", OUT)
