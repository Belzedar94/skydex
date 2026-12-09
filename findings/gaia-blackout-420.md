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
viewer: variable-binary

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
  period_d: 4090.0
  t0_mjd: 58760.0
  amplitude_mag: 3.05
  var_class: "long-duration occultation / blackout"
  bands: ["Gaia G", "ZTF zr"]
  scale_label: '10" (~14,000 AU)'
  export_pill: "94% blackout (135 days) · Gaia + ZTF"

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
