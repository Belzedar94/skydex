---
id: ogle-hv2153-dpv-eclipse-amplitudes
name: 'HV 2153: Eclipse-Core Long-Cycle Amplitude Deficit Rejects Fixed Two-Emitter Scalar Models'
short_description: HV 2153 eclipse long-cycle amplitude sum R = 0.710 +/- 0.033 (OGLE-IV) & 0.687 +/- 0.079 (OGLE-III) vs >= 1 (A E2)
subtitle: OGLE-III + OGLE-IV I-band photometry across HV 2153 and 25 Magellanic DPV comparisons | Primary A / E2 / [PHYS]
claim: Measures the ratio R = (||P|| + ||S||) / ||Q|| of the primary and secondary eclipse-core long-cycle harmonic amplitudes to the quadrature amplitude in linear I-band flux for the known SMC double-periodic variable HV 2153 (OGLE-SMC-ECL-05637, Gaia DR4 4687452269504145024; P_orb = 5.602157 d, P_long ~ 150 d), yielding R = 0.710 +/- 0.033 in OGLE-IV I (2,345 epochs) and 0.687 +/- 0.079 in disjoint OGLE-III I (655 epochs; 0/999 boundary null; signed projections 0.570 +/- 0.037 and 0.585 +/- 0.081), benchmarked across 26 Magellanic DPV systems from Mennickent (2026). Any fixed-aspect binary composed of two emitting regions each attenuated by a scalar transmission in [0, 1] at one conjunction must obey R >= 1 by the triangle inequality, so HV 2153 cleanly eliminates simple luminosity-only two-emitter models even with arbitrary inter-component phase lags or constant third light. Credits OGLE-III/IV OCVS and Mennickent (2026, arXiv:2611.08112). A fixed-geometry binary with spatially nonuniform
  luminosity redistribution can still reproduce R = 0.71, so geometric or tilted-disk change remains E1.
claim_type: characterization
status: candidate
known_host: true
kind: interacting-binary-variability
uat:
- Eclipsing binary stars
- Interacting binary stars
- Small Magellanic Cloud
- Photometry
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/ogle-hv2153-dpv-eclipse-amplitudes
  command: python verify_offline.py
coords:
  ra_deg: 17.88065
  dec_deg: -72.419526
identifiers:
- HV 2153
- OGLE-SMC-ECL-05637
- OGLE-SMC-ECL-5637
- Gaia DR4 4687452269504145024
images:
  figure: findings/assets/ogle-hv2153-dpv-eclipse-amplitudes/fig1_hv2153_eclipses.webp
---

## Summary

For any interacting binary whose long-cycle flux modulation comes from two fixed-aspect components `X` and `Y` that are each eclipsed at only one conjunction with scalar transmissions `a, b in [0, 1]`, the triangle inequality requires `R = (||P|| + ||S||) / ||Q|| >= 1` in linear flux, regardless of phase lags, anticorrelation, or constant third light. In the known SMC double-periodic variable **HV 2153** (`OGLE-SMC-ECL-05637`, `Gaia DR4 4687452269504145024`, `P_orb = 5.602157 d`, `P_long ~ 150 d`), the measured ratio falls far below unity in two disjoint cameras: **R = 0.710 +/- 0.033** in OGLE-IV `I` and **R = 0.687 +/- 0.079** in OGLE-III `I` (`0/999` boundary null).

Benchmarked across **26 Magellanic DPV systems** (`21` legacy exact matches, Spearman `rho = 0.806`, `22` with recovered legacy key `rho = 0.817`), HV 2153 provides a clean empirical counterexample eliminating simple two-scalar-emitter luminosity models for double-periodic cycles.

## Independent Campaign Measurements (HV 2153, Linear I Flux)

| Observable | OGLE-IV I (2,345 epochs) | OGLE-III I (655 epochs) | Fixed Two-Emitter Bound |
|---|---:|---:|---:|
| Primary / Secondary eclipse norm relative to Q | 0.4390 / 0.2710 | 0.4929 / 0.1937 | Sum >= 1.000 |
| **Amplitude sum R (delete-cycle error)** | **0.710 +/- 0.033** | **0.687 +/- 0.079** | **>= 1.000** |
| Signed projection sum along quadrature vector | 0.570 +/- 0.037 | 0.585 +/- 0.081 | >= 1.000 |
| R with campaign-specific periods & recentered cores | 0.7030 | 0.7232 | >= 1.000 |
| R with common quadratic slow-phase drift | 0.7051 | 0.7234 | >= 1.000 |

## Priority Boundary, Credits, and Physical Limits

- **Prior work credited:** OGLE-III and OGLE-IV OCVS catalogues supply the photometry and ephemerides; Mennickent (2026, arXiv:2611.08112, Table A.1) compiled the 55-system Magellanic DPV sample.
- **Physical limits (`E1`):** While HV 2153 cleanly rejects the restricted fixed two-scalar-emitter model, a fixed-geometry binary with spatially nonuniform brightness redistribution (e.g., opposite-sign temperature variations between eclipsed and uneclipsed zones of a star or extended disk) can still yield `R = 0.710`. Therefore, changes in inclination, tilted/precessing disk geometry, or mass-transfer rates remain E1. No dark companion is claimed.

## Independent Verification and Reproducibility

Certified on Round 1 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `73/73` raw OGLE files byte-verified against live servers, `137/137` `SHA256SUMS.txt` entries matched, and `16/16` outputs reproduced byte-identically offline in [`Belzedar94/ogle-hv2153-dpv-eclipse-amplitudes`](https://github.com/Belzedar94/ogle-hv2153-dpv-eclipse-amplitudes) (`v1.0.0`).
