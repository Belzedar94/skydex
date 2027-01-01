---
id: pa30-sn1181-jwst-miri-velocity-resolved-ionization
name: "SN 1181 (Pa 30): JWST PID 9111 Velocity-Resolved Mid-IR Fine-Structure Kinematics, Outward Ionization Contrast & Cross-Mode Imaging"
short_description: "JWST PID 9111 MIRI velocity-resolved 6-line kinematics, outward ionization rise & imaging of SN 1181 / Pa 30 (S.E2)"
subtitle: "S . E2 . [PHYS] (6-line half-split 817 -> 263 km/s; outward [Ne III]/[Ne II] & [S IV]/[S III] rise; F1280W r=+0.936) | 8-Round Certified"
claim: "Two publicly released JWST Cycle 4 PID 9111 (PI: Ilaria Caiazzo; co-PI: Tim Cunningham) MIRI MRS 3D IFU pointings through historical supernova remnant Pa 30 (SN 1181, IRAS 00500+6713) at r = 15.0 arcsec (Pa30-5) and r = 79.5 arcsec (Pa30-2) exhibit velocity-resolved approaching and receding mid-infrared fine-structure line systems across six transitions ([Ar II] 6.985, [Ar III] 8.991, [S IV] 10.511, [Ne II] 12.814, [Ne III] 15.555, [S III] 18.713 um), especially clear in [Ne II] and [Ne III]. Under frozen common-CH1 apertures and velocity windows, the six-line mean velocity half-separation narrows from 817.4 +/- 8.7 km/s at Pa30-5 to 263.4 +/- 4.6 km/s at Pa30-2, with two-horn templates reducing residual sum of squares by 86.43% to 97.19% in Pa30-5 (vs <= 7.2% in controls) and 36.75% to 77.01% in Pa30-2 (vs <= 19.2% in controls). On the unified 0.724 arcsec nominal common grid (N = 686 and 682 positions), [Ne III]/[Ne II] rises outward from 0.706 (Blue) / 0.747 (Red) at Pa30-5 to 1.093 / 1.459 at Pa30-2, and [S IV]/[S III] rises from 0.717 / 0.512 to 1.395 / 1.077, surviving 0.95/1.00 arcsec smoothing, +/-0.10 arcsec registration shifts, 6-cell erosion, and per-spaxel linear baselines. Cross-mode, different-epoch o004 MIRI F1280W parallel imaging (2025-10-21, 63.78 days prior) independently traces the complete-two-horn projected [Ne II] ridge at Pa30-2 (raw 0.20 arcsec grid r = +0.8927, smoothed r = +0.9358, shift rank 1/1,295), accompanied by positive F2550W contrast (+2.264 +/- 0.454 MJy/sr). Explicitly scoped to these two non-contiguous IFU fields without claiming first detection, contiguous nebula coverage, complete abundances, or explosion mechanism (causal mechanisms remain at most E1). Audited across 8 rounds by GPT-6.3 Astra R1-R4 and Claude Opus 5.6 (xhigh) R5-R8 -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (82/82 probes, dual 26/26 byte-identical cold replays)."
claim_type: detection
status: confirmed
known_host: true
kind: supernova-remnant-midir-spectroscopy
uat:
  - "Supernova remnants"
  - "Type Ia supernovae"
  - "Infrared spectroscopy"
  - "James Webb Space Telescope"
  - "Emission line galaxies"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/pa30-sn1181-jwst-miri-velocity-resolved-ionization"
coords:
  ra_deg: 13.29669
  dec_deg: 67.50066
identifiers:
  - "Pa 30"
  - "SN 1181"
  - "IRAS 00500+6713"
  - "SNR G123.1+04.6"
images:
  figure: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig1_context_and_3d_tomography.webp
  crosshair: false
  scale_label: "JWST PID 9111 MIRI MRS 6-Line Velocity Tomography, Outward Ionization Contrast & Cross-Mode F1280W/F2550W Imaging of SN 1181 / Pa 30"
  cutout_label: "Context & 3D Tomography, Velocity Profiles & Controls, PV Kinematics, Ionization & Abundances, and Cross-Mode Imaging"
  cutouts:
    - src: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig1_context_and_3d_tomography.webp
      label: "Fig 1: Pa 30 / SN 1181 JWST PID 9111 MIRI pointing context (Pa30-5 at 15.0 arcsec, Pa30-2 at 79.5 arcsec) and 3D approaching/receding emission maps"
    - src: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig2_velocity_profiles_and_controls.webp
      label: "Fig 2: Six-line velocity-resolved spectra ([Ar II], [Ar III], [S IV], [Ne II], [Ne III], [S III]) vs matched common-CH1 controls (Pa30-4, o011, o008)"
    - src: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig3_pv_projected_kinematics.webp
      label: "Fig 3: Projected kinematics across Pa30-5 (half-split 817.4 km/s) and Pa30-2 (263.4 km/s) with spatially blocked centroid stress tests"
    - src: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig4_ionization_and_ionic_abundances.webp
      label: "Fig 4: Outward ionization rise in [Ne III]/[Ne II] and [S IV]/[S III] on the unified common grid and same-flux PyNeb 1.1.32 ionic abundance benchmarks"
    - src: findings/assets/pa30-sn1181-jwst-miri-velocity-resolved-ionization/fig5_cross_mode_imaging_and_diagnostics.webp
      label: "Fig 5: Cross-mode different-epoch o004 MIRI F1280W parallel imaging tracing [Ne II] at Pa30-2 (r = +0.8927 raw, +0.9358 smoothed, rank 1/1,295) and F2550W contrast"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (8-Round Certified)"
    dim: "Audited across 8 rounds by Astra R1-R4 & Claude Opus 5.6 (xhigh) R5-R8 -> OPUS_CERTIFIED_P2_EUREKA"
  - label: 6-line kinematics
    value: "817.4 -> 263.4 km/s half-split"
    dim: "Pa30-5 (15 arcsec) to Pa30-2 (79.5 arcsec); 2-horn RSS drop 86.4-97.2% & 36.8-77.0% vs controls"
  - label: outward ionization
    value: "Ne III/II & S IV/III rise outward"
    dim: "[Ne III]/[Ne II] 0.706/0.747 -> 1.093/1.459; [S IV]/[S III] 0.717/0.512 -> 1.395/1.077 (0.724 arcsec grid)"
  - label: cross-mode & custody
    value: "F1280W r=+0.936 & 82/82 probes"
    dim: "o004 imaging 63.8d prior matches [Ne II] (rank 1/1,295); dual 26/26 byte-identical cold replays"
---

## Executive Summary

- **For astronomers:** Using publicly released JWST Cycle 4 **`PID 9111`** (**PI: Ilaria Caiazzo; co-PI: Tim Cunningham**) MIRI MRS 3D IFU cubes (`Pa30-5` at `r = 15.0"`, `Pa30-2` at `r = 79.5"`, outside-shell `Pa30-4`, and matched backgrounds `o008/o010/o011`) plus `o004` parallel MIRI imaging (`F770W`, `F1280W`, `F2550W`), we deliver a reproducible reference analysis of the velocity-resolved mid-infrared structure of historical 1181 AD supernova remnant **`Pa 30` (`SN 1181`, `IRAS 00500+6713`)**:
  1. **Six-Line Approaching & Receding Shell Kinematics:** Across `[Ar II] 6.985`, `[Ar III] 8.991`, `[S IV] 10.511`, `[Ne II] 12.814`, `[Ne III] 15.555`, and `[S III] 18.713 um` under frozen common-`CH1` apertures, the six-line mean velocity half-separation narrows from **`817.4 +/- 8.7 km/s`** at `Pa30-5` to **`263.4 +/- 4.6 km/s`** at `Pa30-2`. Nonnegative two-horn templates reduce RSS over foreground-plus-quadratic baselines by `86.43%-97.19%` in `Pa30-5` (vs `<= 7.2%` in controls) and `36.75%-77.01%` in `Pa30-2` (vs `<= 19.2%` in controls), with the weaker horn alone cutting remaining RSS by `>= 67.3%` and `>= 12.7%` vs `<= 4.0%` in controls.
  2. **Outward Ionization Contrast:** On the unified complete-both-horns `0.724"` nominal common grid (`N = 686 / 682` positions), **`[Ne III]/[Ne II]`** rises outward from `0.706` (Blue) / `0.747` (Red) at `Pa30-5` to **`1.093 / 1.459`** at `Pa30-2`, and **`[S IV]/[S III]`** rises from `0.717 / 0.512` to **`1.395 / 1.077`**, robust across `0.95"`/`1.00"` smoothing, `+/-0.10"` shifts, 6-cell erosion, and per-spaxel linear baselines.
  3. **Cross-Mode Different-Epoch MIRI Parallel Imaging:** Independent `o004 F1280W` parallel imaging (`2025-10-21`, `63.78 d` before `o002` MRS) traces the complete-two-horn `[Ne II]` ridge at `Pa30-2` with **`r = +0.8927`** (raw `0.20"` grid, `N = 1,118`, shift rank `1/1,295`) and **`r = +0.9358`** (`0.95"` smoothed, `N = 1,143`, rank `1/1,295`), paired with positive `F2550W` contrast (`+2.264 +/- 0.454 MJy/sr`).
  4. **Scope & Custody:** Explicitly bounded to these two non-contiguous IFU fields (no first-detection claim, no contiguous nebula coverage, no complete elemental abundances, no explosion-channel proof; causal mechanisms remain `E1`). Audited across 8 rounds (`GPT-6.3 Astra` R1-R4 and `Claude Opus 5.6 xhigh` R5-R8) -> **`S . E2 . [PHYS]`**, **`VERDICT: OPUS_CERTIFIED_P2_EUREKA`** (`82/82` tamper/fault probes, dual `26/26` byte-identical network-blocked cold replays).
  - *Note on local file locks (Opus R8 Sec 3.1):* If another program has locked a bundle file so that it cannot be read, close that program before running the verification command; otherwise the run can delete generated files from your local copy (restore them from the release).
- **Plain-language summary:** In 1181 AD, astronomers in China and Japan recorded a bright "guest star" that shone for six months. Today its remains form the dandelion-shaped supernova remnant **Pa 30**. Using newly public James Webb Space Telescope (`PID 9111`) infrared 3D spectra and parallel imaging across two slices of the remnant, we track six glowing gas lines (argon, sulfur, and neon) splitting cleanly into near-side and far-side expanding walls (slowing in line-of-sight projection from `817` to `263 km/s` toward the outer rim), measure both neon and sulfur becoming more ionized farther out, and confirm the `[Ne II]` filament ridge directly in an independent Webb camera image taken two months earlier.

## Certified Two-Field Reference Metrics (`bundle_p2_v8`)

| Measurement | `Pa30-5` (`r = 15.0"`) | `Pa30-2` (`r = 79.5"`) | Verification & Controls |
|---|---|---|---|
| **6-Line Velocity Half-Separation** | `817.4 +/- 8.7 km/s` | `263.4 +/- 4.6 km/s` | 2-horn RSS drop `86.4-97.2%` / `36.8-77.0%` vs `<= 7.2%` / `<= 19.2%` controls |
| **`[Ne III] / [Ne II]` (Blue / Red)** | `0.706` / `0.747` | `1.093` / `1.459` | Survives `0.95/1.00"` smoothing, `+/-0.10"` shifts, 6-cell erosion, linear baselines |
| **`[S IV] / [S III]` (Blue / Red)** | `0.717` / `0.512` | `1.395` / `1.077` | Unified complete-both-horns `0.724"` common grid (`N = 686 / 682`) |
| **`o004 F1280W` vs `[Ne II]` Ridge** | `388/1130` overlap | `r = +0.8927` raw / **`+0.9358`** smooth | Shift rank `1/1,295`; `63.78 d` prior epoch; `F2550W +2.264 +/- 0.454 MJy/sr` |
| **`PyNeb 1.1.32` Cited Ionic Ratios** | `Ne/Ar = 27.21`, `Fe/Ne <= 0.0422` | `Ne/Ar = 18.36`, `Fe/Ne <= 0.1493` | Nominal `1.00"` all-14 grid (`10 kK, 1000 cm^-3`); ICF/depletion caveats explicit |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** JWST Cycle 4 `PID 9111` (PI: Ilaria Caiazzo; co-PI: Tim Cunningham); Ritter+2021; Oskinova+2020; Lykou+2022; Fesen+2023/2026; Yao+2023; Ko+2023/2025; Cunningham+2024/2026; Garnavich & Fesen 2026; Uno+2026; Banerjee+2026; `PyNeb 1.1.32`; MAST / STScI.
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v8/` + verbatim R1-R8 audits):** [10.5281/zenodo.25856938](https://doi.org/10.5281/zenodo.25856938)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `922b1b89a33452d75d703e67d5a88fcbee69b1ed3d9ad77e48b91ea3d88832e6`):** [https://github.com/Belzedar94/pa30-sn1181-jwst-miri-velocity-resolved-ionization/releases/tag/v1.0.0](https://github.com/Belzedar94/pa30-sn1181-jwst-miri-velocity-resolved-ionization/releases/tag/v1.0.0)
