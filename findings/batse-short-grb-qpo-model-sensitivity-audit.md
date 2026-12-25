---
id: batse-short-grb-qpo-model-sensitivity-audit
name: "Broadband Variability and Time-Domain Model-Sensitivity Audit of Claimed kHz QPOs in CGRO/BATSE Short GRBs (GRB 910711, GRB 931101B, GRB 960616)"
short_description: "CGRO/BATSE short-GRB kHz QPO audit (S·E2 [NULL]): Matern-3/2 reverses GRB 910711 score (+10.1 -> -10.7)"
subtitle: "S·E2 [NULL] (GRB 910711 2QPO dBIC +10.13 -> -10.66 vs Matern-3/2, OOB 1.88x/2.03x) · Astra R5 Certified"
claim: "On the specified archival CGRO/BATSE TTE selections for GRB 910711 (Trigger 512), GRB 931101B (Trigger 2615, exact 524-count published segment), and GRB 960616 (Trigger 5502): (i) recorded counts in 512 and 5502 show strong excess short-timescale broadband power relative to the stated smooth pulse with independent arrivals (512 constant-background Eq. 5 Pearson chi2 = 137.26 / 67 dof, nominal p = 9.39e-07; out-of-QPO-band power ratio 1.88x, mean 1.571 vs 10-50 kHz 0.834, nominal L_ana-F p = 4.19e-05; 5502 4-LAD Ch 3+4 OOB 2.03x, nominal p = 1.34e-12; LAD 0+1 [95,115) ms OOB 1.53x, nominal p = 2.94e-04); (ii) adding a sub-millisecond aperiodic correlated component (Matern-3/2 / OU) strongly changes how the short burst cores favor adding oscillators: in 512 (738 hard photons), M32 beats smooth by dBIC = +20.78 and reverses 2-QPO preference from +10.13 (over smooth) to dBIC(2Q/M32) = -10.66 and dBIC(M32+2Q/M32) = -16.62 (confirmed by Laplace log-Gaussian Poisson -10.10 / -15.93, LAD 4+5+6 -21.79, and 2-FRED -14.24; blind pure 2-QPO <=50 Hz localization 59/60 = 98.3% and damped HWHM 25/26 Hz wins 43/60 = 71.7% with 21/60 <=50 Hz and 34/60 <=100 Hz; mixed M32+damped honestly lower at 10/60 = 16.7%); in 5502 on 4-LAD Ch 3+4 [92,123.92) ms (N=1,589) adding 1Q gives dBIC = -9.48, while on the LAD 0+1 Ch 4 [95,115) ms folding window (N=500) M32/M0 = +43.78 and adding 1Q gives an inconclusive bin-sensitive tie dBIC in [-0.24, +1.84] (Laplace -0.47) near 1.10 kHz (leaving Chen+2026's Stage-1 [85,216.072) ms MultiNest BF=10^28.84 unevaluated without a common-window integral); in 2615, the 524-count segment reproduces printed ED5 Groth dlnL2 = 33.32 (33.3) and maximized 33.51 while its 252-photon core gives dBIC(2Q/M0) = -13.29 with limited positive-control power (15/60 wins); and (iii) under these tests, smooth-only calibration gives insufficient grounds to treat the peaks as secure remnant modes (without claiming a global catalog false-alarm rate, an exclusion of mixed damped QPOs, a detector transfer model, a refit of Guedes+2025 conditional radius bounds, or a replication of Chen+2026 Sci. Adv. 360 Hz bispectrum / GRB 200415A). Certified across 5 rounds by GPT-6.3 Astra (max) R5 (S · E2 · [NULL], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: gamma-ray-burst-timing-forensics
batch_count: 3
uat:
  - "Gamma-ray bursts"
  - "Neutron stars"
  - "Time series analysis"
  - "High energy astrophysics"
  - "Astronomy data analysis"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-25"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/batse-short-grb-qpo-model-sensitivity-audit"
coords:
  ra_deg: 209.87
  dec_deg: -16.39
  epoch_mjd: 48448.3971
identifiers:
  - "GRB 910711 (BATSE Trigger 512 / 4B 910711)"
  - "GRB 931101B (BATSE Trigger 2615 / 4B 931101)"
  - "GRB 960616 (BATSE Trigger 5502 / 4B 960616)"
  - "CGRO/BATSE TTE"
images:
  figure: findings/assets/batse-short-grb-qpo-model-sensitivity-audit/fig2_objective_comparison_and_cox_gp.webp
  crosshair: false
  scale_label: "GRB 910711, GRB 931101B, and GRB 960616: FFT autocorrelation, achieved profile vs core unbinned Poisson gain, and time-domain Cox-GP model reversal (M32 vs 2-QPO)"
  cutout_label: "Smooth-Null Failure & Broadband Excess, Cox-GP Reversal, Blind Null vs Positive-Control Recovery (<=50 & <=100 Hz), and 68-Burst BATSE Catalog Robustness"
  cutouts:
    - src: findings/assets/batse-short-grb-qpo-model-sensitivity-audit/fig2_objective_comparison_and_cox_gp.webp
      label: "Time-domain Cox-GP reversal: Matern-3/2 beats smooth (+20.78) and reverses GRB 910711 2-QPO preference to -10.66 (-16.62 additive; Laplace -10.10 / -15.93), alongside FFT autocorrelation & unbinned Poisson comparison"
    - src: findings/assets/batse-short-grb-qpo-model-sensitivity-audit/fig1_raw_lightcurves_and_oob_excess.webp
      label: "Smooth-null failure on GRB 910711 (Eq. 5 Pearson chi2=137.3/67, p=9.4e-7) and strong out-of-QPO-band broadband excess in both GRB 910711 (1.88x, p=4.2e-5) and GRB 960616 (2.03x, p=1.3e-12), plus exact 524-count GRB 931101B"
    - src: findings/assets/batse-short-grb-qpo-model-sensitivity-audit/fig3_blind_null_vs_positive_controls.webp
      label: "Blind positive controls & null calibration showing both <=50 Hz and <=100 Hz recovery (pure 2-QPO 59/60, damped HWHM 25/26 Hz 43/60 wins / 21<=50 / 34<=100 Hz; mixed M32+damped 10/60; GRB 931101B 15/60)"
    - src: findings/assets/batse-short-grb-qpo-model-sensitivity-audit/fig4_batse_532_catalog_and_robustness.webp
      label: "BATSE duration-table census (102 other <200 ms, 7 ED Table 2, 44 total <100 ms, 23 missing T90), 68-burst broadband scan, 65-burst stack, and LAD 4+5+6 / 2-FRED / GRB 960616 robustness matrix"
summary_rows:
  - label: certified grade
    value: "S · E2 · [NULL] (Astra R5)"
    dim: "Bounded BATSE TTE broadband-variability & Cox-GP/Laplace model-sensitivity audit (GRB 910711, 931101B, 960616)"
  - label: grb 910711 (512)
    value: "dBIC +10.13 -> -10.66"
    dim: "Eq. 5 chi2=137.3/67 (p=9.4e-7), OOB 1.88x (p=4.2e-5); M32/M0 +20.78, 2Q/M32 -10.66, M32+2Q -16.62 (Laplace -10.10/-15.93)"
  - label: siblings 2615 & 5502
    value: "5502 OOB 2.03x · 2615 -13.3"
    dim: "5502 4-LAD +1Q=-9.48, LAD0+1 [-0.24,+1.84] tie (Stage-1 BF unevaluated); 2615 524-cnt ED5 33.32->33.3, core -13.29 (15/60 pwr)"
  - label: astra r5 seal
    value: "CERTIFIED (37/37 · 208/208)"
    dim: "5-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (<356 MB, 36/36 byte-identical, 0 B stderr), 208/208 pinned tamper rejections"
---

## Executive Summary

- **For astronomers:** Auditing the archival **CGRO/BATSE TTE** data for **`GRB 910711` (Trigger 512)**, **`GRB 931101B` (Trigger 2615, exact 524-count published segment)**, and **`GRB 960616` (Trigger 5502)** demonstrates that the recorded burst cores exhibit strong broadband short-timescale power relative to the smooth pulse with independent Poisson arrivals (`512`: constant-background Eq. 5 `Pearson chi2 = 137.26 / 67 dof, p = 9.39e-07`, out-of-QPO-band ratio **`1.88x`**, `p = 4.19e-05`; `5502`: `4-LAD Ch 3+4` OOB **`2.03x`**, `p = 1.34e-12`, `LAD 0+1 [95,115) ms` **`1.53x`**, `p = 2.94e-04`). Introducing a sub-millisecond aperiodic correlated process (`Matern-3/2` / `OU`) materially reverses oscillator model selection in `GRB 910711`: `2-QPO` drops from **`Delta-BIC = +10.13`** (over smooth) to **`-10.66`** (`-16.62` additive; confirmed under Laplace log-Gaussian Poisson `-10.10 / -15.93`, `LAD 4+5+6` `-21.79`, and `2-FRED` `-14.24`). Blind positive-control injections verify `98.3%` (`59/60`) `<=50 Hz` localization for pure 2-QPOs and `71.7%` (`43/60`) wins (`21/60 <=50 Hz`, `34/60 <=100 Hz`) for damped `HWHM 25/26 Hz` QPOs, while honestly showing limited sensitivity to mixed `M32 + damped` signals (`10/60 = 16.7%`) and to `GRB 931101B`'s `252`-photon core (`15/60` wins, `Delta-BIC(2Q/M0) = -13.29`). In `GRB 960616`, `4-LAD Ch 3+4 [92,123.92) ms` (`N = 1,589`) gives `Delta-BIC(M32+1Q/M32) = -9.48`, whereas the `LAD 0+1 Ch 4 [95,115) ms` (`N = 500`) window yields a bin-sensitive tie `[-0.24, +1.84]` (Laplace `-0.47`) near `1.10 kHz` that still warrants testing (explicitly leaving Chen+2026's Stage-1 `[85.0, 216.072) ms` integrated MultiNest `BF = 10^28.84` unevaluated without a common-window integral). Under these tests, smooth-only calibration gives insufficient grounds to adopt the peaks as secure neutron-star remnant modes. Independently audited across 5 rounds and certified by **`GPT-6.3 Astra (max)` R5 (`S · E2 · [NULL]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** A celebrated 2023 *Nature* study (and 2025-2026 follow-ups) reported kilohertz "vibrations" from hypermassive neutron stars in short gamma-ray bursts recorded by NASA's Compton Gamma Ray Observatory (`BATSE`), comparing the signals against a smooth burst pulse with random photon arrivals. When we checked the raw archival photon streams, we found almost twice the expected broadband flicker *outside* the claimed vibration frequencies. Once a standard fast aperiodic (non-periodic) flicker model (`Matern-3/2`) is allowed to compete directly against the smooth baseline, it fits `GRB 910711` decisively better than adding two periodic oscillators (flipping the score from `+10.1` to `-10.7`), and strongly impacts `GRB 960616` and `GRB 931101B`. This does not rule out that genuine oscillations could exist inside noisy bursts, but it shows that smooth-only comparisons do not provide a secure basis to treat these peaks as confirmed neutron-star modes.

## Key Certified Diagnostics (`GPT-6.3 Astra max` R5)

| Burst / Test | Observed Measurement | Model-Sensitivity & Control Summary | Explicit Scope Boundary |
|---|---|---|---|
| **`GRB 910711` (Trigger 512)** | Eq. 5 `chi2=137.26/67` (`p=9.39e-07`); OOB **`1.88x`** (`1.571` vs `0.834`, `p=4.19e-05`) | `M32/M0 = +20.78`; `2Q/M32 = -10.66`; `M32+2Q/M32 = -16.62` (Laplace `-10.10 / -15.93`; `LAD 4+5+6 -21.79`; `2-FRED -14.24`) | Pure 2Q `59/60 <=50 Hz`; damped `43/60` wins (`21<=50`, `34<=100 Hz`); mixed `M32+damped` low power (`10/60`) -> no general exclusion of mixed QPOs |
| **`GRB 931101B` (Trigger 2615)** | Exact `524`-count segment: ED5 printed `33.32 -> 33.3`, maximized `33.51` | Core (`252` photons): `Delta-BIC(2Q/M0) = -13.29`, `M32+2Q/M32 = -14.19` | Low core positive-control power (`15/60` wins, `14/60 <=50/100 Hz`) precludes a strong core veto |
| **`GRB 960616` (Trigger 5502)** | `4-LAD Ch3+4` OOB **`2.03x`** (`p=1.34e-12`); `LAD 0+1 [95,115)` OOB `1.53x` (`p=2.94e-04`) | `4-LAD [92,123.92) ms` (`N=1,589`): `M32/M0 +152.19`, `+1Q = -9.48`; `LAD 0+1 Ch4` (`N=500`): `M32/M0 +43.78`, `+1Q in [-0.24, +1.84]` (Laplace `-0.47`) | Feature near `1.10 kHz` remains worth testing; Chen+2026 Stage-1 `[85,216.072) ms` MultiNest `BF=10^28.84` not re-evaluated |

## Literature Audited, Scope & Reproducibility

- **Audited References:** Chirenti et al. (2023, *Nature* 613, 253), Chen et al. (2026, *ApJ* 998, 289), Tangmatitham & Nemiroff (2019, `arXiv:1903.05688`), Guedes et al. (2025, *ApJ* 983, 88), Huang, Lu & Liang (2025, `arXiv:2501.10034v2`), and Chen et al. (2026, *Sci. Adv.* 12, eaee6388).
- **Permanent Zenodo Archive (`v1.0.0`, `37`-payload sealed `bundle_p2_v5/` + verbatim `ASTRA_AUDIT_R1-R5.md`):** [10.5281/zenodo.25628399](https://doi.org/10.5281/zenodo.25628399)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `859dbb815291cf84f5aac5d508a1b6d66b0c532d4fb5fbfb9260ae6a914df8ba`):** [https://github.com/Belzedar94/batse-short-grb-qpo-model-sensitivity-audit/releases/tag/v1.0.0](https://github.com/Belzedar94/batse-short-grb-qpo-model-sensitivity-audit/releases/tag/v1.0.0)
