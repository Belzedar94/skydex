---
id: espresso-hz-planets-hrccs
name: VLT/ESPRESSO HRCCS Null on 4 Nearby HZ Planets (320 Public Spectra)
batch_count: 4
short_description: "320 VLT/ESPRESSO spectra set 3σ reflected-light & O₂ nulls on 4 HZ planets + new Ross 128 b epoch"
subtitle: 320 public ESO Phase 3 spectra (72.0 h) · Proxima b, Ross 128 b, GJ 887 c, HD 20794 d
claim: End-to-end injection-calibrated HRCCS reduction of 320 public VLT/ESPRESSO spectra (72.0 h) yields zero planetary detections across 4 nearby habitable-zone planets (3σ reflected-light contrast 3.4–5.4 × 10⁻⁴, Earth-like O₂ A+B 2.6 × 10⁻³–3.1 × 10⁻²), fits a new empirical transit epoch for Ross 128 b (T_c = 2459253.56 ± 0.29 BJD), and quantifies a 5–17× stellar-line aliasing floor above photon noise.
claim_type: null-result
status: candidate
kind: exoplanet-hrccs-null
moving: false
discoverer: "Rhys Sullivan (@RhysSullivan)"
discovered_date: "2026-12-08"
viewer: data-plot
identifiers:
  - "ESO Phase 3 ESPRESSO: Proxima Cen b"
  - "ESO Phase 3 ESPRESSO: Ross 128 b"
  - "ESO Phase 3 ESPRESSO: GJ 887 c"
  - "ESO Phase 3 ESPRESSO: HD 20794 d"
summary_rows:
  - label: sample
    value: "320 ESPRESSO spectra (72.0 h)"
    dim: "Proxima b · Ross 128 b · GJ 887 c · HD 20794 d"
  - label: reflected 3σ
    value: "3.4–5.4 × 10⁻⁴"
    dim: "1.9×10³–4.6×10⁴× above A_g = 0.3 Earth analog"
  - label: O₂ A+B 3σ
    value: "2.6 × 10⁻³ – 3.1 × 10⁻²"
    dim: "empirical Paranal O₂ template, full injection-calibrated"
  - label: systematics
    value: "5–17× above photon noise"
    dim: "stellar-line residual X-aliasing floor"
  - label: Ross 128 b
    value: "T_c = 2459253.56 ± 0.29 BJD"
    dim: "K = 0.93 ± 0.16 m/s (85 ESPRESSO QC RVs; missing in NEA)"
viewer_data:
  export_pill: "320 VLT/ESPRESSO spectra · 0 detections · 3σ reflected 3.4–5.4×10⁻⁴"
  plot:
    mode: scatter
    x_label: "Orbital Period P (days, log scale)"
    y_label: "log10(F_p / F_*) Full-Phase Contrast"
    x_log: true
    x_min: 7.5
    x_max: 120.0
    y_min: -8.8
    y_max: -1.0
    legend_pos: bottom-left
    annotations:
      - x: 9.87
        y: -1.65
        text: "Ross 128 b"
        align: center
        color: "#475569"
      - x: 11.18
        y: -1.28
        text: "Proxima b"
        align: left
        color: "#475569"
      - x: 21.8
        y: -2.18
        text: "GJ 887 c"
        align: center
        color: "#475569"
      - x: 89.68
        y: -2.35
        text: "HD 20794 d"
        align: right
        color: "#475569"
      - x: 38.0
        y: -3.95
        text: "5–17× stellar-aliasing floor"
        align: center
        color: "#d97706"
      - x: 38.0
        y: -5.85
        text: "1.9×10³–4.6×10⁴× contrast gap"
        align: center
        color: "#0f766e"
    series:
      - label: "3σ Earth-like O₂ A+B Limit (sin i = 1)"
        color: "#dc2626"
        style: line+points
        points:
          - [9.8658, -1.871]
          - [11.1846, -1.507]
          - [21.7952, -2.389]
          - [89.68, -2.577]
      - label: "3σ Reflected-Light Limit (injection-calibrated)"
        color: "#d97706"
        style: line+points
        points:
          - [9.8658, -3.268]
          - [11.1846, -3.355]
          - [21.7952, -3.261]
          - [89.68, -3.469]
      - label: "3σ DRS Photon-Noise Floor (full template)"
        color: "#2563eb"
        style: line+points
        dashed: true
        points:
          - [9.8658, -4.33]
          - [11.1846, -4.524]
          - [21.7952, -4.575]
          - [89.68, -4.891]
      - label: "Expected Earth-Analog Contrast (A_g = 0.3)"
        color: "#0f766e"
        style: line+points
        dashed: true
        points:
          - [9.8658, -6.576]
          - [11.1846, -6.623]
          - [21.7952, -7.001]
          - [89.68, -8.127]
reproduce:
  command: "python3 findings/code/espresso-hz-planets-hrccs/lane9_fetch.py && python3 findings/code/espresso-hz-planets-hrccs/lane9_hrccs.py proxima"
  data_inputs: "320 public ESO Phase 3 VLT/ESPRESSO 1D ADP FITS spectra (640–790 nm HTTP range-sliced, 1.17 GB) queried via ESO TAP ivoa.ObsCore across 27,796 archival high-resolution products."
  files:
    - path: findings/code/espresso-hz-planets-hrccs/lane9_hrccs.py
      label: End-to-end HRCCS stellar/telluric modeling, SysRem, CCF, and injection-recovery pipeline
    - path: findings/code/espresso-hz-planets-hrccs/lane9_fetch.py
      label: ESO Phase 3 HTTP range-sliced FITS fetcher (640–790 nm)
    - path: findings/code/espresso-hz-planets-hrccs/lane9_census.py
      label: ESO TAP ivoa.ObsCore 12-target archive census
    - path: findings/code/espresso-hz-planets-hrccs/lane9_robust.py
      label: Per-epoch CCF baseline removal and peak-robustness vetting
    - path: findings/code/espresso-hz-planets-hrccs/lane9_consistency.py
      label: Cross-window grey-reflector consistency and radius vetting
    - path: findings/code/espresso-hz-planets-hrccs/lane9_aggregate.py
      label: Multi-target results aggregator
    - path: findings/code/espresso-hz-planets-hrccs/lane9_hrccs_results.json
      label: Complete derived HRCCS metrics, injection tables, RV fits, and ELT/ANDES projections (114 KB)
credit:
  observed_by: "ESO VLT/ESPRESSO (public Phase 3 archive)"
  measured_by: "Rhys Sullivan (with AI coding agents)"
  found_by: "Rhys Sullivan (@RhysSullivan)"
data:
  survey: "ESO Phase 3 VLT/ESPRESSO"
  release: "Public Phase 3 ADP 1D spectra (queried Dec 2026)"
  usage_rules: "Public ESO Science Archive data (CC BY 4.0 / ESO archive policy)"
known_check:
  date: "2026-12-09"
  sources:
    - "ESO Science Archive TAP (ivoa.ObsCore, 27,796 products across 12 HZ hosts)"
    - "NASA Exoplanet Archive (pscomppars)"
    - "Suárez Mascareño et al. 2025 (Proxima b)"
    - "Bonfils et al. 2018 (Ross 128 b)"
    - "Harada et al. 2025 (GJ 887 c)"
    - "Nari et al. 2025 (HD 20794 d)"
    - "arXiv / Skydex"
  result: "First uniform injection-calibrated VLT/ESPRESSO 640–790 nm reflected-light, O₂ A+B, fluorescence-window, and red-edge HRCCS null across all 4 targets (320 spectra), including a newly fitted empirical Ross 128 b inferior-conjunction epoch absent from the NASA Exoplanet Archive."
reported_to: "not yet"
---

## Evidence
An original, end-to-end high-resolution cross-correlation spectroscopy (HRCCS) reduction of **320 public VLT/ESPRESSO Phase 3 spectra** (72.0 h total exposure across 4 nearby habitable-zone hosts) yields **zero planetary detections** in reflected starlight, Earth-like O₂ (A + B bands), chlorophyll-fluorescence Fraunhofer in-filling windows (680–690 nm and 730–745 nm), or phase-dependent broadband red-edge steps:
- **Full end-to-end injection-recovery calibration:** Synthetic planet spectra (`ε · g_i · S(x − v_i) · T_O₂(x − v_i) / S(x)`) were injected directly into the raw resampled spectra at `K_p = v_orb · sin(30°, 60°, 90°)` and pushed through the entire stellar-master, telluric, and SysRem (`N = 2`, plus `N = 0–6` sweep) pipeline. Verification injections placed at the derived 3σ limits recover at `S/N = 2.9–3.8`.
- **Empirical RV ephemeris verification & new Ross 128 b epoch:** Using the ESPRESSO QC CCF radial velocities directly, Proxima Cen b is blindly recovered at `K = 1.38 ± 0.14 m/s` (`N = 117`), matching Suárez Mascareño et al. (2025) to `0.031` orbital cycles. For **Ross 128 b**, whose transit/inferior-conjunction epoch is missing from the NASA Exoplanet Archive, the 85 ESPRESSO QC RVs yield a new empirical ephemeris (`T_c = 2459253.56 ± 0.29 BJD`, `K = 0.93 ± 0.16 m/s`, residual RMS `1.81 m/s`, with `P = 9.8658 d` fixed from Bonfils et al. 2018).
- **Four spurious CCF/activity peaks explicitly killed:**
  1. **Proxima Cen b full-template `S/N = 6.03`** at the physical-box edge (`K_p = 5 km/s, V_sys = +2.5 km/s`): appears in every stellar-line control window (`650–680 nm` `S/N = 5.8`, `700–728 nm` `S/N = 8.4`), is reproduced by phase-shuffled nulls (`FAP = 0.16` shuffle / `0.28` cyclic), and would require an unphysical `64–76 R_⊕` planet.
  2. **GJ 887 c O₂ `S/N = 3.94`** (`FAP = 0.010` shuffle, `0.080` cyclic): would require `ε = 6 × 10⁻³` (`448 R_⊕`), which would appear at `29σ` in the full template (observed: `0.7σ`).
  3. **HD 20794 d `700–728 nm` and `730–745 nm` peaks** (`S/N = 2.3–2.7`, `FAP = 0.003–0.006`): would require `356–403 R_⊕` (`3.5–4 R_★`) and `6.6–11σ` in the full template (observed: `+0.47σ` and `-0.86σ`); both windows are H₂O-contaminated and `P_d = 89.68 d` aliases cleanly with the quarter-year seasonal water-vapor cycle (`91.3 d`).
  4. **Ross 128 b broadband red-edge and 685 nm `2.8σ` excursions** (`+0.041 ± 0.015` and `+0.006 ± 0.002`): correlate strongly with stellar Hα activity (Spearman `ρ = 0.42`, `p = 6 × 10⁻⁵`).

## Measured
All values below are measured directly from the 320 public ESO Phase 3 VLT/ESPRESSO spectra (`640–790 nm`, log-λ grid `0.5 km/s/pix`, `N_SysRem = 2`; full multi-inclination tables in `lane9_hrccs_results.json`):

| Planet | N spectra (h) | Median S/N | Full S/N (shuffle / cyclic FAP) | O₂ S/N (shuffle / cyclic FAP) | 3σ Reflected `ε` | 3σ O₂ A+B `ε` | 3σ Photon Floor (full) | Expected `ε` (`A_g=0.3`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Proxima Cen b** | 117 (30.0 h) | 65 | 6.03 (0.16 / 0.28)† | 0.94 (0.83 / 1.00) | `4.4 × 10⁻⁴` | `3.1 × 10⁻²` | `3.0 × 10⁻⁵` | `2.4 × 10⁻⁷` |
| **Ross 128 b** | 85 (21.5 h) | 71 | 1.70 (0.71 / 0.71) | −0.05 (0.52 / 0.34) | `5.4 × 10⁻⁴` | `1.3 × 10⁻²` | `4.7 × 10⁻⁵` | `2.7 × 10⁻⁷` |
| **GJ 887 c** | 33 (8.3 h) | 435 | 3.94 (0.22 / 0.16) | 3.94 (0.010 / 0.080)‡ | `5.3 × 10⁻⁴` | `4.0 × 10⁻³` | `2.7 × 10⁻⁵` | `1.0 × 10⁻⁷` |
| **HD 20794 d** | 85 (12.2 h) | 1457 | 0.52 (0.54 / 0.62) | −2.49 (0.77 / 0.80) | `3.4 × 10⁻⁴` | `2.6 × 10⁻³` | `1.3 × 10⁻⁵` | `7.5 × 10⁻⁹` |

- **Empirical Paranal O₂ template:** Zenith A-band peak optical depth `τ_max = 2.5–3.4`, mean 2-airmass depth `27–31%` (O₂-A) and `7–10%` (O₂-B).
- **Fluorescence Fraunhofer in-filling windows (`σ_ε` at `K_p = v_orb sin 60°`):** `1.1–2.0 × 10⁻⁴` (`680–690 nm`) and `1.8–4.1 × 10⁻⁴` (`730–745 nm`), matching the `650–680 nm` control (`1.2–1.6 × 10⁻⁴`), with no surviving detections.
- **Ross 128 b empirical RV fit (`N = 85` ESPRESSO QC RVs, `P = 9.8658 d` fixed):** `T_c = 2459253.56 ± 0.29 BJD`, `K = 0.93 ± 0.16 m/s`, RMS `1.81 m/s`.
- **Broadband red-edge (`710–750 / 650–680 nm`) phase-step limits:** Proxima b `−0.014 ± 0.011` (`3σ < 4.6%`), Ross 128 b `+0.041 ± 0.015` (Hα-correlated), GJ 887 c `−0.021 ± 0.014`, HD 20794 d `+0.015 ± 0.019`. No large Hα flares (`> 1.5×` median) occurred in any ESPRESSO epoch.

## Inferred
- **Archival contrast gap:** The injection-calibrated 3σ reflected-light limits sit **`1.9 × 10³` to `4.6 × 10⁴×`** above Earth-analog expectations (`A_g = 0.3`, radii estimated via `R_p/R_⊕ ≈ (m sin i / M_⊕)^0.27`, Lambert phase weighting with `sin i = K_p / v_orb`).
- **Systematics floor:** Measured noise is **`5–17×`** above the DRS photon-noise floor (`1.3–4.7 × 10⁻⁵`), dominated by near-static stellar-line residual aliasing ("X" pattern in `K_p–V_sys` maps).
- **ELT/ANDES scaling (`5σ`, `640–790 nm`, `A_ELT/A_VLT = 19.4`, throughput ratio `0.8`):** Seeing-limited HRCCS cannot detect these planets (`≥ 10⁷ h` at the archival systematics floor). Reaching photon-noise-limited performance with AO/coronagraphic starlight suppression of `10⁻³–10⁻⁴` reduces Proxima b integration times to **`84 → 8.4 h`** for reflected light and **`~1000 → ~100 h`** for Earth-like O₂ A+B (requiring epoch scheduling when `|v_p − (BERV − RV)|` avoids telluric O₂ overlap, as Proxima's `RV = −22 km/s` and `±21 km/s` BERV produce `0.3–0.5` O₂ throughput).

## Confidence
**High (4.5/5 — computed null bounds & injection recovery; judgment call on ELT extrapolation).**
- **Computed:** Full end-to-end injection-recovery calibration at 3 inclinations (`sin 30°, 60°, 90°`) on 320 raw public ESO Phase 3 spectra, 300 phase-shuffle permutations, 161 cyclic-ephemeris offsets, `N = 0–6` SysRem sweeps, cross-window consistency checks, and blind RV recovery of Proxima b matching Suárez Mascareño et al. (2025) to `0.031` cycles.
- **Judgment / model-dependent:** Planet radii from `m sin i^0.27`, Lambert phase functions for non-transiting planets with unknown inclination, and the ELT/ANDES exposure-time projections assuming future stellar-modeling improvements remove the `5–17×` aliasing floor.

## Left out
- **1 Proxima Cen ESPRESSO spectrum** (117 of 118 public files used; 1 low-quality/corrupt epoch excluded by automated QC).
- **Blue ESPRESSO wavelengths (`378–640 nm`):** Excluded to fit the `640–790 nm` HTTP range-slice download budget (`1.17 GB` vs `9.7 GB` full); adding `378–640 nm` adds reflected-light stellar lines but does not contribute to O₂ A/B or chlorophyll fluorescence/red-edge windows.
- **NIRPS (`688` Proxima spectra), CRIRES+ (`1.27 μm` O₂ a¹Δg), HARPS (stops at `691 nm`), UVES 2009 Proxima flare campaign (`124` spectra), and CARMENES DR1 (host timeout):** Documented in the 27,796-product census (`lane9_hrccs_results.json`) but not reduced here.

## Open questions
- Can Gaussian-process or forward physical stellar-spectrum modeling break the **`5–17×` stellar-line residual aliasing floor** that limits median+SysRem HRCCS?
- Extending this identical injection-calibrated framework to **688 public VLT/NIRPS spectra** of Proxima Cen (`0.97–1.92 μm`) will independently bound the `1.27 μm` O₂ a¹Δg band, while the **124-spectrum UVES 2009 flare campaign** can test flare-driven biofluorescence at high spectral resolution.

## Reproduce
Analysis and packaging were prepared with AI coding agents under Rhys Sullivan's direction. All derived metrics, injection tables, RV fits, and census counts are bundled in `findings/code/espresso-hz-planets-hrccs/lane9_hrccs_results.json` (`114 KB`), alongside the exact pipeline scripts (`lane9_census.py`, `lane9_fetch.py`, `lane9_hrccs.py`, `lane9_robust.py`, `lane9_consistency.py`, `lane9_aggregate.py`):
```bash
python3 findings/code/espresso-hz-planets-hrccs/lane9_fetch.py
for t in proxima ross128 gj887 hd20794; do
  python3 findings/code/espresso-hz-planets-hrccs/lane9_hrccs.py "$t"
done
python3 findings/code/espresso-hz-planets-hrccs/lane9_aggregate.py
```

## Corrections
- `2026-12-09`: Initial Skydex submission packaging the 320-spectrum VLT/ESPRESSO HRCCS null, newly fitted Ross 128 b transit epoch, and injection-recovery calibration tables.
