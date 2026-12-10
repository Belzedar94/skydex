---
id: lhs-1140-b-jwst-transmission
name: "LHS 1140 b | Nine Webb visits constrain two infrared bands"
short_description: "Nine Webb visits to LHS 1140 b set limits of 59.6 and 24.7 ppm on methane and carbon dioxide band shapes."
claim: "The combined nine-visit broadband stack gives conditional one-sided 95% upper limits of 59.6 and 24.7 ppm on the 3.3 µm methane and 4.3 µm carbon-dioxide band shapes. Four visits directly inform both peaks."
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
  figure: findings/assets/lhs-1140-b-jwst-transmission/lhs-1140-b-jwst-transmission-thumb.png
  figure_caption: "Shared relative transmission spectrum, marginal 1σ errors and conditional 95% limits on the two predefined carbon bands."
coords:
  ra_deg: 11.247212323608446
  dec_deg: -15.27154024911143
  frame: ICRS
  position_epoch: J2000.0
identifiers:
  - "LHS 1140 b"
  - "LHS 1140"
  - "TIC 92226327"
  - "Gaia DR3 2371032916186181760"
summary_rows:
  - label: "Independent transit visits"
    value: "9 accepted"
    dim: "4 informative at both carbon bands"
  - label: "CH₄ at 3.3 µm"
    value: "+33.2 ± 16.0 ppm"
    dim: "One-sided 95% upper limit 59.6 ppm"
  - label: "CO₂ at 4.3 µm"
    value: "+1.8 ± 13.9 ppm"
    dim: "One-sided 95% upper limit 24.7 ppm"
  - label: "Carbon-band coverage"
    value: "1 G395H + 3 G395M"
    dim: "Four visits cover both primary bands"
reproduce:
  command: python scripts/reproduce_all_numbers.py
  repo: https://github.com/Belzedar94/lhs-1140-b-jwst-transmission/tree/v1.0.0
  data_inputs: "Derived visit spectra, covariance, signed blanks, calibration trials and original MAST receipts in the versioned repository."
credit:
  observed_by: "GO 2334, DD 6543 and GO 7073 teams, NASA/ESA/CSA JWST"
  measured_by: "David Jimenez Alba"
  found_by: "David Jimenez Alba (@Belzedar94)"
data:
  survey: JWST
  release: "GO 2334, DD 6543 and GO 7073, public through 2026-07-23"
  usage_rules: "Credit the observing programs, STScI/MAST and the versioned analysis."
known_check:
  date: "2026-12-10"
  sources:
    - https://exoplanetarchive.ipac.caltech.edu/overview/LHS%201140%20b
    - https://arxiv.org/abs/2406.15136
    - https://arxiv.org/abs/2608.19120
    - https://arxiv.org/abs/2403.13265
    - https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-b-miri-eclipse3.md
    - https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-c-jwst.md
    - https://www.stsci.edu/jwst-program-info/program/?program=2334
    - https://www.stsci.edu/jwst-program-info/program/?program=6543
    - https://www.stsci.edu/jwst-program-info/program/?program=7073
    - https://gea.esac.esa.int/archive/
  result: "Earlier NIRSpec and SOSS transmission measurements, a four-visit helium study and Rhys Sullivan's 15 µm MIRI thermal eclipses are credited. A separate Skydex entry measures transmission on sibling c. Scope is the nine-visit broadband transmission combination with the GO 7073 G395M visits."
reported_to: "not yet"
---

## Evidence

GO 2334 supplied one G235H and one G395H transit. DD 6543 supplied two NIRISS/SOSS transits. GO 7073 added two SOSS and three G395M visits. The 3.3 and 4.3 µm peaks are informed by G395H observation 001 and G395M observations 024, 025 and 026. The fit includes planet c's overlapping transit in DD 6543/002. [JWST 2334](https://www.stsci.edu/jwst-program-info/program/?program=2334) · [JWST 6543](https://www.stsci.edu/jwst-program-info/program/?program=6543) · [JWST 7073](https://www.stsci.edu/jwst-program-info/program/?program=7073)

## Measured

The combined nine-visit broadband stack gives conditional one-sided 95% upper limits of 59.6 and 24.7 ppm on the 3.3 µm methane and 4.3 µm carbon-dioxide band shapes. Four visits directly inform both peaks. At a 100 ppm injection the full-stack plus two-visit test recovers 60,289 of 65,536 methane-shaped signals and 65,484 of 65,536 carbon-dioxide-shaped signals. Noise alone triggers either band in 0 of 65,536 trials under that criterion.

The atmosphere-family H2 improves on a flat spectrum by 23.1 BIC units, yet the stellar-only model fits at lower BIC than H2 by 7.0. Across visits, a shared spectrum leaves χ² = 452.3 for 66 degrees of freedom. Stellar correction leaves χ² = 302.2/46, with no held-out blank as extreme (p = 1/65,537). The scatter limits any claim about broadband composition.

## Interpretation and priority

Priority is scoped to the combined nine-visit broadband transmission stack incorporating all three GO 7073 G395M visits. The two carbon limits depend on the stellar model and measured noise. The observations leave room for an atmosphere with weak bands. Their peak contrasts alone cannot establish an ocean or distinguish a surface from a cloud deck.

Damiano et al. published the G235H/G395H spectrum. Cadieux et al. reported NIRISS broadband transmission and Gressier et al. analyzed four SOSS transits around the helium line. Rhys Sullivan's Skydex entry lhs-1140-b-miri-eclipse3 measures the planet's 15 µm thermal emission during secondary eclipse. This release measures wavelength-dependent starlight blocked during transit. [Damiano et al., arXiv 2403.13265](https://arxiv.org/abs/2403.13265) · [Cadieux et al., arXiv 2406.15136](https://arxiv.org/abs/2406.15136) · [Gressier et al., arXiv 2608.19120](https://arxiv.org/abs/2608.19120) · [Rhys Sullivan's Skydex finding](https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-b-miri-eclipse3.md)

The same host also has a Skydex transmission study of planet c. The two reductions share the double-transit visit DD 6543/002. [Sibling c transmission study](https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-c-jwst.md)

The host position is ICRS at epoch J2000.0. The catalog query, cross-identification and position are preserved in the versioned data manifest. [Astrometric source](https://gea.esac.esa.int/archive/)

Permanent Zenodo archive (v1.0.0): https://doi.org/10.5281/zenodo.25070199
