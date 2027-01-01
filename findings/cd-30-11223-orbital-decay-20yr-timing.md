---
id: cd-30-11223-orbital-decay-20yr-timing
name: "First Detection of Orbital Decay in CD-30 11223, Consistent with General Relativity"
short_description: "First detection of orbital decay in CD-30 11223 (P_dot = -1.14e-12 s/s, 5.7 sigma w/ 6s clock err), consistent w/ GR"
subtitle: "S . E2 . [PHYS] | P_dot = (-1.140 +/- 0.201)e-12 s/s (5.68 sigma w/ 6 s SuperWASP clock error) | Certified"
claim: "The orbital period of CD-30 11223 (TIC 107548305, Gaia DR4 6172784245432412544, P = 70.5299 min, G = 12.30, bias-corrected Gaia DR4 distance d = 330.85 +/- 1.32 pc, one of the brightest known detached hot-subdwarf plus carbon-oxygen white dwarf binaries and a LISA verification binary) is decreasing: P_dot = (-1.140 +/- 0.201)e-12 s/s, including a shared 6 s SuperWASP systematic clock error (5.68 sigma; 13.16 sigma statistical error only; stays >= 5 sigma up to 7.2 s and >= 3 sigma up to 18.6 s shared clock error), across 19.95 years of raw SuperWASP-South (2006-2008), ESA Gaia DR4 AF1-AF9 (2014-2020), and NASA TESS (S11/S38/S64/S102, 2019-2026) observations converted to BJD_TDB. The rate is consistent with general relativity for both published Geier et al. (2013) component-mass solutions (-1.085e-12 s/s for 0.47+0.74 M_sun, 0.3 sigma; -1.289e-12 s/s for 0.54+0.79 M_sun, 0.7 sigma) and cannot distinguish between them; a wide hierarchical third body (~0.1 M_sun at ~86 AU or ~10 M_Jup at ~26 AU) cannot be excluded by three epoch clusters. To our knowledge this is the first detection of orbital decay in CD-30 11223: Geier et al. (2013, A&A 554, A54) searched for it and reported a non-detection, (+1.01 +/- 3.38)e-12 s/s, while orbital decay was previously detected in the mass-transferring sdOB+WD binary ZTF J2130+4420 (Teckenburg et al. 2026, A&A 710, A332). Combining Geier et al.'s 2006-2011 period with Gaia+TESS (no SuperWASP zero point) yields 3.75 sigma, space-based Gaia+TESS alone (11.6 yr) yields 2.58 sigma, and adding ASAS-3 plus Vennes et al. (2012) RVs (25.31 yr) yields 6.22 sigma. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (21/21 tamper PASS, 11/11 bit-exact cold replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: compact-binary-orbital-decay
uat:
  - "Compact binary stars"
  - "Hot subdwarf stars"
  - "White dwarf stars"
  - "Gravitational waves"
  - "Eclipsing binary stars"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/cd-30-11223-orbital-decay-20yr-timing"
coords:
  ra_deg: 212.817308
  dec_deg: -30.884359
identifiers:
  - "CD-30 11223"
  - "TIC 107548305"
  - "Gaia DR4 6172784245432412544"
  - "GALEX J1411-3053"
  - "1SWASP J141116.15-305303.7"
images:
  figure: findings/assets/cd-30-11223-orbital-decay-20yr-timing/fig1_25yr_gw_inspiral_oc_parabola.webp
  crosshair: false
  scale_label: "CD-30 11223 (TIC 107548305 / Gaia DR4 6172784245432412544): 20-25 Year O-C Orbital Decay Parabola & Controls"
  cutout_label: "20-25 yr O-C Parabola, Phase-Folded 20 s TESS & Multi-Observatory Light Curves, and Clock Controls + LISA 4-yr SNR"
  cutouts:
    - src: findings/assets/cd-30-11223-orbital-decay-20yr-timing/fig1_25yr_gw_inspiral_oc_parabola.webp
      label: "Fig 1: 19.95-yr primary (SuperWASP + Gaia DR4 + TESS, 5.68 sigma w/ 6 s clock cov) and 25.31-yr 5-observatory O-C orbital decay parabola"
    - src: findings/assets/cd-30-11223-orbital-decay-20yr-timing/fig2_phase_folded_20s_tess_and_multiobs.webp
      label: "Fig 2: Phase-folded multi-observatory light curves (550 clean Gaia AF1-AF9 CCD pts) and stacked 20 s TESS eclipses (0.398% / 0.311% 4-harmonic depths)"
    - src: findings/assets/cd-30-11223-orbital-decay-20yr-timing/fig3_chirp_mass_jackknife_and_clock_controls.webp
      label: "Fig 3: SuperWASP 6 s covariance vs stat-only P_dot against Geier+2013 S1/S2, Camera 223 EC 10246-2707 clock control, and corrected LISA 4-yr SNR (4.14 / 7.15)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA; turns Geier+2013 non-detection into 5.68 sigma"
  - label: orbital decay
    value: "(-1.140 +/- 0.201)e-12 s/s (5.68s)"
    dim: "Includes shared 6 s SuperWASP clock error (13.16s stat only); >=5s up to 7.2 s, >=3s up to 18.6 s"
  - label: GR & LISA 4-yr
    value: "0.3-0.7s from GR | LISA SNR 4.14 / 7.15"
    dim: "Consistent w/ Geier+2013 S1 & S2 (cannot pick); M_c=0.526+/-0.056 M_sun if pure GR; 3rd body open"
  - label: custody & erratum
    value: "21/21 tamper PASS | 11/11 bit-exact"
    dim: "0.23 GB cold replay, 0 B stderr; dated ERRATUM_2027-01-01.md beside unmodified bundle_p2_v2"
---

## Executive Summary

- **For astronomers:** Combining `19.95` years of raw archival photometry (`19.82` yr between epoch midpoints) from **SuperWASP-South** (`2006-2008`, `13,079` exposures), **ESA Gaia DR4** (`AF1-AF9` CCDs, `2014-2020`, `550` clean points from `612` slots, `TCB -> TDB` `+20.165 s`), and **NASA TESS** (`S11/S38/S64/S102`, `2019-2026`, `20 s` and `120 s` SPOC), we report the first detection of orbital period decay in **`CD-30 11223`** (`TIC 107548305`, `Gaia DR4 6172784245432412544`, `P = 70.5299 min`, `G = 12.30`, bias-corrected Gaia DR4 distance `d = 330.85 +/- 1.32 pc`), one of the brightest known detached hot-subdwarf plus carbon-oxygen white dwarf binaries and a LISA verification binary (`HD 265435`, Pelisoli et al. 2021, *Nature Astronomy* 5, 1052, is brighter at `G = 12.09`):
  1. **Certified Measurement (`S . E2 . [PHYS]`):** Propagating a correlated shared `6.0 s` SuperWASP systematic clock uncertainty across all three SuperWASP seasons yields **`P_dot = (-1.140 +/- 0.201)e-12 s s^-1`** (**`5.68 sigma`**, `Delta chi2 = 32.26`, `Delta BIC = 29.78`, `chi2_quad = 5.41` for `dof = 9`; statistical-error-only reference without clock error: `(-1.207 +/- 0.092)e-12 s s^-1`, `13.16 sigma`, statistical error only). The detection stays `>= 5 sigma` up to `7.2 s` shared clock error and `>= 3 sigma` up to `18.6 s`. Raw SuperWASP `FLUX2` with `6 s` clock error gives `4.85 sigma` (`7.62 sigma` statistical error only; Opus R2 independent `FLUX2` fit gives `5.65 sigma`).
  2. **Cross-Checks & Prior Art:** Geier et al. (2013, *A&A* 554, A54) searched `2006-2011` SuperWASP data and reported a non-detection, `(+1.01 +/- 3.38)e-12 s s^-1`. Combining Geier et al.'s `2006-2011` period (`0.0489790724 +/- 0.0000000018 d`, insensitive to the SuperWASP absolute clock zero point) with `Gaia DR4 + TESS` gives `(-0.989 +/- 0.264)e-12 s s^-1` (`3.75 sigma`). Pure space-based data (`Gaia DR4 + TESS`, `11.6 yr`, true jackknife minimum when all SuperWASP seasons are dropped; TESS S11 DR46 includes DRN 42 clock repair) give `(-1.025 +/- 0.398)e-12 s s^-1` (`2.58 sigma`); single-instrument TESS (`7.0 yr`) gives `2.50 sigma`; and adding `ASAS-3` (`2000-2009`) plus `Vennes et al. (2012)` ESO NTT/SSO RVs (`25.31 yr`) gives `(-1.299 +/- 0.209)e-12 s s^-1` (`6.22 sigma` with `6 s` clock error). Orbital decay in a hot-subdwarf binary was previously detected in the mass-transferring system `ZTF J2130+4420` (Teckenburg et al. 2026, *A&A* 710, A332, `arXiv:2510.25653`).
  3. **Consistency with General Relativity, Third-Body Caveat & LISA Forecast:** The decay rate agrees within `< 0.8 sigma` with pure general relativity for both published Geier et al. (2013) solutions (`Solution 1`, `0.47 + 0.74 M_sun`, favored by Deshmukh et al. 2024, *MNRAS* 527, 2072: `-1.085 +/- 0.065e-12 s/s`, `0.3 sigma`; `Solution 2`, `0.54 + 0.79 M_sun`: `-1.289 +/- 0.043e-12 s/s`, `0.7 sigma`) and cannot choose between them (note that the `6e-13 s/s` value printed by Geier et al. 2013 is half the exact GR value `1.19e-12 s/s` for their own masses). Assuming 100% pure GR yields `M_c = 0.5263 +/- 0.0556 M_sun` (not an independent check of GR). Kinematic terms (`Shklovskii + Galactic`) are `< 3e-4` of the decay, and tidal spin-orbit coupling adds `+1.94%` (`kappa_sdB = 0.05`) to `+2.92%` (`0.075`). Three epoch clusters cannot exclude a favorably aligned hierarchical third body (`~0.1 M_sun` at `~86 AU` or `~10 M_Jup` at `~26 AU`). At Gaia DR4 `d = 330.85 +/- 1.32 pc`, the corrected LISA 4-year SNR (`f_GW = 0.472613 mHz`, Robson+2019) is `4.14 +/- 0.73` (`i = 83.8 deg`) and `7.15 +/- 1.26` (inclination-averaged; `4.72` for Geier S2 vs `4.9` in Kupfer+2018).
  4. **Clock Controls:** All `13,079` SuperWASP rows satisfy `TMID - UTC_start - ltt_helio = +13.995 +/- 0.577 s` (`IMAGEID` proof of `HJD_UTC` mid-exposure; `>99.9%` Camera `223`, `11` rows Camera `225`). Frozen Camera `223` (`8` rows Camera `226`) eclipsing control `EC 10246-2707` (`2006-2008` vs `47` Barlow+2013 PROMPT/SAAO minima) gives `+0.81 +/- 4.24 s` (`Lohr+2014` `EC 10246-2707` `2006-2008` `130` minima = `+11.9 +/- 4.2 s`, `2006-2012` `226` minima = `+10.6 +/- 2.8 s`, partly overlapping SuperWASP data; `AA Dor` `2008.8-2011.2` = `-5.6 +/- 0.8 s`; secondary `J2303-2614` = `+16.42 +/- 20.34 s`; `ASAS 10232-3737` = `+52.1 +/- 5.2 +/- 36.3 s`).
- **Plain-language summary:** `CD-30 11223` is a compact pair of dead and helium-burning stellar cores - a hot subdwarf and a carbon-oxygen white dwarf `1,080` light-years away - whipping around each other every `70.5` minutes and slated to be tracked by ESA/NASA's future LISA gravitational-wave observatory. By stitching together `20` years of public observations from SuperWASP, ESA's Gaia DR4, and NASA's TESS and auditing every telescope's clock against independent eclipsing binaries, we detect for the first time that the pair's orbit is steadily shrinking (`5.68 sigma` including a conservative `6`-second systematic clock budget for SuperWASP). The measured shrinkage rate matches Einstein's general-relativistic prediction for gravitational-wave energy loss, turning a 2013 non-detection into a measured timing ephemeris for LISA, though a distant unseen third star cannot yet be completely excluded from three observing epochs alone.

## Verified Timing & Systematic Sensitivity Table (`bundle_p2_v2` + `ERRATUM_2027-01-01.md`)

| Solution / Sensitivity Check | `P_dot` (`10^-12 s/s`) | Significance | Notes |
|---|---:|---:|---|
| **Primary `19.95`-yr GLS (`6.0 s` shared SWASP clock err)** | **`-1.140 +/- 0.201`** | **`5.68 sigma`** | **Headline certified result (`chi2 = 5.41 / 9 dof`; `>= 5s` up to `7.2 s`)** |
| Primary `19.95`-yr (`0.0 s`, statistical error only) | `-1.207 +/- 0.092` | `13.16 sigma` | Statistical error only (excludes SuperWASP clock error) |
| Primary `19.95`-yr (`4.0 s` / `10.0 s` / `20.34 s` clock err) | `-1.173 / -1.076 / -0.986` | `7.46 / 4.04 / 2.91 sigma` | Systematic sensitivity across clock-control bounds |
| Raw SuperWASP `FLUX2` (`6.0 s` clock err / stat only) | `-1.053` / `-1.074` | `4.85 / 7.62 sigma` | Opus R2 independent `FLUX2` reduction: `5.65 sigma` |
| `Geier+2013` `2006-2011` period + `Gaia DR4 + TESS` | `-0.989 +/- 0.264` | `3.75 sigma` | Independent of SuperWASP absolute clock zero point |
| Global 5-Observatory (`+ ASAS-3 + Vennes+2012`, `25.31 yr`) | `-1.299 +/- 0.209` | `6.22 sigma` | Includes shared `6.0 s` SuperWASP clock covariance |
| Space-based only (`Gaia DR4 + TESS`, `11.6 yr`) / TESS only (`7.0 yr`) | `-1.025` / `-1.009` | `2.58 / 2.50 sigma` | Zero ground data; true jackknife minimum when dropping all SuperWASP |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Literature:** Vennes et al. (2012, *ApJ* 759, L25, `arXiv:1210.1512`); Geier et al. (2013, *A&A* 554, A54, `arXiv:1304.4452`); Barlow et al. (2013, *MNRAS* 430, 22); Mereghetti et al. (2014, *MNRAS* 441, 2684); Lohr et al. (2014, *A&A* 566, A128, `arXiv:1405.6001`); Kupfer et al. (2018, *MNRAS* 480, 302; 2024); Robson et al. (2019, *CQG* 36, 105011); Pelisoli et al. (2021, *Nature Astronomy* 5, 1052, `HD 265435`); Deshmukh et al. (2024, *MNRAS* 527, 2072); Teckenburg et al. (2026, *A&A* 710, A332, `arXiv:2510.25653`, `ZTF J2130+4420`); Piersanti et al. (2026, *A&A* 715, A257, `arXiv:2607.19222`); SuperWASP DR1; ASAS-3; ESA Gaia DR4; NASA TESS SPOC / MAST.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all nine Opus R2 Section 6 corrections.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-01.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25873937](https://doi.org/10.5281/zenodo.25873937)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `626ee4f84a08627269ce53172beee87ce6a6f6b6f7754d01baf878de86a38d8f`):** [https://github.com/Belzedar94/cd-30-11223-orbital-decay-20yr-timing/releases/tag/v1.0.0](https://github.com/Belzedar94/cd-30-11223-orbital-decay-20yr-timing/releases/tag/v1.0.0)
