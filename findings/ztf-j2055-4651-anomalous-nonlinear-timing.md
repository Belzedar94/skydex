---
id: ztf-j2055-4651-anomalous-nonlinear-timing
name: "Anomalous Non-Linear Observed-Period Shortening in ZTF J2055+4651 Beyond Published Decay Forecasts"
short_description: "Observed period of 56-min binary ZTF J2055+4651 shortens 10-30x faster than GR, rejecting Kupfer+2020 -6e-13 s/s alone"
subtitle: "S . E2 . [PHYS] | Rejects Kupfer+2020 -6e-13 s/s alone (Delta chi2 = 449.2 binned / 704.5 unbinned) | Certified"
claim: "Archival timing from Pan-STARRS1, Gaia DR4, ZTF DR24 and TESS (2009.54-2025.80, 16 primary epochs spanning 14.93 yr between midpoints) shows that the observed period of the 56-minute Roche-lobe-filling sdOB+WD binary ZTF J2055+4651 (TIC 1974194660, Gaia DR4 2163801981105229184, VSX MGAB-V269, d = 2,693 pc, RUWE = 0.9927) has shortened roughly 10 to 30 times faster than gravitational waves alone predict (P_dot_GR = -1.309 +/- 0.135e-12 s/s), and not at a constant rate (non-quadratic cubic jerk 7.57 sigma binned / 9.30 sigma unbinned with psfQfPerfect > 0.95 Pan-STARRS1 and all 74,551 QUALITY==0 TESS cadences; P_0-invariant linear-detrended residual range 179.9 +/- 20.5 s with clean PS1 and 90.4 +/- 5.3 s without PS1). The published decay rate of -6e-13 s/s from Kupfer et al. (2020, ApJL 898, L25) cannot explain this on its own (rejected by Delta chi2 = 449.2 vs free cubic, 417.6 GLS, 391.9 vs free parabola, 704.5 unbinned vs cubic, and by >= 89.9 vs parabola in every single observatory subset including No ZTF; pure GR alone rejected by Delta chi2 = 419.5 vs cubic / 362.1 vs parabola). Sibling Cygnus control ZTF J2130+4420 (6.72 deg away, same four observatories) recovers P_dot = (-2.454 +/- 0.198)e-12 s/s matching Antipin et al. (2024) and Teckenburg et al. (2026) with zero jerk (Delta chi2 = 0.45), while disjoint eclipse vs ellipsoidal masks track in lockstep (-1.86 +/- 1.70 s/yr). The physical cause stays open at E1: both a distant companion (P_3 >= 14.0 yr lower limit, open valley past 150 yr, chi2 = 4.90 on GR and 4.92 on Kupfer -6e-13) and an abrupt period change near 2021.2 (Delta P/P = -1.294e-6, chi2 = 8.79, requiring ~1.1-1.3e-7 M_sun via L_2 or circumbinary ring; fast winds/novae have wrong sign) fit, and a companion could hide the true decay. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (27/27 tamper PASS, 11/11 bit-exact cold replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: compact-binary-timing-anomaly
uat:
  - "Compact binary stars"
  - "Hot subdwarf stars"
  - "White dwarf stars"
  - "Eclipsing binary stars"
  - "Orbital period changes"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/ztf-j2055-4651-anomalous-nonlinear-timing"
coords:
  ra_deg: 313.816568
  dec_deg: 46.851769
identifiers:
  - "ZTF J2055+4651"
  - "ZTF J205515.98+465106.5"
  - "TIC 1974194660"
  - "Gaia DR4 2163801981105229184"
  - "VSX MGAB-V269"
images:
  figure: findings/assets/ztf-j2055-4651-anomalous-nonlinear-timing/fig1_ztf2055_15yr_oc_and_sibling_comparison.webp
  crosshair: false
  scale_label: "ZTF J2055+4651 (TIC 1974194660 / Gaia DR4 2163801981105229184): P_0-Independent 15-Year Timing Curvature & Sibling Control"
  cutout_label: "15-yr Linear-Detrended O-C & Forecast Bands, 4-Observatory Light Curves & Disjoint Lockstep, and Jackknife + Unbounded P_3 Profile"
  cutouts:
    - src: findings/assets/ztf-j2055-4651-anomalous-nonlinear-timing/fig1_ztf2055_15yr_oc_and_sibling_comparison.webp
      label: "Fig 1: P_0-independent linear-detrended O-C curvature across PS1, Gaia DR4, ZTF DR24 & TESS, forecast bands through 2031.5, and sibling control ZTF J2130+4420"
    - src: findings/assets/ztf-j2055-4651-anomalous-nonlinear-timing/fig2_phase_folded_4obs_and_eclipse_vs_ellipsoidal.webp
      label: "Fig 2: Phase-folded 4-observatory light curves and disjoint primary-eclipse vs out-of-eclipse ellipsoidal lockstep through 2025"
    - src: findings/assets/ztf-j2055-4651-anomalous-nonlinear-timing/fig3_jackknife_ltt_degeneracy_and_clock_controls.webp
      label: "Fig 3: Six-way jackknife P_dot & jerk vs GR and Kupfer+2020, unbounded P_3 = 8-150 yr profile valley (P_3 >= 14 yr floor), and primary vs secondary clock controls"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA; rejects Kupfer+2020 -6e-13 s/s alone"
  - label: published-rate test
    value: "Delta chi2 = 449.2 binned / 704.5 unbinned"
    dim: "Vs free cubic (391.9 vs parabola; 417.6 GLS); rejected in all 6 subsets (>=89.9 vs parabola)"
  - label: non-linear curvature
    value: "10-30x GR | Jerk 7.57s binned / 9.30s unbinned"
    dim: "Linear-detrended range 179.9 +/- 20.5 s (90.4 +/- 5.3 s no PS1); ZTF-only has no jerk"
  - label: open cause (E1) & custody
    value: "Companion (P_3>=14 yr) or 2021 step | 27/27 PASS"
    dim: "Both fit (chi2=4.90 vs 8.79); companion can hide true decay; ERRATUM_2027-01-01.md included"
---

## Executive Summary

- **For astronomers:** Using four independent archival observatories (`Pan-STARRS1 DR2` `2009.54-2014.83` with strict `psfQfPerfect > 0.95`, `ESA Gaia DR4` FoV `G/BP/RP` plus `740` 9-CCD `AF1-AF9` points across `84` transits, `Palomar ZTF DR24` `2018-2025`, and `NASA TESS SPOC` `S56/S75/S82/S83` keeping all `74,551` `QUALITY == 0` cadences including `8,694` noisy negative-flux cadences) converted from first principles to `BJD_TDB`, we report the first multi-observatory orbital-timing analysis of **`ZTF J2055+4651`** (`TIC 1974194660`, `Gaia DR4 2163801981105229184`, `VSX MGAB-V269`, `P = 56.34785 min`, bias-corrected Gaia DR4 `d = 2,693 pc`, `2,378-3,105 pc`, `RUWE = 0.9927`), a Roche-lobe-filling `sdOB + WD` system from a class with at least seven known members (and a possible sub-luminous Type Ia supernova or massive single white-dwarf merger progenitor per Kupfer et al. 2020, *ApJL* 898, L25):
  1. **Certified Finding (`S . E2 . [PHYS]`):** Archival timing from Pan-STARRS1, Gaia DR4, ZTF DR24 and TESS shows that the observed period of the 56-minute binary `ZTF J2055+4651` has shortened roughly `10` to `30` times faster than gravitational waves alone predict (`P_dot_GR = (-1.309 +/- 0.135)e-12 s/s`), and not at a constant rate. The published decay rate of `-6e-13 s/s` (Kupfer et al. 2020, which includes mass transfer and gravitational waves) cannot explain this on its own: it leaves `chi2 = 464.7` (`14` dof) and is rejected by **`Delta chi2 = 449.2`** vs a free cubic (`417.6` GLS with shared inter-survey clock covariance; **`391.9`** vs a free parabola; **`704.5`** unbinned vs cubic) and by `>= 89.9` vs a free parabola in all six observatory subsets (including `No ZTF`). Pure GR alone is rejected by `Delta chi2 = 419.5` vs cubic (`362.1` vs parabola; `651.6` unbinned), and a constant period by `475.3` (`750.9` unbinned). The `P_0`-invariant peak-to-peak residual range about the best straight line is `179.9 +/- 20.5 s` (`90.4 +/- 5.3 s` without `PS1`).
  2. **Non-Quadratic Jerk & Jackknife Transparency:** The non-quadratic cubic jerk reaches **`7.57 sigma`** binned (`Delta chi2 = 57.34`; `7.33 sigma` GLS) and **`9.30 sigma`** unbinned (`Delta chi2 = 86.42`), surviving `No TESS` (`7.57s` / `9.31s`), `No Gaia` (`6.05s` / `7.90s`), `No PS1` (`2.87s` / `4.99s`), and `No ZTF` (`4.37s` / `5.25s`). **`ZTF-ONLY` (`2018-2025`) does NOT detect the jerk** (`1.96s` binned / `1.04s` unbinned): pre-2018 timing from `Gaia DR4` or clean `PS1` is required.
  3. **Controls & Morphology Checks:** Cygnus sibling control **`ZTF J2130+4420`** (`6.72 deg` away, same four observatories + shared TESS `S56`/`S83`) recovers `P_dot = (-2.454 +/- 0.198)e-12 s/s` (`12.40 sigma`, matching Antipin et al. 2024 and Teckenburg et al. 2026) with zero jerk (`Delta chi2 = 0.45`) and empirical survey offsets of `-0.53 +/- 0.43 s` (`ZTF`), `+0.85 +/- 0.56 s` (`TESS`), `+0.32 +/- 1.91 s` (`Gaia DR4`), and `+1.10 +/- 4.60 s` (`PS1`; Opus leave-survey-out `+3.1 +/- 7.8 s`). Secondary control `ZTF J2320+3750` (`55.25 min`) shows zero significant `P_dot` and zero jerk, constraining clocks only at `18-48 s` per epoch (`154 s` in 2025). Disjoint primary-eclipse (`|phi| <= 0.15`) vs out-of-eclipse ellipsoidal (`0.18 < |phi| <= 0.50`) masks shift in lockstep (mean `-4.07 +/- 4.49 s`, slope `-1.86 +/- 1.70 s/yr`; `2024` `-34.6 s` = `-2.45s` disclosed), and out-of-eclipse `ZTF zg` brightness stays within `0.0525 mag` (`2018-2025`), consistent with Deshmukh et al. (2023)'s `6.8%` `3-sigma` disk-light limit.
  4. **Open Physical Cause (`E1`) & Sub-Threshold LISA SNR:** Two physical explanations fit and cannot be distinguished today: (a) a **distant companion** (`Eccentric LTT + GR`, `chi2 = 4.90`; `4.92` on the Kupfer `-6e-13 s/s` baseline), with an unbounded flat likelihood valley past `150 yr` (and `> 1,000 yr` for `e <= 0.95`) supporting only a lower limit **`P_3 >= 14.0 yr`** (`Delta chi2 <= 4`, `~8 yr` without `PS1`) and consistent with `RUWE = 0.9927`, which could hide the true underlying secular decay; or (b) an **abrupt period change near `2021.2`** (`Piecewise Step + GR`, `chi2 = 8.79`, `BIC = 19.88`, `Delta P / P = (-1.294 +/- 0.063)e-6`), requiring `1.12e-7 M_sun` lost via `L_2` or `1.27e-7 M_sun` via an `r = 2a` circumbinary ring (`~50-56 yr` of transfer at the `~2.3e-9 M_sun/yr` rate matching `-6e-13 s/s`), whereas fast isotropic winds or nova ejecta have the wrong sign (`+1.835 M_sun^-1 > 0`). `ZTF J2055+4651` is sub-threshold for LISA (`4`-yr SNR `0.68` at `i = 83.4 deg`, `1.18` inclination-averaged at `d = 2,693 pc`). Future eclipse timing past `2027.5` tests the cubic extrapolation (`-489 +/- 14 s` at `2027.5`), while the period-step `1-sigma` band stays inside the third-body `1-sigma` band through `2031.5`.
- **Plain-language summary:** `ZTF J2055+4651` is an ultracompact pair of stars - a hot helium-burning subdwarf transferring matter onto a white dwarf every `56.3` minutes - that may eventually explode as a sub-luminous Type Ia supernova or merge into a massive white dwarf. Its 2020 discovery paper predicted that gravitational waves and mass transfer should shrink its orbit at `-6e-13 s/s`, testable within a few years. Stitching together `16` years of archival data from Pan-STARRS1, ESA's Gaia DR4, Palomar's ZTF DR24, and NASA's TESS, we show that its observed period has been shortening roughly `10` to `30` times faster than gravitational waves alone predict, and not at a steady rate - clearly ruling out the published `-6e-13 s/s` rate acting alone, while a nearby sibling binary observed by the exact same four telescopes behaves just as expected. Two very different physical causes fit equally well right now: either an unseen distant companion orbiting the pair (with a period of at least `14` years, whose light-travel time could mask the true orbital decay), or a sudden period contraction around `2021`.

## Verified Six-Way Observatory Jackknife Table (`bundle_p2_v2` + `ERRATUM_2027-01-01.md`)

| Subset | Effective `P_dot` (`10^-11 s/s`) | Ratio to GR / Kupfer | `Delta chi2` vs Kupfer `-6e-13` (vs Parabola / vs Cubic) | Cubic Jerk (Binned / Unbinned) |
|---|---:|---:|---:|---:|
| **All 4 Observatories (clean PS1)** | **`-1.89 +/- 0.10`** | **`14.45x / 31.5x`** | **`391.9 / 449.2` (`417.6` GLS)** | **`7.57s` (`7.33s` GLS) / `9.30s`** |
| No TESS (`PS1 + Gaia + ZTF`) | `-1.89 +/- 0.10` | `14.4x / 31.5x` | `359.1 / 416.4` | `7.57s / 9.31s` |
| No Gaia (`PS1 + ZTF + TESS`) | `-1.75 +/- 0.11` | `13.4x / 29.2x` | `235.2 / 271.8` | `6.05s / 7.90s` |
| No PS1 (`Gaia + ZTF + TESS`) | `-2.49 +/- 0.13` | `19.0x / 41.5x` | `371.6 / 379.9` | `2.87s / 4.99s` |
| No ZTF (`PS1 + Gaia + TESS`) | `-1.37 +/- 0.14` | `10.5x / 22.9x` | `89.9 / 109.1` | `4.37s / 5.25s` |
| `ZTF-ONLY` (`2018-2025`) | `-3.58 +/- 0.32` | `27.3x / 59.6x` | `123.4 / 127.2` | `1.96s / 1.04s` (n.s.) |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Literature:** G. Murawski (2019, VSX `MGAB-V269`); Kupfer et al. (2020, *ApJL* 898, L25, `arXiv:2007.05349`); Burdge et al. (2020, *ApJ* 905, 32, `arXiv:2009.02567`); Deshmukh et al. (2023, *MNRAS* 519, 148, `arXiv:2211.12502`); Antipin et al. (2024, *Astronomy Letters* 50, 619, `10.1134/S1063773724700543`); Teckenburg et al. (2026, *A&A* 710, A332, `arXiv:2510.25653`); Burdge & Householder (2026, `arXiv:2612.20959`); Pan-STARRS1 DR2; ESA Gaia DR4; Palomar ZTF DR24; NASA TESS SPOC / MAST.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all ten Opus R2 Section 8 clarifications.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-01.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25876352](https://doi.org/10.5281/zenodo.25876352)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `45d865b00cc0e2839a8cf9936428a4382c2d92c56a86b439af207198eca5bc2e`):** [https://github.com/Belzedar94/ztf-j2055-4651-anomalous-nonlinear-timing/releases/tag/v1.0.0](https://github.com/Belzedar94/ztf-j2055-4651-anomalous-nonlinear-timing/releases/tag/v1.0.0)
