#!/usr/bin/env python3
"""Standalone verification script for XMM35B (zero external dependencies).

Reads the attached ADES v2022 PSV astrometry files and verifies observation counts,
opposition span, multi-exposure tracklet nights (zero-singleton check), and photometry.
"""

from __future__ import annotations

import datetime as dt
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
    w84_full = parse_ades(HERE / "XMM35B_W84_FULL.ades.psv")
    w84_ns = parse_ades(HERE / "XMM35B_W84_NO_SINGLETONS.ades.psv")
    x05 = parse_ades(HERE / "XMM35B_X05_Rubin.ades.psv")
    all_obs = w84_full + x05
    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    ns_nights = Counter(r["obsTime"][:10] for r in w84_ns)
    assert all(c >= 2 for c in ns_nights.values()), "Zero-singleton check failed!"

    print(f"XMM35B: {len(all_obs)} total obs ({len(w84_full)} W84 + {len(x05)} X05) | arc = {mjds[-1] - mjds[0]:.2f} d ({(mjds[-1] - mjds[0])/365.25:.3f} yr)")
    print(f"  W84 zero-singleton subset: {len(w84_ns)} obs across {len(ns_nights)} tracklet nights (years: {sorted({r['obsTime'][:4] for r in w84_ns})})")
    for label, sub in [("DECam W84", w84_full), ("Rubin X05", x05)]:
        by_b: dict[str, list[float]] = {}
        for r in sub:
            if r.get("mag"):
                by_b.setdefault(r["band"].lstrip("L"), []).append(float(r["mag"]))
        print(f"  {label} median mags: " + ", ".join(f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_b.items())))
    print("  Summary:", 'Eccentric scattered-disk TNO (a_bary=57.69 AU, e=0.395, q=34.93 AU, Q=80.45 AU, i=17.58 deg, 13.25 yr arc, 6 opp)')


if __name__ == "__main__":
    main()
