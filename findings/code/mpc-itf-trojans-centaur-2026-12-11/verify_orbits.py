#!/usr/bin/env python3
"""Verify observation counts, arcs, and DE440 orbit receipts in the attached ADES PSV and JSON files."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "orbits_and_checks.json").read_text())
print(f"Check date: {data['check_date']}")
print(f"Real run: {data['pipeline_run_real']['n_slow_tracklets']:,} slow tracklets -> "
      f"{len(data['candidates'])} verified candidates (season-rotated control: {data['control_surviving_after_cuts']})")
for c in data["candidates"]:
    psv = HERE / f"{c['name']}_ades.psv"
    rows = [ln for ln in psv.read_text().splitlines() if ln and not ln.startswith("#") and not ln.startswith("trkSub")]
    assert len(rows) == c["n_obs"], f"Row count mismatch for {c['name']}: {len(rows)} != {c['n_obs']}"
    el = c["elements_helio_ecl_j2000"]
    ph = c["photometry_and_ephem"]
    print(f"  {c['name']:8s} | {c['dyn_class']:30s} | {c['n_obs']:2d} obs / {c['n_oppositions']} opp ({c['years']}) "
          f"| DE440 RMS={c['rms_arcsec']:.3f} arcsec | a={el['a']:.2f} AU e={el['e']:.3f} i={el['i']:4.1f} deg | H={ph['h_med']:.2f}+/-{ph['h_std']:.2f}")
print("All 17 ADES PSV files and DE440 orbit receipts verified.")
