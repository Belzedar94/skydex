---
id: wisea-j0814-3400-candidate-triple-redshift-alignment
name: "WISEA J081452.91+340029.1: Candidate Triple-Redshift Galaxy Alignment in DESI DR1 and SDSS eBOSS"
short_description: "Candidate triple-redshift alignment WISEA J0814+3400 (z=0.649, 0.770, 0.796) in DESI+eBOSS (A·E2 [OBJ], lensing E1)"
subtitle: "A·E2 [OBJ] (z_fg=0.64872, z_A=0.76978, z_B=0.79608; 5/5 DESI nights, 14/14 exps, eBOSS B=3.95s; lensing E1) · Astra R11 Certified"
claim: "WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185, SDSS eBOSS 9358-57749-0405, ICRS 123.72049673 +34.00803513 deg) hosts a passive foreground galaxy at z=0.64872 (confirmed by both DESI and SDSS eBOSS, dz/(1+z)=0.000188, sigma_v=257.33 +/- 20.33 km/s, Dn4000=1.7496 +/- 0.0412) with two persistent superposed background emission-line patterns consistent with z_A=0.76978 ([O III] 5007 at 8863.47 A, S/N=8.13; [O II] 8.91; Hbeta 4.17) and z_B=0.79608 ([O III] 5007 at 8995.21 A, S/N=6.99; [O II] 3.68; Hbeta 3.31; dv=4,423.2 km/s). Both principal 5007 peaks appear at >=2.0s in 5/5 DESI observing groups and positive in 14/14 individual exposures (Feb/Mar independent splits 5.55/5.97 for A and 4.81/5.11 for B; leave-one-exposure-out minima 7.532 and 6.356), exceed all 62 matched DESI sky fibers (max 2.32/2.81) and 100 matched DESI comparison galaxies (max 2.28/3.87), and stay >=5s across Redrock, FastSpecFit, and direct-continuum empirical-MAD calibrations (A 8.13/8.18/8.08; B 6.75/6.70/5.32). Independent SDSS eBOSS spectroscopy supports the 8995.21 A feature at S/N=3.95, exceeding all 91 usable Plate 9358 sky fibers (max 1.66) and 156 comparison galaxies (max 2.84); healthy adjacent DESI sky fiber 747 measures 0.66s/0.37s, while dead fiber 745 (FIBERSTATUS=512) limits crosstalk exclusion on the 745 side. Honest bounds: System B fails a conservative 3-line cut (B Hbeta weakens to 2.28s direct / 1.67s Direct/Direct MAD), an exploratory [O II] doublet rival at z=1.41158 (8988.16 and 8994.87 A, chi2=73.95 vs 87.27, concentrated in March) remains viable against [O III] 5007, SDSS 8995 A flux is 3.57x DESI (2.81s tension, sensitive to the single 8994.98 A pixel dropping to 2.68s if omitted), gravitational lensing stays strictly E1 (unresolved predicted SIS Einstein radii 0.247 and 0.291 arcsec in ground-based Legacy DR10/SDSS imaging; zero confirmed lensed planes; benchmark_beaten=null), and CDS SIMBAD/VizieR (unreachable outage at audit and release UTC) plus authenticated NASA ADS (HTTP 401) remain open pending post-outage refresh (zero hits across 4/4 official DESI/SDSS FITS VACs, 3/3 Zenodo archives, 9/9 full-text arXiv papers, NED, and SkyDex). Audited across 11 rounds and certified by GPT-6.3 Astra (max) R11 (A · E2 · [OBJ], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: candidate-triple-redshift-alignment
uat:
  - "Strong gravitational lensing"
  - "Emission line galaxies"
  - "Spectroscopy"
  - "Galaxy spectroscopy"
  - "Redshift surveys"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/wisea-j0814-3400-candidate-triple-redshift-alignment"
coords:
  ra_deg: 123.72049673
  dec_deg: 34.00803513
identifiers:
  - "WISEA J081452.91+340029.1"
  - "DESI 39632960101548185"
  - "SDSS eBOSS 9358-57749-0405"
images:
  figure: findings/assets/wisea-j0814-3400-candidate-triple-redshift-alignment/fig1_desi_sdss_triple_z_overview.webp
  crosshair: false
  scale_label: "WISEA J0814+3400 (DESI 39632960101548185): Foreground z=0.649 & Dual Background Emission Patterns (z_A=0.770, z_B=0.796)"
  cutout_label: "DESI+SDSS Triple-Redshift Spectra, 5-Night Persistence, Forensic Sky/Galaxy Controls, and Imaging Geometry (Lensing E1)"
  cutouts:
    - src: findings/assets/wisea-j0814-3400-candidate-triple-redshift-alignment/fig1_desi_sdss_triple_z_overview.webp
      label: "Fig 1: DESI DR1 & SDSS eBOSS spectra of WISEA J0814+3400 showing passive z=0.64872 foreground and dual background line windows at z_A=0.76978 and z_B=0.79608"
    - src: findings/assets/wisea-j0814-3400-candidate-triple-redshift-alignment/fig2_five_night_persistence_and_splits.webp
      label: "Fig 2: Multi-night persistence across 5/5 DESI observing groups (14/14 positive exposures), Feb/Mar splits, and leave-one-exposure-out S/N (min 7.532 / 6.356)"
    - src: findings/assets/wisea-j0814-3400-candidate-triple-redshift-alignment/fig3_forensic_controls_and_empirical_snr.webp
      label: "Fig 3: Matched DESI (62 sky, 100 galaxies) and SDSS Plate 9358 (91 sky, 156 galaxies) control distributions, adjacent fibers 747/745, and 212 shifted-z nulls"
    - src: findings/assets/wisea-j0814-3400-candidate-triple-redshift-alignment/fig4_imaging_lensing_geometry_and_benchmarks.webp
      label: "Fig 4: Ground-based Legacy DR10 grz and SDSS cutouts (FWHM 1.25-1.51 arcsec; unresolved schematic SIS 0.25/0.29 arcsec rings; lensing E1, no benchmark beaten)"
summary_rows:
  - label: certified grade
    value: "A · E2 · [OBJ] (Lensing E1)"
    dim: "Candidate triple-z alignment (7/7 gates, Astra R11); lensing unproven & benchmark_beaten=null"
  - label: spectral planes
    value: "z = 0.649 / 0.770 / 0.796"
    dim: "DESI 5007 S/N 8.13 (A) & 6.99 (B, dv=4,423 km/s); eBOSS 8995 A S/N=3.95 (3.57x flux tension)"
  - label: persistence & controls
    value: "5/5 nights · 14/14 exps"
    dim: "Beats 62 DESI sky (<=2.81), 100 DESI gal (<=3.87), 91 SDSS sky (<=1.66), 156 SDSS gal (<=2.84)"
  - label: open rivals & gate v0
    value: "8995 A [O II] · CDS/ADS open"
    dim: "z=1.4116 [O II] rival survives; 0 hits in 4 VACs/3 Zenodo/9 arXiv/SkyDex; CDS outage & ADS 401 open"
---

## Executive Summary

- **For astronomers:** `WISEA J081452.91+340029.1` (`DESI TARGETID 39632960101548185`, `SDSS eBOSS 9358-57749-0405`, ICRS `123.72049673, +34.00803513 deg`) is a passive foreground galaxy at `z = 0.648720 +/- 0.000067` (independently confirmed by SDSS eBOSS at `0.649030 +/- 0.000271`, `sigma_v = 257.33 +/- 20.33 km/s`, `Dn4000 = 1.7496 +/- 0.0412`) showing two persistent superposed background emission-line patterns consistent with `z_A = 0.76978` (`[O III] 5007` at `8863.47 A`, `S/N = 8.13`; `[O II] 8.91`; `Hbeta 4.17`) and `z_B = 0.79608` (`[O III] 5007` at `8995.21 A`, `S/N = 6.99`; `[O II] 3.68`; `Hbeta 3.31`; velocity separation `4,423.2 km/s`). Both principal `5007` peaks appear at `>= 2.0s` in **`5/5` DESI observing groups** (`2021-02-09` through `2021-03-10`, `14,226.9 s`) and positive in **`14/14` individual exposures** (Feb/Mar splits `5.55/5.97` for A and `4.81/5.11` for B; leave-one-exposure-out minima `7.532` and `6.356`), exceed all `62` matched DESI sky fibers (`max 2.32/2.81`) and `100` matched DESI comparison galaxies (`max 2.28/3.87`), and remain `>= 5s` across Redrock, FastSpecFit, and direct-continuum empirical-MAD calibrations (`A: 8.13 / 8.18 / 8.08`; `B: 6.75 / 6.70 / 5.32`). Independent **SDSS eBOSS** spectroscopy supports the `8995.21 A` wavelength at `S/N = 3.95`, exceeding all `91` usable Plate 9358 sky fibers (`max 1.66`) and `156` comparison galaxies (`max 2.84`). Healthy adjacent DESI sky fiber `747` (`FIBERSTATUS = 0`) measures `0.66s / 0.37s`, whereas dead fiber `745` (`FIBERSTATUS = 512`) limits crosstalk exclusion on the 745 side. **Honest physical bounds:** System B fails a conservative 3-line cut (`B Hbeta` weakens to `2.28s` direct / `1.67s` Direct/Direct MAD); an exploratory `[O II]` doublet rival at `z = 1.41158` (`8988.16 / 8994.87 A`, `chi2 = 73.95` vs `87.27`, concentrated in March) survives against `[O III] 5007`; SDSS `8995 A` flux is `3.57x` DESI (`2.81s` tension, dropping to `2.68s` if the single `8994.98 A` pixel is omitted); **gravitational lensing stays strictly `E1`** (unresolved predicted SIS Einstein radii `0.247"` and `0.291"` in ground-based Legacy DR10/SDSS imaging; `0` confirmed lensed planes; `benchmark_beaten = null`); and CDS SIMBAD/VizieR (unreachable outage) plus authenticated NASA ADS (`HTTP 401`) remain explicitly open pending refresh. Audited across 11 rounds and certified by **`GPT-6.3 Astra (max)` R11 (`A · E2 · [OBJ]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Looking through a massive elliptical galaxy 6 billion light-years away (`z = 0.649`), two separate sky surveys (DESI and SDSS eBOSS) pick up repeating narrow glowing-gas spikes coming from behind it. The pattern fits two background star-forming galaxies stacked along the exact same line of sight at `z = 0.770` and `z = 0.796`, appearing consistently across five separate nights and 14 individual exposures while beating hundreds of matched sky and galaxy controls. Because ground-based images blur out the sub-arcsecond core and a single-window `[O II]` alternative at `z = 1.41` still survives for the redder line, sharper space/adaptive-optics imaging and spatially resolved spectroscopy are needed to confirm whether this is a rare double-source-plane gravitational lens or an unlensed alignment.

## Key Certified Measurements (`GPT-6.3 Astra max` R11)

| Feature / Control | Obs. A / Sample | DESI RR S/N | FastSpec / Direct / Emp. MAD | SDSS eBOSS / Control Result |
|---|---:|---:|---:|---|
| **Foreground (`z = 0.64872`)** | `Dn4000 = 1.750` | `Ca H -8.24` | `sigma_v = 257.33 +/- 20.33 km/s` | eBOSS `z = 0.64903` (`dz/(1+z) = 0.000188`) |
| **A `[O II]` / `Hbeta`** | `6598.6 / 8605.9` | `8.91 / 4.17` | `8.85/9.15/8.91` ; `4.28/5.04/2.84` | eBOSS `1.20 / 0.79` (`A 4959` sky-trough excl.) |
| **A `[O III] 5007`** | `8863.47 A` | **`8.13`** | `8.18 / 8.08 / 8.13` | `5/5` nights, `14/14` exps, LOO min `7.532`; eBOSS `1.27` |
| **B `[O II]` / `Hbeta`** | `6696.7 / 8733.8` | `3.68 / 3.31` | `4.16/4.01/3.36` ; `2.85/2.28/2.75` | Fails conservative 3-line cut (`B Hbeta` `1.67` Dir/Dir) |
| **B `[O III] 5007`** | `8995.21 A` | **`6.99`** | `6.94 / 6.63 / 6.75` (`5.32` Dir/Dir) | `5/5` nights, `14/14` exps, LOO min `6.356`; **eBOSS `3.95`** |
| **Matched Controls** | `62` / `100` DESI | `<= 2.32 / 2.81` | DESI gal max `2.28 / 3.87` | SDSS Plate 9358: `91` sky `<= 1.66`, `156` gal `<= 2.84` |
| **Rivals & Lensing** | `z = 1.4116 [O II]` | `chi2 = 73.95` | vs `87.27` (`5007`); `3.57x` eBOSS flux | **Lensing `E1`** (SIS `0.247"/0.291"` unres.; `0` planes) |

## Prior Work, Provenance & Offline Reproducibility

- **Gate V0 Scope (`UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`):** Zero hits across `4/4` official DESI/SDSS FITS strong-lensing VACs (`7,981` rows), `3/3` Zenodo archives, `9/9` full-text scanned arXiv papers, NED, and SkyDex (`llms.txt` & open PRs rechecked `2026-12-28 14:58 UTC`). CDS SIMBAD/VizieR (`HTTP 404/503` outage) and authenticated NASA ADS (`HTTP 401`) remain explicitly open pending post-outage refresh. Confirmed DSPL systems cited (`Jackpot J0946+1006`, `Eye of Horus`, `AGEL150745+052256`, `AGEL035346-170639`) are **not** beaten (`benchmark_beaten = null`).
- **Most Discriminating Follow-Up (`E3` Path):** Spatially resolved IFU spectroscopy (`6596-6602`, `6694-6700`, `8606`, `8734`, `8779`, `8863`, `8909`, `8988-8998 A`) + high-resolution space/AO imaging to test the `8995 A` `[O II]` rival, the `3.57x` eBOSS/DESI flux tension, and possible multiple images.
- **Permanent Zenodo Archive (`v1.0.0`, `23`-payload sealed `bundle_p2_j0814_triple_z_v11/` + verbatim `ASTRA_AUDIT_R1-R11.md`):** [10.5281/zenodo.25720709](https://doi.org/10.5281/zenodo.25720709)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435`):** [https://github.com/Belzedar94/wisea-j0814-3400-candidate-triple-redshift-alignment/releases/tag/v1.0.0](https://github.com/Belzedar94/wisea-j0814-3400-candidate-triple-redshift-alignment/releases/tag/v1.0.0)
