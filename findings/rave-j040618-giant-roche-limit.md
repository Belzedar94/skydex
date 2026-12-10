---
id: rave-j040618-giant-roche-limit
name: The giant RAVE J040618.2−030525 is too large for a detached 1.94-day orbit
short_description: The visible giant is too large for a detached interpretation of its cataloged 1.94-day orbit
claim: The optically dominant r-II giant exceeds the maximum circular Roche radius for the Gaia DR4 1.944415-day orbit under
  independently supported stellar parameters. The periodic velocity mechanism remains unresolved.
claim_type: model comparison
status: candidate
kind: metal-poor-giant-orbit-test
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 61.57619516237553
  dec_deg: -3.0902745695312404
  epoch_mjd: 57936.375
identifiers:
- RAVE J040618.2−030525
- Gaia DR4 3252095708355700992
- TIC 269692633
- 2MASS J04061822−0305247
- LAMOST J040618.28−030524.9
- UCAC2 30631766
summary_rows:
- label: Catalog period
  value: 1.944415 d
- label: Inferred radius and circular limit
  value: 6.37 versus 5.04 solar radii
reproduce:
  files:
  - path: findings/code/rave-j040618-giant-roche-limit/external-geometry.json
    label: External geometry
  - path: findings/code/rave-j040618-giant-roche-limit/irsa-2mass.csv
    label: Irsa 2mass
  - path: findings/code/rave-j040618-giant-roche-limit/short-orbit-check.json
    label: Short orbit check
  data_inputs: Use Gaia DR4 epoch RVS and parallax, published SALT atmospheric parameters and identified 2MASS photometry.
    Reconstruct the stellar radius and maximize the circular Roche-lobe radius over mass ratios at the published period. Use
    separate LAMOST spectra to check the identity and high systemic velocity.
credit:
  observed_by: Gaia DR4, Rasmussen et al. high-resolution follow-up, 2MASS
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, Rasmussen et al. high-resolution follow-up, 2MASS
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Rasmussen et al. 2020 SALT high-resolution spectra
  - Placco et al. 2018 chemical follow-up
  - Gaia DR4 SB1 catalog and methods
  - SkyDex public findings snapshot and exact-alias searches
  result: The star, its unusual speed and its Gaia period are known. The reviewed public records did not compare the Gaia
    period with the stellar radius and Roche limit.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**RAVE J040618.2−030525 · Gaia DR4 3252095708355700992 · TIC 269692633 · 2MASS J04061822−0305247 · LAMOST J040618.28−030524.9**
ICRS J2017.5 position 61.576195°, −3.090275°. Evidence Rank 1 for the conditional detached-orbit test using Gaia, SALT, 2MASS and LAMOST data.

## Main result

Gaia DR4 reports a 1.944415-day spectroscopic orbit for this previously known r-II metal-poor giant. The favored stellar parameters imply a radius of 6.37 solar radii and a maximum circular Roche-lobe radius of 5.04 solar radii at that period. Under standard Roche geometry, the visible giant would overflow even the largest lobe allowed by the inferred primary mass. The origin of the low-amplitude velocity signal remains unresolved. [Published SALT measurements](https://doi.org/10.3847/1538-4357/abc005) · [Roche-lobe approximation](https://adsabs.harvard.edu/pdf/1983ApJ...268..368E)

## Gaia signal and source identity

The catalog period is 1.944415 ± 0.000103 days, semi-amplitude 2.573 ± 0.372 km/s and systemic velocity +356.760 ± 0.230 km/s. The catalog orbit gives χ² = 8.78 against 35.62 for a constant in 32 nonblended Gaia epochs. Thinning to 24 time groups gives 6.50 against 31.99. In a blind sinusoidal search from 0.3 to 100 days, the best peak is at 1.944394 days. Longer and shorter aliases remain viable because the velocity sampling is sparse.

The independently published RAVE velocity is +352.44 ± 1.56 km/s. Two LAMOST visits give +353.08 ± 3.17 and +357.03 ± 1.18 km/s and support low surface gravity. The 2018 medium-resolution spectrum yields +357.8 to +361.7 km/s from Hα and the three Mg I b absorption lines. The direct line positions contradict a separate atmospheric pipeline's −15.96 km/s result for the same co-add. The ground velocities verify the stellar identification and extreme systemic motion, while their cadence leaves the 1.94-day modulation unverified independently.

## Radius test

SALT high-resolution spectroscopy gives an effective temperature of 5,260 K, log g = 2.75 in cgs units and [Fe/H] = −1.34. Combining these with the 2MASS Ks flux and Gaia DR4 parallax gives 6.37 solar radii and 0.83 solar masses at zero reddening. The J and H estimates agree within 0.15 solar radii. At this inferred mass the primary Roche lobe is at most 5.04 solar radii for a circular 1.944415-day orbit, for any companion mass. The older DR3 distance gives 5.74 solar radii against a 4.70 solar-radii bound using the same SALT and 2MASS inputs. [MARCS bolometric corrections](https://arxiv.org/abs/1806.01953)

| Stellar inputs | Stellar radius in solar radii | Maximum circular Roche radius in solar radii |
| --- | ---: | ---: |
| SALT and 2MASS with DR4 distance | 6.37 | 5.04 |
| SALT and 2MASS with DR3 distance | 5.74 | 4.70 |
| DR4 XP FLAME lower radius and upper mass percentiles | 5.99 | 5.44 |
| DR4 RVS FLAME lower radius and upper mass percentiles | 5.86 | 5.10 |

The Roche bound is `R_L1 ≤ (0.49/0.60) × [G M1 P² / (4π²)]^(1/3)`. An analytic bound and a numerical sweep of mass ratios agree. FLAME and the near-infrared calculation share the Gaia distance. The FLAME table entries pair marginal radius and mass percentiles and do not imply a joint exclusion probability. The older DR3 FLAME estimate of 2.13 solar masses and 5.24 solar radii would allow detachment. SALT spectroscopy, the near-infrared flux and the two DR4 estimates favor a larger, lower-mass primary.

## Prior work and limits

The r-II classification, high systemic velocity and Gaia orbital solution are published. Searches under the Gaia, RAVE, 2MASS, UCAC2, LAMOST and TIC aliases and in the SkyDex public findings snapshot found no prior comparison between the reported period and the giant's radius as of 10 December 2026. Two TESS sectors show no repeatable modulation at the catalog period, half or twice that period. Sparse-sampling aliases, stellar surface velocities, a blended tracer and interaction remain plausible explanations. [SALT study](https://doi.org/10.3847/1538-4357/abc005) · [Gaia SB1 methods](https://arxiv.org/abs/2612.07386)

## Confidence and open questions

The exclusion depends on the adopted visible-star mass and radius and a detached Roche geometry. The process behind the short RVS period is unresolved.

## Reproduce

Use Gaia DR4 epoch RVS and parallax, published SALT atmospheric parameters and identified 2MASS photometry. Reconstruct the stellar radius and maximize the circular Roche-lobe radius over mass ratios at the published period. Use separate LAMOST spectra to check the identity and high systemic velocity.

The attached tables record the derived measurements and comparisons.
