---
id: toi-4336-a-b-jwst
name: TOI-4336 A b | A single-transit feature at 3.3 µm
short_description: "One Webb transit shows a 3.3-micron dip on TOI-4336 A b. A repeat can test whether it returns."
claim: "One JWST G395H transit gives a 3.2–3.5 µm excess depth of +98 ± 15 ppm relative to the local NRS1 continuum."
claim_type: candidate
kind: exoplanet-transmission-spectroscopy
author: Belzedar94
discoverer: "David Jimenez Alba (@Belzedar94)"
discovered_date: "2026-12-10"
surveys: [JWST]
known_host: true
moving: false
viewer: figure
images:
  figure: findings/assets/toi-4336-a-b-jwst/toi-4336-a-b-jwst-thumb.png
  figure_caption: "G395H transmission depths with marginal 1σ errors, flat and reduced-mixture fits, and same-detector contrasts."
coords:
  ra_deg: 206.1061555322265
  dec_deg: -40.33764476944829
  frame: ICRS
  position_epoch: J2000.0
identifiers:
  - TOI-4336 A b
  - TOI-4336 A
  - TIC 166184428
  - Gaia DR4 6113245033656232448
summary_rows:
  - label: Same-detector contrast
    value: "+98 ± 15 ppm"
    dim: "3.2–3.5 µm, 6.72 local σ"
  - label: Localized CH₄ template
    value: "+157 ± 23 ppm"
    dim: "6.85 local σ with one G395H transit"
  - label: Competing absorbers
    value: "4.17 local σ"
    dim: "CH₄ with DMS, CH₃Cl and C₂H₆"
  - label: CO₂ at 4.3 µm
    value: "+12 ± 18 ppm"
    dim: "Localized template. Direct contrast −7 ± 18 ppm."
reproduce:
  command: python scripts/reproduce_all_numbers.py
  repo: https://github.com/Belzedar94/toi-4336-a-b-jwst/tree/v1.0.0
  data_inputs: "Public MAST JWST GO 4711, observations 001 and 002. Product URIs and SHA-256 values accompany the release."
credit:
  observed_by: "JWST GO 4711 team, NASA/ESA/CSA"
  measured_by: "David Jimenez Alba"
  found_by: "David Jimenez Alba (@Belzedar94)"
data:
  survey: JWST
  release: "GO 4711, public 2026-06-29 and 2026-07-31"
  usage_rules: "Public MAST observations. Cite the observing program and the derived-data release."
known_check:
  date: "2026-12-10"
  sources:
    - https://exoplanetarchive.ipac.caltech.edu/overview/TOI-4336%20A%20b
    - https://arxiv.org/abs/2404.12722
    - https://arxiv.org/abs/2601.22115
    - https://www.stsci.edu/jwst-program-info/download/jwst/pdf/4711/
  result: "Known planet and program. The dated search located no earlier public JWST transmission analysis of this planet."
reported_to: "not yet"
---

## Evidence

A direct band-minus-continuum light curve on NRS1 gives +98 ± 15 ppm (6.72 local σ). Fitting a methane-shaped template to the same transit gives +157 ± 23 ppm. The odd/even band difference has p = 0.111. A mock transit outside the real event gives −11.9 ppm (p = 0.694). In 65,536 held-out correlated-noise trials, zero blanks triggered either primary band.

## Measured

With DMS, CH₃Cl and C₂H₆ fitted simultaneously, the methane-shaped amplitude is +229 ± 55 ppm (4.17 local σ). Replacing DMS with a broad C–H profile gives 3.66 local σ. The two molecular fits improve G395H-only BIC by 1.82 and 6.41 against a flat spectrum, or 8.91 and 13.50 against the stellar-contamination model. Absolute fits remain poor and the G395H-wide parity control flags structure (empirical p = 0.00888).

## Inferred

The P2 finding is a single-visit absorption candidate on a 2.14 Earth-radius planet with an equilibrium temperature of 309 K. Its absorber remains unidentified. The 4.3 µm CO₂ measurements are consistent with zero. The data do not establish CO₂–CH₄ disequilibrium or biological activity.

## Open questions

The SOSS transit covers different wavelengths. Its 1.66 µm contrast is negative and chromatic dilution in the triple-star system complicates interpretation. A second G395H transit covering 3.3 and 4.3 µm is the decisive repeatability test. The coordinates above give the A component at J2000.0 from the NASA host crossmatch and Gaia DR4 space-motion propagation. [JWST GO 4711](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/4711/) · [Gaia DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/index.html)

Permanent Zenodo archive (v1.0.0): https://doi.org/10.5281/zenodo.25066284
