---
id: asassn-21js-blue-photometry
name: Current blue photometry revises the published ASASSN-21js magnitude discrepancy
short_description: Current VPHAS+ and SkyMapper u measurements differ by 0.087 magnitudes, compared with the reported 1.24
claim: The current VPHAS+ and SkyMapper public AB u-band measurements for the exact ASASSN-21js counterpart differ by 0.0865
  mag, compared with the 1.24 mag discrepancy used in the published spectral-energy-distribution analysis. Native VPHAS+ data
  and seven clean SkyMapper exposures corroborate a bright pre-dimming source.
claim_type: photometric revision
status: candidate
kind: long-duration-dimming-star
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 176.79897331752
  dec_deg: -62.17689025155
  epoch_mjd: 57388.0
identifiers:
- ASASSN-21js
- Gaia DR3 5334823481651325440
- 2MASS J11471176−6210367
- SkyMapper DR4 422369171
- VPHAS+ 1886b-17-16488
summary_rows:
- label: Current u difference
  value: 0.0865 mag
- label: Previously reported difference
  value: 1.24 mag
reproduce:
  files:
  - path: findings/code/asassn-21js-blue-photometry/21js-independent-replay.json
    label: 21js independent replay
  - path: findings/code/asassn-21js-blue-photometry/21js-vphas-native-results.json
    label: 21js vphas native results
  data_inputs: Retrieve VPHAS+ DR2 source 1886b-17-16488 (VizieR II/341), ESO VPHAS+ exposure ADP.2015-05-11T10:20:49.397
    on ESO_CCD_#69, SkyMapper DR4 master object 422369171, and dr4.photometry detections for filter u from the public SkyMapper
    TAP service. Compare the native AB PSF and aperture values. Verify the ESO local image core and saturation threshold,
    and the seven SkyMapper visits after filtering flags, nimaflags and imaflags to zero.
credit:
  observed_by: VPHAS+ DR2, SkyMapper Southern Survey DR4
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: VPHAS+ DR2, SkyMapper Southern Survey DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Pramono et al. 2024 paper and archived SED figure
  - VPHAS+ DR2 and SkyMapper DR2, DR3 and DR4
  - Exact source, discrepancy phrase, literature and SkyDex searches
  result: The dimming event and the original SED comparison were known. The completed checks did not locate a prior report
    of the revised quantitative comparison from the current catalogues and original exposures.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**ASASSN-21js · Gaia DR3 5334823481651325440 · 2MASS J11471176−6210367**
Evidence Rank 1 from separate VST OmegaCAM and SkyMapper observations. The Gaia coordinates are 176.7989733°, −62.1768903°.

The published analysis of this multi-year dimming event used a **1.24-magnitude** discrepancy between two near-ultraviolet u-band measurements when setting the allowed stellar parameters. The current public catalogs for the exact Gaia source give **13.58 AB** in VPHAS+ and **13.6665 AB** in SkyMapper DR4, a difference of **0.0865 magnitudes** in the instruments’ native passbands. The revised comparison reduces the measured flux ratio from the published 3.13 to 1.083. Different filters straddle the blue side of the Balmer jump and limit the interpretation of the smaller residual. [Published analysis, Section 2](https://arxiv.org/html/2408.06744v1#S2) · [VPHAS+ DR2](https://vizier.cds.unistra.fr/viz-bin/VizieR-3?-source=II/341) · [SkyMapper DR4](https://skymapper.anu.edu.au/data-release/dr4/)

## The original images support bright u-band detections

| Data | Result |
| --- | --- |
| VPHAS+ `1886b-17-16488`, 2012 | The catalog’s PSF and aperture values both give 13.58 ± 0.01 AB and match Gaia within 0.06″. The source fails its PSF-fit quality threshold with DAOPHOT χ = 2.8. |
| SkyMapper DR4 `422369171` | PSF u = 13.6665 ± 0.0234 AB and aperture u = 13.6674 ± 0.0246 AB. Seven clean measurements on five nights from 2015 to 2019 give 13.6497–13.7059 AB, each within 0.20″ of Gaia. |

The PSF comparison gives 0.0865 ± 0.0254 magnitudes using catalog statistical errors. The aperture comparison gives 0.0874 magnitudes. Both exclude passband and cross-survey calibration uncertainties. The exact ESO 150-second image shows a smooth stellar core peaking at 14,095 counts, below the detector saturation threshold of 62,848. Using the native CASU aperture fluxes and header calibration with the merged catalog’s Vega-to-AB offset gives about 13.83 AB. The roughly 0.25-magnitude difference between those reductions limits the precision of the original exposure, while both support a much brighter u measurement than the lower value used in the published fit. [VPHAS+ quality criteria](https://www.vphasplus.org/release-description-vphas-dr2-catalogue.pdf#page=7)

## Implication for the stellar model

The authors’ archived figure shows a fainter near-ultraviolet point than the current SkyMapper measurements. The earlier SkyMapper DR2 and DR3 master rows list no u or v epochs for this source. The available records leave the origin of the fainter published point unresolved. The updated photometry changes the premise for widening the stellar-parameter ranges. The small residual can include throughput, calibration and source variation. No stellar-parameter or occulter-geometry refit is presented. Searches of the exact designation and discrepancy through 10 December 2026 located no earlier report of this quantitative comparison. [Authors’ archived figure](https://github.com/mkenworthy/ASASSN-21js/blob/main/src/static/ASASSN-21js_star_model_Teff_14800K.pdf) · [SkyMapper filter transformations](https://skymapper.anu.edu.au/filter-transformations/)

## Confidence and open questions

The passbands and calibration differ. The exact VPHAS+ exposure has a morphology-fit warning and a 0.25 mag difference between reductions. The origin of the published fainter point and the effect on a refitted stellar model remain open.

## Reproduce

Retrieve VPHAS+ DR2 source 1886b-17-16488 (VizieR II/341), ESO VPHAS+ exposure ADP.2015-05-11T10:20:49.397 on ESO_CCD_#69, SkyMapper DR4 master object 422369171, and dr4.photometry detections for filter u from the public SkyMapper TAP service. Compare the native AB PSF and aperture values. Verify the ESO local image core and saturation threshold, and the seven SkyMapper visits after filtering flags, nimaflags and imaflags to zero.

The attached tables record the derived measurements and comparisons.
