---
id: abell370-giant-arc-variable-sources-jwst
name: "Abell 370 Giant Arcs: Four Unreported JWST Variable Sources Beyond the Dragon Arc (A370-S21-K1, S3-C1, S5-C1, S21-C2)"
short_description: "Four unreported JWST variable sources on Abell 370 giant arcs (K1 recurrent A.E2, S3-C1 fade A.E2, 2 E1 candidates)"
subtitle: "A . E2 . [OBJ] (K1 +47% F356W +13.9s recurrent & S3-C1 fade; S5-C1 & S21-C2 B . E1; blind GO 7345 predictions sealed) | Certified"
claim: "From 8 public JWST NIRCam programs (PIDs 1208, 3538, 2883, 5324, 5890, 9371, 7345 o101, and 6882) with field-source 2D registration (72/72 pairs applied) and empirical on-arc control calibration, we report four previously unreported variable sources projected onto three gravitationally lensed giant arcs outside the Dragon Arc in Abell 370 (Systems 21, 5, and 3; z_arc = 1.2567 to 1.9553), explicitly crediting Meena+2023 (arXiv:2211.01402, same System 21 arc, 2.24 arcsec from K1 and 1.02 arcsec from C2), Fudamoto+2025, arXiv:2604.22702, and SkyDex A370b (PR #5237, 152.3 arcsec SE), with zero prior reports found across VizieR, SIMBAD, SkyDex, and arXiv as of 2026-12-31 UTC. Flagship A370-S21-K1 (RA 39.966652, Dec -1.584663; A . E2 . [OBJ]) is an unresolved red source (FWHM 0.0827 arcsec matching N=3 reference stars; EE-corrected T_eff = 3182 +/- 105 K at z_arc = 1.2567, broken-power-law turnover rival not excluded, HST BUFFALO null +0.53 sigma) that brightened by +29.75 +/- 2.14 nJy (+13.9 sigma on-arc) in F356W, +26.4 +/- 3.5 nJy (+7.5 sigma) in F277W, and +14.17 +/- 2.14 nJy (+6.6 sigma) in F200W from 2022-12 to 2025-12, was also brighter in 2023-12 (PID 3538 o016 +3.6s and o015 +5.0s) and 2024-09 (F356W +5.3s, F200W null +1.0s), showed a 2024-12 blue dip (F150W -3.3s), and partially faded on 2026-01-27 (remaining 4-red-band fraction 0.486 +/- 0.151, 3.4s below peak, driven by F356W; other 3 red bands 0.733 +/- 0.209, 1.3s). A370-S3-C1 (RA 39.967732, Dec -1.565982; A . E2 . [OBJ]) faded by 2025-12 (F356W -13.5 +/- 3.0 nJy, -4.5s; 25-12 vs 24-12 -6.3s). Single-visit bright sources A370-S5-C1 (RA 39.969428, Dec -1.589107; F356W -19.8 nJy, -5.7s) and A370-S21-C2 (RA 39.966952, Dec -1.584822; F356W -10.8 nJy, -5.1s; documented borderline F277W exception -4.91) are graded B . E1 . [OBJ] (supernovae not excluded). All stellar, lensing, and host-redshift interpretations remain candidates pending spectroscopy and formal lens modeling. Pre-registered blind predictions for exclusive JWST GO 7345 o102 (2027-01-01 06:33 UTC), o103, and decisive deep o104 (2027-01-28) are archived alongside the bundle. Independently audited across 3 rounds by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (8/8 exact parity, 7/7 dual cold replays)."
claim_type: detection
status: candidate
known_host: true
kind: lensed-arc-variable-candidate
uat:
  - "Strong gravitational lensing"
  - "Galaxy clusters"
  - "Variable stars"
  - "Transient sources"
  - "Near infrared astronomy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-31"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/abell370-giant-arc-variable-sources-jwst"
coords:
  ra_deg: 39.966652
  dec_deg: -1.584663
identifiers:
  - "A370-S21-K1"
  - "A370-S3-C1"
  - "A370-S5-C1"
  - "A370-S21-C2"
  - "Abell 370 System 21"
images:
  figure: findings/assets/abell370-giant-arc-variable-sources-jwst/fig2_a370_s21_k1_lightcurve_evolution.webp
  crosshair: false
  scale_label: "Abell 370 Giant Arcs: Four Unreported JWST Variable Source Candidates (K1 Light Curve, Multiband Gallery, SED/PSF, & 4-Arc Summary)"
  cutout_label: "North-Up Multiband Gallery, 23-Epoch K1 Light Curve & Jan 2026 Fade, EE-Corrected SED/PSF/Astrometry, and 4-Source Comparison"
  cutouts:
    - src: findings/assets/abell370-giant-arc-variable-sources-jwst/fig1_a370_s21_k1_multiband_gallery.webp
      label: "Fig 1: All-North-Up field-registered JWST NIRCam multiband gallery of A370-S21-K1 on System 21 (neutral backgrounds, clean F200W monopole 5.3x, north-galaxy dipole removed)"
    - src: findings/assets/abell370-giant-arc-variable-sources-jwst/fig2_a370_s21_k1_lightcurve_evolution.webp
      label: "Fig 2: 23-epoch LW light curve of A370-S21-K1 showing 2023-12, 2024-09, and 2025-12 brightenings plus 2026-01-27 partial fade (driven by F356W)"
    - src: findings/assets/abell370-giant-arc-variable-sources-jwst/fig3_a370_s21_k1_sed_psf_astrometry.webp
      label: "Fig 3: STScI EE-corrected 11-band SED (T_eff = 3182 K vs non-excluded turnover rival), unresolved PSF vs N=3 reference stars, and 3-year astrometry"
    - src: findings/assets/abell370-giant-arc-variable-sources-jwst/fig4_four_arc_variable_sources_gallery.webp
      label: "Fig 4: All-North-Up difference gallery for all four unreported giant-arc variable candidates (A370-S21-K1, S3-C1, S5-C1, and S21-C2)"
summary_rows:
  - label: certified grades
    value: "A . E2 (K1, S3-C1) | B . E1 (2)"
    dim: "Claude Opus 5.6 R3 certified; all stellar/lensing interpretations strictly candidates pending spectroscopy"
  - label: flagship a370-s21-k1
    value: "+29.8 nJy F356W (+13.9s)"
    dim: "Recurrently bright in 2023-12 (2 visits), 2024-09 & 2025-12; 2024-12 blue dip (-3.3s); Jan 27 fade driven by F356W"
  - label: secondary sources
    value: "S3-C1 -4.5s | S5-C1 -5.7s | C2 -5.1s"
    dim: "S3-C1 fade (A.E2); S5-C1 & borderline C2 (F277W -4.91) single-visit B.E1 candidates (SNe not excluded)"
  - label: blind test & replay
    value: "GO 7345 o102-o104 Pre-Reg"
    dim: "Sealed >12h before 2027-01-01 06:33 UTC; 72/72 shifts verified, 8/8 exact parity, 7/7 dual cold replays"
---

## Executive Summary

- **For astronomers:** From 8 public **JWST NIRCam** programs covering **Abell 370** (`PIDs 1208, 3538, 2883, 5324, 5890, 9371, 7345 o101, 6882`), using repaired 2D field-source registration (`72/72` non-zero shift pairs verified applied; static north-galaxy dipole reduced below pixel noise `1.60x-2.29x`) and empirical on-arc control apertures (`CORE_CAL` formal sigma scatter `std = 2.62` explicitly disclosed), we certify four previously unreported variable source candidates projected onto three giant arcs outside the Dragon Arc (`Systems 21, 5, and 3`; `z_arc = 1.2567-1.9553`). We explicitly credit **Meena+2023 (`arXiv:2211.01402`)** / Kelly+2022 (who previously reported a Jan 2021 HST lensed-star candidate on the exact same System 21 arc at `39.967212, -1.584932`, `2.24"` from `K1` and `1.02"` from `C2`), Dragon Arc catalogs (Fudamoto+2025; `arXiv:2604.22702`), and SkyDex **`A370b`** (`PR #5237`, `152.3"` SE). Zero prior reports of these four positions were found across VizieR (`vizier.idia.ac.za` with passing positive control), SIMBAD Harvard mirror, SkyDex, and arXiv through `2026-12-31 UTC`. **Flagship `A370-S21-K1` (`A . E2 . [OBJ]`)** brightened by `~47%` in `F356W` (`+29.75 +/- 2.14 nJy`, `+13.9 sigma` on-arc), `+26.4 +/- 3.5 nJy` (`+7.5 sigma`) in `F277W`, and `+14.17 +/- 2.14 nJy` (`+6.6 sigma`, clean `5.34x` monopole) in `F200W` from `2022-12` to `2025-12`, and was also brighter in `2023-12` (`PID 3538 o016` `+3.6s` and `o015` `+5.0s`) and `2024-09` (`F356W` `+5.3s`, repaired `F200W` null `+3.89 +/- 3.80 nJy`), with a `2024-12` blue dip (`F150W` `-3.3s`) and a `2026-01-27` partial fade (`0.486 +/- 0.151` remaining over 4 red bands, `3.4s` below peak, driven by `F356W`; other 3 red bands `0.733 +/- 0.209`, `1.3s`). Its STScI EE-corrected 11-band SED fits `T_eff = 3182 +/- 105 K` at `z = 1.2567` (rejecting a monotonic power law `dBIC = +53.0`, though a broken-power-law turnover rival is not excluded `dBIC = +4.4` and free-z blackbody has `T/(1+z)` degeneracy), its PSF matches `N = 3` unresolved reference stars (`0.0827"`), and HST BUFFALO `F160W` is null (`+0.53s`). **`A370-S3-C1` (`A . E2 . [OBJ]`)** faded by `2025-12` (`F356W` `-13.5 +/- 3.0 nJy`, `-4.5s`; `25-12 vs 24-12 -6.3s`), while **`A370-S5-C1` (`-19.8 nJy`, `-5.7s`)** and **`A370-S21-C2` (`-10.8 nJy`, `-5.1s`, documented borderline `F277W` cut exception `-4.91`)** are single-visit bright **`B . E1 . [OBJ]`** candidates where supernovae are not excluded. **Scope:** This certification covers the measured variability and prior-art novelty only; stellar, lensing, and arc-redshift membership remain candidates pending spectroscopy and formal lens modeling. Pre-registered blind prospective predictions, a registration-repair addendum, and a dated erratum are sealed in this release **more than 12 hours before `2027-01-01 06:33 UTC` (`JWST GO 7345 o102`, `o103`, and decisive `15 ks` `o104` on `2027-01-28`)**. Audited across 3 rounds by `Claude Opus 5.6 (xhigh)` -> **`VERDICT: OPUS_CERTIFIED_P2_EUREKA`** (`8/8` exact parity, `7/7` dual cold replays + AVX2/FMA3-off replay).
- **Plain-language summary:** Looking across three years of James Webb Space Telescope snapshots of the galaxy cluster **Abell 370**, we searched giant gravitationally stretched background arcs outside the famous Dragon Arc and verified four previously unreported blinking or fading points of light. The standout source, **`A370-S21-K1`**, sits on a stretched galaxy arc seen ~8.9 billion years back in time and brightened repeatedly across 2023, 2024, and late 2025 (`+47%` in `3.6 micron` light) before showing a `3.6 micron` dip in January 2026, making it a strong candidate for a single distant star briefly boosted by gravitational microlensing, though spectroscopy is needed to confirm its nature. Because three new proprietary JWST visits of this exact field unlock in January 2027 (starting January 1 at `06:33 UTC`), we locked our exact numerical predictions into this permanent archive in advance for a blind test.

## Certified Four-Source Summary (`bundle_p2_v3`)

| Source ID | Projected Arc (`z_arc`) | Coordinates (RA, Dec) | `F356W` `25-12` vs `22-12` (`z_onarc`) | Certified Grade & Scope |
|---|---|---|---|---|
| **`A370-S21-K1`** | System 21.1 (`1.2567`) | `39.966652, -1.584663` | `+29.8 +/- 2.1 nJy` (`+13.9s`) | **`A . E2 . [OBJ]`** (recurrent variability; lensed-star candidate) |
| **`A370-S3-C1`** | System 3.1-3.2 (`1.9553`) | `39.967732, -1.565982` | `-13.5 +/- 3.0 nJy` (`-4.5s`) | **`A . E2 . [OBJ]`** (multi-band fade by `2025-12`) |
| **`A370-S5-C1`** | System 5.3 (`1.2775`) | `39.969428, -1.589107` | `-19.8 +/- 3.5 nJy` (`-5.7s`) | **`B . E1 . [OBJ]`** (single-visit bright candidate; SN not excluded) |
| **`A370-S21-C2`** | System 21 (`1.2567`) | `39.966952, -1.584822` | `-10.8 +/- 2.1 nJy` (`-5.1s`) | **`B . E1 . [OBJ]`** (single-visit bright; borderline `F277W -4.91`; SN not excluded) |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Public JWST NIRCam `PIDs 1208, 3538, 2883, 5324, 5890, 9371, 7345 o101, 6882`; HST BUFFALO / HFF-DeepSpace; Meena+2023 (`arXiv:2211.01402`); Kelly+2022; Lagattuta+2017/2019; Gledhill+2024; Fudamoto+2025; Diego+2025; `arXiv:2604.22702`.
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v3/` + blind `GO 7345` predictions/addendum/erratum + R1-R3 audits):** [10.5281/zenodo.25842542](https://doi.org/10.5281/zenodo.25842542)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `5130bda2e97e1a6c4c98a474e147f2a390761308629a2fc99dce360daaff1090`):** [https://github.com/Belzedar94/abell370-giant-arc-variable-sources-jwst/releases/tag/v1.0.0](https://github.com/Belzedar94/abell370-giant-arc-variable-sources-jwst/releases/tag/v1.0.0)
