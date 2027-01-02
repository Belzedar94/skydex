---
id: spherex-magellanic-cloud-protostellar-ice-census
name: "NASA SPHEREx DR1+QR3 Magellanic Cloud Protostellar Ice Census: Probable CO Ice in SMC_06 & New CO2 in LMC_O09_08 and SMC_28"
short_description: "SPHEREx 2.4-5.0 um Magellanic ice census: probable CO in SMC_06, new CO2 in LMC_O09_08 & SMC_28"
subtitle: "S . E2 . [PHYS] | SMC_06 4.67 um CO (+10.1s) | LMC_O09_08 (+15.8s) & SMC_28 (+6.9s) CO2 | 39 YSOs"
claim: "Using 7,260 frozen native NASA SPHEREx DR1 (2025) + QR3 (2026) Level-2 cutouts (2.42 to 5.01 um) paired with a live VizieR VMC (II/375) 18-arcsec neighbor audit across 39 Magellanic protostars and 8 control stars, we report three previously unpublished ice detections and a uniform Magellanic reference census extending De Marchi et al. (2025, arXiv:2509.13315) to massive protostars: (1) a 4.670 um absorption dip in massive SMC Bar protostar SMC_06 (1.52 deg SW of NGC 346; +10.14 sigma lines free / +9.69 sigma no lines across 66 clean D6 frames; +6.21s / +6.01s without the single 4.6745 um QR3 frame; DR1 +7.24s, QR3 +6.04s; 0/227 off-band CO nulls; survives 2-source VMC deblending at 9.7 sigma), most likely solid CO ice (~7 x 10^17 cm^-2, 68% range 5-10, 95% range 3-13 calibrated via Shimonishi et al. 2016; JWST NIRSpec G395H spectroscopy is needed to separate broad CO gas); (2) 4.27 um CO2 ice (+15.77 sigma, 2.62 +/- 0.22 x 10^17 cm^-2; DR1 +17.3s, QR3 +13.4s) and 3.05 um H2O ice (16.17 +/- 3.13 x 10^17 cm^-2) in VMC-isolated LMC_O09_08 (previously too noisy to fit in Oliveira et al. 2009); and (3) 4.27 um CO2 ice (+6.88 sigma, 0.509 +/- 0.077 x 10^17 cm^-2; DR1 +3.2s, QR3 +6.5s) in SMC_28, previously listed in Oliveira et al. (2013 Table 3) as showing neither H2O nor CO2 ice, testing the published 14-15.5 x 10^17 cm^-2 SMC water threshold and yielding a low threshold of about 2-4 x 10^17 cm^-2 across isolated SMC protostars. Credits De Marchi+2025, Oliveira+2009/2011/2013, Shimonishi+2010/2016/2018, and Pauly & Garrod 2018. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with mandatory ERRATUM_2027-01-02.md and updated display figures beside unmodified bundle_p2_v2 (22/22 tamper PASS, 11/11 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: astrochemistry-ices
uat:
  - "Interstellar medium"
  - "Astrochemistry"
  - "Protostars"
  - "Magellanic Clouds"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/spherex-magellanic-cloud-protostellar-ice-census"
coords:
  ra_deg: 12.144583
  dec_deg: -73.249194
identifiers:
  - "SMC_06"
  - "LMC_O09_08"
  - "SMC_28"
  - "SPHEREx DR1+QR3"
images:
  figure: findings/assets/spherex-magellanic-cloud-protostellar-ice-census/fig3_smc_bar_co_ice_and_dr1_qr3_repeatability.webp
  crosshair: false
  scale_label: "NASA SPHEREx DR1+QR3: Probable Solid 4.67 um CO Ice in Massive SMC Bar Protostar SMC_06 & Dual-Epoch Repeatability"
  cutout_label: "Probable CO Ice in SMC_06, Ice Spectroscopy Gallery, VMC-Isolated CO2/H2O & Water Threshold, and Null Controls/VMC Blending Audit"
  cutouts:
    - src: findings/assets/spherex-magellanic-cloud-protostellar-ice-census/fig3_smc_bar_co_ice_and_dr1_qr3_repeatability.webp
      label: "Fig 3: Probable solid 4.670 um CO ice in SMC_06 (+10.1s lines / +9.7s no-lines, DR1+QR3; QR3 has 1 in-band frame) & mission repeatability (blends/C-stars removed: H2O r=0.964, N=11)"
    - src: findings/assets/spherex-magellanic-cloud-protostellar-ice-census/fig1_lmc_smc_ice_spectra_gallery.webp
      label: "Fig 1 (erratum display): 2.42-5.01 um SPHEREx DR1+QR3 ice gallery highlighting LMC_O09_08 (+15.8s CO2), SMC_28 (+6.9s CO2) & SMC_06 (~7e17 CO, 68% 5-10)"
    - src: findings/assets/spherex-magellanic-cloud-protostellar-ice-census/fig2_co2_h2o_split_and_water_threshold.webp
      label: "Fig 2 (erratum display): VMC-isolated CO2/H2O audit (8 isolated high-SNR SMC targets; SMC_02 & SMC_22 noted) & direct test of Oliveira+2013 SMC water threshold (~2-4 vs 14-15.5e17)"
    - src: findings/assets/spherex-magellanic-cloud-protostellar-ice-census/fig4_null_controls_and_systematics.webp
      label: "Fig 4: Multi-instrument calibration (AKARI H2O med 0.936 excl. blend; Shimonishi+16 VLT & CO), 0/227 CO & 0/77 CO2 off-band nulls, CoG parity, and VMC II/375 blending audit"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + mandatory ERRATUM_2027-01-02.md"
  - label: smc_06 4.67 um co dip
    value: "+10.14s lines / +9.69s no-lines"
    dim: "Most likely solid CO (~7e17, 68% 5-10, 95% 3-13); 0/227 off-band nulls; 2-source VMC 9.7s"
  - label: new co2 ice detections
    value: "LMC_O09_08 (+15.8s) & SMC_28 (+6.9s)"
    dim: "SMC_28 previously listed without H2O/CO2 (Oliveira+13); SMC water threshold ~2-4 vs 14-15.5e17"
  - label: uniform 47-target census
    value: "39 Magellanic YSOs + 8 controls"
    dim: "7,260 frozen cutouts + VMC II/375 audit; extends De Marchi+2025; 22/22 tamper PASS"
---

## Executive Summary

- **For astronomers:** Analyzing `7,260` frozen native **NASA SPHEREx DR1 (2025) + QR3 (2026)** Level-2 spectral cutouts (`2.42 to 5.01 um`, bands `D4-D6`) alongside a live **VizieR VMC (`II/375`)** `18 arcsec` neighbor audit across `39` Magellanic Cloud protostars (`17` SMC, `22` LMC) and `8` empirical control stars (`bundle_p2_v2/` unmodified + mandatory `ERRATUM_2027-01-02.md` + `erratum_figures/`), we report three previously unpublished ice detections and a uniform Magellanic reference census extending **De Marchi et al. (2025, `arXiv:2509.13315`)** from low-mass NGC 346 YSOs to massive Magellanic protostars:
  1. **Probable Solid `4.67 um CO` Ice in Massive SMC Bar Protostar `SMC_06` (`1.52 deg` SW of NGC 346):** Across `66` clean `D6` frames (`41` DR1 + `25` QR3), an absorption feature peaks at `4.670 um` at **`+10.14 sigma`** (gas lines free) / **`+9.69 sigma`** (no lines), persisting when the single `4.6745 um` QR3 in-band frame is removed (`+6.21s` / `+6.01s`; DR1 alone `+7.24s`, QR3 alone `+6.04s`), with **`0/227`** off-band CO nulls (`max +2.44s`) and **`0/8`** control stars (`max +0.97s`). Free two-source deblending against its `3.60 arcsec` VMC neighbor confirms the dip sits cleanly on `SMC_06` (`9.7 sigma` on target vs `-2.2 sigma` on neighbor). Calibrated against the 6-star LMC CO benchmark (**Shimonishi et al. 2016**), the column density is **about `7 x 10^17 cm^-2`** (68% range `5 to 10`, 95% range `3 to 13 x 10^17 cm^-2`, with the single QR3 in-band frame driving the upper end). The carrier is **most likely solid CO ice**, with broad gas-phase CO not excluded at SPHEREx `R ~ 130` (JWST NIRSpec `G395H` spectroscopy is needed to settle it). (`SMC_06`'s `CO2` column `18.8`, 68% `11.7-32.8 x 10^17 cm^-2`, is consistent with, but poorly constrained relative to, Spitzer `15.2 um` `19.2 +/- 0.5`; its VMC-blended `H2O` ratios are excluded.)
  2. **Dual-Epoch `4.27 um CO2` + `3.05 um H2O` Ice in `LMC_O09_08`:** In `LMC_O09_08` - previously flagged as too noisy to fit in **Oliveira et al. (2009)** (`0.63 +/- 0.77`) - SPHEREx detects `4.27 um CO2` ice at **`+15.77 sigma`** (`2.62 +/- 0.22 x 10^17 cm^-2`; DR1 `+17.3s`, QR3 `+13.4s`) and `3.05 um H2O` ice (`16.17 +/- 3.13 x 10^17 cm^-2`), VMC-isolated (`8.68 arcsec`) with zero archival JWST spectra within `60 arcsec`.
  3. **`4.27 um CO2` Ice in `SMC_28` & Direct Test of the Published SMC Water-Ice Threshold:** In `SMC_28` - published in **Oliveira et al. (2013, Table 3)** as showing neither `H2O` nor `CO2` ice - SPHEREx detects `4.27 um CO2` ice at **`+6.88 sigma`** (`0.509 +/- 0.077 x 10^17 cm^-2`; DR1 `+3.2s`, QR3 `+6.5s`, large-beam `H2O = 5.83 +/- 1.94 x 10^17 cm^-2`). Across the `14` VMC-isolated SMC protostars (`N = 9` with VLT `H2O`), weighted fits yield a **low water threshold of about `2 to 4 x 10^17 cm^-2`**, far below the published `14 to 15.5 x 10^17 cm^-2` (**Oliveira et al. 2013**).
  4. **Uniform 39-Protostar + 8-Control Magellanic Census & Benchmarks:** Excluding all 5 VMC-blended targets from `CO2/H2O` ratios yields consistent SMC (`16.95%`, `N = 8`) and LMC (`23.50%`, `N = 16`, `MWU p = 0.106`) medians, extending **De Marchi et al. (2025)**. On published VLT SMC benchmarks (**Oliveira et al. 2011, 2013**), lower SPHEREx `H2O` accounts for roughly half (`~44-52%`, true Oliveira+2011 four) to roughly two thirds (`~62-67%`, five high-SNR targets) of the apparent ratio rise; **Shimonishi et al. (2018, `arXiv:1806.07120`)** (`SMC_34` AKARI `H2O = 17 +/- 5`) shows beam dilution alone does not explain every source. Removing blends and carbon stars gives AKARI `H2O` median `0.936` (`N = 10`) and `H2O` DR1-vs-QR3 Spearman `r = 0.964` (`N = 11`), with `0/8` control-star FPs and `0/77` off-band `CO2` nulls.
- **Plain-language summary:** NASA's new all-sky infrared space telescope SPHEREx (`2025-2026`) lets us inspect frozen carbon monoxide (`CO`), carbon dioxide (`CO2`), and water (`H2O`) ice inside `39` massive newborn stars across the Large and Small Magellanic Clouds - dwarf galaxies with `2x` to `5x` fewer heavy elements than the Milky Way. We find probable frozen `CO` ice (`+10.1 sigma`) in massive Small Magellanic Cloud protostar `SMC_06` (far from NGC 346), detect frozen `CO2` ice in `LMC_O09_08` (`+15.8 sigma`) and `SMC_28` (`+6.9 sigma`, previously listed with no ice at all), and show across massive SMC protostars that `CO2` ice forms at a much lower water-ice threshold (`~2-4` vs `14-15.5 x 10^17 cm^-2`), extending JWST's NGC 346 findings (**De Marchi et al. 2025**) across the Magellanic Clouds.

## Summary of Certified Detections (`bundle_p2_v2` + `ERRATUM_2027-01-02.md`)

| Target / Sample | Certified Measurement | Validation & Controls |
|---|---|---|
| `SMC_06` (`4.670 um` probable solid `CO`) | **`+10.14s` lines / `+9.69s` no-lines**; `~7e17` (`68% 5-10`, `95% 3-13`) | DR1 `+7.24s`, QR3 `+6.04s` (1 in-band frame); no-4.6745 `+6.21s`; 2-src VMC `9.7s`; `0/227` nulls |
| `LMC_O09_08` (`4.27 um CO2` + `3.05 um H2O`) | **`+15.77s` `CO2` (`2.62 +/- 0.22e17`)**, `H2O 16.17 +/- 3.13e17` | DR1 `+17.3s`, QR3 `+13.4s`; VMC-isolated (`8.68"`); `0` JWST spectra `< 60"` |
| `SMC_28` (`4.27 um CO2`, O13 Table 3: no ice) | **`+6.88s` `CO2` (`0.509 +/- 0.077e17`)**, `H2O 5.83 +/- 1.94e17` | DR1 `+3.2s`, QR3 `+6.5s`; tests O13 threshold -> low threshold **`~2-4e17`** |
| Uniform 39-YSO + 8-control census | VMC-isolated `CO2/H2O`: SMC `16.95%` (`N=8`), LMC `23.50%` (`N=16`) | `MWU p=0.106`; `0/8` star nulls, `0/77` off-band `CO2` nulls; blends-removed `H2O` `r=0.964` |

## Prior Work, Mandatory Erratum & Offline Reproducibility

- **Literature Credits:** **De Marchi et al. (2025, `arXiv:2509.13315`)** (first SMC `CO` ice and metallicity result in NGC 346 with JWST); **Oliveira et al. (2009, 2011, 2013)**; **Shimonishi et al. (2010, 2016, 2018 `arXiv:1806.07120`)**; **Pauly & Garrod (2018, `arXiv:1801.08197`)**; VizieR `VMC (II/375)`.
- **Mandatory Erratum (`ERRATUM_2027-01-02.md` & `erratum_figures/`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all seven required disclosures from `OPUS56_AUDIT_R2.md` Section 5 (`H2O` blend-removed stats `0.936`/`0.964`, relabeled Fig 2A naming `SMC_02` & `SMC_22`, `SMC_06` `CO` uncertainty `5-10`/`3-13` & `CO2` `11.7-32.8`, low water threshold `2-4`, `Shimonishi+2018`, `LMC_ST06` JWST PID `3702`, and `LMC_O09_06/07`).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + `erratum_figures/` + verbatim R1-R2 audits):** [10.5281/zenodo.25888110](https://doi.org/10.5281/zenodo.25888110)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `9170f0594d0ef96dc2696704e0ba00039e8142b280ffbf83632b210cd3888e5f`):** [https://github.com/Belzedar94/spherex-magellanic-cloud-protostellar-ice-census/releases/tag/v1.0.0](https://github.com/Belzedar94/spherex-magellanic-cloud-protostellar-ice-census/releases/tag/v1.0.0)
