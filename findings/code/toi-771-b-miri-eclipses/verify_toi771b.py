#!/usr/bin/env python3
"""Offline verification of TOI-771 b 4-eclipse JWST MIRI F1500W reduction (GO 12656)."""
import json, pathlib

here = pathlib.Path(__file__).resolve().parent
d = json.loads((here / "toi771b_results.json").read_text())["toi771b"]
for v in d["per_visit"]:
    print(f"  {v['visit']}: BMA={v['depth_ppm']:.1f} +/- {v['err_ppm']:.1f} ppm | "
          f"HLSP={v['hlsp_depth_ppm']:.1f} +/- {v['hlsp_err_ppm']:.1f} ppm")
c = d["combined"]
print(f"Joint BMA: {c['mean_ppm']:.1f} +/- {c['err_ppm']:.1f} ppm ({c['mean_ppm']/c['err_ppm']:.2f} sigma), "
      f"chi2={c['chi2']:.2f}/{c['dof']} (p={c['p_consistent']:.3f})")
print(f"HLSP mean: {c['hlsp_mean_ppm']:.1f} +/- {c['hlsp_err_ppm']:.1f} ppm")
for th in d["thermal"]:
    if th["star_model"] == "BT-Settl":
        print(f"  Thermal ({th['param_set']}, BT-Settl): Tb={th['Tb_K'][1]:.0f} K, "
              f"R={th['R'][1]:.2f} (16-84%: {th['R'][0]:.2f}-{th['R'][2]:.2f}), "
              f"bare-rock={th['bare_rock_depth_ppm'][1]:.1f} ppm")
