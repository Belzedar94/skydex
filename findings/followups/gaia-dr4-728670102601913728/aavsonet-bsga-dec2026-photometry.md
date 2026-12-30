---
parent: gaia-dr4-728670102601913728
id: aavsonet-bsga-dec2026-photometry
title: "First AAVSOnet B, V, and Sloan i' baseline photometry ahead of the January 2027 eclipse window"
kind: follow-up
author: David Jiménez Alba (@Belzedar94) & Bradley Scheve (AAVSO observer code BSGA)
date: '2026-12-30'
summary: "AAVSOnet MPO 61cm photometry by Bradley Scheve (BSGA) on 2026-12-26 UTC measures B = 15.602, V = 14.932, SI = 14.551 (phase -0.0765, 8.3 d before Jan 3 T0): fully quiescent within 0.02 mag of ASAS-SN, PS1, and Gaia DR4."
evidence:
  - label: AAVSOnet MPO 61cm B (BSGA, 2026-12-26 UTC)
    value: "15.602 +/- 0.019 mag (mean MJD 61400.2665, phase -0.0766; 2 untransformed exposures)"
  - label: AAVSOnet MPO 61cm V (BSGA, 2026-12-26 UTC)
    value: "14.932 +/- 0.018 mag (Delta V = -0.018 vs ASAS-SN V3 14.950, -0.019 vs PS1 14.951, -0.029 vs Gaia DR4 14.961)"
  - label: AAVSOnet MPO 61cm Sloan i' / SI (BSGA, 2026-12-26 UTC)
    value: "14.551 +/- 0.013 mag (Delta i' = +0.013 vs Gaia DR4 14.539; colors B-V = +0.670, V-SI = +0.381)"
  - label: Historical dip rate at phase [-0.10, -0.05]
    value: "45/76 nights (59.2%) in 2005-2025 showed dips >= 0.30 mag; Dec 26 quiescence anchors same-telescope B/V/SI zero-point ahead of Jan 3 window"
reproduce:
  command: cd findings/followups/gaia-dr4-728670102601913728/code/aavsonet-bsga-dec2026-photometry && python reproduce_bsga_followup.py
  files:
  - path: findings/followups/gaia-dr4-728670102601913728/code/aavsonet-bsga-dec2026-photometry/BSGA_P756_vstar.csv
    label: AAVSOnet MPO 61cm B, V, SI photometry (observer BSGA, 2026-12-26 UTC)
  - path: findings/followups/gaia-dr4-728670102601913728/code/aavsonet-bsga-dec2026-photometry/reproduce_bsga_followup.py
    label: Offline cross-survey baseline comparison and phase analysis
  - path: findings/followups/gaia-dr4-728670102601913728/code/aavsonet-bsga-dec2026-photometry/bsga_summary.json
    label: Machine-readable summary of weighted means, colors, and survey offsets
  data_inputs: AAVSOnet MPO 61cm (BSGA, PROJNAME=AAVSO_P756_BSGA_AUTO); ASAS-SN Sky Patrol V3; Pan-STARRS1 DR2; Gaia DR4 epoch photometry; unified optical nightly table (2005-2025)
---

## Observation

On **2026-12-26 UTC** (`JD 2461400.76464` to `2461400.78318`, mean `MJD = 61400.274`), **Bradley Scheve (AAVSO observer code `BSGA`)** obtained the first dedicated ground-based multi-band CCD photometry of **Gaia DR4 728670102601913728** through the **AAVSOnet MPO 61cm** telescope (`OBSERVAT=MPO`, `PROJNAME=AAVSO_P756_BSGA_AUTO`). The sequence comprises six untransformed (`Transformed = 0`) exposures across Johnson `B`, Johnson `V`, and Sloan `i'` (`SI`):

| Band | Epochs (`JD`) | Individual Mags | Weighted Mean (mag) | Mean `MJD` | Phase (`P = 108.82 d`, `T0 = 61408.6`) |
|---|---|---|---|---|---|
| `B` | `2461400.76464`, `2461400.76834` | `15.597 +/- 0.026`, `15.608 +/- 0.027` | **`15.602 +/- 0.019`** | `61400.2665` | `-0.0766` |
| `V` | `2461400.77217`, `2461400.77581` | `14.927 +/- 0.024`, `14.938 +/- 0.026` | **`14.932 +/- 0.018`** | `61400.2740` | `-0.0765` |
| `SI` (Sloan `i'`) | `2461400.77955`, `2461400.78318` | `14.536 +/- 0.034`, `14.554 +/- 0.014` | **`14.551 +/- 0.013`** | `61400.2814` | `-0.0764` |

Derived out-of-eclipse colors on the untransformed MPO system are **`B - V = +0.670 +/- 0.026`**, **`V - SI = +0.381 +/- 0.022`**, and **`B - SI = +1.051 +/- 0.023`**.

## Quiescent Baseline Verification

Comparing the `2026-12-26` `BSGA` photometry against three independent archival surveys shows the star was at full quiescent brightness with zero measurable dimming:

| Reference Survey & Transformation | Baseline Mag | `BSGA - Ref` (mag) | Notes |
|---|---|---|---|
| **ASAS-SN V3 direct `V`** (`n = 330` quiescent epochs, `MAD = 0.048`) | `14.950` | **`-0.018`** | Direct same-band comparison (`0.4 sigma`) |
| **Pan-STARRS1 DR2** (Tonry+2012 `V`) | `14.951` | **`-0.019`** | From quiescent `g_PS1 = 15.196`, `r_PS1 = 14.711` |
| **Gaia DR4** (Riello+2021 `V`, quiescent `G = 14.765`, `BP - RP = 0.950`) | `14.961` | **`-0.029`** | Within Riello+2021 `0.030 mag` transform scatter |
| **Pan-STARRS1 DR2** (Tonry+2012 `i_SDSS`) | `14.590` | **`-0.038`** | Untransformed `SI` vs transformed `i_SDSS` |
| **Gaia DR4** (Riello+2021 `i'`) | `14.539` | **`+0.013`** | Within Riello+2021 `0.037 mag` transform scatter |
| **Pan-STARRS1 DR2 / Gaia DR4** (`B`, Tonry+2012 / Lupton+2005) | `15.694` / `15.682` | **`-0.092` / `-0.080`** | Expected offset for untransformed `B` + low-metallicity halo host |

## Phase Context and Value for the January 2027 Window

Under Tim Lehmann's (`@TiLe08`) `P = 108.82 d`, `T0 = MJD 61408.6` (`2027-01-03.6 UTC`) ephemeris, `2026-12-26 UTC` falls at **orbital phase `-0.0765`**, exactly **`8.33 days`** before the predicted eclipse center. Across the 2005-2025 historical record (`unified_optical_nightly_clean.csv`), **45 of 76 nights (`59.2%`)** in the phase bin `[-0.10, -0.05]` showed dimming `>= 0.30 mag`. Catching the star fully quiescent at `phase = -0.0765` is consistent both with a sharp ingress occurring closer to `T0` and with the 2025-2026 phase drift reported by `@TiLe08`.

Most importantly, these `BSGA` measurements establish a precise **same-telescope, same-filter quiescent zero-point (`B, V, SI`)** right before the window opens. If the automated `AAVSO_P756_BSGA_AUTO` queue catches an eclipse over late December 2026 or January 2027, differential depths (`Delta B`, `Delta V`, `Delta SI`) referenced directly to `2026-12-26` will measure the optical reddening slope (`R_V`) and constrain occulting dust grain sizes without cross-survey zero-point uncertainty.

## Credit

Photometry acquired and reduced by **Bradley Scheve (`BSGA`)** via **AAVSOnet (MPO 61cm)**.
