---
id: vlt-muse-desi043-highz-dspl
name: "DESI-043.5347-28.7960 (Lens17): Candidate High-Redshift Double-Source-Plane Strong Gravitational Lens (z_l = 0.622, z_s1 = 3.655, z_s2 = 4.906)"
short_description: "Candidate high-z DSPL behind z_l = 0.622: z = 3.655 Lya quad + z = 4.906 Lya radial-outer pair in VLT/MUSE"
subtitle: "ESO VLT/MUSE (3 nights, 7,307 s) + DES DR2 · B1-B4 quad (7.5-12.1s) + A1-A2 pair (65.2s / 13.1s) · Holdout 0.17\" · Cross-model certified S+ · E2 · [OBJ]"
claim: "Identifies and verifies two distinct multiply-imaged high-redshift Lyman-alpha source-plane candidates behind the known galaxy-group deflector DESI-043.5347-28.7960 (DES J025408.33-284745.5, ESO VLT/MUSE Lens17; ICRS RA = 43.534724 deg, Dec = -28.795976 deg; photometric lens candidate in Huang et al. 2021, arXiv:2005.04730; lens-only z_l = 0.62217 +/- 0.00022 with zero reported source redshifts in Lin et al. 2026, 2026ApJS..286....9L) using archival 3D ESO VLT/MUSE integral-field spectroscopy (7,306.6 s across 3 nights in 2023-2024; ESO programs 111.24P8, 112.2614, 113.267Q) and NOIRLab DES DR2 native-pixel imaging. Source Plane B (z_s1,Lya = 3.65519 iterative Ciddor vacuum peak, lambda_vac = 5659.17861 A) is a four-image Einstein quad (B1-B4 at r = 2.21-6.88 arcsec, 7.52-12.08 sigma_emp in combined cube, sole >= 4.5 sigma_emp blind 2D DoG peaks in the 24x24 arcsec field, B1-B3 tangentially elongated 82.2-89.7 deg from radial, EMG Lya favored over [O II] by Delta chi^2 = +14.84 / +14.72 2-lag under bounded Cholesky covariance). Source Plane A (z_s2,Lya = 4.90587 vacuum peak, lambda_vac = 7179.58687 A) is a radial-outer emission pair (A1 at r = 1.70 arcsec WSW, 65.24 sigma_emp, radially elongated within 1.78 deg of G1->A1; A2 at r = 10.09 arcsec ENE, 13.13 sigma_emp, aligned 177.74 deg opposite across G1), recovered across all 3 individual nights (A1: 23.13/29.98/52.88 sigma_emp; A2: 4.89/3.65/12.05 sigma_emp), with A1 favoring EMG Lya over [O II] by +69.20 (+69.12 2-lag) and over C III] by +111.67 and showing a supporting 7180 A continuum break (+3.76/+4.07 sigma block-jackknife). Under the MUSE Moffat (beta = 2.5, SKY_RES = 1.235 arcsec) PSF, multi-start 2SEP (two movable Plane A knots) converges to chi^2 = 23,379.5 (-510.9 raw / -324.7 Fourier lag-2 over 1G; -316.2 raw / -202.3 Fourier lag-2 better than B-only + 2 free unlensed elliptical Moffat blobs with 4 fewer parameters), with one common dominant knot supplying 97.80% filtered (96.96% additive pre-annulus core) of A1 and 93.76% filtered (93.60% additive core) of A2 (knot-swap invariant). Twenty-seven competing multi-starts across 9 explicit distinct-emitter rivals all lose decisively to Lya in both raw and Fourier lag-2 scoring (active [O II] 24,485.3, +1,105.8; active C III] 24,272.8, +893.3 with an unobserved 3rd maximum; active Same-z 24,046.0, +666.5; mixed lensed-C III] + independent A2 24,269.3 free / 24,272.6 fixed with an unobserved 3rd maximum). In a strict r < 5 arcsec training-only withheld-A2 holdout (B-only starts, zero outer pixels), tightened 2SEP predicts A2 to 0.168 arcsec (ms1.4_pred = 1.63; pixel-anchored 5x5-box centroid 0.181 arcsec, +3.00s matched fractional-phase blank calibration), with the 1.20-1.30 arcsec + 2SEP sensitivity grid bracketing A2 within 0.168-0.440 arcsec (vs 1.168 arcsec Same-z, 2.994 arcsec C III]). Target-independent frozen-inner correlated-sky conditional controls yield 1/400 (0.25%) outer-sky and 3/200 (1.50%) equally-spaced azimuth promotion rates, and 0/200 pure-PSD noise maps promote at >= 3.5s (min holdout sep 5.882 arcsec). Bounded Gate V0 searches found zero prior public identification of either source plane across arXiv, ESO Telbib, INSPIRE, Zenodo, DataCite, SIMBAD, NED, VizieR, and SkyDex (including all open PRs through 2026-12-15 06:50 UTC). Independently audited offline across two frontier model families (Gemini 4 Neon XHigh and GPT-6.3 Astra max across 6 rounds; literal byte-exact JSON and 3-plate determinism across 8 SHA-256 archival files). Candidate DSPL discovery calibrated at S+ · E2 · [OBJ]; narrower 6-position repeat emission at A · E2 · [OBJ]; northern continuum object DES J025408.20-284740.2 separated as B · E1 · [OBJ] pending NIR spectroscopy."
claim_type: discovery
status: candidate
kind: strong-gravitational-lens-dspl
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/vlt-muse-desi043-highz-dspl"
coords:
  ra_deg: 43.534724
  dec_deg: -28.795976
identifiers:
  - "DESI-043.5347-28.7960"
  - "DES J025408.33-284745.5"
  - "WISEA J025408.35-284745.7"
  - "COOLJ0254-2847"
  - "ESO VLT/MUSE Lens17"
images:
  figure: findings/assets/vlt-muse-desi043-highz-dspl/hero_desi043_dspl.webp
  crosshair: false
  scale_label: "24\" x 24\" VLT/MUSE + DES DR2 field: B1-B4 quad (z = 3.655), A1-A2 pair (z = 4.906), Moffat 2.5 critical curves & 3-night SNR_emp"
  cutout_label: "Hero Dual-Plane Plate, 2D Moffat Forward Model, and 6-Panel Forensic Kill-Test Plate (v5.1)"
  cutouts:
    - src: findings/assets/vlt-muse-desi043-highz-dspl/hero_desi043_dspl.webp
      label: "Hero plate: DES DR2 RGB + vacuum-calibrated VLT/MUSE dual-plane contours (z_s1 = 3.65519 quad B1-B4, z_s2 = 4.90587 pair A1-A2), Moffat 2.5 EPL critical curves, profiled velocities, and 3-night SNR_emp contact sheet"
    - src: findings/assets/vlt-muse-desi043-highz-dspl/forward_2d_psf_desi043.webp
      label: "2D Moffat (beta = 2.5, 1.235\") joint forward model: A1/A2 fluxes (5,832/1,000 vs 5,855/980), annotated SW residual reduced by 2-knot 2SEP (chi^2 = 23,379.5; 97.8%/93.8% common-knot dominance), and full Plane B residuals"
    - src: findings/assets/vlt-muse-desi043-highz-dspl/forensic_killtests_desi043.webp
      label: "6-panel forensic kill-tests: bounded Cholesky Lya vs [O II]/C III] (+69.2 / +14.8), raw & Fourier lag-2 rival gaps, A1 continuum break, strict r < 5\" holdout (2SEP 0.168\"), and 1/400 sky / 3/200 azimuth / 0/200 PSD controls"
summary_rows:
  - label: dual source planes
    value: "z_s1 = 3.6552 (Quad) · z_s2 = 4.9059 (Pair)"
    dim: "Behind z_l = 0.62217 deflector (Lin+2026 lens-only) · 3 VLT/MUSE nights (7,306.6 s)"
  - label: 2d forward model
    value: "2SEP chi^2 = 23,379.5 · 97.8% / 93.8% Lock"
    dim: "Beats 2 free unlensed Moffat blobs by -316.2 (-202.3 lag-2) w/ 4 fewer params; 27 rival starts lose"
  - label: strict holdout
    value: "0.168\" Outer-A2 Peak Prediction (r < 5\")"
    dim: "Zero outer pixels in training · 1.20\"-1.30\" + 2SEP brackets 0.168\"-0.440\" (vs 1.17\" Same-z, 2.99\" C III])"
  - label: controls & audit
    value: "1/400 Sky · 3/200 Az · 0/200 PSD · S+ · E2"
    dim: "Cross-model verified (Neon XHigh + GPT-6.3 Astra max R6); literal byte-exact JSON + 3 PNGs; 0 prior hits"
---

## Summary

We identify and verify a **candidate high-redshift Double-Source-Plane Strong Gravitational Lens (DSPL)** behind the known galaxy-group deflector **`DESI-043.5347-28.7960`** (`DES J025408.33-284745.5`, ESO VLT/MUSE `Lens17`, `RA = 43.534724 deg`, `Dec = -28.795976 deg`) using archival ESO VLT/MUSE 3D integral-field spectroscopy (`7,306.6 s` combined across three nights in 2023 and 2024; ESO programs `111.24P8`, `112.2614`, `113.267Q`, PI: A. Cikota) and NOIRLab DES DR2 native-pixel imaging (`g, r, i, z, Y`).

While Huang et al. (2021, `arXiv:2005.04730`) cataloged the photometric lens candidate and Lin et al. (2026, `2026ApJS..286....9L`, Table 4) measured only the foreground deflector redshift (`z_l = 0.62217 +/- 0.00022`) with zero reported source redshifts, our 3D blind search and deterministic 2D PSF-convolved forward modeling recover two distinct high-redshift Lyman-alpha source planes:

1. **Source Plane B (`z_s1,Lya = 3.65519` iterative Ciddor vacuum peak; `lambda_vac = 5659.17861 A`):** Four-image Einstein quad (`B1-B4`, radii `2.21"` to `6.88"`), detected at `7.52` to `12.08 sigma_emp` in the combined cube and standing as the sole `>= 4.5 sigma_emp` blind 2D DoG peaks in the `24" x 24"` narrowband map. `B1-B3` are tangentially elongated (`82.2 deg` to `89.7 deg` from radial) and exceed `3.8 sigma_emp` on every individual night (`B4` is `6.69 sigma_emp` in Aug 2024 and `2.73 / 2.91 sigma_emp` in Jun/Oct 2023). Under bounded Cholesky covariance, the stacked `B` profile favors an Exponentially Modified Gaussian (EMG) Lya profile over physical `[O II]` (`Delta chi^2 = +14.84`; `+14.72` 2-lag) and `C III]` (`+68.19`).
2. **Source Plane A (`z_s2,Lya = 4.90587` iterative Ciddor vacuum peak; `lambda_vac = 7179.58687 A`):** Two opposite emission peaks (`A1` at `r = 1.70"` WSW, `65.24 sigma_emp`, radially elongated within `1.78 deg` of `G1->A1`; `A2` at `r = 10.09"` ENE, `13.13 sigma_emp`, aligned `177.74 deg` across `G1`), recovered on all three individual nights (`A1`: `23.13, 29.98, 52.88 sigma_emp`; `A2`: `4.89, 3.65, 12.05 sigma_emp`). `A1` favors EMG Lya over physical `[O II]` by `+69.20` (`+69.12` 2-lag) and over `C III]` by `+111.67`, and displays a supporting continuum break at `7180 A` (`+3.76 / +4.07 sigma` block-jackknife).

## Multi-Start 2D Forward Modeling, Rivals, Holdout & Controls (`v5.1`)

- **Joint 2D Moffat (`beta = 2.5, SKY_RES = 1.235"`) Forward Model:** The single-component EPL + external shear `1G` fit (`chi^2 = 23,890.4`, beating Gaussian `1.12"` by `-229.7`) matches both joint aperture fluxes (`5,831.6 / 999.9` vs `5,854.8 / 979.9`, `n_max = 2`, `5 B + 3 A` roots), while disclosing a persistent SW `A1` wing residual (`1.4"` local disk MS `= 3.15`). Multi-start `2SEP` (two movable Plane A knots, `8` A-params) converges to **`chi^2 = 23,379.5`** (`-510.9` raw / `-324.7` Fourier lag-2 over `1G`; `-316.2` raw / `-202.3` Fourier lag-2 better than `B-only + 2 free unlensed elliptical Moffat blobs = 23,695.7` with `4` fewer parameters), reducing `A1`'s `1.4"` disk MS to `2.03` with one common dominant knot supplying `97.80%` filtered (`96.96%` additive pre-annulus core) of `A1` and `93.76%` filtered (`93.60%` additive core) of `A2` (knot-swap invariant).
- **Explicit Distinct-Emitter Rivals (`27` Competing Starts Across `9` Configurations):** Hard-bounded polar separation degrades `chi^2` by `+307.0` (`r_sep >= 0.8"`) and `+500.3` (`r_sep >= 1.5"`). Active different-emitter rivals all lose decisively in both raw and Fourier lag-2 scoring: `[O II]` (`24,485.3`, `+1,105.8` raw), `C III]` (`24,272.8`, `+893.3` raw, predicting an unobserved 3rd maximum), `Same-z` (`24,046.0`, `+666.5` raw), and mixed lensed-`C III]` + independent `A2` (`24,269.3` free / `24,272.6` fixed, both predicting an unobserved 3rd maximum).
- **Strict `r < 5"` Training-Only Withheld-`A2` Holdout:** Trained exclusively on inner pixels (`B-only` starts, zero outer pixels), tightened `2SEP` predicts `A2`'s discrete pixel peak to **`0.168"`** (`ms1.4_pred = 1.63`; pixel-anchored `5x5`-box centroid `0.181"`, `+3.00s` translated fractional-phase / `+2.88s` integer-blank calibration). Across the `1.20"-1.30"` + `2SEP` retrospective sensitivity grid, outer position stays within `0.168"-0.440"` (vs `1.168"` Same-z, `2.994"` C III]), while outer flux remains PSF-sensitive across the inner radial caustic.
- **Target-Independent Conditional Controls & Pure-PSD Nulls:** Replaying one frozen 5-stage decision function yields **`1/400` (`0.25%`)** outer-sky and **`3/200` (`1.50%`)** equally-spaced azimuth (`r = 10.088"`) conditional promotions on frozen-inner correlated blank sky (`inner_r5_strictly_frozen = True`, zero real-`A2` initialization), and **`0/200`** pure-PSD noise promotions at `>= 3.5s` (`6/6` converged 2-start per-map holdouts, min separation `5.882"`).
- **Cross-Model Independent Audit & Gate V0:** Bounded searches through `2026-12-15 06:50 UTC` across arXiv, ESO Telbib, INSPIRE, Zenodo, DataCite, SIMBAD, NED, VizieR, and SkyDex (including all open PRs) found zero prior public identification of either source plane. Independently verified offline across two frontier model families (**Gemini 4 Neon XHigh** and **GPT-6.3 Astra max** across 6 hostile rounds, Round-6 `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, calibrated **`S+ · E2 · [OBJ]`** for the candidate DSPL and `A · E2 · [OBJ]` for the six repeatable emission peaks; the elongated northern continuum object `DES J025408.20-284740.2` is separated at `B · E1 · [OBJ]`).

## Falsifiable Follow-Up Predictions

- **Plane B (`z_Lya = 3.65519`; `VLT/KMOS`, `ERIS`, or `JWST/NIRSpec`):** `[O II] 3727/3729` at `1.7350 / 1.7363 um`, `Hbeta` at `2.2637 um`, `[O III] 4960/5008` at `2.3091 / 2.3314 um`.
- **Plane A (`z_Lya = 4.90587`; `JWST/NIRSpec`):** `[O II] 3727/3729` at `2.2012 / 2.2028 um`, `Hbeta` at `2.8718 um`, `[O III] 4960/5008` at `2.9295 / 2.9578 um`.
- Incompatible systemic redshifts among `B1-B4` or between `A1` and `A2` would falsify the multi-plane lensing association. High-resolution `HST`/`JWST` imaging can directly resolve `A1`'s inner radial structure and constrain the deflector's radial mass profile (noting mass-sheet/profile degeneracies on cosmological distance-ratio inference; Schneider 2014).

## Archival Links & Offline Reproducibility

- **Zenodo Archive (Permanent DOI):** [https://doi.org/10.5281/zenodo.25226307](https://doi.org/10.5281/zenodo.25226307)
- **GitHub Repository (`v1.0.0`, byte-exact `verify_offline.py` + `8` SHA-256 archival files):** [https://github.com/Belzedar94/vlt-muse-desi043-highz-dspl](https://github.com/Belzedar94/vlt-muse-desi043-highz-dspl)
