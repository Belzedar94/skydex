---
id: tic-146909530-spherex-reversals
short_description: Nearby star dimming 45% in optical light while brightening 23% in infrared heat in the same NASA
  SPHEREx frames.
claim: Simultaneous opposite-sign optical fading (-45% at 0.80 um) and infrared brightening (+23% at 2.61 um) reversals
  in nearby dipper TIC 146909530 (82.3 pc) measured with NASA SPHEREx
kind: dipper-blackout
moving: false
discoverer: David Jiménez Alba (@Belzedar94)
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 104.00293
  dec_deg: -16.51577
  epoch_mjd: 60955.0
identifiers:
- TIC 146909530
- Gaia DR4 2947636987257718400
- Gaia DR3 2947636987257718400
- 2MASS J06560068-1630564
- ATO J104.0029-16.5157
images:
  cutouts:
  - src: findings/assets/tic-146909530-spherex-reversals/cutout.webp
    label: 'Pan-STARRS1 COLOR: TIC 146909530 (center orange) + control star (upper right)'
  - src: findings/assets/tic-146909530-spherex-reversals/allwise_ir.webp
    label: 'AllWISE INFRARED COLOR: Bright warm mid-IR counterpart'
  fov_arcsec: 60.0
  scale_label: 15" (~1,235 AU)
summary_rows:
- label: pair a (oct 2025)
  value: -45% (0.80μm) / +23% (2.61μm)
  dim: Simultaneous (<0.002 s) · control flat (0.98 / 1.03)
- label: pair b (oct-nov)
  value: +45% (1.81μm) / -25% (4.57μm)
  dim: Full sign reversal · control flat (0.95 / 1.06)
- label: pair c (extreme)
  value: 15x drop (-2.95m @ 1.17μm)
  dim: Long channel drops 0.49x · TESS S108/109 confirms swings
- label: robustness
  value: 5/5 extractions · <0.05 px
  dim: PSF, fixed, alt-PSF, aperture & control ratio all agree
- label: host
  value: 82.3 pc (268 ly) · G=16.54
  dim: RUWE 1.028 · 4.23m Gaia range · rules out simple screen
viewer_data:
  export_pill: Simultaneous optical-down / IR-up reversals in SPHEREx DR1
  plot:
    mode: scatter
    x_label: Short-Channel Brightness Change Δmag (+ = brighter)
    y_label: Long-Channel Brightness Change Δmag (+ = brighter)
    x_min: -3.2
    x_max: 2.2
    y_min: -1.3
    y_max: 1.3
    y_ref: 0.0
    legend_pos: bottom-left
    annotations:
    - x: -0.65
      y: 0.34
      text: 'Pair A: -45% opt / +23% IR'
      align: right
    - x: 0.41
      y: -0.44
      text: 'Pair B: +45% short / -25% long'
      align: left
    series:
    - label: Same-sign SPHEREx pairs (normal extinction)
      color: '#38bdf8'
      style: points
      points:
      - - -2.949
        - -0.783
      - - -1.149
        - -0.141
      - - -1.613
        - -0.722
      - - -0.003
        - -0.263
      - - 1.075
        - 0.063
      - - 1.032
        - 0.114
      - - -1.098
        - -0.596
      - - -0.435
        - -0.276
      - - -0.912
        - -0.576
      - - -0.442
        - -0.532
      - - -0.519
        - -0.278
      - - -0.979
        - -0.594
      - - -1.134
        - -0.746
      - - -1.064
        - -0.714
      - - -1.1
        - -0.698
      - - -2.431
        - -1.144
      - - 1.258
        - 0.286
      - - 0.646
        - 0.055
      - - 2.439
        - 1.102
      - - -1.632
        - -0.51
      - - -1.484
        - -0.606
      - - 1.147
        - 0.287
      - - -1.935
        - -0.523
      - - 1.294
        - 0.37
      - - 1.365
        - 0.548
      - - 2.243
        - 0.868
      - - 1.286
        - 0.351
      - - 0.632
        - 0.219
      - - 2.23
        - 0.497
      - - -0.577
        - -0.352
      - - 2.241
        - 0.167
      - - 1.746
        - 0.419
      - - 2.353
        - 0.019
      - - 1.636
        - 0.048
      - - 1.099
        - 0.044
      - - -1.971
        - -0.78
      - - -0.662
        - -0.548
      - - -0.095
        - -0.449
      - - -1.141
        - -0.534
      - - -1.415
        - -0.478
      - - -0.445
        - -0.583
    - label: Opposite-sign SPHEREx pairs (forbidden for dust screen)
      color: '#f59e0b'
      style: points
      points:
      - - -0.648
        - 0.226
      - - 0.406
        - -0.31
      - - -0.039
        - 0.419
      - - -0.112
        - 0.039
      - - 0.715
        - -0.109
      - - 1.032
        - -0.053
      - - 1.189
        - -0.418
      - - 0.055
        - -0.679
      - - 0.792
        - -0.448
      - - 0.712
        - -0.158
      - - 0.141
        - -0.061
    - label: Closest λ matches (Pairs A & B)
      color: '#10b981'
      style: points
      points:
      - - -0.648
        - 0.226
      - - 0.406
        - -0.31
reproduce:
  command: python3 findings/code/tic-146909530-spherex-reversals/reproduce_all_numbers.py
  files:
  - path: findings/code/tic-146909530-spherex-reversals/reproduce_all_numbers.py
    label: 100% offline verification script
  - path: findings/code/tic-146909530-spherex-reversals/repeats.csv
    label: All 119 SPHEREx wavelength-matched repeat pairs (52 disjoint)
  - path: findings/code/tic-146909530-spherex-reversals/checks.csv
    label: 5-method extraction & centroid shift checks
  - path: findings/code/tic-146909530-spherex-reversals/october.csv
    label: TESS S108/109 simultaneous Oct 2026 verification
  - path: findings/code/tic-146909530-spherex-reversals/adversarial_referee_results.json
    label: Adversarial vetting summary JSON
  repo: https://github.com/Belzedar94/tic-146909530-spherex-reversals/tree/v1.0.0
  data_inputs: 'Public archives: NASA SPHEREx DR1 & QR3 (369 Level-2 spectral frames), ESA Gaia DR4, NASA TESS S108/109,
    2MASS.'
credit:
  observed_by: NASA SPHEREx, ESA Gaia, NASA TESS, Pan-STARRS1, AllWISE
  measured_by: 'David Jiménez Alba (with AI assistance: Claude & Google Antigravity, independently verified offline)'
  found_by: David Jiménez Alba (@Belzedar94)
data:
  survey: NASA SPHEREx DR1/QR3 + Gaia DR4 + TESS
  release: SPHEREx DR1/QR3 / Gaia DR4 / TESS
  usage_rules: Public archive data; bundle MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - SIMBAD
  - OpenAlex
  - Zenodo
  - Skydex
  - Marton+ 2016
  - Heinze+ 2018
  - Petrosky+ 2021
  - Audard+ 2026
  result: Cataloged as an optical variable/YSO candidate (ATO J104.0029-16.5157) and Gaia DR4 optical aperiodic
    dipper (Audard+ 2026), with 0 OpenAlex/Zenodo/Skydex publications analyzing simultaneous optical/IR SPHEREx
    sign reversals as of 2026-12-10.
reported_to: 6-page manuscript prepared; GitHub v1.0.0 release published (2026-12-10)
---

## Evidence
Because **NASA SPHEREx** simultaneously exposes complementary short- and long-wavelength detectors within `0.002 s`, repeat visits at matched wavelengths test directly whether optical dimming and infrared emission move together or in opposite directions. Across 369 Level-2 SPHEREx DR1/QR3 frames of the nearby (`82.3 pc`) dipper **TIC 146909530**:
- **Pair A (`2025 Oct 1 -> Oct 12`, `Δλ/λ = 1.9e-5`):** `0.7965 µm` flux dropped **`-45%` (`0.550×`)** while simultaneous `2.6072 µm` flux **brightened `+23%` (`1.231×`)**. Same-image control star `2MASS J06555951-1630363` (`26.6"` away) stayed flat (`0.979×`, `1.028×`).
- **Pair B (`2025 Oct 9 -> Nov 12`, `Δλ/λ = 6.2e-5`):** Full reversal — `1.8148 µm` brightened **`+45%` (`1.453×`)** while simultaneous `4.5682 µm` faded **`-25%` (`0.752×`)** (control `0.948×`, `1.058×`).
- **5-method robustness & centroid lock:** Free PSF, fixed position, alternate PSF, 1.8 px circular aperture, and control-star division all preserve both reversals (`<0.05 px` centroid shift). Pair C separately catches an extreme **15× (`-2.95 mag`)** drop at `1.167 µm`, and TESS Sectors 108–109 independently confirm rapid hour-scale brightening during an Oct 2026 SPHEREx scan.

## Interpretation
A single foreground screen of fixed-opacity dust in front of a steady star (even with constant background light) can ONLY move both channels in the same direction. The simultaneous sign reversals point to variable visibility of both the stellar photosphere and warm inner-disk emission (reprocessing / shifting dust-wall geometry), testable by simultaneous 3-band (`1.25 / 2.2 / 4.6 µm`) monitoring and Hα/polarimetry.
