---
id: gaia-dr4-r136-post-dr3-runaway-expansion
name: 'R136 Runaways After Gaia DR3: Held-Out Post-DR3 Astrometric Expansion Test'
short_description: Post-DR3 Gaia DR4 AL astrometry reproduces 0.782 +/- 0.124 outward expansion across 37 earlier R136 runaways (A E2)
subtitle: 17,783 post-DR3 Gaia DR4 AL CCDs in 2,055 visits across 53 Stoop+2024 R136 runaways (galactic-centre-cluster-hvs) | Primary A / E2 / [PHYS]
claim: Tests the published Stoop et al. (2024) R136 massive-star runaway sample using strictly post-DR3 Gaia DR4 epoch astrometry (JD > 2457903; 17,783 AGIS along-scan CCD positions in 2,055 late visits across 53 stars outside Mk 34 and VFTS 590). In the 37-star earlier-ejection cohort (12,640 late CCDs in 1,451 visits), the strictly held-out post-DR3 interval reproduces an outward radial expansion scale of 0.782 +/- 0.124 (delete-one-star jackknife, range 0.716 to 0.850; 33/37 positive outward; median outward speed 42.89 km/s; 0.930 +/- 0.080 on 33 quality-filtered stars and 1.017 +/- 0.047 on 12 stars with G < 15.5). The 16-star recent cohort yields 0.485 +/- 0.390 (0.096 +/- 0.194 omitting VFTS 830; 0.749 +/- 0.322 on 9 quality-filtered stars), leaving the cohort difference statistically unresolved (2,667/9,999 matched sign-flip nulls; injection recovery 0.998 +/- 0.251). Includes independent HST Platais et al. (2018) cross-checks (16 matches) and 42 ESO GIRAFFE heliocentric spectra of
  exploratory candidate VFTS 328 (He I 4387.93 masked median 309.490 km/s; cluster origin stays E1). Establishes neither a new hypervelocity star nor two separate ejection bursts.
claim_type: characterization
status: candidate
known_host: true
kind: galactic-centre-cluster-hvs
hunt: galactic-centre-cluster-hvs
uat:
- Runaway stars
- Young massive clusters
- Large Magellanic Cloud
- Space astrometry
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-dr4-r136-post-dr3-runaway-expansion
  command: python verify_offline.py
coords:
  ra_deg: 84.67665
  dec_deg: -69.10092
identifiers:
- R136
- NGC 2070
- 30 Doradus
- VFTS 830
- VFTS 328
images:
  figure: findings/assets/gaia-dr4-r136-post-dr3-runaway-expansion/fig1_r136_post_dr3_expansion.webp
---

## Summary

Testing **53 published R136 runaway candidates** from Stoop et al. (2024, *Nature*) using strictly **post-DR3 Gaia DR4 epoch astrometry** (`JD > 2457903`, after 2017 May 28; `17,783` AGIS along-scan CCD measurements in `2,055` late visits) directly checks time-separated outward expansion free of temporal overlap with the DR3 discovery interval. Across the **37-star earlier-ejection cohort** (`12,640` late CCDs in `1,451` visits), the post-DR3 motions reproduce **0.782 +/- 0.124** of the predicted radial velocity field (`33/37` positive outward, median outward speed `42.89 km/s`, delete-one-star range `0.716` to `0.850`; rising to `0.930 +/- 0.080` on 33 quality-filtered stars and `1.017 +/- 0.047` on 12 stars brighter than `G = 15.5`).

This held-out kinematic check bears on Josh Bloom's [`galactic-centre-cluster-hvs`](https://skydex.org/hunts/galactic-centre-cluster-hvs) ejection hunt by providing a time-separated proper-motion benchmark in R136, while showing that the **16-star recent cohort** (`0.485 +/- 0.390`, dropping to `0.096 +/- 0.194` without `VFTS 830`) requires star-by-star validation before constraining ejection-wave structure.

## Key Measurements

| Quantity | Earlier Cohort (37 stars) | Recent Cohort (16 stars) |
|---|---:|---:|
| Post-DR3 visits / accepted AL CCDs | 1,451 / 12,640 | 604 / 5,143 |
| **Post-DR3 radial slope +/- jackknife** | **0.782 +/- 0.124** | **0.485 +/- 0.390** |
| Reprocessed DR3-era DR4 interval | 0.966 +/- 0.050 | 0.780 +/- 0.184 |
| Full DR4 interval | 0.861 +/- 0.101 | 0.549 +/- 0.330 |
| Median outward speed (local reference) | 42.89 km/s | 6.95 km/s |
| Positive outward / > 27.6 km/s outward | 33/37 / 26/37 | 10/16 / 1/16 |

The `0.296` slope gap between cohorts is exceeded in `2,667/9,999` matched sign-flip null trials (injection recovery `0.998 +/- 0.251`), so the cohort difference remains unresolved.

## External Checks, Credits, and Limits

- **Prior work credited:** Stoop et al. (2024, *Nature* 634, 809) established the 55-star R136 runaway sample and MCMC ages; Platais et al. (2018, *AJ*) supply the HST proper motions (`16` matches within `0.10 arcsec`); Sana et al. (2022), Villasenor et al. (2021), and Lin et al. (2023) document exploratory comparison target `VFTS 328` (42 ESO GIRAFFE `SPECSYS=HELIOCEN` spectra yield He I 4387.93 masked median `309.490 km/s`, `310.417 km/s` unmasked, matching Sana et al.'s `310.3 +/- 3.2 km/s`).
- **Physical limits (`E1`):** This work certifies the held-out post-DR3 radial pattern in the 37 earlier targets (`A / E2 / [PHYS]`). It establishes neither a new hypervelocity star nor two separate ejection bursts, and the cluster origin of `VFTS 328` remains E1.

## Independent Verification and Reproducibility

Certified on Round 2 by independent `GPT-6.3 Astra (max)` hostile astrophysics audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `103/103` `SHA256SUMS.txt` entries matched, `171/171` motion-covariance rows verified, and `19/19` outputs reproduced byte-identically offline (`0 B` stderr) in [`Belzedar94/gaia-dr4-r136-post-dr3-runaway-expansion`](https://github.com/Belzedar94/gaia-dr4-r136-post-dr3-runaway-expansion) (`v1.0.0`).
