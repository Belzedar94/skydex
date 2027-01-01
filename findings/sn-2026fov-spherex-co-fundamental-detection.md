---
id: sn-2026fov-spherex-co-fundamental-detection
name: "SN 2026fov (NGC 7292): NASA SPHEREx Detection of the CO Fundamental Band at +245 to +253 Days"
short_description: "NASA SPHEREx detection of the 4.3-5.05 um CO fundamental band in recent Type II supernova SN 2026fov (S . E2)"
subtitle: "S . E2 . [PHYS] (First reported SPHEREx CO in a recent SN; D6 +30.2s, D5 CO edge +12.5s, Br-a +7.1s; dBIC +285 vs dust) | Certified"
claim: "To our knowledge, the first reported NASA SPHEREx detection of the carbon monoxide (CO) fundamental band (4.42-5.05 um in detector D6 and the 4.33-4.37 um blue edge in detector D5) in a recent supernova: Type II supernova SN 2026fov (ZTF26aaltzhc) in NGC 7292 (d = 11.82 +/- 1.27 Mpc, +245.25 to +253.12 days post-discovery, no JWST observations listed in MAST). Explicitly credits Wentao Li (SkyDex msh-15-52-carbon-monoxide-ejecta-knots, 2026-12-25) for earlier candidate SPHEREx CO in old remnants MSH 15-52 (about 1,700 yr) and Cas A (about 350 yr), Koichi Itagaki (discovery 2026-03-14 20:25:50 UTC), Claudio Balcon (TNS Type II classification), and J. Majumdar et al. (TNS AstroNote 2026-140, BHTOM follow-up and HST progenitor candidate). Across 429/430 frozen native SPHEREx DR1+QR3 cutouts, D6 (4.42-5.05 um) surges from an Epoch 1 (+80.8 to +115.9 d) non-detection (< 228.1 uJy 2-sigma) to +1,272.9 +/- 42.1 uJy (+30.2 sigma forced NASA EPSF, +28.4 sigma free sky plane, +19.5 sigma aperture; 4.0 sigma R-P turnover below vs above 4.65 um), corroborated by an independent +1,031.7 +/- 82.6 uJy (+12.5 sigma) CO blue-edge jump in detector D5 (4.33-4.37 um). Simultaneous D5 Br-alpha (4.0656 um, +7.1 sigma) limits Pf-beta (4.6691 um) contamination to 1.5% (Case B), <= 1.4% (exact thin LTE ratio 0.206), and <= 4.6% (optically thick limit). An 8-band rovibrational LTE CO slab model beats thermal dust by Delta BIC = +285.29 (~+270 with Br-alpha added to dust), single-width continuum+hydrogen by +160.48, physically bounded <= 5,000 km/s two-width hydrogen by +461.74, and every non-CO rival tested (including an unphysical 16,036 km/s two-width model) by +104.67 (single-temperature LTE T, mass, and sigma_v are model-dependent estimates). Independently audited across 3 rounds by Claude Opus 5.6 (xhigh) R1-R3 -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (16/16 isolated tamper PASS, 12/12 byte-identical cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: supernova-molecular-co
uat:
  - "Core-collapse supernovae"
  - "Type II supernovae"
  - "Carbon monoxide"
  - "Infrared spectroscopy"
  - "Supernova ejecta"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/sn-2026fov-spherex-co-fundamental-detection"
coords:
  ra_deg: 337.1135042
  dec_deg: 30.29846111
identifiers:
  - "SN 2026fov"
  - "ZTF26aaltzhc"
  - "NGC 7292"
images:
  figure: findings/assets/sn-2026fov-spherex-co-fundamental-detection/fig2_co_fundamental_vs_dust_models.webp
  crosshair: false
  scale_label: "NASA SPHEREx Two-Epoch 0.75-5.05 um SED, 8-Band LTE CO vs Dust/H Rivals, 2D Localization & D5+D6 Controls for SN 2026fov"
  cutout_label: "Two-Epoch SPHEREx SED, CO vs Non-CO Model Comparison, 2D Difference Localization & Forensic Controls"
  cutouts:
    - src: findings/assets/sn-2026fov-spherex-co-fundamental-detection/fig1_sn2026fov_two_epoch_spherex_sed.webp
      label: "Fig 1: Two-epoch SPHEREx DR1+QR3 0.75-5.05 um SED of SN 2026fov (+81..116 d continuum peak near 0.85 & 1.03 um vs +245..253 d CO surge with real coverage gaps shaded)"
    - src: findings/assets/sn-2026fov-spherex-co-fundamental-detection/fig2_co_fundamental_vs_dust_models.webp
      label: "Fig 2: Joint 94-frame 8-band LTE CO slab vs thermal dust (Delta BIC +285.29) and every non-CO rival tested incl. unphysical 16,036 km/s two-width H (+104.67)"
    - src: findings/assets/sn-2026fov-spherex-co-fundamental-detection/fig3_2d_difference_stamps_and_localization.webp
      label: "Fig 3: 2D sky-aligned D6 difference image (+25.6 sigma, 0.43 arcsec from SN 2026fov, 26.9 arcsec from NGC 7292 core) and pre-SN null"
    - src: findings/assets/sn-2026fov-spherex-co-fundamental-detection/fig4_forensic_controls_and_d5d6_spectrum.webp
      label: "Fig 4: Frame-level two-detector zoom (D5 Br-alpha +7.1s, D5 CO blue edge +12.5s, D6 +30.2s), 18/18 jackknife, static Gaia stars & empty-sky controls"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (R3 Certified)"
    dim: "Audited across 3 rounds by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA"
  - label: two-detector co
    value: "D6 +30.2s & D5 edge +12.5s"
    dim: "D6 +1,272.9 +/- 42.1 uJy (4.0s R-P turnover); D5 4.33-4.37 um +1,031.7 uJy; E1 < 228.1 uJy (2s)"
  - label: model preference
    value: "dBIC +285.3 dust / +104.7 all"
    dim: "8-band LTE CO slab beats dust (+285.3) & every rival tested (+104.7); Br-a +7.1s caps Pf-b <=1.4-4.6%"
  - label: controls & custody
    value: "25.6s 2D (0.43 arcsec) & 16/16 pass"
    dim: "18/18 jackknife +28.9..30.6s; 10 stars +0.6%; 61,799-file SkyDex Gate V0; 12/12 byte-exact replay"
---

## Executive Summary

- **For astronomers:** **To our knowledge, `SN 2026fov` (`ZTF26aaltzhc`, Type II in `NGC 7292`, `d = 11.82 +/- 1.27 Mpc`, no JWST observations listed in MAST) is the first recent supernova with a reported NASA SPHEREx detection of the carbon monoxide (`CO`) fundamental rovibrational band (`4.33-5.05 um`).** Explicitly crediting **Wentao Li** (`SkyDex msh-15-52-carbon-monoxide-ejecta-knots`, 2026-12-25) for earlier candidate SPHEREx CO in older supernova remnants `MSH 15-52` (about 1,700 years old) and `Cas A` (about 350 years old), **Koichi Itagaki** (discovery `2026-03-14 20:25:50 UTC`), **Claudio Balcon** (TNS Type II classification), and **J. Majumdar et al.** (TNS AstroNote `2026-140`, BHTOM follow-up and candidate red supergiant progenitor in HST `17070` / `8632`), we analyze `429/430` frozen native SPHEREx `DR1 + QR3` Level-2 cutouts spanning pre-SN (`Nov 2025`), Epoch 1 (`+80.8 to +115.9 d`, continuum peak near `0.85` and `1.03 um`), and Epoch 2 (`+245.25 to +253.12 d`):
  1. **Two-Detector CO Fundamental Band Emergence:** Absent at Epoch 1 (`+81.0 +/- 45.5 stat +/- 57.8 chi2-scaled model uJy`, 2-sigma limit `< 228.1 uJy`), `D6 (4.42-5.05 um)` explodes at `+245 to +253 d` to **`+1,272.9 +/- 42.1 uJy` (`+30.2 sigma` forced NASA EPSF; `+28.4 sigma` free local sky plane; `+19.5 sigma` `1.8 px` aperture)** with a `4.0 sigma` `R - P` turnover (`+311.1 +/- 76.9 uJy` below vs above `4.65 um`), while the clean optical/NIR continuum fades by `11.7x to 35.3x`. Independently, detector `D5` resolves the sharp **`4.33-4.37 um` CO blue edge at `+1,031.7 +/- 82.6 uJy` (`+12.5 sigma`)**.
  2. **Ruling Out Hydrogen `Pf-beta` & Non-CO Rivals:** Simultaneous `D5` **`Br-alpha` (`4.0656 um` obs, `+430.7 +/- 60.9 uJy`, `+7.1 sigma`, `F = 8.543e-15 erg/s/cm^2`)** limits `Pf-beta (4.6691 um)` to **`1.5%` (Case B)**, **`<= 1.4%` (exact thin LTE ratio `0.206`)**, and **`<= 4.6%` (optically thick limit)** of total CO flux. A joint 94-frame physical 8-band (`v = 1-0..8-7`) LTE `12C16O` slab model (`chi2 = 63.35 / 82 dof`, `BIC = 117.87`, `L_CO(4.42-5.05 um) = 1.495e39 +/- 3.62e38 erg/s`) defeats the best thermal dust model (`beta = 2.0`) by **`Delta BIC = +285.29`** (`~+270` with `Br-alpha` added to dust), single-width continuum+hydrogen by **`+160.48`**, physically bounded `<= 5,000 km/s` two-width hydrogen by **`+461.74`**, and every non-CO rival tested (including an unphysical `sigma = 16,036 km/s` two-width model) by **`+104.67`**. Model parameters (`T_CO = 2,640 K`, `tau_peak = 3.52`, Gaussian dispersion `sigma_v = 1,586 km/s` / `FWHM ~ 3,734 km/s`, and optically-thin multi-level CO masses `1.69e-5` to `4.58e-6 M_sun` at `1500-3000 K`) are single-temperature LTE model-dependent estimates rather than direct measurements.
  3. **Forensic Controls & Custody:** 2D `D6` localization peaks at **`+25.6 sigma`** (`0.43 arcsec` from SN 2026fov, `26.9 arcsec` from NGC 7292 core); `18/18` jackknife spans `+28.9s` to `+30.6s`; 10 static Gaia DR3 stars stay steady (`D6 +0.61 +/- 7.53%`, `D5 -2.84 +/- 2.26%`); 12 empty-sky 2-vs-2 controls scatter by `105.5 uJy` (`12.1x` smaller) in `D6` and `54.0 uJy` (`19.1x` smaller) in `D5`. Audited across 3 rounds by `Claude Opus 5.6 (xhigh)` R1-R3 -> **`S . E2 . [PHYS]`**, **`VERDICT: OPUS_CERTIFIED_P2_EUREKA`** (`16/16` isolated tamper PASS, `12/12` byte-identical offline cold replay).
- **Plain-language summary:** Eight months after massive star `SN 2026fov` exploded in nearby galaxy `NGC 7292` (~38 million light-years away), NASA's new all-sky infrared space telescope **SPHEREx** caught the cooling supernova debris forging a huge glowing cloud of carbon monoxide (`CO`) gas at `4.3-5.05 um`, the molecular stepping stone before supernovae condense cosmic dust. Because JWST has no observations listed in MAST for this explosion, SPHEREx alone captured the CO band turning on between months 3 and 8 across two independent infrared detectors (`+30.2 sigma` and `+12.5 sigma`), beating thermal dust and hydrogen-line explanations decisively.

## Certified Two-Detector CO Metrics (`bundle_p2_v3`)

| Measurement | Certified Value | Independent Referee Check (Opus R2/R3) |
|---|---|---|
| **D6 CO Band (`4.42-5.05 um`)** | `+1,272.9 +/- 42.1 uJy` (`+30.2s` EPSF; `+28.4s` free plane) | Confirmed independently (`+28.4s` const / `+27.7s` tilted sky) |
| **D5 CO Blue Edge (`4.33-4.37 um`)** | `+1,031.7 +/- 82.6 uJy` (`+12.5s`) | Confirmed independently (`+9.1s / +9.2s`) |
| **D5 `Br-alpha` & `Pf-beta` Cap** | `+430.7 +/- 60.9 uJy` (`+7.1s`); `Pf-beta <= 1.4-4.6%` | Confirmed (`+5.8s / +5.3s`; exact thin-LTE `0.2057`) |
| **8-Band LTE CO vs Rivals (`94` frames)** | `Delta BIC = +285.29` (dust), `+104.67` (all rivals tested) | 25-start refits match to `0.02`; `+117.5` in wavelength Gaussian |
| **Epoch 1 (`+81..116 d`) D6 CO Limit** | `+81.0 +/- 45.5 stat +/- 57.8 model uJy` (`< 228.1 uJy` 2s) | Reproduced bit-exact (`180.9 / 35 dof` baseline) |
| **2D Localization & Controls** | `+25.6s` (`0.43 arcsec` offset); `18/18` jackknife; `16/16` tamper PASS | `0.26" E, 0.02" S`; `12/12` byte-exact cold replay (`0 B` stderr) |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** NASA SPHEREx `DR1 + QR3` (IRSA); Koichi Itagaki; Claudio Balcon (TNS); J. Majumdar et al. (`TNS AstroNote 2026-140`); Wentao Li (`SkyDex msh-15-52-carbon-monoxide-ejecta-knots`); ZTF / ALeRCE; AllWISE; Gaia DR3; NED.
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v3/` + verbatim R1-R3 audits):** [10.5281/zenodo.25855572](https://doi.org/10.5281/zenodo.25855572)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `5b70ae4e6d525ac05a1f3b17930456a597c8287a9377cc81223e1d365ad0a52a`):** [https://github.com/Belzedar94/sn-2026fov-spherex-co-fundamental-detection/releases/tag/v1.0.0](https://github.com/Belzedar94/sn-2026fov-spherex-co-fundamental-detection/releases/tag/v1.0.0)
