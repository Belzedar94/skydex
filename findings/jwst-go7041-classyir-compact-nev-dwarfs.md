---
id: jwst-go7041-classyir-compact-nev-dwarfs
name: "JWST GO 7041 CLASSYIR: Compact [Ne V] 14.32 um Emission in Four Metal-Poor Dwarf Galaxies & 23-Galaxy Matched Census"
short_description: "JWST GO 7041 CLASSYIR detects compact [Ne V] 14.32 um in 4 dwarfs (census 6->10) & 23-galaxy matched audit"
subtitle: "S . E2 . [PHYS] | JWST [Ne V] dwarf census 6->10 | Matched 0.7 arcsec [Ne V]/[Ne III] & Ne23 test | Certified"
claim: "JWST/MIRI detects compact [Ne V] 14.32 um emission in four metal-poor dwarf galaxies of the CLASSYIR Treasury (GO 7041, PI Danielle Berg, Co-PI Bethan James): J1016+3754, J1545+0858, J1444+4237 (HS 1442+4250), and J1225+6109 (SBS 1222+614). Two of them, J1016+3754 and J1545+0858, were already known optical [Ne V] emitters (Izotov et al. 2012). For J1444+4237 and J1225+6109 we found no earlier [Ne V] report. By our census this raises the number of metal-poor dwarfs with a JWST [Ne V] detection from six to ten (+67%). All four detections are compact, appear in 4/4 separate Level-2b dithers, and clear every fixed-position wavelength-shifted null. Measured in the same 0.7 arcsec circle at the identical sky center across all 23 public CLASSYIR galaxies, [Ne V]/[Ne III] runs from 0.0030 to 0.032 in the four detections, 18 of the other 19 galaxies have unified 3-sigma limits below 0.0098 at the sampled position, and 14/19 (13 to 15 depending on method; 16 to 17 noise-only) reach J1225+6109's 0.0030 depth. Across 22 Hu-alpha-detected galaxies (19 in calibration range), we also test the Rogers et al. (2026) Ne23 metallicity relation (we found no earlier independent test; rho = +0.816, in-range std = 0.154 dex, intrinsic scatter 0.096-0.133 dex; stellar-mass residual trend remains E1). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (23/23 tamper PASS, bit-exact cold replay, 23/23 upstream MAST [Ne III] cubes verified pixel-identical; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v3)."
claim_type: detection
status: confirmed
known_host: true
kind: dwarf-galaxy-spectroscopy
uat:
  - "Dwarf galaxies"
  - "Starburst galaxies"
  - "Emission line galaxies"
  - "Infrared spectroscopy"
  - "Interstellar medium"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go7041-classyir-compact-nev-dwarfs"
coords:
  ra_deg: 154.102
  dec_deg: 37.9128
identifiers:
  - "J1016+3754"
  - "J1545+0858"
  - "J1444+4237"
  - "HS 1442+4250"
  - "J1225+6109"
  - "SBS 1222+614"
  - "JWST GO 7041"
  - "CLASSYIR"
images:
  figure: findings/assets/jwst-go7041-classyir-compact-nev-dwarfs/fig1_compact_nev_detections.webp
  crosshair: false
  scale_label: "JWST Cycle 4 GO 7041 CLASSYIR: Compact [Ne V] 14.32 um in 4 Metal-Poor Dwarfs (JWST Census 6 -> 10)"
  cutout_label: "Compact [Ne V] Detections, 4/4 L2b Dithers & Null Controls, 23-Galaxy Matched [Ne V]/[Ne III] Audit, and Ne23 Test"
  cutouts:
    - src: findings/assets/jwst-go7041-classyir-compact-nev-dwarfs/fig1_compact_nev_detections.webp
      label: "Fig 1: Compact [Ne V] 14.32 um spectra and 3D spatial maps for J1016+3754, J1545+0858, J1444+4237, and J1225+6109"
    - src: findings/assets/jwst-go7041-classyir-compact-nev-dwarfs/fig2_compactness_controls_and_l2b_dithers.webp
      label: "Fig 2: Compactness vs full-FOV x1d, 4/4 L2b per-dither checks, and honest triage (J1253 ambiguous, J1105 artifact, J1359 unconfirmed)"
    - src: findings/assets/jwst-go7041-classyir-compact-nev-dwarfs/fig3_23gal_limits_population_and_ch4.webp
      label: "Fig 3: Complete 23-galaxy matched 0.7 arcsec [Ne V]/[Ne III] limits (incl. Haro 11 knots), Daoutis+2026 sample, and matched CH4 [O IV]"
    - src: findings/assets/jwst-go7041-classyir-compact-nev-dwarfs/fig4_rogers2026_ne23_benchmark.webp
      label: "Fig 4: 22-galaxy independent test of the Rogers et al. (2026) Ne23 direct-Te metallicity calibration (std 0.154 dex)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R3 OPUS_CERTIFIED_P2_EUREKA; 23/23 MAST [Ne III] cubes pixel-verified"
  - label: jwst [ne v] dwarf census
    value: "6 -> 10 (+4 detections, +67%)"
    dim: "J1016+3754 & J1545+0858 (known optical); J1444+4237 & J1225+6109 (no prior [Ne V] found)"
  - label: matched 0.7 arcsec [ne v]/[ne iii]
    value: "0.0030 to 0.032 | 18/19 < 0.0098"
    dim: "14/19 (13-15 by method) below J1225 (0.0030); 4/4 L2b dithers positive on all 4 detections"
  - label: ne23 test & reproducibility
    value: "rho = +0.816 | std 0.154 dex | 23/23 PASS"
    dim: "Rogers+ 2026 test (N=22, 19 in-range; mass trend E1); bit-exact offline replay, 0 B stderr"
---

## Executive Summary

- **For astronomers:** Analyzing all 23 public galaxies of the **JWST Cycle 4 GO 7041 CLASSYIR Treasury** (PI Dr. Danielle Berg, Co-PI Dr. Bethan Lesley James; `192` frozen MAST MIRI MRS FITS files including `95` L3 `x1d`, `10` sky backgrounds, `23` `[Ne V]` `s3d` cutouts, `23` matched `[Ne III]` `s3d` cutouts, `9` `CH4` `s3d` cutouts, and `32` L2b per-dither 3D cubes), we deliver a zero-network, offline-reproducible analysis (`bundle_p2_v3/` plus `ERRATUM_2027-01-01.md`):
  1. **Certified Finding (`S . E2 . [PHYS]`):** JWST/MIRI detects compact `[Ne V] 14.32 um` (`IP = 97.12 eV`) emission in four metal-poor dwarf galaxies of the CLASSYIR Treasury: **`J1016+3754`**, **`J1545+0858`**, **`J1444+4237`** (`HS 1442+4250`), and **`J1225+6109`** (`SBS 1222+614`). Two of them, `J1016+3754` and `J1545+0858`, were already known optical `[Ne V] 3426` emitters (Izotov, Thuan & Privon 2012, `arXiv:1209.5265`). For `J1444+4237` and `J1225+6109` we found no earlier `[Ne V]` report (including checks under aliases `HS 1442+4250` and `SBS 1222+614`, plus Senchyna et al. 2019 `arXiv:1909.10574`; noting SIMBAD was unavailable). By our census this raises the number of metal-poor dwarfs with a JWST `[Ne V]` detection from six (`SBS 0335-052 E`, `CGCG 007-025`, `I Zw 18`, and three galaxies in Daoutis et al. 2026 `arXiv:2609.28329`) to **ten** (`+67%`). All four detections appear in `4/4` separate Level-2b dithers (`Half A/B` differences `2.9%` to `18.5%`), clear every fixed-position wavelength-shifted null (`SNR_ac = +7.9` to `+21.3`, `SNR_shift = +9.2` to `+18.5`), and show matched `CH4` `[O IV] 25.89 um` (`[O IV]/[Ne V] = 23-54` at `r = 1.0 arcsec`, `35-104` at `r = 1.5 arcsec` PSF-corrected). Because `J1444+4237` and `J1225+6109` are invisible in standard full-FOV `x1d` spectra (`+0.0s` and `+0.8s`), compact `0.7 arcsec` 3D cube extraction is essential to recover them.
  2. **Complete 23-Galaxy Matched-Aperture `r = 0.7 arcsec` `[Ne V]/[Ne III]` Census & Honest Triage:** Extracting `[Ne V] 14.32` and `[Ne III] 15.56` in the identical `0.7 arcsec` circle at the identical sky center across all 23 galaxies (with one unified upper-limit convention `max(0, F) + 3 * err_ac` everywhere), `[Ne V]/[Ne III]` runs from `0.0030` to `0.032` in the four detections, **`18/19`** other galaxies have unified `3-sigma` limits below `0.0098` at the sampled position (`J0405-3648` at `< 0.144` is too shallow to constrain `[Ne V]`), and **`14/19`** (`13 to 15` depending on extraction/centroid method; `16 to 17` noise-only) reach `J1225`'s `0.0030` depth. In Haro 11 (`J0036-3333`), target-center `r = 0.7 arcsec` captures `2.0%` of `[Ne III]` (`< 0.0022` unified), while bright off-center knots (`Knot 1` `< 0.0008`, `Knot 2` `< 0.0009`) and full-field `x1d` (`< 0.0009`) show that strong `[O IV]` without visible `[Ne V]` is compatible with the detections' `[O IV]/[Ne V]` range. Only `5/23` cubes are wide enough for a shift null and `8/23` have frozen L2b dithers, so `18/23` could not reach `CONFIRMED` by construction (none reaches `5 sigma` `SNR_ac`). We explicitly classify `J1253-0312` as `AMBIGUOUS`, `J1105+4444` as a `DITHER_ARTIFACT`, `J1359+5726` as an `UNCONFIRMED_BLIND_CANDIDATE`, and `J1148+2546` (`+4.0s`) as `SUBTHRESHOLD_UNCONFIRMED`. The post-hoc `O/H < 8.0` & `[Ne III]/[Ne II] >= 12` box (`p_LEE = 4.52e-4` upper-left / `3.39e-3` all 4 corners) is not a universal law given Daoutis et al. (2026)'s three in-box non-detections, and MIRI `[Ne V]` alone does not uniquely distinguish AGN, fast shocks, X-ray binaries, or very massive stars.
  3. **22-Galaxy Independent Test of the Rogers et al. (2026) `Ne23` Calibration (we found no earlier independent test):** Across `N = 22` `Hu-alpha`-detected galaxies (`N = 19` in `[0.904, 1.99]`), `Ne23` correlates strongly with direct-`T_e` `12+log(O/H)` (`rho = +0.816, p = 3.60e-6`), with in-range `std = 0.154 dex` (`2.6x` Rogers+ 2026's `0.06 dex`), `RMS = 0.209 dex`, `MAD = 0.136 dex`, median bias `+0.095 dex`, and intrinsic scatter `0.096-0.133 dex`, disclosing the full-FOV MIRI vs `2.5-3.0 arcsec` optical-slit aperture difference. The stellar-mass residual trend remains at **`E1`**.
- **Plain-language summary:** Producing four-times-ionized neon (`[Ne V]`, `97.1 eV`) requires extreme high-energy radiation far beyond what ordinary stars produce - pointing to fierce shock waves, exotic massive stars, X-ray binaries, or small accreting black holes. Searching the full 3D infrared cubes of 23 nearby metal-poor dwarf galaxies observed by NASA's James Webb Space Telescope (GO 7041 CLASSYIR Treasury), we pinpoint compact `[Ne V] 14.32 um` emission in four galaxies (`J1016+3754`, `J1545+0858`, `J1444+4237`, and `J1225+6109`) - raising the total number of metal-poor dwarfs with JWST `[Ne V]` detections from six to ten. Two of the four (`J1444+4237` and `J1225+6109`) had no previous `[Ne V]` report at any wavelength and vanish completely in standard whole-galaxy spectra until extracted with a tight `0.7 arcsec` aperture around the compact core. We also publish matched `0.7 arcsec` `[Ne V]/[Ne III]` limits across all 23 galaxies and an independent 22-galaxy test of the new `Ne23` infrared metallicity calibration.

## Summary of the Four Confirmed Compact `[Ne V] 14.32 um` Detections (`bundle_p2_v3` + `ERRATUM_2027-01-01.md`)

| Galaxy (Alias) | Prior `[Ne V]` | `12+log(O/H)` | `F(0.7 arcsec)` (`10^-16`) | `SNR_ac` / `SNR_shift` | Matched `0.7 arcsec` `[Ne V]/[Ne III]` | `4/4` L2b Dithers (`Half A/B diff`) | Matched `[O IV]/[Ne V]` (`r = 1.0 arcsec`) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`J1016+3754`** | Optical (Izotov+ 2012) | `7.56` | `0.78 +/- 0.04` | `+21.3 / +15.3` | **`0.0318 +/- 0.0018`** | `4/4` (`13.2%`) | `23 +/- 3` |
| **`J1545+0858`** | Optical (Izotov+ 2012) | `7.75` | `0.99 +/- 0.09` | `+12.1 / +18.5` | **`0.0098 +/- 0.0009`** | `4/4` (`18.5%`) | `28 +/- 3` |
| **`J1444+4237`** (`HS 1442+4250`) | None found | `7.64` | `0.27 +/- 0.03` | `+9.7 / +9.2` | **`0.0129 +/- 0.0014`** | `4/4` (`11.8%`) | `43 +/- 7` |
| **`J1225+6109`** (`SBS 1222+614`) | None found | `7.97` | `0.36 +/- 0.06` | `+7.9 / +11.7` | **`0.0030 +/- 0.0005`** | `4/4` (`2.9%`) | `54 +/- 12` |

## Prior Work, Erratum & Offline Reproducibility

- **Program & Literature Credits:** JWST Cycle 4 GO 7041 CLASSYIR Treasury (PI **Dr. Danielle Berg**, Co-PI **Dr. Bethan Lesley James**); Berg et al. (2022, *ApJS* 261, 31, `arXiv:2203.07357`); Izotov, Thuan & Privon (2012, *MNRAS* 427, 1229, `arXiv:1209.5265`); Senchyna et al. (2019, `arXiv:1904.01615`, `arXiv:1909.10574`); Mingozzi et al. (2025); del Valle-Espinosa et al. (2025); Hunt et al. (2025, `arXiv:2508.09251`); Arroyo-Polonio et al. (2025, *A&A* 703, L11); Daoutis et al. (2026, `arXiv:2609.28329`); Rogers et al. (2026, `arXiv:2604.27056`).
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v3/` in both Zenodo and GitHub `v1.0.0`, recording all five Opus R3 Section 6 clarifications, the `SBS 1222+614` alias check, and `Senchyna et al. (2019, arXiv:1909.10574)`.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-01.md` + verbatim R1-R3 audits):** [10.5281/zenodo.25883617](https://doi.org/10.5281/zenodo.25883617)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `530688af274e683b4e47cf49e761ffd89f91438065657553b39a4f454312b069`):** [https://github.com/Belzedar94/jwst-go7041-classyir-compact-nev-dwarfs/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go7041-classyir-compact-nev-dwarfs/releases/tag/v1.0.0)
