#!/usr/bin/env python3
"""Standalone verification script for XMM40D (zero external dependencies).

Reads the attached ADES v2022 PSV astrometry files and verifies observation counts,
opposition span, multi-exposure tracklet nights (zero-singleton check), and photometry.
"""

from __future__ import annotations

import datetime as dt
import json
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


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


def main() -> None:
    w84_full = parse_ades(HERE / "XMM40D_W84_FULL.ades.psv")
    w84_ns = parse_ades(HERE / "XMM40D_W84_NO_SINGLETONS.ades.psv")
    x05 = parse_ades(HERE / "XMM40D_X05_Rubin.ades.psv")
    all_obs = w84_full + x05
    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    ns_nights = Counter(r["obsTime"][:10] for r in w84_ns)
    assert all(c >= 2 for c in ns_nights.values()), "Zero-singleton check failed!"

    print(f"XMM40D: {len(all_obs)} total obs ({len(w84_full)} W84 + {len(x05)} X05) | arc = {mjds[-1] - mjds[0]:.2f} d ({(mjds[-1] - mjds[0])/365.25:.3f} yr)")
    print(f"  W84 zero-singleton subset: {len(w84_ns)} obs across {len(ns_nights)} tracklet nights (years: {sorted({r['obsTime'][:4] for r in w84_ns})})")
    for label, sub in [("DECam W84", w84_full), ("Rubin X05", x05)]:
        by_b: dict[str, list[float]] = {}
        for r in sub:
            if r.get("mag"):
                by_b.setdefault(r["band"].lstrip("L"), []).append(float(r["mag"]))
        print(f"  {label} median mags: " + ", ".join(f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_b.items())))
    print("  Summary:", 'Detached Extreme TNO (a_bary=96.71 AU, q=39.97 AU, Q=153.5 AU, i=24.72 deg, 9.26 yr arc, 5 opp)')
    dyn_p = HERE / "dynamics_100myr_summary.json"
    if dyn_p.exists():
        dyn = json.loads(dyn_p.read_text(encoding="utf-8"))
        x10 = dyn["hires_10myr"]
        x100 = dyn["longterm_100myr"]
        print(f"  Gladman+2008 10-Myr fwd (1.5 AU): nom={x10['gladman_10myr_fwd']['da_nom_au']:.3f} AU, "
              f"med={x10['gladman_10myr_fwd']['da_median_au']:.3f} AU ({x10['gladman_10myr_fwd']['n_clones_da_lt_1p5AU']}/{x10['n_clones']} Detached)")
        print(f"  200-Myr dynamics ([-100,+100] Myr, {x100['n_clones']} clones): "
              f"survived {x100['survived_bwd_100myr']}/{x100['n_clones']} bwd & {x100['survived_fwd_100myr']}/{x100['n_clones']} fwd, "
              f"q={x100['secular_ranges_200myr']['q_all_clones_au'][0]:.2f}-{x100['secular_ranges_200myr']['q_all_clones_au'][1]:.2f} AU, "
              f"P_omega={x100['kozai_and_precession_200myr']['P_omega_myr_med']:.1f} Myr (circulating {x100['kozai_and_precession_200myr']['omega_circulating_clones']})")


if __name__ == "__main__":
    main()
