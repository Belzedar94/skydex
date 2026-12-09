"""Measure eclipses in TESS FFIs at the sector 12 SPOC predictions."""

from io import BytesIO
from zipfile import ZipFile
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from fetch import CACHE, ROOT, RA, DEC, SECTORS

CLOCK = 4.68663
EPOCH = 1625.52  # BJD_TDB - 2457000, as rounded in the SPOC TCE table
SECONDARY_LAG = 2.23748  # sector 12 weak-secondary peak lag, days
OFFSETS = {"primary": 0, "secondary": SECONDARY_LAG, "control": CLOCK / 4}


def pixels(sector):
    with ZipFile(CACHE / f"pixels-{sector}.zip") as z:
        name = next(k for k in z.namelist() if k.endswith(".fits"))
        with fits.open(BytesIO(z.read(name))) as hd:
            data = hd[1].data
            valid = (data["QUALITY"] == 0) & np.isfinite(data["TIME"])
            valid &= np.isfinite(data["FLUX"]).all(axis=(1, 2))
            wcs = WCS(hd[2].header)
            local = np.array(wcs.world_to_pixel_values(RA, DEC))
            hdr = hd[1].header
            raw = np.array(
                [
                    hdr[f"{a}CRV5P"]
                    + (local[a - 1] + 1 - hdr[f"{a}CRP5P"]) * hdr[f"{a}CDL5P"]
                    for a in (1, 2)
                ]
            )
            return data["TIME"][valid], data["FLUX"][valid].astype(float), wcs, raw


def core_center(image, center):
    y, x = np.indices(image.shape)
    mask = np.hypot(x - center[0], y - center[1]) <= 3.5
    x, y = x[mask] - center[0], y[mask] - center[1]
    f = image[mask]

    def residual(p):
        dx, dy = (x - p[0]) / p[2], (y - p[1]) / p[3]
        psf = np.exp(-0.5 * (dx * dx + dy * dy - 2 * p[4] * dx * dy) / (1 - p[4] ** 2))
        return p[5] * psf + p[6] + p[7] * x + p[8] * y - f

    p = least_squares(
        residual,
        [0, 0, 0.8, 0.8, 0, np.ptp(f), np.median(f), 0, 0],
        bounds=(
            [-2, -2, 0.35, 0.35, -0.8, 0, -np.inf, -np.inf, -np.inf],
            [2, 2, 2, 2, 0.8, np.inf, np.inf, np.inf, np.inf],
        ),
    ).x
    return center + p[:2]


def measure(sector):
    t, images, wcs, raw = pixels(sector)
    usable = 45 <= raw[0] <= 2092 and 1 <= raw[1] <= 2048
    footprint = dict(
        sector=sector, ccd_column=raw[0], ccd_row=raw[1], science_pixels=bool(usable)
    )
    if not usable:
        return footprint, None
    center = np.array(wcs.world_to_pixel_values(RA, DEC))
    y, x = np.indices(images.shape[1:])
    r = np.hypot(x - center[0], y - center[1])
    static = np.median(images[::10], axis=0)
    sky = (r > 4.5) & (static <= np.median(static[r > 4.5]))
    aperture = r <= 2.2
    flux = images[:, aperture].sum(axis=1) - aperture.sum() * np.median(
        images[:, sky], axis=1
    )
    events, profiles, locations = [], [], []
    for label, lag in OFFSETS.items():
        diffs, refs = [], []
        for cycle in range(
            int(np.ceil((min(t) - EPOCH - lag) / CLOCK)),
            int(np.floor((max(t) - EPOCH - lag) / CLOCK)) + 1,
        ):
            tc = EPOCH + lag + CLOCK * cycle
            dt = t - tc
            left, right = (dt > -0.30) & (dt < -0.15), (dt > 0.15) & (dt < 0.30)
            inside = abs(dt) < 0.035
            if min(left.sum(), right.sum()) < 3 or inside.sum() < 2:
                continue
            if not (np.any(inside & (dt <= 0)) and np.any(inside & (dt >= 0))):
                continue
            tl, tr = np.median(dt[left]), np.median(dt[right])
            fl, fr = np.median(flux[left]), np.median(flux[right])
            baseline = fl + (fr - fl) * (dt - tl) / (tr - tl)
            loss = 1 - flux / baseline
            event = dict(
                sector=sector,
                event=label,
                cycle=cycle,
                predicted_btjd=tc,
                n_core=int(inside.sum()),
                depth_pct=100 * np.median(loss[inside]),
            )
            events.append(event)
            # Each event has equal weight in the combined profile after time-binning.
            keep = abs(dt) < 0.14
            profiles.append(
                pd.DataFrame(
                    {
                        "sector": sector,
                        "event": label,
                        "cycle": cycle,
                        "hours": dt[keep] * 24,
                        "loss_pct": 100 * loss[keep],
                    }
                )
            )
            weight = (np.mean(dt[inside]) - tl) / (tr - tl)
            ref = (1 - weight) * np.median(images[left], axis=0) + weight * np.median(
                images[right], axis=0
            )
            diffs.append(ref - np.mean(images[inside], axis=0))
            refs.append(ref)
        if label == "control" or not diffs:
            continue
        diff, ref = np.median(diffs, axis=0), np.median(refs, axis=0)
        peak = np.array(np.unravel_index(diff.argmax(), diff.shape)[::-1])
        src = core_center(diff, peak)
        phot = core_center(ref, center)
        # Differential position relative to the unresolved photocenter of the TIC.
        sky_src = np.array(wcs.pixel_to_world_values(*src))
        sky_ref = np.array(wcs.pixel_to_world_values(*phot))
        offset = (sky_src - sky_ref) * [3600 * np.cos(np.deg2rad(DEC)), 3600]
        locations.append(
            dict(
                sector=sector,
                event=label,
                n_events=len(diffs),
                east_from_photocenter_arcsec=offset[0],
                north_from_photocenter_arcsec=offset[1],
                offset_arcsec=np.hypot(*offset),
                peak_pixel_x=peak[0],
                peak_pixel_y=peak[1],
            )
        )
        if sector == 66 and label == "primary":
            # Keep the derived image used in the figure in a human-readable form.
            pd.DataFrame(
                {
                    "x_from_tic_px": (x - center[0]).ravel(),
                    "y_from_tic_px": (y - center[1]).ravel(),
                    "loss_e_per_s": diff.ravel(),
                }
            ).to_csv(ROOT / "sector-66-image.csv", index=False)
    return footprint, (
        pd.DataFrame(events),
        pd.concat(profiles),
        pd.DataFrame(locations),
    )


def main():
    results = [measure(s) for s in SECTORS]
    pd.DataFrame([footprint for footprint, _ in results]).to_csv(
        ROOT / "coverage.csv", index=False
    )
    parts = [measured for _, measured in results if measured is not None]
    events, profiles, locs = [
        pd.concat(items, ignore_index=True) for items in zip(*parts)
    ]
    events.to_csv(ROOT / "events.csv", index=False)
    locs.to_csv(ROOT / "locations.csv", index=False)
    edges = np.linspace(-3.36, 3.36, 35)
    profiles["bin"] = np.searchsorted(edges, profiles.hours, side="right") - 1
    b = profiles.groupby(["event", "sector", "cycle", "bin"]).loss_pct.median()
    bins = b.groupby(["event", "sector", "bin"]).median().reset_index()
    bins["hours"] = (edges[bins.bin] + edges[bins.bin + 1]) / 2
    bins.to_csv(ROOT / "profile.csv", index=False)
    print(
        events.groupby(["sector", "event"])
        .depth_pct.agg(["size", "median"])
        .to_string()
    )
    print(locs[["sector", "event", "offset_arcsec"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
