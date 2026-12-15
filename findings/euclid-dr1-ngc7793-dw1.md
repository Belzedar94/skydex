---
id: euclid-dr1-ngc7793-dw1
name: "NGC 7793-Euclid-dw1 (Euclid J235119.2-323209): Three-Facility Discovery of a Space-Resolved Local Volume Dwarf Candidate Near NGC 7793"
short_description: "Space-resolved Local Volume dwarf candidate near NGC 7793 in Euclid DR1, DECam DR10, and KiDS DR5 (Z = 16.75)"
subtitle: "Euclid DR1 (0.10\"/px, FWHM 0.198\" vs 0.197\" stars, TS = 406.7) + DECam DR10 invvar + ESO KiDS DR5 · Cross-model certified A · E2 · [OBJ] (conditional S · E1)"
claim: "Identifies and verifies NGC 7793-Euclid-dw1 (Euclid J235119.2-323209; J2000 RA = 357.829674 deg, Dec = -32.535698 deg; 1.3716 deg West of NGC 7793, R_proj = 86.9 kpc at 3.631 Mpc in the Sculptor Group) as a compact space-resolved stellar overdensity coinciding with diffuse low-surface-brightness emission across three independent facilities: ESA Euclid DR1 (VIS+Y+J+H), CTIO 4m DECam Legacy Surveys DR10 (1,200 px griz + invvar weight cubes), and ESO 2.6m VST KiDS DR5 (u,g,r,i1,i2 science FITS). Prior automated extended-light counterparts exist in Legacy Surveys DR10 Tractor (brick 3577m325, objid 2715, EXP, 0.465 arcsec, shape_r = 7.939 arcsec) and KiDS DR5 (J235119.066-323208.13, 0.797 arcsec) with zero Local Volume or dwarf identification; novelty is specifically the space-resolved stellar structure and Local Volume dwarf galaxy candidate identification. Direct 9x9 raw VIS circular 2D Gaussian fits with zero morphological pre-cut yield unfiltered core median FWHM = 0.198 arcsec (N = 267) matching local MER stellar references (0.197 arcsec) versus 0.305 arcsec in the outer field (KS D = 0.5941, p = 3.73e-48). Inside r < 20 arcsec, 173 VIS shape-selected detections (net excess 149.94, local Li-Ma Z = 16.75; 92 passing RGB color cut 0.20 <= I_E - H_E <= 1.40, Z = 12.12; 112 excising 2 nearest AllWISE centroids, Z = 12.78) yield 2D exponential TS = 406.73, circularized tracer radius r_h,circ = 9.42 +/- 0.91 arcsec (165.8 pc at 3.631 Mpc), and Plummer TS = 399.33. Forward-integrated differential TRGB with 2,400 paired VIS+H artificial-star injections across target and four matched NGC 7793 outer-halo azimuths (N_RGB = 1,008, dBIC = +41.12) gives conditional median d = 3.61 Mpc (16-84%: 3.28-3.86 Mpc, 7.75% >= 4 Mpc at LVDB 27.80; 3.40 Mpc, 1.50% >= 4 Mpc at NIR Cepheid 27.66) and M_V = -8.28 +/- 0.17 at 3.631 Mpc. Certified across dual independent hostile audits (Gemini 4 Neon XHigh + GPT-6.3 Astra max Round 3) as Primary A · E2 · [OBJ] and Conditional Reference Hypothesis S · E1 · [OBJ] (first < 4 Mpc satellite of NGC 7793, ~3.4 mag fainter than PGC 704814)."
claim_type: discovery
status: candidate
kind: resolved-ultrafaint-dwarf-galaxy
moving: false
hunt: nearby-ultrafaint-resolved-galaxies
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/euclid-dr1-ngc7793-dw1"
coords:
  ra_deg: 357.829674
  dec_deg: -32.535698
identifiers:
  - "NGC 7793-Euclid-dw1"
  - "Euclid J235119.2-323209"
  - "LS DR10 10000-154134-2715"
  - "KiDSDR5 J235119.066-323208.13"
images:
  figure: findings/assets/euclid-dr1-ngc7793-dw1/figure.webp
  crosshair: false
  scale_label: "72\" x 72\" multi-facility field (11.1\" = 200 pc at 3.72 Mpc): Euclid DR1 VIS+Y+H resolved RGB stars, DECam DR10 invvar, and KiDS DR5"
  cutout_label: "Three-Facility Hero Overview, 6-Panel CMD/TRGB/PSF/Photometry Diagnostics, and 40-Control VIS Contact Sheet"
  cutouts:
    - src: findings/assets/euclid-dr1-ngc7793-dw1/figure.webp
      label: "Three-facility overview: (A) DECam DR10 gri with northern zero-g-weight gap hatched (25.9%), (B) ESO VST KiDS DR5 gri, (C) Euclid DR1 VIS+Y+H color composite resolving RGB stars, and (D) Euclid VIS zoom with Gaia star (27.34\" W), 6.0\" SW knot mask, and AllWISE markers"
    - src: findings/assets/euclid-dr1-ngc7793-dw1/diagnostics.webp
      label: "6-panel forensic diagnostics: Euclid CMD (core vs 4-azimuth NGC 7793 halo vs field), forward-integrated TRGB LF, non-circular raw 9x9 VIS FWHM (0.198\" core vs 0.197\" stars vs 0.305\" field), 14-control invvar DECam + KiDS photometry, and 0/40 VIS + 0/48 MER controls"
    - src: findings/assets/euclid-dr1-ngc7793-dw1/controls.webp
      label: "Matched-tile Euclid DR1 VIS controls contact sheet (common asinh stretch): target (Z = 11.26 parity / 16.75 science) and NGC 7793 halo calibrator vs bright-star flanks (0/10, max Z = 2.13) and comparison fields (0/30, max Z = 1.81)"
summary_rows:
  - label: resolved stars
    value: "173 VIS (Z = 16.75) · FWHM 0.198\" vs 0.197\""
    dim: "92 RGB-colored (Z = 12.12) · 2D Exp TS = 406.7, r_h,circ = 9.42\" (166 pc) · NISP Y/J/H rot 1/120"
  - label: conditional trgb
    value: "d = 3.61 Mpc (27.80) · 3.40 Mpc (27.66)"
    dim: "2,400 paired VIS+H ASTs + 4-azimuth NGC 7793 halo (N = 1,008, dBIC = +41.1); 7.75% / 1.50% >= 4 Mpc"
  - label: 3-facility light
    value: "DECam 6.4/4.9/5.9s · KiDS 9.6/7.5/6.7s"
    dim: "14 invvar-clean DECam controls (>=99.3%) + real ESO KiDS FITS · M_V = -8.28 +/- 0.17 at 3.631 Mpc"
  - label: controls & audit
    value: "0/40 VIS · 0/48 MER · A · E2 (cond. S · E1)"
    dim: "Cross-model verified (Neon XHigh + GPT-6.3 Astra max R3); 74/74 SHA-256 byte-exact; Zenodo 25240276"
---

## Overview & Dual-Claim Classification

**NGC 7793-Euclid-dw1 (`Euclid J235119.2-323209`)** is a space-resolved Local Volume dwarf galaxy candidate located `1.3716 deg` West of the low-mass Sculptor Group spiral **`NGC 7793`** (`R_proj = 86.9 kpc` at `d_NGC7793 = 3.631 Mpc`). Under `DISCOVERY_CLASSIFICATION_SCALE` v1.0, this dossier is calibrated conservatively across two explicit falsifiable claims:

- **Primary Verified Claim (`A · E2 · [OBJ]`):** At J2000 `(357.829674 deg, -32.535698 deg)`, Euclid DR1 resolves a compact overdensity of predominantly point-like sources (including a strong RGB-compatible subset) coincident with diffuse low-surface-brightness light independently recovered in weight-qualified CTIO 4m DECam DR10 and ESO 2.6m VST KiDS DR5 science FITS, identifying a Local Volume dwarf galaxy candidate.
- **Conditional Reference Hypothesis (`S · E1 · [OBJ]`):** If deeper CMD imaging and spectroscopy confirm `d < 4 Mpc` and physical association with `NGC 7793`, this would be the faintest known satellite of `NGC 7793` (`M_V ~ -8.28`, roughly `3.43 mag` fainter than `PGC 704814` at `-11.71` and `4.06 mag` fainter than `ESO 349-031` at `-12.34`). Both `< 4 Mpc` distance and bound satellite membership remain explicitly conditional.

**Archival Priority & Reproducibility Links:**
- **Permanent Zenodo Archive (74 SHA-256-verified archival FITS/catalogs + offline code + dual audits):** [https://doi.org/10.5281/zenodo.25240276](https://doi.org/10.5281/zenodo.25240276)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/euclid-dr1-ngc7793-dw1](https://github.com/Belzedar94/euclid-dr1-ngc7793-dw1)

---

## Key Quantitative Evidence (100% Byte-Exact Offline Reproduction)

| Diagnostic | Verified Result |
|---|---|
| **Coordinates (J2000 MLE centroid)** | `RA = 357.829674 deg, Dec = -32.535698 deg` (`23h 51m 19.122s, -32d 32m 08.513s`) |
| **Euclid DR1 VIS Count Layers (`r < 20"` vs `32"-58"`)** | `173` VIS shape-selected (`149.94` net excess, local `Li-Ma Z = 16.75`); `156` SW-masked (`Z = 16.11`); `111` SW + `25"` Gaia star masked (`Z = 13.73`); `93` East half alone (`Z = 13.18`); `112` excising 2 nearest AllWISE (`Z = 12.78`); `96` excising all 3 AllWISE (`Z = 11.87`); **`92`** VIS + RGB color `0.20 <= (I_E - H_E)_0 <= 1.40` (`Z = 12.12`); **`68`** upper-RGB TRGB window (`Z = 11.07`) |
| **Non-Circular Raw VIS PSF FWHM (`9x9` 2D Gauss, ZERO pre-cut)** | Unfiltered Core (`N = 267`): median **`0.198"`** (`74.16% < 0.24"`) matching MER stars (`N = 5`, **`0.197"`**) vs Outer Field (`N = 318`, **`0.305"`**) and MER galaxies (`N = 273`, **`0.334"`**) -> `KS D = 0.5941, p = 3.73e-48` |
| **2D Structural MLE (Multi-Start)** | Elliptical exponential `TS = 406.73`, `r_e = 11.40" +/- 1.59"`, `eps = 0.317 +/- 0.089`, circularized **`r_h,circ = 9.42" +/- 0.91"`** (`165.8 pc` at `3.631 Mpc`); Plummer `r_h = 10.00" +/- 0.80"` (`TS = 399.33`) |
| **Raw NISP Multi-Band Alignment (`120` rotations)** | `rank 1 / 120` in `Y` (`Z = 13.84`), `J` (`13.77`), `H` (`11.71`) at `131` clean core VIS positions; remains `1 / 120` on `40` all-angle-clear positions (`Z = 8.33, 7.99, 7.63`) |
| **Paired VIS+H AST (`2,400` injections across 5 fields)** | Joint recovery at `m_in = 24.55`: **`98.3%`** (`dw1` core, scatter `0.031 mag`) and **`99.3%`** (4-field `NGC 7793` halo, scatter `0.026 mag`), declining smoothly to `53.3% / 52.1%` at `26.60` |
| **Conditional Forward-Integrated TRGB (`400` global-rescan draws)** | `dw1 = 24.56` (`dBIC = +6.60`) vs 4-azimuth `NGC 7793` halo (`N_RGB = 1,008`, `24.54`, `dBIC = +41.12`), `Delta(m-M) = +0.020` (`boot sd = 0.181`): **`3.61 Mpc`** median (`3.28-3.86 Mpc`, `7.75% >= 4 Mpc` at LVDB `27.80 +/- 0.08`); **`3.40 Mpc`** median (`3.04-3.61 Mpc`, `1.50% >= 4 Mpc` at NIR Cepheids `27.66 +/- 0.08`) |
| **Weight-Qualified DECam DR10 (`1,200 px`, `14` two-sided controls, `>=99.33%` `invvar`)** | `SNR_full = 6.42 (g), 4.89 (r), 5.93 (i), 2.30 (z)` (target-`invvar`-transferred `6.68 / 4.56 / 5.39 / 2.20`); `V_0,exp = 19.523`, `V_0_err_phot = 0.170` (`rho_gr = +0.247`), `(g - r)_0 = +0.496`. **`M_V = -8.28 +/- 0.17`** at fixed `3.631 Mpc` (`+/- 0.19` with host anchor; `-8.30 +/- 0.26` conditional at `27.82`) |
| **ESO VST KiDS DR5 Science FITS (`u,g,r,i1,i2`)** | `r = 12"` `SNR_full = 0.82 (u), 9.64 (g), 7.51 (r), 3.14 (i1), 6.72 (i2)` (transferred target masks + inner-`22"`-excluded control skies); `r`-band `120`-rot rank `1 / 120` (`Z = 5.52`) |
| **Fixed-Location Null Controls & Gaia DR4** | `0` Gaia DR4 stars inside `20"` (`G = 16.22` MW star `27.34"` W at `~1.05 kpc`); **`0 / 40`** matched-tile Euclid VIS pixel controls (`max Z = 2.13` vs target `11.26`); **`0 / 48`** distinct-tile `WM_P04` MER controls (`max TS = 8.84` vs `36.72`) |

---

## Diagnostic & Control Plates

![CMD, TRGB, Morphology, Photometry and Controls](findings/assets/euclid-dr1-ngc7793-dw1/diagnostics.webp)

![Matched-Tile Euclid VIS Controls Contact Sheet](findings/assets/euclid-dr1-ngc7793-dw1/controls.webp)

---

## Prior Counterparts, Dated Gate V0 (`2026-12-15 UTC`) & Cross-Model Certification

- **Prior Automated Detections (Disclosed):** Legacy Surveys DR10 southern Tractor brick `3577m325` contains an automated `EXP` entry (`release = 10000, brickid = 154134, objid = 2715`, `0.465"` from centroid, `shape_r = 7.939"`, `maskbits = 0`), and VizieR `II/383/kids_dr5` contains `KiDSDR5 J235119.066-323208.13` (`0.797"`, `r = 22.02`, flag `2`, discordant photo-z `0.30`). Neither carries a Local Volume or dwarf identification.
- **Dated Gate V0 (`2026-12-15 13:22 UTC`):** Zero prior resolved-dwarf or `NGC 7793` satellite identifications across `1,716` SkyDex PRs (`196` open + `1,520` closed), arXiv (including `Gatto et al. 2026`, `arXiv:2611.16025`, whose nearest Euclid DR1 dwarf `Eridanus V` is `27.88 deg` away; local ESA Euclid TAP returns `0` rows in `wide_survey` vs `9,429` in `wide_mode` within `5'`), live LVDB (`0 / 72` `d >= 2 Mpc, M_V >= -9` dwarfs assigned to `ngc_7793`), SIMBAD, NED, VizieR (`ELVES`, `SMUDGes`, `Venhola & Muller`, `PGC`, `UNGC`, `DESI V/161`), MAST CAOM, ESO ObsCore, Zenodo, and DataCite.
- **Cross-Model Independent Verification:** Passed full offline hostile re-audits (including independent raw-pixel extractions, 12,000 paired VIS+H injections, live archive checks, and byte-exact guarded cold replays) by both **Gemini 4 Neon (XHigh)** and **GPT-6.3 Astra (max)** (`Round 3 VERDICT: ASTRA_CERTIFIED_P2_EUREKA`). Both complete audit reports are archived in the Zenodo deposit and GitHub release.
