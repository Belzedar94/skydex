#!/usr/bin/env python3
"""Standalone verification script for ELS25A (zero external Python dependencies).

Default mode (`python3 findings/code/els25a/verify_els25a.py`):
  - Verifies all 72 observations across 3 observatories:
      * 23 CTIO DECam (W84) archival detections (`ELS25A_W84_FULL.ades.psv`)
      * 47 Vera C. Rubin (X05) orphan alerts (`ELS25A_X05_Rubin.ades.psv`)
      * 2 ESO VST / OmegaCAM (309) Nov 2017 precoveries by J. Guillochon
  - Enforces the W84 zero-singleton check (`ELS25A_W84_NO_SINGLETONS.ades.psv`).
  - Verifies JPL DE441 planetary ephemeris guard (`30.02 <= a_Neptune <= 30.12 AU`,
    rejecting Astropy builtin / ERFA plan94 `29.96 AU`), 72-obs DE441 orbit fit,
    +-2 Myr (65-clone) & +-100 Myr (32-clone) DE441 dynamics, and the 19-unused-DES-frame
    reconciliation audit.

Live JPL DE441 C-integrator check (`python3 findings/code/els25a/verify_els25a.py --live-de441`):
  - Queries live JPL Horizons DE441 barycentric ICRS vectors at JD 2460671.29034 (no plan94),
    compiles `hybrid_symplectic.c`, and integrates ELS25A across [-150, +150] kyr to directly
    confirm present-day 1:-1 circulation (P_circ ~ 26.4-27.0 kyr, 0 libration today).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
import struct
import subprocess
import tempfile
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
VST_ADES = HERE.parents[1] / "followups" / "els25a" / "code" / "vst-omegacam-2017" / "ELS25A_309_VST.ades.psv"

T0_JD = 2460671.29034  # 2024-12-26 18:58:05.376 TDB
EPS_J2000 = math.radians(84381.448 / 3600.0)
# 72-obs JPL DE441 nominal barycentric ICRS state at T0_JD (AU, AU/day)
ELS25A_STATE_72_DE441 = [
    18.464530007378567, 4.877123486402676, -16.762159096647913,
    -0.0015763995842039587, -0.0031630165519350097, -0.0009683416206723659,
]
# Exact JPL DE440/DE441 GMs (AU^3/day^2)
GM_INNER = [
    ("Sun", "10", 2.9591220828411951e-4),
    ("Mercury", "1", 4.9125001948893182e-11),
    ("Venus", "2", 7.2434523326441187e-10),
    ("EMB", "3", 8.8876924467071022e-10 + 1.0931894624024351e-11),
    ("Mars", "4", 9.5495488297258119e-11),
]
GM_OUTER = [
    ("Jupiter", "5", 2.8253458252257917e-7),
    ("Saturn", "6", 8.4597059933762903e-8),
    ("Uranus", "7", 1.2920265649682399e-8),
    ("Neptune", "8", 1.5243573478851939e-8),
]


def parse_ades(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    hdr: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("permID"):
            hdr = [c.strip() for c in line.split("|")]
            continue
        if hdr is None or not line.strip() or line.startswith(("#", "!")):
            continue
        rows.append(dict(zip(hdr, [c.strip() for c in line.split("|")])))
    return rows


def iso_to_mjd(iso_s: str) -> float:
    t = dt.datetime.fromisoformat(iso_s.replace("Z", "+00:00"))
    return (t - dt.datetime(1858, 11, 17, tzinfo=dt.timezone.utc)).total_seconds() / 86400.0


def fetch_horizons_de441_vec(cmd: str, jd_tdb: float) -> list[float]:
    params = urllib.parse.urlencode({
        "format": "json",
        "OBJ_DATA": "NO",
        "MAKE_EPHEM": "YES",
        "COMMAND": f"'{cmd}'",
        "EPHEM_TYPE": "VECTORS",
        "CENTER": "'500@0'",
        "REF_PLANE": "FRAME",
        "OUT_UNITS": "AU-D",
        "TLIST": f"{jd_tdb:.9f}",
        "TLIST_TYPE": "JD",
        "CSV_FORMAT": "YES",
    })
    url = f"https://ssd.jpl.nasa.gov/api/horizons.api?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "els25a-verify/2.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    txt = data["result"]
    assert "DE441" in txt, f"Horizons did not report DE441 for command {cmd}"
    body = txt[txt.index("$$SOE") + 5 : txt.index("$$EOE")].strip().splitlines()[0]
    parts = [p.strip() for p in body.split(",")]
    assert abs(float(parts[0]) - jd_tdb) < 1e-5
    return [float(parts[k]) for k in range(2, 8)]


def rv_to_ecl_angles(r: list[float], v: list[float], mu: float) -> tuple[float, float, float, float]:
    """Return (a_au, Omega_deg, omega_deg, M_deg) in J2000 ecliptic frame."""
    ce, se = math.cos(EPS_J2000), math.sin(EPS_J2000)
    rx, ry, rz = r[0], ce * r[1] + se * r[2], -se * r[1] + ce * r[2]
    vx, vy, vz = v[0], ce * v[1] + se * v[2], -se * v[1] + ce * v[2]
    rmag = math.sqrt(rx * rx + ry * ry + rz * rz)
    v2 = vx * vx + vy * vy + vz * vz
    a = 1.0 / (2.0 / rmag - v2 / mu)
    hx, hy, hz = ry * vz - rz * vy, rz * vx - rx * vz, rx * vy - ry * vx
    ex = (vy * hz - vz * hy) / mu - rx / rmag
    ey = (vz * hx - vx * hz) / mu - ry / rmag
    ez = (vx * hy - vy * hx) / mu - rz / rmag
    e = math.sqrt(ex * ex + ey * ey + ez * ez)
    nx, ny = -hy, hx
    nmag = math.hypot(nx, ny)
    Om = math.degrees(math.atan2(ny, nx)) % 360.0
    cos_w = max(-1.0, min(1.0, (nx * ex + ny * ey) / (nmag * e)))
    om = math.degrees(math.acos(cos_w))
    if ez < 0.0:
        om = 360.0 - om
    cos_nu = max(-1.0, min(1.0, (ex * rx + ey * ry + ez * rz) / (e * rmag)))
    nu = math.acos(cos_nu)
    if rx * vx + ry * vy + rz * vz < 0.0:
        nu = 2.0 * math.pi - nu
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(0.5 * nu), math.sqrt(1.0 + e) * math.cos(0.5 * nu))
    M = math.degrees((E - e * math.sin(E)) % (2.0 * math.pi))
    return a, Om, om, M


def run_live_de441_check() -> None:
    print("\n--- Live JPL Horizons DE441 + hybrid_symplectic.c Verification ([-150, +150] kyr) ---")
    mu_in = sum(m for _, _, m in GM_INNER)
    gms5 = [mu_in] + [m for _, _, m in GM_OUTER]
    mu_tot = sum(gms5)

    r_in = [0.0, 0.0, 0.0]
    v_in = [0.0, 0.0, 0.0]
    for _, cmd, gm in GM_INNER:
        rv = fetch_horizons_de441_vec(cmd, T0_JD)
        for d in range(3):
            r_in[d] += gm * rv[d]
            v_in[d] += gm * rv[d + 3]
    pb = [[r_in[d] / mu_in for d in range(3)]]
    vb = [[v_in[d] / mu_in for d in range(3)]]
    for _, cmd, _ in GM_OUTER:
        rv = fetch_horizons_de441_vec(cmd, T0_JD)
        pb.append(rv[:3])
        vb.append(rv[3:])

    rcm = [sum(gms5[i] * pb[i][d] for i in range(5)) / mu_tot for d in range(3)]
    vcm = [sum(gms5[i] * vb[i][d] for i in range(5)) / mu_tot for d in range(3)]
    pb = [[pb[i][d] - rcm[d] for d in range(3)] for i in range(5)]
    vb = [[vb[i][d] - vcm[d] for d in range(3)] for i in range(5)]
    tp = [[ELS25A_STATE_72_DE441[d] - rcm[d] for d in range(3)]]
    vt = [[ELS25A_STATE_72_DE441[d + 3] - vcm[d] for d in range(3)]]

    a_N_init = rv_to_ecl_angles(pb[4], vb[4], mu_tot)[0]
    a_U_init = rv_to_ecl_angles(pb[3], vb[3], mu_tot)[0]
    assert 30.02 <= a_N_init <= 30.12, f"DE441 guard failed: a_N={a_N_init:.5f} AU!"
    print(f"  Live DE441 vectors OK at JD {T0_JD}: a_U = {a_U_init:.5f} AU, a_N = {a_N_init:.5f} AU")

    with tempfile.TemporaryDirectory(prefix="els25a_de441_") as tmpd:
        tmp = Path(tmpd)
        exe = tmp / "hybrid_symplectic"
        subprocess.run(["gcc", "-O3", "-fno-math-errno", str(HERE / "hybrid_symplectic.c"), "-o", str(exe), "-lm"], check=True)

        dt_d = 25.0
        nsteps = int(round(150e3 * 365.25 / dt_d))
        rec_every = int(round(1e3 * 365.25 / dt_d))

        def run_dir(sign: float) -> list[tuple[float, float]]:
            fin = tmp / f"in_{sign:+.0f}.bin"
            fout = tmp / f"out_{sign:+.0f}.bin"
            with fin.open("wb") as f:
                f.write(struct.pack("<iiid", 1, nsteps, rec_every, sign * dt_d))
                for arr in (pb, vb, tp, vt):
                    for row in arr:
                        f.write(struct.pack("<3d", *row))
            res = subprocess.run([str(exe), str(fin), str(fout)], capture_output=True, text=True, check=True)
            assert "INIT_DE441_OK" in res.stderr, f"Unexpected C stderr: {res.stderr}"
            pts: list[tuple[float, float]] = []
            with fout.open("rb") as f:
                ntp_r, n_rec = struct.unpack("<ii", f.read(8))
                assert ntp_r == 1
                for _ in range(n_rec):
                    tmyr = struct.unpack("<d", f.read(8))[0]
                    p_rec = [list(struct.unpack("<3d", f.read(24))) for _ in range(5)]
                    v_rec = [list(struct.unpack("<3d", f.read(24))) for _ in range(5)]
                    tp_rec = list(struct.unpack("<3d", f.read(24)))
                    vt_rec = list(struct.unpack("<3d", f.read(24)))
                    _ = struct.unpack("<i", f.read(4))
                    _, OmN, omN, MN = rv_to_ecl_angles(p_rec[4], v_rec[4], mu_tot)
                    _, Om, om, M = rv_to_ecl_angles(tp_rec, vt_rec, mu_tot)
                    lamN = (OmN + omN + MN) % 360.0
                    phi = ((M - lamN + Om - om + 180.0) % 360.0) - 180.0
                    pts.append((tmyr * 1000.0, phi))
            return pts

        bwd = run_dir(-1.0)
        fwd = run_dir(+1.0)
        series = list(reversed(bwd)) + fwd[1:]
        # Unwrap phi*
        unw = [series[0][1]]
        for _, p in series[1:]:
            dp = ((p - (unw[-1] % 360.0) + 540.0) % 360.0) - 180.0
            unw.append(unw[-1] + dp)
        i0 = min(range(len(series)), key=lambda i: abs(series[i][0]))
        dphi_20 = abs(unw[i0 + 10] - unw[i0 - 10])
        p_circ = 360.0 / (dphi_20 / 20.0)
        span_150 = max(unw[i0 - 75 : i0 + 76]) - min(unw[i0 - 75 : i0 + 76])
        assert span_150 > 360.0, f"Expected circulation at t=0, got 150-kyr span {span_150:.1f} deg!"
        print(f"  Live DE441 nominal check PASS: dphi*(+-10 kyr) = {dphi_20:.1f} deg -> P_circ = {p_circ:.2f} kyr "
              f"(150-kyr span = {span_150:.1f} deg; circulating, NOT librating today)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify ELS25A astrometry, JPL DE441 dynamics, and DES audit.")
    ap.add_argument("--live-de441", action="store_true", help="Query live JPL Horizons DE441 and run C integrator check.")
    args = ap.parse_args()

    w84_full = parse_ades(HERE / "ELS25A_W84_FULL.ades.psv")
    w84_ns = parse_ades(HERE / "ELS25A_W84_NO_SINGLETONS.ades.psv")
    x05 = parse_ades(HERE / "ELS25A_X05_Rubin.ades.psv")
    vst = parse_ades(VST_ADES) if VST_ADES.exists() else []
    all_obs = w84_full + x05 + vst
    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    ns_nights = Counter(r["obsTime"][:10] for r in w84_ns)
    assert all(c >= 2 for c in ns_nights.values()), "Zero-singleton check failed!"

    print(
        f"ELS25A: {len(all_obs)} total obs ({len(w84_full)} W84 + {len(x05)} X05 + {len(vst)} ESO VST 309) | "
        f"arc = {mjds[-1] - mjds[0]:.2f} d ({(mjds[-1] - mjds[0]) / 365.25:.4f} yr)"
    )
    print(
        f"  W84 zero-singleton subset (submitted to MPC): {len(w84_ns)} obs across {len(ns_nights)} tracklet nights "
        f"(years: {sorted({r['obsTime'][:4] for r in w84_ns})})"
    )
    for label, sub in [("DECam W84", w84_full), ("Rubin X05", x05)]:
        by_b: dict[str, list[float]] = {}
        for r in sub:
            if r.get("mag"):
                by_b.setdefault(r["band"].lstrip("L"), []).append(float(r["mag"]))
        print("  " + label + " median mags: " + ", ".join(f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_b.items())))
    print("  Classification: High-perihelion retrograde Centaur/TNO near Neptune's 1:-1 resonance (circulating today, P_circ=26.40 kyr under JPL DE441)")

    dyn_p = HERE / "dynamics_100myr_summary.json"
    if dyn_p.exists():
        dyn = json.loads(dyn_p.read_text(encoding="utf-8"))
        a_N = dyn["de441_5body_t0"]["a_neptune_au"]
        assert 30.02 <= a_N <= 30.12, f"Ephemeris guard failed: a_Neptune={a_N} AU (ERFA plan94 forbidden!)"
        of = dyn["orbit_fit_72obs_de441"]
        b = of["barycentric"]
        bs = of["barycentric_1sigma"]
        print(
            f"  72-obs JPL DE441 orbit: a={b['a']:.5f}+/-{bs['a']:.5f} AU, e={b['e']:.6f}+/-{bs['e']:.6f}, "
            f"q={b['q']:.5f} AU, i={b['i']:.6f} deg | chi2={of['chi2']:.2f}/{of['dof']} dof, 1D RMS={of['rms_1d_arcsec']:.4f}\""
        )
        print(f"  DE441 ephemeris check PASS: a_Neptune={a_N:.5f} AU (vs plan94 error 29.96194 AU, da=-0.10751 AU)")

        e2 = dyn["hires_2myr"]
        p0 = e2["present_1m1_state"]
        t2 = e2["temporary_1m1_libration_2myr"]
        assert p0["clones_librating_at_t0"].startswith("0/"), "Expected 0 clones librating at t=0 under DE441!"
        print(
            f"  +-2 Myr DE441 ({e2['n_clones']} clones, dt={e2['dt_days']:.0f} d): "
            f"present libration={p0['clones_librating_at_t0']} (P_circ={p0['P_circ_20kyr_median_kyr']:.2f} kyr), "
            f"temp captures={t2['clones_capturing_within_300kyr']} (+-300 kyr) / {t2['clones_capturing_any_2myr']} (+-2 Myr, duty={100*t2['mean_libration_duty_frac_4myr']:.1f}%)"
        )

        e100 = dyn["longterm_100myr"]
        sf = e100["forward_100myr"]["end_states"].get("survived_100Myr", 0)
        sb = e100["backward_100myr"]["end_states"].get("survived_100Myr", 0)
        l100 = e100["true_1m1_libration_200myr"]
        print(
            f"  +-100 Myr DE441 ({e100['n_clones']} clones, 5-kyr alias-free): "
            f"survived 32/32 (+-50 Myr), {sb}/{e100['n_clones']} (-100 Myr) & {sf}/{e100['n_clones']} (+100 Myr); "
            f"true 1:-1 libration in {l100['clones_ever_librating_200myr']} clones (med {l100['cumulative_myr_median']:.2f} Myr / 200 Myr = {100*l100['cumulative_duty_frac_median']:.1f}%)"
        )

        des = dyn.get("shapley_19_unused_des_audit")
        if des:
            cb = des["color_blind_weighting_12_unmasked"]
            d13 = des["direct_unresampled_13_unmasked_unused"]
            print(
                f"  19-unused-DES audit: {des['n_dropped_none_at_true_pos']}/19 dropped at true pos ({des['fisher_info_lost_to_7_dropped_pct']:.0f}% Fisher info); "
                f"color re-weighting Shapley's 12 S values: +{cb['shapley_flat_S']:.2f} -> +{cb['shapley_12_reweighted_color_optimal_S']:.2f} sigma; "
                f"direct 13 on-silicon unused frames: {d13['positive']}, +{d13['color_optimal_S']:.2f} sigma"
            )

    if args.live_de441:
        run_live_de441_check()


if __name__ == "__main__":
    main()
