---
id: jwst-miri-mrs-15nh3-ydwarf-candidates
name: "Atmospheric 15NH3 Isotopologue Candidates in Six Public JWST MIRI MRS Y Dwarfs (GO 8441 & GO 7793)"
short_description: "Six JWST MIRI MRS Y-dwarf 15NH3 atmospheric isotopologue candidates (GO 8441/7793; S . E1; E2 needs new epoch)"
subtitle: "S . E1 . [PHYS] (6 passing candidates + 2 partial; 81.83% full-gate completeness vs 85% bar; E1 internal)"
claim: "Using public JWST Cycle 4 GO 8441 and GO 7793 MIRI MRS spectroscopy (PI: Jacqueline Faherty, AMNH), we present six Y dwarfs (WISE J035000.32-565830.2, WISEP J154151.65-225025.2, WISEP J140518.40+553421.5, WISEA J082507.37+280548.2, WISEA J193054.55-205949.4, and composite Y+Y binary CWISEP J193518.59-154620.3) as candidates for atmospheric 15NH3. All six pass every spectral, matched-angular-aperture (2C 0.238 arcsec, 3A 0.280 arcsec) exposure-pipeline (T_prom >= 5.0, H >= 5.0, Mega-Rival >= 4.5, ExoMol R=15,000 >= 5.0, r25 >= 4.5), internal per-dither split (>= 3.0), internal line split (>= 2.5), and entry-gate null test (0/1,000 families across 10,000 draws; FWER_plus1 = 0.00100), alongside 2/2 published benchmarks (WISE 1828, WISE 0855). Two additional systems are partial and do not count among the six: WISEA J235402.79+024014.1 (LineSplit 2.21 < 2.5) and WISE J053516.80-750024.9 (DitherSplit 2.41 < 3.0). All tests rest on the same public exposures, so the evidence is strictly internal (E1); reaching E2 or higher requires a new observing epoch or an independent team. Full-gate injection completeness across the six candidates at 14N/15N = 441 is 491/600 = 81.83% against the fixed 85.0% bar (score-only 96.50%; all-8 primary reference 565/800 = 70.62%), where the exact 95% Clopper-Pearson interval [78.51%, 84.84%] reflects binomial sampling error only and does not prove the underlying rate lies below 85% (depends on the 8-pixel noise-block layout by a few percentage points, and conditioning on six post-selection targets while omitting L3 coadd gates makes 81.83% an upper estimate for the complete filter). Because the fixed 85.0% bar is never moved post hoc, the higher tier is withheld and the certified grade is S . E1 . [PHYS]. Model-conditional 14N/15N ratios depend substantially on the atmospheric model and line list (geometric mean 453.4 HITRAN2024 per-line Voigt, 432.7 ExoMol R=15,000); no bulk cometary rejection or formation-channel conclusion is claimed. Audited across 6 rounds (Astra R1-R3 + Claude Opus 5.6 xhigh R4-R6 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA, 21/21 byte-exact offline cold replay, 32/32 + 3/3 tamper probes PASS; dated ERRATUM_2027-01-01.md accompanies unmodified bundle_p2_v6)."
claim_type: detection
status: candidate
known_host: true
kind: brown-dwarf-midir-spectroscopy
uat:
  - "Y dwarfs"
  - "Brown dwarfs"
  - "Brown dwarf atmospheres"
  - "Infrared spectroscopy"
  - "James Webb Space Telescope"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-miri-mrs-15nh3-ydwarf-candidates"
coords:
  ra_deg: 57.500868
  dec_deg: -56.975831
identifiers:
  - "WISE J035000.32-565830.2"
  - "WISEP J154151.65-225025.2"
  - "WISEP J140518.40+553421.5"
  - "WISEA J082507.37+280548.2"
  - "WISEA J193054.55-205949.4"
  - "CWISEP J193518.59-154620.3"
  - "JWST GO 8441"
  - "JWST GO 7793"
images:
  figure: findings/assets/jwst-miri-mrs-15nh3-ydwarf-candidates/fig1_15nh3_spectral_fingerprints.webp
  crosshair: false
  scale_label: "Six JWST MIRI MRS Y-Dwarf 15NH3 Candidates (GO 8441/7793; S . E1 . [PHYS])"
  cutout_label: "Spectral Fingerprints, Internal Dither/Line Splits, Model-Conditional 14N/15N Summary & Controls/Rivals"
  cutouts:
    - src: findings/assets/jwst-miri-mrs-15nh3-ydwarf-candidates/fig1_15nh3_spectral_fingerprints.webp
      label: "Fig 1: 15NH3 spectral fingerprints across the six passing candidates, two partial systems, and published benchmarks (see Erratum note 3)"
    - src: findings/assets/jwst-miri-mrs-15nh3-ydwarf-candidates/fig2_blind_rv_ccf_and_splits.webp
      label: "Fig 2: Internal per-dither (A<->B) and line-group (G1<->G2) splits and matched-aperture consistency checks (all internal E1)"
    - src: findings/assets/jwst-miri-mrs-15nh3-ydwarf-candidates/fig3_14n15n_population_census.webp
      label: "Fig 3: Model-conditional 14N/15N ratios (HITRAN2024 vs ExoMol R15k): 6 grey crosses (passing candidates), 2 amber diamonds (partial W2354, W0535), 2 benchmark squares"
    - src: findings/assets/jwst-miri-mrs-15nh3-ydwarf-candidates/fig4_controls_rivals_and_ifu_rescue.webp
      label: "Fig 4: Exposure-pipeline entry-gate nulls (0/1,000 families), blank-sky controls (N=39), Mega-Rival/ExoMol gates, and W0825 matched-angle IFU overlap (1.192 +/- 0.060)"
summary_rows:
  - label: certified grade
    value: "S . E1 . [PHYS] (Candidates Only)"
    dim: "Claude Opus 5.6 R4-R6 OPUS_CERTIFIED_P2_EUREKA; E2+ requires new epoch or independent team"
  - label: passing / partial
    value: "6 passing candidates (+ 2 partial)"
    dim: "Passing: W0350, W1541, W1405, W0825, W1930, W1935; Partial (excluded): W2354 (Line 2.21), W0535 (Dither 2.41)"
  - label: completeness bar
    value: "491/600 = 81.83% (vs 85.0% bar)"
    dim: "95% CP [78.51%, 84.84%] binomial-only, block-layout sensitive, upper estimate; higher tier withheld"
  - label: 14N/15N & custody
    value: "Model-conditional: 453.4 HIT / 432.7 Exo"
    dim: "No cometary/formation claim; 21/21 byte-exact cold replay, 32/32 + 3/3 tamper PASS, ERRATUM_2027-01-01.md"
---

## Executive Summary

- **For astronomers:** Analyzing public JWST Cycle 4 **`GO 8441`** (*The Cold Worlds Spectral Library*, **PI: Jacqueline Faherty**, AMNH) and **`GO 7793`** (**PI: Jacqueline Faherty**, AMNH) MIRI MRS spectroscopy (`56` L3 cubes and `80` on-detector Stage-2 per-dither `s3d` exposures extracted with matched physical angular apertures: `2C 0.238"`, `3A 0.280"`, anchored to Kirkpatrick+2024 Table 4 proper-motion astrometry), we identify **six Y dwarfs** (`W0350`, `W1541`, `W1405`, `W0825`, `W1930`, and the composite `~172 mas` Y+Y binary `W1935`) as **candidates** for atmospheric `15NH3` isotopologue absorption, certified at **`S . E1 . [PHYS]`** (`VERDICT: OPUS_CERTIFIED_P2_EUREKA` after Astra R1-R3 and Claude Opus 5.6 `xhigh` R4-R6).
  1. **Strict Six-Candidate Count & Two Excluded Partial Systems:** All six candidates pass every spectral and internal split gate in both L3 and matched-angle exposure-pipeline reductions (`T_prom >= 5.0`, `H >= 5.0`, `Mega-Rival >= 4.5`, `ExoMol R=15,000 >= 5.0`, `r25 >= 4.5`, internal per-dither splits `>= 3.0`, internal line splits `>= 2.5`, and `0/1,000` family exceedances in `10,000` exposure-pipeline entry-gate nulls, `FWER_plus1 = 0.00100`), alongside `2/2` published benchmarks (`WISE 1828`, `WISE 0855`). Two additional systems are **partial** and do **not** count among the six: `W2354` fails only the matched-angle exposure line split (`2.21 < 2.5`; external systemic RV unknown) and `W0535` fails only the matched-angle exposure dither split (`2.41 < 3.0`). Faint `W2220` (`Exp T_prom = 3.01`), unresolved mixed `T9+Y0` binary `W0146AB` (`1.61`), and `WISE 1738` (`L3 4.4`, lower limit `> 275` per Vasist+2025) do not pass; `W2209` lies off-FoV (`18.34"` / `18.18"`).
  2. **Why `E1` and Why the Higher Tier Is Withheld (`491/600 = 81.83%`):** Every test rests on the same public MIRI MRS exposures, so the evidence level is strictly internal (`E1`); reaching `E2` or higher requires a new observing epoch or an independent team. Full-gate injection completeness at `14N/15N = 441` across the six passing candidates is **`491/600 = 81.83%`** against the fixed `85.0%` gate (score-only `96.50%`; all-8 primary reference `565/800 = 70.62%`). The exact 95% Clopper-Pearson interval `[78.51%, 84.84%]` reflects binomial sampling error only and does not prove the underlying rate lies below `85%`; the simulated rate shifts by a few percentage points with the 8-pixel noise-block layout, and conditioning on six post-selection targets while omitting real-data L3 coadd gates makes `81.83%` an upper estimate for the complete filter. Because the fixed grid and `85.0%` threshold are never moved post hoc, the higher tier is withheld and the release grade is **`S . E1 . [PHYS]`**.
  3. **Model-Conditional `14N/15N` Ratios (No Formation-Channel Claim):** Across the six candidates, the descriptive model-conditional geometric mean `14N/15N` is `453.4` (`HITRAN2024` per-line Voigt, `n_rt = 6,400`, range `306-613`) and `432.7` (`ExoMol R=15,000` `CoYuTe`/`CoYuTe-15`, offset `-0.020 dex`). Benchmark refit offsets (`WISE 1828`: `380` vs Barrado+2023 `670 +390/-211`; `WISE 0855`: `472` vs Kuhnle+2025 `349 +53/-41`) and `~7-12%` grid-resolution shifts confirm substantial model and line-list dependence; **no bulk cometary rejection or formation-channel claim is made.**
- **Plain-language summary:** Cold Y-type brown dwarfs have atmospheres cool enough (`~285-450 K`) for ammonia (`NH3`) to dominate their mid-infrared light, allowing James Webb Space Telescope (`GO 8441` and `GO 7793`) spectra to probe the heavier nitrogen isotopologue `15NH3`. Previously, peer-reviewed `15NH3` measurements existed for only two Y dwarfs (`WISE 1828` and `WISE 0855`) plus one late-T companion (`COCONUTS-2b`). Applying a strict matched-aperture spectral and internal split pipeline to public MIRI MRS cubes yields **six new Y-dwarf `15NH3` candidates** (with two further systems classed separately as partial because one internal split falls below threshold). Because all tests use the same exposures (`E1`) and full-gate injection recovery (`81.83%`, subject to noise-block and post-selection caveats) sits below the fixed `85.0%` bar, these remain strong candidates whose isotope ratios are model-conditional until tested by a new epoch or an independent team.

## Complete Candidate, Partial & Benchmark Summary (`bundle_p2_v6` + `ERRATUM_2027-01-01.md`)

| System (`JWST Program`) | SpT | Status | L3 `T_prom` | Obs. Exp `T_prom` | ExoMol `R15k` | Weakest Dither (`>=3`) | Weakest Line (`>=2.5`) | Model-Cond. `14N/15N` (HIT / Exo) |
|---|---|---|---|---|---|---|---|---|
| `WISE J035000.32-565830.2` (`GO 8441`) | `Y1` | **Candidate (1/6)** | `11.88` | `12.26` | `11.56` | `9.41` | `8.05` | `555 / 546` |
| `WISEP J154151.65-225025.2` (`GO 8441`) | `Y1` | **Candidate (2/6)** | `10.35` | `9.09` | `7.58` | `6.91` | `4.55` | `378 / 354` |
| `WISEP J140518.40+553421.5` (`GO 8441`) | `Y0.5pec` | **Candidate (3/6)** | `8.07` | `7.94` | `7.45` | `5.12` | `3.90` | `461 / 405` |
| `WISEA J082507.37+280548.2` (`GO 8441`) | `Y0.5` | **Candidate (4/6)** | `8.02` | `7.92` | `7.32` | `4.81` | `4.17` | `306 / 248` |
| `CWISEP J193518.59-154620.3` (`GO 7793`) | `Y1 (Y+Y)` | **Candidate (5/6)** | `6.80` | `7.10` | `7.02` | `5.00` | `4.19` | `479 / 499` |
| `WISEA J193054.55-205949.4` (`GO 8441`) | `Y1` | **Candidate (6/6)** | `7.36` | `6.47` | `6.34` | `3.61` | `3.21` | `613 / 679` |
| `WISEA J235402.79+024014.1` (`GO 8441`) | `Y1` | **Partial (excluded)** | `7.79` | `5.80` | `5.38` | `4.60` | `2.21 (<2.5)` | `480 / 575` |
| `WISE J053516.80-750024.9` (`GO 8441`) | `>=Y1` | **Partial (excluded)** | `5.77` | `5.77` | `5.90` | `2.41 (<3.0)` | `3.02` | `329 / 391` |
| `WISE J085510.83-071442.5` (`GTO 1230`) | `>=Y4` | Benchmark (Kuhnle+2025) | `13.72` | `12.86` | `12.68` | `10.74` | `7.72` | `472 / 454` (pub `349`) |
| `WISE J182831.08+265037.7` (`GTO 1189`) | `>=Y2` | Benchmark (Barrado+2023) | `8.04` | `5.78` | `5.53` | `3.68` | `3.08` | `380 / 261` (pub `670`) |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Literature:** JWST Cycle 4 `GO 8441` & `GO 7793` (**PI: Jacqueline Faherty**, AMNH); `GTO 1189` (PI: Thomas Roellig; Barrado et al. 2023, *Nature* 624, 263, `arXiv:2311.08054`); `GTO 1230` (PI: Catarina Alves de Oliveira; Kuhnle et al. 2025, *A&A* 695, A224, `arXiv:2410.10933`); `GTO 1278` (PI: Pierre-Olivier Lagage; Vasist et al. 2025, *A&A* 703, A70, `arXiv:2507.12264`); Kuhnle et al. 2026 (*A&A* 710, A355, `COCONUTS-2b`, `arXiv:2604.26850`); Xuan (2026, Exoplanets 6 Talks p. 175, `epsilon Indi Ab` abstract); Matthews et al. (2025, `arXiv:2502.13610`); Kirkpatrick et al. (2021; 2024 *ApJS* 271, 55 Table 4); Beiler et al. (2024); Faherty et al. (2024, `arXiv:2404.10977`); De Furio et al. (2025, `arXiv:2508.17176`); Marocco et al. (2019); Meisner et al. (2020); Martin et al. (2021); Dupuy et al. (2015); HITRAN2024; ExoMol `CoYuTe`/`CoYuTe-15`; MAST / STScI.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v6/` in both Zenodo and GitHub `v1.0.0`, recording all three non-blocking Opus R6 Section 6 notes (`REVISION_LOG.md` L39 `L3` -> stage-2 dither halves; 3 fixed phrases in `RED_TEAM_AUDIT.md`; minor label-edge contacts in Fig 1 and Fig 3A).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v6/` + `ERRATUM_2027-01-01.md` + verbatim R5-R6 audits):** [10.5281/zenodo.25865680](https://doi.org/10.5281/zenodo.25865680)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `d282c246756c60769d1022a41183310ab3bc82ac33ffc9cef30f52c6cab009e9`):** [https://github.com/Belzedar94/jwst-miri-mrs-15nh3-ydwarf-candidates/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-miri-mrs-15nh3-ydwarf-candidates/releases/tag/v1.0.0)
