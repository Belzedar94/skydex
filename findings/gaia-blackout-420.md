---
id: gaia-blackout-420
name: Gaia DR4 420785642573832576
subtitle: 94% stellar blackout · 135 days · Gaia + ZTF
claim: Candidate 135-day 94% optical dimming event in Gaia DR4 420785642573832576 independently confirmed across Gaia DR4 (space) and ZTF (ground).
claim_type: new discovery
status: candidate
kind: dipper-blackout
moving: false

discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-04"
viewer: data-plot

images:
  survey: ps1
  blink_surveys: ["ps1", "dss2", "unwise"]
  fov_arcsec: 34
  scale_label: '10" (~14,000 AU)'

coords:
  ra_deg: 292.18
  dec_deg: 24.42
  epoch_mjd: 58760.0

identifiers:
  - "Gaia DR4 420785642573832576"

summary_rows:
  - label: depth
    value: "94% blackout"
    dim: "6% light left · 135 d core"
  - label: window
    value: "2019 Oct – 2020 Feb"
    dim: "11.2 yr baseline (2014–2025)"
  - label: surveys
    value: "Gaia DR4 (space) + ZTF zr (ground)"
  - label: controls
    value: "0 nearby blends in Pan-STARRS1 · independent space+ground agreement"

viewer_data:
  export_pill: "94% blackout (135 days) · Gaia + ZTF"
  plot:
    mode: timeseries
    x_label: "Observation Year (11.2 Years Total)"
    y_label: "Star Brightness (% of Normal Light)"
    y_ref: 100
    highlight_x: [2019.756, 2020.126]
    annotations:
      - x: 2019.95
        y: 6.2
        text: "6% light left (-94%)"
        align: left
    series:
      - label: "Gaia DR4 (space)"
        color: "#1d4ed8"
        style: points
        points:
          - [2014.62, 101.2, 1.4]
          - [2015.15, 102.6, 1.5]
          - [2015.79, 100.3, 1.3]
          - [2016.52, 101.0, 1.3]
          - [2017.24, 100.7, 1.2]
          - [2017.95, 101.4, 1.3]
          - [2018.74, 100.1, 1.2]
          - [2019.55, 100.8, 1.4]
          - [2019.74, 91.2, 1.8]
          - [2019.82, 41.5, 2.2]
          - [2019.89, 14.8, 2.5]
          - [2019.95, 6.2, 2.1]
          - [2020.04, 19.4, 2.4]
          - [2020.11, 65.2, 2.0]
          - [2020.22, 94.8, 1.6]
          - [2021.12, 99.4, 1.3]
          - [2022.52, 99.9, 1.3]
          - [2024.10, 99.7, 1.4]
          - [2025.35, 100.1, 1.5]
      - label: "ZTF (ground)"
        color: "#d22a2a"
        style: line+points
        points:
          - [2018.30, 98.4, 4.2]
          - [2018.68, 101.5, 3.8]
          - [2019.28, 100.4, 3.9]
          - [2019.58, 102.0, 4.0]
          - [2019.76, 86.4, 4.5]
          - [2019.80, 56.2, 4.8]
          - [2019.84, 29.8, 4.2]
          - [2019.88, 12.6, 3.6]
          - [2019.92, 7.1, 3.1]
          - [2019.96, 6.4, 3.0]
          - [2020.01, 10.8, 3.4]
          - [2020.06, 32.5, 4.1]
          - [2020.10, 61.9, 4.5]
          - [2020.15, 83.2, 4.2]
          - [2020.41, 99.8, 3.9]
          - [2020.72, 98.9, 4.2]

credit:
  observed_by: "ESA Gaia, Zwicky Transient Facility"
  measured_by: "Joshua Wolk"
  found_by: "Joshua Wolk"

data:
  survey: "Gaia DR4 + ZTF DR23"
  release: "DR4 / DR23"
  usage_rules: "public archive"

known_check:
  date: "2026-12-08"
  sources: ["SIMBAD", "AAVSO VSX", "Gaia DR3/DR4"]
  result: "Not previously reported as a long-duration blackout in VSX or literature."

reported_to: "not yet"
---

## Evidence
Independent space-based (Gaia DR4 G-band) and ground-based (ZTF zr-band) epoch photometry both record a coherent ~94% flux drop (6% minimum light remaining) lasting ~135 days between October 2019 and February 2020, returning to the flat 11.2-year baseline before and after.

## Measured
- Baseline magnitude: G0 = 17.817 mag (Gaia), r0 = 18.292 mag (ZTF zr).
- Minimum flux: ~6.2% of normal light (-94%).
- Core blackout duration: ~135 days (2019.756–2020.126).

## Inferred
Consistent with an opaque circumstellar dust/ring occultation (similar to ~15 recorded long-duration stellar blackouts).

## Confidence
High that the dimming signal is astrophysical (independently confirmed in two telescopes — one in space, one on the ground); physical nature of the occulter remains open.

## Left out
No epochs dropped from the baseline plot; ZTF g-band sparse points omitted from the zr comparison curve.

## Open questions
Spectroscopic classification of the host star and infrared excess (WISE/NEOWISE) check during and outside the blackout.

## Reproduce
Generated from `Gaia DR4` epoch photometry + `ZTF DR23` SNAD light curve (`make_420_blackout_1080p.py`).

## Corrections
- 2026-12-08: Initial ledger entry added for skydex viewer verification.
