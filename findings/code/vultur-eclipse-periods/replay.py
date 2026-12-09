"""Reproduce the catalog crossmatch, TESS event timings, and eclipse locations.

Run with --cache and --out to keep downloaded observations outside the ledger.
The two trial periods are rounded seeds from an exploratory search of QLP data.
"""

import argparse
import hashlib
from io import BytesIO, StringIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares

SOURCE = Path(__file__).resolve().parent
# TIC: (reported event in BTJD, exploratory recurrence seed, template half-width)
CASES = {297958526: (2369.2719, 23.1122, 0.12), 462454008: (1566.8885, 12.197, 0.18)}
SECTORS = {
    297958526: (39, 65, 66, 93, 100, 101, 102, 103),
    462454008: (9, 10, 36, 37, 63, 64, 90),
}
PIXEL_SECTORS = {
    297958526: (39, 65, 66, 93, 100, 101, 102),
    462454008: SECTORS[462454008],
}
EARLY_LAST = {297958526: 66, 462454008: 37}
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"


def download(dest, url, params):
    if not dest.is_file():
        response = requests.get(url, params=params, timeout=150)
        response.raise_for_status()
        if dest.suffix == ".fits" and response.content[:6] != b"SIMPLE":
            raise ValueError(f"Invalid FITS product: {dest.name}")
        if dest.suffix == ".zip" and response.content[:2] != b"PK":
            raise ValueError(f"Invalid cutout: {dest.name}")
        tmp = dest.with_suffix(dest.suffix + ".part")
        tmp.write_bytes(response.content)
        tmp.replace(dest)
    return dest


def get_catalog(cache, sample):
    names = ["TIC", "GaiaDR3", "score"]
    for pipeline in ["QLP", "SPOC"]:
        for year in range(1, 5):
            names.extend(f"{key}{pipeline}y{year}" for key in ["t0", "Per", "score"])
    ids = sample.tic.astype(str).tolist() + ["462454007"]
    path = download(
        cache / "ijs-ledger.tsv",
        VIZIER,
        {
            "-source": "J/A+A/691/A242/obaf-eb1",
            "TIC": ",".join(ids),
            "-out": ",".join(names),
            "-out.max": "100",
        },
    )
    lines = [
        x for x in path.read_text().splitlines() if x and not x.startswith(("#", "-"))
    ]
    if len(lines) < 3 or "#INFO\tError=" in path.read_text():
        raise ValueError("No valid VizieR table")
    rows = pd.read_csv(
        StringIO("\n".join([lines[0]] + lines[2:])), sep="\t", dtype=str
    ).apply(lambda c: c.str.strip())
    rows["tic"] = rows.TIC.astype(int)
    combined = sample.merge(
        rows.drop(columns="TIC"), on="tic", how="left", validate="one_to_one"
    )
    combined["exact_catalog_id"] = combined.GaiaDR3.notna()
    # Keep null periods and the archive's negative placeholders distinct.
    return combined, rows


def get_qlp(cache, tic, s):
    pad = f"{tic:016d}"
    group = "/".join(pad[i : i + 4] for i in range(0, 16, 4))
    uri = f"mast:HLSP/qlp/s{s:04d}/{group}/hlsp_qlp_tess_ffi_s{s:04d}-{pad}_tess_v01_llc.fits"
    path = download(
        cache / f"{tic}-{s:03d}.fits",
        "https://mast.stsci.edu/api/v0.1/Download/file",
        {"uri": uri},
    )
    with fits.open(path) as h:
        assert h[0].header["SECTOR"] == s and int(h[0].header["TICID"]) == tic
        assert h[1].header["TIMESYS"] == "TDB" and h[1].header["BJDREFI"] == 2457000
    return path


def lc(p, col=None):
    with fits.open(p) as h:
        tab = h[1].data
        col = col or (
            "KSPSAP_FLUX" if "KSPSAP_FLUX" in h[1].columns.names else "DET_FLUX"
        )
        t = tab["TIME"].astype(float)
        f = tab[col].astype(float)
        m = np.isfinite(t) & np.isfinite(f) & (tab["QUALITY"] == 0)
        t = t[m]
        f = f[m]
        f = f / np.median(f)
    return t, f


def measure(t, y, epoch, half):
    sel = abs(t - epoch) < 0.50
    x = t[sel] - epoch
    y = y[sel]
    side = abs(x) > 0.25
    if sum(x < -0.25) < 3 or sum(x > 0.25) < 3 or np.min(abs(x), initial=1) > 0.04:
        return
    coeff = np.polyfit(x[side], y[side], 1)
    z = y - np.polyval(coeff, x)
    mad = max(1e-5, 1.4826 * np.median(abs(z[side] - np.median(z[side]))))

    def model(b):
        center, hw, flat, depth, intercept, sl = b
        template = np.clip((hw - np.abs(x - center)) / (hw * (1 - flat)), 0, 1)
        return intercept + sl * x - depth * template

    opt = least_squares(
        lambda b: (z - model(b)) / mad,
        [0, half, 0.26, max(0.0002, -np.nanpercentile(z, 5)), 0, 0],
        bounds=(
            [-0.115, 0.023, 0.02, 0, -0.04, -0.08],
            [0.115, 0.24, 0.95, 0.20, 0.04, 0.08],
        ),
        loss="soft_l1",
        max_nfev=120,
    )
    center, hw, flat, depth, *_ = opt.x
    full = abs(x - center) < hw
    core = abs(x - center) < hw * 0.55
    if sum(core) < 2 or sum(full) < 3:
        return
    return dict(
        t=epoch + center,
        depth=depth,
        width_h=hw * 48,
        noise=mad,
        n=len(x),
        ncore=sum(core),
        flat=flat,
    )


def pixel_position(path, row, centers):
    tic, s, _ = path.stem.split("-")
    tic = int(tic)
    s = int(s)
    with (
        ZipFile(path) as z,
        fits.open(
            BytesIO(z.read(next(k for k in z.namelist() if k.endswith(".fits"))))
        ) as h,
    ):
        assert (
            h[0].header["SECTOR"] == s
            and h[1].header["BJDREFI"] == 2457000
            and h[1].header["TIMESYS"] == "TDB"
        )
        d = h[1].data
        m = (
            (d["QUALITY"] == 0)
            & np.isfinite(d["TIME"])
            & np.isfinite(d["FLUX"]).all(axis=(1, 2))
        )
        t = d["TIME"][m]
        cube = d["FLUX"][m].astype(float)
        w = WCS(h[2].header)
    duration = CASES[tic][2]
    events = []
    base = []
    for when in centers:
        delta = t - when
        left = (delta > -0.40) & (delta < -0.20)
        right = (delta > 0.20) & (delta < 0.40)
        on = abs(delta) < duration * 0.47
        if min(left.sum(), right.sum(), on.sum()) < 2:
            continue
        # Interpolate the two bracketing reference frames to the in-event time.
        frac = (np.mean(delta[on]) - np.median(delta[left])) / (
            np.median(delta[right]) - np.median(delta[left])
        )
        base.append(
            (1 - frac) * np.median(cube[left], axis=0)
            + frac * np.median(cube[right], axis=0)
        )
        events.append(base[-1] - np.median(cube[on], axis=0))
    if not events:
        return
    image = np.mean(events, axis=0)
    ref = np.mean(base, axis=0)

    # Fit the bright positive core with an elliptical Gaussian and a sloped background.
    def fit(img, initial):
        x0, y0 = initial
        yy, xx = np.indices(img.shape)
        mask = np.hypot(xx - x0, yy - y0) < 3.3
        x = xx[mask] - x0
        y = yy[mask] - y0
        val = img[mask]

        def model(b):
            x1, y1, sx, sy, rho, amp, bg, bx, by = b
            dx = (x - x1) / sx
            dy = (y - y1) / sy
            return (
                bg
                + bx * x
                + by * y
                + amp
                * np.exp(-0.5 * (dx**2 + dy**2 - 2 * rho * dx * dy) / (1 - rho**2))
            )

        par = least_squares(
            lambda b: model(b) - val,
            [0, 0, 0.8, 0.8, 0, np.ptp(val), min(val), 0, 0],
            bounds=(
                [-2, -2, 0.45, 0.45, -0.7, 0, -np.inf, -np.inf, -np.inf],
                [2, 2, 2, 2, 0.7, np.inf, np.inf, np.inf, np.inf],
            ),
        ).x
        return np.array([x0 + par[0], y0 + par[1]])

    xy = np.array(w.all_world2pix(row.ra_deg, row.dec_deg, 0))
    yp, xp = np.unravel_index(np.argmax(image), image.shape)
    src = fit(image, (xp, yp))
    static = fit(ref, xy)
    # Register against the bright source centroid (may be biased by blending).
    diff = src - static
    test = src - static + xy
    ra, dec = w.all_pix2world(*test, 0)
    raw_ra, raw_dec = w.all_pix2world(*src, 0)
    return [
        tic,
        s,
        len(events),
        *diff,
        float(ra),
        float(dec),
        float(raw_ra),
        float(raw_dec),
        np.max(image),
    ]


def fixed_depth(t, y, at, half):
    dt = np.median(np.diff(t))
    delta = t - at
    groups = [
        (delta > -0.45) & (delta < -0.24),
        abs(delta) < half * 0.50,
        (delta > 0.24) & (delta < 0.45),
    ]
    for m, span in zip(groups, (0.21, half, 0.21)):
        if m.sum() < max(2, 0.48 * span / dt):
            return np.nan
    l, c, r = groups
    alpha = (np.median(t[c]) - np.median(t[l])) / (np.median(t[r]) - np.median(t[l]))
    return float(
        (1 - alpha) * np.median(y[l]) + alpha * np.median(y[r]) - np.median(y[c])
    )


def run(cache, out):
    cache.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    sample = pd.read_csv(SOURCE / "vultur-sample.csv")
    sources = sample.set_index("tic")
    cross, rows = get_catalog(cache, sample)
    cross.to_csv(out / "catalog-crossmatch.csv", index=False)
    rows[rows.tic == 462454007].to_csv(out / "catalog-neighbor.csv", index=False)
    measurements = []
    positions = []
    profiles = []
    controls = []
    receipts = []
    for tic, (epoch, seed, half) in CASES.items():
        series = {}
        for s in SECTORS[tic]:
            path = get_qlp(cache, tic, s)
            t, y = lc(path)
            series[s] = (t, y)
            receipts.append(
                (tic, s, "QLP", hashlib.sha256(path.read_bytes()).hexdigest())
            )
            for k in range(
                int(np.ceil((t.min() - epoch) / seed)),
                int(np.floor((t.max() - epoch) / seed)) + 1,
            ):
                m = measure(t, y, epoch + k * seed, half)
                if m is None:
                    continue
                measurements.append(dict(tic=tic, sector=s, cycle=k, **m))
                delta = t - m["t"]
                mask = abs(delta) < 0.48
                side = (abs(delta) > 0.24) & mask
                fit = np.polyfit(delta[side], y[side], 1)
                resid = 100 * (y[mask] - np.polyval(fit, delta[mask]))
                hours = 24 * delta[mask]
                edges = np.arange(-7.5, 7.501, 0.5)
                for lo, hi in zip(edges, edges[1:]):
                    b = (hours >= lo) & (hours < hi)
                    if b.any():
                        profiles.append(
                            (tic, s, k, (lo + hi) / 2, float(np.median(resid[b])))
                        )
        events = pd.DataFrame(x for x in measurements if x["tic"] == tic)
        early = events[events.sector <= EARLY_LAST[tic]]
        p0, t0 = np.polyfit(early.cycle, early.t, 1)
        period, ep = np.polyfit(events.cycle, events.t, 1)
        for item in measurements:
            if item["tic"] == tic:
                item["early_prediction_error_min"] = (
                    item["t"] - t0 - item["cycle"] * p0
                ) * 1440
        for shift in np.arange(64) / 64:
            vals = []
            for t, y in series.values():
                ref = ep + shift * period
                for k in range(
                    int(np.ceil((t.min() - ref) / period)),
                    int(np.floor((t.max() - ref) / period)) + 1,
                ):
                    v = fixed_depth(t, y, ref + period * k, half)
                    if np.isfinite(v):
                        vals.append(v)
            controls.append(
                (
                    tic,
                    shift,
                    len(vals),
                    float(np.median(vals)) * 1e6 if vals else np.nan,
                )
            )
        for s in PIXEL_SECTORS[tic]:
            row = sources.loc[tic]
            path = download(
                cache / f"{tic}-{s}-13.zip",
                "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                dict(ra=row.ra_deg, dec=row.dec_deg, x=13, y=13, units="px", sector=s),
            )
            pos = pixel_position(path, row, events.loc[events.sector == s, "t"])
            if pos is None:
                raise ValueError(f"No usable eclipse image for TIC {tic}, sector {s}")
            positions.append(pos)
            # FITS payloads, independent of outer ZIP container timestamps.
            with ZipFile(path) as archive:
                data = archive.read(
                    next(n for n in archive.namelist() if n.endswith(".fits"))
                )
                receipts.append(
                    (tic, s, "TESScut FITS", hashlib.sha256(data).hexdigest())
                )
    pd.DataFrame(measurements).to_csv(out / "timings.csv", index=False)
    pd.DataFrame(
        positions,
        columns="tic sector usable_events dx_reference_px dy_reference_px reg_ra reg_dec wcs_ra wcs_dec peak".split(),
    ).to_csv(out / "positions.csv", index=False)
    pd.DataFrame(
        profiles, columns="tic sector cycle hours flux_change_pct".split()
    ).to_csv(out / "profiles.csv", index=False)
    pd.DataFrame(
        controls, columns="tic phase_offset covered_windows median_depth_ppm".split()
    ).to_csv(out / "phase-controls.csv", index=False)
    pd.DataFrame(receipts, columns="tic sector product sha256".split()).to_csv(
        out / "receipts.csv", index=False
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--cache", type=Path, required=True)
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    run(args.cache, args.out)
