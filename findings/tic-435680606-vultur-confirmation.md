---
id: tic-435680606-vultur-confirmation
name: "Independent QLP confirmation of TIC 435680606"
batch_count: null
short_description: "Independent follow-up check with the Project VULTUR vetting stack"
claim: "Follow-up to https://skydex.org/tess-red-dwarf-eclipsers-batch by Yuvraj Fowdar: consistent with the claimed two-eclipse structure at phase-scanned level only; claimed ~40% eclipse depth NOT reproduced (measured 5,083/4,234 ppm boxes, heavily diluted) - see Evidence."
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
  ra_deg: 18.0581159922034
  dec_deg: 79.9306420478714
  epoch_mjd: null
identifiers: ["TIC 435680606"]
summary_rows:
  - label: verdict
    value: "CONFIRMS (headline, phase-scanned)"
  - label: original finding
    value: "https://skydex.org/tess-red-dwarf-eclipsers-batch"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public MAST TESS light curves (QLP/SPOC); catalogue bulk files and TAP queries as listed in known_check"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Yuvraj Fowdar (original finding); follow-up check by Gilang Adam"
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
QLP 8 sectors phase scan at P=3.0078266 d: best box 5,083 ppm with 4,234 ppm at phase+0.5, against a scan-median of -396 ppm. Depths are far below the claimed 40%/34% because QLP apertures dilute this faint red dwarf with the 14 arcsec neighbour and the median filter eats long eclipses; the two-eclipse phase structure is what is confirmed, not the depth. Phase was selected by scan, so significance is overstated by selection. Layers: Kostov unvetted table2 hit (untyped, as author stated); VSX/Kostov vetted/IJspeert/TOI/CTOI/TCE empty; SIMBAD PM*; Gaia DR4 vari prob_ecl 0.435 (Ovr, no best class) - a classifier probability the original check did not quote; no NSS. Other 16 batch members not checked.

## Measured
Original claim: LP 13-133 eclipsing pair P3.0078266d depths 40/34%. Follow-up measurements are the box-fold values quoted in Evidence, computed 2026-12-11 from public MAST light curves (median-normalised per sector, 1-day median-filter detrended except where noted) with 200 random-phase controls where a fold was performed. Box depths run shallower than fitted depths (full-duration box, aperture dilution, detrending); depth differences are method differences unless stated otherwise.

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
