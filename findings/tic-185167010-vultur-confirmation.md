---
id: tic-185167010-vultur-confirmation
name: "Independent QLP periodogram check of TIC 185167010 oscillation peaks"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tic-185167010-oscillations by Rob Sneiderman: confirms (peak series) - see Evidence."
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
  ra_deg: 128.577070418
  dec_deg: -39.86994642812
  epoch_mjd: null
identifiers: ["TIC 185167010"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (peak series)"
  - label: original finding
    value: "https://skydex.org/tic-185167010-oscillations"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/TESS-SPOC); catalogue TAP/VizieR queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Rob Sneiderman (original finding); follow-up check by Gilang Adam"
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
Independent QLP periodogram (30-min bins, 2-d median detrend, 7 sectors): top peaks at 97.1, 114.0-114.1, 123.4 uHz match author's 97.150/114.400/123.200 uHz series; spacing ~8.7 uHz consistent. Crude envelope estimator does not reproduce nu_max=102 vs Hon 65.2 cleanly (smoothed power similar at 65/88/102/114), so no verdict on envelope centre from this pass. SIMBAD SB* (known binary), Gaia DR4 NSS P=292.9 d - both already known to author.

## Measured
Original claim: red-giant oscillations nu_max 102 uHz, spacing 8.695 uHz (Hon+2021 said 65.2). Follow-up measurements are the box-fold / periodogram values quoted in Evidence, computed 2026-12-11 from public MAST light curves with 200 random-phase controls where a fold was performed.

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
