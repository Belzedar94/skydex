---
id: allsky-3-erosita-dark-tdes-gaia-dr4
name: "All-Sky Triad of 3 Optically Dark eROSITA X-Ray TDEs (Gaia DR4 + CFHT + DECam)"
short_description: "Hidden UV/blue optical eruptions 404-1,106 d pre-X-ray in 3 optically dark eROSITA TDEs across both hemispheres"
subtitle: "SRGE J161001 (3.03 yr, CFHT u +263σ) · 1eRASS J064449 (>=558 d, DECam +118σ) · eRASSU J145622 (404 d, DECam +59σ) · 0/975 nulls"
claim: "Discovery of a pristine 3-flagship all-sky triad of previously unreported UV/blue nuclear optical Tidal Disruption Event eruptions occurring 404 to 1,106 observed days (371 to 978 rest-frame days, up to 3.03 yr) before X-ray discovery across both sky hemispheres of eROSITA (screening all 44 published TDEs: 31 Western eROSITA-DE in Grotova et al. 2025 and 13 Eastern SRG/eROSITA-RU in Sazonov et al. 2021) in inactive host galaxies explicitly classified in the literature as optically undetected. (1) SRGE J161001.2+330121 (eROSITA-RU, Gaia DR4 1322762726448810240, z_spec = 0.1309 Keck-I LRIS, Delta t = 1,106 d = 3.03 yr / 978 rest-frame d): published ZTF g > 21.68 optically dark; Gaia DR4 recovers a +1.35 mag June-Dec 2017 blue outburst (X_24 Z = 32.79, dBIC21 = +67.12, LPO Z = 20.48, BP-RP +1.52 to +0.83 staying +1.03 at +59 d, t^(-5/3) beating exponential, full return to baseline by July 2018, DR4-DR3 = 0.69 mas = 1.6 pc), independently confirmed in 3.6m CFHT MegaPrime rest-frame 315 nm u-band (Delta u = -1.53/-1.64 mag at r=6px, -1.75 mag at r=14px, +94/+101 sigma vs stars, +263 sigma diff, Gaia-tied 0.021 arcsec = 49 pc even under worse flare seeing), gri peak (+93 sigma diff, same-night null +0.011), and r rise (+68 sigma diff, 3-yr null +0.017). (2) 1eRASS J064449.4-603704 (eROSITA-DE, Gaia DR4 5479889884672158336, z = 0.12, Delta t >= 558 d, standalone anchor erass-j064449-gaia-dr4-decam-tde): Gaia Z = 47.06, dBIC21 = +37.8, t^(-5/3) vs Exp dchi2 = +146.0, DR4-DR3 = 0.37 mas, 4m DECam g/r/z +118/+67/+14 sigma (0.022 arcsec), plus raw 901-frame NEOWISE refutation of Grotova+2025's claimed MJD 57499 WISE flare as 3 single-frame W1 glints. (3) eRASSU J145622.8-283853 (eROSITA-DE, Gaia DR4 6224340410081866496, z_spec = 0.09, Delta t = 404 d): Gaia Z = 40.80, dBIC21 = +64.35, DR4-DR3 = 3.63 mas, 4m DECam g rise +40/+59 sigma diff (0.026-0.048 arcsec, worse flare seeing), flat g/i nulls (+0.022, -0.008). Pooled N = 975 unique matched extragalactic Gaia DR4 nulls across 3 sky regions yield 0/975 flagship false positives (95% CL UL = 0.31%). Zero prior optical transient reports across SIMBAD, TNS, Gaia Alerts, and Majumdar et al. 2026 (arXiv:2612.10806)."
claim_type: discovery
status: candidate
kind: tidal-disruption-event-flare
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/allsky-3-erosita-dark-tdes-gaia-dr4"
coords:
  ra_deg: 242.505897
  dec_deg: 33.022388
identifiers:
  - "SRGE J161001.2+330121"
  - "1eRASS J064449.4-603704"
  - "eRASSU J145622.8-283853"
  - "Gaia DR4 1322762726448810240"
  - "Gaia DR4 5479889884672158336"
  - "Gaia DR4 6224340410081866496"
images:
  figure: findings/assets/allsky-3-erosita-dark-tdes-gaia-dr4/ALLSKY_TRIAD_3_TDES_FIGURE.webp
  crosshair: false
  scale_label: "Gaia DR4 epoch light curves and PSF-homogenized 3.6m CFHT MegaPrime u-band & 4m DECam g-band nuclear difference images for all 3 eROSITA flagships"
  cutout_label: "All-Sky 3-Flagship eROSITA TDE Triad: Gaia DR4 light curves + CFHT/DECam nuclear difference images"
  cutouts:
    - src: findings/assets/allsky-3-erosita-dark-tdes-gaia-dr4/ALLSKY_TRIAD_3_TDES_FIGURE.webp
      label: "All-Sky Triad: SRGE J161001 (3.03 yr, CFHT u +263σ), 1eRASS J064449 (>=558 d, DECam +118σ), eRASSU J145622 (404 d, DECam +59σ); 0/975 flagship nulls"
summary_rows:
  - label: flagship 1 (ru)
    value: "SRGE J161001.2+330121 · Δt = 1,106 d (3.03 yr)"
    dim: "z=0.1309; Gaia Z=32.8, DR4-DR3 0.69 mas (1.6 pc); 3.6m CFHT u -1.53/-1.75 mag (+263σ, 0.021″)"
  - label: flagship 2 (de)
    value: "1eRASS J064449.4-603704 · Δt >= 558 d"
    dim: "z=0.12; Gaia Z=47.1 (dchi2=+146 t^-5/3); 4m DECam g/r/z +118σ (0.022″); WISE glint refuted"
  - label: flagship 3 (de)
    value: "eRASSU J145622.8-283853 · Δt = 404 d"
    dim: "z=0.09; Gaia Z=40.8, DR4-DR3 3.63 mas (6.1 pc); 4m DECam g rise +40/+59σ (0.026″-0.048″)"
  - label: null calibration
    value: "0 / 975 Flagship FP (< 0.31% 95% CL)"
    dim: "Pooled across 3 Gaia DR4 sky regions (default FP 2/975 = 0.21%); 37 SHA-256 files, 5/5 offline gates"
---

## Summary

By uniformly screening all **44 published eROSITA X-ray Tidal Disruption Events across both sky hemispheres** (31 Western `eROSITA-DE` from Grotova et al. 2025, *A&A* 697, A159; 13 Eastern `SRG/eROSITA-RU` from Sazonov et al. 2021, *MNRAS* 508, 3820) with **ESA Gaia DR4 Epoch Photometry** and **PSF-homogenized 3.6-meter CFHT MegaPrime and 4-meter Blanco/DECam single-exposure difference imaging**, we uncover a pristine **3-Flagship All-Sky Triad** of previously completely unreported, UV/blue nuclear optical eruptions occurring **404 to 1,106 observed days (`371` to `978` rest-frame days, up to `3.03` years) before X-ray discovery** in inactive host galaxies explicitly classified in the literature as optically undetected.

This population finding builds on and unifies our standalone priority anchor for Flagship 2 ([`erass-j064449-gaia-dr4-decam-tde`](https://skydex.org/erass-j064449-gaia-dr4-decam-tde), DOI [`10.5281/zenodo.25187371`](https://doi.org/10.5281/zenodo.25187371)) with two newly corroborated discoveries across both hemispheres, led by **`SRGE J161001.2+330121`** (`3.03`-year separation, rest-frame `~315 nm` near-UV CFHT MegaPrime confirmation).

## The 3-Flagship All-Sky Triad

| Flagship TDE | Hemisphere / Published Limit | `z` | Gaia DR4 (`X_24`) & Astrometry | 2nd Telescope PSF-Matched Diff-Img | Quiescent Nulls | Pre-X-Ray Delay (`obs / rest`) |
|---|---|---|---|---|---|---|
| **`SRGE J161001.2+330121`** (`Gaia DR4 1322762726448810240`) | `eROSITA-RU` (`ZTF g > 21.68` optically dark) | `0.1309` (Keck-I spec) | `+1.35 mag`, `Z = 32.79`, `ΔBIC_21 = +67.12`, LPO `Z = 20.48`, `BP-RP +1.52 -> +0.83` (`+1.03` at `+59 d`), `DR4-DR3 = 0.69 mas (1.6 pc)`, `IPD_fmp = 0` | **3.6m CFHT MegaPrime:** `u` peak (`2017-07-25`) `Δu = -1.53 / -1.64` (`-1.75` at `r=14px`, `+94/+101σ*`, `+263σ` diff, `0.021"`), `gri` peak (`-0.24`, `+93σ`), `r` rise (`-0.11`, `+68σ`, `0.022"`) | `gri` same-night `+0.011`; `r` 2017->2020 `+0.017`; PTF 2009-14 flat | **`1,106 d / 978 d` (`3.03 yr`)** |
| **`1eRASS J064449.4-603704`** (`Gaia DR4 5479889884672158336`) | `eROSITA-DE` (`ATLAS o > 19.0`; WISE `-1475 d` refuted as 3 single-frame glints) | `0.12` | `>= +1.75 mag`, `Z = 47.06`, `ΔBIC_21 = +37.8`, `t^(-5/3)` beats Exp `Δχ² = +146.0`, `DR4-DR3 = 0.37 mas (0.8 pc)`, `IPD_fmp = 0` | **4m Blanco/DECam:** `g` `-0.62 mag` (`+118σ`, `0.023"`), `r` `-0.23` (`+67σ`, `0.022"`), `z` `-0.07` (`+14σ`) | `r` 2016->2018 `-0.011`; `g` same-night `-0.002` | **`>= 558 d / >= 498 d`** |
| **`eRASSU J145622.8-283853`** (`Gaia DR4 6224340410081866496`) | `eROSITA-DE` (`ATLAS o > 18.2`) | `0.09` (spec) | `+1.49 mag`, `Z = 40.80`, `ΔBIC_21 = +64.35`, `BP-RP +1.67 -> +1.31`, `DR4-DR3 = 3.63 mas (6.1 pc)`, `IPD_fmp = 0` | **4m Blanco/DECam:** `g` rise (`2019-06-06`) `-0.25 / -0.26 mag` (`+40/+59σ` diff, `0.026"-0.048"`, worse flare seeing) | `g` 2017->2019 `+0.022`; `i` 2021->2020 `-0.008` | **`404 d / 371 d`** |

## Pooled `N = 975` Matched Nulls & Physical Framing

- **Empirical False-Positive Calibration:** Across 3 independent Gaia DR4 sky regions (`N = 975` unique brightness-matched extragalactic control galaxies), default thresholds yield `2 / 975` (`0.21%`, 95% CL UL `0.65% < 1.0%`), and the flagship regime (`Z >= 20, ΔBIC_21 >= 25`) yields **`0 / 975` (`0.00%`, 95% CL UL `0.31%`)**.
- **Strict Pruning:** Two weaker `eROSITA-DE` candidates (`1eRASS J034004.8-380004` and `1eRASS J143623.9-174103`) were deliberately pruned during adversarial verification, and previously published or overlapping objects (`eRASSt J0344-3327`, `arXiv:2505.02708`; MIRONG overlaps with `arXiv:2612.10806`) were excluded.
- **Physical Interpretation:** For `SRGE J161001.2+330121`, the clean 3.03-year separation between the UV-bright (`Δu = -1.75 mag`) 2017 nuclear flare (which fully returned to quiescence by July 2018) and the sudden `>15x` Aug 2020 eROSITA X-ray outburst admits either an extreme ~3-year delayed accretion-disk/X-ray turn-on or a **repeating partial TDE (`P ~ 3 yr`)**. For `1eRASS J064449.4-603704`, a 255.1-day pre-flare Gaia gap bounds `t_peak <= MJD 58415.85` and `Δt >= 558 d`.

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, 37 SHA-256 archival files, 5/5 offline gates via `verify_triad_offline.py`):** https://github.com/Belzedar94/allsky-3-erosita-dark-tdes-gaia-dr4
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25189542
- **Standalone Flagship #2 Anchor:** https://skydex.org/erass-j064449-gaia-dr4-decam-tde (DOI `10.5281/zenodo.25187371`)
