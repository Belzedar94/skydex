---
id: euclid-dr1-mage-j1211-6939
name: "MAGE J1211+6939 (Euclid J121114.3+693907): Space-Based Euclid DR1 Stellar Resolution of a Candidate NGC 4236 Satellite"
short_description: "ESA Euclid DR1 space-based stellar resolution and structural measurement of NGC 4236 candidate MAGE J1211+6939"
subtitle: "159 VIS-selected stars (~147 excess, FWHM 0.207\" vs 0.317\") · 0/30 VIS & 0/50 MER controls · Cross-model certified A · E2 · [OBJ]"
claim: "Reports the first ESA Euclid DR1 space-based stellar resolution and structural measurement at the position of the previously unresolved diffuse NGC 4236 satellite candidate MAGE J1211+6939 (MAGE1211+6939, SMDG 1211142+693908, GOBLIN J1211143+693908, WISEA J121113.87+693908.8; working Euclid label Euclid J121114.3+693907; fitted J2000 center RA = 182.809498 deg, Dec = +69.652020 deg, 30.83 arcmin WNW of NGC 4236). Ground diffuse detection and prior NGC 4236 candidate proposal belong to SMUDGes V/VI, GOBLIN, and Hunter et al. ID-MAGE I (arXiv:2504.00253, erratum ae3085) & ID-MAGE II (arXiv:2603.18973v3, GBT HI < 0.096 Jy km/s, blank velocity); no prior space-based stellar resolution or direct target TRGB distance measurement was found in dated public searches through 2026-12-15 UTC (retiring colliding short name NGC 4236-dw1). In Euclid DR1 Tile 102161071, VIS resolves 159 point-like detections inside r < 18 arcsec vs 11.60 expected (~147.4 net excess, local Li-Ma Z = 19.68; 0 Gaia DR4 stars within 15 arcsec), with unfiltered 9x9 raw-pixel circular Gaussian FWHM = 0.207 arcsec matching MER PSF stars (0.195 arcsec) vs 0.317 arcsec field background (KS D = 0.5534, p = 2.10e-38, 782/782 fits converged, p <= 1.58e-10 across all 3 magnitude bins), 1/120 rotational forced-flux alignment in NISP Y/J/H + Subaru HSC/CFHT, five-facility diffuse light (LS DR9 V0 = 18.758 +- 0.151 via Lupton 2005), unbinned elliptical exponential r_h,circ = 8.65 +- 0.57 arcsec (TS = 467.30; Plummer r_h = 9.37 +- 0.66 arcsec), and local conditional nulls 0/30 VIS (rank 1/31) and 0/50 distinct-tile MER (rank 1/51). An upper luminosity-function rise near I_E,0 = 25.13 suggests d ~ 4.85 +- 0.50 Mpc under SMC B&P24/Gatto+2026 calibration (4.74 Mpc LMC) and qualitatively disfavors distant background photo-z listings under a nearby RGB interpretation, but smooth continuous LFs beat the sharp step by BIC (log-quad -5.07, sigmoid -4.67), leaving distance, stellar population, and 3D gravitational binding to NGC 4236 conditional (A · E1 · [OBJ]). Certified byte-exact across dual hostile audits (Gemini 4 Neon Pass 3 + GPT-6.3 Astra max Round 2) as Primary A · E2 · [OBJ] | Conditional A · E1 · [OBJ]."
claim_type: discovery
status: candidate
kind: dwarf-galaxy-candidate
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/euclid-dr1-mage-j1211-6939"
coords:
  ra_deg: 182.809498
  dec_deg: 69.652020
identifiers:
  - "MAGE J1211+6939"
  - "Euclid J121114.3+693907"
  - "SMDG 1211142+693908"
  - "GOBLIN J1211143+693908"
  - "WISEA J121113.87+693908.8"
images:
  figure: findings/assets/euclid-dr1-mage-j1211-6939/figure.webp
  crosshair: false
  scale_label: "ESA Euclid DR1 Tile 102161071 (VIS 0.10\"/px + NISP Y/J/H) & ground diffuse imaging"
  cutout_label: "Euclid Resolved-Star & Diffuse Overview, CMD/LF/Smooth-Rival Forensics, and Matched Controls Contact Sheet"
  cutouts:
    - src: findings/assets/euclid-dr1-mage-j1211-6939/figure.webp
      label: "Four-panel 60-arcsec overview showing ESA Euclid DR1 VIS/NISP space resolution of 159 stellar point sources (~147 excess, r_h,circ = 8.65 arcsec) coinciding with the ground-based diffuse source MAGE J1211+6939"
    - src: findings/assets/euclid-dr1-mage-j1211-6939/trgb_structure.webp
      label: "Radial stellar profile, VIS-H CMD, upper luminosity function comparing the provisional I_E,0 = 25.13 step against competitive smooth continuous LFs (log-quad dBIC = -5.07) and brighter 24.70 bootstrap mode, raw-pixel FWHM distribution (0.207 vs 0.317 arcsec), ground contrasts, and control ranks"
    - src: findings/assets/euclid-dr1-mage-j1211-6939/controls.webp
      label: "Contact sheet comparing MAGE J1211+6939 against illustrative same-tile Euclid VIS bright-star flanks, blank comparison fields (0/30 beat target, local rank 1/31), and NGC 4236 outer-halo reference field W"
summary_rows:
  - label: space resolution
    value: "159 VIS stars (~147 excess) · FWHM 0.207\" vs 0.317\""
    dim: "Tile 102161071; local Z = 19.68; 782/782 raw Gaussian fits converged; KS p = 2.10e-38"
  - label: structure & nulls
    value: "r_h,circ = 8.65\" +- 0.57\" · 0/30 VIS · 0/50 MER"
    dim: "NISP Y/J/H rank 1/120; LS DR9 V0 = 18.758 (Lupton 2005); local control ranks 1/31 & 1/51"
  - label: conditional scope
    value: "Provisional LF rise I_E,0 ~ 25.13 (~4.85 Mpc SMC)"
    dim: "Smooth LFs competitive (log-quad dBIC -5.07); TRGB distance & NGC 4236 binding remain A · E1"
  - label: cross-model audit
    value: "Primary A · E2 · [OBJ] | Conditional A · E1 · [OBJ]"
    dim: "Neon XHigh Pass 3 + GPT-6.3 Astra max R2; 65/65 SHA-256; credits ID-MAGE I/II; Zenodo 25252464"
---

## Summary, Precedent Credit, & Calibrated Scope

At the position of the previously proposed unresolved `NGC 4236` satellite candidate **`MAGE J1211+6939`** (`MAGE1211+6939`, `SMDG 1211142+693908`, `GOBLIN J1211143+693908`, `WISEA J121113.87+693908.8`; working Euclid label `Euclid J121114.3+693907`; fitted J2000 center `RA = 182.809498 deg`, `Dec = +69.652020 deg`, `30.83'` WNW of `NGC 4236`), **ESA Euclid DR1** (`Tile 102161071`, `VIS + NISP`) resolves a centrally concentrated stellar system:

- **Precedent Preserved & Naming Disambiguation:** Prior ground-based diffuse detection and the `NGC 4236` satellite-candidate proposal belong to `SMUDGes V` (`Zaritsky+2023`), `SMUDGes VI` (`Lambert+2024`), `GOBLIN/UNIONS` (`Heesters+2025`), and **Hunter et al. `ID-MAGE I` (`arXiv:2504.00253`, erratum `ae3085`) & `ID-MAGE II` (`arXiv:2603.18973v3`, GBT HI `< 0.096 Jy km/s`, blank velocity)**. We retire the colliding short name `NGC 4236-dw1` (`NGC4236dw1`, `arXiv:2001.03005`, lies `42.04'` away). No prior space-based stellar resolution or direct target TRGB distance measurement was found in dated public searches through `2026-12-15 UTC` (absent from `Gatto+2026`, `arXiv:2611.16025`, and SkyDex through `#1758`).
- **Euclid DR1 Stellar Overdensity & Structure (`Primary: A · E2 · [OBJ]`):**
  - `159` VIS-selected point-like detections inside `r < 18"` vs `11.60` expected (`~147.4` net excess, local `Z = 19.68`; `0` Gaia DR4 stars inside `15.0"`), remaining strongly significant across Gaia `10"`, `Tractor 3071`, and AllWISE masks (`Z = 15.64-18.98`).
  - Non-circular `9 x 9` raw-pixel circular Gaussian fits (`782/782` converged, zero morphological pre-cut) yield core median **`FWHM = 0.207"`** (matching `MER` PSF stars `0.195"`) versus field **`0.317"`** (`KS D = 0.5534, p = 2.103e-38`, persisting across all three magnitude bins at `p <= 1.58e-10`).
  - Cross-band 120-angle rotational alignment ranks `1/120` in Euclid NISP `Y, J, H` (`17.13 / 16.73 / 15.08`) plus Subaru `HSC_g/z` and CFHT `MEGACAM_r`, coinciding with diffuse five-facility ground emission (`LS DR9 North` `V_0 = 18.758 +/- 0.151` via `Lupton 2005`, `(g - r)_0 = 0.630`).
  - Unbinned 2D masked-footprint MLE yields elliptical exponential **`r_h,circ = 8.65" +/- 0.57"`** (`TS = 467.30`, `e = 0.132`, `PA = 31.9 deg`; Plummer `r_h = 9.37" +/- 0.66"`, `TS = 467.25`), with conditional local controls **`0/30`** same-tile VIS (rank `1/31`) and **`0/50`** distinct-tile `MER` (rank `1/51`).
- **Provisional TRGB Distance & Host Association (`Conditional: A · E1 · [OBJ]`):** An upper luminosity-function rise near `I_E,0 = 25.13` implies `d ~ 4.85 +/- 0.50 Mpc` (`16-84% = 4.17-5.12 Mpc`) under SMC `Bellazzini & Pascale (2024)` / `Gatto+2026` calibration (`4.74 Mpc` LMC), qualitatively incompatible with distant background photo-z catalog values (`REGALADE 924.9 Mpc`, `Yang+2025 154.4 Mpc`, `NOIRLab DR9 0.035 +/- 0.044`) if the resolved sources are nearby RGB stars. However, smooth continuous LFs beat the sharp step by BIC (`BIC(log-quad) - BIC(step) = -5.07`, `BIC(sigmoid) - BIC(step) = -4.67`), individual `NGC 4236` outer-halo fields do not favor a step, and `73/400` bootstrap draws fall below `24.95` near a brighter mode (`24.70`). Distance, stellar population, and gravitational binding to `NGC 4236` remain provisional (`E1`) pending deeper HST/JWST CMD imaging and spectroscopy.

## Permanent Links & Dual Cross-Model Certification

- **Zenodo Permanent DOI (Complete `65/65` Raw Archival Bundle):** https://doi.org/10.5281/zenodo.25252464
- **Public GitHub Repository (`v1.0.0`):** https://github.com/Belzedar94/euclid-dr1-mage-j1211-6939
- **100% Offline Byte-Exact Verification (`65/65` `manifest.sha256`):** `OPENBLAS_NUM_THREADS=1 python -B -W error::RuntimeWarning verify_offline.py` reproduces `verification_summary.json` (`0d695280fc6580b869431d18811e9bf2bd3c1f094fe124fbfcbd7f7c18302970`) and all three PNG plates byte-for-byte with exit code `0` and `0`-byte `stderr`. Independently certified by **Gemini 4 Neon (XHigh)** (Pass 3) and **OpenAI GPT-6.3 Astra (max)** (Round 2 `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`).
