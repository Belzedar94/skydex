"""Replay the geocentric UTC predictions for the December 12 eclipse of TIC 66955501."""
import csv
import json
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from astropy.utils import iers

from replay import projected_delay

HERE = Path(__file__).resolve().parent
TARGET = SkyCoord(82.82008728385938, 41.06278577472457, unit="deg")
GEOCENTER = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)
WINDOW_UTC = ("2026-12-12T01:50:00", "2026-12-12T05:50:00")
CYCLE = 4411


def predict_bjd(orbit, seasons, scale):
    """Fit the secular ephemeris for eclipse 2, holding the outer orbit fixed."""
    t, shifts, errors, predictions = np.array([
        [float(row[k]) for k in ("bjd_effective", "shift_min", "sigma68_min", "orbit_min")]
        for row in seasons
    ]).T
    t_center = t.mean()
    design = np.column_stack((np.ones(len(t)), (t - t_center) / 365.25))
    residual = shifts - predictions if scale else shifts
    epoch_min, slope_min_per_year = np.linalg.lstsq(
        design / errors[:, None], residual / errors, rcond=None
    )[0]
    nominal = orbit["ref_bjd"] + (CYCLE + orbit["center_phases"][1]) * orbit["inner_period_days"]
    arrival = nominal
    for _ in range(3):
        delay = projected_delay(orbit["true_orbit"], np.array([arrival]), orbit["gaia_reference_jd_tcb"])[0]
        arrival = nominal + (epoch_min + slope_min_per_year * (arrival - t_center) / 365.25 + scale * delay) / 1440
    return arrival


def geocentric_utc(bjd_tdb):
    barycentric = Time(bjd_tdb, format="jd", scale="tdb", location=GEOCENTER)
    arrival = barycentric
    for _ in range(3):
        arrival = barycentric - arrival.light_travel_time(TARGET, kind="barycentric")
    return arrival.utc


def main():
    iers.conf.auto_download = False
    iers.conf.auto_max_age = None
    orbit = json.loads((HERE / "orbit.json").read_text())
    with (HERE / "season-timings.csv").open() as f:
        seasons = [r for r in csv.DictReader(f) if r["survey"] == "ASAS-SN" and r["conjunction"] == "2"]
    with (HERE / "direct-eclipse-timings.csv").open() as f:
        direct = list(csv.DictReader(f))

    scale = orbit["signed_true_scale"]
    linear = predict_bjd(orbit, seasons, 0.0)
    orbital = predict_bjd(orbit, seasons, scale)
    direct_orbital = predict_bjd(orbit, direct, scale)
    for model, bjd in [("Constant period", linear), ("Gaia orbit", orbital)]:
        utc = geocentric_utc(bjd)
        print(f"{model:16s}  BJD TDB {bjd:.8f}  UTC {utc.isot}")
    print(f"Difference: {(orbital - linear) * 1440:.2f} min")
    print(f"Direct photometry minus difference photometry: {(direct_orbital - orbital) * 1440:.2f} min")
    begin, end = Time(list(WINDOW_UTC), scale="utc")
    print(f"Coverage UTC: {begin.isot} to {end.isot}")


if __name__ == "__main__":
    main()
