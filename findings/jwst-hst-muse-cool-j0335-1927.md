---
id: jwst-hst-muse-cool-j0335-1927
name: "COOL J0335-1927: Multi-Observatory Spectroscopic Source Identifications (JWST + HST + VLT/MUSE) & Multi-Plane Lens Benchmark"
short_description: "Multi-observatory JWST, HST, and dual-program VLT/MUSE spectroscopic source identifications (z=1.0847, 1.1948, 3.2658, 5.044) in wide-separation cluster lens COOL J0335-1927"
subtitle: "JWST PID 6675 + HST PID 17726 + VLT/MUSE 115.282P & 116.28NR · 4 background source redshifts + cluster core · Cross-model certified S · E2 · [OBJ]"
claim: "Reports multi-observatory (JWST NIRCam PID 6675, HST ACS/WFC PID 17726, and two independent ESO VLT/MUSE programs 115.282P.001 [10,474.4 s coadd + OB1] and 116.28NR.001 [2,565.2 s]) spectroscopic strong-lensing source identifications and a dense-root multi-plane lensing benchmark in the 23.3 arcsec wide-separation cluster-lensed quasar COOL J0335-1927 (ICRS RA = 53.766818 deg, Dec = -19.464601 deg, z_QSO = 3.270), expanding Napier et al. (2023, ApJL 954, L38; 4-family, 1-spec-z ground model). Primary certified findings (S · E2 · [OBJ]): (1) resolved [O II] 3727/3729 doublet across all 3 System 3 images at z = 1.1948 replicated in both MUSE programs (115 S = 21.63, 14.50, 20.06, dBIC_cov = +220.2, +137.1, +228.7; 116 S = 12.16, 6.60, 8.39); (2) resolved [O II] doublet across System 4em at z = 1.08466 including newly discovered central counter-images 4.3c and 4.4d flanking cluster elliptical G02 (115 S = 54.24, 25.52, 10.75, 7.72; 116 S = 35.14, 13.77, 5.38, 4.54; corroborated by [Ne III], H-zeta, H-delta, H-gamma on 4.1em/4.2em in 115, with 4x at z = 1.08616 excluded and G02_core negative); (3) System 2 UV ISM absorption stack at z_ISM = 3.2658 +- 0.001 (Si II 1260, C II 1334, Si II 1527, Al II 1671 across 359 bins, 12.95 local scatter units, 0/250 blank triples, distinct from z_QSO = 3.270); (4) newly discovered bright asymmetric Ly-alpha emitter 5.1 (LAE5a) at z = 5.044 replicated across both MUSE programs (115 S = 47.45, 116 S = 22.46; multi-start sky-covariance dBIC vs [O II] = +105.91 in 115 and +26.45 in 116; sky PA 49.1/51.4 deg aligned within 1.8-4.0 deg of local amplification eigenvector 47.3 deg; undetected in all 6 HST+JWST bands); and (5) cluster core kinematics (N = 19, z_med = 0.41790, sigma_v = 661.1/679.2 km/s), two-program MUSE remeasurement of Napier et al. (2023)'s intervening z = 1.486 [O II] emitter Pert149 at z = 1.4861 (1.93 arcsec NE of QSO C) with recursive two-plane deflection testing, and dense-root multi-plane lens models (fiducial dPIE2+G01 RMS = 0.1116 arcsec; 59/60 clean MC draws, Delta t_AB = +556.7 +27.7/-38.8 d, Delta t_AC = -161.5 +52.4/-49.9 d). Two propositions are explicitly separated as Conditional Hypotheses (S · E1 · [OBJ]): candidate fifth-family counter-image pairing 5.1+5.2 / merged-fold interpretation (5.2 joint S = 5.14, 0/100 blanks, 2/1,295 strict unrounded field matches) and tentative 4.1em/4.2em to Napier 4.1N/4.2N stellar bridge continuity. Certified byte-exact across dual hostile audits (Gemini 4 Neon XHigh Pass 4 + GPT-6.3 Astra max Round 3 VERDICT: ASTRA_CERTIFIED_P2_EUREKA; 36/36 manifest, 1,208 lens roots verified independently)."
claim_type: discovery
status: candidate
kind: strong-gravitational-lens-dspl
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-hst-muse-cool-j0335-1927"
coords:
  ra_deg: 53.766818
  dec_deg: -19.464601
identifiers:
  - "COOL J0335-1927"
  - "COOLJ0335-1928"
  - "JWST PID 6675 COOL J0335-1927"
  - "HST PID 17726 COOL J0335-1927"
images:
  figure: findings/assets/jwst-hst-muse-cool-j0335-1927/hero_cool_j0335.webp
  crosshair: false
  scale_label: "30" x 30" JWST NIRCam + HST ACS + VLT/MUSE 115.282P/116.28NR field around COOL J0335-1927 (z_l = 0.41790, z_QSO = 3.270)"
  cutout_label: "Multi-Observatory Hero Plate, Cross-Program MUSE Spectroscopy, and Dense-Root Multi-Plane Lens Models & Time Delays"
  cutouts:
    - src: findings/assets/jwst-hst-muse-cool-j0335-1927/hero_cool_j0335.webp
      label: "30" x 30" JWST NIRCam (F115W/F150W/F444W) + HST ACS (F435W/F625W) + VLT/MUSE composite with Sys 1-4, newly discovered z = 5.044 Ly-alpha emitter 5.1, Pert149 (z = 1.4861), and 30 multi-band object stamps"
    - src: findings/assets/jwst-hst-muse-cool-j0335-1927/spectra_replication.webp
      label: "Independent dual-program VLT/MUSE (115.282P & 116.28NR) vacuum spectroscopy confirming Sys 4em (z = 1.08466 [O II]), Sys 3 (z = 1.1948 [O II]), Sys 2 (z_ISM = 3.2658 UV absorption stack), and 5.1 (z = 5.044 asymmetric Ly-alpha, dBIC vs [O II] = +105.9 / +26.5)"
    - src: findings/assets/jwst-hst-muse-cool-j0335-1927/lens_model_delays.webp
      label: "Dense-root multi-plane lens modeling: rival BIC* comparison (inadmissible rivals hatched), retrospective holdout scan (z = 0.65-6.50), 59/60 clean MC time-delay forecasts (Delta t_AB = +556.7 d, Delta t_AC = -161.5 d), and 0/100 matched blank controls"
summary_rows:
  - label: multi-plane spec-z
    value: "z = 1.0847 · 1.1948 · 3.2658 · 5.044"
    dim: "Dual VLT/MUSE (115.282P & 116.28NR) + cluster core N=19 (z_med=0.41790) + Pert149 (z=1.4861)"
  - label: new z=5.044 emitter
    value: "5.1 (LAE5a): S = 47.45 / 22.46 · dBIC +105.9 / +26.5"
    dim: "Asymmetric Ly-alpha over [O II]; sky PA 49.1/51.4 deg aligned w/ amp axis 47.3 deg; 6-band dark"
  - label: lens models & delays
    value: "RMS = 0.1116" · dt_AB = +556.7 d · dt_AC = -161.5 d"
    dim: "Dense 241x241 roots (1,208 verified); recursive 2-plane Pert149; 5-scenario controlled ensemble"
  - label: certification & doi
    value: "Primary S · E2 · [OBJ] | Conditional S · E1 · [OBJ]"
    dim: "Cross-model certified (Neon XHigh + GPT-6.3 Astra max R3); 36/36 manifest; Zenodo 10.5281/zenodo.25257452"
---

## Summary

**COOL J0335-1927** (`RA = 53.766818 deg`, `Dec = -19.464601 deg`) is a wide-separation (`23.3"`) cluster-lensed triple quasar (`z_QSO = 3.270`, foreground cluster `z_l = 0.4179`) originally modeled by Napier et al. (2023, *ApJL*, 954, L38) from Magellan ground-based imaging and long-slit spectroscopy of the quasar, cluster members, and an intervening `z = 1.486` `[O II]` emitter near QSO C (`Pert149`), leaving all three background arc families (`Sys 2`, `Sys 3`, `Sys 4`) at model-estimated redshifts.

Combining public **JWST NIRCam (`PID 6675`, PI Dahle)**, **HST ACS/WFC (`PID 17726`, PI Dahle)**, and **two independent ESO VLT/MUSE programs (`115.282P.001`, `10,474.4 s` coadd + `OB1`, and `116.28NR.001`, `2,565.2 s`)**, we deliver a fully offline-reproducible spectroscopic and multi-plane strong-lensing benchmark:

1. **System 3 (`z = 1.1948`):** Spatially resolved `[O II] 3727.092/3729.875` doublet replicated across all 3 images in both MUSE programs (`115`: `S = 21.63, 14.50, 20.06`, sky-covariance `dBIC_cov = +220.2, +137.1, +228.7`; `116`: `S = 12.16, 6.60, 8.39`, `dBIC_cov = +63.2, +5.7, +41.0`).
2. **System 4em (`z = 1.08466`):** Resolved `[O II]` doublet across bright knots `4.1em`, `4.2em` and newly discovered central counter-images `4.3c`, `4.4d` flanking cluster elliptical `G02` (`115`: `S = 54.24, 25.52, 10.75, 7.72`; `116`: `S = 35.14, 13.77, 5.38, 4.54`), corroborated by `[Ne III] 3869`, `H-zeta`, `H-delta`, and `H-gamma` on `4.1em/4.2em` in program `115` (`4x` at `z = 1.08616` explicitly excluded; `G02_core` negative).
3. **System 2 (`z_ISM = 3.2658 +- 0.001`):** Four stacked UV ISM absorption lines (`Si II 1260`, `C II 1334`, `Si II 1527`, `Al II 1671`) across 359 bins (`z = 3.2490-3.2848`) peaking at `12.95` local scatter units (`0/250` random blank triples), distinct from `z_QSO = 3.270`.
4. **Newly Discovered `5.1` (`LAE5a`, `z = 5.044`):** Bright asymmetric Lyman-alpha emitter replicated in both MUSE programs (`115 S = 47.45`, `116 S = 22.46`; multi-start sky-covariance `dBIC_vs_OII = +105.91` and `+26.45`, robust to width/mask stress tests), deconvolved sky PA `49.14/51.35 deg` aligned within `1.8-4.0 deg` of the local lensing amplification eigenvector (`47.33 deg`), undetected in all 6 HST+JWST bands.
5. **Cluster Core, `Pert149` & Multi-Plane Mass Models:** Selected cluster core (`N = 19`, `z_med = 0.41790`, `sigma_v = 661.1/679.2 km/s`), two-program MUSE remeasurement of Napier et al. (2023)'s `Pert149` at `z = 1.4861` (`1.93"` NE of QSO C) with recursive two-deflector-plane ray tracing (`+3.0 to +7.2 d` AC shift vs `+29.8 to +86.9 d` projected proxy), and dense-root (`241 x 241`) lens models (`fiducial dPIE2+G01 RMS = 0.1116"`, `59/60` clean MC draws with `Delta t_AB = +556.7 +27.7/-38.8 d`, `Delta t_AC = -161.5 +52.4/-49.9 d`; strictly controlled 5-scenario ensemble transparently showing that adding `Sys 5` widens spans).

## Calibrated Scope, Caveats & Independent Certification

- **Primary Certified Claim (`S · E2 · [OBJ]`):** Individual multi-observatory spectroscopic source identifications (`Sys 3`, `Sys 4em`, `Sys 2`, `5.1`, `Pert149`, cluster core) and reusable dense-root multi-plane benchmark.
- **Conditional Hypotheses (`S · E1 · [OBJ]`):** Two propositions remain explicitly conditional pending deeper IFU spectroscopy and connected-vs-disconnected light modeling: (a) candidate fifth-family counter-image pairing `5.1 + 5.2` and merged-fold morphology (`5.2` unrounded joint `S = 5.14`, `0/100` matched blanks, `2/1,295` strict unrounded field matches), and (b) tentative stellar bridge continuity between `4.1em/4.2em` and Napier et al.'s `4.1N/4.2N` continuum positions.
- **Cross-Model Audit & Nonblocking Errata Disclosure:** Independently audited offline by **`GPT-6.3 Astra (max)` Round 3 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**, confirming `36/36` manifest SHA-256 checks, `4/4` byte-exact cold replay outputs (`exit 0`, `0`-byte `stderr`), and `1,208` independently recovered lens roots. Per the Round-3 referee record (`ASTRA_AUDIT_COOL_J0335_1927_R3.md`), three nonblocking editorial errata in the sealed Pass-4 bundle are explicitly noted: `w200` RMS is `0.1249"` as stored in JSON (prose printed `0.117"`), the bundled field matcher applies a `2e-5` floating-point tolerance (strictly unrounded independent matching gives the identical `2/1,295` count), and minor legend overlaps in Figs. 2A/2C/3C are restored in the audit record.

## Permanent Archives & Reproduction

- **Zenodo Complete Raw FITS Archive (`43/43` files, `580.5 MB`):** [10.5281/zenodo.25257452](https://doi.org/10.5281/zenodo.25257452)
- **GitHub Repository (`v1.0.0`):** [https://github.com/Belzedar94/jwst-hst-muse-cool-j0335-1927](https://github.com/Belzedar94/jwst-hst-muse-cool-j0335-1927) · [Release v1.0.0](https://github.com/Belzedar94/jwst-hst-muse-cool-j0335-1927/releases/tag/v1.0.0)
