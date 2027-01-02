---
id: jwst-go5553-psj2107-1611-multiscale-spectroscopy
name: "JWST GO 5553 + GO 2046 Multi-Scale Spectroscopy of Changing-Multiplicity Lensed Quasar PS J2107-1611 (z = 2.6771)"
short_description: "JWST GO 5553+2046 spectroscopy of lensed quasar PS J2107-1611: 12x Mg II-to-Ha drop, 2-3x MIRI rise, coronal outflow."
subtitle: "S . E2 . [PHYS] | 12x Mg II->Ha broad-line drop | 2.2-3.0x res-matched MIRI rise | 97.1 eV [Ne V] outflow"
claim: "Analyzing public JWST Cycle 3 GO 5553 NIRSpec IFU (G140M + G235M + 8 L2b dithers; PI Cameron Lemon) and Cycle 1 GO 2046 MIRI (PI Anna Nierenberg) data of the changing-multiplicity lensed quasar PS J2107-1611 (discovered by Dux+2023; changing-multiplicity caustic concept in HST GO 17601 PI Dux & JWST GO 5553; published MIRI NW/NE fluxes in Keeley+2025; published GTC/OSIRIS deflector redshift z_lens = 0.630 +/- 0.001 in Lind-Thomsen+2025 arXiv:2512.10811), we certify four measurements: (1) at +2,000 to +3,000 km/s, South Fold / Img_NW steepens 12 +/- 1.3x from broad Mg II (0.47 +/- 0.09 dither error) to H-beta (0.060-0.063) to H-alpha (0.041-0.042; clean +2,700..+4,700 km/s wing excluding He I 6680 = 0.0395 +/- 0.0058, 25x union / 83x Fold_W), with differential reddening + grey demagnification, blue nuclear scattering, and a stratified BLR all remaining viable causes; (2) after PSF resolution matching, Fold / counter-image rises from 12.8 to 25.5 um by 2.2x against NW and 3.0x against NE (flat 5.6-12.8 um against NE); (3) the -1,850 km/s arc outflow appears at x = 15, 18, and 22 across five lines including 97.1 eV coronal [Ne V] 3426 (4 independent line tests; outer-pair dither ratio 1.04 +/- 0.08; x = 18 brightest in H-alpha and [Ne III]); and (4) dual-grating NIRSpec IFU spectroscopy with frozen NASA IRTF templates refines the deflector redshift to z_lens = 0.6308 +/- 0.0002 (5x precision gain over Lind-Thomsen+2025; G140M sigma_* = 348 +/- 41 stat +/- 33 sys km/s, G235M 247-301 km/s). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with mandatory ERRATUM_2027-01-02.md beside unmodified bundle_p2_v2 (25/25 tamper PASS, 8/8 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: strong-gravitational-lens
uat:
  - "Strong gravitational lensing"
  - "Quasars"
  - "Active galactic nuclei"
  - "Infrared spectroscopy"
  - "Galactic winds"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go5553-psj2107-1611-multiscale-spectroscopy"
coords:
  ra_deg: 316.968208
  dec_deg: -16.192539
identifiers:
  - "PS J2107-1611"
  - "DR3Gaia2107-1611"
  - "JWST GO 5553"
  - "JWST GO 2046"
images:
  figure: findings/assets/jwst-go5553-psj2107-1611-multiscale-spectroscopy/fig2_go5553_u_shaped_multiplicity_and_blr_dissection.webp
  crosshair: false
  scale_label: "Uniform r = 0.45 arcsec Multi-Scale Flux Ratios (1.08 to 25.5 um), Broad-Line Sequence & Rival Models for PS J2107-1611"
  cutout_label: "IFU Maps & 5-Line Coronal Outflow, Multi-Scale Ratio Curve & Broad Mg II-to-Ha Sequence, and Deflector Redshift & Resolution-Matched MIRI"
  cutouts:
    - src: findings/assets/jwst-go5553-psj2107-1611-multiscale-spectroscopy/fig1_go5553_psj2107_changing_multiplicity_and_pv_caustic.webp
      label: "Fig 1: NIRSpec IFU maps, SIE+shear critical curve, 2D [O III] PV diagram, and -1,850 km/s profile across x=15, 18, 22 in 5 lines incl. 97.1 eV [Ne V] (Erratum E6-E7: x=18 is brightest in Ha & [Ne III]; flux at x=18 in all 4 dithers)"
    - src: findings/assets/jwst-go5553-psj2107-1611-multiscale-spectroscopy/fig2_go5553_u_shaped_multiplicity_and_blr_dissection.webp
      label: "Fig 2: Uniform r=0.45 arcsec ratio curve (1.4 decades), 12 +/- 1.3x Mg II-to-Ha broad-line steepening (Erratum E5: Mg II = 0.47 +/- 0.09 dither error; broad Mg II FWHM 6,500-7,500 km/s), and broad-line-only dust/scattering rivals"
    - src: findings/assets/jwst-go5553-psj2107-1611-multiscale-spectroscopy/fig3_go5553_lens_redshift_astrometry_and_bpt_forensics.webp
      label: "Fig 3: Dual-grating deflector z_lens = 0.6308 +/- 0.0002 refining Lind-Thomsen+2025 (0.630 +/- 0.001) & GraL X (Erratum E8/E10: G235M sigma_* = 247-301 km/s; M2 III legend holds 4-template median), astrometry, [O I]/Ha, and res-matched MIRI"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + mandatory ERRATUM_2027-01-02.md (E1-E10)"
  - label: broad-line & miri curve
    value: "Mg II 0.47 -> Hb 0.06 -> Ha 0.04 | MIRI 2.2-3.0x"
    dim: "12 +/- 1.3x broad-line steepening; res-matched F2550W/F1280W rise; HST F160W agrees within 5%"
  - label: coronal -1,850 km/s outflow
    value: "x=15, 18, 22 in 5 lines incl. [Ne V] 3426"
    dim: "4 independent line tests; outer-pair dither ratio 1.04 +/- 0.08 (x=15 off-FOV in dither 2)"
  - label: deflector z_lens & custody
    value: "z = 0.6308 +/- 0.0002 | 25/25 PASS"
    dim: "5x refinement of Lind-Thomsen+2025 (0.630 +/- 0.001); G140M 348 / G235M 247-301 km/s; 8/8 bit-exact"
---

## Executive Summary & Upfront Credits

- **Prior-Art Credits (Before Our Results):** `PS J2107-1611` (`DR3Gaia2107-1611`, `theta_E = 2.12"`)
  was discovered by **Dux et al. (2023, `arXiv:2310.04494`)**, who also reported radio flux ratios
  agreeing with their smooth lens model and suggested microlensing for deformed broad lines. The
  changing-multiplicity and caustic-crossing concept was proposed in **HST GO 17601** (PI Frederic
  Dux, June 2024; public `F475X`, `F814W`, `F160W` images) and **JWST Cycle 3 GO 5553** (PI Cameron
  Lemon & team, August 2024; NIRSpec IFU `G140M` + `G235M`, public 2026-10-16). **JWST Cycle 1 GO
  2046** (PI Anna Nierenberg) & **Keeley et al. (2025, `arXiv:2511.07765`)** published the MIRI
  fluxes of `Img_NW` and `Img_NE` (`NW/NE = 0.67-1.33`). **Lind-Thomsen et al. (`arXiv:2512.10811`)**
  published GTC/OSIRIS three-image rest-UV spectroscopy, lens modelling, broad-line variability, and
  the spectroscopic deflector redshift **`z_lens = 0.630 +/- 0.001`** (`zL = 0.63` also printed in
  Gaia GraL X, `arXiv:2603.12810`). **Gupta et al. (`arXiv:2606.25028`)** names the system as doubly
  imaged and excludes it from its compilation.
- **Plain-language summary:** Distant quasar `PS J2107-1611` (`z = 2.6771`) is famous for looking
  like four images in optical light but only two in mid-infrared images. Using NASA JWST's public
  3D near-infrared cubes (GO 5553) alongside mid-infrared images (GO 2046), we measure three strong
  constraints that any model of this lens must explain: (1) broad-line light in the faint southern
  arc drops `12x` steeply from ultraviolet `Mg II` (`0.47`) to red `H-alpha` (`0.04`), leaving
  reddening, blue scattering, and a stratified broad-line region all viable; (2) mid-infrared light
  re-brightens `2.2x-3.0x` from `12.8` to `25.5 um` after matching image sharpness; and (3) a fast
  `-1,850 km/s` outflow containing high-energy `97.1 eV` neon (`[Ne V]`) lights up three peaks along
  the arc, while dual-grating spectra sharpen the published lens galaxy redshift to `0.6308 +/- 0.0002`.

## Certified Measurements (`bundle_p2_v2` + Mandatory `ERRATUM_2027-01-02.md`)

| Observable | Certified Measurement (JWST GO 5553 + GO 2046) | Honest Scope & Mandatory Erratum Notes (`E1-E10`) |
|---|---|---|
| Matched broad-line gradient (`+2,000..+3,000 km/s`) | **`Mg II = 0.47 +/- 0.09` -> `H-beta = 0.060-0.063` -> `H-alpha = 0.041-0.042`** (`12 +/- 1.3x` steepening) | Clean `+2,700..+4,700 km/s` `H-alpha` (no `He I 6680`): `0.0395 +/- 0.0058` (`25x` union / `83x` Fold_W). Broad-line-only SMC dust (`chi^2 = 0.58`), `lambda^-4` scattering (`0.59`), and stratified BLR all viable; `Img_NE` outside NIRSpec FOV (E5). |
| Resolution-matched MIRI (`12.8 -> 25.5 um`) | **`2.2x` (`2.18-2.21x`) vs `Img_NW`**, **`3.0x` (`2.95-2.99x`) vs `Img_NE`** (`~3%` wing spillover) | Flat `F560W-F1280W` vs `Img_NE` (no `F1280W` minimum vs `NE`); polar dust / `6.2-7.7 um` PAH is a hypothesis. Independent HST GO 17601 `F160W` (`0.61-0.63`) agrees with NIRSpec `1.55 um` (`0.601`) within `5%`. |
| `-1,850 km/s` multi-line arc outflow | Present at **`x = 15, 18, 22`** in `[O III] 5008/4960`, `H-alpha`, **`97.1 eV [Ne V] 3426`**, `[Ne III] 3869` (`[O II]` absent) | `4` independent line tests (`[O III]` ratio fixed); outer-pair dither ratio **`1.04 +/- 0.08`** (`x = 15` off-FOV in dither 2); `x = 18` brightest in `H-alpha` (`1.21x`) and `[Ne III]` (`1.96x`); flux at `x = 18` in all 4 dithers (E6-E7). |
| Deflector redshift & stellar dispersion | **`z_lens = 0.6308 +/- 0.0002`** (`G140M` CaT + `G235M` H-band, 4 frozen NASA IRTF giants) | `5x` refinement of Lind-Thomsen+2025 (`0.630 +/- 0.001`; E1). `G140M sigma_* = 348 +/- 41 stat +/- 33 sys km/s`, `G235M sigma_* = 247-301 km/s` (E8). Smooth SIE+shear `Fold/NW ~ 15.7`; uncertified parsec caustic distances withdrawn (E4). |

- **Mandatory Erratum (`ERRATUM_2027-01-02.md`):** Published alongside untouched `bundle_p2_v2/` and
  verbatim `OPUS56_AUDIT_R1.md` & `OPUS56_AUDIT_R2.md`, recording all ten items `E1-E10` from Opus
  5.6 R2 Section 4 (Lind-Thomsen+2025, HST GO 17601, Gupta+2026 exclusion, withdrawn caustic
  distances, `Mg II` `+/- 0.09` dither error, `x = 18` brightness & dither-2 peak, `G235M`
  dispersion, Keeley+2025 MIRI & Dux+2023 radio/microlensing, Fig. 3A label & `Mg II` FWHM range).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + R1-R2 Audits):** [10.5281/zenodo.25889354](https://doi.org/10.5281/zenodo.25889354)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/jwst-go5553-psj2107-1611-multiscale-spectroscopy/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go5553-psj2107-1611-multiscale-spectroscopy/releases/tag/v1.0.0)
