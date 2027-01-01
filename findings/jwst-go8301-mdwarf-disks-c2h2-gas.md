---
id: jwst-go8301-mdwarf-disks-c2h2-gas
name: "JWST GO 8301: 13.75 um Acetylene (C2H2) Gas & Amorphous Silicates in Three Young M5 Disks and F1000W Contaminant Audit"
short_description: "JWST GO 8301 MIRI LRS detects 13.75 um C2H2 gas & silicates in 3 M5 disks plus F1000W contaminant audit"
subtitle: "S . E2 . [PHYS] | 44%, 26%, 21% C2H2 peaks in both nods vs 23 controls (9 red) + Obs 016 mismatch | Certified"
claim: "JWST GO 8301 MIRI LRS spectra show a narrow emission band at 13.75 um, best identified as acetylene (C2H2) gas, together with amorphous silicate dust, in three young M5 disk stars: RECX 16 (DENIS J084409.1-783345), Gaia DR2 5480730048994706816, and Gaia DR2 4936999799344230400. The band peaks 44, 26 and 21% above the continuum (free-Gaussian peaks +43.6 +/- 2.0%, +25.9 +/- 2.4%, +21.3 +/- 3.0%; centers 13.747-13.755 +/- 0.010 um matching the 13.74 +/- 0.01 um P750L calibration; narrow, and slightly broader than the instrument in RECX 16 at FWHM 0.100 vs 0.069-0.076 um), appears in both nods of each star, follows the stellar spatial profile across positive and negative 2D s2d traces (excluding a single bad detector column per Barber et al. 2026), and is absent from 23 comparison objects, 9 of them red up to F13.3/F7 = 212 (5.8-18.4 sigma above red-control baseline; exact 2-sided MWU p = 0.00909 vs 9 red, 0.00294 vs 14 blue/cool, 0.00077 vs all 23). Companion F1000W target-acquisition imaging and unsubtracted sky-PAH spectra also reveal an in-flight Phase 2 targeting mismatch on Obs 016 (1.473 arcsec TA offset onto Cygnus star Gaia DR3 2074960277660403456) and decompose all 11 real Sgro & Song (2021) targets into 4 primary warm disks, 1 bound-companion warm-disk candidate (GDR2 5202 at 1.89 arcsec, E1), 1 star with no W3 discrepancy, and 5/11 (45.5%) AllWISE W3 false positives (4 Galactic PAH cirrus fields + 1 resolved background spiral galaxy behind LP 859-66). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (24/24 tamper PASS, 15/15 bit-exact cold replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v3; single-visit LRS R~190 spectra, MIRI MRS is the natural next step)."
claim_type: detection
status: confirmed
known_host: true
kind: circumstellar-disk-spectroscopy
uat:
  - "Protoplanetary disks"
  - "Circumstellar disks"
  - "Circumstellar gas"
  - "M dwarf stars"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go8301-mdwarf-disks-c2h2-gas"
coords:
  ra_deg: 131.037101
  dec_deg: -78.562541
identifiers:
  - "RECX 16"
  - "DENIS J084409.1-783345"
  - "Gaia DR2 5480730048994706816"
  - "Gaia DR2 4936999799344230400"
  - "JWST GO 8301"
images:
  figure: findings/assets/jwst-go8301-mdwarf-disks-c2h2-gas/fig4_c2h2_acetylene_calibration_and_controls.webp
  crosshair: false
  scale_label: "JWST GO 8301 MIRI LRS: 13.75 um C2H2 Acetylene Gas Band Across 3 Young M5 Disks vs 23 Controls (9 Red)"
  cutout_label: "C2H2 Calibration & 23 Controls, F1000W Contaminants & Sky PAH, Amorphous Silicate Fits, and 12-Target Population Audit"
  cutouts:
    - src: findings/assets/jwst-go8301-mdwarf-disks-c2h2-gas/fig4_c2h2_acetylene_calibration_and_controls.webp
      label: "Fig 4: 13.75 um C2H2 emission in RECX 16, GDR2 5480, and GDR2 4936, P750L wavelength calibration, and 23 negative controls (9 red)"
    - src: findings/assets/jwst-go8301-mdwarf-disks-c2h2-gas/fig2_f1000w_contaminants_and_sky_pah.webp
      label: "Fig 2: F1000W TA imaging (Obs 016 1.473 arcsec mismatch, GDR2 5202 1.89 arcsec companion, LP 859-66 spiral galaxy) and 11.3 um sky PAH"
    - src: findings/assets/jwst-go8301-mdwarf-disks-c2h2-gas/fig3_four_disk_amorphous_silicates.webp
      label: "Fig 3: 10 um amorphous silicate dust fits across all four primary warm disks in L3, Nod 1, and Nod 2"
    - src: findings/assets/jwst-go8301-mdwarf-disks-c2h2-gas/fig1_allwise_vs_jwst_population.webp
      label: "Fig 1: Complete 12-target AllWISE W3 vs JWST MIRI LRS decomposition and frozen 2027 proprietary predictions"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R3 OPUS_CERTIFIED_P2_EUREKA; single-visit MIRI LRS, MRS next step"
  - label: c2h2 13.75 um band
    value: "44%, 26%, 21% peaks (both nods)"
    dim: "RECX 16 (18.4s), GDR2 5480 (8.8s), GDR2 4936 (5.8s) vs 9 red + 14 blue/cool controls"
  - label: bad-pixel & wavecal
    value: "PSF-shaped (3 traces) | 13.74 +/- 0.01 um"
    dim: "Rejects 1-column bad pixel (Barber+2026); p = 0.00077 vs all 23 distinct controls"
  - label: f1000w & sky-pah audit
    value: "Obs 016 1.473 arcsec mismatch | 5/11 W3 FPs"
    dim: "4 PAH cirrus fields + 1 spiral galaxy (LP 859-66) + GDR2 5202 companion (E1); 24/24 PASS"
---

## Executive Summary

- **For astronomers:** Using all 12 public JWST Cycle 4 GO 8301 observations (PI Prof. Inseok Song, Co-I Dr. Lauren Alexa Sgro; MIRI LRS `L3`/`L2b`/`s2d`, `F1000W` target-acquisition imaging, and unsubtracted sky-PAH rate frames) together with 23 unmodified `CAL_VER=3.0.0 / jwst_1584.pmap` MAST LRS calibration and comparison spectra, we report a zero-network, offline-reproducible analysis (`bundle_p2_v3/` plus `ERRATUM_2027-01-01.md`):
  1. **Certified Finding (`S . E2 . [PHYS]`):** JWST GO 8301 MIRI LRS spectra show a narrow emission band at `13.75 um`, best identified as acetylene (`C2H2`) gas, together with amorphous silicate dust, in three young M5 disk stars: **`RECX 16`** (`DENIS J084409.1-783345`), **`Gaia DR2 5480730048994706816`**, and **`Gaia DR2 4936999799344230400`**. Free-center Gaussian peaks reach **`+43.6 +/- 2.0%`** (`Nod 1 +44.7%`, `Nod 2 +45.5%`), **`+25.9 +/- 2.4%`** (`+23.2%`, `+30.0%`), and **`+21.3 +/- 3.0%`** (`+15.8%`, `+25.7%`), at centers `13.747-13.755 +/- 0.010 um` (matching the `13.74 +/- 0.01 um` `P750L` wavelength scale anchored on `HH211 Knot F`, `SMP LMC 058`, and two visits of `HD 76534`, with `R ~ 190` instrumental width `0.064-0.073 um`). The band is narrow (and slightly broader than the instrument in `RECX 16` at `FWHM = 0.100 +/- 0.006 um`, vs `0.076` and `0.069 um` in `5480` and `4936`), appears in both nods, follows the stellar spatial profile across positive and negative 2D `s2d` traces (rejecting a single bad detector column per Barber et al. 2026, `arXiv:2607.15521`: star-shaped `chi2 = 50/42/98` vs single-column `1463/483/439`), and is absent from **23 distinct comparison objects**, **9 of them red** up to `F13.3/F7 = 212` (`18.4`, `8.8`, and `5.8 sigma` above the `+2.38 +/- 1.06%` red-control baseline; exact two-sided MWU `p = 0.00909` vs 9 red, `p = 0.00294` vs 14 blue/cool, `p = 0.00077` vs all 23, verified across the matched filter and 4 distinct wavelength windows). All three M5 disks also show `10 um` amorphous silicate emission in `L3`, `Nod 1`, and `Nod 2` (pyroxene-rich in `RECX 16`, consistent with Sicilia-Aguilar et al. 2009), establishing them as acetylene-bearing gas-and-dust disks and spectroscopically corroborating the natural-disk conclusions of Javier Aparicio and Owen Colegrove for `5480` and `4936`.
  2. **`F1000W` & Sky-PAH Decomposition of All 12 Public Targets:** Constant `LRS/F1000W` (`1.272-1.343`, `1.29%` scatter) rules out slit loss. On **`Obs 016`**, `F1000W` astrometry reveals a **`1.473 arcsec`** TA offset (vs `<= 0.191 arcsec` on all other 11 targets), showing APT Phase 2 pointed to Cygnus star `Gaia DR3 2074960277660403456` (`b = +5.3 deg`) with the proper motion and parallax of southern Sgro & Song target `Gaia DR2 2315189034144182400` (`b = -80.4 deg`). Across the 11 real Sgro & Song (2021) targets, we resolve `4/11` primary warm disks (`4/4` Table 1 Primary), `1/11` bound-companion warm-disk candidate (`GDR2 5202` `1.89 arcsec` companion, `~2.80x` `10 um` excess, `E1`), `1/11` no `W3` discrepancy (`UCAC4 400`, `W4` untested), and **`5/11` (`45.5%`, 95% CI `16.7-76.6%`) `AllWISE W3` false positives** (`4` Galactic PAH cirrus fields + `1` resolved background spiral galaxy behind `LP 859-66` at `4.04 arcsec` in 2010; `1/6` in Table 1 Primary vs `4/5` in Table 2 Secondary).
  3. **2027 Proprietary Release Predictions & `E1` Scope:** Among the 8 proprietary 2027 observations (`o007` and `o019` share identical Phase 2 coordinates), **`o006`, `o008`, and `o013`** are the **3 fully blind test targets** (all predicted contaminated or bare by the post-hoc archival screen `E(B-V) > 0.25 OR w3rchi2 > 1.5`), while `o009` is an informed real-disk prediction (already flagged as a dipper on SkyDex). The `13.75 um` band seen in `Cha 1107-7626` (where Flagg et al. 2025 reported `CH4`/`C2H4` and no `C2H2`), the `~2%` `7.7 um` bump, the `1.7%` `10.53 um` feature in `4936` (`~1%` method floor), and the `GDR2 5202` companion disk stay at **`E1`**. Each GO 8301 target has a single MIRI LRS visit (`R ~ 190`), so MIRI MRS spectroscopy is the natural next step.
- **Plain-language summary:** NASA's James Webb Space Telescope observed a dozen nearby red-dwarf stars selected from an archival catalog of warm dusty debris disks (including two stars previously audited as Dyson-sphere candidates and explained as young dust disks by Javier Aparicio and Owen Colegrove). Analyzing the public JWST Cycle 4 GO 8301 spectra and acquisition images, we find a sharp narrow emission spike at `13.75 um` - matching acetylene (`C2H2`) gas - alongside warm silicate dust in all three young M5 disk stars (`RECX 16`, `Gaia DR2 5480`, and `Gaia DR2 4936`). The spike shows up cleanly in both telescope nod positions, tracks each star's spatial image (ruling out a bad detector pixel), and does not appear in `23` comparison stars and red control objects. The acquisition images and sky spectra also uncover a pointing mismatch on Observation `016` (which targeted a star in Cygnus instead of a southern star) and directly reveal why five of the eleven real catalog stars looked bright in wide-beam `AllWISE` maps: four sit in glowing Galactic cirrus clouds and one sits right beside a background spiral galaxy.

## Summary of the Three Acetylene-Bearing M5 Disks (`bundle_p2_v3` + `ERRATUM_2027-01-01.md`)

| Star | Gaussian Peak (%) | Nods 1 / 2 (%) | Center (`um`, sys `+/- 0.01`) | `FWHM` (`um`) | `F_line` (`10^-18 W/m^2`) | Significance vs 9 Red Controls | 2D PSF vs 1-Column `chi2` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`RECX 16`** | **`+43.6 +/- 2.0`** | `+44.7 / +45.5` | `13.748 +/- 0.010` | `0.100 +/- 0.006` | `5.73 +/- 0.40` | **`18.4 sigma`** | `50` vs `1463` |
| **`GDR2 5480`** | **`+25.9 +/- 2.4`** | `+23.2 / +30.0` | `13.755 +/- 0.010` | `0.076 +/- 0.009` | `3.08 +/- 0.41` | **`8.8 sigma`** | `42` vs `483` |
| **`GDR2 4936`** | **`+21.3 +/- 3.0`** | `+15.8 / +25.7` | `13.747 +/- 0.010` | `0.069 +/- 0.012` | `1.67 +/- 0.33` | **`5.8 sigma`** | `98` vs `439` |
| `UCAC2 2201` (K6 null) | `null (+0.95% MF)` | `+0.55 / +1.63` | `--` | `--` | `--` | `null` | `no band` |

## Prior Work, Erratum & Offline Reproducibility

- **Program & Literature Credits:** JWST Cycle 4 GO 8301 (PI **Prof. Inseok Song**, Co-I **Dr. Lauren Alexa Sgro**); Sgro & Song (2021, *MNRAS* 508, 3084); Sicilia-Aguilar et al. (2009, *ApJ* 701, 1188, `arXiv:0906.3365`); Pascucci et al. (2009, *ApJ* 696, 143, `arXiv:0810.2552`); Arabhavi et al. (2025, `arXiv:2506.02748`); Long et al. (2025, `arXiv:2412.05535`); Flagg et al. (2025, *ApJ* 986, 200, `arXiv:2505.13714`); Barber et al. (2026, `arXiv:2607.15521`); Kennedy & Wyatt (2012, *MNRAS* 426, 91); Javier Aparicio (`findings/gaia-dr4-100pc-dyson-audit-dippers.md`); Owen Colegrove (`findings/followups/gaia-dr4-dyson-audit-2026/the-eight-open-stars.md`).
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v3/` in both Zenodo and GitHub `v1.0.0`, recording the Barber et al. (2026) bad-pixel 2D profile proof and all seven Opus R3 Section 4 clarifications.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-01.md` + verbatim R1-R3 audits):** [10.5281/zenodo.25878965](https://doi.org/10.5281/zenodo.25878965)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `06adfd8c9f71882f8e07d72626e016e3f703cc6957039d7ff6d99c1b2831d6d3`):** [https://github.com/Belzedar94/jwst-go8301-mdwarf-disks-c2h2-gas/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go8301-mdwarf-disks-c2h2-gas/releases/tag/v1.0.0)
