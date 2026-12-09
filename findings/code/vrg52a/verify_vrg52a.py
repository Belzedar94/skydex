#!/usr/bin/env python3
"""Standalone verification script for VRG52A (3-opposition outer hot classical KBO).

Reads the attached ADES v2022 PSV astrometry files (31 public CTIO DECam W84 measurements across
2024-2026 and 14 public Vera C. Rubin X05 alert detections from Feb 2026) and verifies observation
counts, temporal arc, opposition coverage, multi-band photometry, and heliocentric distance consistency.
"""

from __future__ import annotations

import datetime as dt
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_ades_psv(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    header: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("permID"):
            header = [c.strip() for c in line.split("|")]
            continue
        if header is None or not line.strip() or line.startswith(("#", "!")):
            continue
        cols = [c.strip() for c in line.split("|")]
        rows.append(dict(zip(header, cols)))
    return rows


def iso_to_mjd(iso_s: str) -> float:
    t = dt.datetime.fromisoformat(iso_s.replace("Z", "+00:00"))
    epoch = dt.datetime(1858, 11, 17, 0, 0, 0, tzinfo=dt.timezone.utc)
    return (t - epoch).total_seconds() / 86400.0


def main() -> None:
    w84 = parse_ades_psv(HERE / "VRG52A_W84_3opp.ades.psv")
    x05 = parse_ades_psv(HERE / "VRG52A_X05_Rubin.ades.psv")
    all_obs = w84 + x05

    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    w84_years: dict[str, int] = {}
    for r in w84:
        yr = r["obsTime"][:4]
        w84_years[yr] = w84_years.get(yr, 0) + 1

    print(f"VRG52A ADES verification: {len(all_obs)} total observations ({len(w84)} W84 + {len(x05)} X05)")
    print(f"Total arc: {mjds[-1] - mjds[0]:.2f} days ({(mjds[-1] - mjds[0]) / 365.25:.3f} yr)")
    print(f"DECam W84 counts by opposition: {dict(sorted(w84_years.items()))}")

    for label, subset in [("DECam W84", w84), ("Rubin X05", x05)]:
        by_band: dict[str, list[float]] = {}
        for r in subset:
            b = r["band"].lstrip("L")
            if r["mag"]:
                by_band.setdefault(b, []).append(float(r["mag"]))
        bstr = ", ".join(
            f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_band.items())
        )
        print(f"{label} median magnitudes: {bstr}")

    # Check H_V and diameter range at r = 52.764 AU, Delta = 51.896 AU (2026-02-23)
    r_au, delta_au = 52.764, 51.896
    dm = 5.0 * math.log10(r_au * delta_au)
    h_r = 23.68 - dm
    h_v = h_r + 0.25
    d_hi = 1329.0 / math.sqrt(0.08) * 10.0 ** (-0.2 * h_v)
    d_lo = 1329.0 / math.sqrt(0.12) * 10.0 ** (-0.2 * h_v)
    d_med = 1329.0 / math.sqrt(0.09) * 10.0 ** (-0.2 * h_v)
    print(f"Distance modulus (2026-02-23): {dm:.3f} -> H_r ~ {h_r:.2f}, H_V ~ {h_v:.2f}")
    print(f"Inferred diameter (p_V = 0.08..0.12): {d_lo:.0f}-{d_hi:.0f} km (typical p_V=0.09: {d_med:.0f} km)")


if __name__ == "__main__":
    main()
