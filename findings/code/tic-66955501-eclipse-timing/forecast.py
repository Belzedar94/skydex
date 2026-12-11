"""Replay the two December 11 predictions at Winnipeg for TIC 66955501."""
import csv
import json
from datetime import timedelta, timezone
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import AltAz, EarthLocation, SkyCoord
from astropy.time import Time
from astropy.utils import iers

from replay import projected_delay

HERE = Path(__file__).resolve().parent
TARGET = SkyCoord(82.82008728385938, 41.06278577472457, unit="deg")
WINNIPEG = EarthLocation.from_geodetic(-97.1385 * u.deg, 49.895 * u.deg, 240 * u.m)
WINDOW_UTC = ("2026-12-12T01:50:00", "2026-12-12T05:50:00")
# Manitoba began using UTC−05 year-round in November 2026.
LOCAL_ZONE = timezone(timedelta(hours=-5), "MBT")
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


def site_utc(bjd_tdb):
    barycentric = Time(bjd_tdb, format="jd", scale="tdb", location=WINNIPEG)
    topocentric = barycentric
    for _ in range(3):
        topocentric = barycentric - topocentric.light_travel_time(TARGET, kind="barycentric")
    return topocentric.utc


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
        utc = site_utc(bjd)
        local = utc.to_datetime(timezone=LOCAL_ZONE)
        print(f"{model:16s}  BJD TDB {bjd:.8f}  UTC {utc.isot}  {local:%Y-%m-%d %H:%M:%S %Z}")
    print(f"Difference: {(orbital - linear) * 1440:.2f} min")
    print(f"Direct photometry minus difference photometry: {(direct_orbital - orbital) * 1440:.2f} min")
    begin, end = Time(list(WINDOW_UTC), scale="utc")
    grid = begin + np.linspace(0, (end - begin).to_value(u.min), 121) * u.min
    altitude = TARGET.transform_to(AltAz(obstime=grid, location=WINNIPEG)).alt
    print(f"Coverage UTC: {begin.isot} to {end.isot}; minimum altitude {altitude.deg.min():.1f} deg")


if __name__ == "__main__":
    main()
