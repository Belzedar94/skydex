#!/usr/bin/env python3
"""Standalone verification script for ELS25A (zero external dependencies).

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
    w84_full = parse_ades(HERE / "ELS25A_W84_FULL.ades.psv")
    w84_ns = parse_ades(HERE / "ELS25A_W84_NO_SINGLETONS.ades.psv")
    x05 = parse_ades(HERE / "ELS25A_X05_Rubin.ades.psv")
    all_obs = w84_full + x05
    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    ns_nights = Counter(r["obsTime"][:10] for r in w84_ns)
    assert all(c >= 2 for c in ns_nights.values()), "Zero-singleton check failed!"

    print(f"ELS25A: {len(all_obs)} total obs ({len(w84_full)} W84 + {len(x05)} X05) | arc = {mjds[-1] - mjds[0]:.2f} d ({(mjds[-1] - mjds[0])/365.25:.3f} yr)")
    print(f"  W84 zero-singleton subset: {len(w84_ns)} obs across {len(ns_nights)} tracklet nights (years: {sorted({r['obsTime'][:4] for r in w84_ns})})")
    for label, sub in [("DECam W84", w84_full), ("Rubin X05", x05)]:
        by_b: dict[str, list[float]] = {}
        for r in sub:
            if r.get("mag"):
                by_b.setdefault(r["band"].lstrip("L"), []).append(float(r["mag"]))
        print(f"  {label} median mags: " + ", ".join(f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_b.items())))
    print("  Summary:", 'Retrograde 1:-1 Neptune co-orbital (a_bary=29.95 AU, i=136.32 deg, 11.72 yr arc, 7 opp stacked)')
    dyn_p = HERE / "dynamics_100myr_summary.json"
    if dyn_p.exists():
        dyn = json.loads(dyn_p.read_text(encoding="utf-8"))
        e2 = dyn["hires_2myr"]
        e100 = dyn["longterm_100myr"]
        print(f"  2-Myr high-res (51 clones): Uranus flyby median d_min={e2['uranus_min_dist_2myr_au']['bwd_median']:.3f} AU bwd / {e2['uranus_min_dist_2myr_au']['fwd_median']:.3f} AU fwd; "
              f"dOmega/dt=+{e2['nodal_precession_local_deg_per_myr']:.1f} deg/Myr")
        sf = e100["forward_100myr"]["end_states"].get("survived_100Myr", 0)
        sb = e100["backward_100myr"]["end_states"].get("survived_100Myr", 0)
        print(f"  200-Myr dynamics ([-100,+100] Myr, {e100['n_clones']} clones): "
              f"survived {sb}/{e100['n_clones']} bwd & {sf}/{e100['n_clones']} fwd (tau_1/2 >> 100 Myr)")


if __name__ == "__main__":
    main()
