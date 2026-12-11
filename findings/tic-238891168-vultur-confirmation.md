---
id: tic-238891168-vultur-confirmation
name: "Independent QLP confirmation of the TIC 238891168 long-period eclipses"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-238891168 by Yuvraj Fowdar: confirms - see Evidence."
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
  ra_deg: 40.37312138171
  dec_deg: -77.33225941341
  epoch_mjd: null
identifiers: ["TIC 238891168"]
summary_rows:
  - label: verdict
    value: "CONFIRMS"
  - label: original finding
    value: "https://skydex.org/tic-238891168"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/TESS-SPOC); catalogue TAP/VizieR queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Yuvraj Fowdar (original finding); follow-up check by Gilang Adam"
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
QLP sector 68 eclipse box depth 259,388 ppm at BTJD 3172.444 (72 in-eclipse points); Gaia DR4 NSS P=152.953/152.957 d, e~0.52; only catalogue hit is Kostov unvetted table 2 (no period/class), as author stated. SIMBAD PM*, VSX/Kostov-vetted/IJspeert/TOI/CTOI/NEA/TCE all empty.

## Measured
Original claim: long-period EB, P 152.735-152.823 d, eclipses 27%/41%. Follow-up measurements are the box-fold / periodogram values quoted in Evidence, computed 2026-12-11 from public MAST light curves with 200 random-phase controls where a fold was performed.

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
