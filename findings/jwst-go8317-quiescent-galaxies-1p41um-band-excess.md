---
id: jwst-go8317-quiescent-galaxies-1p41um-band-excess
name: "JWST GO 8317 Quiescent Galaxies: ~0.02 mag Excess in the 1.41 um H2O+CN Band Over Best-Fitting NASA IRTF Giants"
short_description: "In 15 JWST GO 8317 quiescent galaxies, the 1.41 um H2O+CN band is ~2% deeper than best-fit NASA IRTF M0-M6 giants."
subtitle: "S . E2 . [PHYS] | 15/15 positive (+0.020 mag) over best-fit IRTF M0-M6 III | Hubble CALSPEC telluric control"
claim: "In 15 distant quiescent galaxies observed by the public JWST Cycle 4 program GO 8317 (PI Mariska Kriek; redshifts and ages from JWST Cycle 1 GO 2110 SUSPENSE, Slob+2024 & Beverage+2024; 1.4 um H2O+CN band previously reported in 15/15 quiescent galaxies by Liu+2026 arXiv:2612.15183), the absorption band near 1.41 um is on average about 0.02 mag (~2%) deeper than the best-fitting mix of 41 empirical NASA IRTF F, G, K, and M0 to M6 III giant stars at matched resolution (sigma_rest = 0.0095 um; all 15/15 galaxies positive, mean +0.0199 +/- 0.0038 mag, ~3-4 sigma with template error; local 1.24-1.65 um +0.0120 mag; reduced-telluric red wing 1.415-1.490 um +0.0205 mag; 6/15 individually >= 3 sigma with a 0.005 mag template floor; 10/10 positive at z < 2 with +0.015 mag and 5/5 at z > 2 with +0.029 mag). An independent space-based Hubble CALSPEC control of 11 F/G dwarfs and K giants fitted identically with the IRTF library confirms the excess is not a telluric artifact (+0.0026 mag full, -0.0018 mag local, -0.0042 mag red wing). Very cool, water-rich stars (M7 III and O-rich Miras lower the residual to +0.0049 mag p=0.135 in the red wing and +0.0060 mag p=0.041 full-band; red supergiants and M dwarfs also reduce the fit residual but are disfavored astrophysically) are a natural explanation, though these data cannot yet show whether they are AGB stars. Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with binding ERRATUM_2027-01-02.md beside unmodified bundle_p2_v2 (23/23 tamper PASS, 9/9 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: galaxy
uat:
  - "Quenched galaxies"
  - "High-redshift galaxies"
  - "Infrared spectroscopy"
  - "Late-type giant stars"
  - "Stellar populations"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go8317-quiescent-galaxies-1p41um-band-excess"
coords:
  ra_deg: 150.505283
  dec_deg: 2.460411
identifiers:
  - "JWST GO 8317"
  - "JWST GO 2110"
  - "SUSPENSE"
  - "COSMOS"
images:
  figure: findings/assets/jwst-go8317-quiescent-galaxies-1p41um-band-excess/fig2_matched_irtf_decomposition_and_h2o14_excess.webp
  crosshair: false
  scale_label: "Matched-Resolution (0.0095 um) 79-Template NASA IRTF Decomposition, 15/15 1.41 um H2O+CN Excess & Galaxy-Bootstrap Nulls"
  cutout_label: "Matched-Resolution NIR Stacks & LSF Kernel Ladder, 79-Template IRTF Decomposition & 1.41 um Excess, and Forensics & Null Controls"
  cutouts:
    - src: findings/assets/jwst-go8317-quiescent-galaxies-1p41um-band-excess/fig1_suspense_stacks_h2o14_and_lsf_kernel.webp
      label: "Fig 1: Matched-resolution GO 8317 stacks, I(CN0.92) resolution-kernel ladder (0.0095 um removes ~35%), and indices vs ExpRGB (Erratum E10: dotted +0.054 line is old-stack prediction, whereas all 15/15 exceed their own individual galaxy fits)"
    - src: findings/assets/jwst-go8317-quiescent-galaxies-1p41um-band-excess/fig2_matched_irtf_decomposition_and_h2o14_excess.webp
      label: "Fig 2: 79-template matched-resolution IRTF fits, residuals, per-galaxy 1.41 um H2O+CN excess (+0.020 mag mean, 15/15 positive; 6/15 >= 3 sigma with 0.005 mag CALSPEC floor; Erratum E2-E3: RSG & M dwarfs also reduce fit excess), and 5,000-draw galaxy-bootstrap nulls"
    - src: findings/assets/jwst-go8317-quiescent-galaxies-1p41um-band-excess/fig3_forensics_l2b_splits_and_null_controls.webp
      label: "Fig 3: Non-circular CN 1.10 tracking, L2b c1/c2 splits (Erratum E4: rho=0.64-0.95 recipe-dependent; 8/10 non-outlier galaxies positive in both halves; 127108 & 130183 disclosed), 128036 rescue / 130040 shutter exclusion, and observed-frame null"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + binding ERRATUM_2027-01-02.md (E1-E10)"
  - label: 1.41 um h2o+cn excess
    value: "+0.020 mag (~2%) | 15/15 positive"
    dim: "Over best-fit 41 IRTF F/G/K/M0-M6 III (~3-4s w/ template error; 6/15 >= 3s individually; 10/10 at z < 2)"
  - label: space-based telluric control
    value: "Hubble CALSPEC: -0.004 to +0.003 mag"
    dim: "11 F/G/K CALSPEC stars confirm IRTF templates do not create the +0.012 to +0.020 mag galaxy excess"
  - label: custody & replay
    value: "23/23 tamper PASS | 9/9 bit-exact"
    dim: "13.77 MiB unmodified bundle_p2_v2, 0 B stderr, 218 MB peak RAM; AGB vs cool M giant remains open"
---

## Executive Summary & Upfront Credits

- **Upfront Credits:** Observations come from public **JWST Cycle 4 GO 8317** (PI Mariska Kriek,
  Universiteit Leiden; public 2026-10-11), with spectroscopic redshifts, ages, and abundances from
  **JWST Cycle 1 GO 2110 SUSPENSE** (`Slob+2024 arXiv:2404.12432` joint `G140M`+UltraVISTA/FSPS;
  `Beverage+2024 arXiv:2407.02556` `G140M`-only). **Liu et al. (2026, `arXiv:2612.15183`)** already
  reported the `1.4 um` (`H2O + CN`) band in `15/15` JWST quiescent galaxies (`35-87 A`, median
  `67 A`) and showed ordinary models can reproduce that raw equivalent width; **Lu et al. (2026,
  Table 1)** already reported `H-bump` (`-0.087 +/- 0.003`) and `CN 1.1` (`-0.043`) in its
  `t > 1.8 Gyr` stack.
- **Plain-language summary (Opus R2 Certified Wording):** In 15 distant quiescent galaxies observed
  by the public JWST program GO 8317 (PI Mariska Kriek), the absorption band near `1.41 um` is on
  average about `2%` (`~0.02 mag`) deeper than the best-fitting mix of ordinary giant stars
  (`F/G/K/M0-M6 III`) in the NASA IRTF library can explain. Very cool, water-rich stars are a
  natural explanation, and space-based Hubble CALSPEC stars rule out an Earth-atmosphere telluric
  artifact in the IRTF templates. These data cannot yet show whether the cool stars are AGB stars.

## Certified Measurements (`bundle_p2_v2` + Binding `ERRATUM_2027-01-02.md`)

| Observable | Certified Measurement (Matched `sigma_rest = 0.0095 um`) | Honest Scope & Binding Erratum Notes (`E1-E10`) |
|---|---|---|
| `1.41 um` (`H2O + CN`) excess over best-fit `F/G/K/M0-M6 III` | **`+0.0199 +/- 0.0038 mag`** (`15/15` positive; local `1.24-1.65 um` `+0.0120`; reduced-telluric red wing `+0.0205`) | `~3-4 sigma` mean including template error (`6/15` individually `>= 3 sigma` with `0.005 mag` CALSPEC floor; `10/10` at `z < 2` `+0.015 mag`, `5/5` at `z > 2` `+0.029 mag`; `127108` `W1.4 = 0.8 A`, `130183` `+0.001..+0.003`; E1, E9, E10). |
| Space-based Hubble CALSPEC telluric control (`N = 11` `F/G/K`) | **`+0.0026 mag`** (full), **`-0.0018 mag`** (local), **`-0.0042 mag`** (red wing) | Rules out IRTF Earth-atmosphere telluric artifacts; local & red-wing bias is slightly negative (conservative). |
| Cool-star rivals (`M7 III + Miras`, `RSG`, `M dwarfs`, `C`) | `M7+Miras`: **`+0.0049 mag` (`p = 0.135`)** red wing / **`+0.0060 mag` (`p = 0.041`)** full; `RSG` `+0.0068` (`p = 0.121`); `M dwarfs` `+0.0098` (`p = 0.022`) | Red supergiants & M dwarfs also reduce the fit excess and are disfavored astrophysically rather than by fit alone (`M7` beats `RSG` in BIC `191 vs 208`, `RSG` lower `chi2_eff` `17.70 vs 18.84`; broadband AGB litmus fails `3 sigma`; E2, E3, E7, E8). |
| Age, `CN 1.10`, `H-bump`, `I(CN0.92)` & L2b replication | `CN 1.10` & `H-bump` flat with age (explained by normal RGB); `rho(age, z) = -0.8735`; `I(CN0.92)` `0.0095 um` removes `~35%` | `v1` transient carbon claim withdrawn (`7.1%` median false carbon in zero-carbon sim); L2b `c1`/`c2` `rho = 0.64-0.95` is recipe-dependent (`8/10` non-outlier galaxies positive in both halves; `127108` & `130183` fail; E4-E6). |

- **Binding Erratum (`ERRATUM_2027-01-02.md`):** Published alongside untouched `bundle_p2_v2/` and
  verbatim `OPUS56_AUDIT_R1.md` & `OPUS56_AUDIT_R2.md`, recording all ten items `E1-E10` from Opus
  5.6 R2 Section 6.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + R1-R2 Audits):** [10.5281/zenodo.25890989](https://doi.org/10.5281/zenodo.25890989)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/jwst-go8317-quiescent-galaxies-1p41um-band-excess/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go8317-quiescent-galaxies-1p41um-band-excess/releases/tag/v1.0.0)
