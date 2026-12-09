#!/usr/bin/env python3
"""Offline verification of Hephaistos F/G/C & TOI-2257 deblending and 212-host 300 K upper limits."""
import csv, json, pathlib, statistics

here = pathlib.Path(__file__).resolve().parent
s = json.loads((here / "hephaistos_and_deblending_summary.json").read_text())
print("Hephaistos A-J Legacy DR10 Tractor deblending:")
for c in s["hephaistos_scorecard_2026_12"]["candidates"]:
    m = c["lane15_measured"]
    print(f"  {c['label']} (Gaia DR3 {c['gaia_dr3_source_id']}): raw z(Ks-W3)={m['Ks_W3_z']} -> "
          f"deblended z={m['legacy_deblended_Ks_W3_z']} | nbr_W3/AllWISE={m['legacy_nbr_w3_flux_over_allwise']}")

rows = list(csv.DictReader((here / "hz_hosts_231_catalog.csv").open()))
gams = [float(r["gamma300K_3sigma_upper"]) for r in rows if r["gamma300K_3sigma_upper"] not in ("", "None") and r["Ks_W3_z"] not in ("", "None")]
zs = [float(r["Ks_W3_z"]) for r in rows if r["Ks_W3_z"] not in ("", "None")]
print(f"Scored HZ hosts with usable Ks-W3 z: {len(zs)} (median z={statistics.median(zs):.2f})")
print(f"300 K covering-factor 3-sigma UL: median={statistics.median(gams):.2e}, "
      f"N(<1e-3)={sum(g < 1e-3 for g in gams)}/{len(gams)}")
for r in rows:
    if r["label"] == "TOI-2257":
        print(f"TOI-2257: raw z(Ks-W3)={r['Ks_W3_z']}, W3-W4 z={r['W3_W4_z']} -> "
              f"deblended z={r['legacy_deblended_Ks_W3_z']}, nbr_W4/AllWISE={r['legacy_nbr_w4_flux_over_allwise']}")
