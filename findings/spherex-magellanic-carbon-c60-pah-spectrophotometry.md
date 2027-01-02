---
id: spherex-magellanic-carbon-c60-pah-spectrophotometry
name: "NASA SPHEREx DR1+QR3 3.3 & 3.4 um C-H Spectrophotometry of 49 Magellanic Cloud PNe, C60 Nebulae & Post-AGB Stars"
short_description: "SPHEREx 3.3 & 3.4 um census of 49 Magellanic PNe/post-AGBs: C60 PAH limits, Mixed C60 detections, SMP SMC 20 3.44 um."
subtitle: "S . E2 . [PHYS] | 5 JWST benchmarks | 9 C60 PNe (0/4 Pure, 3/5 Mixed) | SMP SMC 20 3.44 um (8-9s) | J010546"
claim: "Using 9,047 native NASA SPHEREx DR1+QR3 cutouts (D1-D6, 49/49 Br-alpha core-covered; 96.2%-99.7% of archive frames on headlines) and all 6 official NASA 441/451-zone ePSF cubes, we deliver uniform 3.29 um aromatic and 3.44 um aliphatic C-H spectrophotometry for 49 Magellanic Cloud targets, benchmarked against 5 JWST NIRSpec targets (r = 0.9997, <= 10.2% vs Clark+2026 Table 5; direct MAST x1d J004441 5.68 vs 7.38 & +0.04 to +0.13 Class D f_aliph offset disclosed) and the 8 Magellanic PNe measured here from Bernard-Salas+2009 (true 1e-16 W m^-2 units: r(6.2) = 0.900, r(11.2) = 0.893) with 0/7 ORD/F and 0/6 giant nulls. Across 9 Magellanic C60 fullerene PNe lacking JWST spectra, the 4 nebulae classed by Sloan+2014 as PAH-free at 6-9 um yield 0/4 3.29 um detections (~18x absolute / ~8x Br-alpha-normalized 95% CL lower limits including PAH-median error; >= 24.0x / >= 13.0x at fixed median), whereas 3/5 Mixed C60 nebulae show real 3.29 um emission including SMP SMC 1 (+9.7s joint ePSF) and SMP LMC 8 (+11.4s; paralleling Galactic Mixed C60 PNe of Otsuka+2014). We also certify an 8-9 sigma 3.44 um aliphatic excess in compact PN SMP SMC 20 (8 in-band frames, 6 DR1 + 2 QR3; 0/4 empty nulls; quality-cut QR3 frame & 1.91 arcsec neighbour disclosed) and strong aromatic 3.29 um emission in Class D2 star 2MASS J010546 (+9.8s single / +8.6s joint). Per Binding Erratum 1, the Class D vs PAH PN population contrast is excluded from certified scope (p ~ 0.10 1s / 0.20 2s once J010546's 3.67 arcsec neighbour is fitted). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with binding ERRATUM_2027-01-02.md beside unmodified bundle_p2_v2 (24/24 tamper PASS, 11/11 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: planetary-nebula
uat:
  - "Planetary nebulae"
  - "Polycyclic aromatic hydrocarbons"
  - "Fullerenes"
  - "Magellanic Clouds"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/spherex-magellanic-carbon-c60-pah-spectrophotometry"
coords:
  ra_deg: 14.022417
  dec_deg: -70.323861
identifiers:
  - "SMP SMC 20"
  - "SMP SMC 1"
  - "SMP LMC 8"
  - "2MASS J01054645-7147053"
  - "SPHEREx DR1+QR3"
images:
  figure: findings/assets/spherex-magellanic-carbon-c60-pah-spectrophotometry/fig1_mc_carbon_nanostructure_d1d6_spectra_gallery.webp
  crosshair: false
  scale_label: "NASA SPHEREx DR1+QR3 (0.75-5.01 um, D1-D6) Magellanic Cloud Carbon Spectrophotometry Gallery (8 Representative Targets)"
  cutout_label: "D1-D6 Spectral Gallery, Aliphatic & C60 Groups, 5-JWST & Spitzer Cross-Calibration, and VMC Crowding & Null Controls"
  cutouts:
    - src: findings/assets/spherex-magellanic-carbon-c60-pah-spectrophotometry/fig1_mc_carbon_nanostructure_d1d6_spectra_gallery.webp
      label: "Fig 1: Full 0.75-5.01 um SPHEREx DR1+QR3 gallery for 8 targets incl. IRAS 06111, aromatic J010546, SMP SMC 11, SMP SMC 20 (3.44 um 8-9s), joint-ePSF SMP SMC 1, SMP LMC 8, PAH-free C60 SMP SMC 16, and 3.67 arcsec blend demo SMP LMC 48"
    - src: findings/assets/spherex-magellanic-carbon-c60-pah-spectrophotometry/fig2_aliphatic_fraction_and_c60_pah_populations.webp
      label: "Fig 2: Aliphatic fraction & two groups within Sloan+2014 C60 classes (Binding Erratum 1, 2, 7, 9: Class D vs PN contrast weakens to p~0.10 1s / 0.20 2s when J010546's 3.67 arcsec neighbour is fitted and is NOT certified; lower limits ~18x/8x w/ PAH-median error; N=14 under literal rule)"
    - src: findings/assets/spherex-magellanic-carbon-c60-pah-spectrophotometry/fig3_jwst_spitzer_cross_calibration_and_dual_epoch_dr1_qr3.webp
      label: "Fig 3: 5 JWST NIRSpec benchmarks (Erratum 4-5: direct x1d J004441 5.68 vs 7.38; Class D f_aliph +0.04 to +0.13), 8 Spitzer PNe in true 1e-16 W m^-2 (Erratum 7: subset of 14 in BS+2009), DR1 vs QR3 (96.2%-99.7% archive frames), and D3 Pa-a/D5 Br-a"
    - src: findings/assets/spherex-magellanic-carbon-c60-pah-spectrophotometry/fig4_vmc_crowding_audit_case_b_nulls_and_epsf_controls.webp
      label: "Fig 4: Uniform VMC DR6 ratio <= 2.0 cut across 82 candidates (Erratum 6: 10 passing unmeasured targets listed in Erratum), 0/7 ORD/F & 0/6 giant & 0/64 off-band nulls, 441-zone ePSF parity, and Gaia DR4 TAP receipt (uninformative at 50-62 kpc)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + binding ERRATUM_2027-01-02.md (items 1-12)"
  - label: 9 c60 fullerene pne
    value: "0/4 Pure (~18x/8x LL) | 3/5 Mixed det"
    dim: "Zero existing JWST spectra; SMP SMC 1 (+9.7s joint ePSF) & SMP LMC 8 (+11.4s); Otsuka+2014 parallel"
  - label: smp smc 20 & j010546
    value: "SMC 20 3.44 um 8-9s | J010546 3.29 +8.6-9.8s"
    dim: "SMC 20: 8 in-band frames (6 DR1 + 2 QR3), 0/4 nulls; Class D contrast p~0.10-0.20 NOT certified"
  - label: benchmarks & custody
    value: "5 JWST (r=0.9997) | 24/24 tamper PASS"
    dim: "8 Spitzer (1e-16, r=0.900); 11/11 bit-exact cold replay, 0 B stderr, 213 MB peak RAM"
---

## Executive Summary & Certified Scope

- **Plain-language summary:** Using `9,047` cutouts from NASA's SPHEREx space telescope across
  `2025-2026`, we built a uniform near-infrared (`3.3` and `3.4 um`) carbon-band reference catalog
  for `49` dying stars and planetary nebulae in the Large and Small Magellanic Clouds, checked
  against `5` JWST spectra and `8` Spitzer nebulae. None of the `9` Magellanic buckyball (`C60`)
  nebulae currently has a JWST spectrum: the `4` nebulae already classed by Spitzer (Sloan+2014) as
  PAH-free show no `3.29 um` band (`~18x` absolute / `~8x` `Br-alpha`-normalized 95% CL lower limits
  including median uncertainty), while `3` of `5` Mixed `C60` nebulae (`SMP SMC 1`, `SMP LMC 8`, and
  a third mixed nebula) show clear `3.29 um` emission, mirroring Galactic Mixed `C60` nebulae
  studied by Otsuka et al. (2014). We also detect a strong `8-9 sigma` aliphatic (`3.44 um`) excess
  in compact nebula `SMP SMC 20` and strong aromatic (`3.29 um`) emission in post-AGB star
  `2MASS J010546`.

## Certified Measurements (`bundle_p2_v2` + Binding `ERRATUM_2027-01-02.md`)

| Observable | Certified Measurement (`SPHEREx DR1+QR3`) | Honest Scope & Binding Erratum Notes (Section 7, 1-12) |
|---|---|---|
| `9` Magellanic `C60` PNe (`0` JWST spectra) | `0/4` Pure PAH-free (`+0.047 +/- 0.083`, `~18x` abs / `~8x` norm 95% CL LL); `3/5` Mixed (`SMP SMC 1` `+9.7s` joint ePSF, `SMP LMC 8` `+11.4s`) | Two groups within Sloan+2014 classes (continuum, not separate populations); Pure class is PAH-free at `6-9 um` by Sloan+2014 definition; All-`C60` vs PAH PNe exact 1s MWU `p = 1.368e-3` (Erratum 7, 9, 12). |
| Compact PN `SMP SMC 20` (`3.44 um` aliphatic) | **`I_3.44 = 2.25 +/- 0.28`** (`+8.05s` bundle, `+9.1s` referee; `0/4` empty nulls; `Br-a = +12.4s`) | `8` in-band frames (`6` DR1 + `2` QR3); 1 bad QR3 frame at `3.558 um` (`chi^2=27`) cut; `gh11_c60 = true`, `7.15"` joint fit & `1.91"` unresolved neighbour disclosed; `f_aliph = 0.763` may run `+0.1` high (Erratum 3, 5, 10). |
| Class D2 `2MASS J010546` (`3.29 um` aromatic) | **`I_3.29 = 1.57 +/- 0.16 (+9.8s)`** single; **`1.48 +/- 0.17 (+8.6s)`** joint neighbour fit | Class D (`N=4`) vs PAH PN contrast weakens to `p = 0.101` (1s) / `0.202` (2s) with the `3.67"` neighbour fitted and is **NOT certified** (Erratum 1, 2). |
| External benchmarks & null controls | `5` JWST (`r = 0.9997`, `<= 10.2%` vs Clark+2026 Table 5); `8` Spitzer PNe (`1e-16 W m^-2`, `r(6.2) = 0.900`); `0/7` ORD/F, `0/6` giant, `0/64` off-band nulls | Direct MAST `x1d` integration of `J004441` gives `5.68` vs SPHEREx `7.38`; SPHEREx Class D `f_aliph` runs `+0.04` to `+0.13` high vs JWST; `10` passing unmeasured VMC candidates listed in Erratum 6 (incl. `SMP LMC 99`, `85`, `97`); `96.2%-99.7%` archive frames on headlines (Erratum 4, 5, 6, 8, 11). |

- **Binding Erratum (`ERRATUM_2027-01-02.md`):** Published alongside untouched `bundle_p2_v2/` and
  verbatim `OPUS56_AUDIT_R1.md` & `OPUS56_AUDIT_R2.md`, recording all twelve items 1-12 from Opus
  5.6 R2 Section 7.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + R1-R2 Audits):** [10.5281/zenodo.25891042](https://doi.org/10.5281/zenodo.25891042)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/spherex-magellanic-carbon-c60-pah-spectrophotometry/releases/tag/v1.0.0](https://github.com/Belzedar94/spherex-magellanic-carbon-c60-pah-spectrophotometry/releases/tag/v1.0.0)
