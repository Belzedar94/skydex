---
id: tic-369602295-vultur-confirmation
name: "Independent QLP confirmation of TIC 369602295"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-369602295-eclipses by minimumnz: confirms (event) - see Evidence."
claim_type: confirmation
status: candidate
kind: TESS follow-up check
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
  ra_deg: 21.7446366816577
  dec_deg: -47.5656288228167
  epoch_mjd: null
identifiers: ["TIC 369602295"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (event)"
  - label: original finding
    value: "https://skydex.org/tic-369602295-eclipses"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/SPOC); catalogue bulk files and TAP queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "minimumnz (original finding); follow-up check by Gilang Adam"
data:
  survey: "NASA TESS"
  release: "QLP / SPOC light curves via MAST"
  usage_rules: "Public archive data; no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources: ["NASA Exoplanet Archive TOI + pscomppars (bulk files)", "ExoFOP TOI (8,183 rows) + CTOI (5,139 rows) bulk tables", "VSX full bulk catalogue (VizieR B/vsx/vsx, 21 arcsec cone)", "Kostov+2025 vetted table3 + unvetted table2 (bulk, 21 arcsec)", "IJspeert+2024 obaf-eb1 (bulk, 21 arcsec)", "SIMBAD Harvard TAP cone, 21 arcsec", "Gaia DR4 source/NSS/vari classifier (ESA TAP)", "SPOC multi-sector TCE corpus s1-96 (local)"]
  result: "See Evidence; per-layer results in the follow-up report."
reported_to: "not yet"
---

## Evidence
QLP event box at BTJD 2091.003: 127,857 ppm median depth over the central 1 d (142 points) against a local baseline, vs claimed QLP 141,000 ppm - the V shape makes a 1 d box shallower than mid-eclipse. Random-epoch controls are contaminated by sector-edge ramps (median -47 ppm) and are not used for significance. Layers: VSX/Kostov/IJspeert/TOI/CTOI/TCE empty; SIMBAD plain star; Gaia DR4 NSS AstroSpectroSB1 P=1048.02 d e=0.548 significance 51.1, NON_VARIABLE, no vari row - the known binary, no eclipse identity, as author stated.

## Measured
Original claim: 1050.38d eclipsing Gaia binary, 14.7% eclipse BTJD2091.003. Follow-up measurements are the box-fold values quoted in Evidence, computed 2026-12-11 from public MAST light curves (median-normalised per sector, 1-day median-filter detrended except where noted) with 200 random-phase controls where a fold was performed. Box depths run shallower than fitted depths (full-duration box, aperture dilution, detrending); depth differences are method differences unless stated otherwise.

## Inferred
No new physical parameters are inferred. This entry only tests whether the claimed signal repeats in an independent reduction and whether any catalogue layer contradicts the original classification.

## Confidence
Judgment call based on the fold significance against random-phase controls and the catalogue-layer results above. Candidate status of the original finding is unchanged by this check.

## Left out
Batch siblings of the original finding (where applicable) were not checked. Single-sector SPOC TCEs are not in the local corpus, so TCE absence is weak evidence. No centroid/pixel-level test was repeated.

## Open questions
As in the original finding.

## Reproduce
Re-run the catalogue queries listed in known_check and fold the public QLP/SPOC light curve at the claimed period/epoch with a median box estimator and random-phase controls.

## Corrections
