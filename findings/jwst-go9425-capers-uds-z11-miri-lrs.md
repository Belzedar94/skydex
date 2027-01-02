---
id: jwst-go9425-capers-uds-z11-miri-lrs
name: "JWST GO 9425 PHOENIX: MIRI LRS [O III] & H-alpha in CAPERS-UDS-z11 (z = 11.006 +/- 0.024)"
short_description: "JWST GO 9425 MIRI LRS detects [O III] & H-alpha in CAPERS-UDS-z11 (z=11.01), ruling out z=11.17 at ~5s"
subtitle: "S . E2 . [PHYS] | Rules out z=11.1736 at ~5s (0/3,000 inj.) | ~6x H-alpha flux vs CEERS2-588 | Certified"
claim: "Public JWST Cycle 4 GO 9425 PHOENIX MIRI LRS spectra (PI Sander Schouws and the PHOENIX team, two visits, 11.04 h) detect [O III] 4959,5007 blended with H-beta (F5007 = 5.13 +/- 0.85 x 10^-18 erg/s/cm^2, 7.9 sigma blank-slit) and H-alpha (FHa = 3.33 +/- 0.55 x 10^-18 erg/s/cm^2, 4.5 to 6.0 sigma) from CAPERS-UDS-z11 (CAPERS-126973 / UDS-126973), confirmed across both 5.5 h visits and all four fixed-WCS detector nod columns (mean H-alpha 3.16 +/- 0.62 x 10^-18, nod scatter 2.6x formal errors). Including across-slit position uncertainty, the two lines give z = 11.006 +/- 0.024 (stat 10.9920 +/- 0.0073), agreeing with the published 11.008 +/- 0.017 (arXiv:2610.12322) and excluding the published DLA-sample redshift z = 11.1736 (Heintz et al., arXiv:2606.30787) at about 5 sigma (0 of 3,000 blank-sky injections; with slit position free, the rejection rests on H-alpha). Against the similar z = 11.04 galaxy CEERS2-588 (Harikane et al. 2026 MRS), the observed H-alpha flux is about 6 times (more than 3.4 to 4.1 times at 2 sigma) the published 3-sigma limit; under matched dust laws, log10(xi_ion) spans 24.78 +/- 0.21 (SMC A_V=0.74, matching/below CEERS2-588 < 24.9) to 25.35 +/- 0.14 (Calzetti) and 25.86 +/- 0.08 (no dust). This places CAPERS-UDS-z11 as the 7th galaxy at z > 10 and 3rd at z >= 10.99 with spectroscopic MIRI [O III] + H-alpha (4th counting [O III] alone) found as of 2027-01-01. Nebular dust (0.9 to 2.7 sigma hint; no nebular dust is required at 2 sigma) and conditional low-branch metallicity (12+log(O/H) ~ 7.4) stay at E1. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (23/23 tamper PASS, 9/9 bit-exact cold replay; mandatory ERRATUM_2027-01-02.md and erratum display figures published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: high-z-galaxy-spectroscopy
uat:
  - "High-redshift galaxies"
  - "Lyman-break galaxies"
  - "Infrared spectroscopy"
  - "Reionization"
  - "Starburst galaxies"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go9425-capers-uds-z11-miri-lrs"
coords:
  ra_deg: 34.264439
  dec_deg: -5.096232
identifiers:
  - "CAPERS-UDS-z11"
  - "CAPERS-126973"
  - "UDS-126973"
  - "JWST GO 9425"
images:
  figure: findings/assets/jwst-go9425-capers-uds-z11-miri-lrs/fig1_capers_uds_z11_miri_2d_and_l2b_nods.webp
  crosshair: false
  scale_label: "JWST GO 9425 PHOENIX MIRI LRS: [O III] + H-alpha in CAPERS-UDS-z11 at z = 11.006 +/- 0.024"
  cutout_label: "2D MIRI Trace & Fixed-WCS Nods, Joint PRISM+MIRI Lines vs z=11.1736, and 10-Galaxy z > 10 MIRI Census"
  cutouts:
    - src: findings/assets/jwst-go9425-capers-uds-z11-miri-lrs/fig1_capers_uds_z11_miri_2d_and_l2b_nods.webp
      label: "Fig 1 (erratum display): 2D MIRI LRS trace, pipeline box offset, fixed-WCS nods across 4 detector cols, and ~5s exclusion of z=11.1736"
    - src: findings/assets/jwst-go9425-capers-uds-z11-miri-lrs/fig2_capers_uds_z11_rest_optical_lines_and_prism.webp
      label: "Fig 2 (erratum display): Stitched 0.75-9.1 um PRISM + MIRI LRS spectrum, [O III]+Hb & H-alpha fits across both visits, and off-slit companion"
    - src: findings/assets/jwst-go9425-capers-uds-z11-miri-lrs/fig3_capers_uds_z11_cosmic_dawn_dust_and_census.webp
      label: "Fig 3: 10-galaxy z > 10 JWST MIRI census, dust hint across PRISM reductions, SMC/Calzetti/no-dust xi_ion vs CEERS2-588, and invariance checks"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + mandatory ERRATUM_2027-01-02.md"
  - label: miri lrs lines (11.04 h)
    value: "[O III] 5.13 +/- 0.85 | H-alpha 3.33 +/- 0.55"
    dim: "10^-18 erg/s/cm^2; H-alpha 4.5-6.0s; all 4 fixed-WCS nod cols positive (mean 3.16 +/- 0.62)"
  - label: redshift resolution
    value: "z = 11.006 +/- 0.024 (slit-pos incl.)"
    dim: "Confirms 11.01; excludes Heintz+ 2606.30787 z = 11.1736 at ~5s (0/3,000 blank-sky inj.)"
  - label: ceers2-588 contrast
    value: "~6x H-alpha flux (>3.4-4.1x at 2s)"
    dim: "log xi_ion 24.78 (SMC) to 25.86 (no dust) vs <24.9; dust 1-3s hint (E1); 23/23 PASS"
---

## Executive Summary

- **For astronomers:** Analyzing the newly public `11.04 hr` **JWST Cycle 4 GO 9425 PHOENIX** MIRI LRS spectroscopy (PI **Sander Schouws** and the **PHOENIX** collaboration, `phoenix.strw.leidenuniv.nl`; two visits `o001` & `o002`, `CAL_VER = 3.0.0`, MAST public release `2026-12-09`; companion **ALMA Large Program PHOENIX `2025.1.01606.L`**) alongside frozen GO 6368 CAPERS NIRSpec PRISM data (`PI Mark Dickinson`), we deliver an offline, zero-network analysis (`bundle_p2_v2/` unmodified + mandatory `ERRATUM_2027-01-02.md` + erratum display figures):
  1. **Certified Line Detections & Redshift Resolution (`S . E2 . [PHYS]`):** Optimal spatial-profile extraction (correcting a `0.45 arcsec` MAST pipeline `x1d` extraction-box placement error; source sky position projects to col `36.35`, fitted broadened profile `FWHM = 0.57 +/- 0.05 arcsec` sits at col `34.6`) detects `[O III] 4959,5007` blended with `H-beta` (`F5007 = 5.13 +/- 0.85 x 10^-18 erg/s/cm^2`, `7.9 sigma` blank-slit, `Delta chi^2 = +62.8`) and `H-alpha` (`FHa = 3.33 +/- 0.55 x 10^-18 erg/s/cm^2`, **`4.5 to 6.0 sigma`** across all-wavelength blank-slit and local noise estimators, `Delta chi^2 = +67.5`). Both lines repeat across visits `o001` and `o002` and across all four fixed-WCS detector nod columns (`8.9, 17.5, 26.0, 34.6`: `mean H-alpha = 3.16 +/- 0.62 x 10^-18`, column averages `3.19, 3.24, 2.68, 3.52`, empirical inter-nod scatter `2.6x` formal per-nod errors). Marginalizing over across-slit source position gives **`z = 11.006 +/- 0.024`** (`10.9920 +/- 0.0073` statistical only), confirming `11.008 +/- 0.017` (`arXiv:2610.12322` / `DJA v4.6`) and **excluding the published DLA-sample redshift `z = 11.1736` (`Heintz et al., arXiv:2606.30787`) at about `5 sigma` (`0 of 3,000` blank-sky injections; `4.8 sigma` with slit position free, `5.2 sigma` with `0.10 arcsec` prior, driven by `H-alpha` when slit position is free)**, supporting Heintz et al.'s own warning that DLAs can bias `z > 10` redshifts upward. The `z = 5.7846` neighbor (`0.61 arcsec` at `PA +11.3 deg`) lies `0.50 arcsec` off the slit centerline (outside the `0.255 arcsec` slit half-width) and has no bright lines at `6.00` or `7.87 um`.
  2. **Like-for-Like Comparison with `CEERS2-588` & Updated 10-Galaxy `z > 10` MIRI Census:** Among published `z > 10` MIRI spectroscopic studies we found as of `2027-01-01`, `CAPERS-UDS-z11` is the **7th galaxy at `z > 10` and 3rd at `z >= 10.99` with spectroscopic MIRI `[O III]` + `H-alpha`** (`4th` at `z >= 10.99` counting `[O III]` alone, noting Maisie's Galaxy's `[O III]` flux is `2.9 sigma`). Against the similar `z = 11.04` galaxy `CEERS2-588` (`Harikane et al. 2026`, MRS non-detection; similar `M_UV`, UV slope, and size, noting `CEERS2-588` has a Balmer break and higher metallicity), `CAPERS-UDS-z11`'s observed `H-alpha` flux is **about `6` times (`6.2 +/- 1.0x`, more than `3.4 to 4.1` times at `2 sigma`)** the `3-sigma` limit for `CEERS2-588` (noting `LRS` vs `MRS`). Under matched dust laws, `log10(xi_ion)` spans **`24.78 +/- 0.21`** (SMC `A_V = 0.74`, matching/below `CEERS2-588 < 24.9`), **`25.35 +/- 0.14`** (Calzetti `A_V = 0.74`), and **`25.86 +/- 0.08`** (no dust), so any `xi_ion` excess requires specifying the dust curve.
  3. **Honest `E1` Caveats:** Combining MIRI `H-alpha` with PRISM `H-gamma`/`H-delta` (`Kokorev+ 25` set `H-gamma` aside near the PRISM edge; `DJA v4.6` & frozen `s2d` across LRS/PRISM flux scales `1.0-1.8`) yields only a **`0.9 to 2.7 sigma` (`1 to 3 sigma`) hint** for nebular dust (no nebular dust is required at `2 sigma`). `EW_0(H-alpha)` (`1094 +/- 211 A` using flat-`f_nu` `F444W` vs `768 A` using LRS continuum) and low-branch strong-line metallicity (`12+log(O/H) = 7.37 +/- 0.29` including Sanders+ 24 scatter) remain conditional (`E1`).
- **Plain-language summary:** NASA's James Webb Space Telescope observed `CAPERS-UDS-z11` - a galaxy shining just `414 million years` after the Big Bang - for `11 hours` in mid-infrared light (GO 9425 PHOENIX, PI Sander Schouws). Correcting a half-arcsecond placement offset in the default archive extraction box, we recover glowing oxygen (`[O III]`) and hydrogen (`H-alpha`) across both telescope visits and all four detector nod positions. Those two lines pin down the galaxy's distance (`z = 11.006 +/- 0.024`), ruling out a conflicting higher redshift (`11.1736`) from an earlier catalog at about `5 sigma`, and show roughly six times brighter `H-alpha` emission than the otherwise similar `z = 11.04` galaxy `CEERS2-588`.

## Summary of Certified Measurements (`bundle_p2_v2` + `ERRATUM_2027-01-02.md`)

| Measurement | Certified Value | Notes & Controls |
|---|---|---|
| `[O III] 5007` flux (`11.04 h` LRS) | **`5.13 +/- 0.85 x 10^-18 erg/s/cm^2`** | `7.9 sigma` blank-slit (`Delta chi^2 = +62.8`); visits `5.01` & `4.95` |
| `H-alpha 6565` flux (`11.04 h` LRS) | **`3.33 +/- 0.55 x 10^-18 erg/s/cm^2`** | **`4.5 to 6.0 sigma`**; fixed-WCS nod mean `3.16 +/- 0.62`, all 4 cols positive |
| Slit-marginalized redshift | **`z = 11.006 +/- 0.024`** (`10.992 +/- 0.007` stat) | Matches `11.008` (`2610.12322`); **excludes `11.1736` at `~5 sigma` (`0/3,000` inj.)** |
| `H-alpha` flux vs `CEERS2-588` | **About `6x` (`> 3.4 to 4.1x` at `2 sigma`)** | `log10(xi_ion)` = `24.78` (SMC), `25.35` (Calzetti), `25.86` (no dust) vs `< 24.9` |
| Nebular dust & metallicity (`E1`) | **`1 to 3 sigma` dust hint; `12+log(O/H) ~ 7.4`** | No nebular dust required at `2 sigma`; conditional low branch |

## Prior Work, Mandatory Erratum & Offline Reproducibility

- **Program & Literature Credits:** JWST Cycle 4 GO 9425 PHOENIX (**PI Sander Schouws** & the PHOENIX team, `phoenix.strw.leidenuniv.nl`; companion ALMA Large Program `2025.1.01606.L`); JWST Cycle 3 GO 6368 CAPERS (PI Mark Dickinson); Kokorev et al. (2025, `arXiv:2504.12504`); CAPERS survey (`arXiv:2610.12322`); Heintz et al. (`arXiv:2606.30787`); Harikane et al. (`arXiv:2601.21833`); Helton et al. (`arXiv:2512.19695`); Lin et al. (`arXiv:2610.40633`); Larson et al. (`arXiv:2607.08749`); Zavala et al. (2024); Mitsuhashi et al. (2026); Alvarez-Marquez et al. (2025, 2026); Hsiao et al. (2024).
- **Mandatory Erratum (`ERRATUM_2027-01-02.md` & `erratum_figures/`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, applying all 10 mandatory Opus R2 Section 5 clarifications (including calibrated `~5 sigma` `0/3,000` injection rejection of `z = 11.1736` and empirical nod-scatter reporting).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + `erratum_figures/` + verbatim R1-R2 audits):** [10.5281/zenodo.25885532](https://doi.org/10.5281/zenodo.25885532)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `c0bdb11d0a0f4c312a227306dfa9a10a8bb4414659fa0d5d0a3355eb83465dcc`):** [https://github.com/Belzedar94/jwst-go9425-capers-uds-z11-miri-lrs/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go9425-capers-uds-z11-miri-lrs/releases/tag/v1.0.0)
