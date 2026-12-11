---
id: tic-154844593-vultur-confirmation
name: "Independent QLP confirmation of TIC 154844593"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-154844593-transit-candidate by Tim Lantin: not contradicted (QLP fold 5,514 ppm at z=3.1, shallower than claimed; below confirmation threshold) - see Evidence."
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
  ra_deg: 345.947857162076
  dec_deg: -30.1366506698647
  epoch_mjd: null
identifiers: ["TIC 154844593"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (weak, QLP only)"
  - label: original finding
    value: "https://skydex.org/tic-154844593-transit-candidate"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/SPOC); catalogue bulk files and TAP queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Tim Lantin (original finding); follow-up check by Gilang Adam"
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
QLP 2 sectors box fold at claimed ephemeris: 5,514 ppm (321 in-transit points), z=3.1 vs 200 random-phase controls (max 3,824 ppm); odd 5,829 / even 5,285 ppm. Shallower than the author's 13,970 ppm TESScut depth - QLP aperture dilution plus full-duration box and median-filter detrending on a faint variable M dwarf; method difference, not a contradiction. Crude secondary estimator is unreliable here (stellar variability) and is not claimed. Layers empty: VSX/Kostov vetted+unvetted/IJspeert/TOI/CTOI/NEA/TCE all null within 21 arcsec; SIMBAD no object within 21 arcsec; Gaia DR4 RUWE 1.03, vari SOLARLIKE prob_ecl 9.5e-4, no NSS - all as author stated.

## Measured
Original claim: M-dwarf planet candidate P5.0311818d 13.97ppt. Follow-up measurements are the box-fold values quoted in Evidence, computed 2026-12-11 from public MAST light curves (median-normalised per sector, 1-day median-filter detrended except where noted) with 200 random-phase controls where a fold was performed. Box depths run shallower than fitted depths (full-duration box, aperture dilution, detrending); depth differences are method differences unless stated otherwise.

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


## Corrections

- 2026-12-11: claim wording downgraded after self-audit against a z>=5 confirmation threshold. Measurements unchanged.
