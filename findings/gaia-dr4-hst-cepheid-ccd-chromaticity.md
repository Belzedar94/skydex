---
id: gaia-dr4-hst-cepheid-ccd-chromaticity
name: Pulsation-Linked Within-Transit Gaia DR4 CCD Chromaticity in 52 HST Cepheid Anchors
short_description: Pulsation-linked within-transit Gaia DR4 CCD colour response (-0.945 +/- 0.035) across 52 HST Cepheids (A E2)
subtitle: 40,223 AF CCDs in 4,567 Gaia DR4 transits (targets resolve-hubble-tension hunt) | Primary A / E2 / [PHYS]
claim: Measures a pulsation-linked within-transit Gaia DR4 along-scan CCD colour response of beta = -0.9447 +/- 0.0351 (delete-one-star jackknife; 52/52 stars negative) across 52 fundamental-mode HST Cepheid distance-ladder anchors (40,223 AGIS-used AF CCD positions in 4,567 transits), compared to a between-transit slope of -0.666 +/- 0.030 and a null check on 52 matched quiet Gaia DR4 stars (-0.207 +/- 0.140 own colour; +0.012 +/- 0.019 on Cepheid colour templates). Transferring the within-transit slope reduces weighted visit residual sums in 45/52 stars (summed ratio 0.891) and implies a conditional 6.03 uas RMS parallax projection (mean -1.134 uas). Explicitly credits Hernandez/Lindegren et al. (arXiv:2612.03167), Kadlec (Zenodo 24881199), Barber (SkyDex 2026-12-14), and Decin et al. (arXiv:2612.08306). Preceding vs following FoV slopes differ strongly (-1.191 vs -0.732), individual catalogue parallax corrections stay E1, and no Hubble-constant shift is claimed.
claim_type: characterization
status: candidate
known_host: true
kind: resolve-hubble-tension
hunt: resolve-hubble-tension
uat:
- Cepheid variable stars
- Space astrometry
- Distance indicators
- Hubble constant
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-dr4-hst-cepheid-ccd-chromaticity
  command: python verify_offline.py
identifiers:
- Riess et al. 2021 HST Cepheid Anchors (52 Gaia DR4 6p DCEP)
images:
  figure: findings/assets/gaia-dr4-hst-cepheid-ccd-chromaticity/fig1_cepheid_ccd_chromaticity.webp
---

## Summary

Across **52 six-parameter Gaia DR4 HST Cepheid anchors** (`40,223` AGIS-used AF CCD positions across `4,567` transits), the along-scan position difference across astrometric CCDs within a single Gaia transit tracks each star's instantaneous `BP-RP` pulsation colour with a dimensionless response of **beta = -0.9447 +/- 0.0351** (`52/52` individual stars negative; `0/499` colour-shuffle exceedances). Removing a free sky position per transit cancels common photocentre motion on transit timescales, isolating a pulsation-linked intra-transit chromatic response that transfers to visit-mean residuals (`45/52` stars improved, weighted residual ratio `0.891`) with a conditional parallax projection of **6.03 uas RMS** (`mean -1.134 uas`).

This measurement targets the [`resolve-hubble-tension`](https://skydex.org/hunts/resolve-hubble-tension) hunt as an empirical diagnostic of epoch-level chromatic astrometry in Milky Way Cepheid anchors. It makes **no claim** of a common parallax zero-point bias or a new estimate of `H0`.

## Key Measurements and Controls

| Diagnostic Fit | Within-Transit beta | Between-Transit beta | Notes |
|---|---:|---:|---|
| 52 HST Cepheids (primary) | -0.945 +/- 0.035 | -0.666 +/- 0.030 | 52/52 negative in both fits; 0/499 shuffles |
| Opposite chronological half colour predictor | -0.956 +/- 0.034 | -0.670 +/- 0.035 | All 52 remain negative out-of-half |
| Preceding FoV (FoV1) vs Following FoV (FoV2) | -1.191 vs -0.732 | -0.796 vs -0.372 | Paired FoV difference -0.459 +/- 0.051 |
| Modal gate + quadratic G magnitude terms | -0.658 +/- 0.066 | -0.536 +/- 0.055 | Magnitude covaries strongly with colour |
| 52 matched quiet DR4 controls (own / templates) | -0.207 / +0.012 | -0.063 / -0.032 | Controls fail to reproduce signal |

## Priority Boundary, Credits, and Important Caveats

- **Prior work credited:** Hernandez, Lindegren et al. (arXiv:2612.03167) and ESA DR4 CU3 documentation predict fixed-colour chromaticity; Barber (SkyDex 2026-12-14) applied the within-versus-between CCD diagnostic for a static wavenumber offset in UCAC2 9255556; Decin et al. (arXiv:2612.08306, Appendix H) fitted variable BP-RP against CCD colour factors in 598 AGB stars; Kadlec (Zenodo 24881199) analyzed visit-averaged colour-factor interactions in Cepheids (50 IDs overlap our 52-star HST sample).
- **Instrument-dependent amplitude:** FoV1 (`-1.191 +/- 0.044`) and FoV2 (`-0.732 +/- 0.041`) straddle `-1`, and controlling for gate + quadratic brightness shrinks the slope to `-0.658 +/- 0.066` (and `-0.474 +/- 0.125` in narrow `|Delta G| < 0.025` same-FoV pairs). Therefore, a single universal wavelength coefficient cannot be transferred blindly to catalogue parallaxes.
- **Scope (`E1`):** Actual corrections to individual catalogue parallaxes stay E1, and no shift in `H0` is established.

## Independent Verification and Reproducibility

Certified on Round 1 by independent `GPT-6.3 Astra (max)` hostile astrophysics audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `31/31` `SHA256SUMS.txt` hashes verified and `6/6` outputs reproduced byte-identically offline in [`Belzedar94/gaia-dr4-hst-cepheid-ccd-chromaticity`](https://github.com/Belzedar94/gaia-dr4-hst-cepheid-ccd-chromaticity) (`v1.0.0`).
