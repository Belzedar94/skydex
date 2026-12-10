---
id: xmm38a
name: XMM38A
short_description: "~132 km outer eccentric KBO candidate across 7 oppositions (2013-2026, 13.1-yr Rubin + DECam arc)"
subtitle: "Outer Eccentric Hot KBO · a = 45.76 AU · e = 0.230 · i = 18.54 deg · 7 oppositions (2013-2026)"
claim: "Candidate 7-opposition outer eccentric hot Kuiper Belt Object (XMM38A, a_bary = 45.761 AU, e = 0.2300, q = 35.24 AU, i = 18.54 deg) discovered in 26 public Vera C. Rubin (X05) orphan alerts (140.7 d arc) and precovered across 6 CTIO DECam (W84) oppositions back to 2013 (13.07-yr arc, +49.4 sigma coadd, RMS 0.114\")."
claim_type: new discovery
status: candidate
kind: outer-eccentric-kbo-candidate
moving: true
discoverer: "Nassim Louissi (@OortCloudd)"
discovered_date: "2026-12-10"
viewer: solar-orbit
coords:
  ra_deg: 36.1614394
  dec_deg: -4.5376764
  epoch_mjd: 61235.415846
identifiers:
  - XMM38A
images:
  crosshair: false
  cutouts:
    - src: findings/assets/xmm38a/c01_grand_coadd_6opp.webp
      label: "DECam (W84) 6-opp grand coadd · 96 exp (116.8 min) · +49.4 sigma"
    - src: findings/assets/xmm38a/c02_2013_blind_oldest.webp
      label: "DECam 2013 strictly blind oldest opp (0\",0\") · 3/3 positive (+14.3 sigma)"
    - src: findings/assets/xmm38a/c03_2018_blind_precovery.webp
      label: "DECam 2018 blind precovery · 10/10 positive · +15.8 sigma"
    - src: findings/assets/xmm38a/c04_2025_precovery.webp
      label: "DECam 2025 precovery · 56 exp · +35.0 sigma"
    - src: findings/assets/xmm38a/c05_static_template_null.webp
      label: "DECam 6-opp static sky template null · 96 exp · -1.17 sigma"
  cutout_label: "CTIO DECam (W84) shift-and-stack coadds · 10.25\" FOV (N up, E left)"
  fov_arcsec: 10.25
  scale_label: '2" (~55,000 km at 37.7 AU)'
summary_rows:
  - label: orbit (bary)
    value: "a 45.76 AU · e 0.230 · i 18.54 deg"
    dim: "q 35.24 AU · Q 56.28 AU · P 309.4 yr"
  - label: size (inferred)
    value: "~132 km (120-148 km)"
    dim: "p_V 0.08-0.12 · H_r 7.16 · r = 37.7 AU"
  - label: arc
    value: "13.07 yr (2013-11-05 to 2026-12-02)"
    dim: "53 W84 + 26 X05 · 7 oppositions · RMS 0.114\""
  - label: blind & null
    value: "2013 blind (3/3, +14.3 sigma) · W84->X05 0.073\""
    dim: "template -1.17 sigma · 216 nulls max +4.70 sigma"
viewer_data:
  export_pill: "a = 45.76 AU · e = 0.230 · i = 18.5 deg · ~132 km · 7 oppositions (13.1 yr)"
  el:
    a: 45.935053
    e: 0.233416
    i: 18.54436
    node: 135.93609
    peri: 305.35940
    M0: 328.75114
    n: 0.0031658311
    epoch: 2461349.73838
  obs_jd:
    - 2456601.652838
    - 2457383.605017
    - 2458368.885140
    - 2458368.886225
    - 2458368.887305
    - 2458368.888429
    - 2458369.727040
    - 2458369.727916
    - 2458373.658292
    - 2458373.666726
    - 2459860.670800
    - 2459875.732299
    - 2459875.732787
    - 2459881.718492
    - 2459881.718989
    - 2460605.721420
    - 2460605.722822
    - 2460619.662198
    - 2460619.663631
    - 2460622.702150
    - 2460622.703572
    - 2460627.631847
    - 2460627.633257
    - 2460627.724910
    - 2460844.908958
    - 2460850.910247
    - 2460850.912643
    - 2460863.941758
    - 2460863.942887
    - 2460863.944139
    - 2460863.945508
    - 2460865.912933
    - 2460865.914190
    - 2460874.899125
    - 2460874.900395
    - 2460874.901757
    - 2460925.733097
    - 2460931.762182
    - 2460931.763327
    - 2460931.764597
    - 2460931.765979
    - 2460931.778121
    - 2460934.802511
    - 2460934.803669
    - 2460934.804933
    - 2460934.806307
    - 2460934.823535
    - 2460934.827177
    - 2460937.682527
    - 2460940.789257
    - 2460940.792882
    - 2460943.807723
    - 2460943.811355
    - 2461235.915846
    - 2461343.634058
    - 2461343.634285
    - 2461343.634578
    - 2461343.634799
    - 2461344.691518
    - 2461350.676553
    - 2461350.677017
    - 2461350.700790
    - 2461351.673364
    - 2461352.672938
    - 2461353.671654
    - 2461353.672118
    - 2461355.671149
    - 2461355.671615
    - 2461356.645139
    - 2461356.659401
    - 2461356.669980
    - 2461356.670445
    - 2461357.662955
    - 2461358.639075
    - 2461359.680669
    - 2461372.612752
    - 2461375.610702
    - 2461376.604330
    - 2461376.604790
  nights:
    - [2456601.652838, 0, W84]
    - [2457383.605017, 0, W84]
    - [2458368.885140, 0, W84]
    - [2458368.886225, 0, W84]
    - [2458368.887305, 0, W84]
    - [2458368.888429, 0, W84]
    - [2458369.727040, 0, W84]
    - [2458369.727916, 0, W84]
    - [2458373.658292, 0, W84]
    - [2458373.666726, 0, W84]
    - [2459860.670800, 0, W84]
    - [2459875.732299, 0, W84]
    - [2459875.732787, 0, W84]
    - [2459881.718492, 0, W84]
    - [2459881.718989, 0, W84]
    - [2460605.721420, 0, W84]
    - [2460605.722822, 0, W84]
    - [2460619.662198, 0, W84]
    - [2460619.663631, 0, W84]
    - [2460622.702150, 0, W84]
    - [2460622.703572, 0, W84]
    - [2460627.631847, 0, W84]
    - [2460627.633257, 0, W84]
    - [2460627.724910, 0, W84]
    - [2460844.908958, 0, W84]
    - [2460850.910247, 0, W84]
    - [2460850.912643, 0, W84]
    - [2460863.941758, 0, W84]
    - [2460863.942887, 0, W84]
    - [2460863.944139, 0, W84]
    - [2460863.945508, 0, W84]
    - [2460865.912933, 0, W84]
    - [2460865.914190, 0, W84]
    - [2460874.899125, 0, W84]
    - [2460874.900395, 0, W84]
    - [2460874.901757, 0, W84]
    - [2460925.733097, 0, W84]
    - [2460931.762182, 0, W84]
    - [2460931.763327, 0, W84]
    - [2460931.764597, 0, W84]
    - [2460931.765979, 0, W84]
    - [2460931.778121, 0, W84]
    - [2460934.802511, 0, W84]
    - [2460934.803669, 0, W84]
    - [2460934.804933, 0, W84]
    - [2460934.806307, 0, W84]
    - [2460934.823535, 0, W84]
    - [2460934.827177, 0, W84]
    - [2460937.682527, 0, W84]
    - [2460940.789257, 0, W84]
    - [2460940.792882, 0, W84]
    - [2460943.807723, 0, W84]
    - [2460943.811355, 0, W84]
    - [2461235.915846, 0, X05]
    - [2461343.634058, 0, X05]
    - [2461343.634285, 0, X05]
    - [2461343.634578, 0, X05]
    - [2461343.634799, 0, X05]
    - [2461344.691518, 0, X05]
    - [2461350.676553, 0, X05]
    - [2461350.677017, 0, X05]
    - [2461350.700790, 0, X05]
    - [2461351.673364, 0, X05]
    - [2461352.672938, 0, X05]
    - [2461353.671654, 0, X05]
    - [2461353.672118, 0, X05]
    - [2461355.671149, 0, X05]
    - [2461355.671615, 0, X05]
    - [2461356.645139, 0, X05]
    - [2461356.659401, 0, X05]
    - [2461356.669980, 0, X05]
    - [2461356.670445, 0, X05]
    - [2461357.662955, 0, X05]
    - [2461358.639075, 0, X05]
    - [2461359.680669, 0, X05]
    - [2461372.612752, 0, X05]
    - [2461375.610702, 0, X05]
    - [2461376.604330, 0, X05]
    - [2461376.604790, 0, X05]
reproduce:
  command: "python3 findings/code/xmm38a/verify_xmm38a.py"
  files:
    - path: findings/code/xmm38a/XMM38A_W84_NO_SINGLETONS.ades.psv
      label: "ADES v2022 PSV — 47 W84 zero-singleton tracklet obs (17 nights, 4 opp 2018-2025)"
    - path: findings/code/xmm38a/XMM38A_W84_FULL.ades.psv
      label: "ADES v2022 PSV — all 53 DECam (W84) measurements across 6 oppositions (2013-2025)"
    - path: findings/code/xmm38a/XMM38A_X05_Rubin.ades.psv
      label: "ADES v2022 PSV — 26 public Vera C. Rubin (X05) alerts (15 nights, 140.7 d, 2026)"
    - path: findings/code/xmm38a/verify_xmm38a.py
      label: "Standalone verification script (counts, zero-singleton check, photometry)"
  repo: null
  data_inputs: "Public Vera C. Rubin / Fink LSST orphan alerts (X05, XMM-LSS) and public NOIRLab CTIO DECam (W84) InstCal FITS (2013B-0453 S. Sheppard, DES, 2022-2025 programs)"
credit:
  observed_by: "Vera C. Rubin Observatory LSST Operations Team (X05); CTIO DECam / NOIRLab public archive (W84, incl. 2013B-0453 S. Sheppard & 2015-2025 programs)"
  measured_by: "Nassim Louissi (53 DECam W84 archival positions calibrated to Gaia DR3); Vera C. Rubin Alert Production Pipeline (26 X05 positions)"
  found_by: "Nassim Louissi (@OortCloudd) using an all-sky GPU heliocentric linker built with AI agents (Gemini 4 Neon & Opus 5.5)"
data:
  survey: "Vera C. Rubin Observatory (X05 via Fink/BigQuery) & CTIO DECam (W84 via NOIRLab Astro Data Archive)"
  release: "Public 2026 Rubin/Fink LSST alert stream; Public NOIRLab DECam InstCal FITS (2013-2025)"
  usage_rules: "All cutouts are from public NOIRLab DECam (W84) InstCal FITS images; X05 coordinates are public Fink LSST alert centroids (no proprietary Rubin cutouts republished)."
known_check:
  date: "2026-12-10"
  sources:
    - "JPL Small-Body Database (locked 13-yr element box + wide q > 15 AU scan)"
    - "IMCCE SkyBoT (300\" cone across all 7 oppositions: 2013, 2015, 2018, 2022, 2024, 2025, 2026)"
    - "MPC MPChecker (15' cone, V <= 25.0 across 5 oppositions) & MPC PCCP / NEOCP"
    - "Gaia DR3 & Pan-STARRS DR2 (0/53 W84 static sources within 3.0\")"
    - "Skydex existing findings/*.md"
  result: "0 matches in JPL SBDB, IMCCE SkyBoT, MPChecker, PCCP, or Skydex. 26/26 Rubin detections carry ssObjectId = 0."
reported_to: "DECam (W84) astrometry accepted for processing by the Minor Planet Center on 2026-12-10 (Submission ID 2026-12-10T08:33:22.114_0000COUy; 47 W84 obs across 17 nights, 4 oppositions, 0 X05; ACK 08:33:52 UTC). Observation checks are pending."
---

## Evidence
- **Discovery in public Vera C. Rubin alerts (`X05`, XMM-LSS):** Linked across **15 nights (`140.69 d` arc, `2026-07-14` to `2026-12-02`)** and expanded in Fink to **26 alerts** (all `ssObjectId = 0`).
- **Strictly blind 13-year-back 2013 test (`2013-11-05`, `2013B-0453` S. Sheppard, predicted from `2015-2026` alone to `+/-0.12" x +/-0.06"`):** All **`3/3` (100%)** frames positive at `(0", 0")` (`+9.63, +9.30, +9.55 sigma`; coadd **`+14.34 sigma`**, IVW **`+15.12 sigma`**), moving `8.2"` West in lockstep with the blind orbit. Uncontaminated Frame 3 (`0` PS1/Gaia sources within `3.0"`) = **`+9.55 sigma`** (`template = -0.28 sigma`).
- **Secondary blind test (2018) & cross-telescope verification:** 2018 predicted blindly from `2022-2026`: **`10/10` (100%) positive**, coadd **`+15.83 sigma`** (`IVW +17.84 sigma`, template `-0.15 sigma`). Standalone `W84`-only 6-opp fit (53 obs, zero Rubin data) blindly predicts all **26 Rubin `X05` alerts** to **`0.0730"` 1D RMS** (`mean = (-0.012", +0.004")`).
- **Grand 6-opposition DECam coadd (`96` exp, `116.8 min`, `2013-2025`):** **`+49.43 sigma` diff** (`+43.50 sigma` IVW), static template **`-1.17 sigma`**, shifted-sky null **`-1.65 sigma`**, PSF FWHM `1.02"` (stars `1.15"`). Across **216 shifted-sky null controls** (36/opp), `mean = +0.058 sigma`, `std = 1.123 sigma`, `max = +4.70 sigma`.
- **Physical inbound brightening:** Brightens by `~0.42 mag` from `2013` (`r = 41.4 AU`) to `2026` (`r = 37.7 AU`), with `H_i(DECam) = 6.817` vs `H_i(Rubin) = 6.776` (agrees to `0.04 mag`).

## Measured
- **Arc:** 79 fitted observations (`53` W84 + `26` X05) across 7 oppositions (`2013-2026`, **`4,774.95 d` / `13.073 yr`**).
- **Fit quality (6-body N-body):** `chi^2 = 155.32 / 152 dof` (`chi^2_red = 1.022`), **1D RMS `0.1137"`**, 2D RMS `0.1609"`.
- **Orbit (J2000 ecliptic, epoch JD `2461349.738379` TDB):**
  - **Barycentric:** `a = 45.76097 +/- 0.00085 AU`, `e = 0.229950 +/- 0.000009`, `q = 35.23823 +/- 0.00041 AU`, `Q = 56.2837 +/- 0.0014 AU`, `i = 18.53794 +/- 0.00001 deg`, `Omega = 135.82904 deg`, `omega = 305.4736 +/- 0.0030 deg`, `M = 328.5004 +/- 0.0024 deg`, `P = 309.357 +/- 0.009 yr`.
  - **Heliocentric:** `a = 45.93505 +/- 0.00086 AU`, `e = 0.233417 +/- 0.000009`, `q = 35.21305 +/- 0.00041 AU`, `i = 18.54436 deg`, `Omega = 135.93609 deg`, `omega = 305.3594 deg`, `M = 328.7511 deg`.
- **Photometry:** `H_g = 8.01`, `H_r = 7.16`, `H_i = 6.80`, `H_z = 6.56` (`g - r = +0.85`, `r - i = +0.35`, `g - i = +1.19`).

## Inferred
- **Dynamical class:** Outer eccentric hot KBO (`a = 45.76 AU`, `e = 0.230`, `q = 35.24 AU`, `i = 18.54 deg`), currently inbound at `r = 37.70 AU`.
- **Physical size (not directly measured):** `H_r = 7.16 +/- 0.05`, `H_V = 7.52 +/- 0.07` -> **`D ~ 132 km`** (`p_V = 0.10`; `120-148 km` for `p_V = 0.08-0.12`, `98-209 km` for `p_V = 0.04-0.18`).
- **2027 recovery (`X05`, Oct 15 2027):** RA `37.24572 deg`, Dec `-4.91514 deg` (`1-sigma = 0.025" x 0.013"`, `r ~ 22.96`).

## Confidence
High (computed: 7 oppositions across 13.07 yr, `+49.4 sigma` grand coadd, blind 2013 & 2018 recoveries, `W84->X05` `0.073"`). Remains a **candidate** pending official MPC designation.

## Left out
- Two of the three `2013-11-05` frames were excluded from ADES astrometry strictly to enforce `0` PS1/Gaia sources within `3.0"` (faint `i=21.78` source nearby; Frame 3 is completely clear at `+9.55 sigma`).
- 6 single-exposure W84 nights dropped from `XMM38A_W84_NO_SINGLETONS.ades.psv` (leaving **47 obs across 17 tracklet nights spanning 4 oppositions 2018-2025**) and retained in `XMM38A_W84_FULL.ades.psv`.

## Open questions
- Official MPC designation via W84 zero-singleton tracklet submission (`47` obs across 4 oppositions) and Rubin `X05` coordination.

## Reproduce
```bash
python3 findings/code/xmm38a/verify_xmm38a.py
```

## Corrections
- `2026-12-10`: Initial Skydex submission.
- `2026-12-10`: Recorded MPC processing acknowledgement `2026-12-10T08:33:22.114_0000COUy` (ACK `08:33:52 UTC`) for the DECam `W84` zero-singleton batch (47 obs across 17 nights, 0 `X05`). Observation checks are pending; status remains `candidate`.
