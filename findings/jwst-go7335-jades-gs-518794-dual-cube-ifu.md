---
id: jwst-go7335-jades-gs-518794-dual-cube-ifu
name: "JWST GO 7335 Dual-Cube (G395H + PRISM) IFU Study of JADES-GS-518794 (z = 5.893): AGN-Like Core, 1,100 km/s Outflow & Bipolar Kinematics"
short_description: "JWST GO 7335 G395H+PRISM IFU study of JADES-GS-518794 (z=5.893): AGN-like core, 1100 km/s wind & E split"
subtitle: "S . E2 . [PHYS] | AGN-like nuclear ratios + low [O I] | Dusty Balmer-break core | 1,100 km/s outflow"
claim: "Analyzing both public JWST Cycle 4 GO 7335 NIRSpec IFU datacubes (F290LP/G395H 7.3 hr + PRISM/CLEAR 3.2 hr; PI Francesco D'Eugenio, co-PI Kevin Hainline) of JADES-GS-518794 at z = 5.893 (whose ~25-kpc bubble-like [O III] nebula was discovered by D'Eugenio et al. 2025, MNRAS 542, 960), we report four certified measurements with matched blank-aperture/injection-recovery errors: (1) AGN-like nuclear line ratios ([N II]/H-alpha = 0.371 +/- 0.065 1-Gauss / 0.313 +/- 0.108 M2 total; [S II]/H-alpha = 0.262 +/- 0.030 PRISM, 8.3s / 0.347 +/- 0.084 G395H; [O III]/H-beta = 5.35 +/- 0.98 PRISM / 5.37 G395H) with low [O I] 6300/H-alpha (0.068 +/- 0.022 PRISM, 0.039 +/- 0.045 G395H) that disfavor Solar Allen+2008 shock+precursor and 70 pure shock-only 3MdBs models (sub-solar shock+precursor untested), best explained by an obscured Type 2 AGN (He II < 3s, Chandra 7 Ms undetected); (2) a dusty nucleus (PRISM H-alpha/H-beta = 5.27 +/- 1.09, G395H 5.35 +/- 1.40; dust favoured even after 3-5 A stellar H-beta absorption and [N II] uncertainty) with a real PRISM Balmer break (~1.4x step across 3645 A above the lambda^1.3 continuum); (3) a blueshifted nuclear [O III] outflow (FWHM = 1,094 +/- 75 km/s, dv = -199 km/s, in both 5008 and 4960; no separate Type 1 BLR required across 1,000-6,000 km/s, though a dusty/weak BLR is not ruled out); and (4) a 483 km/s two-sided velocity field (~25-30 Myr before projection) with a real double-peaked eastern emission profile (398 +/- 21 km/s, varying 253-556 km/s across 7 apertures) consistent with an expanding shell but equally with two clouds or an interaction with satellite JADES-GS-518709. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with mandatory ERRATUM_2027-01-02.md beside unmodified bundle_p2_v2 (24/24 tamper PASS, 10/10 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: high-z-agn-nebula
uat:
  - "High-redshift galaxies"
  - "Active galactic nuclei"
  - "Seyfert galaxies"
  - "Galactic winds"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go7335-jades-gs-518794-dual-cube-ifu"
coords:
  ra_deg: 53.008082
  dec_deg: -27.854774
identifiers:
  - "JADES-GS-518794"
  - "JWST GO 7335"
  - "JADES-GS-518709"
images:
  figure: findings/assets/jwst-go7335-jades-gs-518794-dual-cube-ifu/fig1_go7335_3d_bipolar_nebula_and_nii_core.webp
  crosshair: false
  scale_label: "JWST GO 7335 (G395H + PRISM): Bipolar Ionized Nebula, Named Contours & Compact Nuclear [N II] Core in JADES-GS-518794 (z = 5.893)"
  cutout_label: "2D Nebula & [N II] Core, 1,100 km/s Outflow & Eastern Split, BPT/VO87/Shocks/Dust, and PRISM Balmer Break & Forensics"
  cutouts:
    - src: findings/assets/jwst-go7335-jades-gs-518794-dual-cube-ifu/fig1_go7335_3d_bipolar_nebula_and_nii_core.webp
      label: "Fig 1: 20-kpc [O III] nebula with named contours & masked z~1.04 foreground, 483 km/s two-sided velocity field, compact [N II] core, and blank-sky [N II]/Ha (M2 total vs E Bubble is 2.0s; 1-Gauss 3.7s)"
    - src: findings/assets/jwst-go7335-jades-gs-518794-dual-cube-ifu/fig2_go7335_nucleus_outflow_and_shell_kinematics.webp
      label: "Fig 2: 1,094 +/- 75 km/s nuclear [O III] outflow, 1,000-6,000 km/s BLR scan, and eastern double-peaked split (consistent with shell, two clouds or interaction; blank-sky [O III]/Ha err ~0.96/0.55)"
    - src: findings/assets/jwst-go7335-jades-gs-518794-dual-cube-ifu/fig3_go7335_bpt_vo87_shocks_and_dust.webp
      label: "Fig 3: AGN-like nuclear ratios (best explained by obscured Type 2 AGN), low [O I] vs Solar Allen+08 & pure 3MdBs shocks (sub-solar shock+precursor untested), and dual-cube dust attenuation"
    - src: findings/assets/jwst-go7335-jades-gs-518794-dual-cube-ifu/fig4_go7335_prism_balmer_break_and_forensics.webp
      label: "Fig 4: PRISM continuum Balmer break (~1.4x step above lambda^1.3 slope; 1.78x raw two-band jump), foreground field audit (z~1.04 SE, z~2.92 W), and G395H detector forensics"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + mandatory ERRATUM_2027-01-02.md"
  - label: nuclear ionization & dust
    value: "AGN-like + low [O I] (0.068 +/- 0.022)"
    dim: "[N II]/Ha 0.37 (1G)/0.31 (M2); [S II]/Ha 0.26 (8.3s PRISM); Ha/Hb 5.3; ~1.4x Balmer break"
  - label: nuclear [o iii] outflow
    value: "FWHM = 1,094 +/- 75 km/s (dv -199)"
    dim: "In both 5008 & 4960; no separate Type 1 BLR required (dusty/weak BLR not ruled out)"
  - label: bipolar nebula & e split
    value: "483 km/s shear; 398 +/- 21 km/s split"
    dim: "253-556 km/s across 7 ap; ~25-30 Myr before proj.; shell, 2 clouds or interaction; 24/24 PASS"
---

## Executive Summary

- **For astronomers:** Analyzing both public **JWST Cycle 4 GO 7335** NIRSpec IFU datacubes (`F290LP/G395H` `7.315 hr` + `PRISM/CLEAR` `3.242 hr`, PI **Dr. Francesco D'Eugenio**, co-PI **Dr. Kevin Hainline**, `CAL_VER = 3.0.0`, public `2026-10-27`) of **`JADES-GS-518794` (`z = 5.893`)** - whose `~25-kpc` bubble-like `[O III]` nebula was discovered with JADES NIRCam + SAPPHIRES `F444W` WFSS (`PID 6434`) by **D'Eugenio et al. (2025, MNRAS 542, 960)** - we present a zero-network reproducible dual-cube audit (`bundle_p2_v2/` unmodified + mandatory `ERRATUM_2027-01-02.md`):
  1. **AGN-Like Nuclear Line Ratios & Low `[O I]`:** Matched 21-spaxel blank-aperture/injection-recovery fits (`N = 123` `G395H`, `N = 76` `PRISM`) measure compact marginally resolved (`0.39" x 0.26"`) nuclear `[N II] 6585 / H-alpha = 0.371 +/- 0.065` (`6.5 sigma` 1-Gaussian; M2 total `0.313 +/- 0.108`), `[S II] / H-alpha = 0.262 +/- 0.030` (`8.3 sigma`, `PRISM`) / `0.347 +/- 0.084` (`4.3 sigma`, `G395H`), and `[O III] 5007 / H-beta = 5.35 +/- 0.98` (`PRISM`) / `5.37` (`4.28-7.03`, `G395H`), above the Kewley+2001 boundary on both `[N II]`-BPT and `[S II]`-VO87 diagrams. Low nuclear `[O I] 6300 / H-alpha = 0.068 +/- 0.022` (`PRISM`) / `0.039 +/- 0.045` (`G395H`) disfavors Solar `Allen et al. (2008)` Table 8 shock+precursor models (`0.25-0.35`) and all 70 pure shock-only `3MdBs` models across 5 abundances and magnetic fields (**sub-solar shock+precursor models remain untested**). Together with `PRISM` `He II 4686/H-beta = 0.31 +/- 0.12` (`< 3 sigma`) and Chandra CDFS 7 Ms X-ray non-detection (`nearest source 16.1"`), the nucleus shows **AGN-like ionization, best explained by an obscured Type 2 AGN**.
  2. **Dusty Nucleus with a Real Balmer Break:** `PRISM` `H-alpha/H-beta = 5.27 +/- 1.09` (`G395H` `5.35 +/- 1.40`) favours heavy dust (`4.8-5.5 sigma` before stellar `H-beta` absorption and `[N II]` error; `2.3-3.9 sigma` including `3-5 A` stellar absorption and `[N II]` uncertainty, dust remaining favoured and `[O III]/H-beta ~ 4.0` remaining above Kewley+2001). The `PRISM` continuum reveals a real Balmer break across `3645 A` (**about `1.4x` step** above the `lambda^1.3` red slope; `1.78 +/- 0.12x` raw two-band flux jump).
  3. **`~1,100 km/s` Blueshifted Nuclear `[O III]` Outflow & BLR Scan:** Nuclear `[O III] 4960, 5008` resolves into a narrow core (`256 km/s`) + blueshifted outflow (`FWHM = 1,094 +/- 75 km/s`, `dv = -199 km/s`, confirmed in both `5008` and `4960`, `Delta chi^2 = +300.7`). Scanning `FWHM = 1,000-6,000 km/s` shows no separate Type 1 BLR is required (`2-sigma` upper limits `0.81-1.17x` total `H-alpha` at `2,500-3,500 km/s` before dust correction; rival free broad `H-alpha` `1,570 +/- 206 km/s` fits nearly as well at `Delta BIC = +8.3`, so a dusty/weak BLR is not ruled out). Broad `[N II]` in the outflow (`1.44s`) is unconstrained.
  4. **Two-Sided Nebula & Real Double-Peaked Eastern Kinematics:** Across the `~20-kpc` `[O III]` nebula (`L_[O III] = 3.56e43 erg/s`), `G395H` traces a `483 km/s` two-sided velocity shear (`-268` East to `+215 km/s` NW; roughly `25 to 30 Myr` before projection; compared alongside D'Eugenio+2025's `830 +/- 130 km/s` WFSS end-to-end span). In the eastern lobe, `[O III] 5008`, `4960`, and `H-alpha` split into two components (`-368 km/s`, `FWHM = 569 km/s` vs systemic `+30 km/s`, `FWHM = 223 km/s`; split `253-556 km/s` across 7 apertures; blank-sky `[O III]/H-alpha` `2.19 +/- 0.55` vs `3.96 +/- 0.96`, `1.6s`), **consistent with an expanding shell** but equally with two clouds or an interaction involving satellite `JADES-GS-518709`. Comparing E Bubble `[N II]/H-alpha = 0.084 +/- 0.042` against the nucleus gives `3.7 sigma` (1-Gaussian nucleus) or `2.0 sigma` (preferred M2 total), while NW Lobe `[N II]` is unconstrained (no metallicity or dust gradient is certified). Foreground sources (`z ~ 1.04` `1.84"` SE masked from SE Arc; `z ~ 2.92` `1.61"` W; `2.44"` SW) and detector forensics (unflagged `-36.6s` snowball & `91.4%` single-channel SW cosmic ray) are fully documented.
- **Plain-language summary:** Less than a billion years after the Big Bang (`z = 5.893`), galaxy `JADES-GS-518794` sits inside a huge `20-kpc` glowing gas nebula whose power source was an open mystery. Using two brand-new 3D infrared datacubes (`G395H` and `PRISM`) from NASA's James Webb Space Telescope (GO 7335, PI Francesco D'Eugenio & co-PI Kevin Hainline), we peer into its dusty core and find an evolved starlight Balmer break, AGN-like ionized gas with very low `[O I]` (best explained by a hidden dust-enshrouded black hole rather than pure shocks), a `1,100 km/s` nuclear gas outflow, and a two-sided `483 km/s` nebula with double-peaked eastern gas consistent with either an expanding shell, two overlapping clouds, or an interaction with its nearby satellite galaxy.

## Summary of Certified Measurements (`bundle_p2_v2` + `ERRATUM_2027-01-02.md`)

| Diagnostic | Certified Measurement (Dual-Cube `G395H` + `PRISM`) | Honest Errors & Caveats |
|---|---|---|
| Nuclear `[N II]/Ha`, `[S II]/Ha`, `[O III]/Hb` | `0.371 +/- 0.065` (1G) / `0.313 +/- 0.108` (M2); `[S II]` `0.262 +/- 0.030` (PRISM `8.3s`); `[O III]/Hb` `5.35 +/- 0.98` | Above Kewley+2001 on BPT & VO87; best explained by obscured Type 2 AGN |
| Nuclear `[O I]/Ha`, `He II/Hb`, X-rays | `[O I]/Ha = 0.068 +/- 0.022` (PRISM), `0.039 +/- 0.045` (G395H); `He II/Hb = 0.31 +/- 0.12` (`< 3s`) | Disfavors Solar shock+prec & 70 pure shocks (sub-solar shock+prec untested); Chandra 7 Ms undetected |
| Nuclear dust & Balmer break | `Ha/Hb = 5.27 +/- 1.09` (PRISM) / `5.35 +/- 1.40` (G395H); **`~1.4x` Balmer break step** | Dust favoured (`2.3-3.9s` after `3-5 A` stellar abs + `[N II]` err); raw 2-band jump `1.78x` |
| Nuclear `[O III]` outflow & BLR scan | **`FWHM = 1,094 +/- 75 km/s` (`dv = -199 km/s`)** in `5008` & `4960` | No separate BLR required (`2s` UL `0.81-1.17x`); dusty/weak BLR not ruled out |
| Two-sided nebula & E double peak | **`483 km/s` shear** (`~25-30 Myr` before proj.); **E split `398 +/- 21 km/s`** (`253-556 km/s` across 7 ap) | Real in `5008`, `4960`, `Ha`; consistent with shell, 2 clouds, or interaction |

## Program Credits, Mandatory Erratum & Offline Reproducibility

- **Credits:** JWST Cycle 4 GO 7335 (**PI Dr. Francesco D'Eugenio**, **co-PI Dr. Kevin Hainline**); discovery paper **D'Eugenio et al. (2025, MNRAS 542, 960-981; `arXiv:2503.15590v2`)**; SAPPHIRES `PID 6434` (`F444W`); Chandra CDFS 7 Ms (Luo+2017); Allen et al. (2008); `3MdBs` (Alarie & Morisset 2019).
- **Mandatory Erratum (`ERRATUM_2027-01-02.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all eight required disclosures from `OPUS56_AUDIT_R2.md` Section 5 (`~25-30 Myr` age, `2.0s` M2 vs `3.7s` 1G `[N II]` drop, dust absorption/`[N II]` caveat & `~1.4x` Balmer break step, blank-sky E Bubble errors `0.96`/`0.55` & broad `4960` `0.35`, BLR fit limits & `1,570 +/- 206 km/s`, `3/123` blank-aperture foreground overlap, untested sub-solar shock+precursor models, and wording notes).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25888028](https://doi.org/10.5281/zenodo.25888028)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `889b418af4f71c5f45cf436d75f59ccf37df6f593619651463ea08852a89bd32`):** [https://github.com/Belzedar94/jwst-go7335-jades-gs-518794-dual-cube-ifu/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go7335-jades-gs-518794-dual-cube-ifu/releases/tag/v1.0.0)
