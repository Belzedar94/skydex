---
id: j190459-optical-clock
name: A 157.0977-minute optical clock in the polar candidate 1eRASS J190459.8−652424
short_description: Six TESS sectors recover recurring 157-minute dips, with independent Gaia support at the predicted phase
claim: The published soft-X-ray polar candidate 1eRASS J190459.8−652424 has recurring narrow optical dips at 157.0977 minutes
  in six TESS sectors. Gaia G photometry independently shows faint measurements at the TESS-predicted phases.
claim_type: new photometric period
status: candidate
kind: magnetic-cataclysmic-variable-candidate
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 286.24786826146
  dec_deg: -65.40831847527
  epoch_mjd: 57388.0
identifiers:
- 1eRASS J190459.8−652424
- 3eRASS J190459.4−652429
- Gaia DR4 6435381393471165312
- Gaia DR3 6435381393471165312
- SMSS J190459.46−652429.7
summary_rows:
- label: Dip recurrence
  value: 157.0977 min
- label: Gaia mean dip contrast
  value: 0.687 mag
reproduce:
  files:
  - path: findings/code/j190459-optical-clock/gaia-quality-checks.txt
    label: Gaia quality checks
  - path: findings/code/j190459-optical-clock/independent-j1904-replay.json
    label: Independent j1904 replay
  - path: findings/code/j190459-optical-clock/phase-and-localization.txt
    label: Phase and localization
  data_inputs: Retrieve MAST TESSCut 9-by-9 cutouts in sectors 27, 94, 101, 102, 103 and 104 at the Gaia position and Gaia
    DR4 epoch photometry for 6435381393471165312. Fold quality-screened TESS pixels at the listed TESS-only ephemeris; convert
    Gaia G transit times from TCB to BJD TDB. Compare G magnitudes within 0.065 cycles of minimum with other phases, grouping
    visits separated by 0.5 day or less. Account for the original late-only Gaia null and CCD selection sensitivities.
credit:
  observed_by: TESS, Gaia DR4
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, Gaia DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Schwope et al. eRASS1 CV paper, published CDS table, and source profile
  - SIMBAD and AAVSO VSX coordinate queries with positive controls
  - Exact-name, Gaia ID, period, and SkyDex searches
  result: The X-ray association, magnetic candidate classification, spectral observation, and longer optical variability are
    prior. No report of this 157.0977-minute clock or recurring narrow dips was found in the checked material.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**1eRASS J190459.8−652424 · 3eRASS J190459.4−652429 · Gaia DR4 6435381393471165312**
Evidence Rank 1 from separate TESS and Gaia observations. Gaia J2016 coordinates are 286.24786826°, −65.40831848°.

## The same narrow dip recurs over nearly six years

TESS sectors 94 and 101–104 in 2025–26 show a common narrow optical trough. Its width at half depth is about 15–17 minutes. A separate detection in 2020 sector 27, with 10-minute integrations modeled explicitly, extends the timing baseline. A TESS-only fit gives `T_min(BJD_TDB) = 2460856.606453814 + 0.109095622728 E`. The sector timings in that fit lie within 0.76 minutes of the model. The adopted timing floor gives a formal period uncertainty of 0.000066 minutes, while a separately implemented pixel extraction and timing fit gives 157.09774 minutes. Report **157.0977 minutes** because the waveform and the early time sampling affect the result. The trough does not show persuasive odd–even differences, and unresolved alternate geometries remain possible. [MAST TESSCut](https://mast.stsci.edu/tesscut/)

TESS difference-image fits favor the Gaia source over all tested resolved neighbors within 12″. The closest alternative is a red source 2.24″ northwest, resolved in deeper optical and near-infrared imaging. Relative to the Gaia target, placing all the varying light at that neighbor raises the fit χ² by about 119 in the late sectors and by about 11 in the 2020 sector. The combined difference centroids have few-arcsecond calibration scatter. No available photometry resolves the accreting binary itself. [Detector point-response functions](https://outerspace.stsci.edu/plugins/viewsource/viewpagesrc.action?pageId=14563420)

## Gaia measurements independently favor the predicted dip

At the TESS-only timing and a fixed half-window of 0.065 cycles, nine of 119 Gaia G measurements fall in the dip window. They are **0.687 magnitudes fainter on average** than the other measurements. The 95% block-bootstrap interval is 0.093–1.201 magnitudes. Group phase randomization gives p = 0.00030 for the primary mean-based statistic, with p ≤ 0.00283 after deleting each in-dip visit group in turn. A separate implementation reproduces the mean contrast and gives p = 0.00022 for the mean and p = 0.039 for a rank-based statistic. The Gaia support depends in part on the most strongly dimmed visits. A restriction to nine calibrated G CCDs gives 0.581 magnitudes with a 95% interval spanning zero. [Gaia epoch photometry](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html)

The original ephemeris from the five late TESS sectors alone gave a null Gaia test. The 2020 TESS trough arrives about seven minutes earlier than that extrapolation. Fitting the 2020 and late TESS pixels together determined the revised timing before the Gaia phases were reevaluated. This is a second test after the earlier result was known, so the quoted probabilities are conditional on the tested window and ephemeris. Gaia BP and RP move in the same direction but share the same visits.

## Interpretation and priority

Schwope et al. already identified the soft X-ray source and its optical counterpart as a magnetic cataclysmic-variable candidate. Their public catalog leaves the period blank for this source. The checked paper, profile, SIMBAD, AAVSO VSX, SkyDex and exact-identifier searches did not locate an earlier 157.0977-minute period or repeating narrow dip as of 10 December 2026. A phase-coherent dip provides a clock for follow-up of the compact system. An eclipse is plausible, and the orbital period and accretion geometry remain to be established. [eROSITA discovery paper](https://arxiv.org/html/2607.28066) · [Catalog](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/714/A180) · [Source profiles](https://zenodo.org/records/20833453)

## Confidence and open questions

Gaia support depends partly on the deeper visits and weakens under stricter CCD and rank checks. An eclipse is plausible. The orbital interpretation and accretion geometry remain unconfirmed.

## Reproduce

Retrieve MAST TESSCut 9-by-9 cutouts in sectors 27, 94, 101, 102, 103 and 104 at the Gaia position and Gaia DR4 epoch photometry for 6435381393471165312. Fold quality-screened TESS pixels at the listed TESS-only ephemeris; convert Gaia G transit times from TCB to BJD TDB. Compare G magnitudes within 0.065 cycles of minimum with other phases, grouping visits separated by 0.5 day or less. Account for the original late-only Gaia null and CCD selection sensitivities.

The attached tables record the derived measurements and comparisons.
