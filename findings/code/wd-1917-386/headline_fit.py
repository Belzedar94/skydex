#!/usr/bin/env python3
"""Headline acceleration fit for WD 1917+386 from its 90 Gaia DR4 transits.

A short, separate implementation of the central fits in
'An Astrometric Anomaly in WD 1917+386: Companion Constraints and Calibration Tests'
(full package: https://github.com/robertmartin8/WD1917). It solves the weighted
normal equations directly, whereas the paper's scripts use a least-squares driver.
It reads the same transit table, so it checks the arithmetic, not the data.

Run:  python3 findings/code/wd-1917-386/headline_fit.py
Needs numpy only. Writes annual_displacements.csv next to this file.

Model, per transit:  w = dE sin(psi) + dN cos(psi) + parallax_factor * parallax
with dE, dN linear in time (5 parameters) or quadratic in time (7 parameters).
Times are years from J2017.5. Displacements are in mas.
"""
import csv
import math
from pathlib import Path
from statistics import NormalDist

import numpy as np

HERE = Path(__file__).resolve().parent
T_REF_DAY = 2739.375      # t_day value of J2017.5
ERROR_SCALE = 1.28        # transit-error inflation adopted in the paper
REFOCUS = 2018.921        # Gaia refocus of 3 December 2018
EARLY_END = 2019.0

# Gaia DR4 gaiadr4.nss_acceleration_astro row for source 2052891361294411520
# (solution_type JerkColour), read from the Gaia Archive on 2026-12-09.
CAT_ACC_E, CAT_ACC_E_ERR = -0.09521538281450982, 0.0090578
CAT_ACC_N, CAT_ACC_N_ERR = 0.030887944044282037, 0.009275981


def solve(X, y, sigma):
    """Weighted least squares through the normal equations."""
    wgt = 1.0 / sigma**2
    normal = X.T @ (X * wgt[:, None])
    beta = np.linalg.solve(normal, X.T @ (y * wgt))
    chi2 = float(np.sum(wgt * (y - X @ beta) ** 2))
    return beta, np.linalg.inv(normal), chi2


def z_from_dchi2(dchi2, scale):
    """Two-sided Gaussian equivalent for two extra parameters at a fixed error scale."""
    p = math.exp(-dchi2 / (2.0 * scale**2))
    return NormalDist().inv_cdf(1.0 - p / 2.0)


def main():
    with open(HERE / "wd1917_transits.csv", newline="") as fh:
        rows = list(csv.DictReader(fh))
    col = lambda name: np.array([float(r[name]) for r in rows])
    t = (col("t_day") - T_REF_DAY) / 365.25
    year = 2017.5 + t
    psi, pf, w, sigma = col("psi"), col("pf"), col("w"), col("e")
    sin, cos = np.sin(psi), np.cos(psi)
    scan = np.column_stack((sin, cos))

    X5 = np.column_stack((sin, cos, t * sin, t * cos, pf))
    X7 = np.column_stack((X5, 0.5 * t**2 * sin, 0.5 * t**2 * cos))
    b5, _, chi5 = solve(X5, w, sigma)
    b7, cov7, chi7 = solve(X7, w, sigma)

    acc_e, acc_n = b7[5], b7[6]
    cov_acc = cov7[5:7, 5:7] * ERROR_SCALE**2
    amp = math.hypot(acc_e, acc_n)
    grad_amp = np.array([acc_e, acc_n]) / amp
    amp_err = math.sqrt(grad_amp @ cov_acc @ grad_amp)
    pa = math.degrees(math.atan2(acc_e, acc_n)) % 360.0
    grad_pa = np.array([acc_n, -acc_e]) / amp**2
    pa_err = math.degrees(math.sqrt(grad_pa @ cov_acc @ grad_pa))

    print(f"transits: {len(w)}   epoch range: {year.min():.2f}-{year.max():.2f}")
    print(f"chi2 (5 parameters): {chi5:.1f}")
    print(f"chi2 (7 parameters): {chi7:.1f}   dof = {len(w) - 7}")
    print(f"delta chi2 for acceleration: {chi5 - chi7:.1f}"
          f"   ({z_from_dchi2(chi5 - chi7, ERROR_SCALE):.2f} sigma at {ERROR_SCALE}x errors)")
    print(f"acceleration east : {acc_e:+.4f} +/- {math.sqrt(cov_acc[0, 0]):.4f} mas/yr^2")
    print(f"acceleration north: {acc_n:+.4f} +/- {math.sqrt(cov_acc[1, 1]):.4f} mas/yr^2")
    print(f"amplitude: {amp:.3f} +/- {amp_err:.3f} mas/yr^2   position angle: {pa:.0f} +/- {pa_err:.0f} deg")

    early = year <= EARLY_END
    _, _, e5 = solve(X5[early], w[early], sigma[early])
    _, _, e7 = solve(X7[early], w[early], sigma[early])
    print(f"through {EARLY_END}: {int(early.sum())} transits, delta chi2 = {e5 - e7:.2f}"
          f"   (after: {int((~early).sum())} transits)")

    after = (year >= REFOCUS).astype(float)
    Xstep = np.column_stack((X5, sin * after, cos * after))
    bstep, _, chi_step = solve(Xstep, w, sigma)
    step = math.hypot(bstep[5], bstep[6])
    step_pa = math.degrees(math.atan2(bstep[5], bstep[6])) % 360.0
    print(f"position step at {REFOCUS} instead of acceleration: chi2 = {chi_step:.1f},"
          f" step = {step:.3f} mas at {step_pa:.0f} deg")

    cat_amp = math.hypot(CAT_ACC_E, CAT_ACC_N)
    cat_pa = math.degrees(math.atan2(CAT_ACC_E, CAT_ACC_N)) % 360.0
    print(f"Gaia DR4 catalogue acceleration (JerkColour, which also fits a jerk and pseudocolour):"
          f" {cat_amp:.3f} mas/yr^2 at {cat_pa:.0f} deg")
    print(f"  east  {CAT_ACC_E:+.4f} +/- {CAT_ACC_E_ERR:.4f}   north {CAT_ACC_N:+.4f} +/- {CAT_ACC_N_ERR:.4f}")

    # Annual east/north offsets from straight-line motion (paper Fig. 1): data, the
    # step model binned the same way, and the smooth acceleration curve.
    reference = X5[:, :4] @ b5[:4] + pf * b7[4]
    step_model = Xstep @ bstep
    out = HERE / "annual_displacements.csv"
    with open(out, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["row", "year", "n_transits", "east_mas", "east_err_mas", "north_mas",
                     "north_err_mas", "step_east_mas", "step_north_mas"])
        for start in np.arange(2014.5, 2020.0):
            sel = (year >= start) & (year < start + 1.0)
            val, cov, _ = solve(scan[sel], (w - reference)[sel], sigma[sel])
            err = ERROR_SCALE * np.sqrt(np.diag(cov))
            stp, _, _ = solve(scan[sel], (step_model - reference)[sel], sigma[sel])
            wr.writerow(["annual", f"{year[sel].mean():.4f}", int(sel.sum()),
                         f"{val[0]:.4f}", f"{err[0]:.4f}", f"{val[1]:.4f}", f"{err[1]:.4f}",
                         f"{stp[0]:.4f}", f"{stp[1]:.4f}"])
        for tt in np.linspace(t.min(), t.max(), 27):
            curve = [b7[j] - b5[j] + tt * (b7[j + 2] - b5[j + 2]) + 0.5 * tt**2 * b7[j + 5]
                     for j in (0, 1)]
            wr.writerow(["acceleration_curve", f"{2017.5 + tt:.4f}", "",
                         f"{curve[0]:.4f}", "", f"{curve[1]:.4f}", "", "", ""])
    print(f"wrote {out.name}")


if __name__ == "__main__":
    main()
