#!/usr/bin/env python3
"""Offline verification of LHS 1140 b MIRI F1500W Eclipse 3 & joint 3-eclipse verdict."""
import json, pathlib

here = pathlib.Path(__file__).resolve().parent
res = json.loads((here / "wave2_lhs1140b_eclipse3.json").read_text())
par = json.loads((here / "wave2_lhs1140b_eclipse3_parametric.json").read_text())

j = res["joint"]["adopted_hlspE1E2_x_ourE3"]
e3 = res["per_eclipse_gp"]["E3_stat_plus_sys"]
print(f"Joint 3-eclipse depth (adopted): {j['median']:.1f} +{j['hi']:.1f}/-{j['lo']:.1f} ppm "
      f"(95% CI: {j['p2_5']:.1f} to {j['p97_5']:.1f} ppm)")
print(f"E3 alone (GP, stat+sys): {e3['median']:.1f} +{e3['hi']:.1f}/-{e3['lo']:.1f} ppm")
print(f"E3 alone (parametric poly2+cen4, 30m trim): {par['e3_fiducial']['depth_ppm']:.1f} +/- "
      f"{par['e3_fiducial']['err_white_ppm']*par['e3_fiducial']['beta']:.1f} ppm (beta={par['e3_fiducial']['beta']:.2f})")
print(f"HLSP E1: {par['hlsp_catalogue']['E1']['eclipseDepth']:.1f} +/- {par['hlsp_catalogue']['E1']['eclipseDepthError']:.1f} ppm")
print(f"HLSP E2: {par['hlsp_catalogue']['E2']['eclipseDepth']:.1f} +/- {par['hlsp_catalogue']['E2']['eclipseDepthError']:.1f} ppm")
for mname in ("bare_rock_AB0.0", "thick_CO2_AB0.0", "earth_analog"):
    for k, m in res["physics"]["models"].items():
        if mname in k:
            print(f"  Model {k}: depth={m['depth_ppm']:.1f} ppm, Tb={m['tb_K']:.0f} K, z={m['z_sigma']:+.2f} sig")
