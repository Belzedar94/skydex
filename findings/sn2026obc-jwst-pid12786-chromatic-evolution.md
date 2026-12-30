---
id: sn2026obc-jwst-pid12786-chromatic-evolution
name: "SN 2026obc (ZTF26aayznam): Two-Epoch JWST 0.97-21.0 um Chromatic Evolution, PSF-Matched Mid-IR Fading, and 5x2 Dust Transfer Benchmark"
short_description: "Two-epoch JWST PID 12786 1-21 um fading of Type Icn SN 2026obc (9.9x at 2 um vs 2.8x at 5 um) and 5x2 dust benchmark"
subtitle: "S . E2 . [PHYS] (90.91 rest d: 9.87x fade at 2 um vs 2.82x at 5 um across 16 L2 dithers & LRS, F1130W/F1280W LOO fade, finite-depth shell degeneracy) | Certified"
claim: "From two-epoch public JWST Cycle 5 DDT PID 12786 observations (PI: Kyle Davis; NIRSpec IFU o001/o005 plus 16 independent L2 NRS1 x1d dithers, MIRI LRS o052/o053 and o006/o007 excluding failed o002/o003 per WOPR 89677, and MIRI F1130W-F2100W imaging; no matching public two-epoch JWST analysis of SN 2026obc located in SkyDex, arXiv, Zenodo, Europe PMC, Crossref, DataCite, or TNS through 2026-12-30T22:25:55Z; OpenAlex and Semantic Scholar returned HTTP 429 and remain unknown), we measure the 0.97-21.0 um chromatic evolution of Type Icn supernova SN 2026obc (RA 16.95597083 deg, Dec +41.99538611 deg; Ho et al. AstroNote 2026-176; Wise et al. AstroNote 2026-180). Over 90.91 rest days (+97.4 to +188.3 d, conditional on z_local_gas = 0.01985; host catalog remains UNRESOLVED_CATALOG_CONFLICT), the 0.50 arcsec NIRSpec IFU continuum fades by 9.869x at 1.94-2.10 um (186.79 to 18.93 uJy) versus 2.820x at 4.95-5.20 um (345.72 to 122.58 uJy). Every single pairing of the 16 independent L2 NRS1 dithers preserves this chromatic ordering (G235M 5.128 to 5.596x vs G395M 2.430 to 2.680x), and MIRI LRS independently measures 2.825x fading at 5 um (340.23 to 120.44 uJy; L2 ON nod pairs 2.727x and 2.905x). Leave-one-out PSF-matched MIRI imaging detects fading at F1130W (+35.59 +/- 3.78 uJy, +15.86%, score 9.41) and F1280W (+24.15 +/- 3.97 uJy, +13.65%, score 6.09) with 0/7 held-out controls and 0/8 sign reversals across all 4 bands, while F1500W (+13.66 +/- 3.69 uJy, +9.20%) remains a lower-contrast trend and F1800W is consistent with zero. On the joint 41-point SED, a single-temperature optically thin 0.10 um silicate model fails (chi2 = 2303.65; 1184.69 with G23 R_V=3.1), whereas finite-depth spherical shells across all 5 tested materials (silicate 0.10/10 um, graphite 1.0 um, amorphous carbon, alpha-SiC 0.10 um, both 7p tied and 8p free, plus 6p grey BB) fit cleanly (chi2 = 48.98 to 54.63). Dust composition, the sign of any dust-mass change, and the physical fading mechanism remain explicitly undetermined. Independently audited across 6 rounds (GPT-6.3 Astra max R1-R5, certified by Claude Opus 5.6 xhigh R6 at S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA; 95/95 byte-identical dual cold replays)."
claim_type: characterization
status: candidate
known_host: true
kind: supernova-infrared-spectroscopy
uat:
  - "Supernovae"
  - "Core-collapse supernovae"
  - "Circumstellar dust"
  - "Infrared spectroscopy"
  - "Transient sources"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-30"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/sn2026obc-jwst-pid12786-chromatic-evolution"
coords:
  ra_deg: 16.95597083
  dec_deg: 41.99538611
identifiers:
  - "SN 2026obc"
  - "ZTF26aayznam"
  - "JWST PID 12786"
  - "AT 2026obc"
images:
  figure: findings/assets/sn2026obc-jwst-pid12786-chromatic-evolution/fig2_sn2026obc_chromatic_evolution_and_shells.webp
  crosshair: false
  scale_label: "SN 2026obc (ZTF26aayznam) JWST PID 12786 Two-Epoch 0.97-21.0 um Chromatic Evolution & 5x2 Dust Transfer Benchmark"
  cutout_label: "PSF-Matched MIRI Fading & IFU Morphology, 41-Point Two-Epoch SED & Shells, 5x2 Degeneracy & Powering, and L2 Dither / Molecular / LOO Controls"
  cutouts:
    - src: findings/assets/sn2026obc-jwst-pid12786-chromatic-evolution/fig1_sn2026obc_miri_psfmatched_and_ifu.webp
      label: "Fig 1: C1 PSF-matched MIRI F1130W/F1280W fading and E2 NIRSpec IFU morphology (note: bright southern edge spot in Panel C is a crop edge from star C8 at 5.2 arcsec south, not a second source)"
    - src: findings/assets/sn2026obc-jwst-pid12786-chromatic-evolution/fig2_sn2026obc_chromatic_evolution_and_shells.webp
      label: "Fig 2: Two-epoch 0.97-21.0 um SED (9.87x at 2 um vs 2.82x at 5 um), thin 0.10 um silicate failure (chi2 = 2303.65), and finite-depth shell fits"
    - src: findings/assets/sn2026obc-jwst-pid12786-chromatic-evolution/fig3_sn2026obc_model_degeneracy_and_powering.webp
      label: "Fig 3: Complete 5x2 matched-DOF spherical shell degeneracy (48.98-54.63 across 5 materials), mixture tests, and illustrative powering tracks"
    - src: findings/assets/sn2026obc-jwst-pid12786-chromatic-evolution/fig4_sn2026obc_molecular_dq_and_psf_controls.webp
      label: "Fig 4: 16-dither L2 NRS1 two-band verification, exact 12-word STScI DQ flags, LRS ON/OFF nods, and 0/7 held-out LOO MIRI controls"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (R6 Certified)"
    dim: "Audited R1-R5 by GPT-6.3 Astra (max) & certified R6 by Claude Opus 5.6 (xhigh); dust composition & cause explicitly open"
  - label: chromatic fade
    value: "9.87x (2 um) vs 2.82x (5 um)"
    dim: "90.91 rest d (0.50 arcsec IFU); 16 L2 NRS1 pairs 5.13-5.60x vs 2.43-2.68x; MIRI LRS 2.825x at 5 um"
  - label: miri imaging
    value: "F1130W +15.9%, F1280W +13.7%"
    dim: "+35.59 +/- 3.78 & +24.15 +/- 3.97 uJy (LOO 0/7 controls, 0/8 reversals); F1500W lower-contrast trend"
  - label: dust & replay
    value: "Thin Sil 2304 vs Shells 49-55"
    dim: "Finite-depth silicate & carbon shells both fit 41-pt SED; 95/95 byte-identical dual cold replays, 72/72 checks"
---

## Executive Summary

- **For astronomers:** We release a zero-network, byte-reproducible two-epoch `0.97-21.0 um` benchmark of the Type Icn supernova **SN 2026obc (`ZTF26aayznam`)** using public 0-month **JWST Cycle 5 DDT Program PID 12786** observations (**PI: Kyle Davis**; NIRSpec IFU `o001`/`o005` + all `16` L2 `NRS1` `x1d` dithers, MIRI LRS `o052`/`o053` and `o006`/`o007` excluding failed `o002`/`o003` per `WOPR 89677`, and MIRI `F1130W..F2100W` imaging). Discovery, classification, and multi-wavelength precedents belong to ZTF / Ho et al. (`AstroNote 2026-176`), Wise et al. (`AstroNote 2026-180`), Wiston et al. (`AstroNote 2026-189`, VLA `< 15 uJy`), Camilo et al. (`AstroNote 2026-192`, NOEMA `< 62 uJy`), Jacobson-Galan et al. (`AstroNote 2026-196`, Chandra), Dong et al. (`AstroNote 2026-203`, NuSTAR), and single-epoch `SN 2023xgo` by Davis et al. (`arXiv:2606.00208`). No matching public two-epoch JWST analysis of `SN 2026obc` was found in SkyDex, arXiv, Zenodo, Europe PMC, Crossref, DataCite, or TNS through `2026-12-30T22:25:55Z` (OpenAlex and Semantic Scholar returned HTTP 429 and remain unknown). Over `90.91` rest days (`+97.4` to `+188.3 d`, conditional on `z_local_gas = 0.01985`; legacy catalog `2MFGC 00823` remains `UNRESOLVED_CATALOG_CONFLICT`), the `0.50"` NIRSpec IFU continuum drops **`9.869x`** at `1.94-2.10 um` (`186.79 -> 18.93 uJy`) versus **`2.820x`** at `4.95-5.20 um` (`345.72 -> 122.58 uJy`). The ordering persists across every single cross-epoch pairing of the `16` independent L2 `NRS1` dithers (`G235M`: `5.128-5.596x` vs `G395M`: `2.430-2.680x`), across `0.30"-0.60"` apertures, in relative 2-component morphology (`17.38x` vs `2.81x`), and in MIRI LRS (`2.825x` at `5 um`; L2 ON nod pairs `2.727x` and `2.905x`). Leave-one-out PSF-matched MIRI imaging (empirical `C1` kernel; `99.9%` `+30 uJy` disk injection recovery) measures confirmed fading in **`F1130W` (`+35.59 +/- 3.78 uJy`, `+15.86%`, score `9.41`)** and **`F1280W` (`+24.15 +/- 3.97 uJy`, `+13.65%`, score `6.09`)** with **`0/7` held-out controls** and **`0/8` sign reversals** across all 4 bands (`F1500W` stays `LOWER_CONTRAST_TREND`; `F1800W` is consistent with zero; note that the bright southern edge feature in Fig 1C is an edge-cropping artifact from control star `C8` at ~`5.2"` south, not a second source). On the joint 41-point SED, a single-temperature, optically thin `0.10 um` silicate model fails (`chi2 = 2303.65`; `1184.69` with `G23 R_V=3.1`) across all 9 sensitivity challenges, whereas finite-depth spherical shells across all 5 tested materials (silicate `0.10/10 um`, graphite `1.0 um`, amorphous carbon, `alpha-SiC 0.10 um`, both 7p tied and 8p free, plus 6p grey BB) fit comparably (`48.98-54.63`). **Dust composition, optical-depth regime, dust mass-change sign, and physical fading mechanism are explicitly not determined in two epochs.** Independently audited across 6 rounds (`GPT-6.3 Astra max` R1-R5; certified by `Claude Opus 5.6 xhigh` R6 at **`S . E2 . [PHYS]`**, `VERDICT: OPUS_CERTIFIED_P2_EUREKA`; `95/95` byte-identical dual cold replays).
- **Plain-language summary:** SN 2026obc is a rare "Type Icn" exploding star, a supernova slamming into dense, carbon-rich gas shed right before death. Using two public snapshots taken 91 rest-frame days apart by the James Webb Space Telescope across `1 to 21 microns`, we measured a dramatic wavelength split: near `2 microns` the explosion dimmed almost **10 times**, while at `5 microns` it faded less than **3 times**, with measurable fading extending all the way out to `11.3` and `12.8 microns` (`0` false alarms across 7 control stars). Testing a complete grid of dust models shows that simple, transparent, tiny silicate dust fails badly, while denser dust shells made of either silicates or carbon fit equally well, giving astronomers a clean, open two-epoch infrared benchmark without overclaiming what the dust is made of or whether dust mass grew or shrank.

## Certified Two-Epoch Chromatic & Dust-Model Summary

| Diagnostic / Model | Measurement / Fit | Scope / Caveat |
|---|---|---|
| **NIRSpec IFU `0.50"` (`2 um` vs `5 um`)** | **`9.869x` vs `2.820x`** (`90.91` rest d) | Confirmed across `r = 0.30"-0.60"` & relative 2-comp (`17.38x` vs `2.81x`) |
| **16 Independent L2 `NRS1` Dithers** | **`5.128-5.596x` (`G235M`) vs `2.430-2.680x` (`G395M`)** | Ordering holds in all `16/16` single-dither pairings (extraction bounds) |
| **MIRI LRS (`5 um`)** | **`2.825x`** (`340.23 -> 120.44 uJy`) | L2 ON nod pairs `2.727x` & `2.905x`; OFF sky near zero |
| **MIRI PSF-Matched `F1130W` / `F1280W`** | **`+35.59 +/- 3.78` (`+15.86%`) / `+24.15 +/- 3.97 uJy` (`+13.65%`)** | `0/7` held-out LOO controls, `0/8` reversals; `F1500W` remains trend |
| **Thin `0.10 um` Silicate (5p)** | **`chi2 = 2303.65` (`1184.69` w/ `G23`)** | Fails across all 9 sensitivity challenges (`353.3-2177.9`) |
| **5x2 Spherical Shells (7p tied / 8p free) & Grey BB (6p)** | **`chi2 = 48.98 to 54.63` (`33-35` dof)** | Finite-depth silicate & carbon shells fit cleanly; composition & mass sign open |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Public **JWST Cycle 5 DDT Program PID 12786** (PI: Kyle Davis), ZTF / Ho et al. (`AstroNote 2026-176`), Wise et al. (`AstroNote 2026-180`), Wiston et al. (`AstroNote 2026-189`), Camilo et al. (`AstroNote 2026-192`), Jacobson-Galan et al. (`AstroNote 2026-196`), Dong et al. (`AstroNote 2026-203`), and Davis et al. (`arXiv:2606.00208`).
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v6/` + verbatim R1-R6 audits):** [10.5281/zenodo.25813244](https://doi.org/10.5281/zenodo.25813244)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `351790c68fd8c99bd8048c0e49bd51191ba5c38ff4a4b551f29ae74098c0e84c`):** [https://github.com/Belzedar94/sn2026obc-jwst-pid12786-chromatic-evolution/releases/tag/v1.0.0](https://github.com/Belzedar94/sn2026obc-jwst-pid12786-chromatic-evolution/releases/tag/v1.0.0)
