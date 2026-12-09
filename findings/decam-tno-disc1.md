---
id: decam-tno-disc1
name: DISC1
short_description: "3-opposition scattered-disk TNO on a 612-year inclined orbit (28 to 116 AU)"
subtitle: "Scattered-disk TNO · a = 72.09 AU · i = 36.94 deg · 3 oppositions (2015-2018)"
claim: "Candidate 3-opposition scattered-disk trans-Neptunian object (DISC1) discovered in archival CTIO DECam (W84) images across 33 detections (2015-2018), with a 9-body DE440 orbit of a = 72.09 +/- 0.02 AU, q = 28.32 AU, Q = 115.86 AU, i = 36.94 deg, RMS = 0.133\"."
claim_type: new discovery
status: reported
kind: scattered-disk-tno
moving: true
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-09"
viewer: solar-orbit
coords:
  ra_deg: 202.736713
  dec_deg: -42.919689
  epoch_mjd: 58223.344146
identifiers:
  - DISC1
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-tno-disc1/f01_2015.webp
      label: "DECam r (150s) · 2015-06-08 · r=22.89 · SNR 13.4"
    - src: findings/assets/decam-tno-disc1/f02_2017.webp
      label: "DECam i (45s) · 2017-03-19 · i=22.51 · SNR 5.8"
    - src: findings/assets/decam-tno-disc1/f03_2018.webp
      label: "DECam r · 2018-04-15 · r=23.36 (discovery)"
    - src: findings/assets/decam-tno-disc1/f04_null_20150605.webp
      label: "DECam r (210s) · 2015-06-05 · blank-sky null (-0.12 sigma)"
  cutout_label: "DECam (W84) raw FITS stamps · 8.15\" FOV (N up, E left)"
  fov_arcsec: 8.15
  scale_label: '2" (~42,000 km at 29.2 AU)'
summary_rows:
  - label: orbit
    value: "a 72.09 AU · e 0.607 · i 36.94 deg"
    dim: "q 28.32 AU · Q 115.86 AU · P ~ 612 yr"
  - label: arc
    value: "2.916 yr (2015-06-08 to 2018-05-09)"
    dim: "33 W84 detections · 3 oppositions · RMS 0.1327\""
  - label: photometry
    value: "r ~ 23.1 · g - r = +0.56 · H_r ~ 8.54"
    dim: "r_helio = 29.20 AU at 2018 discovery"
  - label: null check
    value: "blank sky (-0.12 sigma) on 2015-06-05"
    dim: "0 Gaia DR3 stars < 3\" · 0 MPC/SkyBoT/SBDB matches"
viewer_data:
  export_pill: "a = 72.09 AU · q = 28.32 AU · i = 36.94 deg · 3 oppositions"
  el:
    a: 72.087042
    e: 0.607182
    i: 36.935377
    node: 347.914899
    peri: 212.367405
    M0: 4.665348
    n: 0.0016103425
    epoch: 2458223.84495
  obs_jd:
    - 2457181.634112
    - 2457181.636169
    - 2457182.465619
    - 2457182.467109
    - 2457831.7419
    - 2458223.844146
    - 2458223.851745
    - 2458223.859376
    - 2458227.732476
    - 2458227.735698
    - 2458227.73891
    - 2458227.819108
    - 2458227.82234
    - 2458227.825562
    - 2458227.832013
    - 2458227.835223
    - 2458228.798523
    - 2458228.801748
    - 2458228.804981
    - 2458228.808198
    - 2458228.831545
    - 2458228.834782
    - 2458228.841222
    - 2458228.844437
    - 2458228.847663
    - 2458228.874237
    - 2458228.877459
    - 2458228.880684
    - 2458245.779521
    - 2458246.726504
    - 2458246.72973
    - 2458246.732969
    - 2458246.773539
  nights:
    - [2457181.634112, 0, W84]
    - [2457181.636169, 0, W84]
    - [2457182.465619, 0, W84]
    - [2457182.467109, 0, W84]
    - [2457831.7419, 0, W84]
    - [2458223.844146, 0, W84]
    - [2458223.851745, 0, W84]
    - [2458223.859376, 0, W84]
    - [2458227.732476, 0, W84]
    - [2458227.735698, 0, W84]
    - [2458227.73891, 0, W84]
    - [2458227.819108, 0, W84]
    - [2458227.82234, 0, W84]
    - [2458227.825562, 0, W84]
    - [2458227.832013, 0, W84]
    - [2458227.835223, 0, W84]
    - [2458228.798523, 0, W84]
    - [2458228.801748, 0, W84]
    - [2458228.804981, 0, W84]
    - [2458228.808198, 0, W84]
    - [2458228.831545, 0, W84]
    - [2458228.834782, 0, W84]
    - [2458228.841222, 0, W84]
    - [2458228.844437, 0, W84]
    - [2458228.847663, 0, W84]
    - [2458228.874237, 0, W84]
    - [2458228.877459, 0, W84]
    - [2458228.880684, 0, W84]
    - [2458245.779521, 0, W84]
    - [2458246.726504, 0, W84]
    - [2458246.72973, 0, W84]
    - [2458246.732969, 0, W84]
    - [2458246.773539, 0, W84]
reproduce:
  command: "python3 -c 'print(len(open(\"findings/code/decam-tno-disc1/mpc_DISC1.txt\").readlines()), \"W84 observations\")'"
  files:
    - path: findings/code/decam-tno-disc1/mpc_DISC1.txt
      label: "MPC 80-column W84 astrometry (33 observations, 2015-2018, MJD_mid UTC)"
  repo: "https://github.com/rpinho/planet-hunt/tree/2665d98ab29abd5e8d816dc244ab11d6868665e9/decam-tno-disc1"
  data_inputs: "Public NOIRLab Astro Data Archive / NSC DR2 CTIO DECam (W84) exposures (PROPIDs 2018A-0909, 2018A-0206, plus 2015 and 2017 archival overlaps)"
credit:
  observed_by: "CTIO DECam (W84) / NOIRLab public archive (PROPIDs 2018A-0909, 2018A-0206, archival 2015/2017)"
  measured_by: "Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "CTIO DECam (NOIRLab Astro Data Archive / NSC DR2)"
  release: "Public NOIRLab FITS + NSC DR2"
  usage_rules: "Public archival DECam data; all cutouts are public FITS stamps."
known_check:
  date: "2026-12-09"
  sources:
    - "MPC MPChecker (30' cone across 2015-2026)"
    - "IMCCE SkyBoT (30' cone across 2015-2026)"
    - "JPL SBDB (all 9,612 TNO+CEN objects)"
    - "Cerati et al. (arXiv:2611.14330v4, all 476 rows)"
    - "huangzs/decam-tno-candidates (all 510 rows)"
    - "Gaia DR3 (3\" static-star veto)"
  result: "Zero matches in MPC, SkyBoT, JPL SBDB, Cerati (DISC1 sits at b_ecl = -31.42 deg, outside Cerati's |b_ecl| <= 30 deg cut), or huangzs/decam-tno-candidates."
reported_to: "MPC submission ID 2026-12-09T11:25:05.381_0000COM0 (2026-12-09); SARC W84 review requested 2026-12-09"
---

## Evidence
- **Discovery arc (2018):** 28 detections across 6 nights (2018-04-15 to 2018-05-08, 22.93 days) bridging two unrelated extragalactic Centaurus A DECam programs (PROPID `2018A-0909` on CCD 31 and `2018A-0206` on CCDs 24 and 17), with raw FITS detections at 9.0 to 16.8 sigma.
- **Two prior oppositions recovered in raw DECam FITS:**
  - `2015-06-08` (4 detections on CCD 52, moving 41" over 20 hours): two 150s `r` frames (`r = 22.89, 22.99`, apSNR 13.4 and 13.1, O-C 0.088" and 0.097") and two 100s `g` frames (`g = 23.44, 23.50`, apSNR 8.1 and 9.1, O-C 0.038" and 0.031"). The 2015 color (`g - r = +0.57`) matches the 2018 color (`g - r = +0.56`).
  - `2017-03-19` (1 detection on CCD 48, 45s `i` frame): `i = 22.51`, apSNR 5.8 (7.3 local), FWHM 0.74" vs field stars 0.72", Gaia DR3 WCS residual 0.020" (n=16 stars), O-C 0.064".
- **Off-epoch blank-sky null control:** An off-epoch 210s DECam `r` frame (`c4d_150605_021251_ooi_r_v1`) taken 3 days before the 2015-06-08 detection measures `-0.12 sigma` at the exact 2015-06-08 coordinate, ruling out a static background star or galaxy. Zero Gaia DR3 sources lie within 3" of any discovery or precovery position.
- **Interloper distance scan:** Forcing topocentric distances from 1.5 to 12.0 AU (allowing unbound orbits) degrades the 2018 fit RMS from 0.139" to 212.5" (at 2.0 AU, MBA), 75.0" (at 5.2 AU, Trojan), and 23.1" (at 12.0 AU), killing closer interlopers by more than 160x.
- **Timing audit:** All 33 MPC timestamps were corrected from `nsc_dr2` `MJD-OBS` (exposure start) to exact mid-exposure `MJD_mid = MJD-OBS + EXPTIME / (2 * 86400)`.

## Measured
- **Arc:** 33 CTIO DECam (`W84`) detections across 3 oppositions from 2015-06-08 to 2018-05-09 (2.916 yr).
- **Discovery position (2018-04-15.344146 UTC):** RA `13h 30m 56.811s` (`202.736713 deg`), Dec `-42d 55' 10.88"` (`-42.919689 deg`), ecliptic latitude `b_ecl = -31.42 deg`.
- **Photometry:** `g = 23.68`, `r = 23.12`, `i = 22.76` (`g - r = +0.56`, `r - i = +0.36`; `H_r ~ 8.54`).
- **Locked 9-body DE440 orbit (Epoch MJD 58223.34495 TDB, RMS = 0.1327", max |O-C| = 0.386"):**
  - `a = 72.0870 +/- 0.0249 AU`
  - `e = 0.60718 +/- 0.00014`
  - `q = 28.3171 +/- 0.0010 AU`
  - `Q = 115.8570 +/- 0.0502 AU`
  - `i = 36.93538 +/- 0.00010 deg`
  - `Omega = 347.91490 +/- 0.00022 deg`
  - `omega = 212.3674 +/- 0.0165 deg`
  - `M = 4.6653 +/- 0.0022 deg`

## Inferred
- **Orbital period:** `P ~ 612 yr` (scattered-disk / Neptune-crossing perihelion `q = 28.32 AU`, aphelion `Q = 115.86 AU`).
- **2026-2027 recovery brightness:** `V ~ 23.8` at `r_helio ~ 30.8 AU` (predicted `W84` positions: `2026-12-10: 231.424 deg, -55.134 deg`; `2027-04-10: 231.974 deg, -57.489 deg`; `2027-06-10: 222.125 deg, -56.842 deg`).

## Confidence
High (computed). Three independent oppositions spanning 2.916 yr fit a single 9-body DE440 orbit to RMS = 0.1327" with matching multi-band colors, stellar PSFs, same-CCD Gaia DR3 WCS calibration (0.020" to 0.133"), and a `-0.12 sigma` off-epoch blank-sky null control.

## Left out
Three tentative or contaminated archival frames were excluded from the locked orbit and MPC block:
- `2015-06-05` (210s `r`): sub-5-sigma (`apSNR = 4.0`, elongated).
- `2021-04-20` (90s `i`): sub-5-sigma (`apSNR = 4.4`, 1.06" from the 3-opp prediction; joint 4-opp fit would give `a = 72.104 AU`, `RMS_arch = 0.070"`), held out pending deeper confirmation.
- `2022-02-27 / 28` (250s `g`): rejected after 15x15 pixel audit showed contamination from the wings of nearby `G = 19.76` and `G = 20.03` Gaia stars (2.4" and 3.2" away).

## Open questions
- Official MPC provisional designation and SARC W84 review confirmation.
- A 4th-opposition recovery in 2026-2027 (e.g. DECam or Rubin at `V ~ 23.8`, `Dec ~ -55 to -57 deg`) to tighten `a` and test long-term resonant or scattering dynamics.

## Reproduce
- Full audit scripts, DE440 orbit fitter, PSF/WCS tables, and multi-opposition montage are pinned in [rpinho/planet-hunt](https://github.com/rpinho/planet-hunt/tree/2665d98ab29abd5e8d816dc244ab11d6868665e9/decam-tno-disc1).
- Exact 33-line MPC 80-column observation block is attached at `findings/code/decam-tno-disc1/mpc_DISC1.txt` and can be refit directly in Find_Orb or checked in MPChecker.

## Corrections
- 2026-12-09: Initial Skydex submission following MPC submission (`2026-12-09T11:25:05.381_0000COM0`) and SARC W84 review request.
