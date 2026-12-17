---
id: euclid-dr1-meerkat-fornax-41hi-clouds
name: "ESA Euclid DR1 & Blanco DECam Census of 41/44 MeerKAT Fornax HI Clouds"
short_description: "Target-blind Euclid DR1 + DECam census of 41 MeerKAT Fornax HI clouds: 0/31 unexplained hits and Cloud #41 ghost veto"
subtitle: "Extends Song Huang's hi-dark-galaxies hunt to interferometric MeerKAT Fornax clouds · Primary A · E2 · [NULL]"
claim: "Conducts a strictly pixel-isolated, target-blind optical counterpart census of 41/44 interferometrically localized MeerKAT Fornax Survey VI H I clouds (Kleiner et al. 2025, A&A 704, A350) using ESA Euclid DR1 (VIS, VIS-FLAG, MER+PHZ) and Blanco DECam LS-DR10 (g, r), paired with 41 genuinely fresh disjoint comparison fields. Across 31 target-blind eligible clouds (out of 41 Euclid-covered; N_eff = 16.77), weighted population stacks yield VIS 10 arcsec Z_emp = +0.494, VIS 5 arcsec +2.449, LS g +0.385, and LS r +0.479, with 1/31 raw joint VIS+r detections (Cloud #36, adjacent extended MER galaxy I_E = 20.52, phz = 0.21 at 4.47 arcsec; 0/31 unexplained conditional on the 6 arcsec neighbor rule; 0/30 on fresh skies) and MER catalog on/off excess p = 0.5808 (all) and p = 0.6458 (point-like >= 0.80, 95% UL <= 0.155/cloud). Conditional Sersic injection recovery on the 41 fresh delivered-BGSUB skies exceeds +6.0 sigma at M_VIS = -7.0 (r_e = 2 arcsec), -8.0 (4 arcsec), and -8.5 (8 arcsec). Multi-exposure VIS-FLAG bit 5 forensics across 4/4 long frames (3 quadrants, Obs 006091) prove Cloud #41's +30.08 sigma VIS-only patch is an optical ghost."
claim_type: null-result
status: candidate
kind: hi-dark-and-ultra-diffuse-galaxies
hunt: hi-dark-galaxies
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-17"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/euclid-dr1-meerkat-fornax-41hi-clouds"
coords:
  ra_deg: 53.8442
  dec_deg: -36.5792
identifiers:
  - "MFS VI Fornax 41 HI Clouds"
  - "MFS VI Cloud #41"
  - "MFS VI Cloud #36"
  - "Fornax Cluster"
images:
  figure: findings/assets/euclid-dr1-meerkat-fornax-41hi-clouds/fig1_fornax_blind_stack_fresh_sky.webp
  crosshair: false
  scale_label: "Target-blind Euclid DR1 VIS + DECam LS-DR10 population stacks across 31 eligible MeerKAT Fornax HI clouds vs 30 fresh disjoint comparison skies"
  cutout_label: "Population Null Stacks, Conditional Delivered-BGSUB Injection Recovery & MER Audit, and Cloud #41 Multi-Exposure Optical Ghost Veto"
  cutouts:
    - src: findings/assets/euclid-dr1-meerkat-fornax-41hi-clouds/fig1_fornax_blind_stack_fresh_sky.webp
      label: "Fornax MFS VI HI mass vs optical depth, target-blind weighted stacks across 31 eligible clouds (VIS 10 arcsec +0.494, g +0.385, r +0.479), and 30 fresh disjoint sky controls"
    - src: findings/assets/euclid-dr1-meerkat-fornax-41hi-clouds/fig2_fresh_sky_recovery_mer_audit.webp
      label: "Conditional delivered-BGSUB Sersic injection recovery on 41 fresh skies (+6.05 to +6.33 sigma at M_VIS = -7.0 to -8.5) and exact 64-bit MER catalog on/off spatial excess audit (p = 0.5808 all, p = 0.6458 point-like)"
    - src: findings/assets/euclid-dr1-meerkat-fornax-41hi-clouds/fig3_cloud41_ghost_veto_multiband.webp
      label: "Cloud #41 pipeline-flagged optical ghost veto: ESA VIS-FLAG bit 5 in 4/4 long frames across 3 quadrants of Obs 006091, matched 10-band VIS/DES/LS/NISP photometry (+30.08 sigma VIS-only), and matched fresh-sky peak-search calibration"
summary_rows:
  - label: sample & coverage
    value: "41/44 Euclid DR1 (31 eligible)"
    dim: "Kleiner et al. (2025) MeerKAT Fornax VI HI clouds; paired with 41 fresh disjoint comparison skies (30 eligible)"
  - label: population stacks
    value: "VIS +0.49s, g +0.39s, r +0.48s"
    dim: "0/31 unexplained joint VIS+r hits (1/31 raw at #36 near z_phot=0.21 MER galaxy; 0/30 fresh); MER p = 0.581 / 0.646"
  - label: injection recovery
    value: "M_VIS = -7.0 to -8.5 (> +6s)"
    dim: "Conditional on delivered ESA DR1 BGSUB mosaics (r_e = 2, 4, 8 arcsec); 31/31 individual recovery at M = -10.5"
  - label: Cloud #41 veto
    value: "VIS-FLAG bit 5 GHOST (4/4)"
    dim: "7,306/11,277 peak px flagged across 3 quadrants (Obs 006091); covariance-adjusted VIS vs DES r+i +12.32s"
  - label: archive & DOI
    value: "Zenodo 10.5281/zenodo.25318319"
    dim: "GitHub v1.0.0; offline-verifiable P2 bundle (295 files, 7/7 dual cold replay byte-exact, 5 Astra referee rounds)"
---

## Executive Summary (Astronomers)

We cross-match 41/44 interferometrically localized MeerKAT Fornax Survey VI H I clouds (Kleiner et al. 2025, A&A 704, A350) against ESA Euclid DR1 (VIS, VIS-FLAG, MER+PHZ) and Blanco DECam LS-DR10 (g, r), extending Song Huang's `hi-dark-galaxies` hunt into the Fornax cluster with a strictly pixel-isolated, target-blind selection pipeline and 41 genuinely fresh disjoint comparison fields. Across 31 clean clouds we find zero unexplained joint optical detections (VIS 10" Z_emp = +0.494, LS g = +0.385, LS r = +0.479; MER on/off p = 0.5808 all, p = 0.6458 point-like >= 0.80) with conditional delivered-BGSUB dwarf injection recovery exceeding +6 sigma at M_VIS = -7.0 to -8.5, and we expose a prominent +30.08 sigma VIS-only feature at Cloud #41 as a pipeline-flagged optical ghost across 4/4 long exposures.

## Plain-Language Summary

Deep radio observations with MeerKAT found 44 small clouds of cold hydrogen gas floating in the Fornax galaxy cluster with no obvious stars inside them. Using sharp new space images from the Euclid telescope alongside deep ground-based DECam images, we checked 41 of those clouds (and 41 empty patches of nearby sky) to see whether ultra-faint hidden dwarf galaxies were lurking inside them. None of the 31 clean clouds showed an unexplained hidden galaxy, our simulations confirmed we would have spotted faint dwarfs down to tens of thousands of solar luminosities in the delivered mosaics, and the one bright optical patch at Cloud #41 turned out to be an optical ghost reflection flagged inside Euclid's own camera exposures.

## 1. Introduction and Hunt Alignment

Optically dark H I clouds in galaxy clusters can represent either tidally/ram-pressure stripped gas debris or extreme low-surface-brightness dwarf galaxies and starless dark-matter halos. Kleiner et al. (2025, MFS VI) cataloged 44 isolated H I clouds in Fornax (`log(M_HI/M_sun) = 5.7-7.0` at `D = 20.0 Mpc`) and reported VST FDS optical non-detections (`M_r = -11.7` dwarf completeness). Here we extend Song Huang's official SkyDex hunt *Optically dark galaxies and starless HI halos* (`hi-dark-galaxies`, which highlights ALFALFA, FASHI, and WALLABY) to interferometrically localized MeerKAT clouds using ESA Euclid DR1 space-based imaging and Blanco DECam photometry.

## 2. Data and Target-Blind Methodology

Of the 44 MFS VI clouds, 41 lie inside ESA Euclid DR1 (`#3`, `#4`, and `#9` fall outside). To eliminate target-peeking bias, every sky plane, source mask, off-source error, and eligibility cut strictly zero-isolates the entire `r <= 10"` central aperture (`0.0` bit-exact delta when negating all central target pixels). Exogenous cuts exclude Cloud `#41` (ESA `VIS-FLAG` bit 5 GHOST inside `10"`), `#22` and `#38` (Gaia DR3 `G < 20.0` foreground stars inside `10"`), and 7 high-noise/masked halo fields (`#2, #10, #19, #23, #28, #30, #42`), leaving **31/41 eligible science clouds** (`N_eff = 16.77` at `10"`).

We apply the exact same pipeline to **41 genuinely fresh disjoint comparison fields** (`>= 101.5"` clear of all 44 clouds, all earlier trial pools, and each other), retaining **30/41 eligible fresh skies**. All 11,351 MER+PHZ catalog rows (`5,653` science + `5,698` fresh sky) carry exact 64-bit signed-integer `object_id` keys verified against live ESA TAP and Euclid DR1 Eq. 10.

## 3. Results

### 3.1 Population Null and Two-Sided Excursion Inventory

Across the 31 eligible clouds, weighted inverse-variance stacks show no statistically significant counterpart population:
- **Euclid VIS `10"`:** `Z_emp = +0.494` (`Z_prop = +0.884`, refitted leave-one-out `[+0.083, +0.848]`)
- **Euclid VIS `5"`:** `Z_emp = +2.449`
- **Blanco DECam LS-DR10 `g` `10"`:** `Z_emp = +0.385`
- **Blanco DECam LS-DR10 `r` `10"`:** `Z_emp = +0.479`

A complete two-sided `|Z| >= 3` inventory across all four primary metrics logs 5 science excursions (`#5`, `#8`, `#21`, `#27`, `#36`) and 3 fresh-sky excursions (`F02`, `F12`, `F40`). Only **1/31** clouds (`#36`) satisfies a raw positive joint `VIS 10" & r 10" >= 3` criterion, and it lies `4.47"` from an extended MER background galaxy (`object_id = -537973019362021044`, `I_E = 20.524`, `phz_median = 0.21`), giving **`0/31` unexplained joint detections** conditional on the `6"` MER neighbor rule (`0/30` on fresh skies). Uninjected fresh skies read `VIS 10" = -4.099`, `LS g = +0.558`, and `LS r = -0.257`, directly illustrating real blank-sky background-structure variance in delivered MER `25.6"` background-subtracted mosaics.

### 3.2 Conditional Delivered-BGSUB Injection Recovery and MER Audit

Injecting exponential (`n = 1.0`, plus `n = 0.5, 1.5` and `0.25"` PSF checks) Sersic dwarfs directly into the 41 fresh delivered-BGSUB skies and rerunning full dynamic selection recovers centered stacks at:
- `r_e = 2.0"` (`5"` aperture), `M_VIS = -7.0` (`mu_0 = 26.91` for `n = 1`): `Z_emp = +6.05` (`439/491` finite-pool resamples `>= 3`)
- `r_e = 4.0"` (`10"` aperture), `M_VIS = -8.0` (`mu_0 = 27.41`): `Z_emp = +6.33` (`469/491`)
- `r_e = 8.0"` (`10"` aperture), `M_VIS = -8.5` (`mu_0 = 28.42`): `Z_emp = +6.22` (`474/497`)

At a `5.0"` positional offset, `r_e = 4"` (`+4.18`) and `8"` (`+3.35`) remain recovered, while compact `r_e = 2"` placed on the `5"` aperture rim drops to `+1.16` (explicitly documented offset limitation). Bright `M = -10.5` dwarfs injected across all 41 science fields achieve `31/31` retention and `31/31` individual detection.

In the MER catalog-only spatial excess test (`22.0 <= I_E <= 26.5`, `< 10"` on vs `18"-32"` off; intrinsic GC and equal-completeness claims explicitly withheld), we find **123 on vs 875 off** (`125.0` expected, exact one-sided binomial `p = 0.5808`, Poisson 95% UL `<= 0.761 / cloud`) for all sources and **2 on vs 15 off** (`2.143` expected, `p = 0.6458`, 95% UL `<= 0.155 / cloud`) for `point_like_prob >= 0.80`.

### 3.3 Cloud #41 Optical Ghost Veto

Cloud `#41` exhibits a striking `mu_6" = 26.57 mag arcsec^-2` (`+30.08 sigma` peak-refit VIS flux, `+9680 +/- 322 nJy`) diffuse patch offset `7.49"` from its HI center that is completely absent in DES `g, r, i, z`, LS-DR10 `g, r`, and Euclid NISP `Y, J, H` (covariance-adjusted steady flat-`f_nu` `VIS vs DES r+i` contrast `+12.32 sigma`). Direct pixel inspection of ESA `VIS-FLAG` bit 5 (`GHOST`) proves `7,306/11,277` pixels inside `6"` of the peak (`6,937/31,417` inside `10"` of the HI center, vs `0/80,396` in the `12"-20"` mosaic annulus and `0` inside `10"` for all other 40 clouds) are flagged as an optical ghost across **4/4 long exposures (`560.52 s`)** spanning three detector quadrants (`6-2.E`, `5-2.H`, `5-2.G`) of single-visit Observation `006091` (`2025-01-28 UTC`). Running the exact same peak-search procedure across all 41 fresh skies (`625 x 625` vs `626 x 625` for `#41`) yields `7/41` (`4/30` eligible) fields exceeding `+30.08 sigma`.

## 4. Discussion and Reproducibility

Imaging alone cannot distinguish stripped H I gas, genuinely starless halos, and ultra-faint stellar systems below the delivered Euclid DR1 background-subtraction transfer function (upstream coaddition and NoiseChisel background modeling are not rerun). Within that calibrated scope, this census rules out bright and intermediate-luminosity hidden optical counterparts across 31 clean MeerKAT Fornax clouds and provides a concrete observational warning against unvetted Euclid VIS-only diffuse-galaxy candidates.

All 295 raw FITS/catalog/receipt files and zero-network verification code (`verify_offline.py`, dual minimal input-only cold replay `7/7` byte-exact, `0 B` stderr) are permanently archived at:
- **Zenodo DOI:** https://doi.org/10.5281/zenodo.25318319 (Concept DOI: https://doi.org/10.5281/zenodo.25318318)
- **GitHub Release (`v1.0.0`):** https://github.com/Belzedar94/euclid-dr1-meerkat-fornax-41hi-clouds/releases/tag/v1.0.0
