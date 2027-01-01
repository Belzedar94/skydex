---
id: v4334-sgr-sakurai-jwst-go6866-hcn-neiii
name: "V4334 Sgr (Sakurai's Object, JWST Cycle 4 GO 6866): Mid-IR Redshifted H12CN & C2H2 Emission and Compact Broad 2025 [Ne III] 15.555 um"
short_description: "V4334 Sgr (Sakurai's Object, JWST GO 6866): mid-IR H12CN/C2H2 emission & compact broad [Ne III] 15.555 um (S . E2)"
subtitle: "S . E2 . [PHYS] (single-visit MIRI MRS 2025-09-04; 4/4 exposures H12CN/C2H2 & [Ne III] 15.555 um) | Certified"
claim: "Using public JWST Cycle 4 GO 6866 (PI: Aneurin Evans; Co-PI: Chick Woodward) NIRSpec IFU (2025-08-29) and single-visit MIRI MRS (2025-09-04) spectroscopy of the born-again post-AGB star V4334 Sgr (Sakurai's Object, d = 3.8 +/- 0.6 kpc, 29.53 yr after Feb 1996 discovery), we present two core measurements certified at S . E2 . [PHYS] (single-visit MIRI MRS epoch; a second epoch is the decisive follow-up test): (1) resolved redshifted mid-IR H12CN and C2H2 emission near 14 um - first resolved in a born-again star, to our knowledge (cf. Fonfria et al. 2008 in IRC+10216) - where full-branch (P, Q, R) joint slab modeling across 13.55-14.48 um favors emission over absorption-only by Delta BIC = +481 (bundle constants) and +509 (independent HITRAN lines; +421 HCN alone, +73 C2H2 alone), with cold expanding gas at v_helio = -157.4 km/s (-159.3 km/s HITRAN; v_exp = -272.4 km/s rel. +115 km/s), T_rot = 43.1 K (43.7 K HITRAN), H12CN P(2) supplying 20.4% of the H13CN 14.1649 um trough, H12CN/H13CN = 4.93 (4.90 HITRAN), and the 14.05 um peak recovered in all 4 separate unfringed MIRI exposures (4.1-5.1% of continuum, mean 10-14 sigma, 0/81 controls higher); and (2) compact broad 2025 [Ne III] 15.555 um emission at 21.37 x 10^-14 erg/s/cm^2 (9.1 sigma vs 48 in-band controls, 0 higher; 50% FWHM = 373.0 km/s, beating all controls in 48/48 window/continuum variations at 8.7-13.9 sigma and recovered in 4/4 separate unfringed exposures at 8.1-8.8 sigma, 0/113 controls higher), with no significant N-S vs E-W bipolar excess (+1.40 sigma vs 22 off-line controls in PC1_1=-1 corrected s3d) and NO claim of neon brightening because 2025 fluxes lie below the Evans et al. (2006) Spitzer 30 x 10^-14 upper limit. Companion measurements outside S . E2 scope include 21-yr CO cooling follow-up to ~87 K (A . E2, crediting Eyres+2004 & Worters+2009), model-dependent 12C/13C ~ 6.3-11.1 and probable [Ne II] 12.814 um (B . E2), and probable [Ar III] 8.991 um plus 4T dust SED modeling (B . E1). Audited by Claude Opus 5.6 (xhigh) R1-R2 -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (16/16 isolated tamper PASS, 13/13 bit-exact replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v2; note SkyDex previously used GO 6866 MIRI spectra for SF6/CF4/UF6 upper limits)."
claim_type: detection
status: confirmed
known_host: true
kind: post-agb-midir-spectroscopy
uat:
  - "Post-asymptotic giant branch stars"
  - "Circumstellar envelopes"
  - "Infrared spectroscopy"
  - "James Webb Space Telescope"
  - "Circumstellar molecules"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/v4334-sgr-sakurai-jwst-go6866-hcn-neiii"
coords:
  ra_deg: 268.1362229
  dec_deg: -17.68556
identifiers:
  - "V4334 Sgr"
  - "Sakurai's Object"
  - "JWST GO 6866"
images:
  figure: findings/assets/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/fig1_v4334sgr_v2_hcn_c2h2_full_branch_slab.webp
  crosshair: false
  scale_label: "V4334 Sgr (Sakurai's Object, JWST GO 6866): Mid-IR H12CN/C2H2 Emission & Compact Broad [Ne III] 15.555 um"
  cutout_label: "H12CN/C2H2 Full-Branch Slab, 21-yr CO Cooling & 13CO Null, [Ne III]/[Ne II] & 3D s3d Controls, and Atomic Lines + 4T Dust SED"
  cutouts:
    - src: findings/assets/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/fig1_v4334sgr_v2_hcn_c2h2_full_branch_slab.webp
      label: "Fig 1: Full-branch (P, Q, R) H12CN & C2H2 joint slab across 13.55-14.48 um (Delta BIC = +481 bundle / +509 HITRAN, T_rot = 43.1 K, v_abs = -157.4 km/s)"
    - src: findings/assets/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/fig2_v4334sgr_v2_co_cooling_and_wide_13co_null.webp
      label: "Fig 2: 21-yr CO cooling follow-up (~87 K; A . E2; see Erratum #3 for 81-89 K b-range & ~8 K error) and wide 13CO null (B . E2; see Erratum #6)"
    - src: findings/assets/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/fig3_v4334sgr_v2_neiii_neii_ariii_and_s3d_controls.webp
      label: "Fig 3: Compact broad [Ne III] 15.555 um (S . E2, 9.1 sigma, 48/48 setups) & 3D s3d PC1_1=-1 controls (note per Erratum #1: [Ar III] 8.991 um is B . E1 probable, outside S . E2 scope)"
    - src: findings/assets/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/fig4_v4334sgr_v2_atomic_lines_dithers_and_4t_dust.webp
      label: "Fig 4: [C I] 0.9827/0.9853 doublet (ratio 2.94), 4-dither G395H CO R(3) check (Erratum #5/#6), and 1.2-27.5 um 4T dust SED (B . E1, Erratum #4)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (Single Visit 2025-09-04)"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA; scoped strictly to H12CN/C2H2 & [Ne III]; 2nd epoch decisive"
  - label: H12CN & C2H2 (14 um)
    value: "Delta BIC +481 (+509 HITRAN), 4/4 exp"
    dim: "First resolved in a born-again star, to our knowledge; T_rot=43.1 K, v_abs=-157.4 km/s; 10-14s, 0/81 ctrl"
  - label: "[Ne III] 15.555 um"
    value: "21.37e-14 erg/s/cm^2, 48/48 setups"
    dim: "FWHM 373 km/s; 4/4 exp (8.1-8.8s, 0/113 ctrl); below Spitzer 30e-14 limit (no brightening claim)"
  - label: companion & custody
    value: "CO A.E2 | [Ne II] B.E2 | [Ar III] B.E1"
    dim: "16/16 tamper PASS, 13/13 bit-exact replay; dated ERRATUM_2027-01-01.md beside unmodified bundle_p2_v2"
---

## Executive Summary

- **For astronomers:** Analyzing public JWST Cycle 4 **`GO 6866`** (**PI: Aneurin Evans**, Keele; **Co-PI: Chick Woodward**, Minnesota) NIRSpec IFU (`2025-08-29`) and **single-visit MIRI MRS (`2025-09-04`)** spectroscopy of the born-again post-AGB star **`V4334 Sgr` (`Sakurai's Object`)** (`d = 3.8 +/- 0.6 kpc`, `v_sys_helio = +115 km/s`, `29.53 yr` after February 1996 discovery), we report two core results certified at **`S . E2 . [PHYS]`** (single-visit MIRI MRS epoch; a second epoch is the decisive follow-up test):
  1. **Resolved Redshifted `H12CN` & `C2H2` Mid-IR Emission Near `14 um` (`S . E2 . [PHYS]` - first resolved in a born-again star, to our knowledge):** Full-branch (`P, Q, R`) joint slab modeling across `13.55-14.48 um` strongly favors redshifted emission over absorption-only (`Delta BIC = +481` with bundle constants; `+509` with independent HITRAN lines in Opus R2; each molecule requires emission on its own: `+421` `HCN`, `+73` `C2H2`), yielding cold expanding gas at `v_helio = -157.4 km/s` (`-159.3 +/- 2.7 km/s` HITRAN; `v_exp = -272.4 km/s` rel. `+115 km/s`), `T_rot = 43.1 K` (`43.7 +/- 2.4 K` HITRAN), `H12CN P(2)` supplying `20.4%` of the `H13CN 14.1649 um` trough depth, and one-slab `H12CN/H13CN = 4.93` (`4.90 +/- 0.48` HITRAN; formal errors underestimate correlated-noise uncertainties). Independent extraction of all four separate unfringed MIRI exposures recovers the `14.05 um` `H12CN` peak in **4 of 4 exposures** (`5.1%, 4.6%, 4.1%, 5.1%` of continuum; mean `10-14 sigma`, `0/81` controls higher). Prior mid-IR molecular P-Cygni profiles in AGB envelopes are credited to Fonfria et al. (2008, `arXiv:0709.4390`, `IRC+10216`).
  2. **Compact Broad 2025 `[Ne III] 15.555 um` Emission (`S . E2 . [PHYS]`):** Measured flux `21.37 x 10^-14 erg/s/cm^2` (`9.1 sigma` vs `48` in-band controls, `0` higher; 50% `FWHM = 373.0 km/s`, not established as double-peaked). Across `48` independent window and continuum variations in Opus R2, `[Ne III]` beats every control in **48 of 48** (`8.7-13.9 sigma` robust), and appears in **4 of 4** separate unfringed exposures (`24.4, 14.5, 28.9, 21.9 x 10^-14`; mean `8.1-8.8 sigma`, `0/113` controls higher). In 3D `s3d` (`PC1_1 = -1` east/west corrected, `S_RESFRI = SKIPPED`), `[Ne III]` EW shows `+2.6 sigma` radial ring-core extension and NO significant N-S vs E-W bipolar excess (`+1.40 sigma` vs `22` off-line controls). Both 2025 `[Ne III]` (`21.4 x 10^-14`) and probable `[Ne II] 12.814 um` (`6.75 x 10^-14`, `B . E2`, `4/4` exposures at `4.2-5.2 sigma`, `0/104` controls higher) lie below the Evans et al. (2006) Spitzer `30 x 10^-14 erg/s/cm^2` upper limit; **neon brightening is NOT claimed as fact** (earlier ionization onset is credited to van Hoof+2007 and Van de Steene+2024 `arXiv:2409.13289`).
  3. **Companion Measurements (Outside `S . E2` Scope, Incorporating `ERRATUM_2027-01-01.md`):** 21-year `CO` cooling follow-up (`A . E2`; crediting Eyres+2004 & Worters+2009 for the 2003-2004 `320-400 K` discovery) gives `~87 K` (`81-89 K` for `b = 5-20 km/s`, `62 K` at `b = 3 km/s`, `~8 K` correlated error per Erratum #3) at `v_helio = -168.9 km/s`; model-dependent `12C/13C ~ 6.3-11.1` (`B . E2`; periodic `13CO` side peaks near `+340` and `-680 km/s` yield `5-7 sigma` after subtraction and `2.6-2.9 sigma` with correlated-noise fit errors); `[C I] 0.9827/0.9853` doublet ratio `2.94`; probable `[Ar III] 8.991 um` (`B . E1`, `11/48` setups and `1.8-2.1 sigma` / `6/107` controls higher in single exposures per Erratum #1); and unreddened `1.2-27.5 um` `4T BB` dust SED (`B . E1`, `chi2 = 17.4`, `L_obs = 1,676 L_sun`, `E(B-V) = 0.62` uncorr., rejecting pure thin silicate while leaving mixed silicate open per Erratum #4).
- **Plain-language summary:** Thirty years after Sakurai's Object (`V4334 Sgr`) underwent a rare "born-again" helium flash and shrouded itself in carbon dust, public James Webb Space Telescope (`GO 6866`) mid-infrared spectra capture two distinct layers of its fast-evolving ejecta in all four individual exposures: cold expanding shells of `HCN` and `C2H2` gas near `43 K` glowing in redshifted mid-infrared emission around `14 um` (the first such resolved detection in a born-again star, to our knowledge), alongside a compact, broad `373 km/s` glow of doubly ionized neon (`[Ne III] 15.555 um`) tracing energetic gas deep inside the envelope. Because all MIRI spectra come from a single September 2025 visit and the neon flux sits below older Spitzer upper limits, a second JWST epoch will be the decisive test of how fast both layers are changing.

## Certified Metrics (`bundle_p2_v2` + `ERRATUM_2027-01-01.md`)

| Component | Certified Grade | Key Measurement (Bundle / Independent Opus R2) | Verification & Caveats |
|---|---|---|---|
| **Mid-IR `H12CN` & `C2H2` (`14 um`)** | **`S . E2 . [PHYS]`** | `Delta BIC = +481` (`+509` HITRAN); `T_rot = 43.1 K` (`43.7 K`); `v_abs = -157.4 km/s` | **4/4 single exposures** (`10-14 sigma`, `0/81` ctrl); first in a born-again star, to our knowledge |
| **Compact Broad `[Ne III] 15.555 um`** | **`S . E2 . [PHYS]`** | `21.37 x 10^-14 erg/s/cm^2`; `FWHM = 373.0 km/s`; `9.1 sigma` (`0/48` ctrl) | **48/48 window setups** (`8.7-13.9s`) & **4/4 single exposures** (`8.1-8.8s`, `0/113` ctrl); below Spitzer `30e-14` limit |
| **21-yr `CO` Cooling Follow-Up** | `A . E2` | `~87 K` (`81-89 K` for `b=5-20`, `~8 K` corr. err) vs `320-400 K` (2003-2004) | Credits Eyres+2004 & Worters+2009; masked 4/4 `G395H` dithers `R(3) = 15.0 +/- 1.1%` |
| **`12C/13C` & `[Ne II] 12.814 um`** | `B . E2` | `12C/13C ~ 6.3-11.1`; `[Ne II] = 6.75e-14` (`4/4` exp `4.2-5.2s`, `0/104` ctrl) | Model-dependent `12C/13C`; `[Ne II]` below Spitzer `30e-14` limit; `[C I]` ratio `2.94` |
| **Probable `[Ar III]` & Dust SED** | `B . E1` | `[Ar III] 8.991 um = 2.46e-14` (`11/48` setups, `1.8-2.1s` single exp); `4T BB chi2 = 17.4` | Explicitly outside `S . E2` scope (Erratum #1 & #4); `16/16` tamper PASS, `13/13` bit-exact replay |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Art:** JWST Cycle 4 `GO 6866` (PI: Aneurin Evans, Keele; Co-PI: Chick Woodward, Minnesota); Eyres et al. (2004, `astro-ph/0403439`) & Worters et al. (2009, `arXiv:0810.4556`); Fonfria et al. (2008, `arXiv:0709.4390`); Evans et al. (2006, 2020, 2022 `arXiv:2201.04004`); van Hoof et al. (2007); Van de Steene et al. (2024, `arXiv:2409.13289`); Duerbeck & Benetti (1996); Tafoya et al. (2017; 2023 `arXiv:2308.08962`); Hinkle & Joyce (2014); Marcolino et al. (2026, `arXiv:2609.18645`); MAST / STScI. SkyDex previously used these `GO 6866` MIRI spectra in `limits.csv` for `SF6`/`CF4`/`UF6` upper limits, so this work is not the first use of the `GO 6866` data.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all 7 Opus R2 Section 4 corrections and single-visit / prior-use disclosures.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-01.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25859439](https://doi.org/10.5281/zenodo.25859439)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `4791518fbb3db074e671617803b2fadf6b58ae2428ef2e2e3782c9089d9f7d07`):** [https://github.com/Belzedar94/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/releases/tag/v1.0.0](https://github.com/Belzedar94/v4334-sgr-sakurai-jwst-go6866-hcn-neiii/releases/tag/v1.0.0)
