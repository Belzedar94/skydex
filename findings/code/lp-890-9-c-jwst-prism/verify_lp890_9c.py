#!/usr/bin/env python3
"""Offline verification of LP 890-9 c 16-visit JWST NIRSpec PRISM spectrum & b-control."""
import json, pathlib, statistics

here = pathlib.Path(__file__).resolve().parent
c = json.loads((here / "wave2_lp890_9c.json").read_text())
b = json.loads((here / "wave2_lp890_9c_bcontrol.json").read_text())

w = c["white"]
med_infl = statistics.median(c["spectrum"]["err_infl_ppm"])
print(f"Target: {c['target']} ({c['n_visits']} visits), {len(c['spectrum']['wl'])} bins "
      f"({c['spectrum']['wl'][0]:.2f}-{c['spectrum']['wl'][-1]:.2f} um)")
print(f"White-light depth: {w['white_depth_ivw_ppm']:.1f} +/- {w['white_depth_ivw_err_ppm']:.1f} ppm (formal), "
      f"b={w['b']:.4f}, a/R*={w['ars']:.2f}, visit chi2={w['white_depth_chi2']:.1f}/{w['white_depth_dof']}")
print(f"Flat line fit: mean={c['flat']['mean_ppm']:.1f} ppm, chi2={c['flat']['chi2']:.2f}/{c['flat']['dof']} "
      f"(p={c['flat']['p']:.3f}), median bin err={c['spectrum']['median_err_ppm']:.1f} ppm formal / {med_infl:.1f} ppm inflated")
print(f"Free-LD corr(depth, u1): r={c['spectrum']['corr_freeLD_depth_u1']:.3f}")
for k in ("H2O_1.4um", "H2O_1.9um", "H2O_2.7um", "CH4_3.3um", "isoprene_C5H8_3.27um", "DMS_3.4um", "CO2_4.3um", "O3_4.7um"):
    t = c["tests"][k]
    print(f"  {k:22s}: amp={t['amp_ppm']:+6.1f} +/- {t['err_ppm']:4.1f} ppm "
          f"(SNR={t['snr']:+5.2f}, 3sig UL={t['upper3sig_ppm']:.1f} ppm)")
la = c["limb_asymmetry"]
print(f"Limb asymmetry: delta_r={la['ivw_delta_km']:.1f} +/- {la['ivw_err_km']:.1f} km, "
      f"chi2={la['chi2_vs_zero']:.1f}/43 (p={la['p_zero']:.2f})")
tm = c["timing"]
print(f"Timing TTVs: O-C chi2={tm['chi2']:.1f}/{tm['dof']}, p2p={tm['peak_to_peak_s']:.1f} s; "
      f"b-control p2p={b['timing']['peak_to_peak_s']:.1f} s")
