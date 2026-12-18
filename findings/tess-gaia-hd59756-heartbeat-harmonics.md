---
id: tess-gaia-hd59756-heartbeat-harmonics
name: 'HD 59756: 24-Year Eccentric Optical Heartbeat and TESS Higher-Harmonic Evolution'
short_description: 24.23-yr optical periastron heartbeat and TESS A7-A8 harmonic shift (+2.664 +/- 0.306 ppt) in HD 59756 (A E2)
subtitle: ASAS-3 V + Gaia DR4 G/RVS + TESS S7/S34/S61/S88 (ellipsoidal-compact-companions hunt) | Primary A / E2 / [PHYS]
claim: Identifies a recurring optical periastron heartbeat spanning 24.23 years across ASAS-3 V, Gaia DR4 G, and four TESS sectors (S7, S34, S61, S88; 14 periastron passages) phase-locked to the eccentric Gaia DR4 SB1 radial-velocity orbit of the bright B1 II star HD 59756 (HIP 36459, TIC 112728215, Gaia DR4 5592935107537583488; joint P = 6.977002 +/- 0.000136 d, e = 0.2428 +/- 0.0072, K1 = 94.93 +/- 3.47 km/s, f(M) = 0.5646 M_sun; 0/499 phase-shift null). Between S7/S34 and S61/S88, the TESS semi-amplitude contrast at orbital harmonics 7 and 8 (A7 minus A8) shifts by +2.664 +/- 0.306 ppt in SAP (+2.560 +/- 0.376 ppt in independent cutout pixel photometry; 0/4,999 wild-bootstrap trials; six neighbor controls within -0.110 to +0.204 ppt). Credits Gaia DR4 NSS SB1 and spurious_signal, Green et al. (VizieR J/MNRAS/522/29), and Hawi (Zenodo 25208722). No secondary B-star spectrum is detected above 1.31 sigma across 24 tests, yet the nominal 11.80 M_sun companion / BH hypothesis, secular precession,
  and exact mode identity remain E1.
claim_type: characterization
status: candidate
known_host: true
kind: ellipsoidal-compact-companions
hunt: ellipsoidal-compact-companions
uat:
- Heartbeat stars
- Massive stars
- Spectroscopic binary stars
- Tidal interaction
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/tess-gaia-hd59756-heartbeat-harmonics
  command: python verify_offline.py
coords:
  ra_deg: 112.531007
  dec_deg: -32.344656
identifiers:
- HD 59756
- HIP 36459
- TIC 112728215
- Gaia DR4 5592935107537583488
images:
  figure: findings/assets/tess-gaia-hd59756-heartbeat-harmonics/fig1_hd59756_heartbeat_pulse.webp
---

## Summary

Combining **24.23 years** of ASAS-3 `V`, Gaia DR4 `G` (`108` visits) + `30` RVS spectra, and four TESS sectors (`S7, S34, S61, S88`) reveals a strong optical periastron heartbeat in the bright B1 II star **HD 59756** (`TIC 112728215`, `Gaia DR4 5592935107537583488`, joint `P = 6.977002 +/- 0.000136 d`, `e = 0.2428 +/- 0.0072`, `K1 = 94.93 +/- 3.47 km/s`; `0/499` phase-shift null). Between the early (`S7/S34`) and late (`S61/S88`) TESS epochs, the higher-harmonic semi-amplitude contrast `A7 - A8` (at `7/P` and `8/P`) shifts from `-2.087` to `+0.577 ppt`, a net change of **+2.664 +/- 0.306 ppt** in SAP (**+2.560 +/- 0.376 ppt** in direct pixel cutout photometry).

This result targets Tharindu Jayasinghe's [`ellipsoidal-compact-companions`](https://skydex.org/hunts/ellipsoidal-compact-companions) hunt as a bright, massive eccentric heartbeat binary with a high mass function (`f(M) = 0.5646 M_sun`) and an immediately testable quadrature spectroscopic baseline.

## Key Measurements

| TESS Sector | Joint Pulse Coeff (ppt) | A7 (ppt) | A8 (ppt) | SAP A7 - A8 (ppt) | Pixel A7 - A8 (ppt) |
|---|---:|---:|---:|---:|---:|
| S7 (2019) | 14.07 | 0.479 | 2.725 | -2.245 +/- 0.306 | -2.021 +/- 0.284 |
| S34 (2021) | 13.34 | 0.559 | 2.487 | -1.928 +/- 0.369 | -1.754 +/- 0.378 |
| S61 (2023) | 12.93 | 2.028 | 1.347 | +0.681 +/- 0.215 | +0.973 +/- 0.383 |
| S88 (2025) | 14.33 | 1.911 | 1.439 | +0.473 +/- 0.316 | +0.373 +/- 0.442 |

Six nearby same-CCD bright TIC controls span `-0.110` to `+0.204 ppt`, and `0/4,999` sign-flip wild-bootstrap trials exceed the observed shift across all 14 harmonic orders.

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Gaia DR4 NSS publishes the single-lined eccentric orbit (`30` RVs) and `spurious_signal` lists the `2/P` peak (`0.28669757 d^-1`); Green et al. (VizieR `J/MNRAS/522/29`, Table 2 row 2005041) ran an unselected `7.093 d` trial fit (score `0.000`); Hawi (Zenodo `25208722`, row 273965) lists a non-detected fixed-orbit astrometric check (`detected=False`, `clean=False`).
- **Limits (`E1`):** At GSP-Phot `M1 = 18.69 M_sun`, the nominal secondary mass (`11.80 M_sun`) predicts `18.55%` light at `858 nm` vs our largest template upper limit `17.85%` (a `0.70%` margin), so ordinary rapid-rotator / stripped / binary companions remain viable. Black-hole status, true apsidal precession, and exact asteroseismic mode identity stay E1.

## Independent Verification and Reproducibility

Certified on Round 1 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `124/124` `SHA256SUMS.txt` entries matched and `12/12` outputs reproduced byte-identically offline in [`Belzedar94/tess-gaia-hd59756-heartbeat-harmonics`](https://github.com/Belzedar94/tess-gaia-hd59756-heartbeat-harmonics) (`v1.0.0`).
