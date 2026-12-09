#!/usr/bin/env python3
"""Step 5: Deep independent forensic analysis of the raw DESI DR1 spectrum (SPARCL)."""
import json
import pathlib
import numpy as np
from scipy.optimize import curve_fit
from scipy.signal import medfilt

OUT_DIR = pathlib.Path(__file__).resolve().parent
C_KMS = 299792.458

raw = json.loads((OUT_DIR / "sparcl_spectrum.json").read_text())
# SPARCL /api/spectras/ returns [header_dict, spec_dict, ...]
spec = [x for x in raw if isinstance(x, dict) and "wavelength" in x][0]

wave = np.array(spec["wavelength"], dtype=float)
flux = np.array(spec["flux"], dtype=float)
ivar = np.array(spec["ivar"], dtype=float)
mask = np.array(spec["mask"], dtype=int)
model = np.array(spec["model"], dtype=float) if spec.get("model") is not None else None

print(f"Loaded DESI DR1 spectrum: N={len(wave)}, wave=[{wave.min():.1f}, {wave.max():.1f}] A (vacuum)")
print(f"Redrock z={spec.get('redshift')}, spectype={spec.get('spectype')}, cz={spec.get('redshift', 0)*C_KMS:.2f} km/s")

# Check overall S/N in B/R/Z regions
for name, w1, w2 in [("B (3600-5800)", 3600, 5800), ("R (5800-7600)", 5800, 7600), ("Z (7600-9800)", 7600, 9800)]:
    m = (wave >= w1) & (wave <= w2) & (ivar > 0) & (mask == 0)
    sn = flux[m] * np.sqrt(ivar[m])
    print(f"  {name}: N_good={m.sum()}, median S/N={np.median(sn):.2f}, median flux={np.median(flux[m]):.2f}")

# Check Redrock chi2
if model is not None:
    good = (ivar > 0) & (mask == 0)
    chi2_rr = np.sum(((flux[good] - model[good])**2) * ivar[good])
    print(f"  Redrock model chi2 = {chi2_rr:.1f} / {good.sum()} good pixels (red_chi2 = {chi2_rr/good.sum():.3f})")


def fit_line(w_rest_vac, name, arm, half_win=30.0, init_v=503.5):
    """Fit local linear continuum + single Gaussian absorption line (plus check 2-Gaussian SB2)."""
    w_exp = w_rest_vac * (1.0 + init_v / C_KMS)
    m = (wave >= w_exp - half_win) & (wave <= w_exp + half_win) & (ivar > 0) & (mask == 0)
    w = wave[m]
    f = flux[m]
    sig = 1.0 / np.sqrt(ivar[m])
    if len(w) < 10:
        return None

    # Linear continuum + Gaussian dip
    def gauss_abs(x, c0, c1, amp, mu, sigma):
        return (c0 + c1 * (x - w_exp)) * (1.0 - amp * np.exp(-0.5 * ((x - mu) / sigma) ** 2))

    p0 = [np.median(f), 0.0, 0.35, w_exp, 2.5]
    bounds = (
        [0.0, -5.0, 0.02, w_exp - 10.0, 0.4],
        [np.max(f) * 3.0, 5.0, 1.0, w_exp + 10.0, 20.0],
    )
    try:
        popt, pcov = curve_fit(gauss_abs, w, f, p0=p0, sigma=sig, absolute_sigma=True, bounds=bounds, maxfev=10000)
        perr = np.sqrt(np.diag(pcov))
        res = (f - gauss_abs(w, *popt)) / sig
        chi2 = float(np.sum(res**2))
        dof = len(w) - 5
        mu, mu_err = popt[3], perr[3]
        sigma_A, sigma_err = popt[4], perr[4]
        rv = (mu / w_rest_vac - 1.0) * C_KMS
        rv_err = (mu_err / w_rest_vac) * C_KMS
        fwhm_A = 2.35482 * sigma_A
        fwhm_kms = (fwhm_A / w_rest_vac) * C_KMS
        fwhm_err_kms = (2.35482 * sigma_err / w_rest_vac) * C_KMS
        ew_A = popt[2] * sigma_A * np.sqrt(2.0 * np.pi)

        # Also test null (no line, continuum only) for line significance!
        def cont_only(x, c0, c1):
            return c0 + c1 * (x - w_exp)
        pc, _ = curve_fit(cont_only, w, f, p0=[np.median(f), 0.0], sigma=sig, absolute_sigma=True)
        chi2_null = float(np.sum(((f - cont_only(w, *pc)) / sig)**2))
        dchi2_det = chi2_null - chi2

        # Also test 2-Gaussian (SB2 or core+wing) fit
        def gauss2_abs(x, c0, c1, a1, mu1, s1, a2, mu2, s2):
            return (c0 + c1 * (x - w_exp)) * (
                1.0
                - a1 * np.exp(-0.5 * ((x - mu1) / s1) ** 2)
                - a2 * np.exp(-0.5 * ((x - mu2) / s2) ** 2)
            )
        p0_2 = [popt[0], popt[1], popt[2] * 0.7, mu - 1.5, max(0.8, sigma_A * 0.6), popt[2] * 0.4, mu + 1.5, max(0.8, sigma_A * 0.6)]
        b2_lo = [0.0, -5.0, 0.01, w_exp - 12.0, 0.4, 0.01, w_exp - 12.0, 0.4]
        b2_hi = [np.max(f) * 3.0, 5.0, 1.0, w_exp + 12.0, 20.0, 1.0, w_exp + 12.0, 20.0]
        try:
            p2, _ = curve_fit(gauss2_abs, w, f, p0=p0_2, sigma=sig, absolute_sigma=True, bounds=(b2_lo, b2_hi), maxfev=10000)
            chi2_2 = float(np.sum(((f - gauss2_abs(w, *p2)) / sig)**2))
            dchi2_sb2 = chi2 - chi2_2
            v1_2 = (p2[3] / w_rest_vac - 1.0) * C_KMS
            v2_2 = (p2[6] / w_rest_vac - 1.0) * C_KMS
        except Exception:
            dchi2_sb2, v1_2, v2_2 = 0.0, rv, rv

        # Also check for a stationary (v=0) absorption dip at w_rest_vac!
        m0 = (wave >= w_rest_vac - 3.0) & (wave <= w_rest_vac + 3.0) & (ivar > 0) & (mask == 0)
        if m0.sum() >= 3:
            cont0 = popt[0] + popt[1] * (wave[m0] - w_exp)
            rel_depth_v0 = float(np.mean(1.0 - flux[m0] / cont0))
            err_v0 = float(np.sqrt(np.sum((1.0 / np.sqrt(ivar[m0]) / cont0)**2)) / m0.sum())
        else:
            rel_depth_v0, err_v0 = np.nan, np.nan

        return {
            "line": name,
            "arm": arm,
            "w_rest_vac": w_rest_vac,
            "centroid_vac": float(mu),
            "rv_kms": float(rv),
            "rv_err_kms": float(rv_err),
            "depth": float(popt[2]),
            "fwhm_A": float(fwhm_A),
            "fwhm_kms": float(fwhm_kms),
            "fwhm_err_kms": float(fwhm_err_kms),
            "ew_A": float(ew_A),
            "chi2_red": float(chi2 / max(dof, 1)),
            "dchi2_detection": float(dchi2_det),
            "dchi2_2gauss": float(dchi2_sb2),
            "v1_2gauss": float(v1_2),
            "v2_2gauss": float(v2_2),
            "rel_depth_at_v0": rel_depth_v0,
            "err_at_v0": err_v0,
        }
    except Exception as e:
        return {"line": name, "arm": arm, "error": str(e)}


# Exact NIST vacuum wavelengths (Angstroms)
LINES = [
    ("H9", 3836.472, "B", 22.0),
    ("H8", 3890.151, "B", 22.0),
    ("Ca II K", 3934.777, "B", 22.0),
    ("Hdelta", 4102.892, "B", 35.0),
    ("Hgamma", 4341.684, "B", 40.0),
    ("Hbeta", 4862.683, "B", 45.0),
    ("Mg b (5174)", 5174.125, "B", 25.0),
    ("Na I D1+D2", 5894.57, "R", 25.0),
    ("Halpha", 6564.614, "R", 55.0),
    ("Ca II 8498", 8500.35, "Z", 22.0),
    ("Ca II 8542", 8544.44, "Z", 25.0),
    ("Ca II 8662", 8664.52, "Z", 25.0),
    ("Paschen 12", 8752.88, "Z", 25.0),
]

fits = []
print("\n=== INDEPENDENT LINE-BY-LINE VACUUM WAVELENGTH FITS ===")
print(f"{'Line':13s} {'Arm':3s} {'RV (km/s)':>16s} {'Depth':>6s} {'FWHM(km/s)':>14s} {'EW(A)':>6s} {'dChi2':>7s} {'dChi2_2G':>8s} {'dip@v=0':>13s}")
for name, w0, arm, hw in LINES:
    res = fit_line(w0, name, arm, half_win=hw)
    if res and "rv_kms" in res:
        fits.append(res)
        print(
            f"{name:13s} {arm:3s} {res['rv_kms']:+7.1f} +/- {res['rv_err_kms']:5.1f} "
            f"{res['depth']:6.3f} {res['fwhm_kms']:6.1f} +/- {res['fwhm_err_kms']:4.1f} "
            f"{res['ew_A']:6.2f} {res['dchi2_detection']:7.1f} {res['dchi2_2gauss']:8.1f} "
            f"{res['rel_depth_at_v0']:+6.3f}+/-{res['err_at_v0']:.3f}"
        )
    else:
        print(f"{name:13s} {arm:3s} FAILED: {res}")

# Compute per-arm and global weighted means (for clean, high-detection single lines, excluding Mg b & Na D blends)
clean_lines = [r for r in fits if r["dchi2_detection"] > 20 and r["rv_err_kms"] < 50 and r["line"] not in ("Mg b (5174)", "Na I D1+D2")]
for label, sub in [
    ("ALL clean unblended", clean_lines),
    ("B-arm only", [r for r in clean_lines if r["arm"] == "B"]),
    ("R-arm only (Ha)", [r for r in clean_lines if r["arm"] == "R"]),
    ("Z-arm only (CaT/Pa)", [r for r in clean_lines if r["arm"] == "Z"]),
]:
    if sub:
        w = np.array([1.0 / r["rv_err_kms"]**2 for r in sub])
        v = np.array([r["rv_kms"] for r in sub])
        vm = float(np.sum(w * v) / np.sum(w))
        ve = float(np.sqrt(1.0 / np.sum(w)))
        chi2_v = float(np.sum(w * (v - vm)**2))
        print(f"  {label:22s}: RV = {vm:+7.2f} +/- {ve:5.2f} km/s (N={len(sub)}, chi2={chi2_v:.2f})")

# CRITICAL TEST: Cross-correlate narrow metal-line regions (B: 4900-5500, Z: 8450-8720) against synthetic broadened templates
# to independently measure v sin i and test if v sin i ~ 153 km/s is real!
print("\n=== CRITICAL TEST: METAL-LINE WIDTHS & ROTATIONAL BROADENING (vsini = 153 km/s?) ===")
# Inspect Ca II triplet (8498, 8542, 8662) and Ca II K (3934) and Mg b (5168/5174/5185) directly!
# In DESI Z-arm around 8550 A, instrumental resolution R ~ 4800 -> FWHM_inst ~ 62.5 km/s (sigma_inst ~ 26.5 km/s).
# In DESI B-arm around 5175 A, R ~ 3000 -> FWHM_inst ~ 100 km/s (sigma_inst ~ 42 km/s).
# In DESI R-arm around 6565 A, R ~ 4000 -> FWHM_inst ~ 75 km/s.
# A star with v sin i = 153 km/s has rotational FWHM ~ 1.54 * vsini ~ 235 km/s (for limb darkening eps=0.6)!
# Let's fit the Mg b triplet (3 lines at fixed relative wavelengths 5168.76, 5174.13, 5185.05) with a shared velocity and shared Gaussian sigma!
m_mg = (wave >= 5150) & (wave <= 5215) & (ivar > 0) & (mask == 0)
w_mg, f_mg, s_mg = wave[m_mg], flux[m_mg], 1.0 / np.sqrt(ivar[m_mg])
mg_rest = np.array([5168.76, 5174.125, 5185.048])

def mg_triplet_model(x, c0, c1, rv, sigma_kms, a1, a2, a3):
    cont = c0 + c1 * (x - 5180.0)
    tau = np.zeros_like(x)
    for w0, a in zip(mg_rest, [a1, a2, a3]):
        mu = w0 * (1.0 + rv / C_KMS)
        sig_A = w0 * (sigma_kms / C_KMS)
        tau += a * np.exp(-0.5 * ((x - mu) / sig_A) ** 2)
    return cont * (1.0 - tau)

p_mg, cov_mg = curve_fit(
    mg_triplet_model, w_mg, f_mg,
    p0=[np.median(f_mg), 0.0, 503.5, 90.0, 0.15, 0.2, 0.15],
    sigma=s_mg, absolute_sigma=True,
    bounds=([0, -5, 400, 20, 0, 0, 0], [1000, 5, 600, 300, 0.9, 0.9, 0.9]),
)
err_mg = np.sqrt(np.diag(cov_mg))
fwhm_mg = 2.35482 * p_mg[3]
# Subtract DESI B-arm instrumental FWHM (~100 km/s at 5175 A) in quadrature
fwhm_mg_intr = np.sqrt(max(0.0, fwhm_mg**2 - 100.0**2))
vsini_from_mg = fwhm_mg_intr / 1.54
print(f"  Mg b triplet joint fit: RV = {p_mg[2]:+.1f} +/- {err_mg[2]:.1f} km/s, sigma = {p_mg[3]:.1f} +/- {err_mg[3]:.1f} km/s (FWHM = {fwhm_mg:.1f} km/s -> intrinsic ~ {fwhm_mg_intr:.1f} km/s -> vsini ~ {vsini_from_mg:.0f} km/s)")

# Fit Ca II IR triplet (8500.35, 8544.44, 8664.52) jointly! (Watch out for Paschen 16/15/13 blends at 8504.82, 8547.73, 8667.40!)
# Note: Ca II 8542 vs P15 are only 3.29 A = 115 km/s apart, Ca II 8662 vs P13 are 2.88 A = 100 km/s apart, Ca II 8498 vs P16 are 4.47 A = 158 km/s apart!
# Let's fit Ca II + Paschen separately AND check isolated Fe I / Ca I lines around 6100-6500 A!
m_cat = (wave >= 8475) & (wave <= 8710) & (ivar > 0) & (mask == 0)
w_ct, f_ct, s_ct = wave[m_cat], flux[m_cat], 1.0 / np.sqrt(ivar[m_cat])
cat_rest = np.array([8500.35, 8544.44, 8664.52])
pas_rest = np.array([8504.82, 8547.73, 8600.75, 8667.40])  # P16, P15, P14 (unblended!), P13

def cat_pas_model(x, c0, c1, rv, sig_ca_kms, a_ca1, a_ca2, a_ca3, sig_pa_kms, a_pa):
    cont = c0 + c1 * (x - 8580.0)
    tau = np.zeros_like(x)
    for w0, a in zip(cat_rest, [a_ca1, a_ca2, a_ca3]):
        mu = w0 * (1.0 + rv / C_KMS)
        sig_A = w0 * (sig_ca_kms / C_KMS)
        tau += a * np.exp(-0.5 * ((x - mu) / sig_A) ** 2)
    for w0 in pas_rest:
        mu = w0 * (1.0 + rv / C_KMS)
        sig_A = w0 * (sig_pa_kms / C_KMS)
        tau += a_pa * np.exp(-0.5 * ((x - mu) / sig_A) ** 2)
    return cont * (1.0 - tau)

p_ct, cov_ct = curve_fit(
    cat_pas_model, w_ct, f_ct,
    p0=[np.median(f_ct), 0.0, 503.5, 95.0, 0.12, 0.18, 0.16, 250.0, 0.06],
    sigma=s_ct, absolute_sigma=True,
    bounds=([0, -5, 400, 20, 0, 0, 0, 80, 0], [1000, 5, 600, 300, 0.8, 0.8, 0.8, 800, 0.5]),
    maxfev=20000,
)
err_ct = np.sqrt(np.diag(cov_ct))
fwhm_ca = 2.35482 * p_ct[3]
fwhm_ca_intr = np.sqrt(max(0.0, fwhm_ca**2 - 63.0**2))
vsini_from_ca = fwhm_ca_intr / 1.54
print(f"  CaT + Paschen joint fit: RV = {p_ct[2]:+.1f} +/- {err_ct[2]:.1f} km/s, CaT sigma = {p_ct[3]:.1f} +/- {err_ct[3]:.1f} km/s (FWHM = {fwhm_ca:.1f} km/s -> intrinsic ~ {fwhm_ca_intr:.1f} km/s -> vsini ~ {vsini_from_ca:.0f} km/s)")
print(f"    CaT depths: 8498={p_ct[4]:.3f}, 8542={p_ct[5]:.3f}, 8662={p_ct[6]:.3f}; Paschen depth={p_ct[8]:.3f}, Paschen sigma={p_ct[7]:.1f} km/s")

# Check Na I D interstellar absorption at v = 0 km/s vs stellar at +503.5 km/s!
print("\n=== INTERSTELLAR vs STELLAR Na I D & Ca II K CHECK ===")
for label, w0, v_test in [
    ("ISM Na D2 (v=0)", 5891.583, 0.0),
    ("ISM Na D1 (v=0)", 5897.558, 0.0),
    ("Stellar Na D2 (+503.5)", 5891.583, 503.5),
    ("Stellar Na D1 (+503.5)", 5897.558, 503.5),
    ("ISM Ca II K (v=0)", 3934.777, 0.0),
    ("Stellar Ca II K (+503.5)", 3934.777, 503.5),
]:
    wt = w0 * (1.0 + v_test / C_KMS)
    mc = (np.abs(wave - wt) > 6.0) & (np.abs(wave - wt) < 25.0) & (ivar > 0) & (mask == 0)
    ml = (np.abs(wave - wt) <= 2.0) & (ivar > 0) & (mask == 0)
    cont = np.median(flux[mc])
    ew = float(np.trapezoid(1.0 - flux[ml] / cont, wave[ml]))
    depth = float(np.max(1.0 - flux[ml] / cont))
    snr_dip = float(np.sum((cont - flux[ml]) * ivar[ml]) / np.sqrt(np.sum(ivar[ml])))
    print(f"  {label:26s} (w={wt:7.2f} A): EW={ew:+.3f} A, max_depth={depth:+.3f}, signed_SNR={snr_dip:+.2f}")

# Check Halpha core for emission or asymmetry!
m_ha = (wave >= 6540) & (wave <= 6610) & (ivar > 0) & (mask == 0)
w_ha, f_ha, s_ha = wave[m_ha], flux[m_ha], 1.0 / np.sqrt(ivar[m_ha])
v_ha = (w_ha / 6564.614 - 1.0) * C_KMS
# Check left vs right symmetry around +503.5 km/s
left = (v_ha >= 503.5 - 400) & (v_ha < 503.5 - 50)
right = (v_ha > 503.5 + 50) & (v_ha <= 503.5 + 400)
print(f"\n=== Halpha PROFILE SYMMETRY AROUND +503.5 km/s ===")
print(f"  Mean flux [-400, -50] km/s: {np.mean(f_ha[left]):.3f} | [+50, +400] km/s: {np.mean(f_ha[right]):.3f} | core [-50, +50]: {np.mean(f_ha[np.abs(v_ha - 503.5) <= 50]):.3f}")

# Check if there is ANY other velocity peak in cross-correlation of the spectrum from -1500 to +1500 km/s!
# Build a simple continuum-normalized spectrum across 3850-8750 A and cross-correlate with Redrock model shifted!
if model is not None:
    good = (wave >= 3850) & (wave <= 8750) & (ivar > 0) & (mask == 0)
    # Normalize both flux and model by median filter (width ~ 151 pixels ~ 120 A)
    f_cont = medfilt(flux, 151)
    m_cont = medfilt(model, 151)
    f_norm = flux / np.where(f_cont > 1e-3, f_cont, 1.0) - 1.0
    m_norm = model / np.where(m_cont > 1e-3, m_cont, 1.0) - 1.0
    # Model is already at z_rr = 0.0016674 (+499.88 km/s), so shift model by dv relative to +499.88
    v_grid = np.linspace(-1500, 1500, 1201)
    v_rr = spec["redshift"] * C_KMS
    ccf = []
    wg = wave[good]
    fg = f_norm[good]
    ivg = ivar[good] * (f_cont[good] ** 2)
    for v_test in v_grid:
        dv = v_test - v_rr
        w_shifted = wg / (1.0 + dv / C_KMS)
        m_interp = np.interp(w_shifted, wave, m_norm, left=0.0, right=0.0)
        num = np.sum(fg * m_interp * ivg)
        den = np.sqrt(np.sum(fg**2 * ivg) * np.sum(m_interp**2 * ivg))
        ccf.append(num / den if den > 0 else 0.0)
    ccf = np.array(ccf)
    best_idx = int(np.argmax(ccf))
    # Mask +/- 250 km/s around best peak to find 2nd highest peak (SB2 or alias check!)
    mask_away = np.abs(v_grid - v_grid[best_idx]) > 250.0
    sec_idx = int(np.argmax(np.where(mask_away, ccf, -1.0)))
    # Measure CCF FWHM around peak
    above_half = v_grid[ccf > 0.5 * ccf[best_idx]]
    ccf_fwhm = float(above_half[-1] - above_half[0]) if len(above_half) > 1 else np.nan
    print(f"\n=== FULL-SPECTRUM CCF (-1500 to +1500 km/s) ===")
    print(f"  Primary CCF peak: v = {v_grid[best_idx]:+.1f} km/s, r = {ccf[best_idx]:.4f}, CCF FWHM = {ccf_fwhm:.1f} km/s")
    print(f"  Highest secondary peak (|dv|>250 km/s): v = {v_grid[sec_idx]:+.1f} km/s, r = {ccf[sec_idx]:.4f}")
    print(f"  CCF at v = 0 km/s: r = {np.interp(0.0, v_grid, ccf):.4f}")

out = {
    "line_fits": fits,
    "mg_b_joint": {
        "rv_kms": float(p_mg[2]), "rv_err_kms": float(err_mg[2]),
        "sigma_kms": float(p_mg[3]), "sigma_err_kms": float(err_mg[3]),
        "fwhm_kms": float(fwhm_mg), "vsini_est_kms": float(vsini_from_mg),
    },
    "cat_pas_joint": {
        "rv_kms": float(p_ct[2]), "rv_err_kms": float(err_ct[2]),
        "cat_sigma_kms": float(p_ct[3]), "cat_sigma_err_kms": float(err_ct[3]),
        "cat_fwhm_kms": float(fwhm_ca), "vsini_est_kms": float(vsini_from_ca),
    },
    "ccf_primary_v": float(v_grid[best_idx]),
    "ccf_primary_r": float(ccf[best_idx]),
    "ccf_secondary_v": float(v_grid[sec_idx]),
    "ccf_secondary_r": float(ccf[sec_idx]),
    "ccf_at_zero": float(np.interp(0.0, v_grid, ccf)),
}
(OUT_DIR / "05_spectrum_audit.json").write_text(json.dumps(out, indent=2))
print("\nSaved 05_spectrum_audit.json")
