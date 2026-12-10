---
id: roman-pfac-sn149014
name: Roman PFAC SN 149014
short_description: Ultra-deep fading infrared supernova candidate caught across 5 Roman Space Telescope detectors
subtitle: 61-day fade (25.0 to 25.9 AB) · 5-band peak at 1.3-1.6 um · PID 1084 PFAC Deep Field
claim: Candidate ultra-deep high-redshift supernova (z ~ 1.8-2.1) in NASA Roman Space Telescope commissioning field PID 1084 (PFAC), verified across 5 independent WFI detectors (DQ = 0) with a 61-day fading light curve and a sharply peaked 1.3-1.6 um SED.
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
    label: "ROMAN F158 · Day +00 (WFI16 · 25.17 AB)"
  - src: findings/assets/roman-pfac-sn149014/day13_wfi17.png
    label: "ROMAN F158 · Day +13 Peak (WFI17 · 25.09 AB)"
  - src: findings/assets/roman-pfac-sn149014/day36_wfi01_17.png
    label: "ROMAN F158 · Day +36 Fading (WFI01+17 · 25.63 AB)"
  - src: findings/assets/roman-pfac-sn149014/day61_wfi18.png
    label: "ROMAN F158 · Day +61 Tail (WFI18 · 25.70 AB)"
  - src: findings/assets/roman-pfac-sn149014/diff_day00_minus_61.png
    label: "DIFFERENCE · Day +00 minus Day +61 (red = fading transient)"
  cutout_label: ROMAN WFI F158 (1.58 um · N up, E left)
  fov_arcsec: 8.5
  survey: ps1
  blink_surveys:
  - ps1
  - dss2
  - unwise
  scale_label: 2.0" (~17 kpc at z=2)
summary_rows:
- label: fade
  value: +0.53 to +0.95 mag
  dim: 61 d baseline (F158 25.09->25.70 · F129 24.98->25.93 AB)
- label: sed peak
  value: 1.29-1.58 um hump
  dim: F087 26.19 (+1.1m) · F158 25.06 · F184 26.23 (+1.2m)
- label: pixels
  value: 5 WFI chips · DQ = 0
  dim: WFI01, WFI13, WFI16, WFI17, WFI18 · <26 mas RMS
- label: host
  value: 1.43" offset
  dim: faint 26.96 AB galaxy · 0 prior HST/JWST/ground hits
- label: test
  value: early-2027 revisit
  dim: gone (>27.5 AB) locks SN · persistent (~25.7 AB) favors AGN
- label: coords
  value: RA 262.9251° · Dec +73.0809°
  dim: Draco · PID 1084 PFAC Deep Field
viewer_data:
  export_pill: 61-day 5-band Roman L2 real-pixel fade · 5 WFI detectors
  plot:
    mode: timeseries
    x_label: Days Since First Roman Epoch (MJD 61314.42)
    y_label: Aperture Flux (nJy, r = 3 px)
    x_min: -3
    x_max: 65
    y_min: 0
    y_max: 430
    legend_pos: top-right
    annotations:
    - x: 2.5
      y: 371.25
      text: 'Peak · 24.98 AB'
      align: left
      color: '#2563eb'
    - x: 12.81
      y: 121.52
      text: 'F087 optical cliff · 26.19 AB'
      align: center
      color: '#059669'
    - x: 60.74
      y: 154.51
      text: '-58% by Day +61'
      align: right
      color: '#2563eb'
    series:
    - label: F158 · 1.58 um (2x L2)
      color: '#d97706'
      style: line+points
      points:
      - - 0.0
        - 310.5
      - - 13.0
        - 334.2
      - - 36.0
        - 203.2
      - - 61.0
        - 190.5
    - label: F129 · 1.29 um (L2)
      color: '#2563eb'
      style: line+points
      points:
      - - 2.5
        - 371.25
      - - 35.73
        - 326.52
      - - 60.74
        - 154.51
    - label: F184 · 1.84 um (L2)
      color: '#9333ea'
      style: line+points
      points:
      - - 0.0
        - 117.41
      - - 60.84
        - 86.1
    - label: F087 · 0.87 um (peak)
      color: '#059669'
      style: points
      points:
      - - 12.81
        - 121.52
reproduce:
  command: python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py
  files:
  - path: findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py
    label: Offline & live MAST RAM-streaming L2 real-pixel verification script
  - path: findings/code/roman-pfac-sn149014/l2_photometry_summary.json
    label: Pinned MAST L2 obs_ids, aperture fluxes, AB magnitudes, DQ flags, and control counts
  data_inputs: 'Public NASA Roman Space Telescope MAST archive (Dec 8, 2026 commissioning release), Proposal ID 1084 (PFAC Deep Field), Level-2 calibrated `_cal.asdf` exposures and Level-3 coadd catalogs.'
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope (WFI Commissioning / PID 1084 PFAC)
  measured_by: Joshua Wolk
  found_by: Joshua Wolk (@WoshuaJolk)
data:
  survey: NASA Roman Space Telescope WFI
  release: Dec 8, 2026 Public Commissioning Release (PID 1084 PFAC)
  usage_rules: Public NASA MAST archive data; no proprietary restrictions.
known_check:
  date: '2026-12-09'
  sources:
  - TNS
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
  result: Zero matches at RA 262.925096 deg, Dec +73.080868 deg across all transient brokers, literature archives, catalogs, and pre-2026 space-telescope archives as of 2026-12-09.
reported_to: not yet (Skydex first public report; early-2027 Roman PFAC revisit will finalize SN vs AGN before TNS/ATel escalation)
---

## Evidence
- **Multi-detector real-pixel confirmation (`DQ = 0`):** Streamed directly from calibrated NASA Roman Level-2 (`_cal.asdf`) exposures in RAM across **5 independent WFI detectors** (`WFI01`, `WFI13`, `WFI16`, `WFI17`, `WFI18`) spanning 61 days (`MJD 61314.36` to `61375.31`). All included detections have `0` `DO_NOT_USE` pixels inside the `r = 3 px` (`0.33"`) aperture.
- **Image subtraction & static neighbor control:** Resampling all 4 key `F158` 2-dither epochs onto a shared North-up East-left grid (`0.11"/px`) and subtracting `Day +00` minus `Day +61` leaves a clean positive point-source transient residual at `(262.925096°, +73.080868°)` while the bright neighboring background galaxy ~2" southwest cancels out cleanly to background noise.
- **Mandatory L2 vetting control (16/17 false-positive rate in commissioning L3 catalogs):** Screening `2,143` L3 coadd catalogs (`4.98M` detections) in PID 1084 yielded 10 bright multi-epoch transient alerts, of which **9/10** were falsified in raw L2 pixels as bad-pixel/edge artifacts; a parallel check of 7 bright multi-band L3 transients in COSMOS/HLTDS (`PID 1049/1062/1089`) falsified **7/7** as `DO_NOT_USE`/`JUMP_DET` cosmic-ray leakage despite `warning_flags = 0`. `SN_1B_149014` was the sole verified real astrophysical fading transient across both fields.
- **Astrometric stability:** Sub-pixel centroids across 6 clean high-SNR L2 epochs (`WFI01/13/16/17/18`) have scatter `(19.1, 15.9) mas` over 61 days, ruling out a foreground Solar System mover or high-proper-motion Galactic star.

## Measured
All fluxes measured on calibrated Roman L2 (`_cal.asdf`) images in `r = 3.0 px` (`0.33"`) circular apertures with local `7-14 px` median annulus sky subtraction (`AB ZP = 31.4` for nJy):
- **2-dither `F158` (`1.58 um`) L2 coadds (4 epochs across 61 d):**
  - Day `+00` (`MJD 61314`, `WFI16`, 2x L2): `310.5 +/- 20.0 nJy` (`25.17 +/- 0.07 AB`)
  - Day `+13` (`MJD 61327`, `WFI17`, 2x L2): `334.2 +/- 24.6 nJy` (`25.09 +/- 0.08 AB`, peak)
  - Day `+36` (`MJD 61350`, `WFI01+WFI17`, 2x L2): `203.2 +/- 24.3 nJy` (`25.63 +/- 0.13 AB`)
  - Day `+61` (`MJD 61375`, `WFI18`, 2x L2): `190.5 +/- 22.8 nJy` (`25.70 +/- 0.13 AB`; fade `dmag = +0.61 +/- 0.15`, `4.3 sigma` from Day +13 peak)
- **Single-exposure 5-band L2 photometry (`DQ = 0`):**
  - `F087` (`0.87 um`, Day `+12.81`, `WFI17`, `294.1 s`): `121.5 +/- 36.1 nJy` (`26.19 +/- 0.32 AB`, `SNR = 3.4`)
  - `F106` (`1.06 um`, Day `+60.73`, `WFI01`, `294.1 s`): `159.3 +/- 34.1 nJy` (`25.89 +/- 0.23 AB`, `SNR = 4.7`)
  - `F129` (`1.29 um`, Day `+2.50` -> `+35.73` -> `+60.74`, `WFI13 -> WFI17 -> WFI01`): `371.3 +/- 31.8` (`24.98 AB`) -> `326.5 +/- 37.1` (`25.12 AB`) -> `154.5 +/- 31.3 nJy` (`25.93 +/- 0.22 AB`; fade `dmag = +0.95 +/- 0.24`, `4.9 sigma`, `-58%` flux)
  - `F158` (`1.58 um`, 6 clean single exposures across Days `+0.03` to `+60.88`, `WFI16/13/17/01/18`): `313.2` (`25.16`) -> `262.4` (`25.35`) -> `329.0` (`25.11`) -> `344.4` (`25.06`) -> `170.7` (`25.82`) -> `222.2 nJy` (`25.53 AB`); `FWHM = 2.52-3.08 px`
  - `F184` (`1.84 um`, Day `-0.06` -> `+60.84`, `WFI16 -> WFI18`): `117.4 +/- 31.0` (`26.23 +/- 0.29 AB`) -> `86.1 +/- 38.3 nJy` (`26.56 +/- 0.48 AB`)
- **Environment:** Isolated point source (`1.54"` median nearest-neighbor distance), offset `1.43"` from a faint `26.96 AB` extended galaxy in the PFAC deep stack. Zero detections in Pan-STARRS DR2, Gaia DR4, CatWISE2020, unWISE, AllWISE, or prior MAST JWST/HST/Euclid/Spitzer archives.

## Inferred
- **High-redshift supernova interpretation (~75-85% probability):** Near maximum light (Days `+2` to `+13`), the 5-band SED exhibits a sharp spectral hump peaking at `1.29-1.58 um` (`24.98-25.06 AB`) with `>1.1 mag` drops on both the blue side (`F087 - F158 = +1.13 +/- 0.35 mag`) and the red side (`F184 - F158 = +1.17 +/- 0.31 mag`). This narrow rest-optical peak plus UV line-blanketing cliff and 61-day cosmologically time-dilated fade (`~20-25` rest-frame days) matches a **Type Ia supernova around `z ~ 1.8-2.1`** (exploding ~9.5-10.5 Gyr ago), with a core-collapse supernova at `z ~ 1.2-2.0` also plausible.
- **Alternative interpretation (~15-20% probability):** A faint high-redshift variable AGN or obscured quasar (e.g. with strong rest-optical emission lines or dust reddening shaping the `1.3-1.6 um` bump) cannot be definitively excluded without a pre-October 2026 empty-sky reference image or spectroscopy.

## Confidence
- **Astrophysical reality of the 61-day extragalactic fading source:** Very high (~99.9%, computed across 5 independent WFI detectors, `DQ = 0`, 3+ bands, `4.3-4.9 sigma` L2 fades, and clean difference-image residual).
- **Supernova classification vs. variable AGN:** Moderate-to-high (~75-85% judgment call based on the narrow peaked 5-band SED and cooling fade; awaiting early-2027 baseline revisit).

## Left out
- **One cosmic-ray-contaminated `F158` frame (`r0108412003001001001_0001_wfi18_f158`, Day `+37.21`):** Flagged with `10` `JUMP_DET` pixels inside the `r = 3 px` aperture (`24.95 AB` spurious spike) and excluded from the clean light curve while preserved transparently in `l2_photometry_summary.json`.
- **No aperture correction applied to raw `r = 3 px` fluxes:** A ~0.15-0.18 mag enclosed-energy correction shifts all bands nearly uniformly and does not affect fade amplitudes or colors.

## Open questions
- **Decisive early-2027 Roman PFAC revisit:** When Roman re-observes the PID 1084 PFAC calibration field in early 2027 (routine science operations start January 1, 2027), complete disappearance (`>27.5 AB`) will definitively confirm a supernova, whereas persistent or re-brightening `~25.5-26.0 AB` emission will identify a faint high-z AGN.
- **Host redshift & classification:** Deep NIR spectroscopy (JWST/NIRSpec) or deep multi-band host photometry after the transient fades will pin down the host galaxy redshift and confirm whether the `1.43"` offset galaxy or a fainter co-spatial compact host is the true host.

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
- `2026-12-09`: Initial Skydex submission incorporating 5-band L2 real-pixel photometry (`F087`, `F106`, `F129`, `F158`, `F184`) and transparent exclusion of the Day +37.21 `JUMP_DET` cosmic-ray frame.
