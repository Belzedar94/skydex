---
id: tess-k2-flare-biofluorescence-null
name: TESS/K2/Kepler Flare Biofluorescence & Phase-Curve Variability Null (206 Light Curves)
batch_count: 12
short_description: 206 TESS/K2/Kepler light curves set flare biofluorescence & weather nulls + K2 C12 PDCSAP bug
subtitle: 206 public MAST FITS light curves (556.7 MB) · 316 Proxima b flares · HAT-P-7 b control · K2 C12 PDCSAP erratum
claim: 'Direct reduction of 206 public MAST TESS/K2/Kepler light curves (556.7 MB) sets the first orbital-phase-folded flare-biofluorescence
  null (316 Proxima b TESS-120s flares: A_F < 4.4×10⁵; stacked Proxima b + TRAPPIST-1 e: A_F < 3.2×10⁵ across 143 tests, BH
  q ≥ 0.99), reproduces the HAT-P-7 b weather refutation (calibrated p = 0.89, rms < 7.5 ppm) with zero seasonal phase-curve
  variability across 7 temperate planets, and exposes a K2 C12 TRAPPIST-1 PDCSAP bug generating 155 fake exponential flares.'
claim_type: null-result
status: candidate
kind: exoplanet-timedomain-null
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-08'
viewer: data-plot
identifiers:
- 'TESS/K2 Flares: Proxima Cen b'
- 'K2 C12 SAP: TRAPPIST-1 b-h'
- 'Kepler Q0-Q17: HAT-P-7 b'
- 'TESS: KELT-9 b'
- 'TESS: TOI-700 d/e'
- 'Kepler: Kepler-62 e/f'
- 'Kepler: Kepler-186 f'
- 'Kepler: Kepler-442 b'
summary_rows:
- label: MAST data
  value: 206 FITS light curves (556.7 MB)
  dim: TESS 120s/20s · K2 C12 SAP · Kepler Q0–Q17
- label: flare echo
  value: A_F < 4.4×10⁵ (Proxima b, 316 flares)
  dim: stacked HZ A_F < 3.2×10⁵ · 143 tests, BH q ≥ 0.99
- label: phase-curve
  value: 0/7 temperate variability (q ≥ 0.95)
  dim: mean A₁ < 35–1018 ppm (10^2.6–10^5.7× gap)
- label: controls
  value: HAT-P-7 b 27.2 ppm · KELT-9 b 248 ppm
  dim: HAT-P-7 b weather null p = 0.89 (rms < 7.5 ppm)
- label: K2 C12 bug
  value: 155 fake PDCSAP flares exposed
  dim: 6-h thruster sawtooths; clean SAP yields 28 real flares
viewer_data:
  export_pill: 206 MAST light curves · A_F < 3.2×10⁵ · HAT-P-7 b p=0.89 · 155 fake K2 flares
  plot:
    mode: scatter
    x_label: Geometric Interception log10((R_p / a)²)
    y_label: log10(95% CL Fluorescent Albedo Limit A_F)
    x_min: -6.8
    x_max: -4.55
    y_min: -0.6
    y_max: 7.6
    y_ref: 0.0
    legend_pos: bottom-left
    annotations:
    - x: -6.095
      y: 6.08
      text: Proxima b (316 flares)
      align: left
      color: '#0f766e'
    - x: -5.92
      y: 5.18
      text: 'Stacked HZ: A_F < 3.2×10⁵'
      align: center
      color: '#dc2626'
    - x: -4.77
      y: 6.02
      text: TRAPPIST-1 b–h (K2 SAP)
      align: right
      color: '#2563eb'
    - x: -5.65
      y: 0.35
      text: Physical fluorescence ceiling (A_F = 1; 10^5.4–10^7.0× below limits)
      align: center
      color: '#475569'
    series:
    - label: Proxima b & d (TESS 120s, 316 flares)
      color: '#0f766e'
      style: points
      points:
      - - -6.095
        - 5.64
      - - -5.98
        - 5.465
    - label: Proxima b & d (TESS 20s, 298 flares)
      color: '#14b8a6'
      style: points
      points:
      - - -6.095
        - 5.819
      - - -5.98
        - 5.529
    - label: TRAPPIST-1 b–h (K2 C12 thruster-split SAP, 28 flares)
      color: '#2563eb'
      style: line+points
      points:
      - - -6.569
        - 6.972
      - - -5.977
        - 6.431
      - - -5.874
        - 6.753
      - - -5.746
        - 6.113
      - - -5.644
        - 6.028
      - - -5.058
        - 5.367
      - - -4.771
        - 5.767
    - label: Stacked HZ Limit (Proxima b + TRAPPIST-1 e)
      color: '#dc2626'
      style: points
      points:
      - - -5.921
        - 5.502
reproduce:
  command: python3 findings/code/tess-k2-flare-biofluorescence-null/lane5_download.py && python3 findings/code/tess-k2-flare-biofluorescence-null/lane5_timedomain.py
  data_inputs: '206 public MAST FITS light curves (556.7 MB: TESS SPOC 120s & 20s, K2 C12 SC SAP, Kepler LC Q0–Q17) + live
    NASA Exoplanet Archive TAP ephemerides.'
  files:
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_timedomain.py
    label: Top-level runner for Experiment 1 (flares) and Experiment 2 (phase-curve variability)
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_flares.py
    label: Segment flare detector, inverted-flux false-alarm test, and K2 thruster-split SAP detrender
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_exp1.py
    label: Experiment 1 orbital-phase biofluorescence tests, 10,000 nulls, and injection recovery
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_exp2.py
    label: Experiment 2 per-epoch phase-curve variability, random-period nulls, and hot-Jupiter controls
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_common.py
    label: Shared MAST FITS loader, transit masking, and orbital-phase utilities
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_download.py
    label: Public MAST astroquery downloader
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_report.py
    label: Automated summary table & report builder
  - path: findings/code/tess-k2-flare-biofluorescence-null/lane5_timedomain_summary.json
    label: Complete derived Exp 1 & Exp 2 test statistics, nulls, and limits (292 KB)
  - path: findings/code/tess-k2-flare-biofluorescence-null/flare_catalog_proxima_trappist1.csv
    label: Measured flare catalog for Proxima TESS-120s (316 flares) and TRAPPIST-1 K2 SAP (28 flares) (41 KB)
credit:
  observed_by: NASA TESS, NASA Kepler/K2 (public MAST archive)
  measured_by: Rhys Sullivan (with AI coding agents)
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: NASA TESS SPOC + K2 C12 + Kepler Q0–Q17
  release: Public MAST FITS light curves (queried Dec 2026)
  usage_rules: Public NASA/STScI MAST archival data
known_check:
  date: '2026-12-09'
  sources:
  - MAST TESS / K2 / Kepler Archive (206 FITS light curves)
  - NASA Exoplanet Archive TAP (pscomppars & ps)
  - O'Malley-James & Kaltenegger 2019 (flare biofluorescence proposal)
  - Armstrong et al. 2016 & Lally & Vanderburg 2022 (HAT-P-7 b phase-curve variability)
  - arXiv / Skydex
  result: First systematic orbital-phase-folded flare-biofluorescence null across Proxima and TRAPPIST-1 with 10,000 empirical
    null draws and injection calibration, independent reproduction of the HAT-P-7 b weather refutation, and documentation
    of the K2 C12 TRAPPIST-1 PDCSAP 155-fake-flare artifact.
reported_to: not yet
---
## Evidence
Direct reduction of **206 public MAST FITS light curves (`556.7 MB`)** spanning TESS (120 s & 20 s), K2 Campaign 12, and Kepler Q0–Q17 tests two proposed time-domain biosignatures — **orbital-phase-folded flare biofluorescence echoes** (Experiment 1) and **orbit-to-orbit seasonal phase-curve variability** (Experiment 2) — yielding **clean calibrated nulls across every target**:
- **Experiment 1 (flare biofluorescence, 10,000 empirical nulls per planet):** Across `143` primary + robustness tests (`11` planet/dataset pairs, calibrated against `5,000` random-period nulls + `5,000` phase-scramble nulls preserving exact flare clustering and sector gaps), zero statistics survive multiple-testing correction (**every Benjamini–Hochberg `q ≥ 0.99`**; only `4/143` have raw `p < 0.05` vs `~7` expected by chance). The lowest raw `p = 0.017` (TRAPPIST-1 c `β = −1.68`) has the wrong sign for fluorescence (`β > 0`) and `p_scramble = 0.058`. Inverted-flux (`2 − F`) false-alarm tests return `0–5` events vs up to `316` real flares.
- **K2 C12 TRAPPIST-1 PDCSAP artifact exposed:** The standard K2 C12 short-cadence PDCSAP light curve converts `6-h` spacecraft thruster sawtooths into **155 spurious exponentially decaying "flares."** Splitting raw SAP flux at every flagged thruster firing and detrending each `~6-h` segment independently eliminates the artifact and recovers `28` clean physical flares (matching published C12 counts).
- **Experiment 2 positive controls & HAT-P-7 b weather refutation:** The exact phase-curve pipeline blindly recovers the known hot-Jupiter phase curves of **HAT-P-7 b** (Kepler Q0–Q17, `A₁ = 27.2 ± 1.7 ppm`, random-period `p = 0.0025`, ellipsoidal `A₂ = 24.2 ppm`) and **KELT-9 b** (TESS, `A₁ = 247.9 ± 14.0 ppm`, `p = 0.0025`). Across `132` five-orbit epochs of HAT-P-7 b, naive white-noise `χ²` gives an astronomically fake `p = 2 × 10⁻¹⁰²`, while our 400-draw random-period null yields **calibrated `p = 0.893`** (offset `p = 0.833`, intrinsic amplitude `rms < 7.5 ppm` at 95% CL), independently reproducing Lally & Vanderburg (2022)'s refutation of Armstrong et al. (2016)'s weather claim.
- **Temperate seasonal-variability null (`0/7`):** Across `7` temperate planets (TOI-700 d/e, LHS 1140 b, Kepler-62 e/f, Kepler-186 f, Kepler-442 b), zero orbit-to-orbit variability statistics survive calibration (min raw `p = 0.047` on TOI-700 d `χ²_A`, robust-std `p = 0.618`, min BH `q = 0.95` over `48` tests).

## Measured
### Experiment 1 — Flare biofluorescence limits (selected headline rows; full 11-pair table in `lane5_timedomain_summary.json`)
| Planet | Dataset | `N` Flares (full / new) | `β = d ln ED / dΦ` (`p_rand`, `p_scr`) | `ε_UL95` | `ε_inj` | `A_F` 95% UL |
| --- | --- | --- | --- | --- | --- | --- |
| **Proxima Cen b**† | Proxima/TESS-120s | `316` (`161/155`) | `+0.037` (`0.846`, `0.816`) | `0.35` | `0.33` | **`4.4 × 10⁵`** |
| **Proxima Cen b**† | Proxima/TESS-20s | `298` (`155/143`) | `+0.119` (`0.551`, `0.540`) | `0.53` | `0.26` | `6.6 × 10⁵` |
| **TRAPPIST-1 e** | TRAPPIST-1/K2-SC-SAP | `28` (`13/15`) | `−0.168` (`0.855`, `0.849`) | `2.33` | `3.97` | `1.3 × 10⁶` |
| **TRAPPIST-1 b–h** | TRAPPIST-1/K2-SC-SAP | `28` each | `−1.68` to `+1.23` (all `q ≥ 0.99`) | `2.04–9.91` | `0.13–21.6` | `2.3×10⁵ – 9.4×10⁶` |
| **Stacked HZ** | Proxima b + TRAPPIST-1 e | `344` | `ε = +0.025 ± 0.158` (`p = 0.90`) | **`0.29`** | — | **`3.2 × 10⁵`** |

### Experiment 2 — Phase-curve amplitude & variability (hot-Jupiter controls + 7 temperate planets)
| Target | Epochs | Global `A₁` (ppm) | `A₁` 95% UL (ppm) | Naive `χ²` `p` | Calibrated `p_var` (`χ²_A` / robust) | Intrinsic `rms` UL95 (ppm) | Predicted `A_g=0.3` (ppm) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **HAT-P-7 b** (ctrl) | `132` | `27.2 ± 1.7` (`p=0.0025`) | `30.0` | `2×10⁻¹⁰²` | `0.893 / 0.696` | `7.5` | `54` |
| **KELT-9 b** (ctrl) | `26` | `247.9 ± 14.0` (`p=0.0025`) | `271.0` | `3×10⁻¹³` | `0.761 / 0.763` | `20.8` | `110` |
| **TOI-700 d / e** | `23 / 33` | `−25.1 / +12.2` | `36.5 / 38.9` | `2×10⁻⁵⁵ / 2×10⁻¹⁸` | `0.047 / 0.943` (`0.618 / 0.813`) | `68.5 / 44.7` | `0.013` |
| **LHS 1140 b** | `2` | `+1.6 ± 20.5` | `35.3` | — | — | — | `0.091` |
| **Kepler-62 e / f** | `12 / 6` | `−24.5 / −48.9` | `74.2 / 56.3` | `3×10⁻⁶⁴ / 4×10⁻¹⁷` | `0.401 / 0.411` (`0.140 / 0.509`) | `127 / 102` | `0.0039 / 0.0010` |
| **Kepler-186 f / 442 b** | `11 / 13` | `+256.1 / +7.6` | `1018 / 58.4` | `9×10⁻¹⁹² / 4×10⁻⁵⁰` | `0.551 / 0.414` (`0.177 / 0.594`) | `1645 / 87.2` | `0.0020 / 0.0029` |

## Inferred
- **Fundamental photometric sensitivity barrier:** Because a planet intercepts `(R_p / 2a)²` of a stellar flare, even unit-efficiency fluorescence (`A_F ~ 1`) produces a fractional flare echo `ε ~ (R_p/a)² ≈ 8.0 × 10⁻⁷` on Proxima b — **`10^5.4–10^7.0×` below broadband TESS/K2 limits** (`A_F < 3.2×10⁵` stacked). Closing the intrinsic per-flare `ln ED` scatter (`σ_lnED = 1.00`) by stacking would require `~5 × 10¹²` flares (`~7 × 10⁹ yr` of TESS monitoring).
- **Phase-curve phenology barrier:** A `100%` seasonal albedo swing on a temperate rocky planet changes the phase curve by `~10⁻³–10⁻² ppm`, **`10^2.6–10^5.7×`** below current TESS/Kepler mean-amplitude limits and `≥ 10⁴×` below epoch-wise red-noise variability floors (`~45–1645 ppm`).

## Confidence
**High (4.5/5 — direct MAST FITS reduction with positive controls, 10,000 empirical nulls & injection recovery).**
- **Computed:** Direct reduction of `206` FITS light curves, blind recovery of both hot-Jupiter phase curves (`p = 0.0025`), independent reproduction of the HAT-P-7 b supergranulation-noise null, `5,000` random-period + `5,000` phase-scramble nulls, inverted-flux false-alarm checks, and end-to-end signal injection recovery (`ε_inj = 0.33` matching `ε_UL95 = 0.35` on Proxima b).
- **Caveats / judgment:** RV-only planets (`Proxima b/d`) assume `i = 90°` and carry a possible `0.25`-cycle conjunction-vs-periastron reference ambiguity (null validity is unaffected); PDCSAP partially attenuates astrophysical signals at `P ≳ 10 d`, though SAP/pixel-level recovery cannot bridge the `10^2.6–10^5.7×` gap.

## Left out
- **K2 C12 TRAPPIST-1 PDCSAP flux:** Replaced with thruster-split SAP flux after discovering `155` spurious thruster-sawtooth "flares."
- **29 untestable planet/dataset pairs:** Excluded either for `< 8` detected flares (`TOI-700`, `LHS 1140`, `Gliese 12`, `LP 890-9` had `0` TESS flares; `Wolf 1069` and `TRAPPIST-1` TESS had `1`; `L 98-59` had `5`) or ephemeris phase uncertainty `σ_φ > 0.10` (`Ross 128 b`, `GJ 1061`, `Teegarden's Star`).
- **Raw per-flare JSON dictionary (`369 KB`):** Replaced inside `lane5_timedomain_summary.json` (`292 KB`) with per-dataset catalog summary statistics, while exporting all `316` Proxima TESS-120s and `28` TRAPPIST-1 K2-SAP flares to `flare_catalog_proxima_trappist1.csv` (`41 KB`) to keep every file well under Skydex's `500 KB` limit.

## Open questions
- Broadband photometry cannot detect flare biofluorescence or temperate seasonal albedo swings; spatial or spectral starlight separation — such as **ELT/PCS or HWO high-contrast imaging timed to Proxima flares**, or **high-resolution spectroscopy of the 2009 UVES Proxima flare campaign** — is required to probe `A_F ≲ 1`.

## Reproduce
Analysis and packaging were prepared with AI coding agents under Rhys Sullivan's direction. All seven pipeline modules, the complete summary JSON (`lane5_timedomain_summary.json`, `292 KB`), and the Proxima/TRAPPIST-1 flare catalog (`flare_catalog_proxima_trappist1.csv`, `41 KB`) are attached under `findings/code/tess-k2-flare-biofluorescence-null/`:
```bash
python3 findings/code/tess-k2-flare-biofluorescence-null/lane5_download.py
python3 findings/code/tess-k2-flare-biofluorescence-null/lane5_timedomain.py
python3 findings/code/tess-k2-flare-biofluorescence-null/lane5_report.py
```

## Corrections
- `2026-12-09`: Initial Skydex submission packaging the 206-light-curve TESS/K2/Kepler flare-biofluorescence and phase-curve variability nulls, HAT-P-7 b weather refutation, and K2 C12 TRAPPIST-1 PDCSAP 155-fake-flare erratum.
