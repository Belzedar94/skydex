"""Replay the Gaia-timed difference images and VULTUR-phase QLP control for TIC 314001570."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.optimize import least_squares

from replay import SOURCE, download, get_qlp, lc

TIC = 314001570
GAIA = "5859634022396113152"
SECTORS = (37, 38, 64, 65, 99, 100)


def gaia_ephemeris(cache):
    query = f"""
    SELECT a.source_id, a.ra, a.dec, eb.frequency, eb.reference_time,
           eb.derived_primary_ecl_phase, n.period
    FROM gaiadr4.all_source_astrometry AS a
    JOIN gaiadr4.vari_eclipsing_binary AS eb ON eb.source_id = a.source_id
    JOIN gaiadr4.nss_two_body_orbit AS n ON n.source_id = a.source_id
    WHERE a.source_id = {GAIA} AND n.solution_type = 'EclipsingBinary'
    """
    path = download(
        cache / "tic314-gaia.csv",
        "https://gea.esac.esa.int/tap-server/tap/sync",
        dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=query),
    )
    rows = pd.read_csv(path, dtype={"source_id": str})
    if rows.source_id.tolist() != [GAIA]:
        raise ValueError("Expected one Gaia DR4 eclipsing-binary solution")
    return rows.iloc[0]


def read_sector(cache, sector, target):
    params = dict(
        ra=target.ra_deg, dec=target.dec_deg, x=13, y=13, units="px", sector=sector
    )
    path = download(
        cache / f"{TIC}-{sector}-px.zip",
        "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
        params,
    )
    with (
        ZipFile(path) as z,
        fits.open(
            BytesIO(z.read(next(n for n in z.namelist() if n.endswith(".fits"))))
        ) as h,
    ):
        data = h[1].data
        if h[0].header["SECTOR"] != sector or data["FLUX"].shape[1:] != (13, 13):
            raise ValueError(f"Unexpected TESScut product for sector {sector}")
        wcs = WCS(h[2].header)
        target_xy = np.array(wcs.world_to_pixel_values(target.ra_deg, target.dec_deg))
        hdr = h[1].header
        col, row = [
            hdr[f"{i}CRV5P"]
            + (target_xy[i - 1] + 1 - hdr[f"{i}CRP5P"]) * hdr[f"{i}CDL5P"]
            for i in (1, 2)
        ]
        if not (48 < col < 2089 and 4 < row < 2045):
            raise ValueError(f"Aperture outside science pixels in sector {sector}")
        valid = (
            (data["QUALITY"] == 0)
            & np.isfinite(data["TIME"])
            & np.isfinite(data["FLUX"]).all(axis=(1, 2))
        )
        return data["TIME"][valid], data["FLUX"][valid].astype(float), wcs, target_xy


def fit_center(image, start):
    y, x = np.indices(image.shape)
    core = np.hypot(x - start[0], y - start[1]) < 3.3
    x, y, values = x[core] - start[0], y[core] - start[1], image[core]

    def residual(params):
        cx, cy, sx, sy, rho, amplitude, background, slope_x, slope_y = params
        dx, dy = (x - cx) / sx, (y - cy) / sy
        profile = np.exp(-0.5 * (dx**2 + dy**2 - 2 * rho * dx * dy) / (1 - rho**2))
        return amplitude * profile + background + slope_x * x + slope_y * y - values

    fit = least_squares(
        residual,
        [0, 0, 0.75, 0.75, 0, np.ptp(values), np.median(values), 0, 0],
        bounds=(
            [-2, -2, 0.35, 0.35, -0.8, 0, -np.inf, -np.inf, -np.inf],
            [2, 2, 2, 2, 0.8, np.inf, np.inf, np.inf, np.inf],
        ),
    )
    return start + fit.x[:2]


def cycles(time, epoch, period):
    return range(
        int(np.ceil((time[0] - epoch) / period)),
        int(np.floor((time[-1] - epoch) / period)) + 1,
    )


def eclipse_image(time, cube, epoch, period, control):
    offset, inner, outer = (0.25, 0.13, 0.18) if control else (0, 0.16, 0.27)
    epoch += offset * period
    differences = []
    for cycle in cycles(time, epoch, period):
        dt = time - (epoch + cycle * period)
        inside = abs(dt) < 0.052 * period
        left, right = (
            (dt > -outer * period) & (dt < -inner * period),
            (dt > inner * period) & (dt < outer * period),
        )
        if min(inside.sum(), left.sum(), right.sum()) < 2:
            continue
        tl, tr = np.mean(dt[left]), np.mean(dt[right])
        weight = (np.mean(dt[inside]) - tl) / (tr - tl)
        baseline = (1 - weight) * cube[left].mean(axis=0) + weight * cube[right].mean(
            axis=0
        )
        differences.append(baseline - cube[inside].mean(axis=0))
    if not differences:
        raise ValueError("No covered windows in sector")
    return np.median(differences, axis=0), len(differences)


def qlp_windows(path, target, period):
    time, flux = lc(path)
    width = min(target.duration_h / 24, 0.18 * period)
    for cycle in cycles(time, target.event_epoch_btjd, period):
        epoch = target.event_epoch_btjd + cycle * period
        lo, hi = np.searchsorted(time, [epoch - 1.7 * width, epoch + 1.7 * width])
        dt, f = time[lo:hi] - epoch, flux[lo:hi]
        left, right, core = (
            dt < -0.70 * width,
            dt > 0.70 * width,
            abs(dt) < 0.33 * width,
        )
        if (
            min(left.sum(), right.sum()) < 3
            or core.sum() < 2
            or not dt[core].min() < 0 < dt[core].max()
        ):
            continue
        tl, tr = np.median(dt[left]), np.median(dt[right])
        fl, fr = np.median(f[left]), np.median(f[right])
        loss = 1 - f / (fl + (fr - fl) * (dt - tl) / (tr - tl))
        yield dict(
            cycle=cycle, btjd=epoch, ppm=1e6 * np.median(loss[core]), n_core=core.sum()
        )


def run(cache, out):
    cache.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    target = pd.read_csv(SOURCE / "vultur-sample.csv").set_index("tic").loc[TIC]
    star = gaia_ephemeris(cache)
    star.to_frame().T.to_csv(out / "gaia.csv", index=False)
    period_tcb = 1 / star.frequency
    epoch = (
        Time(
            2455197.5
            + star.reference_time
            + period_tcb * star.derived_primary_ecl_phase,
            format="jd",
            scale="tcb",
        ).tdb.jd
        - 2457000
    )
    period = period_tcb * (1 - 1.550519768e-8)
    positions, windows = [], []
    for sector in SECTORS:
        t, cube, wcs, xy = read_sector(cache, sector, target)
        starxy = np.array(wcs.world_to_pixel_values(star.ra, star.dec))
        y, x = np.indices(cube.shape[1:])
        radius = np.hypot(x - xy[0], y - xy[1])
        aperture = radius <= 2.2
        sky_ref = np.median(cube[::20], axis=0)
        sky = (radius > 4) & (sky_ref <= np.median(sky_ref[radius > 4]))
        flux = cube[:, aperture].sum(axis=1) - aperture.sum() * np.median(
            cube[:, sky], axis=1
        )
        static = fit_center(np.median(cube[::10], axis=0), xy)
        scale = np.array([np.cos(np.deg2rad(target.dec_deg)), 1]) * 3600
        for control in (False, True):
            image, n = eclipse_image(t, cube, epoch, period, control)
            image -= np.median(image[radius**2 > 20])
            peak = np.array(np.unravel_index(image.argmax(), image.shape)[::-1])
            src = fit_center(image, peak)
            rel = np.array(wcs.pixel_to_world_values(*src)) - np.array(
                wcs.pixel_to_world_values(*static)
            )
            srcsky = rel + [target.ra_deg, target.dec_deg]
            positions.append(
                dict(
                    sector=sector,
                    phase="quadrature" if control else "Gaia",
                    n=n,
                    from_gaia=np.linalg.norm((srcsky - [star.ra, star.dec]) * scale),
                    from_tic=np.linalg.norm(rel * scale),
                    aperture_ppm=1e6 * image[aperture].sum() / np.median(flux),
                    target_x=xy[0],
                    target_y=xy[1],
                    binary_x=starxy[0],
                    binary_y=starxy[1],
                )
            )
            if sector == 37 and not control:
                pd.DataFrame(
                    dict(x=x.ravel(), y=y.ravel(), loss_e_per_s=image.ravel())
                ).to_csv(out / "sector-37-image.csv", index=False)
        path = get_qlp(cache, TIC, sector)
        windows.extend(
            dict(sector=sector, **row) for row in qlp_windows(path, target, star.period)
        )
    pd.DataFrame(positions).to_csv(out / "positions.csv", index=False)
    pd.DataFrame(windows).to_csv(out / "windows.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.cache, args.out)
