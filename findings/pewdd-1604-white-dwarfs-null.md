---
id: pewdd-1604-white-dwarfs-null
name: '1,604 Polluted White Dwarfs: Fossil-Photosynthesis & Redfield Stoichiometry Null'
batch_count: 1604
short_description: Monte Carlo audit of 1,604 polluted white dwarfs finds 0 biosignatures, 5 dry O-excess WDs & 277 catalog
  bugs
subtitle: 3,475 PEWDD records (1,604 unique WDs) vs 873 meteorites · 0/49 biomass fits · 5 dry O-excess HST/COS targets
claim: A uniform Monte Carlo audit of all 1,604 unique polluted white dwarfs in PEWDD (3,475 records) against 873 meteorites
  finds zero photosynthetic or Redfield-stoichiometry biosignatures (0/16 non-levitating WDs prefer Redfield C:N:P; 0/49 improve
  with biomass mixing, Δχ² ≤ 2.8), kills WD 1611−084 as radiative levitation, quantifies a 17–90× crustal-O detectability
  floor, flags 5 dry hyper-oxidized WDs for HST/COS carbon follow-up, and documents 277 PEWDD coordinate/Gaia crossmatch errors.
claim_type: null-result
status: candidate
kind: white-dwarf-abundance-null
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-08'
viewer: data-plot
identifiers:
- PEWDD (1604 WDs)
- WD 1232+563
- Gaia J0218+3625
- SDSS J2311-0041
- SDSS J0859+5732
- SDSS J0738+1835
- WD 1611-084
summary_rows:
- label: catalog
  value: 1,604 WDs (3,475 PEWDD records)
  dim: 49 full O-budget · 16 non-levitating C/N/P · 873 meteorites
- label: biosignatures
  value: 0 / 16 Redfield · 0 / 49 biomass
  dim: max Δχ² = 2.8; WD 1611−084 killed (38,500 K levitation)
- label: detect floor
  value: 17–90× below WD precision
  dim: pure crust O excess 0.3–1.5% (0.001–0.007 dex) vs ±26% noise
- label: follow-up (5)
  value: 5 dry H-poor O-excess WDs
  dim: need C/O ≈ 0.30–0.34 if CO₂ ice (unmeasured HST/COS C)
- label: catalog bugs
  value: 277 PEWDD crossmatch errors
  dim: coordinates / Gaia IDs contradicting star designation
viewer_data:
  export_pill: 1,604 WDs · 0 biosignatures · 5 dry O-excess targets · 277 PEWDD bugs
  plot:
    mode: scatter
    x_label: Observed log10(O / Mg) (dex)
    y_label: Steady-State O Excess log10(O_obs / O_rock,FeO) (dex)
    x_min: -0.7
    x_max: 1.75
    y_min: -1.45
    y_max: 1.15
    y_ref: 0.0
    legend_pos: bottom-right
    annotations:
    - x: 1.0
      y: 0.56
      text: 5 Dry H-Poor O-Excess WDs
      align: right
      color: '#dc2626'
    - x: 1.48
      y: 0.96
      text: 7 Water/Ice-Rich WDs
      align: right
      color: '#2563eb'
    - x: 0.86
      y: 0.16
      text: CI Chondrite (+0.26 dex)
      align: center
      color: '#0f766e'
    - x: -0.58
      y: 0.08
      text: 'Photosynthetic crust: +0.001–0.007 dex'
      align: left
      color: '#475569'
    series:
    - label: 5 Dry H-Poor Hyper-Oxidized WDs (HST/COS targets)
      color: '#dc2626'
      style: points
      points:
      - - 0.87
        - 0.384
        - 0.205
      - - 1.11
        - 0.376
        - 0.169
      - - 0.95
        - 0.491
        - 0.163
      - - 0.93
        - 0.474
        - 0.229
      - - 0.89
        - 0.439
        - 0.231
    - label: 7 Water / Kuiper-Belt Volatile O-Excess WDs
      color: '#2563eb'
      style: points
      points:
      - - 1.4
        - 0.74
        - 0.338
      - - 1.4
        - 0.833
        - 0.232
      - - 1.54
        - 0.782
        - 0.277
      - - 1.06
        - 0.486
        - 0.134
      - - 0.96
        - 0.361
        - 0.122
      - - 1.43
        - 0.771
        - 0.163
      - - 0.96
        - 0.38
        - 0.169
    - label: 37 Normal / Core-Rich / Marginal Polluted WDs
      color: '#64748b'
      style: points
      points:
      - - 0.58
        - 0.036
        - 0.154
      - - 0.62
        - 0.208
        - 0.137
      - - 0.44
        - -0.338
        - 0.12
      - - 0.79
        - -0.029
        - 0.368
      - - 0.8
        - 0.057
        - 0.116
      - - 0.78
        - 0.201
        - 0.312
      - - 0.1
        - -0.09
        - 0.132
      - - 0.56
        - -0.135
        - 0.134
      - - 0.0
        - -0.64
        - 0.321
      - - 0.21
        - 0.023
        - 0.334
      - - 0.83
        - 0.223
        - 0.161
      - - 0.75
        - 0.12
        - 0.113
      - - 0.81
        - 0.172
        - 0.159
      - - -0.53
        - -1.239
        - 0.144
      - - 0.8
        - 0.09
        - 0.12
      - - 0.2
        - -0.15
        - 0.231
      - - 0.76
        - 0.228
        - 0.173
      - - 0.77
        - 0.191
        - 0.15
      - - 0.73
        - 0.076
        - 0.144
      - - 0.63
        - -0.214
        - 0.176
      - - 0.6
        - 0.156
        - 0.124
      - - 0.66
        - 0.148
        - 0.231
      - - 0.9
        - 0.205
        - 0.234
      - - 0.42
        - 0.049
        - 0.12
      - - 0.65
        - -0.105
        - 0.249
      - - 1.02
        - 0.277
        - 0.169
      - - 0.12
        - -0.428
        - 0.177
      - - -0.06
        - -0.076
        - 0.158
      - - 0.84
        - 0.382
        - 0.229
      - - 0.01
        - -0.618
        - 0.162
      - - 0.26
        - -0.792
        - 0.237
      - - 0.74
        - 0.21
        - 0.152
      - - 0.7
        - 0.192
        - 0.151
      - - 0.23
        - -0.305
        - 0.175
      - - -0.2
        - -0.381
        - 0.256
      - - 0.69
        - 0.158
        - 0.17
      - - 0.58
        - 0.053
        - 0.173
    - label: Abiotic References (Earth, Mars, BSE, CI, Crust)
      color: '#0f766e'
      style: points
      points:
      - - 0.467
        - -0.131
      - - 0.559
        - -0.056
      - - 0.86
        - 0.26
      - - 0.468
        - -0.001
      - - 1.408
        - 0.009
reproduce:
  command: python3 findings/code/pewdd-1604-white-dwarfs-null/lane8_white_dwarfs.py
  data_inputs: 'PEWDD GitHub release (March 2026; Williams et al. 2024 A&A 691 A352, VizieR J/A+A/691/A352): 3,475 abundance
    records from 132 papers + 873 PEWDD meteorite reference records.'
  files:
  - path: findings/code/pewdd-1604-white-dwarfs-null/lane8_white_dwarfs.py
    label: Complete PEWDD deduplication, 4,000-draw MC O-budget, ΔIW, Redfield, mixing, and outlier pipeline
  - path: findings/code/pewdd-1604-white-dwarfs-null/lane8_wd_anomalies.json
    label: Headline counts, ranked O-excess/ΔIW/Redfield/biomass lists, reference validations, and detectability math (85
      KB)
  - path: findings/code/pewdd-1604-white-dwarfs-null/pewdd_obudget_and_redfield_summary.csv
    label: Derived table of all 49 full-O-budget WDs (65 records), 16 C/N/P WDs, and WD 1611−084 control (31 KB)
  - path: findings/code/pewdd-1604-white-dwarfs-null/pewdd_277_crossmatch_mismatches.csv
    label: Exact list of 277 PEWDD records with coordinate/Gaia vs designation crossmatch errors (19 KB)
credit:
  observed_by: PEWDD / 132 published spectroscopic studies (1987–2026; Williams et al. 2024)
  measured_by: Rhys Sullivan (with AI coding agents)
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: Polluted Exoplanet-hosting White Dwarf Database (PEWDD)
  release: PEWDD GitHub release (March 2026) & VizieR J/A+A/691/A352
  usage_rules: Publicly released scientific catalog (Williams et al. 2024)
known_check:
  date: '2026-12-09'
  sources:
  - PEWDD (Williams et al. 2024, A&A 691 A352; March 2026 release)
  - Doyle et al. 2019, 2020, 2023 (WD oxygen fugacity ΔIW)
  - Hollands et al. 2022; Sahu et al. 2025; Badenas-Agusti et al. 2025
  - Rudnick & Gao 2003; Mumma & Charnley 2011; Alexander et al. 2007
  - arXiv / Skydex
  result: First catalog-wide 4,000-draw Monte Carlo audit of all 1,604 unique PEWDD white dwarfs for photosynthetic O-excess
    and Redfield C:N:P stoichiometry, documenting 5 dry hyper-oxidized HST/COS targets and 277 PEWDD coordinate/Gaia crossmatch
    errors.
reported_to: not yet
---
## Evidence
A uniform 4,000-draw Monte Carlo audit of all **1,604 unique polluted white dwarfs** (`3,475` PEWDD records from `132` papers) benchmarked against `873` meteorites and `8` abiotic end-members finds **zero surviving photosynthetic or Redfield-stoichiometry biosignatures**:
- **Method validation on known Solar System bodies:** Bulk Mars yields `ΔIW = −1.58` (matching literature `~−1.5`); CI chondrite yields `+45%` FeO-basis O excess (`+0.26 dex`) from aqueous alteration, establishing a key abiotic hyper-oxidized precedent; Bulk Silicate Earth sits at `−0.2%` (`−0.001 dex`).
- **Redfield C:N:P stoichiometry null (`0/16`):** Across all 16 non-levitating WDs with `≥ 2` biogenic nutrient ratios, **zero** prefer Redfield–Ho phytoplankton biomass over the best abiotic reference (`GD 378`: `χ²_ν = 13.9` vs `1.4` cometary ice; `G238-44`: `56` vs `10` Halley; `WD 1425+540`: `14.8` vs `3.7` Halley). The single "Redfield-preferred" star in the entire catalog — **`WD 1611−084`** (Barstow 2014) — is a **`38,500 K` DA white dwarf** whose surface C/P/S ratios are governed by radiative levitation and is explicitly rejected as a false positive.
- **Biomass mixing null (`0/49`):** Adding phytoplankton biomass to the 8 abiotic end-members (CI, BSE, Earth core, bulk Earth, continental crust, Halley, cometary ice, chondritic IOM, water ice) improves **zero** of the 49 full-O-budget WDs above `Δχ² = 3.84` (max `Δχ² = 2.8` on `WD 1647+375`, `2.4` on `WD 1425+540`). Removing cometary ice and chondritic IOM previously induced a spurious `Δχ² = 13.5` "biomass" preference on `WD 1647+375`, proving Kuiper-belt volatiles mimic organic C/N if omitted from abiotic baselines.
- **Oxygen excess & 5 dry hyper-oxidized follow-up targets:** Twelve WDs show `P(f_exc,FeO > 0) ≥ 0.95` in both build-up and steady-state phases. Seven are water/Kuiper-belt volatile-rich (`H_avail / H_needed = 1.4–154`, plus H-atmosphere `WD 1647+375`). Five He-atmosphere systems are **H-poor ("dry")** (`H_avail / H_needed = 0.01–0.26`), yet their O excess exceeds even full `Fe₂O₃ + SO₃ + CO₂` photosynthetic oxidation (`P ≈ 0.94–0.99`) and lacks UV carbon measurements — pointing instead to CO/CO₂-rich ice (`C/O ≈ 0.29–0.34`), `3–4` O-sinking times into the declining phase (`~10⁶ yr`), or `0.4–0.5 dex` He-atmosphere O I `7772–7775 Å` systematics.
- **PEWDD database audit (`277` crossmatch bugs):** Deduplicating `3,475` records via `10″` friends-of-friends exposed **277 PEWDD records** whose coordinates or Gaia DR3 IDs contradict their own star designation (archived in `pewdd_277_crossmatch_mismatches.csv`).

## Measured
Summary of the 12 statistically significant O-excess WDs (`P ≥ 0.95` in both build-up and steady-state phases, FeO basis; complete 49-star table in `pewdd_obudget_and_redfield_summary.csv`):

| White Dwarf | Atm | Build-up / Steady `f_exc(FeO)` | `log10(O/Mg)` | `H_avail / H_needed` | Classification / Follow-up |
| --- | --- | --- | --- | --- | --- |
| **WD 1232+563** (Xu 2019) | He | `0.70 / 0.68` | `0.95` | **`0.12`** | **Dry follow-up:** needs `C/O ≥ 0.34` (C unmeasured) |
| **Gaia J0218+3625** (Doyle 2023) | He | `0.61 / 0.58` | `1.11` | **`0.26`** | **Dry follow-up:** needs `C/O ≥ 0.30` (C unmeasured) |
| **SDSS J2311−0041** (Badenas-Agusti 2025) | He | `0.68 / 0.66` | `0.93` | **`0.18`** | **Dry follow-up:** needs `C/O ≥ 0.33` (C unmeasured) |
| **SDSS J0859+5732** (Badenas-Agusti 2025) | He | `0.66 / 0.64` | `0.89` | **`0.04`** | **Dry follow-up:** needs `C/O ≥ 0.32` (C unmeasured) |
| **SDSS J0738+1835** (Dufour 2012) | He | `0.62 / 0.59` (`0.46–0.62`) | `0.87` | **`0.01`** | **Dry follow-up:** needs `C/O ≥ 0.29` (C unmeasured) |
| SDSS J0956+5912 (Hollands 2022) | He | `0.90 / 0.85` | `1.40` | `4.4` | Water-rich (`79%` ice; `D² = 98` vs meteorites) |
| WD 1425+540 (Xu 2017) | He | `0.86 / 0.83` | `1.54` | `154` | Kuiper-belt ice (`54%` cometary ice; `Δχ² = 2.4`) |
| GD 378 (Klein 2021) | He | `0.85 / 0.82` | `1.40` | `21` | Water + cometary ice (`χ²_ν = 1.4`) |
| WD 1647+375 (Sahu 2025) | H | `0.73 / 0.83` | `1.43` | n/a | C/N-rich volatile ice (`Δχ² = 2.8`) |
| GALEX J2339 / J1242+5226 / J1248+1005 | He | `0.65–0.70 / 0.56–0.67` | `0.96–1.06` | `1.4–73` | Water-rich rocky debris |

- **Oxygen fugacity (`ΔIW`):** Across 4,000 MC draws, `34/49` WDs are predominantly fully oxidized (`+∞`), `13/49` are O-deficient (`−∞`), none has `> 51%` finite draws, and finite-draw medians span `−1.9` to `−1.0` (Earth/Mars-like; zero systems have finite `ΔIW > 0`).
- **Multivariate outliers (`log O, Si, Fe, Ca / Mg`):** `10/46` WDs are Bonferroni-significant Mahalanobis outliers against the `873` meteorites; all 10 are standard water-rich (`J0956`, `J1242`), core-rich (`G238-44`, `PG 1015+161`, `WD 1943+163`, `WD 0059+257`), or refractory/Ca-anomalous (`WD 1551+175`, `HS 2253+8023`, `WD 1350−162`, `Gaia J0644−0352`) bodies.

## Inferred
- **Fundamental photosynthetic detectability floor (`17–90×` gap):** Cumulative Earth-like photosynthetic O₂ stored as crustal `Fe³⁺`, sulfate, and atmosphere (`1–5 × 10²¹ mol`) produces an excess of only **`0.3–1.5%` (`0.001–0.007 dex`)** in pure continental crust (`2–9 × 10⁻⁵` in a bulk silicate planet). Against the sample's median `±26%` (`~0.11 dex`) 1σ O-excess uncertainty, even a 100% continental-crust fragment has `S/N ≈ 0.06` (**`17–90×` below current spectroscopic precision**), and living-biomass phosphorus is diluted `~10⁻⁶` below crustal P.

## Confidence
**High (4.5/5 — complete PEWDD catalog audit with 4,000-draw MC propagation & levitation controls).**
- **Computed:** Full deduplication of `3,475` records (`1,604` WDs), 4,000-draw MC error propagation (floored at `0.1 dex`), both build-up and steady-state accretion regimes, radiative-levitation cut (`T_eff ≥ 25,000 K` DA), 8-component abiotic mixing fits, MCD Mahalanobis + Isolation Forest outlier screening, and exact validation against Mars/CI/BSE.
- **Caveats / judgment:** Sinking times are interpolated from the 3 nearest published stars when absent; `ΔIW` assumes ideal mixing (non-ideal `γ_FeO = 1.5` shifts `ΔIW` by `+0.35`, leaving all conclusions unchanged); PEWDD mixes heterogeneous 1D/3D model atmospheres across `132` papers.

## Left out
- **Hot DA white dwarfs (`T_eff ≥ 25,000 K`, including `WD 1611−084` at `38,500 K`):** Excluded from the Redfield stoichiometry ranking because radiative levitation drives surface C/N/P/S ratios.
- **Full `3,475`-row `1.4 MB` raw catalog CSV:** Exceeds Skydex's `500 KB` per-file limit; replaced in `reproduce.files` with compact derived CSVs containing all `49` full-O-budget WDs (`65` records), all `16` Redfield-tested WDs, `WD 1611−084`, and all `277` PEWDD coordinate/Gaia crossmatch mismatch records (`31 KB` + `19 KB`).

## Open questions
- **HST/COS ultraviolet carbon spectroscopy (`C I–II`)** of the **5 dry hyper-oxidized He-atmosphere WDs** (`WD 1232+563`, `Gaia J0218+3625`, `SDSS J2311−0041`, `SDSS J0859+5732`, `SDSS J0738+1835`) will cleanly separate CO/CO₂-rich volatile ice (`C/O ≈ 0.3`) from `0.4–0.5 dex` optical O I `7772–7775 Å` modeling systematics.
- Re-deriving oxygen abundances for those 5 stars with **3D convective-overshoot atmosphere models** (as in Hollands et al. 2022 for `SDSS J0956+5912`) will test how much of the apparent dry O excess is model-dependent.

## Reproduce
Analysis and packaging were prepared with AI coding agents under Rhys Sullivan's direction. The complete pipeline script (`lane8_white_dwarfs.py`), anomalies JSON (`lane8_wd_anomalies.json`, `85 KB`), O-budget/Redfield summary (`pewdd_obudget_and_redfield_summary.csv`, `31 KB`), and PEWDD bug table (`pewdd_277_crossmatch_mismatches.csv`, `19 KB`) are attached under `findings/code/pewdd-1604-white-dwarfs-null/`:
```bash
python3 findings/code/pewdd-1604-white-dwarfs-null/lane8_white_dwarfs.py
```

## Corrections
- `2026-12-09`: Initial Skydex submission packaging the 1,604-WD PEWDD Monte Carlo audit, 5 dry hyper-oxidized HST/COS follow-up targets, radiative-levitation refutation of `WD 1611−084`, and 277 PEWDD crossmatch errata.
