---
id: pg1057-infrared-neighbor
name: A resolved infrared neighbor weakens the dust interpretation for PG 1057+719
short_description: Spitzer resolves a red neighbor and separate JWST spectra support a photospheric white-dwarf color
claim: Spitzer resolves a red source 4.84 arcseconds from PG 1057+719 with enough 4.5-micron flux to plausibly contribute
  to the reported WISE excess. The resolved Spitzer flux and independently referenced JWST near-infrared color of the white
  dwarf agree with its photospheric model at their sampled epochs.
claim_type: infrared reinterpretation
status: candidate
kind: white-dwarf
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 165.14206508356378
  dec_deg: 71.63404765228273
  epoch_mjd: 57388.0
identifiers:
- PG 1057+719
- Gaia DR3 1074013923063975680
- WD J110034.24+713802.92
- SSTSL2 J110034.18+713802.7
- SSTSL2 J110035.09+713804.9
summary_rows:
- label: Neighbor separation
  value: 4.84 arcsec
- label: Neighbor Spitzer 4.5 µm flux
  value: 42.10 µJy
- label: JWST color relative to photosphere
  value: '1.009'
reproduce:
  files:
  - path: findings/code/pg1057-infrared-neighbor/independent-ir-replay.json
    label: Independent ir replay
  - path: findings/code/pg1057-infrared-neighbor/irac-mosaic-replay.json
    label: Irac mosaic replay
  data_inputs: Fit both peaks in Spitzer SEIP mosaic 40054700 and retrieve source-list apertures for SSTSL2 J110034.18+713802.7
    and SSTSL2 J110035.09+713804.9. Compare JWST program 4497 visits o008 and o009 in NRS1 CLEAR/PRISM with the matching CALSPEC
    model files lds749b_mod_001.fits and wd1057_719_mod_010.fits. Compare target-to-standard-normalized colors across 2.9–3.7
    and 4.2–4.9 µm.
credit:
  observed_by: Spitzer SEIP, JWST program 4497
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Spitzer SEIP, JWST program 4497
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Original DESI tentative gas and dust characterization
  - SIMBAD bibliography and exact source and neighbor IDs
  - Published unWISE, CatWISE and Spitzer studies
  - SkyDex exact-identifier searches
  result: Earlier Spitzer photometry and photospheric infrared interpretations were reported. The consulted material did not
    identify this red Spitzer neighbor as a plausible contributor to the tentative WISE excess or provide the same independent
    differential JWST comparison.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**PG 1057+719 · WD J110034.24+713802.92 · Gaia DR3 1074013923063975680**
Evidence Rank 1 from separate Spitzer and JWST observations.

A DESI study reported tentative calcium emission and a WISE excess in this known white dwarf. Its Pan-STARRS z-band inspection found no significant contaminant within 6″. Spitzer resolves a red infrared source inside that radius, and Spitzer and JWST give white-dwarf measurements consistent with a photosphere at their respective epochs. The apparent WISE excess alone offers weak evidence of circumstellar dust. [DESI study](https://arxiv.org/html/2510.25097#S3.SS2)

## The red neighbor is bright enough to matter in WISE

Spitzer measures the white dwarf `SSTSL2 J110034.18+713802.7` at **137.60 ± 0.32 µJy** at 3.6 µm and **86.78 ± 0.32 µJy** at 4.5 µm in 3.8″-diameter aperture-corrected photometry. These are formal statistical errors. The HST-normalized CALSPEC photosphere predicts 136.89 and 86.40 µJy. An independent fit to the 4.5 µm mosaic recovers the adjacent source `SSTSL2 J110035.09+713804.9` **4.77″** away, compared with **4.84″** between catalog centroids. The neighbor contributes **42.10 ± 0.27 µJy** in the 4.5 µm catalog aperture and about 47% of the white dwarf’s 4.5 µm core flux. [Spitzer source list and apertures](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/SEIP/docs/seip_explanatory_supplement_v3.pdf#page=55) · [Spitzer mosaic](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/SEIP/images/4/0054/40054700/0/40054700-0/40054700.40054700-0.IRAC.2.mosaic.fits)

The source separation is smaller than the WISE W2 angular resolution of 6.4″. About 16 µJy would account for the difference between the white dwarf’s CatWISE W2 flux and the photospheric model. This is roughly 38% of the resolved neighbor’s 4.5 µm flux. An illustrative single-source Gaussian fit gives about 19 µJy of overlap. CatWISE lists both infrared sources, so that comparison establishes the scale of possible contamination while leaving the catalog’s actual residual unknown. [CatWISE catalog paper](https://doi.org/10.3847/1538-4365/abd805) · [WISE angular resolution](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/)

## The 2024 JWST continuum is consistent with the photospheric color

The public NIRSpec prism spectrum uses a dummy absolute photometric reference. Dividing by the instrument response inferred from independent standard LDS 749B, observed in the same detector, slit, subarray and prism setup in October 2023, cancels the shared response to first order. PG 1057+719 gives a 4.2–4.9 µm to 2.9–3.7 µm continuum ratio **1.009 times** its photospheric ratio in February 2024. Integrating across uniform wavelength instead gives 1.0086. The CatWISE color gives 1.140 times the model ratio. The JWST result allows residual slit and calibration effects. Infrared variability between observing epochs remains possible. [Target prism spectrum](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/jw04497-o009_t003-s000000001_nirspec_clear-prism-s1600a1-sub512_x1d.fits) · [Standard prism spectrum](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/jw04497-o008_t002-s000000001_nirspec_clear-prism-s1600a1-sub512_x1d.fits) · [CALSPEC models](https://www.stsci.edu/hst/instrumentation/reference-data-for-calibration-and-tools/astronomical-catalogs/calspec)

## Prior work

Earlier studies already reported photospheric unWISE colors, a `No Excess` CatWISE classification, and a different Spitzer extraction rounded to 0.14 and 0.11 mJy. The new comparison uses resolved infrared measurements of the neighbor and the differential JWST continuum to reassess the 2025 interpretation. Exact object and neighbor searches through 10 December 2026 yielded no earlier report of that comparison. The separately reported weak DESI calcium triplet remains tentative because the existing HST red spectra have insufficient sensitivity for that line profile. [Xu et al. unWISE catalogue](https://vizier.cds.unistra.fr/viz-bin/cat/J/ApJ/902/127) · [CatWISE catalogue analysis](https://doi.org/10.1051/0004-6361/202347368) · [Earlier Spitzer analysis](https://arxiv.org/html/2102.02319#S4.T3)

## Confidence and open questions

The published CatWISE fit's residual contribution from the neighbor remains unmeasured. The Spitzer and JWST epochs permit intrinsic variability at other times. The independent spectra have limited sensitivity to the weak candidate calcium triplet.

## Reproduce

Fit both peaks in Spitzer SEIP mosaic 40054700 and retrieve source-list apertures for SSTSL2 J110034.18+713802.7 and SSTSL2 J110035.09+713804.9. Compare JWST program 4497 visits o008 and o009 in NRS1 CLEAR/PRISM with the matching CALSPEC model files lds749b_mod_001.fits and wd1057_719_mod_010.fits. Compare target-to-standard-normalized colors across 2.9–3.7 and 4.2–4.9 µm.

The attached tables record the derived measurements and comparisons.
