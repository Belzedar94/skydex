---
id: gaia-ztf-j0526-5934-moderate-chirp
name: 'ZTF J0526+5934: Moderate Apparent Orbital Chirp Over 11.07 Years of Gaia + ZTF Timing'
short_description: Apparent orbital Pdot = (-7.001 +/- 0.474)e-12 s/s in ZTF J0526+5934 over 11.07 yr with 2027 test (A E2)
subtitle: Gaia DR4 G (93) + ZTF g/r (1,032) + TESS S59/73/86 check | Primary A / E2 / [PHYS]
claim: Measures an apparent orbital period derivative of Pdot = (-7.001 +/- 0.474) x 10^-12 s/s (-0.221 ms/yr; day-clustered sandwich error across 609 day groups; 12-season delete-one jackknife scale 0.926 x 10^-12 s/s) in the known detached LISA verification compact binary ZTF J0526+5934 (TMTS J05261043+5934451, Gaia DR4 282679289838317184) across 11.07 years of Gaia DR4 G (93 visits) and ZTF g/r (1,032 exposures) photometry. A constant-period clock is disfavored by Delta chi2 = 184.93 (0/199 matched null trials), and three retrospective TESS sectors (S59, S73, S86) match with chi2 = 2.82. Explicitly credits Kosakowski et al. (2023 v1/v2) and Lin et al. Allowing a relative ZTF-to-Gaia phase drift shifts Pdot to -3.96 +/- 1.34 x 10^-12 s/s, and a 15-yr circular light-travel-time model (47.1 s semiamplitude) fits with intrinsic Pdot = 0, so unique GR attribution stays E1 while yielding a falsifiable early-2027 second-harmonic minimum forecast (2027 Jan 31 BJD 2461436.503066 +/- 8.8 s vs +121.5
  s constant).
claim_type: characterization
status: candidate
known_host: true
kind: compact-binary-timing
uat:
- White dwarf stars
- Compact binary stars
- Gravitational wave sources
- Timing variation methods
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-ztf-j0526-5934-moderate-chirp
  command: python verify_offline.py
coords:
  ra_deg: 81.543403
  dec_deg: 59.579252
identifiers:
- ZTF J0526+5934
- TMTS J05261043+5934451
- Gaia DR4 282679289838317184
images:
  figure: findings/assets/gaia-ztf-j0526-5934-moderate-chirp/fig1_j0526_moderate_chirp.webp
---

## Summary

Combining **11.07 years** of Gaia DR4 `G` (`93` visits) and ZTF `g/r` (`1,032` exposures) photometry for the known detached compact binary and LISA verification source **ZTF J0526+5934** (`TMTS J05261043+5934451`, `Gaia DR4 282679289838317184`) yields an apparent ellipsoidal period derivative of **Pdot = (-7.001 +/- 0.474) x 10^-12 s/s** (`-0.221 ms/yr`, day-clustered across `609` day groups; `12`-season jackknife scale `0.926 x 10^-12 s/s`). A constant-period clock costs `Delta chi2 = 184.93` (`0/199` matched null trials), and three retrospective TESS sectors (`S59, S73, S86`) agree with `chi2 = 2.82`.

Whereas the accepted peer-reviewed characterization (Kosakowski et al. 2023 v2) deferred a timing-rate measurement and predicted `-8.25 +/- 2.88` (GR) or `-8.66 +/- 3.03` (GR + tides) in units of `10^-12 s/s`, this joint Gaia + ZTF ephemeris yields a concrete, falsifiable early-2027 second-harmonic minimum forecast separating the quadratic chirp from both constant-period and light-travel-time rivals by `48 to 128 seconds`.

## Key Sensitivity Tests and 2027 Forecast

| Model / Sensitivity Check | D = Pdot / 10^-12 (s/s) | Notes |
|---|---:|---|
| Primary quadratic ephemeris (stable phase) | -7.001 +/- 0.474 | 12-season jackknife 0.926; omit-one range -7.56 to -6.31 |
| ESA calibrated Gaia errors / 809 bit-7-clear AF CCDs | -7.013 / -6.634 | Survives PhotPipe bit-7 removal (+/- 0.513) |
| Allow ZTF phase drift relative to Gaia | -3.96 +/- 1.34 | Drift -12.45 +/- 5.56 s/yr (Delta chi2 = -4.76) |
| 15-yr circular LTT rival (47.10 s semiamplitude) | 0.00 (intrinsic) | Fits with Delta chi2 = -3.26 (degeneracy check) |

**Prospective 2027 second-harmonic minimum forecast** (modulo `615.19 s`, fit covariance only):
- **2027 Jan 31:** `BJD(TDB) 2461436.503066 +/- 8.8 s` (`+121.5 s` later for constant clock; `+48.1 s` later for 15-yr LTT with `D = 0`).
- **2027 Mar 31:** `BJD(TDB) 2461495.501174 +/- 9.2 s` (`+128.1 s` later for constant clock; `+54.0 s` later for 15-yr LTT with `D = 0`).

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Kosakowski et al. (2023, arXiv:2307.00645 v1/v2) and Lin et al. discovered and characterized the system, with v1 reporting provisional `-11.6` to `-14` values (`Delta chi2 = 87.8 to 202.7` in our 11.07-yr fit) that v2 withdrew in favor of theoretical GR predictions.
- **Physical limits (`E1`):** Because relative instrumental phase drift and a 15-yr light-travel-time orbit remain statistically viable, attributing the full `-7.00 x 10^-12 s/s` curvature uniquely to intrinsic gravitational-wave inspiral stays E1. No SkyDex hunt credit is claimed.

## Independent Verification and Reproducibility

Certified on Round 2 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `55/55` `SHA256SUMS.txt` entries matched and `13/13` outputs reproduced byte-identically offline in [`Belzedar94/gaia-ztf-j0526-5934-moderate-chirp`](https://github.com/Belzedar94/gaia-ztf-j0526-5934-moderate-chirp) (`v1.0.0`).
