---
id: venus-co2-rotational-raman-comb-espresso-harps-espadons
name: "Rotational Raman Lines of CO2 in Sunlight Reflected by Venus Across VLT/ESPRESSO, ESO/HARPS, and CFHT/ESPaDOnS"
short_description: "CO2 rotational Raman comb resolved in 140 Venus spectra across VLT/ESPRESSO, HARPS, and CFHT/ESPaDOnS vs 0/37 mirrors"
subtitle: "A·E2 [PHYS] (conditional S pending Cochran 1981): 140/140 Venus Spectra vs 0/37 Mirrors · Even-J CO2 B = 0.3903 +/- 0.0002 cm-1 · 28/28 Template-Free Lines"
claim: "Across three independent high-resolution spectrographs, 140/140 usable archival spectra of Venus (32/32 VLT/ESPRESSO 1102.C-0744(C), 53/53 ESO 3.6 m/HARPS, and 55/55 CFHT/ESPaDOnS including 22 reserved spectra tested under a pre-frozen rule) exhibit resolved copies of the solar Fraunhofer spectrum displaced by the even-J pure rotational Raman ladder of symmetric 12C16O2 (measured B = 0.3903 +/- 0.0002 cm-1 across 5 groups vs laboratory 0.39022 cm-1, spacing 8B = 3.122 cm-1; median even-J strength 2.4-3.6% vs forbidden odd-J -0.08% to -0.03%), whereas 0/37 solar-mirror controls (Vesta, Ceres, Ganymede, and Moon across 16 instrument-day groups) pass. A template-free shift-kernel inversion recovers 28/28 (ESPRESSO fibres A and B) and 27-28/28 (HARPS stacks) Stokes and anti-Stokes transitions vs 10-18/28 in mirrors. Two additional independent estimators confirm the comb: a harmonic periodogram recovers the CO2 period within 1% in 139/140 Venus spectra vs 0/37 mirrors, and GPT-6.3 Astra (max) R1's independent spline-resampling fit recovers positive projection in 24/24 blue windows across all 7 ESPRESSO+HARPS stacks vs 0/11 mirrors (certified C1: A · E2 · [PHYS]; conditional S · E2 · [PHYS] pending library verification of paywalled Cochran 1981). Motivated by Jan Spacek (Sep/Dec 2026, The Primordial Scoop), we also report conditional radiative-transfer comparisons (C2, C3: B · E1 · [PHYS]), a nominal one-sided 95% upper limit of 0.043% on the CO2 vibrational Fermi dyad at 1285/1388 cm-1 (C4: B · E1 · [NULL]), and a rotational temperature summary of 241 +/- 37 K baseline and 194-371 K hybrid resampling range (C5: B · E1 · [PHYS]). This work makes no claim of first detection, fluorescence detection/exclusion, or biology."
claim_type: discovery
status: candidate
known_host: true
kind: planetary-spectroscopy-raman
uat:
  - "Venus"
  - "Planetary atmospheres"
  - "High resolution spectroscopy"
  - "Radiative transfer"
  - "Solar system astronomy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-23"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/venus-co2-rotational-raman-comb-espresso-harps-espadons"
coords:
  ra_deg: 201.73167
  dec_deg: -12.83845
  epoch_mjd: 58363.98
identifiers:
  - "Venus"
  - "ESO 1102.C-0744(C)"
  - "VLT/ESPRESSO"
  - "ESO/HARPS"
  - "CFHT/ESPaDOnS"
images:
  figure: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig1_lines_without_template.webp
  crosshair: false
  scale_label: "Template-free shift-kernel inversion of sunlight reflected by Venus in VLT/ESPRESSO (28/28 lines) and ESO/HARPS (27-28/28 lines) vs flat noise in Vesta and Moon controls"
  cutout_label: "Template-Free CO2 Rotational Comb, Three-Spectrograph Spacing & Even/Odd Parity, Phase-Angle Radiative Transfer, Sub-Cloud Filling Comparison, and Temperature & Fermi Dyad Limits"
  cutouts:
    - src: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig1_lines_without_template.webp
      label: "Template-free recovery of 28/28 (ESPRESSO) and 27-28/28 (HARPS) Stokes and anti-Stokes even-J CO2 rotational Raman lines spaced by 3.12 cm-1 vs flat noise in Vesta and Moon controls"
    - src: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig2_spacing_and_parity.webp
      label: "Spacing scan peaking at 1.00 x CO2 (B = 0.3903 +/- 0.0002 cm-1 vs lab 0.3902 cm-1) across 140 Venus spectra in ESPRESSO, HARPS, and ESPaDOnS vs 0/37 mirrors, plus clean even-J vs forbidden odd-J separation"
    - src: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig3_strength_and_phase.webp
      label: "Measured CO2 rotational Raman line strengths across 49-131 deg phase angle vs an untuned Monte Carlo model using Haus et al. (2016) clouds (70.4 km cloud top; 66 km rejected layout dashed)"
    - src: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig4_light_from_below.webp
      label: "Total solar line filling (5.8-8.3%) vs full and black-cloud-base models across 7 ESPRESSO and HARPS stacks; Venus lies between no-return and full-return tests when a coloured glow is allowed"
    - src: findings/assets/venus-co2-rotational-raman-comb-espresso-harps-espadons/fig5_temperature_and_vibration.webp
      label: "Rotational temperature estimates across 5 data groups and 45 analysis variants (baseline median 241 K; 40/45 optima in 194-371 K) and nominal 95% upper limit (0.043%) on the 1285/1388 cm-1 CO2 vibrational Fermi dyad"
summary_rows:
  - label: raman comb (c1)
    value: "A · E2 · [PHYS] (140/140 vs 0/37)"
    dim: "Even-J CO2 ladder in ESPRESSO (32/32), HARPS (53/53) & ESPaDOnS (55/55); B = 0.3903 +/- 0.0002 cm-1; conditional S pending Cochran (1981)"
  - label: independent checks
    value: "3 Estimators · 28/28 Lines Free"
    dim: "Template-free kernel (27-28/28 lines), harmonic estimator (139/140 vs 0/37), and Astra R1 spline fit (24/24 blue windows in 7/7 stacks)"
  - label: cloud & glow (c2-c3)
    value: "B · E1 · [PHYS] (Conditional)"
    dim: "Untuned Haus+2016 model matches scale within ~40% (most campaigns); deep scattering can explain ~half+ of smooth filling, fluorescence not excluded"
  - label: dyad & temp (c4-c5)
    value: "B · E1 · [NULL] & [PHYS]"
    dim: "Vibrational Fermi dyad < 0.043% (nominal 95% vs 0.013% expected); rotational T baseline 241 +/- 37 K (194-371 K hybrid sensitivity range)"
---

## Executive Summary

- **For astronomers:** Using archival high-resolution visible spectra from **VLT/ESPRESSO** (`1102.C-0744(C)`, `32` unsubtracted `FLUX_EL` fibre spectra), **ESO 3.6 m/HARPS** (`53` spectra), and **CFHT/ESPaDOnS** (`33` exploratory + `22` reserved spectra), we resolve the even-`J` pure rotational Raman comb of symmetric `12C16O2` (`8B = 3.122 cm-1`, measured `B = 0.3903 +/- 0.0002 cm-1` across 5 data groups) in **`140/140`** usable Venus spectra versus **`0/37`** solar-mirror controls (`Vesta`, `Ceres`, `Ganymede`, and `Moon`). An independent `GPT-6.3 Astra (max)` audit (`ASTRA_AUDIT_R1.md`) certifies **`C1` at `A · E2 · [PHYS]`** (`conditional S · E2 · [PHYS]` pending library verification of paywalled Cochran 1981), reproduces all 15 computational outputs and 5 figures byte-for-byte, and verifies the comb with a third independent spline-resampling estimator (`24/24` blue windows across all 7 ESPRESSO+HARPS stacks vs `0/11` mirrors).
- **Plain-language summary:** When sunlight bounces off carbon dioxide molecules in Venus's upper atmosphere, the molecules steal or donate tiny, fixed packets of energy as they spin, stamping faint shifted copies of the Sun's spectrum across Venus's reflected light. Across three different observatories (Chile and Hawaii), we recover all 28 predicted carbon dioxide energy steps cleanly without telling the fit which gas to look for, while airless controls (Vesta, Ceres, Ganymede, and the Moon) show flat noise. This is purely gas physics and neither proves nor rules out biological fluorescence in the clouds.

## Introduction & Priority Credit

Brinkmann (1968, ApJ 154, 1087) first noted that rotational Raman scattering in a `CO2` atmosphere fills solar Fraunhofer lines, and Oklopcic, Hirata & Heng (2016, 2017 `arXiv:1708.04243`) modeled rotational Raman ghosts in clear `CO2` atmospheres. Recently, **Jan Spacek** (*The Primordial Scoop*, 25 Sep 2026 / revised 10 Dec 2026, [doi:10.52400/FJYU2128](https://doi.org/10.52400/FJYU2128)) identified apparent solar line filling in archival ESPRESSO, ESPaDOnS, UVES, and HST/STIS Venus spectra and raised the question of whether it arises from Raman scattering, cloud fluorescence, or instrumental effects.

**Unresolved historical priority note (`Cochran 1981`):** Cochran (1981, *Adv. Space Res.* 1, 143, [doi:10.1016/0273-1177(81)90228-3](https://doi.org/10.1016/0273-1177(81)90228-3), NTRS 19810051843) applied a cross-correlation Raman search to visible spectra of Venus, Jupiter, Saturn, and Uranus, but the paper is paywalled and its Venus outcome is absent from both the abstract and accessible citing papers. We therefore **make no claim of first detection** and classify **`C1` at `A · E2 · [PHYS]`** (with `S · E2 · [PHYS]` contingent on inspecting Cochran 1981 and confirming no prior Venus CO2 comb detection).

## Methods & Independent Verification

To prevent sky-subtraction cancellation on an extended planetary disk, ESPRESSO uses raw unsubtracted fibre-A and fibre-B electron spectra (`FLUX_EL` from `ES_SFLA`/`ES_SFLB`). For every spectrum (`400-620 nm`, masking terrestrial `Na`/`H2O` at `587-599 nm`), smooth blurred-Raman and flat-continuum terms are left free while scanning line spacing from `0.80` to `1.20 x CO2` and separately fitting allowed even-`J` and forbidden odd-`J` ladders. Three independent analysis paths were run:
1. **Primary template scan (`code/lines_all.py`, `code/fresh_test.py`):** pre-frozen rule applied to `22` reserved CFHT/ESPaDOnS spectra (with daytime sky model), plus strict parity check across all `140` Venus spectra and `37` mirrors.
2. **Independent harmonic periodogram (`code/second_method.py`):** separate normalization and reference-shift correlation (`-60` to `+60 cm-1`) testing period peak and even-parity phase without sharing the primary fitting code, plus 15 synthetic instrumental-defect stress tests (`<= 0.24%` max false response).
3. **Template-free kernel inversion (`code/free_kernel.py`) & Astra R1 independent spline check:** free inversion of energy shifts without inputting any gas or spacing, plus Astra R1's from-scratch cubic-spline resampling over `24` blue windows (`403-520 nm`) with `H-beta/gamma/delta` and high-scatter masking checks.

## Results

| Claim | Scale v1.0 Grade (Astra R1) | Key Quantitative Result |
|---|---|---|
| **C1: Resolved even-`J` `CO2` comb** | **`A · E2 · [PHYS]`** *(conditional `S` pending Cochran 1981)* | **`140/140`** Venus passes (`32/32` ESPRESSO, `53/53` HARPS, `33/33` + `22/22` reserved ESPaDOnS) vs **`0/37`** mirrors (`16` instrument-day groups); `B = 0.3903 +/- 0.0002 cm-1` (lab `0.39022`); `27-28/28` template-free lines; `139/140` vs `0/37` on 2nd estimator; `24/24` windows on 7/7 stacks in Astra R1 3rd fit |
| **C2: Cloud-top scattering scale** | **`B · E1 · [PHYS]`** | Untuned Haus et al. (2016) `70.4 km` cloud-top Monte Carlo model matches campaign strengths within `0.80-1.08` (ESPRESSO, ESPaDOnS) and `0.82-1.36` (HARPS) across `49-127 deg` phase (HARPS `2009` sits above the variant band) |
| **C3: Smooth residual filling** | **`B · E1 · [PHYS]`** | Total filling (`5.8-8.3%` in ESPRESSO+HARPS stacks) exceeds the sharp comb; nominal sub-cloud return below `47.5 km` supplies `52-84%` of the remaining filling (`32-144%` across `+/-25%` cloud-opacity variants), while a coloured glow (`2.1-6.3%`) remains competitive |
| **C4: Vibrational Fermi dyad** | **`B · E1 · [NULL]`** | `1285 / 1388 cm-1` vibrational ghosts not detected; nominal one-sided `95%` upper limit **`0.043%`** (`428 ppm`, `3.3x` expected sharp `0.013%`; `0.100%` injection recovers `0.097%`) |
| **C5: Rotational temperature** | **`B · E1 · [PHYS]`** | Baseline median **`241 +/- 37 K`** across 5 ESPRESSO+HARPS groups; `40/45` analysis-choice optima (`88.9%`) lie in `194-371 K` (hybrid bootstrap sensitivity range `194-371 K`, not a single thermodynamic layer constraint) |

## Discussion, Limitations & Reproducibility

- **Transparent audit disclosures (`ASTRA_AUDIT_R1.md`):** (1) Because exposures share nights and solar references (`16` distinct instrument-day groups across `0/37` controls), no unconditional `< 10%` survey false-pass bound is claimed; (2) HARPS Venus spectra were acquired in `HARPSpol LINPOL` (`airmass 1.65-2.49`) whereas HARPS Moon controls used `CIRPOL` (`airmass 1.03`); (3) removing one HARPS 2009 exposure whose live ESO re-download differed in compressed byte count leaves `51/51` remaining HARPS spectra passing cleanly; (4) earlier exploratory tests (`CFHT R6`, `HARPS P1/P2`, `R6b` odd-only `14/18`) that failed as originally written are preserved in full in `VERDICT.json` and `report.md`; and (5) **no fluorescence exclusion and no biological claim are made** (`2.1-6.3%` smooth coloured glow remains allowed).
- **Permanent Zenodo Archive (`v1.0.0`, 110 sealed files + verbatim `ASTRA_AUDIT_R1.md`):** [10.5281/zenodo.25566052](https://doi.org/10.5281/zenodo.25566052)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/venus-co2-rotational-raman-comb-espresso-harps-espadons/releases/tag/v1.0.0](https://github.com/Belzedar94/venus-co2-rotational-raman-comb-espresso-harps-espadons/releases/tag/v1.0.0)
