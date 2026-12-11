#!/usr/bin/env python3
"""Pure-stdlib offline verification script for Gaia DR4 3761967700017684736 (gaia-dr4-ns-3761967700017684736).
Re-runs 5-parameter single-star, 9-parameter scan-harmonic null, and 12-parameter
Keplerian orbital WLS fits directly from pinned Gaia DR4 EpochAstrometryGoldenSample
FOV transits and verifies chi2, rchi2, 5-fold CV, split-half stability, and SHA-256.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "epoch_astrometry_transits.csv"
SUMMARY_PATH = HERE / "package_summary.json"
EXPECTED_SHA256 = "88fb7704d6d93c49714d0c3bd2da964544c180ef2a72816c863dbf45a301cb8c"
T0_AST = 57936.375
P_ORBIT = 251.7496
E_ORBIT = 0.1702
PHI0_ORBIT = 0.3767


def solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= div
        for r in range(n):
            if r != col:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def wls(X: list[list[float]], y: list[float], sig: list[float]) -> tuple[list[float], float, list[float]]:
    p = len(X[0])
    AtA = [[0.0] * p for _ in range(p)]
    Atb = [0.0] * p
    for row, yi, si in zip(X, y, sig):
        w = 1.0 / (si * si)
        for i in range(p):
            Atb[i] += w * row[i] * yi
            for j in range(i, p):
                AtA[i][j] += w * row[i] * row[j]
    for i in range(p):
        for j in range(i):
            AtA[i][j] = AtA[j][i]
    coef = solve_linear_system(AtA, Atb)
    res = [yi - sum(c * x for c, x in zip(coef, row)) for row, yi in zip(X, y)]
    chi2 = sum((r / s) ** 2 for r, s in zip(res, sig))
    return coef, chi2, res


def solve_E(M: float, e: float) -> float:
    M = M % (2.0 * math.pi)
    E = M + e * math.sin(M) + 0.5 * e * e * math.sin(2.0 * M)
    for _ in range(25):
        E -= (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
    return E


def main() -> None:
    sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
    assert sha == EXPECTED_SHA256, f"CSV SHA-256 mismatch: {sha} != {EXPECTED_SHA256}"

    rows = list(csv.DictReader(CSV_PATH.open()))
    t = [float(r["transit_time_mjd"]) for r in rows]
    psi = [float(r["scan_pos_angle_rad"]) for r in rows]
    pf = [float(r["parallax_factor_al"]) for r in rows]
    y = [float(r["centroid_pos_al_mas"]) for r in rows]
    sig = [float(r["centroid_pos_error_al_mas"]) for r in rows]
    N = len(t)

    X5, X9, X12 = [], [], []
    for ti, ps, pfi in zip(t, psi, pf):
        ty = (ti - T0_AST) / 365.25
        s, c = math.sin(ps), math.cos(ps)
        r5 = [s, c, s * ty, c * ty, pfi]
        r9 = r5 + [math.cos(2 * ps), math.sin(2 * ps), math.cos(3 * ps), math.sin(3 * ps)]
        M = 2.0 * math.pi * ((ti - T0_AST) / P_ORBIT) + PHI0_ORBIT
        E = solve_E(M, E_ORBIT)
        Xo = math.cos(E) - E_ORBIT
        Yo = math.sqrt(1.0 - E_ORBIT * E_ORBIT) * math.sin(E)
        r12 = r5 + [s * Xo, c * Xo, s * Yo, c * Yo]
        X5.append(r5); X9.append(r9); X12.append(r12)

    _, c5, _ = wls(X5, y, sig)
    _, c9, _ = wls(X9, y, sig)
    coef12, c12, _ = wls(X12, y, sig)
    rchi2 = c12 / (N - 12)

    # Contiguous 5-fold CV
    sse5 = sse9 = sse12 = 0.0
    for k in range(5):
        lo = (k * N) // 5
        hi = ((k + 1) * N) // 5
        tr = [i for i in range(N) if not (lo <= i < hi)]
        te = list(range(lo, hi))
        b5, _, _ = wls([X5[i] for i in tr], [y[i] for i in tr], [sig[i] for i in tr])
        b9, _, _ = wls([X9[i] for i in tr], [y[i] for i in tr], [sig[i] for i in tr])
        b12, _, _ = wls([X12[i] for i in tr], [y[i] for i in tr], [sig[i] for i in tr])
        for i in te:
            sse5 += ((y[i] - sum(a * b for a, b in zip(b5, X5[i]))) / sig[i]) ** 2
            sse9 += ((y[i] - sum(a * b for a, b in zip(b9, X9[i]))) / sig[i]) ** 2
            sse12 += ((y[i] - sum(a * b for a, b in zip(b12, X12[i]))) / sig[i]) ** 2
    cv5, cv9 = sse5 / sse12, sse9 / sse12

    # Symmetric split-half RMS ratio
    mid = N // 2
    bh1, _, rh1 = wls(X12[:mid], y[:mid], sig[:mid])
    bh2, _, rh2 = wls(X12[mid:], y[mid:], sig[mid:])
    rh2p = [y[i] - sum(a * b for a, b in zip(bh1, X12[i])) for i in range(mid, N)]
    rh1p = [y[i] - sum(a * b for a, b in zip(bh2, X12[i])) for i in range(0, mid)]
    rms_in = math.sqrt(0.5 * (sum(r * r for r in rh1) / len(rh1) + sum(r * r for r in rh2) / len(rh2)))
    rms_out = math.sqrt(0.5 * (sum(r * r for r in rh2p) / len(rh2p) + sum(r * r for r in rh1p) / len(rh1p)))
    split_ratio = rms_out / rms_in

    B, A, G, F = coef12[5], coef12[6], coef12[7], coef12[8]
    u = 0.5 * (A*A + B*B + F*F + G*G); v = A*G - B*F
    a0 = math.sqrt(max(0.0, u + math.sqrt(max(0.0, u*u - v*v))))

    summary = json.loads(SUMMARY_PATH.read_text())
    assert N == summary["n_transits"]
    assert rchi2 <= 2.2, f"rchi2 too high: {rchi2}"
    assert cv9 >= 2.5, f"CV9 too low: {cv9}"
    assert split_ratio <= 2.5, f"Split-half too high: {split_ratio}"
    print(f"PASS Gaia DR4 3761967700017684736: N={N} | c5={c5:.1f} c9={c9:.1f} c12={c12:.2f} (rchi2={rchi2:.3f}) | a0={a0:.4f} mas | CV5={cv5:.2f}x CV9={cv9:.2f}x | Split={split_ratio:.3f} | SHA256 OK")


if __name__ == "__main__":
    main()
