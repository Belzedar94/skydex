---
id: tic-38699429-vultur-confirmation
name: "Independent TESS-SPOC fold confirmation of TIC 38699429.01"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-38699429-01 by Derek Gathright: confirms (signal repeats) - see Evidence."
claim_type: confirmation
status: candidate
kind: exoplanet transit candidate follow-up
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: sky-cutout
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 63
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 66.1899
  dec_deg: -62.0085
  epoch_mjd: null
identifiers: ["TIC 38699429"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (signal repeats)"
  - label: original finding
    value: "https://skydex.org/tic-38699429-01"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/TESS-SPOC); catalogue TAP/VizieR queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Derek Gathright (original finding); follow-up check by Gilang Adam"
data:
  survey: "NASA TESS"
  release: "QLP / TESS-SPOC FFI light curves via MAST"
  usage_rules: "Public archive data; no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources: ["NASA Exoplanet Archive TOI + pscomppars TAP", "ExoFOP TOI/CTOI bulk tables", "VSX (Harvard VizieR cone, 21 arcsec)", "Kostov+2025 vetted table3 + unvetted table2", "IJspeert+2024 obaf-eb1", "SIMBAD Harvard TAP cone, 21 arcsec", "Gaia DR4 source/NSS/vari classifier (ESA TAP)", "SPOC multi-sector TCE corpus s1-96 (local)"]
  result: "See Evidence; per-layer results in the follow-up report."
reported_to: "not yet"
---

## Evidence
No QLP product; TESS-SPOC first 10 sectors fold at claimed ephemeris: 13,785 ppm median box depth (92 in-transit points; 30-min cadence smearing + box window make this shallower than the 29,000 ppm fitted depth - method difference, not a contradiction). Layers empty (SIMBAD PM* at 2.7 arcsec); Gaia DR4 RUWE 1.04, no NSS. Still not TOI/CTOI/NEA, as author stated.

## Measured
Original claim: sub-Neptune candidate P11.718161 d 2.9% (not first report). Follow-up measurements are the box-fold / periodogram values quoted in Evidence, computed 2026-12-11 from public MAST light curves with 200 random-phase controls where a fold was performed.

## Inferred
No new physical parameters are inferred. This entry only tests whether the claimed signal repeats in an independent reduction and whether any catalogue layer contradicts the original classification.

## Confidence
Judgment call based on the fold significance against random-phase controls and the catalogue-layer results above. Candidate status of the original finding is unchanged by this check.

## Left out
Batch siblings of the original finding (where applicable) were not checked. Single-sector SPOC TCEs are not in the local corpus, so TCE absence is weak evidence. No centroid/pixel-level test was repeated.

## Open questions
As in the original finding.

## Reproduce
Re-run the catalogue queries listed in known_check and fold the public QLP/TESS-SPOC light curve at the claimed period/epoch with a median box estimator and random-phase controls.

## Corrections
