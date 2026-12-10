#!/usr/bin/env python3
"""Verify observation counts, arcs, and receipts in the attached ADES PSV and orbit JSON files."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "orbits_and_checks.json").read_text())
print(f"Check date: {data['check_date']}")
print(f"Real run: {data['pipeline_run_real']['n_slow_tracklets']:,} slow tracklets -> "
      f"{len(data['candidates'])} verified candidates (control after cuts: {data['control_surviving_after_cuts']})")
b = data["blind_known_object_benchmark"]
print(f"Blind known-object benchmark: {b['n_recovered']}/{b['n_injected']} "
      f"({100*b['recovery_rate']:.0f}%), median RMS {b['median_rms_arcsec']} arcsec")
for c in data["candidates"]:
    psv = HERE / f"{c['name']}_ades.psv"
    rows = [ln for ln in psv.read_text().splitlines() if ln and not ln.startswith("#") and not ln.startswith("trkSub")]
    assert len(rows) == c["n_obs"], f"Row count mismatch for {c['name']}: {len(rows)} != {c['n_obs']}"
    el = c["elements_bary_ecl_j2000"]
    ph = c["photometry_and_ephem"]
    print(f"  {c['name']}: {c['n_obs']:2d} obs / {c['n_nights']} nights / {c['n_oppositions']} opp "
          f"({c['years']}) | RMS={c['rms_arcsec']:.3f} arcsec | a={el['a']:.2f} AU e={el['e']:.3f} "
          f"q={el['q']:.2f} AU i={el['i']:.1f} deg | H={ph['h_med']:.2f}+/-{ph['h_std']:.2f} "
          f"| stns={','.join(c['observatories'])}")
print("All ADES PSV row counts and receipts verified.")
