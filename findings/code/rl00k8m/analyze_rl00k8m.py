#!/usr/bin/env python3
"""Independent 5-body orbit verification, hold-out prediction, and photometry for RL00k8M."""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
from astropy.coordinates import get_body_barycentric, get_body_barycentric_posvel
from astropy.time import Time
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
K2 = 0.01720209895**2
C_AU_DAY = 173.144632674
EPS = math.radians(23.4392911)

BODIES = [
    ("sun", K2),
    ("jupiter", K2 / 1047.3486),
    ("saturn", K2 / 3497.898),
    ("uranus", K2 / 22902.98),
    ("neptune", K2 / 19412.24),
]


def el_to_rv_eq(a: float, e: float, i_deg: float, node_deg: float, peri_deg: float, M_deg: float) -> tuple[np.ndarray, np.ndarray]:
    i = math.radians(i_deg)
    om = math.radians(node_deg)
    w = math.radians(peri_deg)
    M = math.radians(M_deg)
    E = M
    for _ in range(15):
        E -= (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
    r_orb = a * (1.0 - e * math.cos(E))
    xv = a * (math.cos(E) - e)
    yv = a * math.sqrt(1.0 - e * e) * math.sin(E)
    vfac = math.sqrt(K2 * a) / r_orb
    vxv = -vfac * math.sin(E)
    vyv = vfac * math.sqrt(1.0 - e * e) * math.cos(E)
    P = np.array([
        math.cos(om) * math.cos(w) - math.sin(om) * math.sin(w) * math.cos(i),
        math.sin(om) * math.cos(w) + math.cos(om) * math.sin(w) * math.cos(i),
        math.sin(w) * math.sin(i),
    ])
    Q = np.array([
        -math.cos(om) * math.sin(w) - math.sin(om) * math.cos(w) * math.cos(i),
        -math.sin(om) * math.sin(w) + math.cos(om) * math.cos(w) * math.cos(i),
        math.cos(w) * math.sin(i),
    ])
    R_eq = np.array([[1.0, 0.0, 0.0], [0.0, math.cos(EPS), -math.sin(EPS)], [0.0, math.sin(EPS), math.cos(EPS)]])
    return R_eq @ (xv * P + yv * Q), R_eq @ (vxv * P + vyv * Q)


def main() -> None:
    data = json.loads((HERE / "observations.json").read_text())
    obs = data["observations"]
    el = data["elements_j2000_ecliptic"]
    epoch = data["epoch_jd"]

    jds = np.array([o["jd"] for o in obs])
    earth_pos = get_body_barycentric("earth", Time(jds, format="jd", scale="utc")).xyz.to_value("au").T

    grid_jd = np.linspace(2456800.0, 2461000.0, 421)
    t_grid = Time(grid_jd, format="jd", scale="utc")
    body_splines = [(gm, CubicSpline(grid_jd, get_body_barycentric(name, t_grid).xyz.to_value("au").T)) for name, gm in BODIES]

    def rhs(t: float, y: np.ndarray) -> np.ndarray:
        r = y[:3]
        acc = np.zeros(3)
        for gm, sp in body_splines:
            d = r - sp(t)
            d2 = float(np.dot(d, d))
            acc -= gm * d / (d2 * math.sqrt(d2))
        return np.concatenate([y[3:], acc])

    def predict(y0: np.ndarray, idx: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        sub_jds = jds[idx]
        sol_b = solve_ivp(rhs, (epoch, float(sub_jds.min()) - 2.0), y0, method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
        sol_f = solve_ivp(rhs, (epoch, float(sub_jds.max()) + 2.0), y0, method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
        ras, decs, dists = [], [], []
        for k in idx:
            jd = float(jds[k])
            sol = sol_b if jd <= epoch else sol_f
            t_em = jd
            for _ in range(2):
                d = sol.sol(t_em)[:3] - earth_pos[k]
                dist = float(np.linalg.norm(d))
                t_em = jd - dist / C_AU_DAY
            d = sol.sol(t_em)[:3] - earth_pos[k]
            dist = float(np.linalg.norm(d))
            ras.append(math.degrees(math.atan2(d[1], d[0])) % 360.0)
            decs.append(math.degrees(math.asin(d[2] / dist)))
            dists.append(dist)
        return np.array(ras), np.array(decs), np.array(dists)

    def resid_vec(y0: np.ndarray, idx: np.ndarray) -> np.ndarray:
        ras, decs, _ = predict(y0, idx)
        out = []
        for j, k in enumerate(idx):
            o = obs[k]
            out.append((o["ra_deg"] - ras[j]) * math.cos(math.radians(o["dec_deg"])) * 3600.0)
            out.append((o["dec_deg"] - decs[j]) * 3600.0)
        return np.array(out)

    r0, v0 = el_to_rv_eq(el["a_au"], el["e"], el["i_deg"], el["node_deg"], el["peri_deg"], el["M0_deg"])
    sun_p, sun_v = get_body_barycentric_posvel("sun", Time(epoch, format="jd", scale="utc"))
    y_init = np.concatenate([r0 + sun_p.xyz.to_value("au"), v0 + sun_v.xyz.to_value("au/d")])

    all_idx = np.arange(len(obs))
    fit = least_squares(lambda y: resid_vec(y, all_idx), y_init, method="lm", xtol=1e-11, ftol=1e-11)
    r_all = fit.fun
    w84_idx = np.array([k for k, o in enumerate(obs) if o["stn"] == "W84"])
    x05_idx = np.array([k for k, o in enumerate(obs) if o["stn"] == "X05"])

    print(f"5-body RMS (20 obs / 40 coords): {math.sqrt(np.mean(r_all**2)):.4f}\"")
    print(f"  W84 DECam (8 obs):             {math.sqrt(np.mean(r_all[:16]**2)):.4f}\"")
    print(f"  X05 Rubin (12 obs):            {math.sqrt(np.mean(r_all[16:]**2)):.4f}\"")

    # Hold-out test: fit 2017-2025 (exclude 2014 W84) and predict 2014-08-15
    idx_no_2014 = np.arange(1, len(obs))
    fit_hold = least_squares(lambda y: resid_vec(y, idx_no_2014), y_init, method="lm", xtol=1e-11, ftol=1e-11)
    r_2014 = resid_vec(fit_hold.x, np.array([0]))
    print(f"Hold-out 2014-08-15 prediction error from 2017-2025 fit: {math.hypot(r_2014[0], r_2014[1]):.3f}\" (dRA={r_2014[0]:+.3f}\", dDec={r_2014[1]:+.3f}\")")

    # Photometry & H magnitude
    _, _, dists = predict(fit.x, all_idx)
    r_helio = float(np.linalg.norm(fit.x[:3] - sun_p.xyz.to_value("au")))
    print(f"2025-07-22 epoch: r_helio = {r_helio:.3f} AU, delta = {dists[-1]:.3f} AU")

    # H_r from W84 r-band (3 obs) and X05 rW (2 obs)
    r_mags = []
    for k, o in enumerate(obs):
        if o["band"].startswith("r"):
            # approximate r_helio ~ dists[k] + 0.9 AU at opposition
            H_k = o["mag"] - 5.0 * math.log10(dists[k] * (dists[k] + 0.85))
            r_mags.append(H_k)
    H_r = float(np.mean(r_mags))
    # Typical TNO V - r ~ +0.25 mag
    H_V = H_r + 0.25
    d_min = 1329.0 / math.sqrt(0.25) * 10 ** (-0.2 * H_V)
    d_typ = 1329.0 / math.sqrt(0.10) * 10 ** (-0.2 * H_V)
    d_max = 1329.0 / math.sqrt(0.04) * 10 ** (-0.2 * H_V)
    print(f"H_r = {H_r:.2f}, H_V ~ {H_V:.2f} -> diameter ~ {d_typ:.0f} km (range {d_min:.0f}-{d_max:.0f} km for p_V=0.25-0.04)")


if __name__ == "__main__":
    main()
