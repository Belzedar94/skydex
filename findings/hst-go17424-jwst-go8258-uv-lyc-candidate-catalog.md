---
id: hst-go17424-jwst-go8258-uv-lyc-candidate-catalog
hunt: high-z-lyman-continuum-leakers
name: "Archival UV-Continuum (696-788 A) Measurement and Gaia-DR3 Astrometric-Rescue Catalog of All 9 Preselected Galaxies in HST GO 17424 & JWST GO 8258"
short_description: "9 HST GO 17424 UV galaxies (A·E2 [POP]): 5 Gaia-registered UV-continuum candidates (3 strict+chrono) + JWST GO 8258"
subtitle: "A·E2 [POP] (5/9 primary UV candidates across 21/21 native exposures; 3/9 strict Gaia + chrono; J0817 JWST 6/6 dithers) · Astra R20 Certified"
claim: "In nine preselected UV-bright galaxies from HST GO 17424, five have positive native UV aperture flux in every selected exposure and pass the published primary photometric, stored-order split, registration and model cuts. Two require large relative WCS corrections. J0950 depends on a high-RUWE tie for two-star UV registration, and J1220-0051 fails one chronological half. One further object is marginal and three have core limits. These are candidates for follow-up. Complementary JWST GO 8258 data show persistent, model-dependent broad emission around H-alpha in J0817. Independent archival reanalysis crediting HST Cycle 31 GO 17424 and JWST Cycle 4 GO 8258 (PI: Rui Marques-Chaves) plus material precedent HST Cycle 34 GO 18391 (PI: Claudia Scarlata; covering J1220+0842 and J0817+3241), with no claim to first recognition of LyC leakage. Audited through Round 20 and certified by GPT-6.3 Astra (max) R20 (A · E2 · [POP], 8/8 gates, VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: high-z-uv-lyc-candidate-catalog
batch_count: 9
uat:
  - "High-redshift galaxies"
  - "Ultraviolet astronomy"
  - "Reionization"
  - "Galaxy spectroscopy"
  - "Astrometry"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog"
coords:
  ra_deg: 124.41154167
  dec_deg: 32.68558333
identifiers:
  - "J0817+3241"
  - "J0950+0523"
  - "J1220+0842"
  - "J0850+1549"
  - "J1220-0051"
  - "HST GO 17424"
  - "JWST GO 8258"
images:
  figure: findings/assets/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/fig1_all9_lyc_and_opt_cutouts.webp
  crosshair: false
  scale_label: "HST GO 17424 UV-Continuum (696-788 A) & Optical Cutouts for All 9 Preselected UV-Bright Galaxies"
  cutout_label: "All-9 UV/Optical Cutouts, Gaia DR3 Astrometry & Interloper Controls, JWST GO 8258 + SDSS Spectra, and IGM/Conditional f_esc Comparison"
  cutouts:
    - src: findings/assets/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/fig1_all9_lyc_and_opt_cutouts.webp
      label: "Fig 1: HST GO 17424 WFC3/UVIS UV-continuum and optical cutouts for all 9 targets showing 5 Gaia-registered candidates, 1 marginal (J1415+2036), and 3 core limits"
    - src: findings/assets/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/fig2_astrometry_flc_and_interloper_mc.webp
      label: "Fig 2: Gaia DR3 astrometric rescue (J0850 0.320 arcsec, J1220-0051 0.265 arcsec), native FLC exposure splits, 5,559 shifted-grid controls, and 1,224 2D injection trials"
    - src: findings/assets/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/fig3_jwst_go8258_and_sdss_spectroscopy.webp
      label: "Fig 3: Complementary JWST Cycle 4 GO 8258 NIRSpec/IFU spectroscopy (J0817+3241 6/6 dithers & J1415+2036), J1220+0842 NIRCam registration, and SDSS rest-UV spectra"
    - src: findings/assets/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/fig4_igm_fesc_and_population_comparison.webp
      label: "Fig 4: STScI full-wavelength red-leak margins (45.0x-164.5x), Inoue IGM transmission model sensitivity, and descriptive conditional f_esc comparison"
summary_rows:
  - label: certified grade
    value: "A · E2 · [POP] (Astra R20)"
    dim: "Measurement candidate catalog (8/8 gates); physical LyC attribution, source, f_esc & priority kept open"
  - label: candidate yield
    value: "5/9 primary · 3/9 strict+chrono"
    dim: "21/21 positive native FLC exps (J0817, J0850, J1220+0842 strict+chrono; J0950 RUWE=6.11; J1220-0051 split)"
  - label: controls & leak
    value: "0/5,559 grid · 45x-165x leak"
    dim: "0/3,094 F225W & 0/2,465 F275W shifted grid; 1,224 2D injections (100% AB25); full STScI UVIS2 tail"
  - label: precedent & jwst
    value: "GO 17424/8258 · GO 18391 cited"
    dim: "PI Rui Marques-Chaves; precedent PI Claudia Scarlata (no first-recognition claim); J0817 Ha wing 6/6 dithers"
---

## Executive Summary

- **For astronomers:** This release provides a 100% offline-reproducible archival UV-continuum (`696-788 A` rest) photometric, Gaia DR3 astrometric-rescue, control, and complementary JWST catalog covering all **`9`** preselected `z ~ 2.24-2.47` UV-bright galaxies in public **HST Cycle 31 GO 17424** and **JWST Cycle 4 GO 8258** (**PI: Rui Marques-Chaves** & CoIs), submitted for SkyDex `/hunt: high-z-lyman-continuum-leakers`. **Program attribution & precedent:** Credit for target preselection, program design, observations, and parent-sample discovery belongs to the `GO 17424`/`GO 8258` teams (`Marques-Chaves+2020/2021/2022/2024`, `Upadhyaya+2024`, `Dessauges-Zavadsky+2025`), and **HST Cycle 34 GO 18391** (**PI: Claudia Scarlata**, CoIs M. J. Hayes & R. Marques-Chaves; covering `J1220+0842`, `J1316+2614`, `J0817+3241`) is explicit material precedent for substantial LyC escape in this population; **no claim to first recognition of LyC leakage is made**. **Verbatim certified claim (`A · E2 · [POP]`):** *In nine preselected UV-bright galaxies from HST GO 17424, five have positive native UV aperture flux in every selected exposure and pass the published primary photometric, stored-order split, registration and model cuts. Two require large relative WCS corrections. J0950 depends on a high-RUWE tie for two-star UV registration, and J1220-0051 fails one chronological half. One further object is marginal and three have core limits. These are candidates for follow-up. Complementary JWST GO 8258 data show persistent, model-dependent broad emission around H-alpha in J0817.* Five galaxies pass all published primary photometric, stored-order split, registration, 2D scalar/Fourier cospatial, and full-wavelength STScI red-leak cuts (`45.0x-164.5x`) with `21/21` positive native FLC exposures (`J0817+3241`, `J0950+0523`, `J1220+0842`, `J0850+1549`, `J1220-0051`), one is marginal (`J1415+2036`, `DRC +2.83s`, `1` nominal UV tie), and three are core upper limits (`J0006+2452`, `J0046+2510`, `J1249+1550`; inverse-variance stack `-2.02 +/- 15.75 nJy`). **Key caveats & strict subset:** `J0850+1549` (`0.320"`) and `J1220-0051` (`0.265"`) require large relative Gaia WCS corrections; `J0950+0523` depends on a `RUWE = 6.113` star for 2-star UV registration (`strict ties 6/1`); and `J1220-0051` fails alternating chronological Half A (`+2.31/+4.27s`, weakest single frame `+0.553s`). Requiring BOTH strict Gaia tie quality (`RUWE <= 1.4`, valid PM, `>= 2` UV ties) AND chronological persistence leaves **`3/9`** top follow-up priorities (`J0817+3241`, `J0850+1549`, `J1220+0842`). Shifted `45-px` grid controls yield **`0/3,094`** (`F225W`) and **`0/2,465`** (`F275W`) false promotions; `1,224` unified-fitter 2D injections recover `100%` of eligible `AB 25.0` targets (`0/72` false promotions at `+0.25"` east, all failing `DRC < 4.5s` prior to H2 fitting, while equal-flux `+/-75 mas` blends pass `24/24` and `46/48`). Complementary JWST `GO 8258` G235M IFU spectroscopy of `J0817+3241` shows a broad H-alpha red complex persisting across all **`6/6` individual dithers** (`>= +6.61` even after masking the fixed `(29..30, 20..21)` voxel block at channels `508-509`, sky-annulus impact `< 16.23 nJy`, max `16.221 nJy`), yet remains aperture- and model-dependent (no unique AGN, outflow, or stellar origin claimed). Audited through Round 20 and certified by **`GPT-6.3 Astra (max)` R20 (`A · E2 · [POP]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Distant galaxies at cosmic noon (`z ~ 2.3-2.5`) rarely let extreme-ultraviolet ionizing light escape into intergalactic space, making them critical laboratories for understanding how early galaxies reionized the universe. Reanalyzing all nine UV-bright galaxies observed in public Hubble (`GO 17424`) and James Webb (`GO 8258`) programs with star-by-star Gaia DR3 alignment, we measure five galaxies with repeating ultraviolet detections across every single Hubble exposure (two of which only appear after correcting quarter-arcsecond telescope pointing offsets), one borderline case, and three clean non-detections. Three of the five (`J0817+3241`, `J0850+1549`, and `J1220+0842`) also survive our strictest Gaia star-quality and time-ordered split tests, while Hubble's red-leak checks and `5,559` blank-sky grid tests rule out simple noise artifacts. Because nearby faint foreground galaxies can still mimic ultraviolet emission without spatially resolved spectroscopy, these objects are prioritized as verified follow-up candidates rather than confirmed leakers, with full credit to the original Hubble and Webb observing teams.

## Master 9-Galaxy HST GO 17424 Certified Catalog (`GPT-6.3 Astra max` R20)

| Target | Class (`Caveats`) | `z_cat` | Band (`lam_rest`) | UV `0.20"` (nJy) | DRC (Naive -> **Gaia**) | FLC All (`Chrono A/B`) | Gaia Ties (`Strict`) | `dr_resid` (mas) | STScI Leak Margin |
|---|---|---:|---|---:|---:|---|---:|---:|---:|
| **`J0817+3241`** | **PRIMARY** (`Strict+Chrono`, JWST) | `2.3332` | `F225W` (`705.2 A`) | `+315.90 +/- 26.54` | `+12.06` -> **`+11.90`** | `+13.07` (`9.80/8.80`) | `11/7` (`11/7`) | `3.9 +/- 7.7` | `79.6x` |
| **`J0950+0523`** | **PRIMARY** (`RUWE 6.113 2-star`) | `2.4548` | `F275W` (`780.9 A`) | `+221.07 +/- 28.54` | `+7.29` -> **`+7.75`** | `+10.21` (`7.95/6.41`) | `8/2` (`6/1`) | `11.4 +/- 29.0` | `164.5x` |
| **`J1220+0842`** | **PRIMARY** (`Strict+Chrono`) | `2.4698` | `F275W` (`777.5 A`) | `+230.89 +/- 33.32` | `+6.50` -> **`+6.93`** | `+8.60` (`7.28/4.63`) | `4/2` (`4/2`) | `42.9 +/- 18.5` | `101.8x` |
| **`J0850+1549`** | **PRIMARY** (`Strict+Chrono`, `0.320"` WCS) | `2.4235` | `F275W` (`788.0 A`) | `+185.89 +/- 35.22` | `+2.03` -> **`+5.28`** | `+6.68` (`5.00/4.45`) | `9/3` (`7/3`) | `52.4 +/- 29.3` | `45.0x` |
| **`J1220-0051`** | **PRIMARY** (`Chrono fail`, `0.265"` WCS) | `2.4269` | `F275W` (`787.2 A`) | `+148.04 +/- 28.92` | `-0.70` -> **`+5.12`** | `+4.48` (`2.31/4.27`) | `5/2` (`5/2`) | `6.6 +/- 16.4` | `54.1x` |
| `J1415+2036` | MARGINAL (`1` UV tie) | `2.2450` | `F225W` (`724.1 A`) | `+108.35 +/- 38.29` | `+2.19` -> `+2.83` | `+3.61` (`3.63/1.17`) | `5/1` (`4/0`) | `69.3 +/- 35.3` | `4.6x` |
| `J0006+2452` | UPPER LIMIT (HOPR `1z`) | `2.3796` | `F225W` (`695.6 A`) | `+6.09 +/- 29.37` | `+0.54` -> `+0.21` | `+0.62` (`0.91/-0.14`) | `4/1` (`4/1`) | `-` | `1.1x` |
| `J0046+2510` | UPPER LIMIT (`ZWARNING=4`) | `2.3675` | `F225W` (`698.1 A`) | `-6.91 +/- 29.31` | `-0.06` -> `-0.24` | `+0.90` (`2.10/-0.98`) | `4/0` (`2/0`) | `-` | `0.0x` |
| `J1249+1550` | UPPER LIMIT | `2.2928` | `F225W` (`713.8 A`) | `-4.19 +/- 24.20` | `-0.28` -> `-0.17` | `-1.55` (`-1.44/-0.71`) | `6/3` (`6/3`) | `-` | `0.0x` |

## Prior Work, Provenance & Offline Reproducibility

- **Program & Literature Attribution:** Public observations from **HST Cycle 31 GO 17424** and **JWST Cycle 4 GO 8258** (**PI: Rui Marques-Chaves** & CoIs); parent-sample publications Marques-Chaves et al. (2020, 2021, 2022, 2024), Alvarez-Marquez et al. (2021), Upadhyaya et al. (2024), and Dessauges-Zavadsky et al. (2025, *A&A* 693, A17); material precedent **HST Cycle 34 GO 18391** (**PI: Claudia Scarlata**, CoIs M. J. Hayes, R. Marques-Chaves).
- **Live Gate V0 Clearance (`2026-12-28 16:55 UTC`):** Zero overlap across all `9/9` existing SkyDex `/hunt: high-z-lyman-continuum-leakers` entries (`114,395` bytes of full Markdown), `3,177` `llms.txt` lines, open/recent SkyDex PRs, arXiv `astro-ph.*`, Crossref, and Zenodo. Priority remains open pending independent confirmation or publication.
- **Permanent Zenodo Archive (`v1.0.0`, `25`-payload sealed `bundle_p2_v20/` + all `18` verbatim Astra audit reports `R1-R16`, `R18`, `R20`):** [10.5281/zenodo.25724526](https://doi.org/10.5281/zenodo.25724526)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `ea4884b86d578d34f241becf034de82286e5ecf2cb783bccb7050fbb04024dce`):** [https://github.com/Belzedar94/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/releases/tag/v1.0.0](https://github.com/Belzedar94/hst-go17424-jwst-go8258-uv-lyc-candidate-catalog/releases/tag/v1.0.0)
