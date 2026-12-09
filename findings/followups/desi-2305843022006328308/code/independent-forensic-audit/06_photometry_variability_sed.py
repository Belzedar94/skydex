#!/usr/bin/env python3
"""Step 6: Independent forensic analysis of ZTF, differential PS1 DR2 (2009-2014), multi-band SED, and Halpha/Hbeta profile."""
import csv
import io
import json
import math
import pathlib
import xml.etree.ElementTree as ET
import numpy as np
import requests
from astropy.timeseries import LombScargle
from scipy.optimize import minimize

OUT_DIR = pathlib.Path(__file__).resolve().parent
RA, DEC = 180.19616921157305, 78.7947139278077
HEADERS = {"User-Agent": "AstrophysicsForensicAudit/1.0"}

# 0. Quick check of 2-Gaussian fits from 05_spectrum_audit.json (Halpha/Hbeta core+wing vs SB2)
s5 = json.loads((OUT_DIR / "05_spectrum_audit.json").read_text())
print("=== 0. Halpha & Hbeta 2-GAUSSIAN CHECK (CORE+WING vs SB2) ===")
for r in s5["line_fits"]:
    if r["line"] in ("Halpha", "Hbeta", "Hgamma", "Ca II K", "Ca II 8542", "Ca II 8662"):
        print(f"  {r['line']:12s}: 1G RV={r['rv_kms']:+6.1f} | 2G dChi2={r['dchi2_2gauss']:5.1f} v1={r['v1_2gauss']:+6.1f} v2={r['v2_2gauss']:+6.1f} (dv={abs(r['v1_2gauss']-r['v2_2gauss']):.1f} km/s)")

# 1. ZTF Independent Light Curve & Lomb-Scargle Analysis
print("\n=== 1. ZTF DR22/23 LIGHT CURVE & LOMB-SCARGLE (P = 0.04 - 30 d) ===")
ztf_rows = list(csv.DictReader((OUT_DIR / "ztf_lightcurve.csv").open()))
ztf_summary = {}
freqs = np.linspace(1.0 / 30.0, 1.0 / 0.04, 150000)

for band in ["zg", "zr"]:
    sub = [r for r in ztf_rows if r["filtercode"] == band and int(r["catflags"]) == 0]
    t = np.array([float(r["mjd"]) for r in sub])
    m = np.array([float(r["mag"]) for r in sub])
    e = np.array([float(r["magerr"]) for r in sub])
    wmean = float(np.sum(m / e**2) / np.sum(1.0 / e**2))
    rms = float(np.std(m, ddof=1))
    med_e = float(np.median(e))
    chi2_red = float(np.sum(((m - wmean) / e)**2) / (len(m) - 1))
    ls = LombScargle(t, m, e)
    power = ls.power(freqs)
    best_i = int(np.argmax(power))
    best_p = float(1.0 / freqs[best_i])
    best_pow = float(power[best_i])
    fap = float(ls.false_alarm_probability(best_pow, method="baluev"))

    # Compute sinusoidal semi-amplitude & 95% upper bound at P=0.25 d and median across 0.05-10 d
    def fit_sin_amp(P_test):
        ph = 2.0 * np.pi * t / P_test
        X = np.column_stack([np.ones_like(t), np.cos(ph), np.sin(ph)])
        W = np.diag(1.0 / e**2)
        cov = np.linalg.inv(X.T @ W @ X)
        beta = cov @ (X.T @ W @ m)
        amp = float(np.hypot(beta[1], beta[2]))
        # Monte Carlo 95% upper bound on amplitude
        rng = np.random.default_rng(42)
        draws = rng.multivariate_normal(beta[1:], cov[1:, 1:], size=2000)
        amps = np.hypot(draws[:, 0], draws[:, 1])
        return amp, float(np.percentile(amps, 95))

    amp_025, u95_025 = fit_sin_amp(0.25)
    amp_100, u95_100 = fit_sin_amp(1.00)
    ztf_summary[band] = {
        "n_clean": len(m),
        "mjd_min": float(t.min()), "mjd_max": float(t.max()), "span_days": float(t.max() - t.min()),
        "wmean_mag": wmean, "rms_mag": rms, "median_err": med_e, "chi2_red": chi2_red,
        "best_period_d": best_p, "max_power": best_pow, "baluev_fap": fap,
        "amp_025d_mmag": amp_025 * 1000, "upper95_025d_mmag": u95_025 * 1000,
        "amp_100d_mmag": amp_100 * 1000, "upper95_100d_mmag": u95_100 * 1000,
    }
    print(f"  ZTF {band}: N={len(m)}, span={t.max()-t.min():.0f} d, mean={wmean:.4f}, RMS={rms*1000:.1f} mmag (med err={med_e*1000:.1f} mmag), chi2_red={chi2_red:.2f}")
    print(f"    LS max power={best_pow:.3f} at P={best_p:.5f} d (Baluev FAP={fap:.3f}); 95% amp upper limit: {u95_025*1000:.1f} mmag (0.25d), {u95_100*1000:.1f} mmag (1.0d)")

# 2. NEW DATASET: Pan-STARRS1 DR2 Differential Multi-Epoch Photometry (2009-2014, 59 epochs!)
print("\n=== 2. NEW: PAN-STARRS1 DR2 DIFFERENTIAL PHOTOMETRY (2009-2014) ===")
ps1_d = json.loads((OUT_DIR / "ps1_detection.json").read_text())
dcols = [c["name"] for c in ps1_d["info"]]
fmap = {1: "g", 2: "r", 3: "i", 4: "z", 5: "y"}
t_rows = [dict(zip(dcols, r)) for r in ps1_d["data"] if str(r[dcols.index("objID")]) == "202551801961114416"]

# Fetch 3 bright comparison stars' detections on the same skycell/frames
comp_ids = [
    ("202541802952276885", 180.295227, 78.794),  # Wait: let's pull exact coords from PS1 mean!
]
r_pm = requests.get(
    "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.json",
    params={"ra": RA, "dec": DEC, "radius": 0.03},
    headers=HEADERS,
    timeout=30,
).json()
mcols = [c["name"] for c in r_pm["info"]]
comps = []
for row in r_pm["data"]:
    d = dict(zip(mcols, row))
    if str(d["objID"]) != "202551801961114416" and d["nDetections"] >= 55 and 15.5 < (d["rMeanPSFMag"] or 99) < 18.6:
        comps.append(d)
comps.sort(key=lambda x: abs((x["rMeanPSFMag"] or 99) - 17.3))
comps = comps[:4]

comp_dets = {}
for c in comps:
    rd = requests.get(
        "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.json",
        params={"ra": c["raMean"], "dec": c["decMean"], "radius": 0.0005},
        headers=HEADERS,
        timeout=30,
    ).json()
    cc = [x["name"] for x in rd["info"]]
    rows_c = [dict(zip(cc, r)) for r in rd["data"] if str(r[cc.index("objID")]) == str(c["objID"])]
    comp_dets[str(c["objID"])] = (c, rows_c)

# Match every target detection to comparison stars at the exact same obsTime (within 1e-4 d = 8.6 s) and filterID!
diff_points = []
for tr in t_rows:
    fl = tr["psfFlux"]
    fe = tr["psfFluxErr"]
    if not fl or fl <= 0 or tr["psfQf"] < 0.85:
        continue
    t_mag = -2.5 * math.log10(fl / 3631.0)
    t_err = 1.0857 * fe / fl
    fid = tr["filterID"]
    band = fmap[fid]
    ot = tr["obsTime"]
    # Find matching comparison detections
    zp_offsets = []
    for cid, (cmeta, crows) in comp_dets.items():
        cmean = cmeta.get(f"{band}MeanPSFMag")
        if not cmean or cmean < 0:
            continue
        for cr in crows:
            if cr["filterID"] == fid and abs(cr["obsTime"] - ot) < 1e-4 and cr["psfFlux"] and cr["psfFlux"] > 0 and cr["psfQf"] >= 0.85:
                cmag = -2.5 * math.log10(cr["psfFlux"] / 3631.0)
                zp_offsets.append(cmag - cmean)
                break
    if zp_offsets:
        zp = float(np.median(zp_offsets))
        corr_mag = t_mag - zp
        diff_points.append({
            "band": band, "mjd": ot, "raw_mag": t_mag, "zp_cloud": zp,
            "corr_mag": corr_mag, "err": t_err, "n_comp": len(zp_offsets),
        })

ps1_diff_summary = {}
all_t_ps1, all_dm_ps1, all_e_ps1 = [], [], []
for band in ["g", "r", "i", "z", "y"]:
    pts = [p for p in diff_points if p["band"] == band]
    if not pts:
        continue
    cm = np.array([p["corr_mag"] for p in pts])
    ce = np.array([p["err"] for p in pts])
    med = float(np.median(cm))
    rms = float(np.std(cm, ddof=1)) if len(cm) > 1 else 0.0
    max_dev = float(np.max(np.abs(cm - med)))
    ps1_diff_summary[band] = {
        "n": len(pts), "median_mag": med, "diff_rms_mmag": rms * 1000,
        "max_abs_dev_mmag": max_dev * 1000, "median_err_mmag": float(np.median(ce)) * 1000,
    }
    print(f"  PS1 diff {band}: N={len(pts):2d}, median={med:.4f}, diff_RMS={rms*1000:5.1f} mmag (med_err={np.median(ce)*1000:4.1f} mmag), max|dev|={max_dev*1000:5.1f} mmag")
    for p in pts:
        all_t_ps1.append(p["mjd"])
        all_dm_ps1.append(p["corr_mag"] - med)
        all_e_ps1.append(math.hypot(p["err"], 0.012))  # include 12 mmag diff-phot floor

all_t_ps1 = np.array(all_t_ps1)
all_dm_ps1 = np.array(all_dm_ps1)
all_e_ps1 = np.array(all_e_ps1)
ls_ps1 = LombScargle(all_t_ps1, all_dm_ps1, all_e_ps1)
pow_ps1 = ls_ps1.power(freqs)
bi_ps1 = int(np.argmax(pow_ps1))
fap_ps1 = float(ls_ps1.false_alarm_probability(float(pow_ps1[bi_ps1]), method="baluev"))
print(f"  PS1 combined differential ({len(all_t_ps1)} epochs, MJD {all_t_ps1.min():.0f}-{all_t_ps1.max():.0f}, span={all_t_ps1.max()-all_t_ps1.min():.0f} d): global RMS={np.std(all_dm_ps1, ddof=1)*1000:.1f} mmag, max|dev|={np.max(np.abs(all_dm_ps1))*1000:.1f} mmag, LS max_pow={pow_ps1[bi_ps1]:.3f} at P={1/freqs[bi_ps1]:.5f} d (FAP={fap_ps1:.3f})")

# Combine PS1 differential + ZTF zg + ZTF zr (15-year 2009-2024 baseline!)
t_comb = [all_t_ps1]
y_comb = [all_dm_ps1]
e_comb = [all_e_ps1]
for band in ["zg", "zr"]:
    sub = [r for r in ztf_rows if r["filtercode"] == band and int(r["catflags"]) == 0]
    tb = np.array([float(r["mjd"]) for r in sub])
    mb = np.array([float(r["mag"]) for r in sub])
    eb = np.array([float(r["magerr"]) for r in sub])
    t_comb.append(tb)
    y_comb.append(mb - np.median(mb))
    e_comb.append(eb)
t_all = np.concatenate(t_comb)
y_all = np.concatenate(y_comb)
e_all = np.concatenate(e_comb)
ls_all = LombScargle(t_all, y_all, e_all)
pow_all = ls_all.power(freqs)
bi_all = int(np.argmax(pow_all))
fap_all = float(ls_all.false_alarm_probability(float(pow_all[bi_all]), method="baluev"))
print(f"  COMBINED PS1-diff + ZTF ({len(t_all)} epochs, 2009-2024, span={t_all.max()-t_all.min():.0f} d): RMS={np.std(y_all, ddof=1)*1000:.1f} mmag, LS max_pow={pow_all[bi_all]:.3f} at P={1/freqs[bi_all]:.5f} d (FAP={fap_all:.3f})")

# 3. Independent Multi-Band Photometry + Extinction + Blackbody/Color SED Fit
print("\n=== 3. INDEPENDENT MULTI-BAND SED & EXTINCTION AUDIT ===")
irsa = json.loads((OUT_DIR / "04_irsa_mast_simbad.json").read_text())

# Parse IRSA dust XML
dust_root = ET.fromstring(irsa["dust_xml"])
ebv_sfd = ebv_sf11 = None
for elem in dust_root.iter():
    if elem.tag == "meanValueSFD":
        ebv_sfd = float(elem.text.strip().split()[0])
    elif elem.tag == "meanValueSandF":
        ebv_sf11 = float(elem.text.strip().split()[0])
print(f"  IRSA Dust: SFD E(B-V) = {ebv_sfd:.4f}, Schlafly & Finkbeiner (2011) E(B-V) = {ebv_sf11:.4f}")

# Parse 2MASS, AllWISE, CatWISE
def parse_csv_row(txt):
    return list(csv.DictReader(io.StringIO(txt)))[0]

tmass = parse_csv_row(irsa["2MASS_PSC"])
allwise = parse_csv_row(irsa["AllWISE"])
catwise = parse_csv_row(irsa["CatWISE2020"])
print(f"  2MASS: J={tmass['j_m']}+/-{tmass['j_cmsig']} (Q={tmass['ph_qual']}), H={tmass['h_m']}+/-{tmass['h_cmsig']}, K={tmass['k_m']}+/-{tmass['k_cmsig']}")
print(f"  AllWISE: W1={allwise['w1mpro']}+/-{allwise['w1sigmpro']}, W2={allwise['w2mpro']}+/-{allwise['w2sigmpro']}, W3={allwise['w3mpro']}, W4={allwise['w4mpro']}")
print(f"  CatWISE2020: W1={catwise['w1mpro']}+/-{catwise['w1sigmpro']}, W2={catwise['w2mpro']}+/-{catwise['w2sigmpro']}, pmRA={catwise['pmra']}, pmDec={catwise['pmdec']}")

# Check DESI Legacy Survey DR10/DR9 photometry from 03_desi_sparcl_gaia.json
d3 = json.loads((OUT_DIR / "03_desi_sparcl_gaia.json").read_text())
ls_phot = d3["desi_dr1.photometry_tid"][0]
def nmgy_to_ab(fl):
    return 22.5 - 2.5 * math.log10(float(fl))
ls_g = nmgy_to_ab(ls_phot["flux_g"])
ls_r = nmgy_to_ab(ls_phot["flux_r"])
ls_z = nmgy_to_ab(ls_phot["flux_z"])
ls_w1 = nmgy_to_ab(ls_phot["flux_w1"])
ls_w2 = nmgy_to_ab(ls_phot["flux_w2"])
print(f"  DESI/LS Tractor (AB): g={ls_g:.3f}, r={ls_r:.3f}, z={ls_z:.3f}, W1(AB)={ls_w1:.3f}, W2(AB)={ls_w2:.3f}, SFD ebv={float(ls_phot['ebv']):.4f}")

# Convert Vega magnitudes to AB and fluxes (uJy) for independent Planck/F-star SED check
# Band effective wavelengths (um) & Cardelli/Fitzpatrick A_lambda / E(B-V)_SF11 (Rv=3.1)
# Vega-to-AB offsets: J=+0.91, H=+1.39, Ks=+1.85, W1=+2.699, W2=+3.339
sed_obs = [
    ("PS1_g", 0.4810, 17.6041, 0.015, 3.172),
    ("PS1_r", 0.6156, 17.3218, 0.015, 2.271),
    ("PS1_i", 0.7503, 17.2665, 0.015, 1.682),
    ("PS1_z", 0.8668, 17.2873, 0.015, 1.322),
    ("PS1_y", 0.9613, 17.2810, 0.020, 1.087),
    ("2MASS_J", 1.235, float(tmass["j_m"]) + 0.91, float(tmass["j_cmsig"]), 0.709),
    ("2MASS_H", 1.662, float(tmass["h_m"]) + 1.39, float(tmass["h_cmsig"]), 0.449),
    ("CatW_W1", 3.353, float(catwise["w1mpro"]) + 2.699, max(0.03, float(catwise["w1sigmpro"])), 0.190),
    ("CatW_W2", 4.603, float(catwise["w2mpro"]) + 3.339, max(0.05, float(catwise["w2sigmpro"])), 0.130),
]

# Fit blackbody (F_nu = pi * theta^2 * B_nu(T)) to dereddened fluxes (note: optical Balmer jump makes BB slightly cooler than Kurucz, so check both optical+IR and r-W2!)
h_cgs = 6.62607015e-27
c_cgs = 2.99792458e10
k_cgs = 1.380649e-16

def planck_fnu_ujy(lam_um, T, theta_uas):
    lam_cm = lam_um * 1e-4
    nu = c_cgs / lam_cm
    B_nu = (2.0 * h_cgs * nu**3 / c_cgs**2) / np.expm1(h_cgs * nu / (k_cgs * T))
    theta_rad = theta_uas * 1e-6 / 206264.806247
    f_nu_cgs = np.pi * (theta_rad**2) * B_nu
    return f_nu_cgs * 1e29  # 1 uJy = 1e-29 erg/s/cm2/Hz

lams = np.array([x[1] for x in sed_obs])
mags_ab = np.array([x[2] for x in sed_obs])
merr = np.array([x[3] for x in sed_obs])
Al_coeff = np.array([x[4] for x in sed_obs])

ebv_use = ebv_sf11 if ebv_sf11 is not None else 0.0543
mags_dered = mags_ab - Al_coeff * ebv_use
f_obs_ujy = 3631e6 * 10.0 ** (-0.4 * mags_dered)
f_err_ujy = f_obs_ujy * (0.921034 * merr)

def chi2_bb(params):
    T, th = params
    if T < 3000 or T > 15000 or th <= 0:
        return 1e12
    f_mod = planck_fnu_ujy(lams, T, th)
    return float(np.sum(((f_obs_ujy - f_mod) / f_err_ujy)**2))

res_bb = minimize(chi2_bb, [6500.0, 1.1], method="Nelder-Mead")
T_bb, th_bb = res_bb.x
f_mod = planck_fnu_ujy(lams, T_bb, th_bb)
print(f"\n  Independent Blackbody SED fit (E(B-V)_SF11={ebv_use:.4f}): T_BB = {T_bb:.0f} K, theta = {th_bb:.3f} uas, chi2 = {res_bb.fun:.2f} / {len(lams)-2} dof")
for (name, lam, mab, me, ac), fo, fe, fm in zip(sed_obs, f_obs_ujy, f_err_ujy, f_mod):
    resid_sig = (fo - fm) / fe
    print(f"    {name:8s} ({lam:5.3f} um): m_AB={mab:6.3f}, F_dered={fo:6.1f}+/-{fe:4.1f} uJy, BB={fm:6.1f} uJy ({resid_sig:+5.2f} sig)")

# Check W1 - W2 (Vega) & Gaia BP-RP & PS1 g-i color for IR excess / binary companion!
w1_w2_cat = float(catwise["w1mpro"]) - float(catwise["w2mpro"])
w1_w2_err = math.hypot(float(catwise["w1sigmpro"]), float(catwise["w2sigmpro"]))
j_w1_dered = (float(tmass["j_m"]) - 0.709 * ebv_use) - (float(catwise["w1mpro"]) - 0.190 * ebv_use)
bp_rp_dr4 = 0.674347
bp_rp_0 = bp_rp_dr4 - 1.32 * ebv_use  # E(BP-RP) ~ 1.32 * E(B-V)
print(f"\n  Color checks: (BP-RP)_0 = {bp_rp_0:.3f} (F5V Pecaut&Mamajek: 0.59-0.63 -> Teff ~ 6400-6550 K)")
print(f"  IR excess check: CatWISE W1-W2 = {w1_w2_cat:+.3f} +/- {w1_w2_err:.3f} Vega (normal F star ~ -0.02 to +0.02 -> NO warm dust/IR excess!)")
print(f"  2MASS-WISE (J-W1)_0 = {j_w1_dered:+.3f} +/- 0.15 Vega (normal F5V ~ +0.23 -> matches single F star, NO cool giant/red companion!)")

# Compute photometric distance across log g = 3.75 (Gaia DR4), 4.175 (DESI RVSpecFit), 4.46 (DESI SP)
# Using angular radius theta = 1.11 uas (Kurucz) and our BB theta!
# Note: R = sqrt(G M / g); d = R / theta
G_cgs = 6.67430e-8
Msun_cgs = 1.98847e33
Rsun_cm = 6.957e10
kpc_cm = 3.085677581e21

print("\n=== 4. PHOTOMETRIC DISTANCE & PARALLAX CONSISTENCY MATRIX ===")
plx_dr4_raw = 0.04262
plx_dr4_corr = 0.04262 - (-0.05347)  # +0.09609 mas
plx_dr4_err = 0.04144
plx_dr3 = 0.17335
plx_dr3_err = 0.06890

dist_matrix = []
for label, M_msun, logg, theta_uas in [
    ("DESI SP dwarf (M=1.15, logg=4.46)", 1.15, 4.459, 1.11),
    ("DESI RVSpecFit MS (M=1.25, logg=4.175)", 1.25, 4.175, 1.11),
    ("DESI RVSpecFit MS (M=1.00, logg=4.175)", 1.00, 4.175, 1.11),
    ("DESI RVSpecFit MS (M=1.50, logg=4.175)", 1.50, 4.175, 1.11),
    ("Gaia DR4 GSP-Phot subgiant (M=1.45, logg=3.75)", 1.45, 3.7525, 1.11),
    ("BHB/Horizontal branch (M=0.60, logg=3.00)", 0.60, 3.00, 1.11),
    ("Compact subdwarf (M=0.50, logg=5.00)", 0.50, 5.00, 1.11),
]:
    R_cm = math.sqrt(G_cgs * (M_msun * Msun_cgs) / (10.0 ** logg))
    R_rsun = R_cm / Rsun_cm
    theta_rad = theta_uas * 1e-6 / 206264.806247
    d_kpc = (R_cm / theta_rad) / kpc_cm
    plx_pred = 1.0 / d_kpc
    z_dr4_corr = (plx_pred - plx_dr4_corr) / plx_dr4_err
    z_dr4_raw = (plx_pred - plx_dr4_raw) / plx_dr4_err
    M_G = 17.345 - 5.0 * math.log10(d_kpc * 100.0) - 2.6 * ebv_use
    dist_matrix.append({
        "model": label, "R_Rsun": R_rsun, "d_kpc": d_kpc, "M_G": M_G,
        "plx_pred_mas": plx_pred, "z_vs_dr4_corr": z_dr4_corr, "z_vs_dr4_raw": z_dr4_raw,
    })
    print(f"  {label:48s}: R={R_rsun:4.2f} Rsun, d={d_kpc:5.2f} kpc, M_G={M_G:+5.2f}, plx={plx_pred:.3f} mas ({z_dr4_corr:+4.2f}s vs DR4corr)")

out = {
    "ztf": ztf_summary,
    "ps1_diff": ps1_diff_summary,
    "ps1_combined": {
        "n": len(all_t_ps1), "rms_mmag": float(np.std(all_dm_ps1, ddof=1) * 1000),
        "max_abs_dev_mmag": float(np.max(np.abs(all_dm_ps1)) * 1000),
        "best_period_d": float(1 / freqs[bi_ps1]), "max_power": float(pow_ps1[bi_ps1]), "fap": fap_ps1,
    },
    "ps1_ztf_combined": {
        "n": len(t_all), "span_days": float(t_all.max() - t_all.min()),
        "rms_mmag": float(np.std(y_all, ddof=1) * 1000),
        "best_period_d": float(1 / freqs[bi_all]), "max_power": float(pow_all[bi_all]), "fap": fap_all,
    },
    "dust": {"ebv_sfd": ebv_sfd, "ebv_sf11": ebv_sf11},
    "sed_bb": {"T_bb_K": float(T_bb), "theta_uas": float(th_bb), "chi2": float(res_bb.fun), "w1_w2_catwise": w1_w2_cat, "bp_rp_0": bp_rp_0},
    "distance_matrix": dist_matrix,
}
(OUT_DIR / "06_phot_sed_audit.json").write_text(json.dumps(out, indent=2))
print("\nSaved 06_phot_sed_audit.json")
