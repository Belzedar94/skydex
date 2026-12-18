---
id: tess-gaia-bh4-two-day-aperture-wave
name: 'Gaia BH4 TESS Aperture: Recurrent Asymmetric 2.004-Day Contaminating Waveform'
short_description: Recurrent asymmetric 2.00401 d wave (R < -0.21) in TESS S11/37/38/64 aperture of Gaia BH4 (A E2)
subtitle: TESS FFI S11, S37, S38, S64 (19,081 cadences; ellipsoidal & self-lensing hunts) | Primary A / E2 / [PHYS]
claim: Measures a recurrent asymmetric ~2.004011 +/- 0.001395 d waveform across TESS FFI sectors 11, 37, 38, and 64 (19,081 retained cadences) inside the aperture containing Gaia BH4 (TIC 245342563, Gaia DR4 6081751760764752640, RA 199.560751 deg, Dec -49.645904 deg). In all four sectors the signed harmonic ratio R is negative (-0.244 +/- 0.042, -0.280 +/- 0.029, -0.213 +/- 0.017, and -0.225 +/- 0.037 at 1.9 px; -0.202 to -0.280 at 1.45 px; 0/1,999 block-sign-flip null), meaning the trough is consistently deeper than the crest. In both 2021 sectors the extra fundamental exceeds the orbital double wave, and omitting f and 2f shifts fitted orbital vectors by up to 0.92 e/s (fundamental) and 0.78 e/s (2f). Directly quantifies a photometric contaminant relevant to Tharindu Jayasinghe's ellipsoidal-compact-companions and self-lensing-bh-tess hunts (self-lensing conjunction pulse null at +0.112 +/- 0.118 e/s). Sector 38 signed 2f localization permits blending from the 7.48 arcsec neighbor Gaia
  DR4 6081751756466928000 (Q = 0.604), and ASAS-SN 2-day aliases keep ground association and unique-star attribution at E1.
claim_type: characterization
status: candidate
known_host: true
kind: ellipsoidal-compact-companions
hunt: ellipsoidal-compact-companions
uat:
- Stellar mass black holes
- Binary stars
- Photometry
- Time series analysis
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/tess-gaia-bh4-two-day-aperture-wave
  command: python verify_offline.py
coords:
  ra_deg: 199.560751
  dec_deg: -49.645904
identifiers:
- Gaia BH4
- TIC 245342563
- Gaia DR4 6081751760764752640
- Gaia DR4 6081751756466928000
images:
  figure: findings/assets/tess-gaia-bh4-two-day-aperture-wave/fig1_gaia_bh4_two_day_wave.webp
---

## Summary

Across TESS full-frame image sectors **11, 37, 38, and 64** (`19,081` retained cadences), the photometric aperture containing the known dormant black-hole binary **Gaia BH4** (`TIC 245342563`, `Gaia DR4 6081751760764752640`) exhibits a recurrent, asymmetric secondary waveform at conditional period **2.004011 +/- 0.001395 d** (fitted on `S37+S38`, `6,915` cadences). All four sectors show a strongly negative signed harmonic ratio `R` (`-0.213` to `-0.280`, deeper trough than crest; `0/1,999` block-sign-flip null), and in both 2021 sectors the extra fundamental exceeds the orbital ellipsoidal double wave.

This measurement directly characterizes a contaminating photometric timescale relevant to both of Tharindu Jayasinghe's compact-companion hunts ([`ellipsoidal-compact-companions`](https://skydex.org/hunts/ellipsoidal-compact-companions) and [`self-lensing-bh-tess`](https://skydex.org/hunts/self-lensing-bh-tess)): omitting `f` and `2f` shifts the fitted orbital fundamental by up to `0.92 e/s` (`S37`) and the `2f` double wave by up to `0.78 e/s` (`S11`), while a targeted conjunction pulse test over 97 conjunctions yields a clean null (**+0.112 +/- 0.118 e/s**).

## Key Measurements

| TESS Sector | Retained Cadences | R (1.9 px aperture) | R (1.45 px aperture) | Neighbor Q at f | Neighbor Q at signed 2f |
|---|---:|---:|---:|---:|---:|
| S11 | 965 | -0.244 +/- 0.042 | -0.202 | 23.09 | 2.43 |
| S37 | 3,222 | -0.280 +/- 0.029 | -0.280 | 29.71 | 8.32 |
| S38 | 3,693 | -0.213 +/- 0.017 | -0.210 | 37.43 | **0.604** |
| S64 | 11,201 | -0.225 +/- 0.037 | -0.273 | 4.67 | 1.46 |

At `f`, PRF fitting favors the Gaia BH4 orbital position over all `65` catalogued Gaia DR4 neighbors in every sector (`Q > 4.6`), whereas in `S38` the signed `2f` dip yields `Q = 0.604` relative to the `7.48 arcsec` neighbor `Gaia DR4 6081751756466928000` (`0.744` WCS, `1.008` `f`-registered).

## Priority Boundary and Physical Limits (`E1`)

- **Established baseline:** Gaia BH4 and its orbital modulation are established prior discoveries; this work documents the aperture-level two-day waveform and its impact on orbital parameter recovery.
- **Explicit caveats (`E1`):** Because of the `S38` `2f` neighbor ambiguity and ASAS-SN two-solar/two-sidereal-day aliases (`+1.238` / `+1.285`), assigning the signal uniquely to a single star, interpreting `2.004 d` as a precision stellar spin period, or claiming independent ground period confirmation all remain E1.

## Independent Verification and Reproducibility

Certified on Round 2 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `112/112` `SHA256SUMS.txt` entries matched and `31/31` outputs reproduced byte-identically offline in [`Belzedar94/tess-gaia-bh4-two-day-aperture-wave`](https://github.com/Belzedar94/tess-gaia-bh4-two-day-aperture-wave) (`v1.0.0`).
