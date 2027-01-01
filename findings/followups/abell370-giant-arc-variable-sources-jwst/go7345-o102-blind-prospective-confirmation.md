---
parent: abell370-giant-arc-variable-sources-jwst
id: go7345-o102-blind-prospective-confirmation
title: "Blind Prospective Confirmation of A370-S21-K1 Peak Plateau and Three Faded Transients in JWST GO 7345 o102"
kind: follow-up
author: "David Jiménez Alba (@Belzedar94)"
date: "2027-01-01"
summary: "Scoring newly public JWST GO 7345 o102 (2025-12-31, released 2027-01-01 06:33 UTC) against our Dec 31 SHA-256-sealed blind prediction scores 8/8 on A370-S21-K1 (+8.13 sigma F277W, +5.90 sigma F200W, flat vs o101) plus S21.2 mirror null and all 3 faded 2022 transients."
repo: "https://github.com/Belzedar94/abell370-giant-arc-variable-sources-jwst"
images:
  figure: "findings/followups/abell370-giant-arc-variable-sources-jwst/assets/go7345-o102-blind-prospective-confirmation/fig_o102_blind_prospective_confirmation.webp"
  figure_caption: "JWST GO 7345 o102 blind stamps, Dec 2025-Jan 2026 K1 light curve vs sealed H1 bounds, and 12/12 score ledger across all 4 targets."
  crosshair: false
evidence:
  - label: "Blind o102 verdict"
    value: "PASS_H1_STABLE_PEAK_PLATEAU_EXACT (8/8 primary H1 checks; 12/12 main checks inside sealed bounds)"
  - label: "Sealed prediction SHA-256"
    value: "b13c8bdb5d059077fa51ba4417d3e5bca6f4c417fbf3a94deaf5b0e0bd049023 (sealed 2026-12-31 13:47 UTC, >16 h pre-release)"
  - label: "Pinned analysis_core.py SHA-256"
    value: "87c7067bdc90a22fb392f8a6cbac81ede89d52001b7ee38c1f609092d048d3ca (unchanged from bundle_p2_v3)"
  - label: "MAST o102 public release"
    value: "2027-01-01 06:33:38 UTC (jw07345-o102 F200W & F277W, 7,472.8 s each; PI Y. Fudamoto, Dragon Survey)"
  - label: "A370-S21-K1 (o102 - 2022)"
    value: "F277W +23.59 +/- 2.90 nJy (+8.13 sigma on-arc); F200W +14.11 +/- 2.39 nJy (+5.90 sigma on-arc, +8.15 sigma formal)"
  - label: "A370-S21-K1 (o102 - o101, +2.17 d)"
    value: "F277W -4.45 +/- 3.00 nJy (-1.49 sigma); F200W +0.45 +/- 1.70 nJy (+0.26 sigma); 7.12 obs d F200W plateau"
  - label: "Mirror & 3 secondary targets"
    value: "S21.2 mirror null (+0.84 / +0.70 sigma); S5-C1, S3-C1, S21-C2 all confirmed faded (-3.28 to -6.44 sigma) & static vs o101"
  - label: "Current grade & next gates"
    value: "Maintains A . E2 . [OBJ]; S elevation gated on GO 7345 o103 (2027-01-09) and decisive 15 ks o104 (2027-01-28)"
reproduce:
  files:
    - "findings/followups/abell370-giant-arc-variable-sources-jwst/code/go7345-o102-blind-prospective-confirmation/o102_blind_score_summary.csv"
  data_inputs: "Public JWST NIRCam i2d mosaics from MAST: PID 1208 o002 (2022-12-29), GO 7345 o101 (2025-12-29), and newly public GO 7345 o102 (2025-12-31, released 2027-01-01 06:33:38 UTC; PI Yoshinobu Fudamoto, Dragon Survey), plus Zenodo v1.0.0 archive (doi:10.5281/zenodo.25842542)."
---

## Pre-Registered Blind Test Overview

On `2026-12-31 13:47:01 UTC`, more than 16 hours before `JWST GO 7345` visit `o102` transitioned from `EXCLUSIVE_ACCESS` to `PUBLIC` in the Mikulski Archive for Space Telescopes (MAST) at `2027-01-01 06:33:38 UTC`, we cryptographically sealed quantitative blind predictions (`BLIND_PROSPECTIVE_PREDICTION_GO7345_20261231.json`, SHA-256 `b13c8bdb5d059077fa51ba4417d3e5bca6f4c417fbf3a94deaf5b0e0bd049023`) for all four lensed variable sources reported in our Abell 370 finding (`abell370-giant-arc-variable-sources-jwst`, permanent Zenodo v1.0.0 DOI `10.5281/zenodo.25842542`). A pre-release registration addendum (`d331dc53b670342344c67b29d1f1c68737fa5d9f39cb248fbe196622f4cd6849`, `2026-12-31 17:38 UTC`) and dated erratum (`18:00 UTC`) were also sealed before `o102` became public, pinning the exact photometry and registration engine (`bundle_p2_v3/analysis_core.py`, SHA-256 `87c7067bdc90a22fb392f8a6cbac81ede89d52001b7ee38c1f609092d048d3ca`).

`JWST GO 7345` (*"The Dragon survey: A Direct Probe of the Early Stellar Luminosity Function and Dark Matter through Multi-cycle Multi-cadence Microlensing at z=0.73"*, PI Yoshinobu Fudamoto and the Dragon Survey team) observed Abell 370 in visit `o102` on `2025-12-31 14:32:33 UTC` (midpoint `MJD 61040.6554`, `PA_V3 = 63.27 deg`, `7,472.8 s` each in `F200W` and `F277W`), exactly `+2.17 observed days` (`+0.96 rest-frame days` at `z_arc = 1.2567`) after visit `o101` (`2025-12-29`, midpoint `MJD 61038.4831`, `7,472.8 s` per band).

Once MAST confirmed `dataRights = PUBLIC` for `jw07345-o102_t001_nircam_clear-f200w` and `jw07345-o102_t001_nircam_clear-f277w` on `2027-01-01`, we ran the unchanged, hash-verified `analysis_core.py` (`87c7067b...`) at `2027-01-01 10:32:17 UTC` with zero parameter tuning. Every single primary, secondary, and mirror check passed inside its pre-committed Dec 31 bounds (`PASS_H1_STABLE_PEAK_PLATEAU_EXACT`, `8/8` on primary `H1` criteria; `12/12` main flux-difference checks and `20/20` total on-arc calibrated checks passing).

## Blind Score Ledger (`GO 7345 o102`)

All fluxes below are raw aperture differences measured after North-Up reprojection and masked field-source 2D translation registration (`r = 3.0 px` / `0.189"` in LW `F277W`; `r = 4.5 px` / `0.140"` in SW `F200W`), calibrated against `12-18` empirical control apertures placed directly along the same lensed arc (`z_onarc = dF / max(err_formal, rms_onarc)`).

| Source | Pair | Sealed Prediction (nJy) | Sealed `z_onarc` Rule | Measured `dF` (nJy) | `z_onarc` | `z_formal` | Monopole Ratio | `N_ctrl` | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **A370-S21-K1** | `F277W (o102 - 2022)` | `[+20.0, +29.0]` | `>= +4.5` | `+23.59 +/- 2.90` | `+8.13` | `+8.13` | `2.21x` | 14 | **PASS (H1)** |
| **A370-S21-K1** | `F277W (o102 - o101)` | `[-5.5, +5.5]` | `\|z\| <= 2.0` | `-4.45 +/- 3.00` | `-1.49` | `-2.38` | `2.02x` | 14 | **PASS (H1)** |
| **A370-S21-K1** | `F200W (o102 - 2022)` | `[+10.5, +17.5]` | `>= +3.5` | `+14.11 +/- 2.39` | `+5.90` | `+8.15` | `5.10x` | 12 | **PASS (H1)** |
| **A370-S21-K1** | `F200W (o102 - o101)` | `[-4.5, +4.5]` | `\|z\| <= 2.0` | `+0.45 +/- 1.70` | `+0.26` | `+0.26` | `0.99x` | 12 | **PASS (H1)** |
| **S21.2 Mirror** | `F277W (o102 - 2022)` | null (`\|z\| < 2.0`) | `\|z\| < 2.0` | `+2.18 +/- 2.59` | `+0.84` | `+1.25` | `1.60x` | 14 | **PASS (NULL)** |
| **S21.2 Mirror** | `F200W (o102 - 2022)` | null (`\|z\| < 2.0`) | `\|z\| < 2.0` | `+1.68 +/- 2.39` | `+0.70` | `+0.99` | `0.97x` | 12 | **PASS (NULL)** |
| **S21.2 Mirror** | `F277W (o102 - o101)` | null (`\|z\| < 2.0`) | `\|z\| < 2.0` | `-2.91 +/- 3.00` | `-0.97` | `-1.69` | `1.63x` | 14 | **PASS (NULL)** |
| **S21.2 Mirror** | `F200W (o102 - o101)` | null (`\|z\| < 2.0`) | `\|z\| < 2.0` | `+0.71 +/- 1.64` | `+0.43` | `+0.43` | `1.13x` | 12 | **PASS (NULL)** |
| **A370-S5-C1** | `F277W (o102 - 2022)` | `[-20.0, -8.0]` | faded | `-15.24 +/- 2.37` | `-6.44` | `-7.84` | `5.51x` | 18 | **PASS (FADED)** |
| **A370-S5-C1** | `F200W (o102 - 2022)` | `[-14.0, -4.0]` | faded | `-11.82 +/- 2.94` | `-4.02` | `-6.49` | `2.70x` | 17 | **PASS (FADED)** |
| **A370-S3-C1** | `F277W (o102 - 2022)` | `[-15.0, -5.0]` | faded | `-11.89 +/- 3.49` | `-3.41` | `-6.72` | `4.86x` | 18 | **PASS (FADED)** |
| **A370-S3-C1** | `F200W (o102 - 2022)` | `[-18.0, -8.0]` | faded | `-14.64 +/- 3.52` | `-4.15` | `-7.68` | `6.57x` | 18 | **PASS (FADED)** |
| **A370-S21-C2** | `F277W (o102 - 2022)` | `[-12.0, -4.0]` | faded | `-8.48 +/- 2.59` | `-3.28` | `-4.80` | `3.74x` | 14 | **PASS (FADED)** |
| **A370-S21-C2** | `F200W (o102 - 2022)` | `[-10.0, -2.0]` | faded | `-9.63 +/- 2.39` | `-4.02` | `-5.60` | `2.86x` | 12 | **PASS (FADED)** |

All three secondary faded transients (`A370-S5-C1`, `A370-S3-C1`, and `A370-S21-C2`) also stayed static between `o101` and `o102` well inside the sealed `|z_onarc| <= 3.0` requirement: `S5-C1` (`-0.92 sigma` F277W, `-1.70 sigma` F200W), `S3-C1` (`-0.82 sigma` F277W, `+0.08 sigma` F200W), and `S21-C2` (`-0.15 sigma` F277W, `-1.95 sigma` F200W). The full 20-row ledger is attached as `o102_blind_score_summary.csv`.

## Registration Diagnostics & Honest Control Disclosure

- **Sub-pixel registration quality:** Across all 12 registered arc-band pairs (`S21_ARC`, `S3_ARC`, `S5_ARC` in `F277W` and `F200W`, against both `2022-12` and `o101`), solved 2D translations satisfied `|dx|, |dy| <= 0.313 px`, `at_boundary = false`, `shift_applied_verified = true`, and `sky_resid_after = 0.0`, with L1 background residual monotonically reduced in every single pair (e.g., `S5_ARC F277W o102 - o101` improved from `1.790` to `0.318`).
- **Disclosure on `S21.3_diego25` counter-image position:** Because the compact `S21.3` cutout contains no separate on-arc control spine (`n_onarc_controls = 0`), `analysis_core.py` falls back to formal `ERR+sky` noise there. That formal-only readout shows `+5.23 +/- 1.77 nJy` (`+2.95 sigma` formal) in `F277W (o102 - o101)` and `-6.28 +/- 2.06 nJy` (`-3.05 sigma` formal) in `F200W (o102 - 2022)`, with non-monopole ratios (`1.47-1.67x`) and opposite signs between bands (`+1.21 sigma` in `F277W o102 - 2022`, `-1.14 sigma` in `F200W o102 - o101`). Accounting for our empirically calibrated `CORE_CAL` formal-to-empirical scatter factor (`std = 2.62` on static arc sources), those fluctuations correspond to `~1.1 sigma` empirical noise rather than a counter-image transient.

## Scientific Interpretation: What `o102` Rules Out vs Leaves Open

1. **What `o102` decisively rules out:**
   - Single-visit `o101` instrumental artifacts, cosmic-ray persistence, or residual background mismatches at `A370-S21-K1`. `K1` reappears at the exact sky coordinate (`39.966652, -1.584663`) in a brand-new `7.5 ks` epoch at `+8.13 sigma` (`F277W`) and `+5.90 sigma` (`F200W`, `5.10x` clean monopole).
   - An ultra-compact sub-rest-day cusp spike whose sealed falsification threshold (`dF(o102 - o101) < -10 nJy` in `F277W` and `< -6 nJy` in `F200W`, both `<= -3.5 sigma` over `+0.96 rest days`) is decisively excluded (`F200W` changed by `+0.45 +/- 1.70 nJy`, `+0.26 sigma`).
   - Any rapid return of `A370-S5-C1`, `A370-S3-C1`, or `A370-S21-C2`, confirming all three remain in their post-2022/2024 faded baseline states.
2. **Confirmed multi-epoch peak plateau:**
   - Combining `PID 9371` (`2025-12-24`, `+14.73 +/- 2.42 nJy`, `+6.08 sigma`), `GO 7345 o101` (`2025-12-29`, `+14.17 +/- 2.14 nJy`, `+6.63 sigma`), and blind `GO 7345 o102` (`2025-12-31`, `+14.11 +/- 2.39 nJy`, `+5.90 sigma`) establishes a continuous **`7.12 observed-day` (`3.15 rest-frame-day` at `z_arc = 1.2567`) `F200W` peak plateau** constant within `0.6 nJy` across three independent visits from two JWST programs. Together with public `PID 6882` (`2026-01-09`), the elevated long-wavelength state persists for at least `15.5 observed days` (`6.9 rest days`). This plateau duration is consistent with a resolved `R ~ 500-1,500 R_sun` red-supergiant microlensing caustic crossing (~10-30 obs d) or a slower intrinsic luminous variable / persistent millilensed source.
3. **What remains open (Grade & Upcoming Blind Gates):**
   - `GO 7345 o102` probes a `+2.17 obs d` step and therefore **does not trigger elevation from `A . E2 . [OBJ]` to `S . E2 . [OBJ]`**.
   - Per our pre-committed Dec 31 decision criteria, elevation to `S . E2 . [OBJ]` remains strictly gated on **`GO 7345 o103`** (`obs 2026-01-08`, MAST release `2027-01-09 20:09:54 UTC`, `+10.58 obs d`) and the decisive matched-roll **`15 ks` `GO 7345 o104`** visit (`obs 2026-01-27`, MAST release `2027-01-28 04:19:05 UTC`, `+29.10 obs d` / `+12.89 rest d`), which will definitively test whether the tentative `~3 sigma` fade seen in shallow `859 s` `PID 5324 o014` is a real achromatic caustic decline across `F200W`, `F277W`, and `F356W` while maintaining `|z_onarc| < 2.0` across `S21.2`.
   - Reaching `S+` additionally requires direct spectroscopic confirmation (`z = 1.2567`, e.g. JWST NIRSpec) plus formal cluster + subhalo lens modeling explaining the absent `S21.2` counter-image.

## Data Credits & Provenance

- **JWST GO 7345 (Dragon Survey):** PI Yoshinobu Fudamoto and team (`jw07345-o101` and `jw07345-o102`, `F200W` & `F277W`, `7,472.8 s` each; MAST release `2026-12-30 03:03:55 UTC` and `2027-01-01 06:33:38 UTC`).
- **Archival JWST Baseline & Multi-Epoch Programs:** `PID 1208` (`2022-12-29` reference), `PID 9371` (`2025-12-24`), `PID 6882` (`2026-01-09`), and `PID 5324` (`2026-01-27`), retrieved from STScI MAST.
- **Parent Finding & Permanent Archive:** [Abell 370 Giant Arc Variable Sources (SkyDex)](https://skydex.org/abell370-giant-arc-variable-sources-jwst) | Zenodo v1.0.0 (`https://doi.org/10.5281/zenodo.25842542`) | GitHub (`https://github.com/Belzedar94/abell370-giant-arc-variable-sources-jwst`).
