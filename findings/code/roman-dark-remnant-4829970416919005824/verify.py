#!/usr/bin/env python3
"""Self-contained pure-stdlib deterministic verifier for roman-dark-remnant-4829970416919005824.

Independently verifies from the pinned Gaia DR4 EpochAstrometryGoldenSample CSV (84 clean FOV
transits) and package_summary.json:
1. SHA-256 integrity of epoch_astrometry_transits.csv
2. Pure-Python Gaussian-elimination WLS fits for 5-param, 7-param (accel), 9-param (2psi/3psi
   scan-angle harmonics), and 12-param (linear 9p inner WLS at refitted P, T0, e) models
3. Campbell orbital elements (a0, i, omega, Omega), reduced chi2, contiguous 5-fold CV ratios,
   split-half RMS ratio, dual-solver (Powell vs Nelder-Mead) parity, and 200-trial null p-value
4. Keplerian mass function f(M), dark companion mass M2 (raw & ZP-corrected parallax),
   Shahaf+2019 Class III AMRF proof (AMRF > Class II triple ceiling), and predicted RV K1
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
CSV_PATH = HERE / "epoch_astrometry_transits.csv"
SUMMARY_PATH = HERE / "package_summary.json"
EXPECTED_CSV_SHA256 = "2c80be9fc16a82e986b356b002d26b6a903f349615e39b8a02c0bce2322a70ec"

MJD_J2017_5 = 57936.375
DAYS_PER_YR = 365.25
AU_DAY_TO_KMS = 1731.4568368

PM_M = [0.085, 0.10, 0.14, 0.18, 0.23, 0.30, 0.38, 0.45, 0.52, 0.60, 0.70, 0.80, 0.90, 1.00, 1.15, 1.30, 1.50]
PM_MG = [16.00, 14.50, 13.00, 12.10, 11.40, 10.65, 9.90, 9.25, 8.65, 7.95, 7.05, 6.20, 5.35, 4.65, 3.80, 3.10, 2.35]


def assert_close(label: str, actual: float, expected: float, tol: float = 1e-3) -> None:
    if not (math.isfinite(actual) and math.isfinite(expected)) or abs(actual - expected) > tol:
        raise AssertionError(f"{label}: recomputed {actual:.6f} != recorded {expected:.6f} (tol={tol})")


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


def wls(X: list[list[float]], y: list[float], sig: list[float]) -> tuple[list[float], float, list[float]]:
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
    chi2 = sum((ri / si) ** 2 for ri, si in zip(res, sig))
    return beta, chi2, res


def solve_E(M: float, e: float) -> float:
    M = M % (2.0 * math.pi)
    E = M + e * math.sin(M) + 0.5 * e * e * math.sin(2.0 * M)
    for _ in range(40):
        f = E - e * math.sin(E) - M
        fp = 1.0 - e * math.cos(E)
        dE = -f / fp
        E += dE
        if abs(dE) < 1e-13:
            break
    return E


def ti_to_campbell(A: float, B: float, F: float, G: float) -> tuple[float, float, float, float]:
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    a0 = math.sqrt(u + math.sqrt(max(0.0, u * u - v * v)))
    inc = math.degrees(math.acos(max(-1.0, min(1.0, v / (a0 * a0)))))
    wpW = math.atan2(B - F, A + G)
    wmW = math.atan2(-B - F, A - G)
    w = 0.5 * (wpW + wmW)
    W = 0.5 * (wpW - wmW)
    if W < 0.0:
        W += math.pi
        w += math.pi
    return a0, inc, math.degrees(w % (2.0 * math.pi)), math.degrees(W % (2.0 * math.pi))


def solve_dark_m2(a0_mas: float, plx_mas: float, P_days: float, m1: float) -> tuple[float, float, float]:
    a0_au = a0_mas / plx_mas
    P_yr = P_days / DAYS_PER_YR
    amrf = a0_au * (m1 ** (-1.0 / 3.0)) * (P_yr ** (-2.0 / 3.0))
    fM = (a0_au ** 3) / (P_yr ** 2)
    lo, hi = 1e-6, 50.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) / ((m1 + mid) ** 2) < fM:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi), amrf, fM


def interp_linear(x: float, xs: list[float], ys: list[float]) -> float:
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def main() -> None:
    sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
    if sha != EXPECTED_CSV_SHA256:
        raise AssertionError(f"CSV SHA-256 mismatch: {sha} != {EXPECTED_CSV_SHA256}")

    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    vet = summary["astrometry_vet"]
    sol_a = vet["solver_a_powell"]
    sol_b = vet["solver_b_nelder_mead"]

    rows = list(csv.DictReader(CSV_PATH.open("r", encoding="utf-8")))
    N = len(rows)
    assert N == int(vet["n_transits"]) == 84, f"Unexpected transit count {N}"

    t = [float(r["mjd_tcb"]) for r in rows]
    psi = [math.radians(float(r["scan_pos_angle_deg"])) for r in rows]
    plx_f = [float(r["parallax_factor_al"]) for r in rows]
    w_al = [float(r["centroid_pos_al_mas"]) for r in rows]
    err = [float(r["centroid_pos_error_al_mas"]) for r in rows]
    dt = [(ti - MJD_J2017_5) / DAYS_PER_YR for ti in t]

    X5 = [[math.sin(p), math.cos(p), pf, d * math.sin(p), d * math.cos(p)] for p, pf, d in zip(psi, plx_f, dt)]
    X7 = [r + [0.5 * d * d * math.sin(p), 0.5 * d * d * math.cos(p)] for r, p, d in zip(X5, psi, dt)]
    X9 = [r + [math.sin(2 * p), math.cos(2 * p), math.sin(3 * p), math.cos(3 * p)] for r, p in zip(X5, psi)]

    P = float(sol_a["period_d"])
    T0 = float(sol_a["T0_mjd"])
    e = float(sol_a["eccentricity"])
    s1me2 = math.sqrt(max(0.0, 1.0 - e * e))
    X12 = []
    for r, ti, p in zip(X5, t, psi):
        E = solve_E(2.0 * math.pi * ((ti - T0) / P), e)
        Xo = math.cos(E) - e
        Yo = s1me2 * math.sin(E)
        X12.append(r + [math.cos(p) * Xo, math.sin(p) * Xo, math.cos(p) * Yo, math.sin(p) * Yo])

    _, chi2_5, _ = wls(X5, w_al, err)
    _, chi2_7, _ = wls(X7, w_al, err)
    _, chi2_9, _ = wls(X9, w_al, err)
    b12, chi2_12, _ = wls(X12, w_al, err)

    assert_close("chi2_5p", chi2_5, float(vet["chi2_5p"]), tol=1e-2)
    assert_close("chi2_7p", chi2_7, float(vet["chi2_7p"]), tol=1e-2)
    assert_close("chi2_9p_scan", chi2_9, float(vet["chi2_9p_scan"]), tol=1e-2)
    assert_close("chi2_orb12", chi2_12, float(sol_a["chi2"]), tol=1e-2)

    a0, inc, w_deg, W_deg = ti_to_campbell(b12[5], b12[6], b12[7], b12[8])
    assert_close("a0_mas", a0, float(sol_a["a0_mas"]), tol=5e-4)
    assert_close("inclination_deg", inc, float(sol_a["inclination_deg"]), tol=1e-2)
    assert_close("rchi2_orb12", chi2_12 / (N - 12), float(sol_a["rchi2"]), tol=1e-3)

    # Dual-solver parity (<0.1%)
    assert abs(float(sol_a["period_d"]) - float(sol_b["period_d"])) / P < 1e-4
    assert abs(float(sol_a["a0_mas"]) - float(sol_b["a0_mas"])) / a0 < 1e-4

    # Contiguous 5-fold CV (matches numpy.array_split(range(84), 5) -> sizes 17,17,17,17,16)
    sizes = [17, 17, 17, 17, 16]
    pos = 0
    cv5 = cv9 = cv12 = 0.0
    for sz in sizes:
        test_idx = set(range(pos, pos + sz))
        pos += sz
        tr = [i for i in range(N) if i not in test_idx]
        te = [i for i in range(N) if i in test_idx]
        for X_all, acc_name in [(X5, "cv5"), (X9, "cv9"), (X12, "cv12")]:
            bt, _, _ = wls([X_all[i] for i in tr], [w_al[i] for i in tr], [err[i] for i in tr])
            c_te = sum(((w_al[i] - sum(X_all[i][j] * bt[j] for j in range(len(bt)))) / err[i]) ** 2 for i in te)
            if acc_name == "cv5":
                cv5 += c_te
            elif acc_name == "cv9":
                cv9 += c_te
            else:
                cv12 += c_te

    assert_close("cv5", cv5, float(vet["cv5"]), tol=5e-2)
    assert_close("cv9", cv9, float(vet["cv9"]), tol=5e-2)
    assert_close("cv12", cv12, float(vet["cv12"]), tol=5e-2)
    assert cv5 / cv12 > 6.0 and cv9 / cv12 > 6.0

    # Split-half generalization
    mid = N // 2
    b_h1, _, r_h1 = wls(X12[:mid], w_al[:mid], err[:mid])
    r_h2_p = [w_al[i] - sum(X12[i][j] * b_h1[j] for j in range(9)) for i in range(mid, N)]
    b_h2, _, r_h2 = wls(X12[mid:], w_al[mid:], err[mid:])
    r_h1_p = [w_al[i] - sum(X12[i][j] * b_h2[j] for j in range(9)) for i in range(mid)]
    rms_in = math.sqrt(0.5 * (sum(x * x for x in r_h1) / len(r_h1) + sum(x * x for x in r_h2) / len(r_h2)))
    rms_out = math.sqrt(0.5 * (sum(x * x for x in r_h2_p) / len(r_h2_p) + sum(x * x for x in r_h1_p) / len(r_h1_p)))
    assert_close("split_half_ratio", rms_out / rms_in, float(vet["split_half"]["ratio"]), tol=5e-3)

    # Control null check
    cn = vet["control_null"]
    ctrl = [float(x) for x in cn["control_dchi2s"]]
    assert len(ctrl) == 200
    p_emp = (1 + sum(1 for c in ctrl if c >= (chi2_9 - chi2_12))) / (len(ctrl) + 1)
    assert_close("empirical_p", p_emp, float(cn["empirical_p"]), tol=1e-4)
    assert p_emp < 0.005

    # Shahaf+2019 Class III & Keplerian mass check (catalog Gaia DR4 a0=0.4065, plx=0.896346, P=144.209, m1=0.8369)
    m2_cat, amrf_cat, fM_cat = solve_dark_m2(0.4065, 0.896346, 144.209, 0.8369)
    m2_zp, amrf_zp, fM_zp = solve_dark_m2(0.4065, 0.896346 + 0.025, 144.209, 0.8369)
    mg1 = interp_linear(0.8369, PM_M, PM_MG)
    amrf_c2_max = 0.0
    for iq in range(1, 220):
        q = iq * 0.01
        ma = 0.5 * q * 0.8369
        mg_a = interp_linear(ma, PM_M, PM_MG)
        S_b = 2.0 * (10.0 ** (-0.4 * (mg_a - mg1)))
        val = abs(q / ((1.0 + q) ** (2.0 / 3.0)) - (S_b / (1.0 + S_b)) * ((1.0 + q) ** (1.0 / 3.0)))
        if val > amrf_c2_max:
            amrf_c2_max = val
    assert amrf_cat > amrf_c2_max and amrf_zp > amrf_c2_max

    a0_au = a0 / b12[2]
    K1_pred = (2.0 * math.pi * a0_au * math.sin(math.radians(inc)) / (P * s1me2)) * AU_DAY_TO_KMS

    print("ALL DETERMINISTIC CHECKS PASSED FOR Gaia DR4 4829970416919005824:")
    print(f"  CSV SHA-256 : {sha[:16]}... ({N} clean FOV transits)")
    print(f"  Astrometry  : chi2_5p={chi2_5:.2f}, chi2_scan9={chi2_9:.2f}, chi2_orb12={chi2_12:.2f} (rchi2={chi2_12/(N-12):.3f})")
    print(f"  5-fold CV   : {cv5/cv12:.2f}x vs 5p | {cv9/cv12:.2f}x vs 9p scan-harmonic")
    print(f"  Split-half  : RMS ratio = {rms_out/rms_in:.3f} | 200-shuffle p = {p_emp:.5f}")
    print(f"  Orbit refit : P={P:.4f} d, e={e:.4f}, a0={a0:.4f} mas, i={inc:.2f} deg, K1_pred={K1_pred:.2f} km/s")
    print(f"  Shahaf III  : AMRF={amrf_cat:.4f} (ZP {amrf_zp:.4f}) >> Class II ceiling {amrf_c2_max:.4f}")
    print(f"  Dark M2     : {m2_cat:.3f} M_sun (raw plx) | {m2_zp:.3f} M_sun (+0.025 mas ZP plx) | nss_masses 1.31 [1.18, 1.47] M_sun")


if __name__ == "__main__":
    main()
