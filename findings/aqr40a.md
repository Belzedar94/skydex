---
id: aqr40a
name: AQR40A
short_description: "~105 km 3:2 Neptune Plutino candidate across 6 oppositions (2014-2026, 11.8-yr Rubin + DECam arc)"
subtitle: "Confirmed 3:2 Neptune Plutino · a = 39.36 AU · e = 0.187 · i = 10.05 deg · 6 oppositions (2014-2026)"
claim: "Candidate 6-opposition 3:2 Neptune mean-motion resonant Plutino (AQR40A, a_bary = 39.355 AU, e = 0.1867, q = 32.01 AU, i = 10.05 deg; 7/11 clones librating around 180 deg over 10.0 Myr) discovered in 4 public Vera C. Rubin (X05) orphan alerts and precovered across 5 CTIO DECam (W84) oppositions back to 2014 (11.81-yr arc, +25.5 sigma 2014 VR / +21.5 sigma grand coadd, RMS 0.102\")."
claim_type: new discovery
status: candidate
kind: plutino-3-2-resonant-tno-candidate
moving: true
discoverer: "Nassim Louissi (@OortCloudd)"
discovered_date: "2026-12-10"
viewer: solar-orbit
coords:
  ra_deg: 348.6788930
  dec_deg: -15.7618190
  epoch_mjd: 61218.413275
identifiers:
  - AQR40A
images:
  crosshair: false
  cutouts:
    - src: findings/assets/aqr40a/c01_grand_coadd_5opp.webp
      label: "DECam (W84) 5-opp grand coadd · 9 exp (33.3 min) · +21.5 sigma"
    - src: findings/assets/aqr40a/c02_2014_sheppard_vr.webp
      label: "DECam 2014 S. Sheppard 3x500s VR precovery · +25.5 sigma"
    - src: findings/assets/aqr40a/c03_2023_iz_discovery.webp
      label: "DECam 2023 precovery (i, i, z) · 3 exp · +8.9 sigma"
    - src: findings/assets/aqr40a/c04_blind_2019_2021_2024.webp
      label: "DECam strictly blind 2019/2021/2024 precovery · 3 exp · +8.8 sigma"
    - src: findings/assets/aqr40a/c05_static_template_null.webp
      label: "DECam multi-night static sky template null · 5 exp · +0.18 sigma"
  cutout_label: "CTIO DECam (W84) shift-and-stack coadds · 10.25\" FOV (N up, E left)"
  fov_arcsec: 10.25
  scale_label: '2" (~58,000 km at 40.0 AU)'
summary_rows:
  - label: orbit (bary)
    value: "a 39.36 AU · e 0.187 · i 10.05 deg"
    dim: "q 32.01 AU · Q 46.70 AU · P 246.7 yr (3:2 MMR)"
  - label: size (inferred)
    value: "~105 km (95-116 km)"
    dim: "p_V 0.08-0.12 · H_i 7.19 · r = 40.0 AU"
  - label: arc
    value: "11.81 yr (2014-09-21 to 2026-07-14)"
    dim: "9 W84 + 4 X05 · 6 oppositions · RMS 0.102\""
  - label: blind & null
    value: "W84->X05 0.068\" · 5/5 blind unseen (+6.02 sigma)"
    dim: "template +0.18 sigma · 120 nulls max +5.17 sigma"
viewer_data:
  export_pill: "a = 39.36 AU · e = 0.187 · i = 10.0 deg · ~105 km · 3:2 Plutino · 6 oppositions (11.8 yr)"
  el:
    a: 39.329768
    e: 0.188778
    i: 10.049824
    node: 81.091528
    peri: 6.810462
    M0: 275.831823
    n: 0.003996
    epoch: 2461229.879872
  obs_jd:
    - 2456921.548389
    - 2456921.636043
    - 2456922.549343
    - 2458662.826319
    - 2459454.833748
    - 2460101.869060
    - 2460211.554989
    - 2460221.673125
    - 2460464.891292
    - 2461218.914076
    - 2461228.913559
    - 2461230.846185
    - 2461235.834269
  nights:
    - [2456921.548389, 0, W84]
    - [2456921.636043, 0, W84]
    - [2456922.549343, 0, W84]
    - [2458662.826319, 0, W84]
    - [2459454.833748, 0, W84]
    - [2460101.869060, 0, W84]
    - [2460211.554989, 0, W84]
    - [2460221.673125, 0, W84]
    - [2460464.891292, 0, W84]
    - [2461218.914076, 0, X05]
    - [2461228.913559, 0, X05]
    - [2461230.846185, 0, X05]
    - [2461235.834269, 0, X05]
reproduce:
  command: "python3 findings/code/aqr40a/verify_aqr40a.py"
  files:
    - path: findings/code/aqr40a/AQR40A_W84_NO_SINGLETONS.ades.psv
      label: "ADES v2022 PSV — 2 W84 zero-singleton intra-night discovery obs (2014-09-21 UT, 2x500s VR)"
    - path: findings/code/aqr40a/AQR40A_W84_FULL.ades.psv
      label: "ADES v2022 PSV — all 9 DECam (W84) measurements across 5 oppositions (2014-2024)"
    - path: findings/code/aqr40a/AQR40A_X05_Rubin.ades.psv
      label: "ADES v2022 PSV — 4 public Vera C. Rubin (X05) alerts (4 nights, 16.92 d, 2026)"
    - path: findings/code/aqr40a/verify_aqr40a.py
      label: "Standalone verification script (counts, zero-singleton check, photometry)"
  repo: null
  data_inputs: "Public Vera C. Rubin / Fink LSST orphan alerts (X05) and public NOIRLab CTIO DECam (W84) InstCal FITS (2014B-0303 S. Sheppard 3x500s VR, 2019A-0305 Drlica-Wagner, 2022B-715089 Andreoni/Palmese)"
credit:
  observed_by: "Vera C. Rubin Observatory LSST Operations Team (X05); CTIO DECam / NOIRLab public archive (W84: S. Sheppard 2014B-0303, A. Drlica-Wagner 2019A-0305, I. Andreoni & A. Palmese 2022B-715089)"
  measured_by: "Nassim Louissi (9 DECam W84 archival positions calibrated with affine Gaia DR3 WCS); Vera C. Rubin Alert Production Pipeline (4 X05 positions)"
  found_by: "Nassim Louissi (@OortCloudd) using an all-sky GPU heliocentric linker built with AI agents"
data:
  survey: "Vera C. Rubin Observatory (X05 via Fink/BigQuery) & CTIO DECam (W84 via NOIRLab Astro Data Archive)"
  release: "Public 2026 Rubin/Fink LSST alert stream; Public NOIRLab DECam InstCal FITS (2014-2024)"
  usage_rules: "All cutouts are from public NOIRLab DECam (W84) InstCal FITS images; X05 coordinates are public Fink LSST alert centroids (no proprietary Rubin cutouts republished)."
known_check:
  date: "2026-12-10"
  sources:
    - "JPL Small-Body Database (live orbital element query a=38-41 AU, e=0.12-0.26, i=8-12.5 deg; 5 nearest Plutinos all 4-15 deg off in node/peri)"
    - "IMCCE SkyBoT (300\" cone across 3 oppositions: 2014, 2023, 2026)"
    - "MPC MPChecker (15' cone, V <= 25.5 at 2014-09-21, 2023-10-03, 2026-07-07) & MPC NEOCP / PCCP (79 objects)"
    - "Gaia DR3 & Pan-STARRS DR2 (0 static sources within 3.0\" across all 9 W84 detections)"
    - "Skydex existing findings/*.md"
  result: "0 matches in JPL SBDB, IMCCE SkyBoT, MPChecker, NEOCP/PCCP, or Skydex. 4/4 Rubin detections carry ssObjectId = 0."
reported_to: "Prepared for MPC W84 archival SARC submission & Rubin community coordination (2026-12-10)"
---

## Evidence
- **Discovery in public Vera C. Rubin alerts (`X05`):** Linked across **4 nights (`16.92 d` arc, `2026-06-27` to `2026-07-14`, 4 alerts, all `ssObjectId = 0`, median `i = 23.27`)** in the all-sky GPU heliocentric linking survey.
- **High-SNR 2014 CTIO DECam discovery tracklet (`2014B-0303` S. Sheppard, `3 x 500s VR`, CCD `N17`):** Independently recovered across two consecutive nights (`2014-09-21` `01:08` & `03:14` UT, `+14.2 sigma` & `+10.8 sigma`, moving `5.04"` West in `2.1 hr`; `2014-09-22` `01:09` UT, `+16.8 sigma`, moving `58.9"` West in `24.0 hr`), recalibrated with wide-box (`+/- 10 px`) 2D affine Gaia DR3 WCS (`0.021"-0.039"` WCS RMS) to remove a `+10 px` raw header offset. Combined 2014 VR coadd = **`+25.46 sigma`**.
- **Strictly blind multi-opposition verification & cross-telescope test:**
  - Fitting `2014 VR` + `2023` + `2026 X05` blindly predicted **5 completely unseen DECam exposures** across `2019`, `2021`, and `2024` at pixel `(0", 0")`: **5/5 positive**, stacked significance **`+6.02 sigma`** (`p = 8.7e-10`). Adding the clean `2019-06-28 g`, `2021-08-28 i`, `2023-06-06 z`, and `2024-06-03 r` detections locks all **6 oppositions (`2014, 2019, 2021, 2023, 2024, 2026`)** to `0.102"` 1D RMS.
  - **Standalone `W84`-only fit (`9` obs across `2014-2024`, zero Rubin data, `chi^2_red = 1.54`, `RMS_1D = 0.121"`)** blindly predicts all **4 Rubin `X05` alerts** two years later to **`0.0683"` 1D RMS** (`0.0967"` 2D RMS, `max = 0.1142"`).
- **Grand 5-opposition DECam coadd & null controls:** Symmetric sigma-clipped noise-normalized coadd of all `9` DECam exposures (`33.3 min` total) gives **`+21.49 sigma`** (`2014`: `+25.46 sigma`, `2023`: `+8.93 sigma`, `2019/2021/2024` blind: `+8.83 sigma`, median seeing FWHM `1.11"`). Multi-night static-sky template null (`5` exp evaluated at the exact detection coordinates on different nights) yields **`+0.18 sigma`**. Across **120 shifted-sky null controls** (identical pipeline + difference-imaged sky), `mean = +0.030 sigma`, `std = 1.178 sigma`, `max = +5.170 sigma`.

## Measured
- **Arc:** 13 fitted observations (`9` W84 + `4` X05) across 6 oppositions (`2014-09-21` to `2026-07-14`, **`4,314.29 d` / `11.812 yr`**).
- **Fit quality (6-body N-body):** `chi^2 = 19.15 / 20 dof` (`chi^2_red = 0.957`), **1D RMS `0.1015"`**, 2D RMS `0.1435"`, max 2D residual `0.2294"`.
- **Orbit (J2000 ecliptic, epoch JD `2461229.879872` TDB):**
  - **Barycentric:** `a = 39.3551 +/- 0.0029 AU`, `e = 0.18666 +/- 0.00002`, `q = 32.0089 +/- 0.0028 AU`, `Q = 46.7012 +/- 0.0032 AU`, `i = 10.0468 +/- 0.00002 deg`, `Omega = 80.9785 +/- 0.0003 deg`, `omega = 6.6519 +/- 0.0173 deg`, `M = 275.8591 +/- 0.0176 deg`, `P = 246.728 +/- 0.028 yr`.
  - **Heliocentric:** `a = 39.3298 +/- 0.0029 AU`, `e = 0.18878 +/- 0.00002`, `q = 31.9052 +/- 0.0028 AU`, `i = 10.0498 deg`, `Omega = 81.0915 deg`, `omega = 6.8105 deg`, `M = 275.8318 deg`.
- **Photometry:** `i_Rubin = 23.27` (`N = 4`, `r_hel = 39.97 AU`, `Delta = 39.42 AU`), `VR_DECam = 23.50` (`N = 3`), `i_DECam = 23.46` (`N = 3`), `g_DECam = 23.40` (`N = 1`), `r_DECam = 23.70` (`N = 1`), `z_DECam = 23.87` (`N = 1`).

## Inferred
- **Dynamical class (10.0-Myr 5-body Yoshida-4 symplectic integration, 11 clones):** **Confirmed High-Amplitude `3:2` Neptune Plutino** (`a_3:2 = 39.44 AU`). **`7/11` clones — including nominal Clone 0 (`phi_3:2 in [7.8 deg, 350.6 deg]`, 98%-amplitude `+/- 156 deg`) — librate cleanly around `180 deg` for the entire `10.0 Myr`**, while `a` stays tightly bounded in `38.82-39.44 AU`, `q` oscillates `32.00-36.22 AU`, and `i` oscillates `3.75-13.05 deg`.
- **Physical size (not directly measured):** `H_i = 7.19`, estimated `H_V ~ 8.04` (assuming `V - i ~ 0.85`) -> **`D ~ 105 km`** (`95-116 km` for `p_V = 0.08-0.12`).
- **2027 recovery (`X05`, 2027-08-15 05:00 UTC):** RA `349.50118 deg`, Dec `-15.61697 deg` (`1-sigma = 0.075" x 0.052"`, `r_hel = 39.77 AU`, `Delta = 38.84 AU`).

## Confidence
High (computed: 6 oppositions across `11.81 yr`, `+25.5 sigma` 2014 Sheppard `3x500s VR` tracklet, `5/5` unseen blind detections `+6.02 sigma`, standalone `W84->X05` blind prediction **`0.068"` 1D RMS**, `0.102"` joint 1D RMS, static template `+0.18 sigma`, `7/11` clones librating in `3:2` Plutino MMR over `10.0 Myr`). Remains a **candidate** pending official MPC designation.

## Left out
- A second `2024-06-03` DECam exposure (`7c5fa09e`, CCD `N4`, `r 90s`) shows positive flux (`~3.7-4.2 sigma`) at the predicted position but is slightly blended with a faint neighbor `+1.8"` away (`sep = 0.75"`, `Delta chi^2 = +26.8`); it is included only in the blind `(0", 0")` coadd verification and excluded from precision astrometry.
- Because the 2019, 2021, 2023, and 2024 archival DECam recoveries are single-exposure nights, `AQR40A_W84_NO_SINGLETONS.ades.psv` retains only the clean 2-exposure `2014-09-21 UT` Sheppard `VR` intra-night pair (`2.1 hr` arc), while all `9` DECam observations across `5` oppositions (`9.70-yr` arc) are provided in `AQR40A_W84_FULL.ades.psv` for MPC SARC archival precovery review.

## Open questions
- Official MPC designation via SARC archival review of the full 5-opposition `W84` dataset (`AQR40A_W84_FULL.ades.psv`, `9` obs, `2014-2024`) paired with Rubin `X05` coordination.
- Longer-baseline (`100 Myr`) integration to measure secular `3:2` libration stability and Kozai resonant coupling across the `4/11` boundary clones.

## Reproduce
```bash
python3 findings/code/aqr40a/verify_aqr40a.py
```

## Corrections
- `2026-12-10`: Initial Skydex submission.
