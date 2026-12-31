---
id: rxcj0032-z919-jwst-lensed-galaxy
name: "RXCJ0032-z9.19: Two JWST Spectroscopic Sightlines at z = 9.1915 and z = 9.1930 Behind RXC J0032.1+1808 Favoring a Strongly Lensed Galaxy Pair"
short_description: "Two JWST z=9.1915 & z=9.1930 sightlines behind RXC J0032.1+1808 favoring a strongly lensed galaxy pair"
subtitle: "S . E2 . [OBJ] (GO 12581 G395M+PRISM [O III] 5008 9.7s & 8.6s cal, 0 extra dropouts across 4 RELICS models; Image C B . E1) | Certified"
claim: "From public JWST Cycle 5 GO 12581 NIRSpec/MSA spectroscopy (VENUS, PI Seiji Fujimoto; G395M/F290LP and CLEAR/PRISM; automated ungraded extractions in DAWN JWST Archive venus-rj0032-v4 with blank z and grade -1), Cycle 4 GO 6882 10-band NIRCam mosaics (VENUS, PI Seiji Fujimoto), Cycle 3 PID 5594 SLICE imaging (PI Guillaume Mahler), and MAST HLSP RELICS v2 lens models (Acebron+2020), we report two persistent spectroscopic sources at z_G395M = 9.19145 +/- 0.00039 (Image A, s000005261, RA 8.0365414 deg, Dec +18.1360607 deg, [O III] 5008 9.7 sigma calibrated / 13.3 sigma formal, 4960 5.2 sigma, H-beta 3.0 sigma, m_F150W = 27.66 AB) and z_G395M = 9.19300 +/- 0.00043 (Image B, s000004957, RA 8.0454327 deg, Dec +18.1337053 deg, [O III] 5008 8.6 sigma calibrated / 11.9 sigma formal, PRISM break at 1.232 um with +15.3 sigma step, deblended m_F150W = 27.80 AB) behind galaxy cluster RXC J0032.1+1808 (z_lens = 0.3956), with 0/94 spectroscopic negative false positives, 2/2 positive controls recovered, and 0/40 NIRCam blank-sky false positives. No earlier published redshift was found across DJA, SkyDex, arXiv, Zenodo, Europe PMC, Crossref, or SIMBAD as of 2026-12-31 UTC, and no first or census claim is made. Native-pixel counter-image searches in Box_A (r <= 9.5 arcsec) and Box_B (r <= 7.5 arcsec, r_excl = 0.20 arcsec) find 0 extra dropouts; 500 extended Image-A-shaped fakes (0.0946 x 0.0310 arcsec) per model per box yield P(0 extra | two separate galaxies) = 0.0000 to 0.0143 (95% upper limits <= 0.0256) across zitrin-nfw, zitrin-ltm-gauss, glafic, and lenstool, favoring one multiply-imaged lensed galaxy over two separate galaxies (under equal-treatment inter-model scatter, lenstool gives 0.22 inside 9.5 arcsec and 0.035 [0.023, 0.050] in a wider 10.5 arcsec search where only Image A survives). Image C (RA 8.062111 deg, Dec +18.130033 deg, m_F150W = 27.82 AB) is scoped strictly as a B . E1 . [OBJ] photometric third-image candidate pending NIRSpec. Open tensions (A/B 8-band color chi2 = 22.65/7 with position-bootstrap 95% empirical range 0.5 to 17.5%, EW ratio 2.25 +/- 0.50, dv = +45.7 +/- 17.1 km/s, B PRISM-vs-G395M 3.5 sigma flux difference, and RELICS one-galaxy misses of 0.31 to 8.18 arcsec) remain unresolved; common-source and C-image confirmation await public JWST VENUS lens models and NIRSpec spectroscopy of C. Audited across 5 rounds (GPT-6.3 Astra R1-R2; certified by Claude Opus 5.6 xhigh R3 at S . E2 . [OBJ], VERDICT: OPUS_CERTIFIED_P2_EUREKA; 9/9 byte-identical dual cold replays, 24/24 tamper probes)."
claim_type: detection
status: candidate
known_host: false
kind: strongly-lensed-highz-galaxy
uat:
  - "High-redshift galaxies"
  - "Strong gravitational lensing"
  - "Galaxy clusters"
  - "Reionization"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-31"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/rxcj0032-z919-jwst-lensed-galaxy"
coords:
  ra_deg: 8.0365414
  dec_deg: 18.1360607
identifiers:
  - "RXCJ0032-z9.19"
  - "RXC J0032.1+1808"
  - "jw12581-o007 s000005261"
  - "jw12581-o007 s000004957"
images:
  figure: findings/assets/rxcj0032-z919-jwst-lensed-galaxy/fig1_spectroscopy_2d_1d.webp
  crosshair: false
  scale_label: "RXCJ0032-z9.19 Behind RXC J0032.1+1808: JWST GO 12581 Spectroscopy, 10-Band NIRCam SEDs, 4-Model Lensing & Counter-Image Null"
  cutout_label: "G395M/PRISM 2D+1D Spectra, 10-Band + SLICE SEDs, 4-Model RELICS Geometry & Controls, and Native Box_A/Box_B Injection Completeness"
  cutouts:
    - src: findings/assets/rxcj0032-z919-jwst-lensed-galaxy/fig1_spectroscopy_2d_1d.webp
      label: "Fig 1: JWST GO 12581 G395M and PRISM 2D/1D spectra of Image A (z = 9.19145) and Image B (z = 9.19300) with calibrated uncertainties and 2D nod checks"
    - src: findings/assets/rxcj0032-z919-jwst-lensed-galaxy/fig2_nircam_10band_sed_and_rivals.webp
      label: "Fig 2: GO 6882 10-band NIRCam and PID 5594 SLICE cutouts and SEDs for Images A, B (deblended from SE foreground neighbor), and candidate C"
    - src: findings/assets/rxcj0032-z919-jwst-lensed-galaxy/fig3_lensing_geometry_and_controls.webp
      label: "Fig 3: Four RELICS v2 lens models (zitrin-nfw, zitrin-ltm-gauss, glafic, lenstool), opposite-parity roots, and spectroscopic/photometric control cohorts"
    - src: findings/assets/rxcj0032-z919-jwst-lensed-galaxy/fig4_counterimage_search_and_injections.webp
      label: "Fig 4: Native-pixel Box_A and Box_B counter-image search (r_excl = 0.20 arcsec, 0 extra dropouts) and 500-fake extended-source injection completeness"
summary_rows:
  - label: certified grade
    value: "S . E2 . [OBJ] (R3 Certified)"
    dim: "Two sightlines & one-lensed-galaxy favorability at S . E2; Image C scoped B . E1; common source not yet E3 confirmed"
  - label: spectroscopy
    value: "z = 9.19145 & 9.19300"
    dim: "[O III] 5008 9.7s & 8.6s cal (13.3s & 11.9s formal), B PRISM break +15.3s; 0/94 neg controls, 2/2 pos"
  - label: lensing & fakes
    value: "0 extra; P <= 0.0143 (4/4)"
    dim: "Native Box_A/Box_B r_excl=0.20 arcsec + 500 extended fakes/model; wider 10.5 arcsec lenstool P=0.035"
  - label: open tensions
    value: "Color, EW, dv, Model Scatter"
    dim: "A/B chi2=22.65/7 (boot 0.5-17.5%), EW 2.25x, dv +45.7 km/s, B PRISM/G395M 3.5s, misses 0.31-8.18 arcsec"
---

## Executive Summary

- **For astronomers:** From public **JWST Cycle 5 `GO 12581` NIRSpec/MSA** (`VENUS`, PI Seiji Fujimoto; `G395M/F290LP` and `CLEAR/PRISM`; automated ungraded extractions hosted on DAWN JWST Archive `venus-rj0032-v4` with blank `z` and `grade = -1`), **Cycle 4 `GO 6882` 10-band NIRCam** (`VENUS`, PI Seiji Fujimoto), **Cycle 3 `PID 5594` SLICE** (PI Guillaume Mahler), and **MAST HLSP RELICS v2** lens models (Acebron+2020; Cerny+2018; Coe+2019), we verify two persistent opposite-parity spectroscopic sources at **`z = 9.19145 +/- 0.00039` (Image A, `s000005261`)** and **`z = 9.19300 +/- 0.00043` (Image B, `s000004957`)** behind `RXC J0032.1+1808` (`z_lens = 0.3956`), with `0/94` spectroscopic negative false positives, `2/2` in-mask positive controls recovered, and `0/40` NIRCam blank-sky false positives. No earlier published redshift was found across DJA, SkyDex (`dexes-org/skydex` index and PRs through `#6064`), arXiv, Zenodo, Europe PMC, Crossref, or SIMBAD as of `2026-12-31 UTC` (no "first" or census claim is made). Native-pixel 7-band searches in `Box_A` (`r <= 9.5"`) and `Box_B` (`r <= 7.5"`, `r_excl = 0.20"`) recover A and B with **`0` extra dropouts**. Across all four RELICS v2 models (`zitrin-nfw`, `zitrin-ltm-gauss`, `glafic`, `lenstool`), `500` self-consistent extended Image-A-shaped fakes (`0.0946" x 0.0310"`, verified invariant at `0.098" x 0.041"`) per model per box give `P(0 extra | two separate galaxies) = 0.0000 to 0.0143` (`95%` upper limits `<= 0.0256`), favoring one strongly lensed galaxy over two separate galaxies. Under equal-treatment inter-model scatter, `zitrin-nfw` (`0.009`), `zitrin-ltm-gauss` (`0.017`), and `glafic` (`0.016`) stay low while `lenstool` rises to `0.22` inside `9.5"`; a wider `10.5"` search around the `lenstool` prediction in live `GO 6882` mosaics recovers only Image A (`P = 0.035 [0.023, 0.050]`). **Image C (`RA 8.062111`, `Dec +18.130033`)** is strictly scoped as a **`B . E1 . [OBJ]`** photometric third-image candidate pending NIRSpec. Open tensions (A/B color `chi2 = 22.65/7` with `40`-position bootstrap 95% empirical range `0.5% to 17.5%`, `EW_0` ratio `2.25 +/- 0.50`, `dv = +45.7 +/- 17.1 km/s`, Image B PRISM-vs-G395M `3.5 sigma` flux difference, slit `s000003927` overlap caveat on A, and one-galaxy lens misses of `0.31"` to `8.18"`) are kept explicitly beside the claim. Two nearby objects are ruled out at `z ~ 9.2`: the second `Box_C` survivor (`8.063375, +18.133893`, `2.5"` from `zitrin-ltm-gauss` C) fails the 10-band dropout gate (`dBIC = -6.0`), and the `3.96"` red source south of B (`8.045468, +18.132605`, the `23.9 nJy` stability-table object) is detected blueward at `6.7 sigma` (`F090W`) and `4.4 sigma` (`F115W`). Public JWST-based VENUS lens models and a NIRSpec spectrum of Image C will provide the decisive external `E3` tests. Independently audited across 5 rounds (`GPT-6.3 Astra max` R1-R2; certified by `Claude Opus 5.6 xhigh` R3 at **`S . E2 . [OBJ]`**, `VERDICT: OPUS_CERTIFIED_P2_EUREKA`; `9/9` byte-identical dual cold replays, `24/24` tamper probes).
- **Plain-language summary:** Looking through the massive foreground galaxy cluster `RXC J0032.1+1808`, the James Webb Space Telescope captured two distinct spots of light showing the exact same oxygen-and-hydrogen signature from just ~530 million years after the Big Bang (`z = 9.1915` and `z = 9.1930`), confirmed across two separate JWST cameras taken a year apart. Because the foreground cluster bends light like a giant cosmic magnifying glass, two independent galaxies at that distance would almost always produce extra mirror images nearby, yet deep pixel-level searches across four independent lens models find zero extra images (`<= 1.4%` chance if they were separate galaxies). The data therefore favor a single strongly lensed early galaxy seen twice (with a third photometric candidate awaiting spectroscopy), while transparently noting remaining color, line-strength, and lens-model tensions that upcoming JWST VENUS lens models will decisively test.

## Certified Spectroscopy, Photometry & Four-Model Lensing Summary

| Component / Test | Measurement | Scope / Open Caveat |
|---|---|---|
| **Image A (`s000005261`, `+`)** | `z_G395M = 9.19145 +/- 0.00039`, `[O III] 5008` `9.7s` cal (`13.3s` form), `m_F150W = 27.66` | `4960` `5.2s`, `H-beta` `3.0s`, `dBIC_cal = +100.9`; slit `s000003927` overlap caveat at `3.77 um` |
| **Image B (`s000004957`, `-`)** | `z_G395M = 9.19300 +/- 0.00043`, `[O III] 5008` `8.6s` cal (`11.9s` form), `m_F150W = 27.80` | `PRISM` break `1.232 um` (`+15.3s`); `3.5s` PRISM-vs-G395M flux tension; SE neighbor at `0.342"` |
| **Image C Candidate (`+`)** | `m_F150W = 27.82 AB`, `8/8` red bands `>= 6.6s`, SLICE `+16.9s / +12.9s` | Scoped strictly `B . E1 . [OBJ]` (photometry only, pending NIRSpec) |
| **Two-Galaxy Extra-Image Null** | `0` extra dropouts in native `Box_A`/`Box_B` (`r_excl = 0.20"`) | `P(0 extra | 2 gal) = 0.0000-0.0143` across 4 RELICS models; wider `10.5"` `lenstool` `P = 0.035` |
| **Open A/B & Model Tensions** | `chi2_color = 22.65/7` (boot `0.5-17.5%`), `EW 2.25x`, `dv +45.7 km/s` | RELICS one-galaxy misses `0.31"-8.18"`; decisive test awaits JWST VENUS lens models |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Public **JWST `GO 12581` & `GO 6882`** (VENUS, PI Seiji Fujimoto), **JWST `PID 5594`** (SLICE, PI Guillaume Mahler), **DAWN JWST Archive (`venus-rj0032-v4`)**, and **MAST HLSP RELICS v2** (Acebron+2020; Cerny+2018; Coe+2019).
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v3/` + verbatim R1-R5 audits):** [10.5281/zenodo.25840948](https://doi.org/10.5281/zenodo.25840948)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `157d8aba82767bf53f331a6b9c28f7c712f7ce18e76923ec20438d4ea70fc867`):** [https://github.com/Belzedar94/rxcj0032-z919-jwst-lensed-galaxy/releases/tag/v1.0.0](https://github.com/Belzedar94/rxcj0032-z919-jwst-lensed-galaxy/releases/tag/v1.0.0)
