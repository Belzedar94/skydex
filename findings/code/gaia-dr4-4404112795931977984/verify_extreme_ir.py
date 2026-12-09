#!/usr/bin/env python3
"""Offline verification for Gaia DR4 4404112795931977984 / IRAS F15452-0120 (pure Python stdlib)."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "sed_photometry.csv").open()))
v = json.loads((HERE / "verdict_summary.json").read_text())

C_SI = 299792458.0
H_SI = 6.62607015e-34
K_SI = 1.380649e-23
SIGMA_SI = 5.670374419e-8
LSUN_SI = 3.828e26
PC_SI = 3.0856775814913673e16

def planck_nu(lam_um, T):
    nu = C_SI / (lam_um * 1e-6)
    return 2.0 * H_SI * (nu ** 3) / (C_SI ** 2) / math.expm1(min(700.0, H_SI * nu / (K_SI * T)))

d_pc = 1000.0 / v["astrometry_DR4"]["inputs"]["parallax"]
d_m = d_pc * PC_SI
lum_star = 0.12193211168050766 * LSUN_SI
T_star = 4296.88
omega_star = lum_star / (4.0 * d_m * d_m * SIGMA_SI * (T_star ** 4))

fit = v["infrared_fit_if_stellar"]
T_d = fit["T_K"]
omega_d = 10.0 ** fit["log10_solid_angle"]
L_dust = 4.0 * d_m * d_m * omega_d * SIGMA_SI * (T_d ** 4)

ir_bands = [x for x in rows if x["band"] in ("W3", "W4", "S18", "25um", "60um")]
chi2 = 0.0
for x in ir_bands:
    lam = float(x["wavelength_um"])
    f_obs = float(x["flux_jy"])
    f_err = math.hypot(float(x["err_jy"]), 0.1 * f_obs)
    f_mod = (omega_star * planck_nu(lam, T_star) + omega_d * planck_nu(lam, T_d)) * 1e26
    chi2 += ((f_mod - f_obs) / f_err) ** 2

print(f"Target: Gaia DR4 {v['source_id']} ({', '.join(v['other_names'])})")
print(f"Distance: {d_pc:.2f} pc | Gaia DR4 rotation period: {v['rotation']['period_days']:.6f} d (amp {v['rotation']['fit_amplitude_mag']:.4f} mag)")
print(f"145 K dust fit (5 bands: W3, W4, AKARI 18, IRAS 25/60): T = {T_d:.1f} K, L_dust/L* = {L_dust/lum_star:.4f} (chi2 = {chi2:.2f} / 3 dof)")
print(f"Without IRAS 60 um: T = {v['alternative_without_60um']['T_K']:.1f} K, L_dust/L* = {v['alternative_without_60um']['Ldust_Lstar']:.4f}")
st = v["radio"]["stack"]
print(f"VLASS 3-epoch 3 GHz stack: {st['target_mJy']:+.3f} +/- {st['control_sigma_mJy']:.3f} mJy (3-sigma sensitivity {st['three_sigma_sensitivity_mJy']:.3f} mJy)")
print(f"LAMOST 2013/2016: Ha EW = +{v['lamost']['2013']['H\u03b1_0.0']['pseudoEW_A']:.2f}, +{v['lamost']['2016']['H\u03b1_0.0']['pseudoEW_A']:.2f} A (absorption); Li I+Fe I = {v['lamost']['2013']['Li I + Fe I_0.0']['pseudoEW_A']:.2f}, {v['lamost']['2016']['Li I + Fe I_0.0']['pseudoEW_A']:.2f} A")
