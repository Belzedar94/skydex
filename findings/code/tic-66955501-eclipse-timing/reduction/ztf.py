"""Convert the ZTF PSF photometry to the same units and timing convention."""

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time


def prepare(path, target, clock):
    d = pd.read_csv(path)
    star = SkyCoord(target["ra"], target["dec"], unit="deg")
    fields = (
        d.groupby("oid")
        .agg({"ra": "median", "dec": "median", "mjd": "count"})
        .rename(columns={"mjd": "n"})
    )
    fields["distance_arcsec"] = star.separation(
        SkyCoord(fields.ra, fields.dec, unit="deg")
    ).arcsec
    d = d[
        (d.oid.isin(fields.index[fields.distance_arcsec <= 1.5]))
        & (d.filtercode == "zg")
        & (d.catflags == 0)
        & np.isfinite(d.mag)
        & np.isfinite(d.magerr)
        & (d.magerr > 0)
    ].copy()
    d["separation"] = d.oid.map(fields.distance_arcsec)
    d = (
        d.sort_values(["separation", "magerr"])
        .drop_duplicates(["filtercode", "expid"])
        .sort_values("mjd")
        .reset_index(drop=True)
    )
    palomar = EarthLocation.from_geodetic(
        -116.8598 * u.deg, 33.3573 * u.deg, 1706 * u.m
    )
    t = (
        Time(d.mjd.to_numpy(), format="mjd", scale="utc", location=palomar)
        + d.exptime.to_numpy() / 2 * u.s
    )
    d["bjd"] = (t.tdb + t.light_travel_time(star)).jd
    hjd = t.utc.jd + t.light_travel_time(star, kind="heliocentric").to_value("day")
    check = dict(
        count=len(d),
        archive_hjd_minus_recomputation_s=np.round(
            np.percentile((d.hjd - hjd) * 86400, [0, 50, 100]), 4
        ).tolist(),
    )
    d["year"] = t.utc.to_datetime().astype("datetime64[Y]").astype(int) + 1970
    d["night"] = np.floor(d.bjd).astype(int)
    d["phi"] = (d.bjd - clock.t0) / clock.period % 1
    d["group"] = d.oid.astype(str)
    pieces = []
    for _, g in d.groupby("group"):
        if len(g) < 12:
            continue
        g = g.copy()
        g["rel"] = 10 ** (-0.4 * (g.mag - g.mag.median()))
        g["ferr"] = g.rel * np.log(10) * 0.4 * g.magerr
        x = np.interp(g.phi, clock.phase, clock.model, period=1)
        y = g.rel.to_numpy()
        X = np.c_[np.ones(len(x)), x - x.mean()]
        resid = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
        mad = max(
            1.4826 * np.median(abs(resid - np.median(resid))), g.ferr.median(), 0.003
        )
        g = g[abs(resid - np.median(resid)) < 6 * mad].copy()
        g["scatter"] = mad
        pieces.append(g)
    if not pieces:
        raise ValueError("No ZTF group survived the required cuts")
    out = pd.concat(pieces).sort_values("bjd").reset_index(drop=True)
    check.update(
        used_after_clipping=len(out),
        n_nights=out.night.nunique(),
        span_days=out.bjd.max() - out.bjd.min(),
        min_bjd=out.bjd.min(),
        max_bjd=out.bjd.max(),
    )
    return out, check
