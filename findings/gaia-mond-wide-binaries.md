---
id: gaia-mond-wide-binaries
name: Gaia DR4 Wide-Binary Gravity Test (Newton/GR vs. MOND)
short_description: 1,554 triple-cleaned wide binaries match Newton/GR over MOND
subtitle: N = 1,554 triple-cleaned DR4 gold binaries vs 4,819 rejected triples · 0.5–20 kAU
claim: After removing 4,819 hidden triple stars using Gaia DR4 7-table astrometry and IPD cuts, wide binaries at 5–20 kAU
  match Newtonian/GR gravity (Γ = 0.986 ± 0.045, -0.31σ from GR) and disfavor QUMOND by 3.9–4.4σ.
claim_type: null-result
status: candidate
kind: wide-binary-gravity-test
moving: false
discoverer: Joshua Wolk (@WoshuaJolk)
discovered_date: '2026-12-02'
viewer: data-plot
summary_rows:
- label: 5–20 kAU
  value: Γ = 0.986 ± 0.045
  dim: N = 281 gold · -0.31σ vs GR
- label: vs QUMOND
  value: -4.43σ Simple · -3.93σ MLS
  dim: Δχ² = 19.7 / 15.5 against MOND
- label: control
  value: '0.5–2 kAU: Γ = 1.012 ± 0.031'
  dim: N = 805 Newtonian calibrator
- label: triples
  value: 4,819 hidden triples removed
  dim: explains apparent DR3 boost
viewer_data:
  export_pill: '5–20 kAU: Γ = 0.986 ± 0.045 (-4.4σ vs QUMOND)'
  plot:
    mode: scatter
    x_label: Projected Separation s (kAU, log scale)
    y_label: Velocity Boost Factor Γ = v_obs / v_Newton
    x_log: true
    x_min: 0.5
    x_max: 28.0
    y_min: 0.68
    y_max: 1.74
    y_ref: 1.0
    legend_pos: bottom-left
    highlight_x:
    - 5.0
    - 20.0
    highlight_label: MOND WEAK-GRAVITY ZONE (5–20 kAU)
    annotations:
    - x: 14.5
      y: 1.19
      text: QUMOND (+19%)
      align: left
      color: '#6d28d9'
    - x: 14.5
      y: 1.0
      text: Newton / GR
      align: left
      color: '#475569'
    series:
    - label: QUMOND Simple
      color: '#7c3aed'
      style: line
      dashed: true
      points:
      - - 0.735
        - 1.0094
      - - 1.381
        - 1.0284
      - - 2.61
        - 1.0771
      - - 4.132
        - 1.1313
      - - 6.003
        - 1.1766
      - - 8.947
        - 1.1881
      - - 14.227
        - 1.1895
    - label: QUMOND MLS
      color: '#a78bfa'
      style: line
      dashed: true
      points:
      - - 0.735
        - 1.0003
      - - 1.381
        - 1.0112
      - - 2.61
        - 1.0533
      - - 4.132
        - 1.1087
      - - 6.003
        - 1.1545
      - - 8.947
        - 1.1654
      - - 14.227
        - 1.1684
    - label: Rejected DR4 triples (4,819)
      color: '#d97706'
      style: points
      points:
      - - 0.896
        - 1.2284
        - 0.0181
      - - 3.012
        - 1.4027
        - 0.0352
      - - 8.505
        - 1.5406
        - 0.049
    - label: DR3-style cuts
      color: '#64748b'
      style: points
      points:
      - - 0.955
        - 1.0255
        - 0.0132
      - - 2.988
        - 1.0623
        - 0.0171
      - - 8.997
        - 1.1473
        - 0.0257
    - label: DR4 7-table gold (N=1,554)
      color: '#1d4ed8'
      style: line+points
      points:
      - - 0.735
        - 1.025
        - 0.045
      - - 1.381
        - 1.0005
        - 0.0427
      - - 2.61
        - 1.027
        - 0.0286
      - - 4.132
        - 0.9854
        - 0.0555
      - - 6.003
        - 1.0184
        - 0.0732
      - - 8.947
        - 0.9975
        - 0.065
      - - 14.227
        - 0.8709
        - 0.1146
reproduce:
  command: cc -O3 -shared -fPIC pair_engine.c -lm -o libpair_engine.so && cc -O3 -shared -fPIC mond_engine.c -lm -o libmond_engine.so && python3 step5_analyze_gr_vs_mond.py
  data_inputs: ESA Gaia DR4 public archive (~200 MB intermediate Parquet/NPZ cache fetched via step1-step4)
  files:
  - path: findings/code/gaia-mond-wide-binaries/README.md
    label: Build & run guide
  - path: findings/code/gaia-mond-wide-binaries/step5_analyze_gr_vs_mond.py
    label: Main 7-table veto, GR vs QUMOND chi2 & bootstrap analysis
  - path: findings/code/gaia-mond-wide-binaries/mond_engine.c
    label: C Monte Carlo engine (1M orbits, QUMOND Simple & MLS with Galactic EFE)
  - path: findings/code/gaia-mond-wide-binaries/pair_engine.c
    label: C wide-binary pair finder with exact 3D spherical perspective correction
  - path: findings/code/gaia-mond-wide-binaries/results.json
    label: Complete derived results JSON (all bins, veto cuts & robustness checks)
  - path: findings/code/gaia-mond-wide-binaries/step1_fetch_gbms_multiples.py
    label: Step 1 fetch Gaia DR4 GbmsMultiples
  - path: findings/code/gaia-mond-wide-binaries/step2_stream_rv_regions.py
    label: Step 2 stream 300 GaiaSourceWithRv regions
  - path: findings/code/gaia-mond-wide-binaries/step3_fetch_nss_veto.py
    label: Step 3 fetch 7-table DR4 NSS/ResolvedPair/EB veto sets
  - path: findings/code/gaia-mond-wide-binaries/step4_stream_allg_regions.py
    label: Step 4 stream 24 all-G regions (RV-bias cross-check)
  - path: findings/code/gaia-mond-wide-binaries/selected_300_regions.json
    label: Exact 300 Gaia DR4 HEALPix regions streamed
credit:
  observed_by: ESA Gaia DR4
  measured_by: Joshua Wolk
  found_by: Joshua Wolk
data:
  survey: Gaia DR4
  release: DR4
  usage_rules: public archive
known_check:
  date: '2026-12-02'
  sources:
  - Gaia DR3/DR4 wide-binary literature
  result: First Gaia DR4 7-table triple-cleaned test across 0.5–20 kAU.
reported_to: not yet
---

## Evidence
Using Gaia DR4's 7-table non-single-star, epoch-astrometry, and IPD quality flags removes 4,819 hidden hierarchical triples (which themselves show an elevated apparent Γ across 0.5–20 kAU). In the cleaned strict-IPD gold sample (N = 1,554 total; N = 281 in the 5–20 kAU weak-gravity regime), the background-subtracted velocity boost factor is Γ = 0.986 ± 0.045, matching Newtonian/GR gravity (-0.31σ, χ² = 1.33 / 3 dof) while rejecting QUMOND Simple by -4.43σ (Δχ² = 19.66) and QUMOND MLS by -3.93σ (Δχ² = 15.53).

## Measured
- Newtonian control (0.5–2.0 kAU, N = 805): Γ = 1.012 ± 0.031 (+0.39σ vs GR).
- Transition regime (2.0–5.0 kAU, N = 468): Γ = 1.018 ± 0.025 (+0.72σ vs GR).
- Weak-gravity MOND regime (5.0–20.0 kAU, N = 281): Γ = 0.986 ± 0.045 (self-calibrated: 0.974 ± 0.044; Hwang+22 eccentricity prior: 1.004 ± 0.046).
