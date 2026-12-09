---
id: lhs-1140-b-miri-eclipse3
name: LHS 1140 b (JWST MIRI 15 μm Eclipse 3 & Joint Fit)
short_description: Nov 2026 JWST 15 μm Eclipse 3 of LHS 1140 b yields a 99 ± 38 ppm joint depth matching a bare
  rock
subtitle: GO 12498 · Nov 11 2026 raw calints reduction · Joint 3-eclipse 99 ± 38 ppm (T_b = 302 K)
claim: Independent raw-calints reduction of the freshly public 2026-11-11 JWST MIRI F1500W Eclipse 3 of temperate
  super-Earth LHS 1140 b (GO 12498) yields 151 +108/−104 ppm (GP) and 120 ± 50 ppm (parametric), giving a joint
  3-eclipse depth of 99 ± 38 ppm (T_b = 302 +32/−38 K) consistent with a bare rock (+0.5σ) while disfavoring thick
  CO2/Earth atmospheres at 2.2–2.4σ (below 3σ).
claim_type: null-result
status: candidate
kind: exoplanet-thermal-eclipse
known_host: true
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-09'
viewer: data-plot
coords:
  ra_deg: 11.248632
  dec_deg: -15.274109
identifiers:
- LHS 1140 b
- LHS 1140
- GJ 3053
- TIC 92226327
- Gaia DR3 2371032916186181760
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - legacy
  - unwise
summary_rows:
- label: joint 3-ecl
  value: 99 ± 38 ppm (T_b = 302 +32/−38 K)
  dim: 95% CI 24–174 ppm · +0.5σ vs bare rock
- label: eclipse 3
  value: 151 +108/−104 (GP) · 120 ± 50 (param)
  dim: jw12498003001 (2026-11-11) raw calints
- label: vs thick CO2
  value: +2.2σ to +2.4σ (not yet 3σ)
  dim: bare rock 82 ppm · CO2/Earth 9–14 ppm
- label: E2 flare
  value: 1,816 ppm flare decays across E2
  dim: explains E1/E2 HLSP tension (p=0.09 w/ E3)
- label: audit finds
  value: 4 px PSF-ring bias · LHS 1140 c overlap
  dim: GO 6543 v2 unflagged ~2,789 ppm c transit
viewer_data:
  export_pill: 'E3 calints: 120 ± 50 ppm (param) / 151 ± 106 (GP) · Joint 99 ± 38 ppm'
  plot:
    mode: timeseries
    title: 'LHS 1140 b: Nov 11 2026 JWST MIRI F1500W Eclipse 3 Detrended Light Curve'
    x_label: Time from Predicted Mid-Eclipse (hours)
    y_label: Detrended Relative Flux ΔF (ppm)
    x_min: -3.6
    x_max: 4.9
    y_min: -320
    y_max: 260
    y_ref: 0
    legend_pos: top-right
    highlight_x:
    - -1.058
    - 1.058
    highlight_label: ECLIPSE WINDOW (T14 = 2.116 h)
    annotations:
    - x: 0.0
      y: -235
      text: 'E3 parametric: 120 ± 50 ppm (GP: 151 +108/−104)'
      align: center
      color: '#1d4ed8'
    - x: 2.8
      y: -145
      text: 'Joint 3-eclipse: 99 ± 38 ppm (bare rock 82 ppm)'
      align: center
      color: '#059669'
    series:
    - label: Fiducial parametric fit (poly2+cen4, 120.6 ppm)
      color: '#dc2626'
      style: line
      points:
      - - -3.45
        - -0.0
      - - -3.3579
        - -0.0
      - - -3.2657
        - -0.0
      - - -3.1736
        - -0.0
      - - -3.0815
        - -0.0
      - - -2.9893
        - -0.0
      - - -2.8972
        - -0.0
      - - -2.8051
        - -0.0
      - - -2.7129
        - -0.0
      - - -2.6208
        - -0.0
      - - -2.5287
        - -0.0
      - - -2.4365
        - -0.0
      - - -2.3444
        - -0.0
      - - -2.2522
        - -0.0
      - - -2.1601
        - -0.0
      - - -2.068
        - -0.0
      - - -1.9758
        - -0.0
      - - -1.8837
        - -0.0
      - - -1.7916
        - -0.0
      - - -1.6994
        - -0.0
      - - -1.6073
        - -0.0
      - - -1.5152
        - -0.0
      - - -1.423
        - -0.0
      - - -1.3309
        - -0.0
      - - -1.2388
        - -0.0
      - - -1.1466
        - -0.0
      - - -1.0545
        - -0.7
      - - -0.9624
        - -79.56
      - - -0.8702
        - -120.55
      - - -0.7781
        - -120.55
      - - -0.686
        - -120.55
      - - -0.5938
        - -120.55
      - - -0.5017
        - -120.55
      - - -0.4096
        - -120.55
      - - -0.3174
        - -120.55
      - - -0.2253
        - -120.55
      - - -0.1331
        - -120.55
      - - -0.041
        - -120.55
      - - 0.0511
        - -120.55
      - - 0.1433
        - -120.55
      - - 0.2354
        - -120.55
      - - 0.3275
        - -120.55
      - - 0.4197
        - -120.55
      - - 0.5118
        - -120.55
      - - 0.6039
        - -120.55
      - - 0.6961
        - -120.55
      - - 0.7882
        - -120.55
      - - 0.8803
        - -120.55
      - - 0.9725
        - -69.45
      - - 1.0646
        - -0.0
      - - 1.1567
        - -0.0
      - - 1.2489
        - -0.0
      - - 1.341
        - -0.0
      - - 1.4331
        - -0.0
      - - 1.5253
        - -0.0
      - - 1.6174
        - -0.0
      - - 1.7096
        - -0.0
      - - 1.8017
        - -0.0
      - - 1.8938
        - -0.0
      - - 1.986
        - -0.0
      - - 2.0781
        - -0.0
      - - 2.1702
        - -0.0
      - - 2.2624
        - -0.0
      - - 2.3545
        - -0.0
      - - 2.4466
        - -0.0
      - - 2.5388
        - -0.0
      - - 2.6309
        - -0.0
      - - 2.723
        - -0.0
      - - 2.8152
        - -0.0
      - - 2.9073
        - -0.0
      - - 2.9994
        - -0.0
      - - 3.0916
        - -0.0
      - - 3.1837
        - -0.0
      - - 3.2758
        - -0.0
      - - 3.368
        - -0.0
      - - 3.4601
        - -0.0
      - - 3.5522
        - -0.0
      - - 3.6444
        - -0.0
      - - 3.7365
        - -0.0
      - - 3.8287
        - -0.0
      - - 3.9208
        - -0.0
      - - 4.0129
        - -0.0
      - - 4.1051
        - -0.0
      - - 4.1972
        - -0.0
      - - 4.2893
        - -0.0
      - - 4.3815
        - -0.0
      - - 4.4736
        - -0.0
      - - 4.5657
        - -0.0
      - - 4.6579
        - -0.0
      - - 4.75
        - -0.0
    - label: E3 raw calints binned (~19 min, r=5.69 px)
      color: '#1d4ed8'
      style: points
      points:
      - - -3.3237
        - -45.5
        - 72.5
      - - -3.0082
        - 74.8
        - 79.0
      - - -2.6907
        - 228.2
        - 72.4
      - - -2.3732
        - 5.3
        - 72.1
      - - -2.0557
        - -160.6
        - 71.6
      - - -1.7383
        - -139.9
        - 75.2
      - - -1.4208
        - -110.1
        - 80.7
      - - -1.1033
        - -18.8
        - 74.2
      - - -0.7858
        - -2.0
        - 71.6
      - - -0.4684
        - -136.7
        - 81.7
      - - -0.1509
        - -169.9
        - 75.4
      - - 0.1666
        - -121.1
        - 84.0
      - - 0.4841
        - -119.8
        - 70.3
      - - 0.8015
        - -177.9
        - 74.3
      - - 1.117
        - 38.3
        - 78.6
      - - 1.4345
        - 113.5
        - 66.4
      - - 1.752
        - 96.9
        - 81.5
      - - 2.0695
        - 109.5
        - 79.9
      - - 2.3869
        - -87.2
        - 64.4
      - - 2.7044
        - 2.3
        - 75.4
      - - 3.0219
        - -116.6
        - 68.8
      - - 3.3394
        - -33.2
        - 78.8
      - - 3.6568
        - 35.8
        - 69.6
      - - 3.9743
        - 15.9
        - 79.1
      - - 4.2918
        - 2.4
        - 78.2
      - - 4.6093
        - -31.8
        - 80.0
reproduce:
  command: python3 findings/code/lhs-1140-b-miri-eclipse3/verify_lhs1140b.py
  files:
  - path: findings/code/lhs-1140-b-miri-eclipse3/verify_lhs1140b.py
    label: Offline verification script for E3, HLSP E1/E2, and joint 3-eclipse verdict
  - path: findings/code/lhs-1140-b-miri-eclipse3/e3_binned_lightcurve.csv
    label: 26-bin detrended Eclipse 3 F1500W light curve & model table
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_eclipse3.py
    label: Main parametric grid, aperture-differential, and flare-refit pipeline
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_extract.py
    label: Custom raw calints 12-segment aperture photometry & cosmic-ray cleaner
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_gp.py
    label: celerite2 Matern-3/2 GP + emcee MCMC sampler
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_final.py
    label: Joint 3-eclipse KDE posterior & thermal model comparison
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_eclipse3.json
    label: Final joint posterior, GP systematics, and thermal model table JSON
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_eclipse3_gp.json
    label: Per-run GP posterior summaries (trims, apertures, E1/E2 masks)
  - path: findings/code/lhs-1140-b-miri-eclipse3/wave2_lhs1140b_eclipse3_parametric.json
    label: 27-model × 6-trim parametric grid, Allan β, and aperture differential JSON
  repo: null
  data_inputs: 'Public MAST JWST Rocky Worlds DDT GO 12498 MIRI F1500W SUB256: Eclipse 3 `jw12498003001` (2026-11-11,
    12 `*_mirimage_calints.fits` segments, 2,192 × 14.38 s integrations, CAL_VER 3.0.0, `jwst_1584.pmap`) plus public
    Rocky Worlds HLSP light curves for E1 (`ecl001`) and E2 (`ecl002`), and MAST GO 6543 NIRISS/SOSS Visit 2 `x1dints`
    for the simultaneous LHS 1140 c transit audit.'
credit:
  observed_by: JWST Rocky Worlds DDT GO 12498 & GO 6543 / STScI MAST public archive
  measured_by: Rhys Sullivan (@RhysSullivan) with AI coding agents
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: JWST MIRI F1500W Imaging (Rocky Worlds DDT GO 12498) + NIRISS/SOSS (GO 6543)
  release: MAST public calints (2026-11-11, CAL_VER 3.0.0) & Rocky Worlds HLSP E1/E2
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
  result: LHS 1140 b is a known temperate super-Earth (Dittmann et al. 2017; Cadieux et al. 2024). Rocky Worlds
    HLSP products cover E1 and E2; Eclipse 3 (`jw12498003001`, observed 2026-11-11) had no HLSP light curve or published
    analysis on arXiv as of 2026-12-09.
reported_to: not yet
---

## Evidence
- **First independent `calints` reduction of freshly public Eclipse 3 (`jw12498003001`, 2026-11-11):** Reducing all 12 MIRI F1500W `calints` cubes (2,192 integrations, 14.38 s cadence) with DQ masking (`55,039` pixel-samples), 5σ temporal cosmic-ray replacement (`2,999` samples), 10×-oversampled centroid-tracked aperture photometry (`r = 5.694 px`, `20–35 px` sky annulus), and a 27-model × 6-trim parametric grid plus `celerite2` Matérn-3/2 GP gives consistent positive eclipse depths across all methods (`120 ± 50 ppm` parametric, `151 +108/−104 ppm` GP stat+sys).
- **STScI `phot.ecsv` vs custom `calints` check:** The default STScI `phot.ecsv` lacks temporal outlier rejection and contains ~10 cosmic-ray dips (`−1` to `−5 ppt`), yielding `−576 ± 321 ppm` raw (`4,931 ppm` rms) and `166 ± 41 ppm` (`758 ppm` rms) after 5σ clipping; our custom extraction cuts scatter to `690 ppm` rms (`673 ppm` after `poly2+cen4` detrending, `β = 1.16`). A sky-annulus eclipse fit returns `−6.5 ± 10.5 ppm`, confirming no background artifact.
- **4 px PSF-ring aperture bias uncovered:** An aperture-differential test (`F(r)/F(4 px)`) proves that the minimum-rms aperture (`r = 4.0 px`) sits in the MIRI dark Airy ring and is biased **`41–124 ppm` deeper** than every other radius at **`2.7–4.8σ`**. Using the *a priori* `r = 5.694 px` aperture agrees within `~2σ` with `r = 3, 5, 6, 7 px`.
- **HLSP Eclipse 2 flare explains the E1/E2 tension:** Inspecting the HLSP astrophysical models reveals that **both** E1 and E2 contain large stellar flares: E1 peaks at `1,492 ppm` (`0.17 h` before mid-eclipse) and E2 peaks at **`1,816 ppm`** (`1.6 h` before mid-eclipse, decaying across the entire eclipse window). E3 (`151 +108/−104 ppm`) sits on E1 (`−0.05σ` from E1, `+1.4σ` from E2), bringing the 3-eclipse scatter to `χ² = 4.79/2` (`p = 0.09`).
- **Ancillary finding — unflagged simultaneous transit of LHS 1140 c in GO 6543 Visit 2:** Independent audit of MAST GO 6543 NIRISS/SOSS Visit 2 (`jw06543-o002` `x1dints`) uncovers an unflagged achromatic **`~2,789 ppm`** dip starting mid-transit of LHS 1140 b; a two-planet fit with `P_c = 3.7779 d` gives `R_p/R★ = 0.0528`, `a/R★ = 26.8`, `T_c = 2460304.70774 BJD_TDB` (`χ²_ν = 1.01`). Ignoring it biases LHS 1140 b's visit-2 depth from `5,468` to `6,422 ppm`.

## Measured
- **Eclipse 3 (`jw12498003001`, predicted `t_mid = 2461356.03113 BJD_TDB`, `T14 = 2.116 h`):**
  - Adopted GP (`celerite2` Matérn-3/2, 30 min trim, `stat + sys` with `σ_trim = 12 ppm`, `σ_ap = 44 ppm`): **`150.6 +107.5/−103.5 ppm`** (`150.2 ± 96 ppm` stat-only).
  - Fiducial parametric (`poly2 + cen4`, 30 min trim, `β = 1.16`): **`119.9 ± 43.6 ppm`** white (`±50.3 ppm` β-inflated; prayer-bead `σ = 58.2 ppm`; BIC-weighted averages across trims `84–121 ppm`).
  - Flare search in E3: no E1/E2-scale flare; one out-of-eclipse `4.6σ` micro-flare candidate at `BJD 2461355.914` (`−2.8 h` from mid-eclipse); masking shifts depth by `−6 ppm`.
- **HLSP E1 & E2 (`F★ = 9.181 ± 0.060 mJy`, `T_b,★(15 μm) = 2710 K`):** E1 `156.6 ± 51.3 ppm`; E2 `−26.4 ± 69.1 ppm`. Independent flare-masked GP refits give E1 `66 +95/−108 ppm` and E2 `−12 +225/−172 ppm`.
- **Joint 3-eclipse posterior (product KDE, flat depth prior):**
  - **Adopted (HLSP E1 × HLSP E2 × our GP E3 stat+sys):** **`99.4 ± 38.0 ppm`** (`95%` interval `24.2–174.0 ppm`; `99.865%` lower bound `−15.5 ppm`; `P(depth ≤ 0) = 0.005`).
  - **Robustness across all 5 joint combinations:** `81–106 ppm` (HLSP E1×E2 only: `91 ± 41 ppm`; GP flare-masked all-3: `105 +78/−81 ppm`; direct parametric joint MCMC: `106 +35/−37 ppm`).

## Inferred
- **15 μm brightness temperature (for `R_p = 1.730 R⊕`, `d = 14.99 pc`, `a/R★ = 95.34`, measured `F★ = 9.18 mJy`):** **`T_b = 302 +32/−38 K`** (`1.22 ± 0.47 ×` zero-albedo bare rock).
- **Atmospheric model comparisons (joint posterior tail probabilities):**
  - Bare rock (`A_B = 0`, instant re-radiation): `82 ppm` (`285 K`) → **`+0.5σ`** (`p_tail = 0.34`, fully consistent).
  - Bare rock (`A_B = 0.2`): `67 ppm` (`270 K`) → `+0.8σ` (`p_tail = 0.20`).
  - Isothermal full redistribution (`A_B = 0`, no 15 μm band): `32 ppm` (`224 K`) → `+1.8σ` (`p_tail = 0.040`).
  - Thick CO₂ (15 μm band at skin temperature, `A_B = 0–0.3`): `14–9 ppm` (`189–172 K`) → **`+2.2σ` to `+2.4σ`** (`p_tail = 0.013–0.009`).
  - Scaled Earth analog (`T_b` ratio `224/353 K`, Wachiraphan+2026): `12 ppm` (`181 K`) → **`+2.3σ`** (`p_tail = 0.011`).
- **Verdict:** Consistent with a bare-rock dayside, but thick CO₂/N₂/Earth-like atmospheres are only disfavored at `2.2–2.4σ` (**not excluded at 3σ**). Filed strictly as a bounded null result awaiting visits 005–009.

## Confidence
- **High (4/5 — independent raw `calints` reduction with GP + parametric + aperture-differential cross-checks; 2.2–2.4σ atmospheric tension awaits additional visits).**
- **Computed:** All Eclipse 3 depths, Allan `β`, prayer-bead errors, aperture-differential z-scores (`2.7–4.8σ`), joint KDE posterior, and model tail probabilities.
- **Judgment call / caveats:** The adopted joint error (`±38 ppm`) is still dominated by HLSP E1/E2 (`±41 ppm` alone) whose depths depend on flare modeling; atmosphere benchmarks are idealized (isothermal / semi-grey skin temperature / Earth scaling) rather than full radiative-transfer grids.

## Left out
- **Minimum-rms `r = 4.0 px` aperture:** Rejected as primary because aperture-differential photometry proves a `2.7–4.8σ` PSF-ring depth bias.
- **First 30 min of Eclipse 3:** Trimmed in fiducial fits for detector settling (`0–90 min` trims are retained in `wave2_lhs1140b_eclipse3_parametric.json` and folded into `σ_trim = 12 ppm`).
- **GP-with-flare chains on E1/E2:** Did not converge (`acceptance < 0.08`, `τ_ac > 2,000` over 30k steps due to GP–flare degeneracy); reported only as an unconverged cross-check (`81 +62/−66 ppm`).

## Open questions
- Scheduled GO 12498 visits `005–009` will cut the joint uncertainty below `~25 ppm`, pushing the bare-rock vs thick-CO₂ test past `3σ` and testing whether E2's negative depth was purely a flare-model residual.
- Full radiative-transfer CO₂/N₂/H₂O atmospheric grids (e.g., PICASO / petitRADTRANS) and joint flare-marginalized reductions of all visits will refine the atmospheric upper bounds.

## Reproduce
- Run the offline verification script directly against the attached result files:
  ```bash
  python3 findings/code/lhs-1140-b-miri-eclipse3/verify_lhs1140b.py
  ```
- Full pipeline entry point `wave2_lhs1140b_eclipse3.py` (`extract|grid|gp|final`) operates on public MAST `jw12498003001` `calints` and Rocky Worlds HLSP E1/E2 `lc.h5` products.
- *Disclosure:* Analysis scripts, MCMC runs, and Skydex packaging were prepared with AI coding agents under Rhys Sullivan's direction.

## Corrections
- `2026-12-09`: Initial Skydex submission (Eclipse 3 `calints` reduction, joint 3-eclipse fit, E2 flare & 4 px PSF-ring findings, and GO 6543 Visit 2 LHS 1140 c overlap note).
