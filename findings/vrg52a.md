---
id: vrg52a
name: VRG52A
short_description: "~200 km outer classical KBO candidate at 52.8 AU, linked in Rubin alerts and recovered across 3 DECam oppositions"
subtitle: "Outer Hot Classical KBO · a = 46.19 AU (bary) · i = 25.12 deg · 3 oppositions (2024-2026)"
claim: "Candidate 3-opposition outer hot classical Kuiper Belt Object (VRG52A) discovered via heliocentric linking of 14 public Vera C. Rubin (X05) orphan alerts (Feb 2026), independently recovered across 85 archival CTIO DECam (W84) exposures spanning 2024-2026 (arc = 783.91 d, +28.4 sigma coadd, 19/19 blind 2024 exposures positive at +13.0 sigma), and independently verified on 112 additional held-out Rubin DIA detections (0.161\" radial RMS)."
claim_type: new discovery
status: candidate
kind: outer-hot-classical-kbo-candidate
moving: true
discoverer: "Nassim Louissi (@OortCloudd)"
discovered_date: "2026-12-09"
viewer: solar-orbit
coords:
  ra_deg: 185.4955410
  dec_deg: 8.2823149
  epoch_mjd: 61090.266210
identifiers:
  - VRG52A
images:
  crosshair: false
  cutouts:
    - src: findings/assets/vrg52a/c01_grand_coadd_3opp.webp
      label: "DECam (W84) 3-opp grand diff coadd · 85 exp (91.3 min) · +28.4 sigma"
    - src: findings/assets/vrg52a/c02_2024_blind.webp
      label: "DECam 2024 blind test (0\",0\") · 19 exp (950s) · 19/19 positive (+17.3 sigma coadd)"
    - src: findings/assets/vrg52a/c03_2025_precovery.webp
      label: "DECam 2025 precovery · 35 exp (1740s) · +13.7 sigma"
    - src: findings/assets/vrg52a/c04_2026_recovery.webp
      label: "DECam 2026 recovery · 31 exp (2790s) · +15.5 sigma"
    - src: findings/assets/vrg52a/c05_static_template_null.webp
      label: "DECam 3-opp static sky template null control · 85 exp · -1.85 sigma"
  cutout_label: "CTIO DECam (W84) shift-and-stack coadds · 10.25\" FOV (N up, E left)"
  fov_arcsec: 10.25
  scale_label: '2" (~75,000 km at 52.8 AU)'
summary_rows:
  - label: orbit (bary)
    value: "a 46.19 AU · e 0.144 · i 25.12 deg"
    dim: "q 39.55 AU · Q 52.83 AU · P 313.9 yr"
  - label: size (inferred)
    value: "~198 km (172-210 km)"
    dim: "p_V 0.08-0.12 · H_r 6.49 · r = 52.76 AU"
  - label: arc
    value: "2.146 yr (2024-02-15 to 2026-04-09)"
    dim: "31 W84 + 14 X05 (RMS 0.165\") + 112 held-out X05 (0.161\")"
  - label: blind & null
    value: "2024 blind: 19/19 positive (+13.0 sigma)"
    dim: "template -1.85 sigma · 90 null skies max +2.57 sigma"
viewer_data:
  export_pill: "a = 46.19 AU · r = 52.8 AU · i = 25.1 deg · ~198 km · 3 oppositions"
  el:
    a: 46.267371
    e: 0.142228
    i: 25.13180
    node: 22.34518
    peri: 344.76781
    M0: 169.57657
    n: 0.0031317843
    epoch: 2461103.96811
  obs_jd:
    - 2460355.834761
    - 2460355.847213
    - 2460358.834574
    - 2460370.809915
    - 2460373.804092
    - 2460373.889841
    - 2460385.679047
    - 2460400.806443
    - 2460403.712626
    - 2460727.771600
    - 2460739.755593
    - 2460745.707384
    - 2460760.724583
    - 2460763.709973
    - 2460763.722523
    - 2460766.691846
    - 2460784.702280
    - 2460787.676032
    - 2460787.688212
    - 2460790.656342
    - 2460799.636961
    - 2460820.570753
    - 2461082.825803
    - 2461085.697500
    - 2461090.766210
    - 2461090.822176
    - 2461090.838581
    - 2461091.738701
    - 2461091.779216
    - 2461094.726915
    - 2461094.750617
    - 2461095.687555
    - 2461095.707946
    - 2461095.788601
    - 2461096.845726
    - 2461096.852997
    - 2461097.883562
    - 2461098.714786
    - 2461115.670869
    - 2461121.644911
    - 2461124.643272
    - 2461124.675086
    - 2461135.672148
    - 2461137.769368
    - 2461139.745673
  nights:
    - [2460355.834761, 0, W84]
    - [2460355.847213, 0, W84]
    - [2460358.834574, 0, W84]
    - [2460370.809915, 0, W84]
    - [2460373.804092, 0, W84]
    - [2460373.889841, 0, W84]
    - [2460385.679047, 0, W84]
    - [2460400.806443, 0, W84]
    - [2460403.712626, 0, W84]
    - [2460727.771600, 0, W84]
    - [2460739.755593, 0, W84]
    - [2460745.707384, 0, W84]
    - [2460760.724583, 0, W84]
    - [2460763.709973, 0, W84]
    - [2460763.722523, 0, W84]
    - [2460766.691846, 0, W84]
    - [2460784.702280, 0, W84]
    - [2460787.676032, 0, W84]
    - [2460787.688212, 0, W84]
    - [2460790.656342, 0, W84]
    - [2460799.636961, 0, W84]
    - [2460820.570753, 0, W84]
    - [2461082.825803, 0, W84]
    - [2461085.697500, 0, W84]
    - [2461090.766210, 0, X05]
    - [2461090.822176, 0, X05]
    - [2461090.838581, 0, X05]
    - [2461091.738701, 0, X05]
    - [2461091.779216, 0, X05]
    - [2461094.726915, 0, X05]
    - [2461094.750617, 0, X05]
    - [2461095.687555, 0, X05]
    - [2461095.707946, 0, X05]
    - [2461095.788601, 0, X05]
    - [2461096.845726, 0, X05]
    - [2461096.852997, 0, X05]
    - [2461097.883562, 0, X05]
    - [2461098.714786, 0, X05]
    - [2461115.670869, 0, W84]
    - [2461121.644911, 0, W84]
    - [2461124.643272, 0, W84]
    - [2461124.675086, 0, W84]
    - [2461135.672148, 0, W84]
    - [2461137.769368, 0, W84]
    - [2461139.745673, 0, W84]
reproduce:
  command: "python3 findings/code/vrg52a/verify_vrg52a.py"
  files:
    - path: findings/code/vrg52a/VRG52A_W84_3opp.ades.psv
      label: "ADES v2022 PSV astrometry — 31 CTIO DECam (W84) measurements across 2024-2026"
    - path: findings/code/vrg52a/VRG52A_X05_Rubin.ades.psv
      label: "ADES v2022 PSV astrometry — 14 public Vera C. Rubin (X05) discovery alerts (Feb 2026)"
    - path: findings/code/vrg52a/verify_vrg52a.py
      label: "Verification script for observation counts, arc, photometry, and size range"
  repo: null
  data_inputs: "Public Vera C. Rubin / Fink LSST orphan alerts (Feb 2026, X05) and public NOIRLab Astro Data Archive CTIO DECam InstCal CCDs (W84, programs 2023A-237157, 2024B-763968, 2025A-898110, 2025B-589422)"
credit:
  observed_by: "Vera C. Rubin Observatory LSST Operations Team (X05); CTIO DECam / NOIRLab public archive programs (W84: G. Narayan, A. Rest, D. Brout, D. Sand)"
  measured_by: "Nassim Louissi (31 DECam W84 archival positions); Vera C. Rubin Alert Production Pipeline (14 X05 positions)"
  found_by: "Nassim Louissi (@OortCloudd) using an independent GPU heliocentric linker built with AI agents (Gemini 4 Neon & Opus 5.5); independent 112-detection Rubin archive & MPC ITF verification by Anton Sibilev"
data:
  survey: "Vera C. Rubin Observatory (X05 via Fink public broker) & CTIO DECam (W84 via NOIRLab Astro Data Archive)"
  release: "Public 2026 Rubin/Fink LSST alert stream; Public NOIRLab DECam InstCal FITS (2024-2026)"
  usage_rules: "All attached cutouts are from public NOIRLab DECam (W84) InstCal FITS images; X05 coordinates are public Fink LSST alert centroids (no proprietary Rubin cutouts republished)."
known_check:
  date: "2026-12-09"
  sources:
    - "JPL Small-Body Database (orbital element box search: a=44.5-48.0 AU, e=0.05-0.25, i=23-27.5 deg, Omega=18-27 deg)"
    - "IMCCE SkyBoT (W84, 180\" cone across 2024-02-15, 2025-05-04, and 2026-03-25)"
    - "MPC MPChecker (30' cone) & MPC PCCP"
    - "MPC Isolated Tracklet File (ITF) replica cross-check by Anton Sibilev (2026-12-09)"
    - "Pan-STARRS DR2 (3\" static-source check at all 31 W84 epochs) & Gaia DR3"
  result: "0 catalogued matches in JPL SBDB (4 objects in the element box sit near perihelion at M~325-11 deg vs M=171 deg for VRG52A), IMCCE SkyBoT, MPChecker, or PCCP. Independent cross-check against an MPC database replica by Anton Sibilev confirmed that 44 of 126 Feb 2026 Rubin detections exist as unlinked MPC ITF (status I) observations, confirming the object is not yet linked or provisionally designated."
reported_to: "DECam (W84) astrometry accepted for processing by the Minor Planet Center on 2026-12-10 (Submission ID 2026-12-10T07:07:58.229_0000COUF; 10 W84 obs across 5 nights, 3 oppositions, 0 X05; ACK 07:08:22 UTC). Observation checks are pending. SARC review requested; shared with Vera C. Rubin community (community.lsst.org) & Fink on 2026-12-09."
---

## Evidence
- **Discovery in public Vera C. Rubin alerts (`X05`, Feb 2026):** An independent heliocentric inter-night linker scanning public Fink LSST orphan alerts (`ssObjectId = 0`) linked **14 detections across 7 nights** (`2026-02-19` to `2026-02-27`, `7.95 d` arc), yielding a `+21.2 sigma` difference coadd on a flat static template (`-0.4 sigma`), with consistent multi-band magnitudes (`g = 24.36`, `r = 23.74`, `i = 23.25`).
- **Independent recovery across 3 oppositions in public CTIO DECam (`W84`) archives (`2024-2026`, `783.91 d` arc):**
  - **2026 opposition (`2026-02-10` to `2026-04-09`, 31 stacked exposures, 2790 s):** Shift-and-stack difference coadd reaches **`+15.5 sigma`** (`+14.7 sigma` IVW; static template `-1.41 sigma`), with 9 single-exposure detections up to `+7.2 sigma` (`2026-03-24 r N14`). On CCD `N14` alone (23 exposures), the exact `-1x` reverse-velocity control gives **`-1.30 sigma`** vs **`+11.58 sigma`** forward.
  - **2025 opposition (`2025-02-20` to `2025-05-24`, 35 exposures, 1740 s):** Recovered along the 1D `32.4" x 1.2"` uncertainty line predicted from 2026 (`Delta chi^2_2026 = 0.7`), reaching **`+13.7 sigma`** (`+14.9 sigma` IVW; template `-0.76 sigma`), with 13 individual detections up to `+7.4 sigma`. Held-out Feb-Mar 2025 exposures predicted blindly from Apr-May 2025 + 2026 gave **`8/8` positive** (`+6.43 sigma` combined, zero free parameters).
  - **2024 opposition — strictly blind test (`2024-02-14` to `2024-04-02`, 19 exposures, 950 s):** Predicted to `(0.18", 0.26")` 1-sigma from the 2025-2026 orbit alone and evaluated strictly at `(0", 0")` with zero free parameters: **`19/19` exposures (`100%`) have positive forced-photometry flux**, **`+12.99 sigma`** combined (`+17.26 sigma` difference coadd; template `-0.76 sigma`), including 9 individual detections (`3.4` to `6.2 sigma`).
  - **Grand 3-opposition DECam coadd (85 exposures, 91.3 min):** **`+28.40 sigma`** (`+25.3 sigma` IVW), static template **`-1.85 sigma`**, stellar PSF FWHM `1.40"` (vs `1.15"` median single-frame seeing). Across **90 shifted-sky null controls** (30 per opposition), `mean = -0.08 sigma`, `std = 1.13 sigma`, `max = +2.57 sigma`. Zero Pan-STARRS DR2 static sources lie within `3.0"` of any of the 31 `W84` positions.
  - **Independent cross-telescope consistency:** The standalone `W84`-only 3-opposition orbit (31 DECam points, zero Rubin data) blindly predicts all 14 Rubin `X05` positions to **`0.111"` 1D RMS**.
- **Independent third-party verification (Anton Sibilev, 2026-12-09):** Searching the Rubin alert archive along our published orbit independently recovered **126 Rubin DIA detections** across the same 7 nights in Feb 2026 (our 14 original alerts plus **112 additional held-out detections** never used in the orbit fit). The 112 held-out detections match the orbit to **`0.161"` radial RMS** (max offset **`0.515"`**), and 44 of the 126 detections match unlinked `status I` entries in the MPC Isolated Tracklet File (ITF).

## Measured
- **Arc:** 45 fitted observations (`31` CTIO DECam `W84` + `14` Vera C. Rubin `X05`) spanning `2024-02-15` to `2026-04-09` (**`783.91 days` / `2.146 yr`** across 3 consecutive oppositions), plus 112 independently verified held-out Rubin `X05` detections (`0.161"` radial RMS).
- **Discovery alert position (`2026-02-19T06:23:20.585Z`, `X05`):** RA `185.4955410 deg`, Dec `+8.2823149 deg` (ecliptic latitude `beta = +9.8 deg`).
- **Multi-band AB photometry (Gaia DR3 astrometry / Pan-STARRS DR2 & LSST2502 photometry):**
  - DECam (`W84`, 85 exposures): `g = 24.41 +/- 0.12`, `r = 23.63 +/- 0.05`, `i = 23.32 +/- 0.09` (`g - i = +1.09 +/- 0.15`).
  - Rubin (`X05`, 14 alerts): `g = 24.36 +/- 0.14`, `r = 23.74 +/- 0.06`, `i = 23.25 +/- 0.06` (`g - i = +1.11 +/- 0.15`; agrees to `0.02 mag`).
- **6-body N-body orbit fit (Sun + Earth + Jupiter-Neptune, light-time corrected, J2000 ecliptic, epoch MJD TDB `61103.468115` = JD `2461103.96811`):**
  - **Joint `X05 + W84` (45 obs, `chi^2_red = 1.080`, 1D RMS `0.165"`, 2D RMS `0.233"`):**
    - Barycentric: `a = 46.1886 +/- 0.0023 AU`, `e = 0.14376 +/- 0.00015`, `q = 39.5485 +/- 0.0077 AU`, `Q = 52.8287 +/- 0.0070 AU`, `i = 25.1159 +/- 0.0005 deg`, `Omega = 22.3664 deg`, `omega = 343.60 +/- 0.37 deg`, `M = 171.08 +/- 0.49 deg`, `P = 313.91 +/- 0.02 yr`.
    - Heliocentric osculating: `a = 46.2674 +/- 0.0023 AU`, `e = 0.14223 +/- 0.00017`, `i = 25.1318 +/- 0.0005 deg`, `Omega = 22.3452 deg`, `omega = 344.77 +/- 0.37 deg`, `M = 169.58 +/- 0.49 deg`.
  - **Standalone `W84`-only (31 DECam obs, `chi^2_red = 1.175`, 1D RMS `0.185"`):** `a_bary = 46.1889 +/- 0.0029 AU`, `e = 0.14381 +/- 0.00017`, `i = 25.1152 +/- 0.0007 deg`.

## Inferred
- **Dynamical class (Gladman et al. 2008):** Outer hot classical Kuiper Belt Object (`39.4 < a_bary < 47.8 AU`, `q = 39.55 AU`, `i = 25.12 deg`, `P / P_Neptune = 1.904`, `1.54 AU` inside the 2:1 resonance), currently observed right near aphelion (`r = 52.76 AU` vs `Q = 52.83 AU`).
- **Absolute magnitude & diameter (not directly measured):** At `r = 52.764 AU`, `Delta = 51.896 AU`, `alpha = 0.52 deg` (2026-02-23), `H_r = 6.49 +/- 0.07` and `H_V = 6.75 +/- 0.07` (assuming `V - r = +0.25`). For typical hot-classical TNO geometric albedos `p_V = 0.08-0.12`, the inferred diameter is **`172-210 km`** (`~198 km` at `p_V = 0.09`; wider range `140-295 km` across `p_V = 0.04-0.18`).
- **Why previously missed:** Caught near aphelion (`+1.27 mag` / `3.2x` fainter than at perihelion, pushing it to `r ~ 23.7`) at `beta = +9.8 deg` above the ecliptic plane.
- **2027 recovery ephemeris (site `X05`, `1-sigma` uncertainty `+/-0.11" x +/-0.13"`):** `2027-03-15 06:00 UT`: RA `185.76352 deg`, Dec `+7.78502 deg` (`Delta = 51.810 AU`).

## Confidence
High (computed multi-opposition blind verification + independent third-party check). Two independent telescopes (`X05` and `W84`), a strictly blind 2024 recovery (`19/19` positive, `+12.99 sigma`), a `+28.40 sigma` 85-exposure stack against a `-1.85 sigma` static template and 90 null skies (`max +2.57 sigma`), and 112 independently verified held-out Rubin detections (`0.161"` radial RMS) confirm a real moving TNO. It remains a **candidate** until assigned an official MPC provisional designation.

## Left out
- Of 88 public 2026 DECam exposures within `1.25 deg`, 56 fell off active CCDs or in CCD gaps (32 on active CCD; 1 excluded for a cosmic-ray hit in the `31`-frame coadd).
- In the 31-line `W84` ADES block, 5 nights contain 2-exposure intra-night tracklets (`2024-02-15`, `2024-03-04`, `2025-03-29`, `2025-04-22`, `2026-03-25`), while 21 nights are single-exposure nights from supernova-cadence DECam programs (`SNR 3.1-7.4 sigma`), and 54 fainter exposures from the 85-frame coadd with single-frame `SNR < 3.1 sigma` were kept in the stack but excluded from single-frame astrometry.
- 39 older archival DECam exposures (`2016-2021`) falling within `1.15 deg` of the backward ephemeris have not yet been stacked.
- The 112 additional Feb 2026 Rubin DIA detections identified independently by Anton Sibilev are not yet included in the attached 45-observation fit.

## Open questions
- Official MPC linkage of the 44 unlinked `status I` Rubin ITF observations with the 3-opposition DECam `W84` precoveries (via Rubin/SARC coordination) and assignment of a provisional designation.
- Optional extension of the arc to 7-10 years using the 39 archival 2016-2021 DECam exposures, plus 4th-opposition recovery in 2027 (`r ~ 23.6`, uncertainty `+/-0.12"`).

## Reproduce
```bash
python3 findings/code/vrg52a/verify_vrg52a.py
```
Both ADES v2022 PSV files (`findings/code/vrg52a/VRG52A_W84_3opp.ades.psv` and `VRG52A_X05_Rubin.ades.psv`) can also be refit directly in Find_Orb or checked against MPChecker.

## Corrections
- `2026-12-09`: Initial Skydex submission incorporating the 3-opposition DECam (`W84`) recovery, Rubin (`X05`) discovery alerts, and Anton Sibilev's independent 112-detection Rubin archive & MPC ITF verification.
- `2026-12-10`: Recorded MPC processing acknowledgement `2026-12-10T07:07:58.229_0000COUF` (ACK `07:08:22 UTC`) for the zero-singleton 3-opposition DECam `W84` tracklet batch (10 obs across 5 nights; observation checks pending; no Rubin `X05` observations covered by this receipt; supersedes earlier rejected receipt). Status remains `candidate`.
