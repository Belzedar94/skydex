---
id: 2025-ok742-detached-tno-precovery
name: 2025 OK742 (Detached TNO Precovery)
short_description: "4-opposition, 8.29-yr archival DECam precovery of Rubin TNO 2025 OK742 locking a detached q = 51.48 AU orbit"
subtitle: "Detached TNO upgrade · q = 51.48 AU · a = 72.50 AU · 17 archival DECam W84 + 10 Rubin X05 obs"
claim: "Archival precovery of 1-opposition Rubin X05 TNO 2025 OK742 across 17 NOIRLab DECam (W84) single-CCD exposures in 2017, 2021, and 2022 extends its 113-day arc to 4 oppositions over 8.29 years (27 observations, 5-body N-body RMS = 0.143 arcsec), locking a high-perihelion detached trans-Neptunian orbit with a = 72.499 +/- 0.010 AU, q = 51.477 +/- 0.002 AU (P(q > 50 AU) = 1.0000 across 1,000 Monte Carlo clones), e = 0.2900, and i = 9.843 deg, passing all 4 leave-one-opposition-out blind predictions to 0.10-0.36 arcsec."
claim_type: link
status: candidate
kind: detached-tno-precovery
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-11"
viewer: solar-orbit
coords:
  ra_deg: 359.793459
  dec_deg: -2.033768
  epoch_mjd: 60988.083361
identifiers:
  - "2025 OK742"
images:
  crosshair: false
  fov_arcsec: 24.0
  scale_label: "24″ × 24″ DECam ON-epoch (left) vs Legacy DR10 OFF-epoch (right)"
  cutout_label: "Archival DECam (W84) ON-epoch detections vs empty Legacy DR10 OFF-epoch stacks across all 3 precovery oppositions"
  cutouts:
    - src: findings/assets/2025-ok742-detached-tno-precovery/epoch_2017_g.webp
      label: "DECam g (163 s) · 2017-07-25 · SNR 5.6 · resid 0.05″"
    - src: findings/assets/2025-ok742-detached-tno-precovery/epoch_2021_vr.webp
      label: "DECam VR (120 s) · 2021-09-06 · 8 obs · SNR 8.6 · resid 0.01″"
    - src: findings/assets/2025-ok742-detached-tno-precovery/epoch_2022_vr1.webp
      label: "DECam VR (120 s) · 2022-08-23 · 8 obs across 3 nights · SNR 9.0 · resid 0.05″"
    - src: findings/assets/2025-ok742-detached-tno-precovery/epoch_2022_vr2.webp
      label: "DECam VR (120 s) · 2022-08-24 · SNR 8.8 · resid 0.13″"
summary_rows:
  - label: orbit
    value: "a 72.50 AU · q 51.48 AU · i 9.84°"
    dim: "Detached beyond 48 AU cliff · P(q > 50 AU) = 1.0000 (1,000 clones)"
  - label: arc upgrade
    value: "113 days -> 8.29 yr (4 oppositions)"
    dim: "17 archival DECam W84 (2017/2021/2022) + 10 Rubin X05 (2025)"
  - label: astrometry
    value: "RMS 0.143″ (27 obs, χ²/dof 0.51)"
    dim: "Exact mid-exposure UTC timestamps; dropping 2017 gives q = 51.480 AU"
  - label: blind looo
    value: "4 / 4 oppositions pass (0.10-0.36″)"
    dim: "Drop 2017: 0.30″ · 2021: 0.10″ · 2022: 0.11″ · 2025 X05: 0.36″"
  - label: pixels
    value: "7 / 7 verified ON vs 21 OFF stacks"
    dim: "Clean moving PSF (FWHM 0.90-1.12″), empty in Legacy DR10 & PS1"
viewer_data:
  export_pill: "2025 OK742 · Detached TNO · q = 51.48 AU · a = 72.50 AU · 8.29 yr"
  el:
    a: 72.498911
    e: 0.289962
    i: 9.843145
    node: 169.579901
    peri: 218.961024
    M0: 15.469956
    n: 0.0015966183
    epoch: 2460988.583361
  obs_jd:
    - 2457959.766200
    - 2459463.608335
    - 2459463.615196
    - 2459463.616923
    - 2459463.618650
    - 2459463.627294
    - 2459463.629013
    - 2459463.630749
    - 2459463.632482
    - 2459813.703563
    - 2459813.707011
    - 2459813.710454
    - 2459814.704046
    - 2459814.707879
    - 2459814.711612
    - 2459815.888165
    - 2459815.914053
    - 2460875.779699
    - 2460875.785924
    - 2460878.781203
    - 2460904.720595
    - 2460904.748502
    - 2460914.818252
    - 2460916.679111
    - 2460932.780707
    - 2460988.582925
    - 2460988.583361
reproduce:
  command: python3 findings/code/2025-ok742-detached-tno-precovery/reproduce.py
  repo: "https://github.com/Belzedar94/tno-2025-ok742-decam-precovery"
  data_inputs: "NOIRLab Astro Data Archive DECam InstCal single-CCD FITS (W84, 2017/2021/2022) + MPC published Rubin Observatory (X05) astrometry for 2025 OK742 + Legacy Survey DR10 / Pan-STARRS1 off-epoch reference stacks."
  files:
    - path: findings/code/2025-ok742-detached-tno-precovery/reproduce.py
      label: "Offline consistency and ADES verification script (zero network)"
    - path: findings/code/2025-ok742-detached-tno-precovery/2025_OK742_W84_ades.psv
      label: "MPC ADES PSV file with all 17 archival DECam (W84) mid-exposure detections"
    - path: findings/code/2025-ok742-detached-tno-precovery/2025_OK742_astrometry.csv
      label: "All 27 observations (17 DECam W84 + 10 Rubin X05) with NOIRLab MD5/HDU links and residuals"
    - path: findings/code/2025-ok742-detached-tno-precovery/2025_OK742_candidate.json
      label: "5-body N-body barycentric elements and 4-fold LOOO blind validation table"
credit:
  observed_by: "CTIO Blanco 4m / DECam (NOIRLab archival W84) and Vera C. Rubin Observatory (MPC X05)"
  measured_by: "David Jiménez Alba (@Belzedar94)"
  found_by: "David Jiménez Alba (@Belzedar94 / @noemascope), with AI research agents. Short-arc 1-opposition discovery by Vera C. Rubin Observatory (X05, 2025)."
data:
  survey: "NOIRLab DECam Archive (W84) + MPC Rubin Observatory (X05)"
  release: "Public NOIRLab InstCal FITS & MPC observations as of 2026-12-11"
  usage_rules: "Public archival data (NOIRLab / MPC)."
known_check:
  date: "2026-12-11"
  sources:
    - "Live MPC get-obs & MPChecker for 2025 OK742 (confirmed 1-opposition 113-day arc, 10 X05 obs only, flagged 'TNO : Very desirable')"
    - "All 308 macrogrants/skydex findings (including withdrawn) and 2,126 code files"
    - "OrbitSift 407-TNO catalog and SIMBAD"
  result: "2025 OK742 has only 10 Rubin X05 observations (2025) at the MPC and zero prior archival recoveries on Skydex, OrbitSift, or MPC."
---

## Summary
The Vera C. Rubin Observatory (`X05`) discovered `2025 OK742` over a 113-day single-opposition arc in 2025 (10 observations; flagged `"TNO : Very desirable"` at the MPC), leaving its semi-major axis and perihelion unconstrained.

By searching archival NOIRLab DECam (`W84`) single-CCD FITS frames along the 5-body N-body Line of Variation, we recovered **`2025 OK742` in 17 archival exposures across 3 earlier oppositions**:
- **2017-07-25 (`g`, 163 s):** 1 detection (`SNR = 5.6`, residual `0.05″`).
- **2021-09-06 (`VR`, 120 s):** 8 detections across one night (`SNR = 5.5–8.6`, intra-night motion verified).
- **2022-08-22 to 2022-08-24 (`VR`, 120 s):** 8 detections across 3 consecutive nights (`SNR = 5.7–9.0`).

## Locked Detached Orbit (`q = 51.48 AU > 50 AU`)
Fitting all 27 observations (8.292 yr arc, exact exposure midpoint timestamps `MJD-OBS + EXPTIME/2`) with a 5-body barycentric N-body integrator and 1,000 Monte Carlo clones locks:
- **`a = 72.499 [72.489, 72.508] AU`** (`3σ [72.471, 72.528] AU`)
- **`q = 51.477 [51.475, 51.479] AU`** (`3σ [51.471, 51.484] AU`, **`P(q > 50 AU) = 1.0000`**)
- **`e = 0.28996`**, **`i = 9.843°`**, **`Ω = 169.580°`**, **`ω = 218.959°`**
- **`RMS = 0.143″`** (max `0.326″`, `χ²/dof = 0.51`)

## Adversarial Verification
- **3-opposition robustness:** Dropping the single 2017 detection entirely still gives `a = 72.495 AU`, `q = 51.480 AU`, `RMS = 0.145″`.
- **4-fold Leave-One-Opposition-Out (LOOO) blind predictions:** Drop 2017 -> `0.30″` (`z = 0.97`); drop 2021 -> `0.10″` (`z = 0.35`); drop 2022 -> `0.11″` (`z = 0.36`); drop 2025 (`X05`) -> `0.36″` (`z = 0.27`).
- **Raw FITS ON/OFF pixel audit:** All 7 audited ON-epoch stamps show clean round moving point sources (`FWHM = 0.90–1.12″`, `ell = 0.03–0.18`) completely absent across all 21 freshly downloaded Legacy DR10 (`g, r`) and Pan-STARRS1 reference stacks.
