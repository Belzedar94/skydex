---
id: ltt-1445-a-c-jwst
name: "LTT 1445 A c | Four Webb transits of a nearby rocky planet"
short_description: "Four Webb transits of rocky LTT 1445 A c limit two infrared peaks. Only two visits cover both bands."
claim: "The four-visit stack gives conditional one-sided 95% upper limits of 63.6 and 38.7 ppm for the 3.3 µm methane and 4.3 µm carbon-dioxide shapes. In noise alone, two of 65,536 trials pass the two-visit carbon-dioxide test."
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
  figure: findings/assets/ltt-1445-a-c-jwst/ltt-1445-a-c-jwst-thumb.png
  figure_caption: "Shared relative transmission spectrum, marginal 1σ errors and conditional 95% limits on the two predefined carbon bands."
coords:
  ra_deg: 45.46414028377
  dec_deg: -16.593341994034724
  frame: ICRS
  position_epoch: J2000.0
identifiers:
  - "LTT 1445 A c"
  - "LTT 1445 A"
  - "TIC 98796344"
  - "Gaia DR3 5153091836072107136"
summary_rows:
  - label: "Independent transit visits"
    value: "4 accepted"
    dim: "2 informative at both carbon bands"
  - label: "CH₄ at 3.3 µm"
    value: "+13.1 ± 30.7 ppm"
    dim: "One-sided 95% upper limit 63.6 ppm"
  - label: "CO₂ at 4.3 µm"
    value: "−27.8 ± 23.5 ppm"
    dim: "One-sided 95% upper limit 38.7 ppm"
  - label: "Two-visit recovery at 100 ppm"
    value: "3.79% CH₄ · 53.46% CO₂"
    dim: "Only two G395H visits measure both bands"
reproduce:
  command: python scripts/reproduce_all_numbers.py
  repo: https://github.com/Belzedar94/ltt-1445-a-c-jwst/tree/v1.0.0
  data_inputs: "Derived visit spectra, covariance, signed blanks, calibration trials and original MAST receipts in the versioned repository."
credit:
  observed_by: "Cycle 4 GO 7073 teams, NASA/ESA/CSA JWST"
  measured_by: "David Jimenez Alba"
  found_by: "David Jimenez Alba (@Belzedar94)"
data:
  survey: JWST
  release: "Cycle 4 GO 7073, public through 2026-08-06"
  usage_rules: "Credit the observing programs, STScI/MAST and the versioned analysis."
known_check:
  date: "2026-12-10"
  sources:
    - https://exoplanetarchive.ipac.caltech.edu/overview/LTT%201445%20A%20c
    - https://arxiv.org/abs/2611.17300
    - https://arxiv.org/abs/2605.15003
    - https://www.stsci.edu/jwst-program-info/program/?program=7073
    - https://simbad.u-strasbg.fr/simbad/sim-id?Ident=LTT+1445+A
  result: "The date-bounded query found zero matching joint GO 7073 transmission papers for planet c. Ih et al. observed c in secondary eclipse, and Batalha et al. measured the transmission spectrum of b. This first-analysis scope concerns only the combined four visits of c."
reported_to: "not yet"
---

## Evidence

G395H visits 013 and 014 became public on 16 September 2025 and 6 August 2026. SOSS visits 012 and 011 became public on 22 and 28 January 2026. Four clean primary transits of same-host sibling LTT 1445 A b (GO 2512 and GO 7073) were calibrated separately in the parent survey. Its fifth association, 02512/021, lacked sufficient initial out-of-transit coverage. The c stack contains only c's four spectra. [JWST 7073](https://www.stsci.edu/jwst-program-info/program/?program=7073)

## Measured

The four-visit stack gives conditional one-sided 95% upper limits of 63.6 and 38.7 ppm for the 3.3 µm methane and 4.3 µm carbon-dioxide shapes. In noise alone, two of 65,536 trials pass the two-visit carbon-dioxide test. At a 100 ppm injection the full-stack plus two-visit test recovers 2,481 of 65,536 methane-shaped signals and 35,035 of 65,536 carbon-dioxide-shaped signals. Noise alone triggers either band in 2 of 65,536 trials under that criterion.

The two G395H carbon-dioxide contrasts have opposite signs, −100.1 ± 34.0 ppm in visit 013 and +39.1 ± 32.7 ppm in visit 014 (consistency p = 0.00315). At 100 ppm, the strict two-visit test recovers only 3.79% of methane-shaped and 53.46% of carbon-dioxide-shaped injections. An upper bound from the fitted spectrum and the probability of detecting a repeated band answer different questions.

## Interpretation and priority

This is the first combined four-visit GO 7073 transmission analysis of c identified in the frozen 10 December 2026 host-and-alias search. That search found zero matching papers. The carbon bands have only two informative visits. A weak band, particularly at 3.3 µm, can miss the repeat threshold. The limits condition on the adopted transit geometry, stellar colors and correlated noise. The atmosphere and surface of c remain unresolved.

Ih et al. measured the 15 µm secondary eclipses of planets c and b. Batalha et al. reported the earlier single-visit G395H transmission spectrum of b. The observing proposal describes the four GO 7073 transit visits of c. [Ih et al., arXiv 2611.17300](https://arxiv.org/abs/2611.17300) · [Batalha et al., arXiv 2605.15003](https://arxiv.org/abs/2605.15003) · [GO 7073 observing program](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/7073/)

The host position is ICRS at epoch J2000.0. The catalog query, cross-identification and position are preserved in the versioned data manifest. [Astrometric source](https://simbad.u-strasbg.fr/simbad/sim-id?Ident=LTT+1445+A)

Permanent Zenodo archive (v1.0.0): https://doi.org/10.5281/zenodo.25070255
