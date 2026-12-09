"""Flux contamination in the TESS aperture from Gaia DR4 neighbours within 2 arcmin.
Uses RP as a proxy for the TESS band and a Gaussian PSF (FWHM ~ 1.65 px = 35 arcsec),
integrated over a 3x3 px (63") box centred on the target, a typical size of the SPOC FFI aperture.
Usage: python -I contamination.py cone2arcmin.csv"""
import sys, csv, numpy as np
from scipy.special import erf
rows = list(csv.DictReader(open(sys.argv[1])))
tgt = rows[0]
ra0, de0 = float(tgt["ra"]), float(tgt["dec"])
sig = 35.0 / 2.355
def frac_in_box(dx, dy, half=31.5):
    fx = 0.5 * (erf((half - dx) / (np.sqrt(2) * sig)) + erf((half + dx) / (np.sqrt(2) * sig)))
    fy = 0.5 * (erf((half - dy) / (np.sqrt(2) * sig)) + erf((half + dy) / (np.sqrt(2) * sig)))
    return fx * fy
ftot_raw, ftot_ap = 0.0, 0.0
ft = 10 ** (-0.4 * float(tgt["phot_rp_mean_mag"]))
f_t_ap = ft * frac_in_box(0, 0)
for r in rows[1:]:
    m = r["phot_rp_mean_mag"] or r["phot_g_mean_mag"]
    if not m: continue
    m = float(m) if r["phot_rp_mean_mag"] else float(m) - 0.8
    f = 10 ** (-0.4 * m)
    dx = (float(r["ra"]) - ra0) * np.cos(np.radians(de0)) * 3600
    dy = (float(r["dec"]) - de0) * 3600
    ftot_raw += f
    ftot_ap += f * frac_in_box(dx, dy)
print(f"N neighbours: {len(rows)-1}")
print(f"Total neighbour RP flux within 2': {ftot_raw/ft:.4f} of target")
print(f"Neighbour flux in 3x3 px box: {ftot_ap/f_t_ap:.4f} of target flux in box")
print(f"Brightest neighbour: G={rows[1]['phot_g_mean_mag']} at {float(rows[1]['sep']):.1f}\"; RP ratio {10**(-0.4*(float(rows[1]['phot_rp_mean_mag'])-float(tgt['phot_rp_mean_mag']))):.4f}")
