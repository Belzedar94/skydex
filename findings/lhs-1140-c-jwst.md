---
id: lhs-1140-c-jwst
name: LHS 1140 c | Two-transit limits on two infrared bands
short_description: "Two Webb transits of LHS 1140 c limit methane-shaped and carbon dioxide peaks to 32 and 41 ppm."
claim: "Two G395M transmission spectra of LHS 1140 c give conditional one-sided 95% upper limits of 32 ppm at 3.3 µm and 41 ppm at 4.3 µm."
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
  figure: findings/assets/lhs-1140-c-jwst/lhs-1140-c-jwst-thumb.png
  figure_caption: "Two G395M spectra with free visit levels subtracted, marginal 1σ errors and conditional 95% band limits."
coords:
  ra_deg: 11.247212323608446
  dec_deg: -15.27154024911143
  frame: ICRS
  position_epoch: J2000.0
identifiers:
  - LHS 1140 c
  - LHS 1140
  - TIC 92226327
  - Gaia DR4 2371032916186181760
summary_rows:
  - label: Two independent G395M transits
    value: "χ² = 28.7 / 21"
    dim: "Common-spectrum p = 0.122"
  - label: CH₄ at 3.3 µm
    value: "−17 ± 19 ppm"
    dim: "One-sided 95% peak limit of 32 ppm"
  - label: CO₂ at 4.3 µm
    value: "+8 ± 20 ppm"
    dim: "One-sided 95% peak limit of 41 ppm"
  - label: 100 ppm recovery
    value: "99.36% CH₄ and 98.49% CO₂"
    dim: "0 / 65,536 blanks triggered either band"
reproduce:
  command: python scripts/reproduce_all_numbers.py
  repo: https://github.com/Belzedar94/lhs-1140-c-jwst/tree/v1.0.0
  data_inputs: "Public MAST observations 06543/002 and 07073/031, 032, 033. Product URIs and SHA-256 values accompany the release."
credit:
  observed_by: "JWST DD 6543 and GO 7073 teams, NASA/ESA/CSA"
  measured_by: "David Jimenez Alba"
  found_by: "David Jimenez Alba (@Belzedar94)"
data:
  survey: JWST
  release: "DD 6543 and GO 7073, public 2024-04-08 through 2026-08-04"
  usage_rules: "Public MAST observations. Cite both observing programs and the derived-data release."
known_check:
  date: "2026-12-10"
  sources:
    - https://exoplanetarchive.ipac.caltech.edu/overview/LHS%201140%20c
    - https://arxiv.org/abs/2406.15136
    - https://doi.org/10.3847/2041-8213/aebf65
    - https://www.stsci.edu/jwst-program-info/download/jwst/pdf/7073/
    - https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-b-miri-eclipse3.md
  result: "Known host. The LHS 1140 b MIRI entry also records the 06543/002 transit of c. The dated search located no earlier broadband analysis combining both G395M transits of c with both SOSS epochs."
reported_to: "not yet"
---

## Evidence

The November 2025 and August 2026 G395M visits agree over 22 repeated wavelengths after fitting a grey offset (χ² = 28.7 for 21 degrees of freedom, p = 0.122). Injections at 100 ppm cross the positive 3.5σ threshold in 65,118/65,536 CH₄ trials and 64,548/65,536 CO₂ trials. The either-band false-positive count is 0/65,536 paired blanks.

## Measured

The joint localized peaks are −17 ± 19 ppm at 3.3 µm and +8 ± 20 ppm at 4.3 µm. For each template, the upper limit adds the nonnegative measured peak to the larger of the formal one-sided 95% error and the empirical negative noise tail. This gives 32 ppm for CH₄ and 41 ppm for CO₂.

## Inferred

This P2 calibrated null constrains two defined template shapes on a rocky super-Earth with radius 1.27 Earth radii and equilibrium temperature 422 K. These wavelength-local limits depend on the measured correlated-noise model. Several atmospheric compositions, cloud levels and surface pressures could yield such small peaks.

The existing Skydex entry by Rhys Sullivan analyzes planet b's 15 µm thermal eclipses and records the overlapping transit of c in 06543/002. That SOSS transit is common to both entries. The primary band limits here come from planet c's two G395M transits in GO 7073. [Same-host MIRI finding](https://github.com/macrogrants/skydex/blob/main/findings/lhs-1140-b-miri-eclipse3.md)

## Open questions

The two SOSS spectra disagree (p = 5.45 × 10⁻¹¹). The full-spectrum odd/even shape control gives empirical p = 1.53 × 10⁻⁵. Understanding those residuals is important to a broader atmospheric interpretation. Prior work includes a serendipitous SOSS spectrum of c and a later two-visit SOSS helium analysis. The coordinates above use the NASA host crossmatch and Gaia DR4 propagation to J2000.0. [Prior broadband spectrum](https://arxiv.org/abs/2406.15136) · [Prior helium study](https://doi.org/10.3847/2041-8213/aebf65) · [Gaia DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/index.html)

Permanent Zenodo archive (v1.0.0): https://doi.org/10.5281/zenodo.25066706
