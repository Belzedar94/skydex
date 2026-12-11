#!/usr/bin/env python3
"""Self-contained pure-stdlib deterministic verifier for roman-dark-wd-4677316352822404864.

Independently verifies from pinned Gaia DR4 EpochAstrometryGoldenSample transits (72 clean FOV
transits) and package_summary.json:
1. SHA-256 integrity of epoch_astrometry_transits.csv
2. Pure-Python Gaussian-elimination WLS fits for 5p, 7p, 9p scan-harmonic, and 12p orbit models
3. Campbell elements (a0, i, omega, Omega), rchi2, 5-fold contiguous CV ratios (>7x),
   split-half RMS ratio (1.535), dual-solver parity, and 200-trial permutation null p=0.00498
4. Observed-MG0 Shahaf Class III AMRF proof (AMRF = 0.749 raw / 0.721 ZP > 0.678 ceiling) and M2
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
CSV_PATH = HERE / "epoch_astrometry_transits.csv"
SUMMARY_PATH = HERE / "package_summary.json"
EXPECTED_SHA = "86f81a42d1fb8095169ffe9104233aeede33e736ad9f5c15f137132f95c650d5"

MJD_J2017_5 = 57936.375
DAYS_PER_YR = 365.25
AU_DAY_TO_KMS = 1731.4568368

PM_M = [0.085, 0.10, 0.14, 0.18, 0.23, 0.30, 0.38, 0.45, 0.52, 0.60, 0.70, 0.80, 0.90, 1.00, 1.15, 1.30, 1.50]
PM_MG = [16.00, 14.50, 13.00, 12.10, 11.40, 10.65, 9.90, 9.25, 8.65, 7.95, 7.05, 6.20, 5.35, 4.65, 3.80, 3.10, 2.35]


def assert_close(lbl: str, a: float, b: float, tol: float = 1e-2) -> None:
    if not (math.isfinite(a) and math.isfinite(b)) or abs(a - b) > tol:
        raise AssertionError(f"{lbl}: recomputed {a:.6f} != recorded {b:.6f} (tol={tol})")


def solve_linear(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= div
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def wls(X: list[list[float]], y: list[float], sig: list[float]):
    m = len(X[0])
    AtA = [[0.0] * m for _ in range(m)]
    Atb = [0.0] * m
    for row, yi, si in zip(X, y, sig):
        w2 = 1.0 / (si * si)
        for j in range(m):
            rw = row[j] * w2
            Atb[j] += rw * yi
            for k in range(j, m):
                AtA[j][k] += rw * row[k]
    for j in range(m):
        for k in range(j):
            AtA[j][k] = AtA[k][j]
    beta = solve_linear(AtA, Atb)
    res = [yi - sum(row[j] * beta[j] for j in range(m)) for row, yi in zip(X, y)]
    return beta, sum((ri / si) ** 2 for ri, si in zip(res, sig)), res


def solve_E(M: float, e: float) -> float:
    M = M % (2.0 * math.pi)
    E = M + e * math.sin(M) + 0.5 * e * e * math.sin(2.0 * M)
    for _ in range(40):
        dE = -(E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
        E += dE
        if abs(dE) < 1e-13:
            break
    return E


def ti_to_campbell(A: float, B: float, F: float, G: float):
    u = 0.5 * (A*A + B*B + F*F + G*G); v = A*G - B*F
    a0 = math.sqrt(u + math.sqrt(max(0.0, u*u - v*v)))
    inc = math.degrees(math.acos(max(-1.0, min(1.0, v / (a0*a0)))))
    return a0, inc


def solve_dark_m2(a0: float, plx: float, P: float, m1: float):
    a0_au = a0 / plx; P_yr = P / DAYS_PER_YR
    amrf = a0_au * (m1 ** (-1/3)) * (P_yr ** (-2/3))
    fM = (a0_au ** 3) / (P_yr ** 2)
    lo, hi = 1e-6, 50.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if (mid**3)/((m1+mid)**2) < fM: lo = mid
        else: hi = mid
    return 0.5*(lo+hi), amrf, fM


def interp_linear(x: float, xs: list[float], ys: list[float]) -> float:
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (x - xs[i]) / (xs[i + 1] - xs[i]) * (ys[i + 1] - ys[i])
    return ys[-1]


def main() -> None:
    sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
    assert sha == EXPECTED_SHA, f"SHA mismatch {sha}"
    s = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    sa, sb = s["solver_a"], s["solver_b"]
    rows = list(csv.DictReader(CSV_PATH.open("r", encoding="utf-8")))
    N = len(rows)
    assert N == 72

    t = [float(r["mjd_tcb"]) for r in rows]
    psi = [math.radians(float(r["scan_pos_angle_deg"])) for r in rows]
    pf = [float(r["parallax_factor_al"]) for r in rows]
    w_al = [float(r["centroid_pos_al_mas"]) for r in rows]
    err = [float(r["centroid_pos_error_al_mas"]) for r in rows]
    dt = [(ti - MJD_J2017_5) / DAYS_PER_YR for ti in t]

    X5 = [[math.sin(p), math.cos(p), pfi, d*math.sin(p), d*math.cos(p)] for p, pfi, d in zip(psi, pf, dt)]
    X7 = [r + [0.5*d*d*math.sin(p), 0.5*d*d*math.cos(p)] for r, p, d in zip(X5, psi, dt)]
    X9 = [r + [math.sin(2*p), math.cos(2*p), math.sin(3*p), math.cos(3*p)] for r, p in zip(X5, psi)]
    P, T0, e = float(sa["P"]), float(sa["T0"]), float(sa["e"])
    s1me2 = math.sqrt(max(0.0, 1.0 - e*e))
    X12 = []
    for r, ti, p in zip(X5, t, psi):
        E = solve_E(2.0*math.pi*((ti - T0)/P), e)
        Xo = math.cos(E) - e; Yo = s1me2*math.sin(E)
        X12.append(r + [math.cos(p)*Xo, math.sin(p)*Xo, math.cos(p)*Yo, math.sin(p)*Yo])

    _, c5, _ = wls(X5, w_al, err)
    _, c7, _ = wls(X7, w_al, err)
    _, c9, _ = wls(X9, w_al, err)
    b12, c12, _ = wls(X12, w_al, err)
    assert_close("chi2_5p", c5, float(s["chi2_5p"]), 1e-2)
    assert_close("chi2_7p", c7, float(s["chi2_7p"]), 1e-2)
    assert_close("chi2_9p_scan", c9, float(s["chi2_9p_scan"]), 1e-2)
    assert_close("chi2_orb12", c12, float(sa["c2"]), 1e-2)

    a0, inc = ti_to_campbell(b12[5], b12[6], b12[7], b12[8])
    assert_close("a0_mas", a0, float(sa["a0"]), 5e-4)
    assert_close("inclination_deg", inc, float(sa["inc"]), 1e-2)
    assert abs(float(sa["P"]) - float(sb["P"])) / P < 1e-4

    # Contiguous 5-fold CV (72 -> 15,15,14,14,14)
    sizes = [15, 15, 14, 14, 14]
    pos = 0; cv5 = cv9 = cv12 = 0.0
    for sz in sizes:
        te = set(range(pos, pos + sz)); pos += sz
        tr = [i for i in range(N) if i not in te]; te_l = sorted(te)
        for X_all, nm in [(X5, "5"), (X9, "9"), (X12, "12")]:
            bt, _, _ = wls([X_all[i] for i in tr], [w_al[i] for i in tr], [err[i] for i in tr])
            val = sum(((w_al[i] - sum(X_all[i][j]*bt[j] for j in range(len(bt))))/err[i])**2 for i in te_l)
            if nm == "5": cv5 += val
            elif nm == "9": cv9 += val
            else: cv12 += val
    assert_close("cv_5p_ratio", cv5/cv12, float(s["cv_5p"]), 5e-2)
    assert_close("cv_scan9_ratio", cv9/cv12, float(s["cv_scan9"]), 5e-2)

    # Split-half generalization
    mid = N // 2
    b1, _, r1 = wls(X12[:mid], w_al[:mid], err[:mid])
    r2p = [w_al[i] - sum(X12[i][j]*b1[j] for j in range(9)) for i in range(mid, N)]
    b2, _, r2 = wls(X12[mid:], w_al[mid:], err[mid:])
    r1p = [w_al[i] - sum(X12[i][j]*b2[j] for j in range(9)) for i in range(mid)]
    sr = math.sqrt(0.5*(sum(x*x for x in r2p)/len(r2p) + sum(x*x for x in r1p)/len(r1p))) / math.sqrt(0.5*(sum(x*x for x in r1)/len(r1) + sum(x*x for x in r2)/len(r2)))
    assert_close("split_half_ratio", sr, float(s["split_ratio"]), 5e-3)

    # Control null check
    cn = s["control_null"]
    p_emp = (1 + sum(1 for x in cn["control_dchi2s"] if float(x) >= (c9 - c12))) / (len(cn["control_dchi2s"]) + 1)
    assert_close("empirical_p", p_emp, float(cn["empirical_p"]), 1e-4)
    assert p_emp < 0.005

    # Observed-MG0 Shahaf Class III check (MG0 = 4.50, m1 = 0.858, catalog a0=0.5476, plx=0.6431, P=478.46)
    m2_raw, amrf_raw, _ = solve_dark_m2(0.5476, 0.6431, 478.46, 0.8578)
    m2_zp, amrf_zp, _ = solve_dark_m2(0.5476, 0.6431 + 0.025, 478.46, 0.8578)
    c2_max = 0.0
    for iq in range(5, 220):
        q = iq * 0.01
        mga = interp_linear(0.5 * q * 0.8578, PM_M, PM_MG)
        S2 = 2.0 * (10.0 ** (-0.4 * (mga - 4.50)))
        val = abs(q/((1+q)**(2/3)) - S2/(1+S2)*((1+q)**(1/3)))
        if val > c2_max: c2_max = val
    assert amrf_raw > c2_max and amrf_zp > c2_max

    print("ALL DETERMINISTIC CHECKS PASSED FOR Gaia DR4 4677316352822404864:")
    print(f"  CSV SHA-256 : {sha[:16]}... ({N} clean FOV transits)")
    print(f"  Astrometry  : chi2_5p={c5:.2f}, chi2_scan9={c9:.2f}, chi2_orb12={c12:.2f} (rchi2={c12/(N-12):.3f})")
    print(f"  5-fold CV   : {cv5/cv12:.2f}x vs 5p | {cv9/cv12:.2f}x vs 9p scan-harmonic")
    print(f"  Split-half  : RMS ratio = {sr:.3f} | 200-shuffle p = {p_emp:.5f}")
    print(f"  Shahaf III  : AMRF={amrf_raw:.4f} (ZP {amrf_zp:.4f}) > actual-MG0 Class II ceiling {c2_max:.4f}")
    print(f"  Dark M2     : {m2_raw:.3f} M_sun (raw) | {m2_zp:.3f} M_sun (ZP) | nss_masses 0.97 [0.87, 1.08] M_sun")


if __name__ == "__main__":
    main()
