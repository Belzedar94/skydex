---
id: jwst-go5069-zf-uds-7329-3d-stellar-rotation
name: "JWST GO 5069: Spatially Resolved 3D Stellar Rotation & Kinematic Reference for ZF-UDS-7329 (z = 3.196)"
short_description: "JWST GO 5069 NIRSpec IFU resolves 3D stellar rotation (Delta V = 510 km/s) in relic galaxy ZF-UDS-7329 (z=3.196)"
subtitle: "S . E2 . [PHYS] | Delta V = 510 +/- 64 km/s (5.2s masked sky) | Supersedes 250 km/s slit ref | Certified"
claim: "The JWST Cycle 3 GO 5069 G235H NIRSpec IFU cube (PI Francesco D'Eugenio, 29.2 hr) shows coherent stellar rotation along the projected major axis of ZF-UDS-7329 (z = 3.196, PRIMER-EXCELS-55410): Delta V (NW minus SE) = 510 +/- 64 km/s formal, +/- 111 km/s in sky-injection tests, and +/- 98.9 km/s (5.2 sigma) after masking a bright z ~ 0.78 foreground galaxy (S-CANDELS J021701.30-051400.2) 2.26 arcsec NW, the first spatially resolved stellar rotation reported for this one galaxy, to our knowledge. Aligned within 6.8 deg of the photometric major axis (PA_kin = 130.4 +/- 7.2 deg vs PA_img = 137.1 deg), with observed (PSF-smeared) spin lambda_R,obs = 0.328 +/- 0.027 (1 Re circle), 0.421 +/- 0.033 (1 Re q=0.6 ellipse), and 0.450 +/- 0.021 (15 spaxels, ~1.5 Re) and integrated sigma_e = 432.4 +/- 29.1 km/s formal (+/- 51.3 km/s foreground-masked blank-sky mock), these resolved 3D kinematics supersede the single-slit 250 +/- 20 km/s EXCELS measurement as the kinematic reference for ZF-UDS-7329. A symmetric 3D disk model leaves dispersion misfit (rchi2 = 3.48, chi2_S = 71.2; reached in 2/60 = 3.3% of foreground-masked blank-sky map trials, while masking Mg b collapses the 3-region SE-NW asymmetry to +12.0 +/- 61.6 km/s), yields stable log10(M_dyn/M_sun) = 11.34-11.45 (+/- 0.10 dex sys; M_dyn/M_* = 1.20-2.06, leaving DM/IMF open), and places ZF-UDS-7329 alongside the six previously published z > 3 3D-IFU massive quiescent galaxies we found as of 2027-01-01 (GS-10578, Jekyll, GS-9209, XMM-VID1-2075, XMM-VID3-1120, XMM-VID3-2457). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R4 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (24/24 tamper PASS, 11/11 bit-exact cold replay; mandatory foreground-masked ERRATUM_2027-01-02.md and erratum figures published beside unmodified bundle_p2_v4)."
claim_type: detection
status: confirmed
known_host: true
kind: high-z-galaxy-kinematics
uat:
  - "High-redshift galaxies"
  - "Quenched galaxies"
  - "Galaxy kinematics"
  - "Galaxy rotation"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go5069-zf-uds-7329-3d-stellar-rotation"
coords:
  ra_deg: 34.255892
  dec_deg: -5.233867
identifiers:
  - "ZF-UDS-7329"
  - "PRIMER-EXCELS-55410"
  - "UDS-7329"
  - "JWST GO 5069"
images:
  figure: findings/assets/jwst-go5069-zf-uds-7329-3d-stellar-rotation/fig1_zfuds7329_3d_rotation_and_disk_model.webp
  crosshair: false
  scale_label: "JWST GO 5069 NIRSpec IFU (29.2 hr): Spatially Resolved 3D Stellar Rotation in ZF-UDS-7329 (z = 3.196)"
  cutout_label: "3D Rotation & Disk Model, Integrated XSL Fit & EXCELS Pseudo-Slit, Nuclear LIER/Na D/Lick, and N=7 z > 3 3D-IFU Comparison"
  cutouts:
    - src: findings/assets/jwst-go5069-zf-uds-7329-3d-stellar-rotation/fig1_zfuds7329_3d_rotation_and_disk_model.webp
      label: "Fig 1 (foreground-masked sky erratum): 2D stellar velocity & dispersion maps, PA alignment, and 3D symmetric disk model"
    - src: findings/assets/jwst-go5069-zf-uds-7329-3d-stellar-rotation/fig2_zfuds7329_xsl_fit_excels_and_mdyn.webp
      label: "Fig 2 (foreground-masked sky erratum): R=2,700 XSL absorption fit, EXCELS pseudo-slit cuts, and dynamical vs stellar mass"
    - src: findings/assets/jwst-go5069-zf-uds-7329-3d-stellar-rotation/fig3_zfuds7329_nuclear_lier_nad_and_mgfe.webp
      label: "Fig 3 (foreground-masked sky erratum): Nuclear [N II]+H-alpha LIER/retired test, Na D absorption, and Lick Mg b / <Fe>"
    - src: findings/assets/jwst-go5069-zf-uds-7329-3d-stellar-rotation/fig4_zfuds7329_asymmetry_psf_and_zgt3_census.webp
      label: "Fig 4 (foreground-masked sky erratum): Dispersion asymmetry diagnostics, PSF sensitivity, and N=7 z > 3 3D-IFU comparison"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R4 OPUS_CERTIFIED_P2_EUREKA + foreground-masked ERRATUM_2027-01-02.md"
  - label: 3d stellar rotation
    value: "Delta V = 510 +/- 64 km/s (5.2s masked sky)"
    dim: "PA_kin 130.4 +/- 7.2 deg (6.8 deg from PA_img); lambda_R,obs = 0.33 (1 Re circ) / 0.42 (ell) / 0.45 (15 spax)"
  - label: kinematic reference update
    value: "sigma_e = 432 +/- 29 (formal) / +/- 51 (sky)"
    dim: "Supersedes 250 +/- 20 km/s EXCELS slit; log M_dyn = 11.34-11.45 (+/-0.10 sys), M_dyn/M_* = 1.20-2.06"
  - label: z > 3 3d-ifu comparison
    value: "N = 7 published galaxies (as of 2027-01-01)"
    dim: "Joins GS-10578, GS-9209, XMM-VID3-2457 (Jekyll dispersion-dominated, 261+/-15); 24/24 PASS"
---

## Executive Summary

- **For astronomers:** Analyzing the newly public `29.2 hr` **JWST Cycle 3 GO 5069** NIRSpec `F170LP/G235H` (`R = 2,700`) IFU cube (PI **Dr. Francesco D'Eugenio**, MAST public release `2026-12-31`, `CAL_VER = 3.0.0`) together with frozen Cycle 2 GO 3543 EXCELS `G235M` data (`PI Dr. Adam Carnall`), we deliver a zero-network, offline-reproducible kinematic audit (`bundle_p2_v4/` unmodified + mandatory foreground-masked `ERRATUM_2027-01-02.md` + `erratum_figures/`):
  1. **Certified 3D Stellar Rotation & Kinematic Reference Update (`S . E2 . [PHYS]`):** The GO 5069 `G235H` cube reveals coherent bipolar stellar rotation along the projected major axis of **`ZF-UDS-7329` (`z = 3.196`)**: **`Delta V (NW minus SE) = 509.7 +/- 64.1 km/s`** (`8.0 sigma` formal; `+/- 111.4 km/s` in unmasked sky-injection tests; **`+/- 98.9 km/s`, `5.2 sigma`** after masking the `2.26 arcsec` NW `z ~ 0.78` foreground galaxy `S-CANDELS J021701.30-051400.2` within `r <= 0.8 arcsec`; minor-axis weak control `+64.4 +/- 227.4 km/s`), the **first spatially resolved stellar rotation reported for this one galaxy, to our knowledge**. Kinematic `PA_kin = 130.4 +/- 7.2 deg` aligns within `6.8 deg` of `PA_img = 137.1 deg`, with observed (PSF-smeared) spin `lambda_R,obs = 0.328 +/- 0.027` (`1 R_e` circle, `n = 9`), `0.421 +/- 0.033` (`1 R_e` `q = 0.6` ellipse, `n = 5`), and `0.450 +/- 0.021` (15 spaxels, `~1.5 R_e`, noise floor `0.085`). Together with integrated `sigma_e = 432.4 +/- 29.1 km/s` formal / `+/- 51.3 km/s` foreground-masked blank-sky mock (`E-MILES = 433.8 km/s`), **these resolved 3D kinematics supersede the single-slit `250 +/- 20 km/s` EXCELS measurement as the kinematic reference for `ZF-UDS-7329`**.
  2. **Dispersion Asymmetry, EXCELS Pseudo-Slits & Dynamical Mass:** A symmetric 3D PSF-convolved disk model fits velocities well (`chi2_V = 18.3/15`) but leaves dispersion misfit (`rchi2 = 3.48`, `chi2_S = 71.2`, `r_t = 0.151 kpc` lower bound held fixed in Hessian errors; `V_rot(r_e)/sigma_0 = 1.43-2.82` across `PSF = 0.106-0.200 arcsec`). Masking the `z ~ 0.78` foreground galaxy (`r <= 0.8 arcsec`), 60 uniform-depth blank-sky map trials reach `chi2_S >= 71.2` in **`2/60` (`3.3%`, median `17.7`)** and `|SE - NW| >= 112.3 km/s` in **`0/60` (`0.0%`, `hw68 = +/- 40.4 km/s`)**, showing noise alone is possible but not favoured; masking `Mg b` collapses the 3-region asymmetry from `+92.8 +/- 60.1` (`+/- 93.8 km/s` masked sky) to `+12.0 +/- 61.6 km/s`, and the `SE - NW` continuum colour difference `-0.005 +/- 0.115` bounds `Delta E(B-V) <= 0.072 mag` (1s Calzetti). Centred EXCELS pseudo-slit extraction (`398.4 +/- 22.7` formal / `+/- 43.1 km/s` masked sky) sits at `3.20s`/`2.14s` vs our EXCELS refit (`294.8 +/- 23.1`) and `4.91s`/`3.15s` vs Carnall+24 (`250 +/- 20`); shifting `+0.08 arcsec` sideways gives `348.4 +/- 23.6` formal / `+/- 39.3` masked sky (`1.62s`/`1.18s` vs refit, `3.18s`/`2.23s` vs Carnall+24). Non-independent `log10(M_dyn/M_sun) = 11.340 +/- 0.045` (3D disk) and `11.453 +/- 0.066` (virial, `+/- 0.10 dex` sys) give `M_dyn/M_* = 1.20-2.06` across Glazebrook+24 Chabrier (`11.26`) and Carnall+24 Kroupa (`11.14`), leaving dark matter, remnants, and IMF open (mild lensing by the `2.26 arcsec` NW `z ~ 0.78` foreground galaxy could shift stellar masses by `~0.03-0.08 dex` for an illustrative `100-150 km/s` dispersion while leaving velocities and dispersions unchanged).
  3. **Nuclear Gas, `Na D` & `N = 7` `z > 3` 3D-IFU Comparison:** Nuclear `[N II] + H-alpha` (`EW_rest(Ha) = 1.28 +/- 0.31 A < 3 A`) is LIER-like and consistent with a retired galaxy (AGN possible, not required); core `Na D` (`4.38 +/- 0.55 A`, masked sky `+/- 0.98 A`) shows no significant gas motion (`dChi2 = 1.8` vs `v = 0`); `Mg b / <Fe> = 3.08 +/- 1.77`. Placed alongside the six previously published `z > 3` 3D-IFU massive quiescent galaxies we found as of `2027-01-01` (`GS-10578`, `Jekyll / ZF-COSMOS-20115`, `GS-9209`, `XMM-VID1-2075`, `XMM-VID3-1120`, `XMM-VID3-2457`), `ZF-UDS-7329` joins the rotation-supported systems `GS-10578`, `GS-9209`, and `XMM-VID3-2457`. `Jekyll` also rotates, but its authors describe its kinematics as dominated by dispersion (`sigma_e = 261 +/- 15 km/s`). `ZF-UDS-7329` contrasts further with slow rotator `XMM-VID1-2075` and intermediate system `XMM-VID3-1120`.
- **Plain-language summary:** `ZF-UDS-7329` is a giant dead galaxy seen `2 billion years` after the Big Bang that formed most of its stars at Cosmic Dawn and then shut down. Using `29.2 hours` of brand-new 3D infrared spectroscopy from NASA's James Webb Space Telescope (GO 5069, PI Francesco D'Eugenio), we map the motion of its stars across the galaxy for the first time and find a coherent spin: one side approaches while the other recedes by `510 km/s` along the galaxy's long axis, with an integrated velocity dispersion of `432 km/s` - updating the earlier `250 km/s` single-slit measurement as the kinematic benchmark for this relic galaxy.

## Summary of Certified Measurements (`bundle_p2_v4` + Foreground-Masked `ERRATUM_2027-01-02.md`)

| Diagnostic | Certified Measurement | Foreground-Masked Blank Sky / Notes |
|---|---|---|
| Bipolar stellar rotation `Delta V` (NW minus SE) | **`509.7 +/- 64.1 km/s` (`8.0s` formal)** | **`+/- 98.9 km/s` (`5.2s`)** masked blank sky (`+/- 111.4 km/s` sky-injection test) |
| Kinematic alignment & observed spin `lambda_R,obs` | **`PA_kin = 130.4 +/- 7.2 deg` (`6.8 deg` from `PA_img`)** | `0.328 +/- 0.027` (`1 R_e` circ), `0.421 +/- 0.033` (`1 R_e` ell), `0.450 +/- 0.021` (15 spax) |
| Integrated `sigma_e` (`r <= 0.25 arcsec`) | **`432.4 +/- 29.1 km/s` (formal)** | **`+/- 51.3 km/s`** masked blank-sky mock (`E-MILES 433.8 km/s`) |
| 15-spaxel dispersion asymmetry & colour | `rchi2 = 3.48`, `chi2_S = 71.2`, `Mg b` masked `+12 +/- 62 km/s` | Masked sky (`N=60`): `chi2_S >= 71.2` in **`2/60` (`3.3%`)**, `|SE-NW| >= 112` in **`0/60` (`0%`)**; colour `-0.005 +/- 0.115` |
| Dynamical mass & `M_dyn/M_*` | `log M_dyn = 11.34 +/- 0.05` (3D) / `11.45 +/- 0.07` (virial) | `+/- 0.10 dex` sys; `M_dyn/M_* = 1.20-2.06` (DM/remnants/IMF open) |

## Prior Work, Mandatory Erratum & Offline Reproducibility

- **Program & Literature Credits:** JWST Cycle 3 GO 5069 (**PI Dr. Francesco D'Eugenio**); Cycle 2 GO 3543 EXCELS (**PI Dr. Adam Carnall**); Glazebrook et al. (2024, *Nature* 628, 277); Carnall et al. (2024, *MNRAS* 534, 325); Turner et al. (2024); Hartmann et al. (2025); Stevenson et al. (2025); Taylor et al. (2026); Leung et al. (2026); D'Eugenio et al. (2024, `GS-10578`); Perez-Gonzalez et al. (2025, `Jekyll / ZF-COSMOS-20115`); Pascalau, D'Eugenio et al. (2026, `GS-9209`); Forrest et al. (2025/2026, `XMM-VID1-2075`, `XMM-VID3-1120`, `XMM-VID3-2457`).
- **Mandatory Erratum (`ERRATUM_2027-01-02.md`, `VERDICT_masked_erratum.json` & `erratum_figures/`):** Published beside unmodified `bundle_p2_v4/` in both Zenodo and GitHub `v1.0.0`, recording the `0.8 arcsec` mask around foreground galaxy `S-CANDELS J021701.30-051400.2` (`z ~ 0.78`, `2.26 arcsec` NW) and our complete recomputed masked blank-sky table.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v4/` + `ERRATUM_2027-01-02.md` + `erratum_figures/` + verbatim R1-R4 audits):** [10.5281/zenodo.25885783](https://doi.org/10.5281/zenodo.25885783)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `42649bed4da54dca8ff63252adbe08dd3445c9898ab21c67d3f69c9ef1d12198`):** [https://github.com/Belzedar94/jwst-go5069-zf-uds-7329-3d-stellar-rotation/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go5069-zf-uds-7329-3d-stellar-rotation/releases/tag/v1.0.0)
