---
id: xmm35b
name: XMM35B
short_description: "Eccentric scattered-disk TNO candidate across 6 oppositions (35 to 80 AU, 13.3-yr Rubin + DECam arc)"
subtitle: "Eccentric Scattered-Disk TNO · a = 57.69 AU · e = 0.395 · i = 17.58 deg · 6 oppositions (2013-2026)"
claim: "Candidate 6-opposition eccentric scattered-disk trans-Neptunian object (XMM35B, a_bary = 57.69 AU, q = 34.93 AU, Q = 80.45 AU, P = 438.2 yr) discovered in 15 public Vera C. Rubin (X05) orphan alerts and precovered across 5 CTIO DECam (W84) oppositions back to August 2013 (13.25-yr arc, +48.5 sigma coadd, RMS 0.126\")."
claim_type: new discovery
status: candidate
kind: scattered-disk-tno-candidate
moving: true
discoverer: "Nassim Louissi (@OortCloudd)"
discovered_date: "2026-12-10"
viewer: solar-orbit
coords:
  ra_deg: 35.8325387
  dec_deg: -4.0982652
  epoch_mjd: 61343.134058
identifiers:
  - XMM35B
images:
  crosshair: false
  cutouts:
    - src: findings/assets/xmm35b/c01_grand_coadd_5opp.webp
      label: "DECam (W84) 5-opp grand coadd · 80 exp (178.4 min) · +48.5 sigma"
    - src: findings/assets/xmm35b/c02_2025_precovery.webp
      label: "DECam 2025 precovery · 28 exp · +34.0 sigma"
    - src: findings/assets/xmm35b/c03_2024_blind.webp
      label: "DECam 2024 strictly blind test (0\",0\") · 24 exp · +26.6 sigma coadd"
    - src: findings/assets/xmm35b/c04_2013_2018_blind.webp
      label: "DECam 2013-2018 sequential blind tests (0\",0\") · 13.3 yr back"
    - src: findings/assets/xmm35b/c05_static_template_null.webp
      label: "DECam 2013-2024 clean static sky template null · +0.1 to +1.0 sigma"
  cutout_label: "CTIO DECam (W84) shift-and-stack coadds · 10.25\" FOV (N up, E left)"
  fov_arcsec: 10.25
  scale_label: '2" (~51,000 km at 35.0 AU)'
summary_rows:
  - label: orbit (bary)
    value: "a 57.69 AU · e 0.395 · i 17.58 deg"
    dim: "q 34.93 AU · Q 80.45 AU · P 438.2 yr"
  - label: size (inferred)
    value: "~109 km (94-115 km)"
    dim: "p_V 0.08-0.12 · H_r 7.75 · r = 35.0 AU"
  - label: arc
    value: "13.25 yr (2013-08-31 to 2026-12-02)"
    dim: "46 W84 + 15 X05 · 6 oppositions · RMS 0.126\""
  - label: blind & null
    value: "4 sequential blind opp (2024/18/14/13) · W84->X05 0.070\""
    dim: "rev-vel +2.31 vs +29.9 sigma · 200 nulls max +4.82 sigma"
viewer_data:
  export_pill: "a = 57.69 AU · q = 34.9 AU · Q = 80.4 AU · P = 438 yr · 6 oppositions"
  el:
    a: 57.944467
    e: 0.397070
    i: 17.58212
    node: 139.38981
    peri: 249.69822
    M0: 1.57134
    n: 0.0022345718
    epoch: 2461355.51749
  obs_jd:
    - 2456535.732656
    - 2456535.911222
    - 2456535.914322
    - 2456955.762902
    - 2456955.770506
    - 2458363.893618
    - 2458364.877914
    - 2458368.766047
    - 2458368.766953
    - 2458372.674292
    - 2458372.675468
    - 2458375.679042
    - 2460577.790180
    - 2460577.791590
    - 2460580.709426
    - 2460586.691482
    - 2460586.692877
    - 2460610.686350
    - 2460610.687763
    - 2460616.678354
    - 2460616.679752
    - 2460622.727728
    - 2460622.729119
    - 2460627.657190
    - 2460627.658584
    - 2460931.763327
    - 2460931.764597
    - 2460931.765979
    - 2460934.801325
    - 2460934.804933
    - 2460934.806307
    - 2460961.721794
    - 2460961.723056
    - 2460961.724256
    - 2460961.726652
    - 2460961.728023
    - 2460970.743924
    - 2460970.745077
    - 2460970.746332
    - 2460970.747704
    - 2460979.644155
    - 2460979.645394
    - 2460979.646586
    - 2460979.647731
    - 2460979.648981
    - 2460979.650346
    - 2461343.634058
    - 2461343.634285
    - 2461343.634578
    - 2461343.634799
    - 2461344.696740
    - 2461350.676553
    - 2461351.673364
    - 2461355.671149
    - 2461355.671615
    - 2461356.669980
    - 2461356.670445
    - 2461357.662955
    - 2461375.610702
    - 2461376.604330
    - 2461376.604790
  nights:
    - [2456535.732656, 0, W84]
    - [2456535.911222, 0, W84]
    - [2456535.914322, 0, W84]
    - [2456955.762902, 0, W84]
    - [2456955.770506, 0, W84]
    - [2458363.893618, 0, W84]
    - [2458364.877914, 0, W84]
    - [2458368.766047, 0, W84]
    - [2458368.766953, 0, W84]
    - [2458372.674292, 0, W84]
    - [2458372.675468, 0, W84]
    - [2458375.679042, 0, W84]
    - [2460577.790180, 0, W84]
    - [2460577.791590, 0, W84]
    - [2460580.709426, 0, W84]
    - [2460586.691482, 0, W84]
    - [2460586.692877, 0, W84]
    - [2460610.686350, 0, W84]
    - [2460610.687763, 0, W84]
    - [2460616.678354, 0, W84]
    - [2460616.679752, 0, W84]
    - [2460622.727728, 0, W84]
    - [2460622.729119, 0, W84]
    - [2460627.657190, 0, W84]
    - [2460627.658584, 0, W84]
    - [2460931.763327, 0, W84]
    - [2460931.764597, 0, W84]
    - [2460931.765979, 0, W84]
    - [2460934.801325, 0, W84]
    - [2460934.804933, 0, W84]
    - [2460934.806307, 0, W84]
    - [2460961.721794, 0, W84]
    - [2460961.723056, 0, W84]
    - [2460961.724256, 0, W84]
    - [2460961.726652, 0, W84]
    - [2460961.728023, 0, W84]
    - [2460970.743924, 0, W84]
    - [2460970.745077, 0, W84]
    - [2460970.746332, 0, W84]
    - [2460970.747704, 0, W84]
    - [2460979.644155, 0, W84]
    - [2460979.645394, 0, W84]
    - [2460979.646586, 0, W84]
    - [2460979.647731, 0, W84]
    - [2460979.648981, 0, W84]
    - [2460979.650346, 0, W84]
    - [2461343.634058, 0, X05]
    - [2461343.634285, 0, X05]
    - [2461343.634578, 0, X05]
    - [2461343.634799, 0, X05]
    - [2461344.696740, 0, X05]
    - [2461350.676553, 0, X05]
    - [2461351.673364, 0, X05]
    - [2461355.671149, 0, X05]
    - [2461355.671615, 0, X05]
    - [2461356.669980, 0, X05]
    - [2461356.670445, 0, X05]
    - [2461357.662955, 0, X05]
    - [2461375.610702, 0, X05]
    - [2461376.604330, 0, X05]
    - [2461376.604790, 0, X05]
reproduce:
  command: "python3 findings/code/xmm35b/verify_xmm35b.py"
  files:
    - path: findings/code/xmm35b/XMM35B_W84_NO_SINGLETONS.ades.psv
      label: "ADES v2022 PSV — 42 W84 zero-singleton tracklet obs (15 nights, ALL 5 opp 2013-2025)"
    - path: findings/code/xmm35b/XMM35B_W84_FULL.ades.psv
      label: "ADES v2022 PSV — all 46 DECam (W84) measurements across 5 oppositions (2013-2025)"
    - path: findings/code/xmm35b/XMM35B_X05_Rubin.ades.psv
      label: "ADES v2022 PSV — 15 public Vera C. Rubin (X05) discovery alerts (9 nights, 2026)"
    - path: findings/code/xmm35b/verify_xmm35b.py
      label: "Standalone verification script (counts, zero-singleton check, photometry)"
  repo: null
  data_inputs: "Public Vera C. Rubin / Fink LSST orphan alerts (X05, XMM-LSS) and public NOIRLab CTIO DECam (W84) InstCal FITS (2013-2025: I. Dell'Antonio, D. Schlegel, P. Nugent, Y. Shen)"
credit:
  observed_by: "Vera C. Rubin Observatory LSST Operations Team (X05); CTIO DECam / NOIRLab public archive (W84: I. Dell'Antonio, D. Schlegel, P. Nugent, Y. Shen)"
  measured_by: "Nassim Louissi (46 DECam W84 archival positions calibrated to Gaia DR3); Vera C. Rubin Alert Production Pipeline (15 X05 positions)"
  found_by: "Nassim Louissi (@OortCloudd) using an all-sky GPU heliocentric linker built with AI agents (Gemini 4 Neon & Opus 5.5)"
data:
  survey: "Vera C. Rubin Observatory (X05 via Fink/BigQuery) & CTIO DECam (W84 via NOIRLab Astro Data Archive)"
  release: "Public 2026 Rubin/Fink LSST alert stream; Public NOIRLab DECam InstCal FITS (2013-2025)"
  usage_rules: "All cutouts are from public NOIRLab DECam (W84) InstCal FITS images; X05 coordinates are public Fink LSST alert centroids (no proprietary Rubin cutouts republished)."
known_check:
  date: "2026-12-10"
  sources:
    - "JPL Small-Body Database (tight box a=55-60.5, e=0.36-0.43, i=16.8-18.4, Om=137-142 + wide box)"
    - "IMCCE SkyBoT (300\" cone across all 6 oppositions: 2013, 2014, 2018, 2024, 2025, 2026)"
    - "MPC MPChecker (15' cone at 2018, 2025, 2026) & MPC PCCP"
    - "Gaia DR3 & Pan-STARRS DR2 (0/61 static sources within 3.0\")"
    - "Skydex existing findings/*.md"
  result: "0 matches in JPL SBDB, IMCCE SkyBoT, MPChecker, PCCP, or Skydex. 15/15 Rubin detections carry ssObjectId = 0."
reported_to: "DECam (W84) astrometry accepted for processing by the Minor Planet Center on 2026-12-10 (Submission ID 2026-12-10T08:33:24.559_0000COV0; 42 W84 obs across 15 nights, 5 oppositions, 0 X05; ACK 08:34:13 UTC). Observation checks are pending."
---

## Evidence
- **Discovery in public Vera C. Rubin alerts (`X05`, XMM-LSS):** Linked across 9 nights (`2026-10-30` to `2026-12-02`, `32.97 d`) and expanded via Fink `/api/v1/sources` to **15 orphan detections** (all `ssObjectId = 0`).
- **Four sequential strictly blind `(0", 0")` zero-free-parameter opposition recoveries (`2024 -> 2018 -> 2014 -> 2013`):**
  1. **2024 blind (from `2025+2026` alone):** `20/24` positive at `(0", 0")`, **`+7.28 sigma` IVW** (locked coadd `+26.58 sigma`).
  2. **2018 blind (6 yr back, from `2024-2026` alone):** **`9/9` (100%) positive**, **`+6.16 sigma` IVW** (locked coadd `+15.66 sigma`).
  3. **2014 blind (12.1 yr back, from `2018-2026` alone):** **`2/2` (100%) positive**, **`+8.12 sigma` IVW** (`+7.07, +5.69 sigma` within `0.21"`).
  4. **2013 blind (13.3 yr back, from `2018-2026` alone):** **`14/17` positive**, **`+5.28 sigma` IVW** (`+5.44 sigma` coadd).
- **Cross-telescope standalone `W84`-only test:** Fitting only the 46 archival DECam positions (`2013-2025`, zero Rubin data) blindly predicts all **15 Rubin `X05` alerts** to **`0.0699"` (`70 mas`) 1D RMS** (`mean = (-0.018", -0.039")`).
- **Grand 5-opposition DECam coadd (`80` exp, `178.4 min`):** **`+48.49 sigma` diff** (`+41.00 sigma` IVW), PSF `1.05"` (stars `1.16"`). Exact `-1x` reverse-velocity control on 2025 = `+2.31 sigma` vs `+29.88 sigma` forward IVW. Across **200 shifted-sky null controls** (40/opp), `mean = -0.192 sigma`, `std = 1.229 sigma`, `max = +4.82 sigma` (every individual opposition exceeds all 200 nulls).

## Measured
- **Arc:** 61 fitted observations (`46` W84 + `15` X05) across 6 oppositions (`2013-08-31` to `2026-12-02`, **`4,840.87 d` / `13.25 yr`**).
- **Fit quality (6-body N-body):** `chi^2 = 89.77 / 116 dof` (`chi^2_red = 0.774`), **1D RMS `0.1256"`**, 2D RMS `0.1777"`.
- **Orbit (J2000 ecliptic, epoch JD `2461355.51749` TDB):**
  - **Barycentric:** `a = 57.6878 +/- 0.0033 AU`, `e = 0.39452 +/- 0.00003`, `q = 34.9286 +/- 0.0003 AU`, `Q = 80.447 +/- 0.006 AU`, `i = 17.57617 +/- 0.00001 deg`, `Omega = 139.2980 deg`, `omega = 249.4112 +/- 0.0016 deg`, `M = 1.7300 +/- 0.0005 deg`, `P = 438.15 +/- 0.04 yr`.
  - **Heliocentric:** `a = 57.9445 +/- 0.0033 AU`, `e = 0.39707 +/- 0.00003`, `q = 34.9365 +/- 0.0003 AU`, `i = 17.58212 deg`, `Omega = 139.3898 deg`, `omega = 249.6982 deg`, `M = 1.5713 deg`.
- **Photometry:** DECam PS1 AB `g = 24.07`, `r = 23.29`, `i = 22.99`, `z = 22.51` (`g - r = +0.77`, `r - i = +0.30`, `g - i = +1.08`); Rubin `X05` `i = 22.78`, `z = 22.67`.

## Inferred
- **Dynamical class:** Eccentric scattered-disk TNO (`a = 57.69 AU`, `q = 34.93 AU`, `Q = 80.45 AU`, `e = 0.395`, `P = 438.2 yr`), caught right near perihelion (`r = 34.96 AU`, `M = 1.73 deg`).
- **Physical size (not directly measured):** `H_r = 7.75`, `H_V = 8.06 +/- 0.07` -> **`D ~ 109 km`** (`p_V = 0.09`; `94-115 km` for `p_V = 0.08-0.12`, `84-163 km` for `p_V = 0.04-0.15`).
- **2027 recovery (`X05`, Nov 5 2027):** RA `37.75289 deg`, Dec `-3.60527 deg` (`1-sigma = 0.038" x 0.020"`).

## Confidence
High (computed: 6 oppositions across 13.25 yr, `+48.5 sigma` grand coadd, 4 sequential blind oppositions back to 2013, `W84->X05` `0.070"`). Remains a **candidate** pending official MPC designation.

## Left out
- Two `2025-09-15 r` frames grazing a faint ~24.5 mag uncatalogued source (`|tmpl| >= 2.5 sigma`) were excluded from ADES astrometry (2013/2014/2018/2024 static templates are `+0.07` to `+1.00 sigma`).
- 4 single-exposure W84 nights dropped from `XMM35B_W84_NO_SINGLETONS.ades.psv` (leaving **42 obs across 15 tracklet nights spanning ALL 5 DECam oppositions 2013-2025**) and retained in `XMM35B_W84_FULL.ades.psv`.

## Open questions
- Official MPC designation via W84 zero-singleton tracklet submission (`42` obs across all 5 DECam oppositions `2013-2025`!) and Rubin `X05` coordination.

## Reproduce
```bash
python3 findings/code/xmm35b/verify_xmm35b.py
```

## Corrections
- `2026-12-10`: Initial Skydex submission.
- `2026-12-10`: Recorded MPC processing acknowledgement `2026-12-10T08:33:24.559_0000COV0` (ACK `08:34:13 UTC`) for the DECam `W84` zero-singleton batch (42 obs across 15 nights, 0 `X05`). Observation checks are pending; status remains `candidate`.
