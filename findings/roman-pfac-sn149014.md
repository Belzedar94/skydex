---
id: roman-pfac-sn149014
name: Roman PFAC SN 149014
short_description: Ultra-deep fading infrared Type Ia supernova candidate (z ~ 1.27) across 5 Roman detectors
subtitle: 61-day 5-band fade (24.8 to 25.9 AB) · 17-star 0.01-0.02 mag controls · PID 1084 PFAC
claim: Candidate ultra-deep Type Ia supernova (z = 1.27 +/- 0.05) on a compact ~25.8 AB host galaxy in NASA Roman Space Telescope commissioning field PID 1084 (PFAC), verified across 5 WFI detectors (48 clean L2 frames, 17-star differential control RMS 0.012-0.024 mag).
claim_type: new discovery
kind: supernova-candidate
moving: false
discoverer: Joshua Wolk (@WoshuaJolk)
discovered_date: '2026-12-09'
viewer: data-plot
coords:
  ra_deg: 262.925096
  dec_deg: 73.080868
  epoch_mjd: 61314.4459
identifiers:
- Roman PID 1084 PFAC SN_1B_149014
- r0108402002001001001_0011_wfi16_f158
images:
  cutout: findings/assets/roman-pfac-sn149014/cutout.png
  cutouts:
  - src: findings/assets/roman-pfac-sn149014/day00_wfi16.png
    label: "ROMAN F158 · Day +00 (WFI16 · 24.91 AB cal)"
  - src: findings/assets/roman-pfac-sn149014/day13_wfi17.png
    label: "ROMAN F158 · Day +13 (WFI17 · 25.00 AB cal)"
  - src: findings/assets/roman-pfac-sn149014/day36_wfi01_17.png
    label: "ROMAN F158 · Day +36 Fading (WFI01+17 · 25.38 AB cal)"
  - src: findings/assets/roman-pfac-sn149014/day61_wfi18.png
    label: "ROMAN F158 · Day +61 Host Floor (WFI18 · 25.47 AB cal)"
  - src: findings/assets/roman-pfac-sn149014/diff_day00_minus_61.png
    label: "DIFFERENCE · Day +00 minus Day +61 (red = fading transient)"
  cutout_label: ROMAN WFI F158 (1.58 um · N up, E left)
  fov_arcsec: 8.5
  survey: ps1
  blink_surveys:
  - ps1
  - dss2
  - unwise
  scale_label: 2.0" (~17 kpc at z=1.27)
summary_rows:
- label: fade (cal)
  value: +0.56 to +0.84 mag
  dim: F129 +0.84 (6.0 sigma) · F158 +0.56 (5.5 sigma) · F106 +0.68 (3.0 sigma)
- label: model fit
  value: Type Ia SN · z = 1.27 +/- 0.05
  dim: M_B ~ -19.8 · dBIC +3.6 vs AGN (+22.7 vs CC) · ~80-90% SN
- label: controls
  value: 17 stars · 0.012-0.024 mag RMS
  dim: 48 clean L2 frames · 5 WFI chips · removes 0.10-0.16m chip ZP bias
- label: host
  value: Compact ~25.8 AB host
  dim: +3 to +9 sigma broader FWHM than PSF stars · flattens ~200 nJy at Day +61
- label: test
  value: early-2027 revisit
  dim: drop to host floor (~25.8 AB) locks SN · flickering favors AGN
- label: coords
  value: RA 262.9251° · Dec +73.0809°
  dim: Draco · PID 1084 PFAC Deep Field (0 TNS Roman hits in PFAC)
viewer_data:
  export_pill: 22-epoch 5-band chip-ZP-calibrated Roman L2 fade · z = 1.27 Ia fit
  plot:
    mode: timeseries
    x_label: Days Since First Roman Epoch (MJD 61314.42)
    y_label: Calibrated Flux (nJy, EE-corr)
    x_min: -3
    x_max: 65
    y_min: 0
    y_max: 500
    legend_pos: top-right
    annotations:
    - x: 2.5
      y: 452.7
      text: 'Peak · 24.76 AB (F129)'
      align: left
      color: '#2563eb'
    - x: 12.8
      y: 123.0
      text: 'F087 7.2 sigma · 26.18 AB'
      align: center
      color: '#059669'
    - x: 60.9
      y: 235.5
      text: 'Host floor ~25.5-25.8 AB'
      align: right
      color: '#d97706'
    series:
    - label: F158 · 1.58 um (5 chips cal)
      color: '#d97706'
      style: line+points
      points:
      - - 0.03
        - 395.4
      - - 4.31
        - 424.4
      - - 5.72
        - 401.3
      - - 12.89
        - 362.2
      - - 35.88
        - 255.8
      - - 37.21
        - 294.1
      - - 60.9
        - 235.5
    - label: F129 · 1.29 um (3 chips cal)
      color: '#2563eb'
      style: line+points
      points:
      - - 2.5
        - 452.7
      - - 5.62
        - 391.8
      - - 35.73
        - 232.1
      - - 60.74
        - 209.1
    - label: F184 · 1.84 um (4 chips cal)
      color: '#9333ea'
      style: line+points
      points:
      - - -0.06
        - 224.4
      - - 2.54
        - 245.6
      - - 5.66
        - 248.3
      - - 12.85
        - 217.8
      - - 35.77
        - 138.0
      - - 60.84
        - 171.6
    - label: F106 · 1.06 um (cal)
      color: '#0891b2'
      style: line+points
      points:
      - - 9.1
        - 302.5
      - - 60.73
        - 161.8
    - label: F087 · 0.87 um (7.2 sigma)
      color: '#059669'
      style: points
      points:
      - - 12.8
        - 123.0
reproduce:
  command: python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py
  files:
  - path: findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py
    label: Offline & live MAST RAM-streaming L2 real-pixel verification script
  - path: findings/code/roman-pfac-sn149014/calibrated_5band_tighten.json
    label: Complete 22-epoch chip-ZP-calibrated 5-band L2 light curve, 17-star controls, PSF check, and template fits
  - path: findings/code/roman-pfac-sn149014/l2_photometry_summary.json
    label: Initial pinned MAST L2 obs_ids, raw aperture fluxes, and commissioning L3 control audit
  data_inputs: 'Public NASA Roman Space Telescope MAST archive (Dec 8, 2026 commissioning release), Proposal ID 1084 (PFAC Deep Field), 48 clean + 9 masked Level-2 `_cal.asdf` exposures across WFI01, WFI13, WFI16, WFI17, and WFI18.'
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope (WFI Commissioning / PID 1084 PFAC)
  measured_by: Joshua Wolk
  found_by: Joshua Wolk (@WoshuaJolk)
data:
  survey: NASA Roman Space Telescope WFI
  release: Dec 8, 2026 Public Commissioning Release (PID 1084 PFAC)
  usage_rules: Public NASA MAST archive data; no proprietary restrictions.
known_check:
  date: '2026-12-10'
  sources:
  - IAU TNS (live 1.5-deg PFAC CSV cone)
  - ATel
  - arXiv
  - Zenodo
  - DataCite
  - GitHub Code Search
  - SIMBAD
  - NED
  - Gaia DR4
  - Pan-STARRS DR2
  - CatWISE2020
  - unWISE
  - MAST (JWST/HST/Euclid/Spitzer/GALEX)
  - SkyBoT
  - Skydex
  result: Zero Roman transients anywhere in the 1.5-deg PFAC field on TNS (all ~12 Roman TNS reports to date are in Early HLTDS and Kepler) and zero matches at RA 262.925096 deg, Dec +73.080868 deg across all catalogs and archives as of 2026-12-10.
reported_to: not yet (Skydex first public report; early-2027 Roman PFAC revisit will finalize SN vs AGN before TNS/ATel escalation)
---

## Evidence
- **48 clean L2 frames + 17 same-frame constant-star controls:** Measuring 17 constant stars/galaxies (`19.8-24.8 AB`, `2.8"-77"` away) on the exact same RAM-streamed L2 exposures uncovered a `0.10-0.16 mag` early-commissioning chip-to-chip zero-point bias (`WFI01` faint by `+0.13 to +0.17 mag`, `WFI17/18` bright by `-0.08 to -0.21 mag`). Applying differential bright-star chip ZP calibration drops control scatter to **`0.012-0.024 mag` RMS** (`F158 = 0.024`, `F129 = 0.016`, `F106 = 0.015`, `F184 = 0.012 mag`) with near-zero 61-day control drift (`-0.012` to `+0.041 mag`), proving `SN_1B_149014`'s fade is **`25-50x` larger than bright-star control RMS** (`+6.0 sigma` in `F129`, `+5.5 sigma` in `F158`, `+3.0 sigma` in `F106`).
- **Image subtraction & blind recovery:** Resampling all 4 key `F158` epochs onto a shared North-up East-left grid (`0.11"/px`) and subtracting `Day +00` minus `Day +61` isolates a positive point-source residual at `(262.925096°, +73.080868°)` while the `2.82"` SW neighbor galaxy cancels cleanly (`drift = -0.019 +/- 0.071 mag`, `-0.3 sigma`). An independent PFAC L2 difference-imaging sweep also blindly detected `SN_1B_149014` at `+7.08 sigma`.
- **Mandatory L2 vetting control (16/17 false-positive rate in commissioning L3 catalogs):** Screening `2,143` L3 coadd catalogs (`4.98M` detections) in PID 1084 yielded 10 bright multi-epoch transient alerts, of which **9/10** were falsified in raw L2 pixels as bad-pixel/edge artifacts; 7/7 bright multi-band L3 transients in COSMOS/HLTDS (`PID 1049/1062/1089`) were likewise falsified as `DO_NOT_USE`/`JUMP_DET` cosmic-ray leakage despite `warning_flags = 0`.

## Measured
Empirical encircled-energy-corrected (`EE(2.5 px) = 0.835, 0.828, 0.821, 0.785, 0.693` in `F087-F184`) and 17-star differential chip-ZP-calibrated L2 photometry (`r = 2.5 px`, agreeing with `r = 3.0 px` to `< 2-3%`):

| Filter | Day (dt) | Dithers / Chip | Calibrated Flux (nJy) | Calibrated Mag (AB) | Notes |
| --- | --- | --- | --- | --- | --- |
| F087 | +12.8d | 3 (WFI17) | 123.0 +/- 19.3 | 26.18 +/- 0.17 | Real 7.2 sigma optical detection |
| F106 | +9.1d* | 3 (WFI18) | 302.5 +/- 41.0 | 25.20 +/- 0.15 | Calibrated masked-PSF wing fit |
| F106 | +60.7d | 2 (WFI01) | 161.8 +/- 25.5 | 25.88 +/- 0.17 | Fade +0.68 +/- 0.23 mag (3.0 sigma) |
| F129 | +2.5d | 3 (WFI13) | 452.7 +/- 20.9 | 24.76 +/- 0.05 | Peak of observed 5-band SED |
| F129 | +5.6d | 3 (WFI13) | 391.8 +/- 20.5 | 24.92 +/- 0.06 | Smooth decline |
| F129 | +35.7d | 3 (WFI17) | 232.1 +/- 18.2 | 25.49 +/- 0.09 | Monotonic after WFI17 ZP calibration |
| F129 | +60.7d | 2 (WFI01) | 209.1 +/- 25.2 | 25.60 +/- 0.13 | Fade +0.84 +/- 0.14 mag (6.0 sigma) |
| F158 | +0.0d | 3 (WFI16) | 395.4 +/- 14.7 | 24.91 +/- 0.04 | 1803 s clean stack |
| F158 | +4.3d | 2 (WFI13) | 424.4 +/- 28.2 | 24.83 +/- 0.07 | Broad F158 maximum |
| F158 | +5.7d | 2 (WFI13) | 401.3 +/- 18.3 | 24.89 +/- 0.05 | 1202 s clean stack |
| F158 | +12.9d | 2 (WFI17) | 362.2 +/- 25.5 | 25.00 +/- 0.08 | Smooth decline after WFI17 ZP fix |
| F158 | +35.9d | 3 (WFI01/17) | 255.8 +/- 21.2 | 25.38 +/- 0.09 | Clean |
| F158 | +37.2d | 2 (WFI18) | 294.1 +/- 26.2 | 25.23 +/- 0.10 | Excludes jump=10 cosmic-ray frame |
| F158 | +60.9d | 3 (WFI18) | 235.5 +/- 20.6 | 25.47 +/- 0.10 | Fade +0.56 +/- 0.10 mag (5.5 sigma) |
| F184 | -0.1d | 3 (WFI16) | 224.4 +/- 22.6 | 25.52 +/- 0.11 | 0.62 mag fainter than F158 |
| F184 | +2.5d | 2 (WFI13) | 245.6 +/- 28.6 | 25.42 +/- 0.13 | Peak F184 |
| F184 | +5.7d | 2 (WFI13) | 248.3 +/- 27.8 | 25.41 +/- 0.12 | Clean |
| F184 | +12.8d | 2 (WFI17) | 217.8 +/- 26.8 | 25.56 +/- 0.13 | Clean |
| F184 | +35.8d | 3 (WFI17) | 138.0 +/- 22.1 | 26.05 +/- 0.17 | Fade +0.53 mag from Day 0 |
| F184 | +60.8d | 3 (WFI18) | 171.6 +/- 23.6 | 25.81 +/- 0.15 | Flattens near ~170 nJy host floor |

- **PSF & underlying compact host:** Native-frame Gaussian FWHM is systematically broader than same-frame PSF stars across all bands (`F158`: `1.93-2.06 px` vs `1.73-1.74 px`, `+2.8-2.9 sigma`; `F129`: `1.86-1.99 px` vs `1.46-1.60 px`, `+3.3-9.2 sigma`), independently pointing to a compact underlying `~25.6-26.0 AB` (`~150-200 nJy`) host galaxy beneath `SN_1B_149014`. Relative astrometry against same-frame controls shows zero significant proper motion (`< 1.5 sigma` over 61 d).

## Inferred
- **5-band physical template fit (`Type Ia SN at z = 1.27 +/- 0.05`):** Fitting the complete 22-epoch calibrated 5-band light curve (`0.03 mag` systematic floor from controls) favors a **Type Ia supernova at `z = 1.27 +/- 0.05`** (`M_B ~ -19.8`, stretch `s ~ 1.2`, `A_V ~ 0.3`, `BIC = 83.6`) over both Core-Collapse SN (`z ~ 2.5`, `dBIC = +22.7`) and variable AGN (`dBIC = +3.59`, `85.7%` BIC-only / `99.4%` with physical DRW variability prior). Normal AGN power-law continua rise into `F184` and cannot match the sharp `0.62 mag` `F158 -> F184` drop + `7.2 sigma` `F087` flux + chromatic fade without hitting unphysical bounds (`alpha_nu = -1.50`, `3x` emission lines at `z = 3.72`) and requiring a `+0.72 mag` drop in 13 rest-frame days (`~14 sigma` above standard QSO DRW scatter).
- **Honest residual & alternative (~10-20%):** Pure-transient models still leave `+2-3 sigma` positive excess at Day +61 (`chi2/dof ~ 3.7-4.0`) because of the compact `~25.8 AB` underlying host galaxy detected independently in native FWHM. Until a post-fade (`> 1 yr`) Roman reference subtracts that host cleanly, an extreme-variability nuclear AGN or TDE (~10-20%) cannot be 100% excluded.

## Confidence
- **Astrophysical reality of the 61-day extragalactic fade:** Very high (~99.9%, computed across 48 clean L2 frames, 5 independent WFI chips, `0.012-0.024 mag` 17-star control RMS, and `+5.5-6.0 sigma` differential fades).
- **Type Ia supernova (`z = 1.27 +/- 0.05`) vs. nuclear AGN/TDE:** High (~80-90% SN vs. ~10-20% nuclear AGN/TDE, pending early-2027 host-baseline epoch).

## Left out
- **One cosmic-ray-contaminated `F158` frame (`r0108412003001001001_0001_wfi18_f158`, Day `+37.21`):** Flagged with `10` `JUMP_DET` pixels inside the aperture (`381.6 nJy` spike) and excluded cleanly.
- **Day +9 (`MJD 61323`, `WFI18`) core bad-pixel patch:** All `F106/F158/F184` exposures on Day +9 fell on a 5-pixel static `DO_NOT_USE` patch `0.4-1.6 px` from the core; fluxes were recovered via calibrated wing PSF fitting (validated on `F158` against Days +6/+13), and template fits were checked both with (`N = 22`) and without (`N = 19`) Day +9.

## Open questions
- **Decisive early-2027 Roman PFAC revisit:** When Roman re-observes PID 1084 in early 2027, settling onto a steady `~25.6-26.0 AB` compact host floor (with clean PSF subtraction leaving zero point-source residual) will confirm the supernova, whereas re-brightening or stochastic flickering will point to a nuclear AGN.

## Reproduce
- **Offline verification (zero network calls, stdlib only):**
  ```bash
  python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py
  ```
- **Live MAST L2 pixel re-measurement (streams 3 pinned `_cal.asdf` frames strictly in RAM):**
  ```bash
  python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py --live
  ```

## Corrections
- `2026-12-09`: Initial Skydex submission with 14 single-exposure L2 measurements and rough `z ~ 1.8-2.1` estimate.
- `2026-12-10`: Upgraded with 48 clean + 9 masked L2 exposures across all 22 filter-days, empirical encircled-energy corrections, 17-star differential chip-ZP calibration (`0.012-0.024 mag` RMS, removing `0.10-0.16 mag` early-commissioning chip ZP offsets), native-frame FWHM detection of a compact `~25.8 AB` underlying host galaxy, and formal 5-band template fit refining the redshift to `z = 1.27 +/- 0.05` (Type Ia SN, ~80-90%).
