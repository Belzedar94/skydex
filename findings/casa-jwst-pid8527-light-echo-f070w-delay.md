---
id: casa-jwst-pid8527-light-echo-f070w-delay
name: "Cassiopeia A JWST PID 8527 Light Echo: 0.7 Micron Light Trails the 4.4 Micron Dust Echo by Weeks (with Frozen Dec 29 o044 Test)"
short_description: "JWST PID 8527 Cas A light echo: 0.7um trails 4.4um dust by weeks (24/24 pairs) + frozen Dec 29 o044 test (A·E1)"
subtitle: "JWST NIRCam Luna Field (A·E1 [PHYS]): +12.97 +/- 0.91 (24/24 Pairs, 0/35 Prompt Sims, 683 mas Shift) · Frozen Dec 29 o044 Prediction"
claim: "In 12 training epochs plus retrospective July hold-out o027 of public JWST NIRCam monitoring (PID 8527, PI Peek; 76 Level 3 mosaics verified against STScI S3 SCI digests) of the Cassiopeia A Luna light echo (201,709 active dusty pixels in the common module B footprint), 0.7 micron (F070W) fluctuations trail the 4.4 micron (F444W) heated-dust echo on a timescale of weeks, giving a model-free antisymmetric pair statistic of +12.97 +/- 0.91 (x 10^-3) across 3 to 35 day baselines with 24/24 epoch pairs positive and 0/35 pre-selection prompt-only simulations exceeding it (max 1.38 x 10^-3; worst-case 30-40 arcsec block error 1.49 x 10^-3; cleanly separated from raw 0-60 d response strength 29.0 +/- 2.4). Bodily shifting F070W along the 18.0 mas/d echo propagation vector requires 683 mas (667 mas strict support) to cancel the delay, exceeding inter-filter stellar registration residuals (<= 8.7 mas) by nearly two orders of magnitude, and a strictly training-only fit predicts 7.05 (x 10^-5) for retrospective July epoch o027 against 6.93 +/- 0.98 observed (zero lag predicts 0). Certified VERDICT: ASTRA_CERTIFIED_P2_EUREKA across three GPT-6.3 Astra (max) rounds (A · E1 · [PHYS] for the weeks-scale delay; B · E1 · [PHYS] for early UV heating plus delayed scattered supernova light; B · E1 · [NULL] for disfavoring tested SN 1999em / SN 2005cs plateau curves and prompt-only light). Honest E1 caveats are explicitly disclosed: NIRCam module A shows no independent detection (0.95 +/- 1.10), F200W comparison fields show unexplained opposite signs (Maki +12.2, 26/26; Greebo -6.5, 0/24), and a distributed differential dust-depth model fits with chi2 ~ 9.4. An executable prospective test (prospective/spec.json amendment 1, build_epoch.py, evaluate.py; 31/31 rehearsals + 21/21 synthetic FITS tests passed) is frozen 7 days ahead of the scheduled public release of proprietary epoch o044 (2026-12-29 10:01 UTC; predicting [9.3, 17.0] x 10^-3 and long < near at >= 80% joint coverage)."
claim_type: characterization
status: candidate
known_host: true
kind: supernova-light-echo-interband-lag
uat:
  - "Supernova remnants"
  - "Light echoes"
  - "Interstellar dust"
  - "James Webb Space Telescope"
  - "Core-collapse supernovae"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-22"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/casa-jwst-pid8527-light-echo-f070w-delay"
coords:
  ra_deg: 350.8625
  dec_deg: 56.8308
  epoch_mjd: 60950.0
identifiers:
  - "Cassiopeia-A-Luna-Echo"
  - "JWST-PID-8527"
  - "JWST-PID-8527-o044"
  - "JWST-PID-8527-o045"
images:
  figure: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig5_calibration.webp
  crosshair: false
  scale_label: "Response strength vs calibrated delay across 35 pre-selection prompt simulations (0/35 exceedances), 683 mas cancellation shift along echo propagation, and NIRCam module B vs module A split"
  cutout_label: "JWST PID 8527 Cas A Luna Light Echo Movie, Multi-Lag Response Kernel, Supernova Light-Curve Comparisons, Robustness Diagnostics, and Delay Calibration / Module Split"
  cutouts:
    - src: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig5_calibration.webp
      label: "Separation of response strength from delay (observed +13.0 vs 0/35 prompt simulations), directional translation curve reaching zero only at 683 mas along echo motion, and honest NIRCam module B vs module A (0.95 +/- 1.10) split"
    - src: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig1_echo_movie.webp
      label: "JWST NIRCam F444W moving dust echo frames (days 0, 75, 140 top; days 41, 56, 70 bottom) in the Cassiopeia A Luna field (30 arcsec zoom with 20 arcsec scale bar)"
    - src: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig2_response.webp
      label: "Recovered F070W response kernel to unit F444W echo across -75 to +105 day lags alongside 60 sky shifts and Greebo/Maki F200W comparison fields"
    - src: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig3_lightcurves.webp
      label: "Comparison of the recovered F070W delay curve against R-band supernova light curves (Ia/IIb curves consistent; tested II-P plateau templates SN 1999em / SN 2005cs and zero-lag prompt model disfavored)"
    - src: findings/assets/casa-jwst-pid8527-light-echo-f070w-delay/fig4_robustness.webp
      label: "Temporal and spatial robustness splits (leave-one-epoch-out, east/west halves, brightness cuts, PSF cross-convolution, and windowed centroid dependence)"
summary_rows:
  - label: luna f070w delay
    value: "A · E1 · [PHYS] (+12.97 +/- 0.91)"
    dim: "24/24 short-baseline pairs positive (x 10^-3); 0/35 prompt sims; 683 mas cancellation vs <= 8.7 mas registration"
  - label: frozen o044 test
    value: "Public 2026-12-29 10:01 UTC"
    dim: "Executable prospective/spec.json (RA 350.8625 deg): [9.3, 17.0] x 10^-3 & long < near at >= 80% joint coverage"
  - label: honest e1 caveats
    value: "Mod A null · F200W · depth"
    dim: "Module A 0.95 +/- 1.10; Maki +12.2 vs Greebo -6.5 unexplained; distributed dust-depth model fits chi2 ~ 9.4"
  - label: astra r3 verdict
    value: "ASTRA_CERTIFIED_P2_EUREKA"
    dim: "63/63 Cold 1T==4T byte-exact, 101/101 tamper + 10/10 broken evaluators + 4/4 metadata + 31/31 rehearsals PASS"
---

## Summary

Using `12` training epochs plus retrospective July hold-out `o027` of public JWST NIRCam monitoring (`PID 8527`, PI Peek; `76` public Level 3 mosaics verified against STScI S3 SCI array digests), we find that in the common NIRCam module B footprint of the Cassiopeia A `Luna` light echo (`201,709` active dusty pixels), `0.7 micron` (`F070W`) fluctuations trail the `4.4 micron` (`F444W`) heated-dust echo on a timescale of weeks, with a model-free antisymmetric pair statistic of **`+12.97 +/- 0.91 (x 10^-3)`** (`24/24` pairs positive, `0/35` pre-selection prompt-only simulations reaching it, **`683 mas`** directional cancellation shift vs `<= 8.7 mas` stellar registration, and a strictly training-only July `o027` forecast of `7.05` vs `6.93 +/- 0.98` observed).

- **Permanent Zenodo Archive (`v1.0.0`, 62 sealed files + Astra R1-R3 audits):** [10.5281/zenodo.25519932](https://doi.org/10.5281/zenodo.25519932)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/casa-jwst-pid8527-light-echo-f070w-delay/releases/tag/v1.0.0](https://github.com/Belzedar94/casa-jwst-pid8527-light-echo-f070w-delay/releases/tag/v1.0.0)

## Certified Claims & Honest E1 Caveats (`GPT-6.3 Astra max` R3: `ASTRA_CERTIFIED_P2_EUREKA`)

| Component | Audited Result | Scale v1.0 Grade |
|---|---|---|
| **Weeks-Scale `F070W` Delay in Common `Luna` Footprint** | Pair statistic `+12.97 +/- 0.91 (x 10^-3)` (`24/24` pairs positive; `0/35` prompt simulations, max `1.38`; worst-case 30-40" block error `1.49`); cleanly separated from response strength (`29.0 +/- 2.4`); `683 mas` cancellation shift along echo motion; training-only July `o027` forecast `7.05` vs `6.93 +/- 0.98` observed | **`A · E1 · [PHYS]`** |
| **Early Heating + Scattered Supernova Light Reading** | Physically credible early UV heating + delayed scattered light, but degenerate with distributed differential dust-depth weighting (`~0.02-0.03 pc` at `85 deg`, `chi2 ~ 9.4`) | **`B · E1 · [PHYS]`** |
| **Tested II-P Plateau & Prompt-Only Rejection** | Tested R-band plateau templates (`SN 1999em` `193.2/10`, `SN 2005cs` `229.6/10`) and prompt-only light (`306.2/11`) disfavored vs Ia/IIb templates (`17.1-21.6`); conditional on tested curves & transfer model | **`B · E1 · [NULL]`** |

**Why E1 (and not E2):** NIRCam module A shows no independent confirmation (`0.95 +/- 1.10 x 10^-3`, local ratio `0.9`), the `F200W` comparison fields show unexplained opposite signs (`Maki +12.2`, `26/26` positive; `Greebo -6.5`, `0/24` positive), and differential dust depth remains a viable physical rival.

## Frozen Executable Prospective Test (Locked `2026-12-22`, 7 Days Before `o044` Release)

`prospective/spec.json` (amendment 1, full-precision `RA = 350.8625 deg`), `prospective/build_epoch.py`, and `prospective/evaluate.py` are sealed before any proprietary pixels of **`o044` (public `2026-12-29 10:01 UTC`)** or **`o045` (public `2027-01-13 14:40 UTC`)** are released:
- **Test 1:** Pair statistic (`o044` with `o042, o043`) inside **`[9.3, 17.0] x 10^-3`** at `>= 80%` joint pair coverage.
- **Test 2:** Long-baseline (`o041`, `35-50 d`) strictly below near-baseline (`o043`, `3-20 d`).
- Certified across `31/31` boundary rehearsals and `21/21` synthetic FITS builder tests in `ASTRA_AUDIT_R3.md`.
