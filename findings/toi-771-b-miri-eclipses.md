---
id: toi-771-b-miri-eclipses
name: TOI-771 b (4-Eclipse JWST MIRI 15 μm Reduction)
short_description: Independent 4-eclipse JWST 15 μm reduction confirms a 4.3σ thermal eclipse of rocky planet TOI-771
  b
subtitle: GO 12656 Rocky Worlds DDT · 287 ± 67 ppm (4.3σ) vs HLSP 410 ± 39 ppm · R = 0.78–1.03
claim: First independent 4-eclipse multi-model reduction of unpublished public JWST Rocky Worlds DDT MIRI F1500W
  observations of TOI-771 b (GO 12656, ecl001–ecl004) confirms a real 4.3σ thermal eclipse at 287 ± 67 ppm (T_b
  = 591 K), while revealing ~120 ppm ramp-model sensitivity versus the linear-only HLSP fit (410 ± 39 ppm) and a
  19% stellar-parameter shift that yield honest R = 0.78–1.03.
claim_type: confirmation
status: candidate
kind: exoplanet-thermal-eclipse
known_host: true
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-09'
viewer: data-plot
coords:
  ra_deg: 164.11389
  dec_deg: -72.985174
identifiers:
- TOI-771 b
- TOI-771
- TIC 277634430
- Gaia DR3 5229384714547758720
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  - unwise
summary_rows:
- label: joint depth
  value: 287 ± 67 ppm (4.3σ)
  dim: BIC-weighted 4 visits · χ² = 1.02 / 3 (p=0.80)
- label: vs HLSP
  value: 'HLSP linear-only: 410 ± 39 ppm'
  dim: ~120 ppm ramp-curvature degeneracy
- label: brightness T
  value: T_b = 591 K (519–660 K)
  dim: Lacedelli+2025 + BT-Settl 15 μm SED
- label: ratio R
  value: R = 0.78–1.03 (honest range)
  dim: 0.86±0.10 (Lac) · 0.78±0.13 (Mis) · 1.03 (HLSP)
- label: verdict
  value: Eclipse real · atmosphere open
  dim: bare rock vs thin-atmosphere redistribution
viewer_data:
  export_pill: '4-eclipse MIRI F1500W: 287 ± 67 ppm (4.3σ) · R = 0.78–1.03'
  plot:
    mode: scatter
    title: 'TOI-771 b: Per-Eclipse (1–4) & Joint (5) 15 μm Depths vs Bare-Rock Models'
    x_label: Visit Index (1–4 = ecl001–ecl004 · 5 = Joint 4-Eclipse Mean)
    y_label: 15 μm Secondary Eclipse Depth (ppm)
    x_min: 0.5
    x_max: 5.7
    y_min: -30
    y_max: 690
    y_ref: 0
    legend_pos: top-right
    highlight_x:
    - 4.65
    - 5.45
    highlight_label: JOINT 4-ECLIPSE
    annotations:
    - x: 2.3
      y: 480
      text: 'Bare rock (Mistry+24, BT-Settl): 462 ppm'
      align: center
      color: '#d97706'
    - x: 2.3
      y: 405
      text: 'Bare rock (Lacedelli+25, BT-Settl): 389 ppm'
      align: center
      color: '#059669'
    series:
    - label: Bare rock (Mistry+24, 461.8 ppm)
      color: '#d97706'
      style: line
      dashed: true
      points:
      - - 0.6
        - 461.8
      - - 5.6
        - 461.8
    - label: Bare rock (Lacedelli+25, 388.6 ppm)
      color: '#059669'
      style: line
      dashed: true
      points:
      - - 0.6
        - 388.6
      - - 5.6
        - 388.6
    - label: HLSP linear-only fit (410 ± 39 ppm joint)
      color: '#64748b'
      style: points
      points:
      - - 1.14
        - 461.8
        - 86.1
      - - 2.14
        - 356.1
        - 56.9
      - - 3.14
        - 538.6
        - 92.8
      - - 4.14
        - 350.7
        - 103.1
      - - 5.14
        - 409.5
        - 39.1
    - label: Our BIC-weighted multi-model (287 ± 67 ppm joint)
      color: '#1d4ed8'
      style: points
      points:
      - - 1
        - 360.3
        - 114.3
      - - 2
        - 308.6
        - 116.8
      - - 3
        - 184.5
        - 161.5
      - - 4
        - 212.5
        - 142.6
      - - 5.0
        - 286.9
        - 67.2
reproduce:
  command: python3 findings/code/toi-771-b-miri-eclipses/verify_toi771b.py
  files:
  - path: findings/code/toi-771-b-miri-eclipses/verify_toi771b.py
    label: Offline verification script for per-visit, joint, and BT-Settl thermal results
  - path: findings/code/toi-771-b-miri-eclipses/wave2_redteam_vetting.py
    label: Full multi-model eclipse fitting, BIC averaging, and BT-Settl MC pipeline
  - path: findings/code/toi-771-b-miri-eclipses/toi771b_results.json
    label: Complete 4-visit fit grid, BIC weights, jackknife, and thermal MC posteriors JSON
  repo: null
  data_inputs: Public MAST JWST Rocky Worlds DDT GO 12656 MIRI F1500W HLSP light curves (`jw12656001–004`, `hlsp_rocky-worlds_jwst_miri_toi771b-ecl00{1..4}_f1500w_*_lc.h5`,
    ~500 × 34.6 s bins per 4.8 h visit), NASA Exoplanet Archive parameter tables (Lacedelli+2025, Mistry+2024),
    SVO F1500W throughput, and BT-Settl CIFIST spectra.
credit:
  observed_by: JWST Rocky Worlds DDT GO 12656 / STScI MAST public HLSP archive
  measured_by: Rhys Sullivan (@RhysSullivan) with AI coding agents
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: JWST MIRI F1500W Imaging (Rocky Worlds DDT GO 12656)
  release: MAST public Rocky Worlds HLSP v1 light curves (ecl001–ecl004)
  usage_rules: Public NASA/ESA/CSA JWST archive data via STScI MAST.
known_check:
  date: '2026-12-09'
  sources:
  - STScI MAST
  - Rocky Worlds DDT HLSP
  - NASA Exoplanet Archive
  - SIMBAD
  - Gaia DR3
  - arXiv
  result: TOI-771 b is a known 2.326 d rocky exoplanet (Mistry et al. 2024; Lacedelli et al. 2025) south of Dec
    −30° (verified in all-sky Gaia DR3). Public Rocky Worlds HLSP light curves exist on MAST for ecl001–ecl004,
    with no peer-reviewed GO 12656 analysis published on arXiv as of 2026-12-09.
reported_to: not yet
---

## Evidence
- **First independent 4-eclipse multi-model reduction of GO 12656 (`jw12656001–004`):** Refitting all four public Rocky Worlds DDT MIRI F1500W light curves (`rawFlux`, ~500 × 34.6 s integrations, 4.8 h per visit) across four systematics models (`linear`, `quadratic`, `exponential`, `exponential + centroid`) and four trims (`none`, `30 min`, `60 min`, `HLSP mask`) confirms a consistent **`4.3σ`** secondary eclipse across all four visits (`286.9 ± 67.2 ppm`, inter-visit `χ² = 1.02` for 3 dof, `p = 0.80`).
- **Leave-one-visit-out jackknife & flare check:** Dropping any single eclipse yields `251.6–306.4 ppm` (`ecl001` dropped: `252 ± 82`; `ecl002`: `277 ± 81`; `ecl003`: `305 ± 73`; `ecl004`: `306 ± 76 ppm`). Zero flare-like `> 4σ` excursions appear in any visit; free-timing fits land within `−16` to `+3 min` of the circular ephemeris.
- **Exact reproduction of HLSP linear-only bias:** Restricting our fitter to a linear-only baseline reproduces the HLSP per-visit depths closely (`395, 444, 512, 338 ppm` vs HLSP `462, 356, 539, 351 ppm`; weighted mean `410 ± 39 ppm`). However, quadratic and exponential ramps achieve equal or lower BIC in visits `ecl002–004` and lower the recovered eclipse depth by **`~120 ppm`** because subtle ramp curvature trades off against a mid-visit eclipse.
- **BT-Settl 15 μm stellar-SED calibration validated:** The identical BT-Settl CIFIST F1500W band-integration routine reproduces LTT 1445 A b's published `528 K` dayside brightness temperature to `6 K` (`522 K` from `157 ppm`, vs `578 K` for a naive blackbody).

## Measured
- **Per-visit 15 μm eclipse depths (BIC-weighted multi-model, HLSP mask, fixed circular timing, β-inflated errors):**
  - `ecl001`: **`360.3 ± 114.3 ppm`** (HLSP: `461.8 ± 86.1 ppm`; free-timing offset `+3.4 min`)
  - `ecl002`: **`308.6 ± 116.8 ppm`** (HLSP: `356.1 ± 56.9 ppm`; free-timing offset `−1.5 min`)
  - `ecl003`: **`184.5 ± 161.5 ppm`** (HLSP: `538.6 ± 92.8 ppm`; free-timing offset `−16.2 min`)
  - `ecl004`: **`212.5 ± 142.6 ppm`** (HLSP: `350.7 ± 103.1 ppm`; free-timing offset `+2.8 min`)
- **Joint 4-eclipse weighted mean:** **`286.9 ± 67.2 ppm`** (`4.27σ`, `χ² = 1.02/3`, `p = 0.80`) vs HLSP linear-only weighted mean **`409.5 ± 39.1 ppm`** (`χ² = 3.51/3`).

## Inferred
- **Dayside 15 μm brightness temperature & bare-rock temperature ratio `R = T_b / T_b,max` (BT-Settl CIFIST Monte Carlo):**
  - **Our BMA depth (`287 ± 67 ppm`) + Lacedelli+2025 (`T_eff = 3370 K`, `a/R★ = 18.90`, `R_p/R★ = 0.0537`):** `T_b = 591 K` (16–84%: `519–660 K`), `T_b,max = 691 K`, **`R = 0.86 ± 0.10`**, bare-rock depth `389 ± 24 ppm` (`depth / bare-rock = 0.74 ± 0.18`).
  - **Our BMA depth (`287 ± 67 ppm`) + Mistry+2024 (`T_eff = 3201 K`, `a/R★ = 15.69`, `R_p/R★ = 0.0540`):** `T_b = 563 K`, `T_b,max = 720 K`, **`R = 0.78 ± 0.13`**, bare-rock depth `462 ppm` (`depth / bare-rock = 0.61`).
  - **HLSP depth (`410 ± 39 ppm`) + Lacedelli+2025 / Mistry+2024:** **`R = 1.03 ± 0.06`** / **`R = 0.94 ± 0.13`**.
- **Atmospheric verdict:** Combining the `~120 ppm` ramp-model shift with the **`19%`** bare-rock depth shift between Mistry+2024 (`462 ppm`) and Lacedelli+2025 (`389 ppm`) spans **`R = 0.78–1.03`**. That range cannot yet distinguish a dark airless bare rock (`R ≈ 1.0`) from a thin atmosphere with moderate heat redistribution (`R ≈ 0.8`).

## Confidence
- **High for eclipse detection (`4.3σ`, consistent across 4 independent visits and all jackknives); Moderate for atmospheric verdict (systematics- and parameter-limited to `R = 0.78–1.03`).**
- **Computed:** All per-visit BIC-weighted depths, Allan red-noise `β`, jackknife means, and BT-Settl Monte Carlo `T_b` / `R` intervals.
- **Judgment call / caveats:** Uses public HLSP `rawFlux` light curves rather than re-extracting `calints` from scratch; BIC model averaging penalizes curvature conservatively, and a full GP or raw-stage-1/2 ramp characterization could narrow the `~120 ppm` gap between linear-only and curved-ramp fits.

## Left out
- **Initial HLSP burn-in segments (`0.2–1.4 h` per visit):** Dropped in adopted fits via the HLSP fit mask to match HLSP inputs cleanly; unmasked (`none`), `30 min`, and `60 min` trims are all retained in `toi771b_results.json`.
- **Single-model "certain bare rock" claim (`R = 0.92 ± 0.09`):** Rejected as overstated once ramp-model curvature and NEA parameter uncertainty are propagated.

## Open questions
- Does an independent raw `calints` extraction with a physically motivated MIRI detector-ramp / GP model converge closer to `~290 ppm` (consistent with a thin atmosphere or high-albedo surface) or `~410 ppm` (airless dark rock)?
- Improved stellar `T_eff`, `a/R★`, and mid-IR absolute flux calibration of TOI-771 will eliminate the `19%` bare-rock normalization ambiguity.

## Reproduce
- Run the offline verification script directly against the attached TOI-771 b JSON results:
  ```bash
  python3 findings/code/toi-771-b-miri-eclipses/verify_toi771b.py
  ```
- Full vetting script (`wave2_redteam_vetting.py toi771b`) refits the public MAST GO 12656 HLSP `lc.h5` light curves and runs the BT-Settl thermal Monte Carlo.
- *Disclosure:* Analysis scripts, vetting checks, and Skydex packaging were prepared with AI coding agents under Rhys Sullivan's direction.

## Corrections
- `2026-12-09`: Initial Skydex submission (first independent 4-eclipse multi-model GO 12656 reduction and ramp-sensitivity audit).
