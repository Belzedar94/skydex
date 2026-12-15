---
id: jwst-venus-a1689-arc41a-t1t2
name: "A1689-ARC41A-T1/T2: Two Spatially Distinct, Color-Contrasting June 11/12, 2026 JWST NIRCam Transient Candidates Near Abell 1689 Arc [CBB2010b] 41a"
short_description: "Twin color-contrasting June 2026 JWST NIRCam transient candidates near Abell 1689 arc [CBB2010b] 41a"
subtitle: "JWST PID 6882 VENUS vs PID 5782 (2025) & PID 1840 (2023) + HST · Pure same-filter color contrast 2.18-2.29 mag · Cross-model certified A · E2 · [OBJ] (contested field priority)"
claim: "Identifies and verifies offline two spatially distinct, point-like positive difference-image transient candidates (A1689-ARC41A-T1 at ICRS RA = 197.866023 deg, Dec = -1.346741 deg; A1689-ARC41A-T2 at RA = 197.866232 deg, Dec = -1.347016 deg; separation 1.244 arcsec at PA = 142.83 deg) appearing in the June 11/12, 2026 JWST NIRCam VENUS visit (PID 6882) near the catalogued giant arc [CBB2010b] 41a (r_BCG = 32.02 arcsec) in Abell 1689 (z_l = 0.1832). Public priority disclosure (contested): field-level detection of VENUS caustic-crossing events (CCEs) in Abell 1689 is already public in Allingham et al. (2026, arXiv:2611.33142v1, Sec. IV.2.44, citing Palencia et al. in prep.), while zero event coordinates, arc IDs, counts, or photometry appeared in dated arXiv, TNS, ATel, SkyDex, Zenodo, or DataCite searches through 2026-12-15 UTC; this entry does not claim first field detection or reserve priority against forthcoming VENUS team publications. Measured against 25 disjoint dual-masked local blank-arc/flank controls, exact same-filter 3-band positive quadrature reaches Q3 = 25.53 for red T1 (F150W +5.82, F356W +21.36, F444W +12.72; F090W non-detection +0.67 vs F850LP, -0.72 vs F814W, 3-sigma UL AB > 26.99) and Q3 = 21.78 for blue T2 (F150W +19.29, F356W +9.46, F444W +3.60; F090W +15.60 vs F850LP, +22.17 vs F814W). The color dichotomy survives cross-filter bounds (Delta(F090W - F356W) > 2.45 mag; 1.57 mag simultaneous 3e stress) and pure same-filter F150W/F356W subtractions alone (2.18 mag vs 2025, 2.29 mag vs 2023). Both are absent across all 5 common 2025 E2 - 2023 E1 bands, match empirical field-star 2D PSF FWHMs across F356W/F410M/F444W, show intra-visit stationarity over 1.64 hr after excluding saturated F444W D3 on T1 (3-clean-dither stack +9.56 local SD; 0/48 STScI PERSISTENCE flags; JPL Horizons 500@-170 nearest body >= 114.15 arcsec), and pass identical native 64x64 dual-band LW replay (1 pos / 0 neg pairs on 41a vs 0/25 local, 0/24 forced Coe, and 0/24 all-maxima Coe false pairs; 14/24 cubic and 13/24 integer PSF pair injections recovered). Certified across dual independent hostile audits (Gemini 4 Neon XHigh Pass 5 + GPT-6.3 Astra max Round 3) as A · E2 · [OBJ]; physical nature and spectroscopic redshifts remain open."
claim_type: discovery
status: candidate
kind: lensed-transient-candidate
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-venus-a1689-arc41a-t1t2"
coords:
  ra_deg: 197.866023
  dec_deg: -1.346741
identifiers:
  - "A1689-ARC41A-T1"
  - "A1689-ARC41A-T2"
  - "[CBB2010b] 41a"
  - "ABELL 1689:[GAW2023] 41.1"
images:
  figure: findings/assets/jwst-venus-a1689-arc41a-t1t2/figure.webp
  crosshair: false
  scale_label: "JWST NIRCam multi-band difference imaging (T1-T2 separation 1.244 arcsec at PA 142.83 deg near [CBB2010b] 41a)"
  cutout_label: "Six-Band Difference Hero Mosaic, SED/Motion/PSF Diagnostics, and Level-2b Per-Dither Forensics"
  cutouts:
    - src: findings/assets/jwst-venus-a1689-arc41a-t1t2/figure.webp
      label: "Six-band JWST NIRCam VENUS (2026 Jun 11/12) difference mosaic near [CBB2010b] 41a showing red T1 (Q3 = 25.53) and blue T2 (Q3 = 21.78) separated by 1.244 arcsec, plus pre-event E2 (2025) - E1 (2023) null checks"
    - src: findings/assets/jwst-venus-a1689-arc41a-t1t2/diagnostics.webp
      label: "Forensic diagnostics: (A) conditional SVO-integrated point-source SEDs, (B) separate 18-band isolated NW arc EAZY FSPS v3 fit (exact single 10% floor and UV displaced-box errors), (C) within-filter centered intra-visit motion vs KBO rates, and (D) 2D Gaussian PSF FWHM comparison"
    - src: findings/assets/jwst-venus-a1689-arc41a-t1t2/dithers.webp
      label: "SIP-registered Level-2b cal per-dither contact sheet across F090W, F150W, F210M, F356W, F410M, and F444W, explicitly flagging and excluding saturated F444W D3 on T1 while recovering T1 at +9.56 local SD in the 3-clean-dither stack"
summary_rows:
  - label: twin transients
    value: "T1 Q3 = 25.53 (red) · T2 Q3 = 21.78 (blue)"
    dim: "Sep 1.244\" PA 142.83 deg near [CBB2010b] 41a · Pure same-filter F150W/F356W contrast 2.18-2.29 mag"
  - label: detector & motion
    value: "24/24 MAST origins · PSF 0.141\"-0.168\""
    dim: "F444W D3 excluded (clean 3-dither +9.56 SD); 0/48 PERSISTENCE; stationary vs 750-967 mas/hr KBOs"
  - label: controls & replay
    value: "0/25 local · 0/24 Coe pairs · 1/1 41a"
    dim: "Propagated m_supp >= 0.999 native 64x64 replay + 14/24 cubic (13/24 int) PSF pair injections"
  - label: audit & priority
    value: "A · E2 · [OBJ] · Field priority contested"
    dim: "Neon XHigh + GPT-6.3 Astra max R3; 110/110 SHA-256; cites Allingham+2026 IV.2.44; Zenodo 25242817"
---

## Summary & Contested Priority Disclosure

We report and verify offline **two spatially distinct, point-like positive difference-image transient candidates (`A1689-ARC41A-T1` and `A1689-ARC41A-T2`)** with sharply contrasting spectral slopes appearing in the June 11/12, 2026 JWST NIRCam VENUS visit (`PID 6882`, `MJD 61202.9345` to `61203.0084`) near the giant arc **`[CBB2010b] 41a`** (`r_BCG = 32.02"`) in **Abell 1689** (`z_l = 0.1832`):

- **`A1689-ARC41A-T1` (red):** ICRS `197.866023 deg, -1.346741 deg` (`13:11:27.846 -01:20:48.27`), exact same-filter 3-band positive quadrature **`Q3 = 25.53`** (`F150W +5.82`, `F356W +21.36`, `F444W +12.72`; plus `F210M +12.79` and `F410M +12.72`), `F090W` non-detection (`+0.67` vs `HST F850LP`, `-0.72` vs `HST F814W`, `3-sigma` upper limit `AB > 26.99`).
- **`A1689-ARC41A-T2` (blue):** ICRS `197.866232 deg, -1.347016 deg` (`13:11:27.896 -01:20:49.26`, separation **`1.244"` at `PA = 142.83 deg`** from `T1`), exact same-filter **`Q3 = 21.78`** (`F150W +19.29`, `F356W +9.46`, `F444W +3.60`), plus strong `F090W` (`+15.60` vs `F850LP`, `+22.17` vs `F814W`), `F210M` (`+13.11`), and `F410M` (`+4.68`).
- **Contested Public Priority:** The field-level finding that the VENUS epoch detected caustic-crossing events (`CCEs`) in Abell 1689 is **already public** in `Allingham et al. (2026, arXiv:2611.33142v1, Sec. IV.2.44, Nov 24, 2026)` citing `Palencia et al. in prep.`. Because zero event coordinates, arc IDs, counts, or photometry appeared in dated arXiv, TNS, ATel, SkyDex, Zenodo, or DataCite searches through `2026-12-15 UTC`, object-level identification of `T1`/`T2` is **contested** and this archive makes no claim of first field detection or priority over forthcoming VENUS team publications.

## Independent Cross-Model Verification (`A · E2 · [OBJ]`)

- **Color Contrast Without Cross-Filter Assumptions:** Cross-filter censored lower bound gives `Delta(F090W - F356W) > 2.45 mag` (`1.57 mag` under simultaneous worst-case individual `3e` flux shifts). The independent Round-3 hostile audit further proved the contrast using **same-filter `F150W` and `F356W` alone** (discarding all cross-filter subtractions): **`2.18 mag`** against `2025` (`E2`) and **`2.29 mag`** against `2023` (`E1`).
- **Detector, Motion & PSF Forensics:** All `24` Level-2b `cal` parent-minus-crop integer `CRPIX` origins verified `< 1e-4 px` (`94.0` to `192.5 px` true detector dither steps). Saturated `F444W D3` on `T1` (`8/9` saturated core pixels) is excluded from clean stacks, with the 3-clean-dither stack recovering `T1` at `71.8 +/- 7.5 nJy` (`+9.56` local SD) and `0/48` STScI `PERSISTENCE` (bit `32`) flags. Converged bounded 2D Gaussian fits match field-star FWHMs in `F356W`, `F410M`, and `F444W` and yield intra-visit stationarity (`T1: -7.9 +/- 19.2, +6.1 +/- 21.0 mas/hr`; `T2: +32.6 +/- 16.7, +12.0 +/- 17.1 mas/hr`), strongly disfavoring ordinary 30 to 50 AU Kuiper Belt motion (`750` to `967 mas/hr`). JPL `sb_ident` + Horizons `500@-170` (JWST) yield zero nominal known Solar System matches (`>= 114.15"`).
- **Pre-Event, Control & Injection Checks:** Absent across all `5` common `E2 (2025) - E1 (2023)` full-depth `i2d` bands (disclosing mild `+2.32` `F277W` at `T2` and `+1.86` `F356W` at `T1`). Propagated finite-support (`m_supp >= 0.999`) native `64 x 64` dual-band `R_LW` replay recovers `1` positive pair / `0` negative pairs on `[CBB2010b] 41a` versus `0/25` local controls, `0/24` forced `Coe+2010` controls, and `0/24` all-maxima `Coe+2010` false pairs (`+0/24, -2/24` singletons), with `14/24` cubic (`13/24` integer) position-matched PSF pair injections recovered.
- **Open Scope & Falsification:** Single-visit data cannot date onset, distinguish caustic-crossing microlensed supergiants from lensed/projected explosions, determine spectroscopic redshifts (`18`-band isolated NW arc SED prefers `z ~ 0.42` to `0.73` across error models, separate from `T1`/`T2`), or establish a predictive lens model. A second registered JWST NIRCam epoch plus spatially resolved NIRSpec spectroscopy provides a clean falsifiable test.

## Archival Reproduction & Permanent Links

- **Zenodo Permanent DOI (full 80.4 MB archive):** https://doi.org/10.5281/zenodo.25242817
- **Public GitHub Repository (`v1.0.0`):** https://github.com/Belzedar94/jwst-venus-a1689-arc41a-t1t2
- **100% Offline Byte-Exact Verification (`110/110` `manifest.sha256`):** `python -B -W error::RuntimeWarning verify_offline.py` reproduces `verification_results.json` (`c30b96d44e7d00cdf2775de3aa4dc49db5ff7e2c7be9810db2dceffda42192b5`) and all three visual plates byte-for-byte with exit code `0` and empty `stderr`. Passed full dual cross-model hostile audits by **Gemini 4 Neon (XHigh)** and **GPT-6.3 Astra (max)** Round 3 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`).
