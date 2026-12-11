"""Reconstruct the signed delay prediction from the three TESS campaigns."""

from types import SimpleNamespace
import numpy as np
from astropy.io import fits
from astropy.time import Time
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
from scipy.stats import binned_statistic
from timing import Clock

# TESS time is BJD TDB minus 2457000.
REF = 1500.0


def get_template(time, flux, period):
    bins = np.arange(101) / 100
    phase = ((time - REF) / period) % 1
    prof = binned_statistic(
        phase, flux / np.median(flux), "median", bins=bins
    ).statistic
    grid = (bins[1:] + bins[:-1]) / 2
    good = np.isfinite(prof)
    sm = gaussian_filter1d(
        np.interp(grid, grid[good], prof[good], period=1), 1, mode="wrap"
    )
    peaks = find_peaks(-np.tile(sm, 3), prominence=0.15 * np.ptp(sm), distance=15)[0]
    ids = peaks[(peaks >= 100) & (peaks < 200)] - 100
    if len(ids) != 2:
        raise ValueError(f"Reference profile lacks two dips: {grid[ids]}")
    return grid, sm, grid[ids]


def segment_shift(time, flux, period, center, grid, model):
    phase = ((time - REF) / period - center + 0.5) % 1 - 0.5
    take = abs(phase) < 0.16
    if take.sum() < 24 or min(np.sum((phase[take] > 0)), np.sum((phase[take] < 0))) < 8:
        return np.nan
    phase, flux = phase[take], flux[take]

    def residual(shift):
        y = np.interp(center + phase - shift, grid, model, period=1)
        design = np.column_stack([np.ones_like(y), y - np.mean(y)])
        coef = np.linalg.lstsq(design, flux, rcond=None)[0]
        if coef[1] <= 0:
            return np.inf
        return np.mean((flux - design @ coef) ** 2)

    fit = minimize_scalar(residual, bounds=(-0.045, 0.045), method="bounded")
    return fit.x * period * 1440 if fit.success and abs(fit.x) < 0.0445 else np.nan


def projected_delay(row, t):
    # Gaia NSS t_periastron is relative to the source's Gaia reference epoch.
    t0 = Time(2457936.875 + row.t_periastron, format="jd", scale="tcb").tdb.jd - 2457000
    ecc = row.eccentricity
    anomaly = 2 * np.pi * (t - t0) / row.period
    E = anomaly.copy()
    for _ in range(12):
        E -= (E - ecc * np.sin(E) - anomaly) / (1 - ecc * np.cos(E))
    omega = np.deg2rad(row.arg_periastron)
    a_min = (
        row.semi_amplitude_primary
        * row.period
        * 86400
        * np.sqrt(1 - ecc**2)
        / (2 * np.pi * 299792.458 * 60)
    )
    return a_min * (
        (np.cos(E) - ecc) * np.sin(omega)
        + np.sqrt(1 - ecc**2) * np.sin(E) * np.cos(omega)
    )


def reconstruct(cache, config):
    period = config["inner_period_days"]
    sector_times = []
    measured_shifts = []
    for sector in [59, 73, 86]:
        with fits.open(cache / f"s{sector}.fits") as hdus:
            metadata, columns = hdus[0].header, hdus[1].header
            if (
                metadata["TICID"] != config["target"]["tic"]
                or metadata["SECTOR"] != sector
            ):
                raise ValueError(f"Unexpected target in sector {sector}")
            if columns["TIMESYS"] != "TDB" or columns["BJDREFI"] != 2457000:
                raise ValueError("Unexpected TESS timestamp convention")
            data = hdus[1].data
            time, flux = data["TIME"], data["DET_FLUX"]
            usable = (data["QUALITY"] == 0) & np.isfinite(time) & np.isfinite(flux)
            time, flux = time[usable].astype(float), flux[usable].astype(float)
            order = np.argsort(time)
            time, flux = time[order], flux[order]
        if sector == 59:
            phase, template, centers = get_template(time, flux, period)
            clock = Clock(config["ref_bjd"], period, phase, template, centers)
        # Each of these three sectors is a separate campaign.
        eclipse_shifts = [
            segment_shift(time, flux, period, center, phase, template)
            for center in centers
        ]
        if not np.isfinite(eclipse_shifts).all():
            raise ValueError(f"Could not measure both conjunctions in sector {sector}")
        measured_shifts.append(np.mean(eclipse_shifts))
        sector_times.append(np.mean(time))

    dates = np.array(sector_times)
    design = np.column_stack([np.ones(len(dates)), (dates - dates.mean()) / 365.25])

    def remove_linear_clock(y):
        return y - design @ np.linalg.lstsq(design, y, rcond=None)[0]

    residual = remove_linear_clock(np.asarray(measured_shifts))
    scales = {}
    for name in ["true", "wrong"]:
        geometry = SimpleNamespace(**config[f"{name}_orbit"])
        shape = remove_linear_clock(projected_delay(geometry, dates))
        scales[name] = float((residual @ shape) / (shape @ shape))
    return clock, scales
