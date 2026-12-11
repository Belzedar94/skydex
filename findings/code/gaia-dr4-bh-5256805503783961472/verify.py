#!/usr/bin/env python3
"""Pure-stdlib offline verifier for Gaia DR4 5256805503783961472 (gaia-dr4-bh-5256805503783961472).
Independently verifies BOTH:
  1. 88-transit Gaia DR4 EpochAstrometryGoldenSample orbit (5p, 9p scan-harmonic, 12p Keplerian,
     5-fold CV, split-half stability, and SHA-256), AND
  2. 13-epoch raw Gaia DR4 RvsEpochParametersSingle radial-velocity phase-lock at the EXACT
     astrometric (P, e, T0, omega), computing K1, dchi2_RV, f(M)_RV, f(M)_3D, and dynamical parallax!
"""
from __future__ import annotations

import csv, hashlib, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
AST_CSV = HERE / "epoch_astrometry_transits.csv"
RV_CSV  = HERE / "epoch_rvs_valid.csv"
SUMMARY = json.loads((HERE / "package_summary.json").read_text())

T0_AST = 57936.375
P = 844.5751
E = 0.2498
PHI0 = 0.01162
OMEGA_DEG = 256.57
G_CGS_FM = 1.036149e-7
AU_DAY_TO_KMS = 1731.4568368


def solve_lin(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, n + 1): M[col][j] /= div
        for r in range(n):
            if r != col:
                fac = M[r][col]
                for j in range(col, n + 1): M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def wls(X, y, sig):
    p = len(X[0])
    AtA = [[0.0]*p for _ in range(p)]
    Atb = [0.0]*p
    for row, yi, si in zip(X, y, sig):
        w = 1.0 / (si*si)
        for i in range(p):
            Atb[i] += w * row[i] * yi
            for j in range(i, p): AtA[i][j] += w * row[i] * row[j]
    for i in range(p):
        for j in range(i): AtA[i][j] = AtA[j][i]
    coef = solve_lin(AtA, Atb)
    res = [yi - sum(c*x for c, x in zip(coef, row)) for row, yi in zip(X, y)]
    return coef, sum((r/s)**2 for r, s in zip(res, sig)), res


def solve_E(M, e):
    M = M % (2.0 * math.pi)
    En = M + e*math.sin(M) + 0.5*e*e*math.sin(2.0*M)
    for _ in range(30):
        En -= (En - e*math.sin(En) - M) / (1.0 - e*math.cos(En))
    return En


def main() -> None:
    assert hashlib.sha256(AST_CSV.read_bytes()).hexdigest() == SUMMARY["ast_csv_sha256"], "AST SHA mismatch"
    assert hashlib.sha256(RV_CSV.read_bytes()).hexdigest() == SUMMARY["rv_csv_sha256"], "RV SHA mismatch"

    arows = list(csv.DictReader(AST_CSV.open()))
    t = [float(r["transit_time_mjd"]) for r in arows]
    psi = [float(r["scan_pos_angle_rad"]) for r in arows]
    pf = [float(r["parallax_factor_al"]) for r in arows]
    y = [float(r["centroid_pos_al_mas"]) for r in arows]
    sig = [float(r["centroid_pos_error_al_mas"]) for r in arows]
    N = len(t)

    X5, X9, X12 = [], [], []
    for ti, ps, pfi in zip(t, psi, pf):
        ty = (ti - T0_AST) / 365.25
        s, c = math.sin(ps), math.cos(ps)
        r5 = [s, c, s*ty, c*ty, pfi]
        r9 = r5 + [math.cos(2*ps), math.sin(2*ps), math.cos(3*ps), math.sin(3*ps)]
        En = solve_E(2.0*math.pi*((ti - T0_AST)/P) + PHI0, E)
        Xo = math.cos(En) - E; Yo = math.sqrt(1.0 - E*E)*math.sin(En)
        X5.append(r5); X9.append(r9); X12.append(r5 + [s*Xo, c*Xo, s*Yo, c*Yo])

    _, c5, _ = wls(X5, y, sig)
    _, c9, _ = wls(X9, y, sig)
    b12, c12, _ = wls(X12, y, sig)
    rchi2 = c12 / (N - 12)
    B, A, G_ti, F = b12[5], b12[6], b12[7], b12[8]
    u = 0.5*(A*A + B*B + F*F + G_ti*G_ti); v = A*G_ti - B*F
    a0 = math.sqrt(max(0.0, u + math.sqrt(max(0.0, u*u - v*v))))
    inc = math.degrees(math.acos(max(-1.0, min(1.0, v/(a0*a0)))))

    # 5-fold CV & Split-half
    sse9 = sse12 = 0.0
    for k in range(5):
        lo, hi = (k*N)//5, ((k+1)*N)//5
        tr = [i for i in range(N) if not (lo <= i < hi)]
        b9t, _, _ = wls([X9[i] for i in tr], [y[i] for i in tr], [sig[i] for i in tr])
        b12t, _, _ = wls([X12[i] for i in tr], [y[i] for i in tr], [sig[i] for i in tr])
        for i in range(lo, hi):
            sse9 += ((y[i] - sum(a*b for a, b in zip(b9t, X9[i])))/sig[i])**2
            sse12 += ((y[i] - sum(a*b for a, b in zip(b12t, X12[i])))/sig[i])**2
    cv9 = sse9 / sse12
    mid = N // 2
    bh1, _, rh1 = wls(X12[:mid], y[:mid], sig[:mid])
    bh2, _, rh2 = wls(X12[mid:], y[mid:], sig[mid:])
    rh2p = [y[i] - sum(a*b for a, b in zip(bh1, X12[i])) for i in range(mid, N)]
    rh1p = [y[i] - sum(a*b for a, b in zip(bh2, X12[i])) for i in range(0, mid)]
    split = math.sqrt(0.5*(sum(r*r for r in rh2p)/len(rh2p) + sum(r*r for r in rh1p)/len(rh1p))) / math.sqrt(0.5*(sum(r*r for r in rh1)/len(rh1) + sum(r*r for r in rh2)/len(rh2)))

    # 13-epoch phase-locked RV check (ZERO phase freedom!)
    rrows = list(csv.DictReader(RV_CSV.open()))
    trv = [float(r["obs_time_mjd"]) for r in rrows]
    vrv = [float(r["radial_velocity_kms"]) for r in rrows]
    erv = [float(r["radial_velocity_error_kms"]) for r in rrows]
    w_sum = sum(1.0/(e_*e_) for e_ in erv)
    vmean = sum(v_/(e_*e_) for v_, e_ in zip(vrv, erv)) / w_sum
    c0_rv = sum(((v_ - vmean)/e_)**2 for v_, e_ in zip(vrv, erv))
    Xrv = []
    for ti in trv:
        En = solve_E(2.0*math.pi*((ti - T0_AST)/P) + PHI0, E)
        nu = 2.0*math.atan2(math.sqrt(1+E)*math.sin(0.5*En), math.sqrt(1-E)*math.cos(0.5*En))
        Xrv.append([1.0, math.cos(nu + math.radians(OMEGA_DEG)) + E*math.cos(math.radians(OMEGA_DEG))])
    brv, c1_rv, _ = wls(Xrv, vrv, erv)
    K1 = brv[1]; dchi2_rv = c0_rv - c1_rv
    fM_rv = G_CGS_FM * ((1 - E*E)**1.5) * (K1**3) * P
    fM_3d = fM_rv / (math.sin(math.radians(inc))**3)
    a1_au = (K1 * P * math.sqrt(1 - E*E) / (2.0*math.pi*AU_DAY_TO_KMS)) / math.sin(math.radians(inc))
    plx_dyn = a0 / a1_au

    assert rchi2 <= 1.6 and cv9 >= 5.0 and split <= 1.5 and dchi2_rv >= 30.0 and fM_3d >= 2.0
    print(f"PASS Gaia DR4 5256805503783961472: AST N={N} rchi2={rchi2:.3f} CV9={cv9:.2f}x Split={split:.3f} | RV N={len(trv)} K1={K1:.2f} km/s dchi2={dchi2_rv:+.2f} rchi2_rv={c1_rv/(len(trv)-2):.3f} | f(M)_3D={fM_3d:.3f} Msun | plx_dyn={plx_dyn:.3f} mas | SHA256 OK")


if __name__ == "__main__":
    main()
