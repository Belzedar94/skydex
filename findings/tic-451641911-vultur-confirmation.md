---
id: tic-451641911-vultur-confirmation
name: "Independent QLP confirmation of TIC 451641911.01 plus VSX rotation entry"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-451641911-01 by Solderin: confirms + extends - see Evidence."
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
  ra_deg: 172.04484393754
  dec_deg: -53.90549909087
  epoch_mjd: null
identifiers: ["TIC 451641911"]
summary_rows:
  - label: verdict
    value: "CONFIRMS + EXTENDS"
  - label: original finding
    value: "https://skydex.org/tic-451641911-01"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/TESS-SPOC); catalogue TAP/VizieR queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Solderin (original finding); follow-up check by Gilang Adam"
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
QLP 7 sectors fold at claimed ephemeris: 755 ppm box depth, z=5.4 vs random-phase controls (max control 342 ppm); odd 564 / even 855 ppm (crude box, cadence-mixed). New layer hit author may not have: VSX lists the host as ROT (rotational variable, Gaia DR3 name, no period) - consistent with author's ~9.4 d rotation, not an EB identity. Gaia DR4 RUWE 1.01 (author quoted DR3 0.98), no NSS, vari SOLARLIKE prob_ecl 5e-5. TOI/CTOI/NEA/Kostov/IJspeert/TCE empty.

## Measured
Original claim: 1.33 Rearth candidate P3.909726 d 611 ppm (+TIC 26432942). Follow-up measurements are the box-fold / periodogram values quoted in Evidence, computed 2026-12-11 from public MAST light curves with 200 random-phase controls where a fold was performed.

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
