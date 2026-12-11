---
id: bovi-tic-69912980-vultur-check
name: "VULTUR stack check of Bovi (TIC 69912980 b): QLP fold and catalogue layers"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/bovi-tic-69912980 by Thomas Marchand: confirms (weak, headline only) - see Evidence."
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
  ra_deg: 77.66466869738
  dec_deg: 29.779982075329997
  epoch_mjd: null
identifiers: ["TIC 69912980"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (weak, headline only)"
  - label: original finding
    value: "https://skydex.org/bovi-tic-69912980"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/TESS-SPOC); catalogue TAP/VizieR queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Thomas Marchand (original finding); follow-up check by Gilang Adam"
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
QLP 4 sectors, phase-scanned box depth 184 ppm at P=2.19656 d vs random-phase control median -15, std 51, max 94 ppm (best of 100 phases, so significance is overstated by selection; still above every control). Claimed 296 ppm in SPOC/TESS-SPOC; QLP aperture dilution plausibly explains shallower depth. Layers empty; Gaia RUWE 1.04, vari SOLARLIKE prob_ecl 0.00014. Other 8 batch members not checked.

## Measured
Original claim: Bovi 0.52 Rearth candidate P2.19656 d 296 ppm (batch of 9). Follow-up measurements are the box-fold / periodogram values quoted in Evidence, computed 2026-12-11 from public MAST light curves with 200 random-phase controls where a fold was performed.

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
