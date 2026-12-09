---
id: jwst-hst-54-planet-bvoc-refutation
name: 54-Planet JWST/HST BVOC Null & K2-18 b / GJ 357 b Audits
batch_count: 54
short_description: 4,164 BVOC tests across 54 planets yield 0 temperate detections; K2-18 b 9.9 μm feature is a
  1.2σ artifact
subtitle: 355 JWST/HST spectra (54 planets) · K2-18 b 5-pipeline MIRI audit · GJ 357 b calints re-reduction
claim: Uniform sweep of 355 public JWST/HST spectra across 54 exoplanets (4,164 BVOC/biosignature tests) yields
  0 robust temperate detections ≥3σ; multi-pipeline audit refutes K2-18 b DMS/DMDS and reduces its 9.9 μm residual
  to a 1.2σ correlated single-transit/single-bin artifact (p_global = 0.38–1.0), and independent GJ 357 b MIRI re-reduction
  gives 160 ± 54 ppm (R = 1.24 ± 0.25, +0.95σ above bare rock).
claim_type: null-result
status: candidate
kind: exoplanet-biosignature-refutation
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-09'
viewer: data-plot
identifiers:
- K2-18 b
- GJ 357 b
- TOI-270 d
- TRAPPIST-1 e
- WASP-39 b
summary_rows:
- label: 54-planet sweep
  value: 0 robust temperate BVOCs ≥ 3σ
  dim: 355 spectra (276 JWST, 79 HST) · 4,164 tests
- label: K2-18 b DMS
  value: ≤ 1.9σ inflated in all joint fits
  dim: 29 spectra · MIRI-only collapses to 0.35σ (SPARTA)
- label: K2-18 b 9.9 μm
  value: 131 ± 105 ± 42 ppm (1.2σ)
  dim: 5 pipelines share 1 transit (r = 0.64) · p_glob ≥ 0.38
- label: GJ 357 b E1
  value: 160 ± 54 ppm · R = 1.24 ± 0.25
  dim: +0.95σ vs bare rock · white-noise floor ~18 ppm
- label: controls
  value: H2O/CO2/CH4/SO2 recovered
  dim: WASP-39 b 33σ H2O / 17σ CO2 · TOI-270 d 12σ CH4
viewer_data:
  export_pill: '54 planets: 0 temperate BVOCs · K2-18 b 9.9 μm = 1.2σ (r = 0.64)'
  plot:
    mode: spectrum
    title: 'K2-18 b: All 5 Unique GO 2722 MIRI LRS Abiotic-Baseline Residuals (5.1–11.9 μm)'
    x_label: Wavelength (μm)
    y_label: Abiotic-Baseline Residual (ppm)
    x_min: 5.0
    x_max: 12.1
    y_min: -580
    y_max: 580
    y_ref: 0
    legend_pos: top-left
    highlight_x:
    - 9.65
    - 10.15
    highlight_label: 9.9 μm (1.2σ combined)
    annotations:
    - x: 9.9
      y: 465
      text: '9.9 μm single-bin bump: 1.2σ combined (p_global = 0.38–1.0)'
      align: right
      color: '#dc2626'
    - x: 7.4
      y: -440
      text: 5 pipelines share 1 MIRI transit (mean residual r = 0.64)
      align: center
      color: '#475569'
    series:
    - label: Madhusudhan+25 JExoRES (0.7σ)
      color: '#1d4ed8'
      style: line+points
      points:
      - - 5.776
        - 10.4
        - 82.0
      - - 6.033
        - -50.7
        - 87.3
      - - 6.269
        - -101.3
        - 73.8
      - - 6.492
        - -65.8
        - 104.3
      - - 6.701
        - 22.4
        - 85.3
      - - 6.918
        - 125.1
        - 97.2
      - - 7.144
        - 141.3
        - 71.5
      - - 7.361
        - -130.5
        - 89.6
      - - 7.568
        - -23.8
        - 80.3
      - - 7.783
        - 114.0
        - 94.3
      - - 8.005
        - -30.3
        - 121.5
      - - 8.219
        - 63.7
        - 114.9
      - - 8.425
        - -33.6
        - 118.3
      - - 8.637
        - 9.7
        - 106.2
      - - 8.857
        - -117.5
        - 126.0
      - - 9.07
        - -10.7
        - 131.2
      - - 9.276
        - -240.1
        - 141.4
      - - 9.487
        - -125.6
        - 147.7
      - - 9.705
        - 85.3
        - 149.6
      - - 9.915
        - 174.8
        - 160.2
      - - 10.118
        - -38.8
        - 178.0
      - - 10.326
        - 133.9
        - 191.8
      - - 10.539
        - 41.0
        - 215.9
      - - 10.745
        - 333.0
        - 224.5
      - - 10.956
        - -111.5
        - 271.3
      - - 11.171
        - -230.1
        - 302.1
      - - 11.38
        - 139.9
        - 386.7
      - - 11.584
        - -276.0
        - 443.7
      - - 11.791
        - 309.5
        - 458.6
    - label: Madhusudhan+25 JexoPipe (1.2σ)
      color: '#7c3aed'
      style: points
      points:
      - - 5.776
        - -27.7
        - 92.4
      - - 6.032
        - -94.6
        - 103.9
      - - 6.269
        - -73.9
        - 67.8
      - - 6.491
        - -164.6
        - 119.3
      - - 6.701
        - -12.9
        - 103.5
      - - 6.918
        - 108.4
        - 89.1
      - - 7.144
        - 177.3
        - 75.3
      - - 7.36
        - -160.3
        - 93.9
      - - 7.568
        - 2.7
        - 83.8
      - - 7.783
        - 162.3
        - 93.3
      - - 8.005
        - 9.2
        - 145.0
      - - 8.219
        - -37.3
        - 131.6
      - - 8.424
        - -48.6
        - 126.9
      - - 8.637
        - -81.0
        - 150.4
      - - 8.857
        - -129.4
        - 137.6
      - - 9.069
        - 46.8
        - 145.1
      - - 9.275
        - -175.9
        - 162.7
      - - 9.487
        - -119.0
        - 175.9
      - - 9.704
        - 192.9
        - 181.7
      - - 9.915
        - 278.5
        - 197.8
      - - 10.118
        - 93.9
        - 206.4
      - - 10.326
        - 62.4
        - 221.8
      - - 10.539
        - -123.6
        - 279.8
      - - 10.745
        - 366.6
        - 341.9
      - - 10.956
        - 274.1
        - 337.8
      - - 11.171
        - 0.6
        - 428.5
      - - 11.38
        - -81.7
        - 442.4
      - - 11.584
        - -432.0
        - 463.4
      - - 11.791
        - 290.3
        - 740.8
    - label: Luque+25 Eureka (1.2σ)
      color: '#059669'
      style: points
      points:
      - - 5.125
        - 0.0
        - 97.3
      - - 5.375
        - -19.0
        - 49.7
      - - 5.625
        - 14.0
        - 60.3
      - - 5.875
        - 50.0
        - 50.3
      - - 6.125
        - -110.3
        - 73.1
      - - 6.375
        - -103.3
        - 48.5
      - - 6.625
        - 52.0
        - 72.6
      - - 6.875
        - 114.9
        - 73.1
      - - 7.125
        - 127.4
        - 63.2
      - - 7.375
        - -8.6
        - 70.9
      - - 7.625
        - -57.0
        - 70.8
      - - 7.875
        - 9.8
        - 75.3
      - - 8.125
        - 36.6
        - 89.8
      - - 8.375
        - -23.2
        - 104.3
      - - 8.625
        - -55.3
        - 86.3
      - - 8.875
        - -172.4
        - 109.6
      - - 9.125
        - -7.3
        - 109.8
      - - 9.375
        - -86.6
        - 113.8
      - - 9.625
        - -103.1
        - 132.1
      - - 9.875
        - 199.4
        - 126.7
      - - 10.125
        - 12.0
        - 155.1
      - - 10.375
        - 282.5
        - 174.1
      - - 10.625
        - 84.5
        - 168.0
      - - 10.875
        - 311.4
        - 166.4
      - - 11.125
        - -169.8
        - 232.8
      - - 11.375
        - -83.7
        - 296.8
      - - 11.625
        - -373.6
        - 354.4
      - - 11.875
        - -26.9
        - 406.2
    - label: Luque+25 exoTEDRF (0.9σ)
      color: '#d97706'
      style: points
      points:
      - - 5.125
        - 0.0
        - 45.8
      - - 5.375
        - -8.4
        - 46.5
      - - 5.625
        - 63.0
        - 55.7
      - - 5.875
        - 8.6
        - 51.5
      - - 6.125
        - -1.5
        - 55.8
      - - 6.375
        - -123.1
        - 55.8
      - - 6.625
        - 42.7
        - 61.3
      - - 6.875
        - 78.1
        - 64.6
      - - 7.125
        - 31.5
        - 59.7
      - - 7.375
        - -17.9
        - 68.8
      - - 7.625
        - -67.4
        - 75.2
      - - 7.875
        - -36.9
        - 75.0
      - - 8.125
        - 79.6
        - 76.7
      - - 8.375
        - -16.5
        - 89.8
      - - 8.625
        - -185.2
        - 94.8
      - - 8.875
        - -118.8
        - 97.1
      - - 9.125
        - 32.0
        - 98.5
      - - 9.375
        - -179.7
        - 107.5
      - - 9.625
        - -92.0
        - 114.4
      - - 9.875
        - 144.5
        - 117.5
      - - 10.125
        - 159.0
        - 138.2
      - - 10.375
        - 315.4
        - 145.6
      - - 10.625
        - 323.6
        - 182.8
      - - 10.875
        - 88.2
        - 216.9
      - - 11.125
        - 156.6
        - 272.7
      - - 11.375
        - -202.5
        - 307.3
      - - 11.625
        - -78.6
        - 333.8
      - - 11.875
        - 31.8
        - 436.6
    - label: Luque+25 SPARTA (1.8σ)
      color: '#dc2626'
      style: line+points
      points:
      - - 5.125
        - 0.0
        - 39.8
      - - 5.375
        - -4.3
        - 41.4
      - - 5.625
        - -1.3
        - 46.1
      - - 5.875
        - 11.6
        - 43.3
      - - 6.125
        - 6.5
        - 48.8
      - - 6.375
        - -57.9
        - 48.2
      - - 6.625
        - 44.5
        - 52.6
      - - 6.875
        - -24.4
        - 57.1
      - - 7.125
        - 102.2
        - 53.5
      - - 7.375
        - -24.9
        - 58.2
      - - 7.625
        - -11.7
        - 63.9
      - - 7.875
        - -31.2
        - 66.4
      - - 8.125
        - 14.6
        - 69.4
      - - 8.375
        - 19.1
        - 67.3
      - - 8.625
        - -193.1
        - 77.1
      - - 8.875
        - -69.1
        - 87.8
      - - 9.125
        - -70.6
        - 84.7
      - - 9.375
        - 39.2
        - 89.0
      - - 9.625
        - -73.2
        - 95.4
      - - 9.875
        - 289.3
        - 103.6
      - - 10.125
        - -16.4
        - 115.5
      - - 10.375
        - 129.2
        - 127.1
      - - 10.625
        - 48.5
        - 159.1
      - - 10.875
        - 114.0
        - 186.4
      - - 11.125
        - -55.0
        - 236.1
      - - 11.375
        - 170.4
        - 243.0
      - - 11.625
        - -33.7
        - 299.4
      - - 11.875
        - -179.9
        - 365.7
reproduce:
  command: python3 findings/code/jwst-hst-54-planet-bvoc-refutation/verify_bvoc_redteam.py
  files:
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/verify_bvoc_redteam.py
    label: Offline verification script for 54-planet inventory, K2-18 b, and GJ 357 b audits
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/wave2_redteam_vetting.py
    label: K2-18 b 5-pipeline independence/look-elsewhere audit & GJ 357 b calints refitter
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/lane3_jwst_bvoc.py
    label: 54-planet JWST/HST BVOC matched-filter, jackknife, and TLS-proxy pipeline
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/lane3_spectra_inventory.csv
    label: Full 355-spectrum provenance catalog across 54 planets (NEA + 16 Zenodo records)
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/lane3_k218b_by_reduction.csv
    label: K2-18 b species significance across all 29 individual & joint reductions
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/lane3_k218b_dms_dmds_robustness.csv
    label: K2-18 b DMS/DMDS robustness table (raw, inflated, jackknife, TLS, opacity swap)
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/lane3_robustness.csv
    label: 213 candidate tests across all 6 robustness variants
  - path: findings/code/jwst-hst-54-planet-bvoc-refutation/k218b_gj357b_redteam.json
    label: Complete K2-18 b multi-pipeline residuals, correlation matrix, and GJ 357 b fits JSON
  repo: null
  data_inputs: 'Public NASA Exoplanet Archive `spectra` table (281 spectra), 16 Zenodo community reduction records
    (74 spectra: Schmidt+2025, Luque+2025, Benneke+2024, Espinoza+2025, COMPASS, etc.), NASA-PSG/HITRAN + PNNL/PICASO
    + NIST IR cross-sections, and public MAST JWST GO 3730 `jw03730027001` (`phot.ecsv` and `calints`) for GJ 357
    b.'
credit:
  observed_by: JWST (GO 2722, GO 3730, GTO/GO programs) & HST / STScI MAST, NASA Exoplanet Archive, Zenodo community
    teams
  measured_by: Rhys Sullivan (@RhysSullivan) with AI coding agents
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: JWST (NIRISS/NIRSpec/NIRCam/MIRI) + HST (WFC3/STIS) archival spectra & MIRI TSO
  release: NEA spectra table + 16 Zenodo records + MAST GO 3730 public release (as of 2026-12-09)
  usage_rules: Public NASA/ESA/CSA JWST & HST data and open Zenodo reductions.
known_check:
  date: '2026-12-09'
  sources:
  - NASA Exoplanet Archive
  - Zenodo (16 records)
  - STScI MAST
  - arXiv (Madhusudhan+25, Luque+25, Schmidt+25, Zgraggen+26)
  result: Synthesizes all 355 publicly available JWST/HST temperate-world spectra as of 2026-12-09. Independently
    audits published K2-18 b MIRI DMS/DMDS claims (Madhusudhan+2025; Luque+2025) and GJ 357 b's Hot Rocks VI 15
    μm eclipse (Zgraggen+2026), adding the 5-pipeline correlation/look-elsewhere proof for K2-18 b's 9.9 μm bump
    and a direct `jw03730027001` `calints`/stage-3 re-reduction of GJ 357 b.
reported_to: not yet
---

## Evidence
- **Uniform 54-planet JWST/HST BVOC null (`355` spectra, `4,164` tests):** Sweeping `276` JWST and `79` HST spectra (`51` planets with `T_eq < 750 K` plus hot controls `WASP-39 b`, `HD 209458 b`, `WASP-107 b`) against 12 candidate biosignature/BVOC gases (isoprene, DMS, DMDS, CH₃Cl, CH₃Br, O₃, N₂O, CH₃OH, OCS, α-/β-pinene, limonene) over a 7-gas abiotic baseline recovers all benchmark abiotic detections (`WASP-39 b`: H₂O `32.9σ`, CO₂ `16.9σ`, CO `11.5σ`, SO₂ `6.8σ`; `TOI-270 d`: CH₄ `12.9σ`, CO₂ `7.0σ`; `K2-18 b`: CH₄ `3.2–5.7σ`; `GJ 9827 d`: H₂O `4.2σ`; `GJ 1214 b`: CO₂ `3.4σ`). After error inflation, leave-one-bin-out jackknife, TLS proxy, PICASO opacity swap, extended 500 K CH₄/C₂H₆ baseline, and coarser binning, **zero temperate-planet BVOC tests remain `≥ 3σ`** (and on hot control `WASP-39 b`, model inadequacy produces false `≥ 3σ` BVOC hits in `27/264` tests up to `10σ`).
- **K2-18 b DMS/DMDS refutation across 29 spectra:** MIRI-only "DMS/DMDS" peaks only in Madhusudhan+2025 JexoPipe (`3.70σ` raw, `2.87σ` inflated, requiring physically absurd `DMS / CH₄ = 10⁸`) and collapses to **`0.35σ`** in Luque+2025 SPARTA. Once NIRISS+NIRSpec anchor CH₄, every joint fit falls to **`≤ 2.25σ` raw, `≤ 1.9σ` inflated, `≤ 1.9σ` jackknife** (`0.0σ` jackknife in Schmidt+2025).
- **K2-18 b `9.9 μm` residual proven to be a `1.2σ` correlated single-transit/single-bin artifact:** Hashing all 12 MIRI-containing datasets shows only **5 unique reductions** (NEA copies and Zenodo `16277833` are byte-identical duplicates), all reducing the **single** MAST GO 2722 MIRI LRS transit (`2024-04-25/26`). Their continuum-subtracted residuals correlate at mean **`r = 0.64`** (`0.37–0.86`). Adding a free MIRI slope and curvature collapses the strongest joint fit (SPARTA) from `3.84σ` to `1.95σ` (`0.75–1.29σ` in the other three joints; `0.32–1.35σ` model-agnostic quadratic MIRI-only). Dropping the single **`9.875 μm`** bin drops SPARTA-joint from `3.49` to `1.62σ` and Luque Eureka to `−0.88σ`. A 20,000-trial look-elsewhere scan (`5.6–11.7 μm`) gives **`p_global = 0.38–1.0`** across all five reductions. Combining the correlated reductions without dividing statistical error by `√N` yields **`131 ± 105 (stat) ± 42 (pipeline) ppm` = `1.2σ`**.
- **GJ 357 b `R = 1.41` (`5.9σ`) super-bare-rock audit (`jw03730027001`):** Independent re-reduction of the sole public MAST MIRI F1500W eclipse (`2024-05-11`, `8,125` integrations) via both MAST stage-3 `phot.ecsv` (`160 ± 54 ppm`, BIC-weighted over `lin/quad/exp/exp_cen`, 30-min trim, free timing) and custom `calints` aperture photometry (`r = 3–7 px`: `137–235 ± 42–82 ppm`) shows that the visit's ideal **white-noise floor is `~18 ppm`** (`188 ppm` rms per `29 s` bin) — demonstrating that Zgraggen+2026's quoted **`±12.7 ppm`** error lies below the visit's white-noise limit. Using our depth with BT-Settl CIFIST (`T_b,★ = 2959 K` at 15 μm, which reproduces Zgraggen's `923 K` from `200.5 ppm` to `3 K`) gives **`R = 1.24 ± 0.25`** (`+0.95σ` above bare rock).

## Measured
- **54-planet BVOC sweep:** `355` harvested spectra (`281` NEA + `74` Zenodo), `347` modeled datasets (`52` planets), `4,164` BVOC tests: `369` nominal `≥ 2σ` (vs `~95` Gaussian expectation); **`0`** temperate tests survive all robustness variants at `≥ 3σ`; only `8` non-absurd tests survive at `2.0–2.43σ` (all on hot giant `TOI-5205 b`, stellar-contaminated `TRAPPIST-1 e`, or single-detector `TOI-270 d` NRS1 that drops to `0.17–1.23σ` in multi-instrument joints).
- **K2-18 b `9.9 μm` bump (`z_inflated` across nuisance complexity: offset-only / `+ slope` / `+ slope + curvature`):**
  - Luque SPARTA joint: `3.84` / `2.51` / `1.95`
  - Luque exoTEDRF joint: `1.87` / `1.52` / `0.75`
  - Luque Eureka joint: `1.65` / `1.43` / `1.29`
  - Madhusudhan joint: `1.15` / `1.26` / `1.15`
  - 5 unique MIRI-only reductions: `0.68–1.77` / `0.91–1.80` / `1.08–1.64`
  - Combined correlated 5-pipeline estimate: **`131.1 ± 105.0 (stat) ± 41.8 (pipeline) ppm` (`1.16σ`; naive independent `2.60σ`)**.
- **GJ 357 b (`jw03730027001`, 2024-05-11):** Independent BIC-weighted depth **`160.3 ± 53.8 ppm`** (fixed-timing range `6–164 ppm`; free timing `+10` to `+30 min` from Oddo+2023; `calints` `r = 3–7 px` range `137–235 ppm` with `±42–82 ppm` errors; white-noise floor `~18 ppm`).

## Inferred
- **No credible exoplanet BVOC or photosynthetic-disequilibrium biosignature** exists in the public JWST/HST record as of December 2026 (`O₃ + CH₄` never exceeds `1.5σ` anywhere; `TOI-270 d` and `K2-18 b` CH₄ + CO₂ detections are consistent with abiotic mini-Neptune/magma-ocean chemistry, and `TOI-270 d` also shows `4.3–4.8σ` CO).
- **K2-18 b `9.9 μm` excess:** Classified as **`likely-artifact`** (single-transit, single-bin noise fluctuation amplified only when a fixed NIR continuum is stitched to one pipeline's MIRI reduction).
- **GJ 357 b dayside excess:** With our `160 ± 54 ppm` depth and BT-Settl 15 μm stellar flux, **`R = 1.24 ± 0.25`** (`+0.95σ` above bare rock for Oddo+2023; `1.05–1.29` across Luque+2019, Kokori+2023, Adams Redai+2025). Classified as **`needs-more-data`** rather than a confirmed super-bare-rock anomaly.

## Confidence
- **High (4.5/5 for K2-18 b 5-pipeline audit & GJ 357 b direct `calints`/stage-3 re-reduction; Moderate-High for the 54-planet sweep given the analytic isothermal opacity caveat).**
- **Computed:** All 4,164 Wilks boundary-LRT scores, jackknife drops, 5-pipeline correlation matrix (`mean r = 0.64`), 20,000-trial look-elsewhere `p_global`, and GJ 357 b eclipse fits / white-noise floor / BT-Settl Monte Carlo.
- **Judgment call / caveats:** The 54-planet sweep uses a fast analytic isothermal ln-opacity forward model (no full P–T retrieval or photochemistry) and a blackbody+water TLS proxy rather than PHOENIX grids; cross-section mismatches between PSG and PICASO (`2–3×` in strong bands) are mitigated via the swapped-opacity robustness variant.

## Left out
- **Unavailable / proprietary datasets (as of 2026-12-09):** `GJ 12 b` and `LP 791-18 d` JWST spectra were not public on NEA/Zenodo; K2-18 b `jw02372-o006` (observed 2025-12-09, releases 2026-12-10) is NIRSpec G395H (`2.9–5.2 μm`) and cannot test `9.9 μm`.
- **Wavelengths `< 0.6 μm`:** Excluded from the `0.6–12.9 μm` ln-opacity sweep (NIST BVOC cross-sections are zero `< 2.5 μm`).
- **Exo.MAST spectra API:** Returned empty for all targets including WASP-39 b (retired service).

## Open questions
- Only an **independent second MIRI LRS transit** of K2-18 b can directly test whether any real excess exists near `9.9 μm`.
- A **second MIRI F1500W eclipse** of GJ 357 b (or publication of the full systematics/timing covariance matrix behind Zgraggen+2026's `±12.7 ppm` precision) is required to determine whether its dayside truly exceeds the bare-rock limit.

## Reproduce
- Run the offline verification script directly against the attached 355-spectrum inventory and red-team vetting JSON:
  ```bash
  python3 findings/code/jwst-hst-54-planet-bvoc-refutation/verify_bvoc_redteam.py
  ```
- Full pipelines: `lane3_jwst_bvoc.py` (54-planet BVOC sweep) and `wave2_redteam_vetting.py` (`k218b`, `gj357b`).
- *Disclosure:* Analysis pipelines, vetting scripts, and Skydex packaging were prepared with AI coding agents under Rhys Sullivan's direction.

## Corrections
- `2026-12-09`: Initial Skydex submission (54-planet JWST/HST BVOC null, K2-18 b 5-pipeline 9.9 μm refutation, and GJ 357 b MIRI eclipse audit).
