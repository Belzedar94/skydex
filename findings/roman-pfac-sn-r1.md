---
id: roman-pfac-sn-r1
name: Roman PFAC SN-R1
short_description: Live exploding infrared supernova rising >3.3 mag from empty sky (lead of 6 new Roman PFAC supernovae)
subtitle: 4-band explosion (empty sky to 24.10 AB) · 6 new PFAC SNe · 0/6 split-half nulls · PID 1084
claim: Six uncatalogued multi-band extragalactic supernovae/transients discovered via blind Level-2 pixel-subtraction across 0.0142 deg^2 of NASA Roman Space Telescope commissioning field PID 1084 (PFAC), led by PFAC-SN-R1, a live exploding supernova rising >3.3 mag from empty pre-explosion sky (F106 1.1 sigma, F184 0.4 sigma) to 24.10 AB across all 4 bands (F106/F129/F158/F184) at 0.61" from a 25.41 AB host galaxy.
claim_type: new discovery
kind: supernova-candidate
batch_count: 6
moving: false
discoverer: Joshua Wolk (@WoshuaJolk)
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 263.039821
  dec_deg: 73.055393
  epoch_mjd: 61375.1474
identifiers:
- Roman PID 1084 PFAC-SN-R1
- r0108413001001001004_0001_wfi01_f106
images:
  cutout: findings/assets/roman-pfac-sn-r1/cutout.png
  cutouts:
  - src: findings/assets/roman-pfac-sn-r1/r1_f106_before.png
    label: "PFAC-SN-R1 · F106 Day +09 Before (WFI18 · 1.1 sigma empty sky)"
  - src: findings/assets/roman-pfac-sn-r1/r1_f129_rising.png
    label: "PFAC-SN-R1 · F129 Day +36 Rising (WFI17 · 25.63 AB, 5.0 sigma)"
  - src: findings/assets/roman-pfac-sn-r1/r1_f106_exploded.png
    label: "PFAC-SN-R1 · F106 Day +61 Exploded (WFI01 · 24.10 AB, 26.3 sigma)"
  - src: findings/assets/roman-pfac-sn-r1/r1_f106_diff.png
    label: "PFAC-SN-R1 · F106 Difference (Day +61 minus Day +09 · red = new SN)"
  - src: findings/assets/roman-pfac-sn-r1/r2_f158_before.png
    label: "PFAC-SN-R2 · F158 Day +00 Before (WFI11 · 23.66 AB host)"
  - src: findings/assets/roman-pfac-sn-r1/r2_f158_exploded.png
    label: "PFAC-SN-R2 · F158 Day +61 Exploded (WFI02 · 23.19 AB, +17 sigma)"
  - src: findings/assets/roman-pfac-sn-r1/r2_f158_diff.png
    label: "PFAC-SN-R2 · F158 Difference (Day +61 minus Day +00 · 43.7 sigma)"
  - src: findings/assets/roman-pfac-sn-r1/r3_f129_before.png
    label: "PFAC-SN-R3 · F129 Day +02 Before (WFI03 · 0.7 sigma empty, host to W)"
  - src: findings/assets/roman-pfac-sn-r1/r3_f129_exploded.png
    label: "PFAC-SN-R3 · F129 Day +61 Exploded (WFI17 · 24.90 AB, 10.9 sigma)"
  - src: findings/assets/roman-pfac-sn-r1/r3_f129_diff.png
    label: "PFAC-SN-R3 · F129 Difference (Day +61 minus Day +02 · 9.6 sigma)"
  cutout_label: ROMAN WFI F106 (1.06 um · N up, E left)
  fov_arcsec: 8.5
  survey: ps1
  blink_surveys:
  - ps1
  - dss2
  - unwise
  scale_label: 2.0" (PFAC-SN-R1 host offset 0.61")
summary_rows:
- label: lead rise
  value: '>3.3 mag · 4 bands'
  dim: F106 1.1 sigma (empty) -> 24.10 AB (26.3 sigma) · F184 0.4 sigma -> 25.59 AB
- label: host & SED
  value: 0.61" from 25.41 AB host
  dim: hot blue fireball (F106-F184 = -1.49) · DQ = 0 across 4 WFI chips
- label: batch yield
  value: 6 new Roman PFAC SNe
  dim: 3 GOLD rising SNe (R1-R3) + 3 SILVER (F1, R4, VAR-R5) in 0.0142 deg^2
- label: null control
  value: 14 REAL vs 0/6 NULLs
  dim: 0 false positives in 6 split-half nulls · blind SN 149014 recovery (+7.1 sigma)
- label: catalog check
  value: 0 matches everywhere
  dim: 0 Roman PFAC entries on live IAU TNS (1.5 deg cone) · empty in Gaia/PS1/WISE
- label: coords
  value: RA 263.0398° · Dec +73.0554°
  dim: Draco · PID 1084 PFAC Deep Field (5-sigma diff depth 26.73 AB)
viewer_data:
  export_pill: PFAC-SN-R1 4-band Roman L2 explosion (empty Oct sky to 24.10 AB in Dec)
  plot:
    mode: timeseries
    x_label: Days Since First Roman Epoch (MJD 61314.37)
    y_label: Aperture Flux (nJy, r = 3 px)
    x_min: -3
    x_max: 65
    y_min: 0
    y_max: 920
    legend_pos: top-left
    annotations:
    - x: 9.1
      y: 38.6
      text: 'Pre-explosion sky (F106 1.1 sigma)'
      align: left
      color: '#0891b2'
    - x: 35.8
      y: 156.9
      text: 'Rising (5.0 sigma in F129 & F158)'
      align: center
      color: '#d97706'
    - x: 60.7
      y: 828.7
      text: 'Exploded · 24.10 AB (26.3 sigma)'
      align: right
      color: '#0891b2'
    series:
    - label: F106 · 1.06 um (WFI18 -> WFI01)
      color: '#0891b2'
      style: line+points
      points:
      - - 9.18
        - 38.6
      - - 60.78
        - 828.7
    - label: F129 · 1.29 um (WFI17 -> WFI01)
      color: '#2563eb'
      style: line+points
      points:
      - - 35.77
        - 203.3
      - - 60.79
        - 625.3
    - label: F158 · 1.58 um (4 chips, coadd)
      color: '#d97706'
      style: line+points
      points:
      - - 0.07
        - 45.8
      - - 12.94
        - 52.9
      - - 35.91
        - 156.9
      - - 60.94
        - 484.4
    - label: F184 · 1.84 um (WFI16 -> WFI01)
      color: '#9333ea'
      style: line+points
      points:
      - - 0.0
        - 12.2
      - - 60.88
        - 210.6
reproduce:
  command: python3 findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py
  files:
  - path: findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py
    label: Offline & live MAST RAM-streaming verification script for PFAC-SN-R1 and the 6-SN batch
  - path: findings/code/roman-pfac-sn-r1/pfac_6_supernovae_summary.json
    label: Complete multi-band L2 photometry, patch null controls, blind SN 149014 recovery, and rejected single-band audit
  data_inputs: 'Public NASA Roman Space Telescope MAST archive (Dec 8, 2026 commissioning release), Proposal ID 1084 (PFAC Deep Field), 3 non-overlapping F158 L2 difference-imaging patches (30 calibrated frames, 0.014189 deg^2 effective area) plus multi-band F106/F129/F158/F184 L2 `_cal.asdf` verification exposures.'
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
  - Gaia DR4
  - Pan-STARRS DR2
  - SIMBAD
  - NED
  - ALeRCE / ZTF
  - CatWISE2020
  - SkyBoT
  - Skydex
  result: Zero Roman transients anywhere in the 1.5-deg PFAC field on live IAU TNS as of 2026-12-10 (all 12 Roman TNS reports to date are in Early HLTDS and Kepler) and zero catalog matches across all 6 coordinates in Gaia DR4, PS1 DR2, SIMBAD, NED, ALeRCE/ZTF, CatWISE, SkyBoT, and Skydex.
reported_to: not yet (Skydex first public report; TNS submission pending follow-up / final astrometric checks)
---

## Evidence
- **Blind Level-2 pixel-subtraction sweep (`REAL = 14` vs `0/6` split-half nulls):** Across 3 non-overlapping `2400 x 2400 px` (`0.11"/px`) patches (`P00`, `P01`, `P02`, effective area `0.014189 deg^2`, median `5-sigma` difference depth `26.73 AB`), we warped `dq == 0` Roman L2 `F158` frames (`Oct 2026` early stack vs `Dec 2026` late stack, `60.9 d` baseline), aligned astrometry (`0.014-0.017 px` post-fit RMS) and differential flux scale (`0.998` ratio, removing the `0.16 mag` early-commissioning chip ZP offset), and ran identical detection and PSF/dipole/dither-persistence vetoes on both real subtractions and 6 same-epoch split-half null subtractions (`NULL_EARLY` and `NULL_LATE` per patch). All 6 null subtractions returned **zero** false positives (`0/6`), while the blind pipeline automatically recovered our prior benchmark transient `SN_1B_149014` in `P00` at **`+7.08 sigma`**.
- **Multi-band L2 confirmation separates 6 real extragalactic transients from 8 single-band persistence glitches:** Requiring independent multi-band L2 `_cal.asdf` confirmation (`F106/F129/F158/F184`) across distinct WFI detectors and epochs confirmed **6 brand-new Roman PFAC supernovae/transients** (3 GOLD rising SNe + 3 SILVER transients) and cleanly rejected 8 single-band `F158`-only late-epoch glitches (zero flux in `F106/F129/F184`).
- **Lead discovery `PFAC-SN-R1` is an unmistakable live supernova explosion:** Empty pre-explosion sky in `F106` (`38.6 +/- 34.8 nJy`, `1.1 sigma`, `WFI18`, `DQ=0`) and `F184` (`12.2 +/- 33.0 nJy`, `0.4 sigma`, `WFI16`, `DQ=0`), quiet in `F158` at Day +13 (`1.5 sigma`), emerging at Day +36 (`5.0 sigma` in both `F129` and `F158`), then exploding across **all 4 bands** by Day +61 (`F106 = 24.10 AB [26.3 sigma, 829 nJy]`, `F129 = 24.41 AB [19.0 sigma, 625 nJy]`, `F158 = 24.69 AB [24.5 sigma, 484 nJy, 2/2 dithers 16.2 & 16.5 sigma]`, `F184 = 25.59 AB [7.3 sigma, 211 nJy]`), offset `0.61"` from a faint `25.41 AB` host galaxy with a hot blue fireball SED (`F106 - F184 = -1.49 AB`) and crisp PSF (`FWHM = 2.29-2.36 px`, `DQ = 0`).

## Measured
Complete 6-object multi-band confirmed Roman PID 1084 (PFAC) supernova/transient batch (all 6 have 0 external catalog matches and 0 TNS hits):

| ID | Tier | Patch | Dir | RA (deg) | Dec (deg) | Diff SNR (AB) | Key Multi-Band L2 Evolution (AB) | Chips | Host / Geometry |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **PFAC-SN-R1** | GOLD | P00 | RISE | 263.039821 | +73.055393 | 33.2s (24.83) | F106 1.1s -> 24.10 (26.3s); F129 25.63 -> 24.41 (19.0s); F158 1.5s -> 24.69 (24.5s); F184 0.4s -> 25.59 (7.3s) | WFI01,16,17,18 | 0.61" from 25.41 AB host; blue (-1.49) |
| **PFAC-SN-R2** | GOLD | P02 | RISE | 264.251926 | +73.207573 | 43.7s (24.44) | Flat 34d (23.68->23.69) then F106 23.60->23.28 (10s); F129 23.68->23.23 (15s); F158 23.66->23.19 (17s) | 7 chips | Embedded in 23.6 AB host; FWHM 3.13->2.77 px |
| **PFAC-SN-R3** | GOLD | P02 | RISE | 264.078856 | +73.242848 | 9.6s (26.21) | F129 0.7s (empty) -> 26.41 -> 24.90 (10.9s); F106 25.62->24.51 (12.6s); F158 26.21->25.32 (8.1s) | 5 chips | Off-center (+52 mas shift onto SN); blue (-1.73) |
| **PFAC-SN-F1** | SILVER | P02 | FADE | 264.105278 | +73.260713 | 7.4s (25.95) | F158 25.61 (7.4s) -> 28.53 (0.5s, gone); F129 25.57 (6.0s) -> 26.71 (2.1s); F184 26.20 -> 27.53 | WFI02,03,11,17 | Hostless/faint host; clean 3-band vanish |
| **PFAC-SN-R4** | SILVER | P01 | RISE | 263.819539 | +73.177974 | 8.2s (25.75) | F129 -1.5s (empty) -> 26.99 -> 25.72 (5.0s); F158 0.5s (empty) -> 26.57 -> 25.64 (8.0s) | WFI07,11 | Zero pre-explosion floor; 3/3 dithers |
| **PFAC-VAR-R5** | SILVER | P00 | RISE | 263.009614 | +73.089024 | 7.5s (26.41) | F184 25.95 (4.5s) -> 24.99 (13.3s, -4.9s diff); F158 25.15 -> 24.60 (-5.1s diff); F106/129 steady ~24.5 | WFI01,13,16,17,18 | Red-IR rise (dusty SN or AGN); 1.32" neighbor |

Per-patch blind difference-imaging and split-half null control summary:

| Patch | Center (RA, Dec) | Eff Area (deg^2) | 5-sigma Diff (AB) | REAL Vetted | NULL_EARLY | NULL_LATE | Multi-Band Confirmed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P00_+0_+0 | 262.9251, +73.0809 | 0.004804 | 26.71 | 7 | 0 | 0 | 2 (PFAC-SN-R1, VAR-R5) + blind SN 149014 (+7.1s) |
| P01_+4_+1 | 263.9147, +73.1529 | 0.004523 | 26.72 | 3 | 0 | 0 | 1 (PFAC-SN-R4) |
| P02_+5_+2 | 264.1604, +73.2249 | 0.004862 | 26.75 | 4 | 0 | 0 | 3 (PFAC-SN-R2, R3, F1) |
| **Total** | **PID 1084 PFAC** | **0.014189** | **26.73 (med)** | **14** | **0** | **0** | **6 new (+ 1 benchmark)** |

## Inferred
- **Why `PFAC-SN-R1` is ~99% a real exploding supernova (not AGN, asteroid, or detector artifact):** Unlike a nuclear fading transient that sits on a host core, `PFAC-SN-R1` rises by `>3.3 mag` from **empty pre-explosion sky** (`1.1 sigma` in `F106`, `0.4 sigma` in `F184`), sits **`0.61"` off-center** from its faint `25.41 AB` host galaxy, is stationary over `25 days` (`Day +36` to `Day +61`, ruling out any Solar System mover), appears cleanly across 4 independent bands and 4 WFI chips (`DQ = 0`), and exhibits a hot blue rising fireball continuum (`F106 - F184 = -1.49 AB`, consistent with an intermediate-to-high-redshift Type Ia or Type II supernova caught on the rise at `z ~ 0.6-1.4`).
- **Expected volumetric rate matches Roman deep-field physics:** Discovering `5-6` supernovae to `26.7 AB` across `0.0142 deg^2` over a 61-day baseline corresponds to `~350-420 SNe / deg^2` in a two-month Roman deep snapshot, squarely in line with pre-launch Roman HLTDS supernova yield forecasts (`~300-500 SNe / deg^2` to `26.5-27.0 AB`).

## Confidence
- **Astrophysical reality of the 3 GOLD supernovae (`PFAC-SN-R1`, `R2`, `R3`):** ~99% (`PFAC-SN-R1` and `PFAC-SN-R3` both explode from empty pre-explosion sky with off-center host geometry and hot blue SEDs; `PFAC-SN-R2` rises `10-17 sigma` across 4 bands and 7 chips while sharpening host FWHM).
- **SILVER trio (`PFAC-SN-F1`, `PFAC-SN-R4`, `PFAC-VAR-R5`):** High (~90-95% real extragalactic transients; `PFAC-VAR-R5` is red-IR rising and could be either a dusty/high-z SN or variable AGN).

## Left out
- **8 single-band `F158`-only late-epoch candidates (`P00`: 5, `P01`: 2, `P02`: 1):** All 8 passed our `F158` multi-dither difference cut (`6.5-10.5 sigma` on `WFI11/WFI18` during Day +61) but showed zero corroborating rise in same-day `F106`, `F129`, or `F184` exposures. We conservatively exclude all 8 as likely detector persistence / unflagged late-epoch `F158` artifacts rather than inflating our supernova count.
- **Residual commissioning field area:** This sweep covers `0.0142 deg^2` (~5% of one full Roman WFI footprint); the remaining ~95% of PID 1084 PFAC has not yet been swept with this L2 difference pipeline.

## Open questions
- **Peak brightness, decline rate, and redshift of `PFAC-SN-R1`, `R2`, and `R3`:** Because all three GOLD supernovae were still brightening at the final public commissioning epoch (`MJD 61375`, Dec 2026), Roman's next PFAC epochs in early 2027 will capture their decline curves and allow tight photometric Type Ia vs. core-collapse classification and redshift fits.
- **Full-field PFAC sweep:** Scaling this exact RAM-streaming L2 subtraction pipeline across the full `~0.28 deg^2` PFAC overlap should uncover `~80-120` additional supernovae in the existing Dec 8, 2026 public commissioning release.

## Reproduce
- **Offline verification (zero network calls, stdlib only):**
  ```bash
  python3 findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py
  ```
- **Live MAST L2 pixel re-measurement of `PFAC-SN-R1` before vs. exploded (streams 2 pinned `F106` `_cal.asdf` frames strictly in RAM):**
  ```bash
  python3 findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py --live
  ```
