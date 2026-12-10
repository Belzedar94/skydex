---
id: trappist-1-e-jwst
name: "TRAPPIST-1 e | Nineteen transits and fifteen same-visit stellar references"
short_description: "Nineteen Webb transits set two carbon-band limits on TRAPPIST-1 e. Fifteen visits also caught planet b."
claim: "The 19-transit primary stack gives conditional one-sided 95% upper limits of 46.0 and 28.7 ppm for the 3.3 µm methane and 4.3 µm carbon-dioxide templates. Both bands lie within 0.3σ of zero in the 15-pair e/b stack."
claim_type: null-result
kind: exoplanet-transmission-spectroscopy
author: Belzedar94
discoverer: "David Jimenez Alba (@Belzedar94)"
discovered_date: "2026-12-10"
surveys: [JWST]
known_host: true
moving: false
viewer: figure
images:
  figure: findings/assets/trappist-1-e-jwst/trappist-1-e-jwst-thumb.png
  figure_caption: "Shared relative transmission spectrum, marginal 1σ errors and conditional 95% limits on the two predefined carbon bands."
coords:
  ra_deg: 346.6223686870638
  dec_deg: -5.041399609004081
  frame: ICRS
  position_epoch: J2000.0
identifiers:
  - "TRAPPIST-1 e"
  - "TRAPPIST-1"
  - "TIC 278892590"
  - "Gaia DR3 2635476908753563008"
summary_rows:
  - label: "Independent transit visits"
    value: "19 accepted"
    dim: "19 informative at both carbon bands"
  - label: "CH₄ at 3.3 µm"
    value: "+24.6 ± 13.0 ppm"
    dim: "One-sided 95% upper limit 46.0 ppm"
  - label: "CO₂ at 4.3 µm"
    value: "+2.4 ± 16.0 ppm"
    dim: "One-sided 95% upper limit 28.7 ppm"
  - label: "Same-visit reference"
    value: "15 e/b pairs"
    dim: "Stellar-profiled carbon scores −0.215σ and −0.231σ"
reproduce:
  command: python scripts/reproduce_all_numbers.py
  repo: https://github.com/Belzedar94/trappist-1-e-jwst/tree/v1.0.0
  data_inputs: "Derived visit spectra, covariance, signed blanks, calibration trials and original MAST receipts in the versioned repository."
credit:
  observed_by: "GTO 1331, GO 6456, GO 9256 and DD 12492 teams, NASA/ESA/CSA JWST"
  measured_by: "David Jimenez Alba"
  found_by: "David Jimenez Alba (@Belzedar94)"
data:
  survey: JWST
  release: "GTO 1331, GO 6456, GO 9256 and DD 12492, public through 2026-06-06"
  usage_rules: "Credit the observing programs, STScI/MAST and the versioned analysis."
known_check:
  date: "2026-12-10"
  sources:
    - https://exoplanetarchive.ipac.caltech.edu/overview/TRAPPIST-1%20e
    - https://arxiv.org/abs/2509.05414
    - https://arxiv.org/abs/2512.07695
    - https://arxiv.org/abs/2609.37722
    - https://github.com/macrogrants/skydex/blob/main/findings/jwst-hst-54-planet-bvoc-refutation.md
    - https://www.stsci.edu/jwst-program-info/program/?program=1331
    - https://www.stsci.edu/jwst-program-info/program/?program=6456
    - https://www.stsci.edu/jwst-program-info/program/?program=9256
    - https://www.stsci.edu/jwst-program-info/program/?program=12492
    - https://gea.esac.esa.int/archive/
  result: "Four GTO 1331 transits of e, early e/b close pairs and calibration work on c are prior art. The earlier 54-planet Skydex BVOC audit includes e. The frozen search identified no matching published combination of all 19 transits of e and 15 paired e/b ratios."
reported_to: "not yet"
---

## Evidence

The four GTO 1331 visits supply the earlier e-only series. GO 6456 contributes six paired visits, GO 9256 eight and DD 12492 one. DD 12492/001 contains restarted integration numbers in two exposure segments. The per-spectrum times identify one transit of e in that association. [JWST 1331](https://www.stsci.edu/jwst-program-info/program/?program=1331) · [JWST 6456](https://www.stsci.edu/jwst-program-info/program/?program=6456) · [JWST 9256](https://www.stsci.edu/jwst-program-info/program/?program=9256) · [JWST 12492](https://www.stsci.edu/jwst-program-info/program/?program=12492)

## Measured

The 19-transit primary stack gives conditional one-sided 95% upper limits of 46.0 and 28.7 ppm for the 3.3 µm methane and 4.3 µm carbon-dioxide templates. Both bands lie within 0.3σ of zero in the 15-pair e/b stack. At a 100 ppm injection the full-stack plus two-visit test recovers 65,507 of 65,536 methane-shaped signals and 63,740 of 65,536 carbon-dioxide-shaped signals. Noise alone triggers either band in 0 of 65,536 trials under that criterion.

The 15 e/b ratios give −4.2 ± 19.7 ppm for CH₄ and −5.6 ± 24.1 ppm for CO₂. With residual stellar colors profiled, their signed scores are −0.215σ and −0.231σ. The e/b spectra pass the inter-visit consistency test (χ² = 335.0 for 321 degrees of freedom, p = 0.284). A flat ratio still leaves structure across all wavelengths (χ² = 405.8/344, block-blank p = 1/65,537).

## Interpretation and priority

Priority is scoped to the combined public 19-transit PRISM stack of e and its 15 same-visit e/b reference pairs. The paired reference assumes planet b presents a stable relative spectrum and the stellar surface changes little between the two transits. The full primary stack has excess inter-visit scatter after stellar correction. The limits apply to these two peak shapes under the fitted model. The presence and pressure of an atmosphere remain open.

Espinoza et al. published four PRISM transits of e. Allen et al. developed the close-transit program and published its first observations. Rathcke & Buchhave calibrated a four-transit PRISM analysis of planet c against archival spectra of b. The present stack builds on both the original observations and the published reference method. [Espinoza et al., arXiv 2509.05414](https://arxiv.org/abs/2509.05414) · [Allen et al., arXiv 2512.07695](https://arxiv.org/abs/2512.07695) · [Rathcke & Buchhave, arXiv 2609.37722](https://arxiv.org/abs/2609.37722)

Rhys Sullivan's earlier 54-planet Skydex audit includes TRAPPIST-1 e in a survey of volatile organic compounds. [54-planet audit](https://github.com/macrogrants/skydex/blob/main/findings/jwst-hst-54-planet-bvoc-refutation.md)

The host position is ICRS at epoch J2000.0. The catalog query, cross-identification and position are preserved in the versioned data manifest. [Astrometric source](https://gea.esac.esa.int/archive/)

Permanent Zenodo archive (v1.0.0): https://doi.org/10.5281/zenodo.25069868
