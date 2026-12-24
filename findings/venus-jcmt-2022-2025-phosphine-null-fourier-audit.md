---
id: venus-jcmt-2022-2025-phosphine-null-fourier-audit
name: "Four-Campaign JCMT Venus Phosphine Null (2022-2025), Calibrated Working Limit, Fourier Overfitting Audit & Apr-May 2025 SO2/HDO"
short_description: "Four-campaign JCMT Venus PH3 null (2022-2025, 0.32+/-0.51), calibrated 1.35 limit & Fourier overfitting audit"
subtitle: "B·E2 [NULL] (PH3 0.32+/-0.51; Limit 1.35) · A·E2 [INFRA] (Fourier 31-50% Blanks >5x) · B·E1 [PHYS] (2025 SO2/HDO) · Astra R4"
claim: "Across 2,616 public CADC raw JCMT Namakanui Venus files spanning four campaigns (M22AL006 and R25AP008: Feb 2022, Jul 2023, Aug-Sep 2023, Apr-May 2025; 551 scans per polarisation), a steady, centered, beam-weighted 3.6 km/s Gaussian fit at PH3 266944.5136 MHz in the Venus frame shows no significant absorption: 0.32 +/- 0.51 in units of 1e-4 of the continuum (43/174 matched blanks at least as deep; B · E2 · [NULL]), while Venus HDO and SO2 recover cleanly across velocity sign reversal. Under a full-chain injection calibration across 8 widths (1.5-12 km/s), 4 depths, both fixed and moved designs, and all 896 subgroup checks propagated at round-trip float64 precision, the numerical working limit at 3.6 km/s is 1.35 (1.375 if a pooled 2.03% ozone sideband proxy applies; ~10 ppb [6-16 ppb] under a simple well-mixed LTE model; B · E2 · [NULL] for the numerical rule, E1 for >=95% future coverage) and 4.17 at 12 km/s (27.59 ppb). In a Fourier cleaning recipe reconstructed from Tang et al. (arXiv:2611.18271), removing 90-99% of modes and scaling by residual MAD produces apparent >5x dips at 31-50% of blank frequencies and 36-48% of pure white noise vs 0% using empirical blank scatter (A · E2 · [INFRA]). In Apr-May 2025 (beyond Tang et al.), SO2 is low (2.0 +/- 1.9) and HDO is high (8.0 +/- 1.7), resembling Feb 2022 (B · E1 · [PHYS]). Leaves broad wings (>12 km/s), variable/shifted/localized PH3, abundances below ~6-16 ppb, and the 2017 feature open, makes no biological claim, and does not claim any observing-team feature is noise. Certified across 4 rounds by GPT-6.3 Astra (max) R4 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: upper-limit
status: non-detection
known_host: true
kind: planetary-submillimeter-spectroscopy-null
uat:
  - "Venus"
  - "Planetary atmospheres"
  - "Millimeter astronomy"
  - "Submillimeter astronomy"
  - "Atmospheric composition"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-24"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/venus-jcmt-2022-2025-phosphine-null-fourier-audit"
coords:
  ra_deg: 281.39152
  dec_deg: -16.29563
  epoch_mjd: 59611.7847
identifiers:
  - "Venus"
  - "JCMT M22AL006"
  - "JCMT R25AP008"
  - "PH3 266944.5136 MHz"
  - "SO2 267537.458 MHz"
  - "HDO 266161.070 MHz"
images:
  figure: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig1_lines_by_campaign.webp
  crosshair: false
  scale_label: "Four-campaign JCMT Venus matched-template velocity scans (FWHM 3.6 km/s) showing HDO and SO2 detections vs PH3 consistent with noise (0.32 +/- 0.51 in 1e-4 of continuum)"
  cutout_label: "Campaign-by-Campaign HDO/SO2/PH3 Scans, Fourier Overfitting Audit, Calibrated Width Limits, 2022-2025 SO2/HDO Timeline, and 174 Blank Positions"
  cutouts:
    - src: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig1_lines_by_campaign.webp
      label: "Four-campaign JCMT template scans (3.6 km/s): HDO and SO2 appear cleanly at 0 km/s in the Venus frame while PH3 shows 0.32 +/- 0.51 (orange shows an injected depth-2.5 test line)"
    - src: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig2_fourier_audit.webp
      label: "Fourier cleaning audit: removing 90-99% of Fourier modes yields 31-50% >5x blank dips (36-48% on pure white noise) using residual MAD vs 0% using empirical blank scatter"
    - src: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig3_limit_by_width.webp
      label: "Full-chain calibrated working limits from 1.5 to 12.0 km/s (3.6 km/s: 1.35 / ~10 ppb [6-16 ppb]; 12 km/s: 4.17 / 27.59 ppb) alongside illustrative 2017 and slide references"
    - src: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig4_so2_hdo_timeline.webp
      label: "2022-2025 daily and campaign-mean SO2 and HDO depths (43 shared dates with Tang et al. + 3 singleton dates + 9 new Apr-May 2025 dates resembling Feb 2022)"
    - src: findings/assets/venus-jcmt-2022-2025-phosphine-null-fourier-audit/fig5_blank_positions.webp
      label: "Distribution of 174 matched blank positions around PH3 (43/174 >= 0.32; unequal lower/upper scatter) and conditional injected-line recoveries for illustrative slide inputs"
summary_rows:
  - label: ph3 null & limit
    value: "0.32 +/- 0.51 · Limit 1.35"
    dim: "B · E2 · [NULL] (Astra R4): steady centered 3.6 km/s Gaussian across 551 scans/pol; conditional 1.375 with 2.03% O3 proxy (~10 ppb [6-16])"
  - label: fourier audit
    value: "A · E2 · [INFRA] (31-50% >5x)"
    dim: "90-99% Fourier removal gives 31-50% blank & 36-48% white-noise >5x dips under residual MAD vs 0% under blank scatter"
  - label: calibration & parity
    value: "128/128 · 896/896 · <1e-8"
    dim: "Full-chain calibration across 8 widths (1.5-12 km/s), exact 2023 SO2/HDO scan parity (0.67-1.20), float64 propagation verified"
  - label: 2025 so2 & hdo
    value: "B · E1 · [PHYS] (Apr-May 2025)"
    dim: "SO2 2.0 +/- 1.9, HDO 8.0 +/- 1.7 (resembling Feb 2022); pre-specified Campaign 5 scoring rules with 2.500 tie precedence"
---

## Executive Summary

- **For astronomers:** We analyze `2,616` public CADC raw JCMT Namakanui Venus files spanning four campaigns (`M22AL006` and `R25AP008`: Feb 2022, Jul 2023, Aug-Sep 2023, and Apr-May 2025; `551` scans per polarisation across `52` dates in the primary fit, plus `3` singleton 2023 dates in the daily comparison series). Fitting a steady, centered, beam-weighted `FWHM = 3.6 km/s` Gaussian template at `PH3` `266944.5136 MHz` in the Venus frame yields **`0.32 +/- 0.51`** (in `1e-4` of continuum; `43/174` matched blanks are at least as deep; **`B · E2 · [NULL]`**), while Venus `HDO` and `SO2` are cleanly recovered across the 2023 velocity sign reversal. A full-chain injection calibration (injecting the line before ripple covariance learning and blank measurement across 8 widths `1.5-12 km/s`, 4 depths, fixed and moved designs, and all 896 subgroup checks) sets a numerical working limit at `3.6 km/s` of **`1.35`** (`1.375` conditionally if the pooled `2.03%` ozone sideband leakage proxy applies, passing `K5 < 1.4`; roughly **`10 ppb` [`6-16 ppb`]** under a simple well-mixed LTE model; **`B · E2 · [NULL]`** for the numerical rule, `E1` for future unseen coverage). Reconstructing the Fourier ripple-removal recipe from Tang et al. (`arXiv:2611.18271`) shows that removing `90-99%` of modes makes **`31% to 50%`** of blank frequencies (`36-48%` on pure white noise) exceed `5x` the post-cleaning residual MAD, versus **`0%`** when scaled by blank-depth scatter (**`A · E2 · [INFRA]`**). Extending beyond Tang et al.'s 2022-2023 sample, April-May 2025 shows low `SO2` (`2.0 +/- 1.9`) and elevated `HDO` (`8.0 +/- 1.7`), resembling Feb 2022 (**`B · E1 · [PHYS]`**). Independently audited across 4 rounds and certified by **`GPT-6.3 Astra (max)` R4 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** After years of debate over whether phosphine gas (`PH3`) exists in Venus's clouds, four years of public JCMT radio telescope observations (2022-2025) are now openly archived. Using a matched velocity-tracking filter that cleanly detects Venus's known water (`HDO`) and sulfur dioxide (`SO2`) lines across every campaign, we find no steady, narrow phosphine signal (`0.32 +/- 0.51`, indistinguishable from empty reference channels) and calibrate an empirical working limit around `~10 ppb` (`6-16 ppb` model range). We also demonstrate mathematically why aggressive Fourier ripple-filtering (`90-99%` mode removal) creates `> 5x` phantom dips on `31-50%` of empty frequencies whenever post-cleaning residual noise is used as the error bar. This does not rule out broad deep-cloud wings, transient bursts, or lower abundances, and makes no claim about life.

## Four Graded Claims (`GPT-6.3 Astra max` R4 Certified)

| Claim | Scale v1.0 Grade | Key Quantitative Result | Explicit Scope / Caveat |
|---|---|---|---|
| **1. Four-campaign `PH3` non-detection** | **`B · E2 · [NULL]`** | `0.32 +/- 0.51` (`1e-4` continuum, `3.6 km/s`), `43/174` blanks `>=` measured | Steady, centered, beam-weighted Gaussian at `266944.5136 MHz` only |
| **2. Calibrated `3.6 km/s` working limit** | **`B · E2 · [NULL]`** | **`1.35`** unscaled (`1.375` with `2.03%` O3 proxy); `4.17` at `12 km/s` (`27.59 ppb`) | Numerical rule on this grid (`E2`); general `>= 95%` coverage on new data stays `E1` |
| **3. Fourier residual-MAD overfitting audit** | **`A · E2 · [INFRA]`** | **`31-50%`** blanks (`36-48%` pure white noise) `> 5x` residual MAD (`90-99%` cut) vs **`0%`** blank scatter | Tests residual-MAD denominator only; Tang+2026 used injected-line errors; credits Greaves (`arXiv:2411.04078`) |
| **4. Apr-May 2025 `SO2` / `HDO` state** | **`B · E1 · [PHYS]`** | `SO2 = 2.0 +/- 1.9`, `HDO = 8.0 +/- 1.7` (resembling Feb 2022; `6/9` days `NU1` HDO damaged) | Width/estimator-dependent indication; pre-specified Campaign 5 falsification rules locked |

## Priority, Credit & Scope Boundaries

- **Observing team & prior art credited explicitly:** Preliminary phosphine findings (including broad absorption) from these JCMT campaigns have been announced by the observing team (Clements `arXiv:2409.13438`, Bains et al. `doi:10.3389/fspas.2024.1372057`, NAM 2023/2025 slides, EPSC2026-1119); our Gate V0 search located no public independent PH3 reduction as of `2026-12-24` (scheduled V0 refreshes `2027-01-25` and `2027-04-15`). **Tang et al.** (`arXiv:2611.18271`, *MNRAS* `doi:10.1093/mnras/stag2206`) hold priority for 2022-2023 `SO2`/`HDO` (`43` shared dates); **Greaves** (`arXiv:2411.04078`) holds prior credit for bright-planet false-line studies; **Ricardo Pinho** (`Zenodo 25209426` / concept `25192116`, CC BY 4.0) is credited for the `gls.py` reader; **HITRAN2024** (`Gordon et al. 2026`), CDMS, JPL, and Pioneer Venus PDS tables supply line and atmospheric parameters.
- **What is NOT claimed:** Absence of phosphine on Venus; any constraint on broad wings (`> 12 km/s`), shifted, intermittent, or localized absorption, abundances below `~6-16 ppb`, or the 2017 detection; falsification of any observing-team dip; or any biological claim. Extra-tuning set `X4` (`SO2 ~ -11 +/- 3.5`) and `PH3`-IF sideband gain / measured spectrometer response remain explicitly open.
- **Permanent Zenodo Archive (`v1.0.0`, `95`-file sealed `bundle_p2_v4/` + verbatim `ASTRA_AUDIT_R1-R4.md`):** [10.5281/zenodo.25601901](https://doi.org/10.5281/zenodo.25601901)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/venus-jcmt-2022-2025-phosphine-null-fourier-audit/releases/tag/v1.0.0](https://github.com/Belzedar94/venus-jcmt-2022-2025-phosphine-null-fourier-audit/releases/tag/v1.0.0)
