---
id: gaia-troi-00948-eclipse-source
name: A known eclipsing binary causes the 9.67-hour TESS dip near Gaia-TROI-00948
short_description: A known eclipsing binary 28 arcseconds away accounts for a 9.67-hour dip in the target aperture.
claim: Eight sectors of TESS pixels and resolved Gaia photometry trace the 9.67-hour dip in the aperture of Gaia-TROI-00948 (TIC 41203815) to the previously cataloged eclipsing binary ZTF J193518.63+340641.6.
claim_type: link
status: candidate
kind: eclipsing-binary blend
moving: false
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-08"
viewer: data-plot
coords: {ra_deg: 293.8275477355315, dec_deg: 34.11152083386681}
identifiers: ["ZTF J193518.63+340641.6", "Gaia DR3 2045757832953825408"]
images:
  fov_arcsec: 90
  figure: findings/assets/gaia-troi-00948-eclipse-source/localization.webp
  figure_caption: TESS eclipse localization and resolved Gaia photometry at the Gaia binary period.
viewer_data:
  plot:
    mode: scatter
    x_label: TESS sector
    y_label: Distance from the fitted eclipse position (arcseconds)
    series:
      - label: Known eclipsing binary
        color: "#007270"
        style: points
        points:
          - [14, 1.0441233603240265]
          - [40, 1.1360641277067225]
          - [41, 1.3690687211616972]
          - [54, 0.9214665137639245]
          - [55, 0.8282123896347928]
          - [74, 1.6365629749913693]
          - [75, 1.040815794702525]
          - [81, 1.749853146888211]
      - label: Gaia transit candidate
        color: "#a94f20"
        style: points
        points:
          - [14, 27.05449669583483]
          - [40, 29.116138878846712]
          - [41, 26.887279114492777]
          - [54, 28.8810415950356]
          - [55, 27.40875199514086]
          - [74, 29.665995590889192]
          - [75, 27.8444791472931]
          - [81, 27.356742682759368]
reproduce:
  command: python -m IPython findings/code/gaia-troi-00948-eclipse-source/localize.ipynb
  files:
    - {label: "Eight-sector pixel localization, ZTF timing check, and resolved Gaia photometry", path: findings/code/gaia-troi-00948-eclipse-source/localize.ipynb}
    - {label: "Sector fits at the published ZTF eclipse times", path: findings/code/gaia-troi-00948-eclipse-source/ztf-clock.csv}
    - label: Python dependencies for the notebook
      path: findings/code/gaia-troi-00948-eclipse-source/requirements.txt
  repo: https://github.com/Robby955/gaia-tess-vetting/tree/65f39ba620c8b6bf78ddb0118037099adcfd2b23
  data_inputs: Public TESS full-frame pixels from MAST, the ZTF period and epoch, and resolved Gaia epoch photometry.
credit:
  observed_by: TESS, ZTF and Gaia survey teams
  measured_by: Rob Sneiderman (TESS pixel localization and cross-survey comparison)
  found_by: Chen et al. cataloged the eclipsing binary. Binnenfeld et al. reported the Gaia transit candidate.
data:
  survey: "TESS, ZTF, Gaia"
  release: "TESS sectors 14, 40, 41, 54, 55, 74, 75 and 81. Published ZTF variable-star catalog. Gaia DR3 astrometry and DR4 epoch photometry."
known_check:
  date: "2026-12-08"
  sources: ["ATLAS", "ZTF", "Gaia", "AAVSO VSX", "Green et al. TESS fits", "IJspeert et al. TESS fits", "ExoFOP", "MAST"]
  result: The binary and periods in nearby TESS apertures were already cataloged. The records reviewed did not explicitly trace this aperture's short-period dip to that binary. Priority remains uncertain.
reported_to: "Public analysis on GitHub. No formal catalog submission."
---

## Evidence

Chen et al. identified ZTF J193518.63+340641.6 as an eclipsing binary in 2020. We traced the 9.67-hour dip recorded in the TESS aperture of Gaia-TROI-00948 to that known binary, 28 arcseconds away. The candidate’s separate 11.84-day period is outside this claim. [ZTF catalog entry](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FApJS%2F249%2F18%2Ftable2&Seq=467476&-out=ID,Per,T0,Type)

ZTF published an eclipse period of 0.4029234 days and an epoch for this binary in 2020. Holding both fixed predicts 444 primary eclipse windows across eight TESS sectors. In every sector, a fit to the change in pixel brightness placed the eclipse within 1.75 arcseconds of the binary and at least 26.89 arcseconds from the Gaia candidate (rounded). The independently resolved Gaia measurements give the binary a median of 53.60% of its usual G-band flux near eclipse. Each of the two nearby bright stars retained 99.97%. [Per-sector measurements](https://github.com/Robby955/gaia-tess-vetting/blob/65f39ba620c8b6bf78ddb0118037099adcfd2b23/sweep/gaia-troi-00948-ztf-clock.csv) · [Prior catalogs and source checks](https://github.com/Robby955/gaia-tess-vetting/blob/65f39ba620c8b6bf78ddb0118037099adcfd2b23/docs/gaia-troi-00948-prior-work.md)

![TESS eclipse localizations and resolved Gaia photometry](assets/gaia-troi-00948-eclipse-source/localization.webp)

## Measured

The four-panel figure uses Gaia’s published binary timing. The interactive graph repeats the localization using the independent ZTF timing. It shows distances from the measured eclipse position to the binary and to the target, in arcseconds. Sector-to-sector ranges describe variation across observations. The two archived TESS/QLP target apertures also show dips at the predicted phase. [Plot and measurements](https://github.com/Robby955/gaia-tess-vetting/tree/65f39ba620c8b6bf78ddb0118037099adcfd2b23)

## Inferred

The combined data identify the known binary as the source of the short-period dip in the aperture centered on TIC 41203815. This entry records the association. The 11.84-day Gaia transit signal is a separate question.

## Open questions

Some individual TESS fits cannot distinguish the binary from a faint star 1.9 arcseconds away. Resolved Gaia photometry favors the binary, although the faint star has only four measurements near eclipse. The authors’ published sample does not specify whether Gaia-TROI-00948 was among their 155 TESS detections. We do not know who first recognized the aperture contamination. [Evidence and limitations](https://github.com/Robby955/gaia-tess-vetting/blob/65f39ba620c8b6bf78ddb0118037099adcfd2b23/docs/gaia-troi-00948-prior-work.md)

## Reproduce

From the Skydex repository root, use Python 3.13 and run the following in a virtual environment. The notebook fetches public observations and produces both figures. [Executed notebook](https://github.com/Robby955/gaia-tess-vetting/blob/65f39ba620c8b6bf78ddb0118037099adcfd2b23/notebooks/gaia-troi-00948.ipynb)

```sh
python -m pip install -r findings/code/gaia-troi-00948-eclipse-source/requirements.txt
MPLBACKEND=Agg python -m IPython findings/code/gaia-troi-00948-eclipse-source/localize.ipynb
```
