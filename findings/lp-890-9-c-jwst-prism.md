---
id: lp-890-9-c-jwst-prism
name: LP 890-9 c (16-Visit JWST NIRSpec PRISM Spectrum)
short_description: Flat 16-transit JWST spectrum of habitable-zone super-Earth LP 890-9 c rules out H2-rich atmospheres
subtitle: GO 7073 · 16 NIRSpec PRISM transits (0.7–5.0 μm) · H2-rich ruled out ≥8σ · 33 s TTVs confirmed
claim: Independent 16-transit JWST NIRSpec PRISM (GO 7073) transmission spectrum of habitable-zone super-Earth LP
  890-9 c is flat across 0.7–5.0 μm (39 ppm/bin conservative), ruling out H2-rich atmospheres at ≥8σ and clear μ
  ≤ 15 atmospheres at ≥4.9σ with no molecular, BVOC, or limb-asymmetry detections.
claim_type: null-result
status: candidate
kind: exoplanet-transmission-spectrum
known_host: true
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-08'
viewer: data-plot
coords:
  ra_deg: 64.13091
  dec_deg: -28.315791
identifiers:
- LP 890-9 c
- SPECULOOS-2 c
- TOI-4306 c
- LP 890-9
- TIC 44898913
- Gaia DR3 4886243456388510720
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
summary_rows:
- label: spectrum
  value: Flat · χ² = 42.0 / 42
  dim: 16 PRISM visits · 39 ppm/bin inflated
- label: H2-rich / μ≤15
  value: Ruled out ≥8σ / ≥4.9σ
  dim: 1–300× solar, clouds to 0.1 mbar
- label: BVOC 3σ ULs
  value: < 59 ppm isoprene · < 66 ppm DMS
  dim: 0 species > +2σ; 99% 100-ppm recovery
- label: limb asym
  value: Δr = +19 ± 29 km (null)
  dim: '|Δr| < 107 km (3σ) · p = 0.41 vs zero'
- label: TTVs
  value: 33 s peak-to-peak (χ² = 281/14)
  dim: independent match to ~35 s (2609.05312)
viewer_data:
  export_pill: 16-visit JWST PRISM · flat (39 ppm/bin) · H2-rich ruled out ≥8σ
  plot:
    mode: spectrum
    title: 'LP 890-9 c: 16-Visit JWST NIRSpec PRISM Transmission Spectrum (0.7–5.0 μm)'
    x_label: Wavelength (μm)
    y_label: Transit Depth (Rp/R★)² (ppm)
    x_min: 0.65
    x_max: 5.05
    y_min: 6050
    y_max: 7250
    y_ref: 6667.0
    legend_pos: top-right
    highlight_x:
    - 4.1
    - 4.5
    annotations:
    - x: 2.75
      y: 7130
      text: H2-rich models ruled out ≥8σ
      align: center
      color: '#dc2626'
    - x: 4.3
      y: 6350
      text: 4.1–4.5 μm droop (also in b control)
      align: right
      color: '#64748b'
    series:
    - label: H2-rich 1× solar (clear, ruled out)
      color: '#ef4444'
      style: line
      dashed: true
      points:
      - - 0.75
        - 6119.8
      - - 0.85
        - 6157.1
      - - 0.95
        - 6364.0
      - - 1.05
        - 6256.1
      - - 1.15
        - 6515.4
      - - 1.25
        - 6361.9
      - - 1.35
        - 6699.0
      - - 1.45
        - 6701.0
      - - 1.55
        - 6507.4
      - - 1.65
        - 6588.9
      - - 1.75
        - 6606.3
      - - 1.85
        - 6868.3
      - - 1.95
        - 6818.9
      - - 2.05
        - 6529.4
      - - 2.15
        - 6511.9
      - - 2.25
        - 6887.4
      - - 2.35
        - 6927.0
      - - 2.45
        - 6718.3
      - - 2.55
        - 6956.2
      - - 2.65
        - 7087.8
      - - 2.75
        - 7050.2
      - - 2.85
        - 6918.6
      - - 2.95
        - 6849.7
      - - 3.05
        - 6772.5
      - - 3.15
        - 6876.1
      - - 3.25
        - 7076.0
      - - 3.35
        - 7096.1
      - - 3.45
        - 6982.0
      - - 3.55
        - 6846.5
      - - 3.65
        - 6743.6
      - - 3.75
        - 6686.4
      - - 3.85
        - 6624.2
      - - 3.95
        - 6595.2
      - - 4.05
        - 6544.0
      - - 4.15
        - 6461.5
      - - 4.25
        - 6695.9
      - - 4.35
        - 6463.1
      - - 4.45
        - 6301.2
      - - 4.55
        - 6275.8
      - - 4.65
        - 6323.7
      - - 4.75
        - 6355.9
      - - 4.85
        - 6450.1
      - - 4.95
        - 6416.0
    - label: H2-rich 100× solar (clear, ruled out)
      color: '#f59e0b'
      style: line
      dashed: true
      points:
      - - 0.75
        - 6242.0
      - - 0.85
        - 6329.6
      - - 0.95
        - 6479.4
      - - 1.05
        - 6411.4
      - - 1.15
        - 6571.9
      - - 1.25
        - 6478.9
      - - 1.35
        - 6682.2
      - - 1.45
        - 6683.6
      - - 1.55
        - 6567.2
      - - 1.65
        - 6616.4
      - - 1.75
        - 6626.9
      - - 1.85
        - 6783.5
      - - 1.95
        - 6754.1
      - - 2.05
        - 6576.8
      - - 2.15
        - 6558.0
      - - 2.25
        - 6794.9
      - - 2.35
        - 6818.5
      - - 2.45
        - 6693.9
      - - 2.55
        - 6835.6
      - - 2.65
        - 6915.0
      - - 2.75
        - 6894.3
      - - 2.85
        - 6813.6
      - - 2.95
        - 6772.4
      - - 3.05
        - 6726.3
      - - 3.15
        - 6788.0
      - - 3.25
        - 6906.7
      - - 3.35
        - 6918.5
      - - 3.45
        - 6851.1
      - - 3.55
        - 6770.5
      - - 3.65
        - 6709.0
      - - 3.75
        - 6674.8
      - - 3.85
        - 6637.6
      - - 3.95
        - 6620.1
      - - 4.05
        - 6589.4
      - - 4.15
        - 6559.1
      - - 4.25
        - 6969.7
      - - 4.35
        - 6799.5
      - - 4.45
        - 6588.6
      - - 4.55
        - 6431.5
      - - 4.65
        - 6456.0
      - - 4.75
        - 6478.0
      - - 4.85
        - 6548.4
      - - 4.95
        - 6511.6
    - label: LP 890-9 c (16-visit PRISM, inflated 1σ)
      color: '#1d4ed8'
      style: points
      points:
      - - 0.75
        - 6573.2
        - 34.8
      - - 0.85
        - 6658.9
        - 30.1
      - - 0.95
        - 6681.0
        - 27.1
      - - 1.05
        - 6672.3
        - 14.7
      - - 1.15
        - 6684.1
        - 15.2
      - - 1.25
        - 6669.2
        - 15.7
      - - 1.35
        - 6682.1
        - 16.1
      - - 1.45
        - 6657.9
        - 14.2
      - - 1.55
        - 6686.3
        - 20.2
      - - 1.65
        - 6692.3
        - 16.0
      - - 1.75
        - 6699.7
        - 18.9
      - - 1.85
        - 6701.9
        - 16.7
      - - 1.95
        - 6684.3
        - 20.1
      - - 2.05
        - 6662.1
        - 17.7
      - - 2.15
        - 6675.2
        - 21.9
      - - 2.25
        - 6687.8
        - 19.2
      - - 2.35
        - 6678.2
        - 17.6
      - - 2.45
        - 6675.1
        - 19.4
      - - 2.55
        - 6711.4
        - 22.7
      - - 2.65
        - 6680.3
        - 20.6
      - - 2.75
        - 6714.0
        - 33.4
      - - 2.85
        - 6679.3
        - 33.3
      - - 2.95
        - 6666.3
        - 27.7
      - - 3.05
        - 6659.1
        - 26.0
      - - 3.15
        - 6616.3
        - 25.7
      - - 3.25
        - 6683.8
        - 25.0
      - - 3.35
        - 6633.0
        - 25.7
      - - 3.45
        - 6580.6
        - 24.5
      - - 3.55
        - 6672.1
        - 26.3
      - - 3.65
        - 6653.9
        - 27.0
      - - 3.75
        - 6679.2
        - 34.3
      - - 3.85
        - 6639.4
        - 33.2
      - - 3.95
        - 6630.9
        - 29.8
      - - 4.05
        - 6638.8
        - 36.7
      - - 4.15
        - 6586.8
        - 39.1
      - - 4.25
        - 6629.9
        - 34.5
      - - 4.35
        - 6554.6
        - 40.8
      - - 4.45
        - 6505.9
        - 41.0
      - - 4.55
        - 6568.6
        - 59.7
      - - 4.65
        - 6586.6
        - 50.2
      - - 4.75
        - 6604.1
        - 50.7
      - - 4.85
        - 6555.6
        - 49.3
      - - 4.95
        - 6539.0
        - 69.1
reproduce:
  command: python3 findings/code/lp-890-9-c-jwst-prism/verify_lp890_9c.py
  files:
  - path: findings/code/lp-890-9-c-jwst-prism/verify_lp890_9c.py
    label: Offline verification script for all spectrum, BVOC, limb, and TTV numbers
  - path: findings/code/lp-890-9-c-jwst-prism/wave2_lp890_9c_prism.py
    label: Full 16-visit PRISM white-light, spectroscopic, injection, and limb pipeline
  - path: findings/code/lp-890-9-c-jwst-prism/wave2_lp890_9c.json
    label: Complete 43-bin spectrum, per-visit depths, model curves, BVOC tests, limb & TTV JSON
  - path: findings/code/lp-890-9-c-jwst-prism/wave2_lp890_9c_bcontrol.json
    label: 8-visit LP 890-9 b same-star control pipeline output JSON
  repo: null
  data_inputs: 'Public MAST JWST GO 7073 (PI Lustig-Yaeger) Level-3 NIRSpec PRISM/CLEAR SUB512 NRSRAPID `*_x1dints.fits`
    (CAL_VER 3.0.0, CRDS `jwst_1584.pmap`): 17 LP 890-9 c visits (2025-08-20 to 2026-09-30; 16 retained after dropping
    overlapping b-transit visit o058) and 8 LP 890-9 b control visits (o041–o048).'
credit:
  observed_by: JWST GO 7073 (PI J. Lustig-Yaeger) / STScI MAST public archive
  measured_by: Rhys Sullivan (@RhysSullivan) with AI coding agents
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: JWST NIRSpec PRISM/CLEAR (GO 7073)
  release: MAST public Level-3 x1dints (CAL_VER 3.0.0, jwst_1584.pmap)
  usage_rules: Public NASA/ESA/CSA JWST archive data via STScI MAST / AWS stpubdata.
known_check:
  date: '2026-12-09'
  sources:
  - NASA Exoplanet Archive
  - SIMBAD
  - Gaia DR3
  - arXiv (2609.05312, 2609.05301)
  - MAST
  result: LP 890-9 c is a known transiting habitable-zone super-Earth (Delrez et al. 2022). GO 7073 data have been
    used in published TTV and exomoon studies (arXiv:2609.05312, arXiv:2609.05301), which our 33 s TTVs independently
    confirm; no public 16-visit GO 7073 transmission spectrum of LP 890-9 c was found on arXiv or NEA as of 2026-12-09.
reported_to: not yet
---

## Evidence
- **16-visit public JWST NIRSpec PRISM reduction (`GO 7073`):** Sixteen clean transits of LP 890-9 c (0.7–5.0 μm, 43 × 0.1 μm bins, divide-white common-mode correction, Pont+2006 time-averaging β scaling) stack to a flat transmission spectrum (`χ² = 95.7/42` formal; `42.0/42`, `p = 0.47` after conservative `×1.51` global inflation to `39 ppm/bin` median error).
- **Injection–recovery & repeatability:** Injecting `100 ppm` H₂O and CO₂ signals directly into every visit's spectroscopic light curves recovers **99%** of the injected amplitude with adopted smooth-λ limb darkening (97% with free LD). Every individual visit agrees with the 16-visit stack (`χ²` `p = 0.12–0.74`), and per-visit blue-minus-red slopes stay within `±2.1σ`.
- **Diagnostic trap caught (grazing `b = 0.676` free-LD degeneracy):** Fitting limb-darkening coefficients freely per bin produces a strong depth–`u₁` correlation (`r = 0.91`), creating a spurious `5.6σ` "2.7 μm H₂O" feature on a 7-visit subset. Fixing LD to a smooth quadratic-in-λ fit eliminates the artifact while preserving 99% injection recovery.
- **Same-star control (`LP 890-9 b`, 8 visits, `b = 0.15`):** Running the identical pipeline on inner planet LP 890-9 b reproduces the same `4.1–4.5 μm` red-end droop seen in planet c, proving that droop is stellar/instrumental rather than planetary CO₂/CO absorption and preventing an overstated exclusion of heavy (`μ = 28–44`) secondary atmospheres.
- **Independent TTV confirmation:** Mid-transit times independently recover `33.1 s` peak-to-peak TTVs (`O−C χ² = 281.5/14`, `p = 8.6 × 10⁻⁵²`), matching the published `~35 s` TTV signal (arXiv:2609.05312) and `20 s` peak-to-peak in the b control.

## Measured
- **Joint white-light fit (16 visits):** `a/R★ = 54.52 ± 0.06`, `b = 0.6763 ± 0.0007`, `q₁ = 0.067`, `q₂ = 0.414`, inverse-variance depth `6,627.5 ± 7.1 ppm` formal (`±11.6 ppm` inflated for `42 ppm` visit-to-visit rms, `χ² = 39.9/15`).
- **43-bin spectrum (0.75–4.95 μm):** Flat-line weighted mean `6,667.0 ppm`, median formal bin error `26 ppm`, conservative inflated bin error `39 ppm`.
- **Windowed molecular & BVOC matched filters (conservative inflated errors):**
  - `H₂O 1.4 μm`: `+3.5 ± 17.1 ppm` (`+0.2σ`, 3σ UL `55 ppm`, per-visit `p = 0.59`)
  - `H₂O 1.9 μm`: `+36.9 ± 20.7 ppm` (`+1.8σ`, 3σ UL `99 ppm`, per-visit `p = 0.19`)
  - `H₂O 2.7 μm`: `+29.1 ± 20.4 ppm` (`+1.4σ`, 3σ UL `90 ppm`, per-visit `p = 0.011`, not repeatable)
  - `CH₄ 3.3 μm`: `−36.9 ± 19.9 ppm` (`−1.9σ`, 3σ UL `60 ppm`, per-visit `p = 0.96`)
  - `Isoprene 3.27 μm`: `−36.8 ± 19.7 ppm` (`−1.9σ`, 3σ UL `59 ppm`, per-visit `p = 0.95`)
  - `DMS 3.4 μm`: `−35.0 ± 21.8 ppm` (`−1.6σ`, 3σ UL `66 ppm`, per-visit `p = 0.88`)
  - `CO₂ 4.3 μm`: `−108.4 ± 38.5 ppm` (`−2.8σ`, 3σ UL `115 ppm`, driven by shared red-end droop)
  - `O₃ 4.7 μm`: `−104 ± 47 ppm` (`−2.2σ`, 3σ UL `142 ppm`, per-visit `p = 0.006`)
- **Chromatic morning-vs-evening limb asymmetry:** `Δr = +18.9 ± 29.4 km` (`χ² = 44.5/43` vs zero, `p = 0.41`; 3σ limit `|Δr| < 107 km ≈ 1.6 H₂` scale heights).
- **Refit linear ephemeris:** `P = 8.4574062 ± 0.0000005 d`, `T₀ = 2460907.720265 ± 0.000011 BJD_TDB` (`14–18 min` earlier than Delrez+2022).
- **LP 890-9 b control (8 visits):** White-light depth `6,232 ± 8.5 ppm`; flat apart from a `2–3σ` blue rise `< 1 μm` (`TLS Δχ² = −15`, `f ≈ 12%` at 2700 K, absent in c) and the shared `> 4.3 μm` droop.

## Inferred
- **Atmospheric exclusions (assuming `R★ = 0.1556 R☉`, `R_p = 1.38 R⊕`, `T_eq = 272 K`, assumed rocky mass `M_p = 2.7 M⊕`, `1 H₂ scale height = 68 km ≈ 101 ppm`):**
  - `H₂`-rich atmospheres (`μ ≈ 2.3–6`, `1–300×` solar metallicity, cloud tops down to `0.1 mbar`) are ruled out at **`≥ 8σ`** (`Δχ² = +99` to `+223` across all bins; `+63` to `+111` even with a free linear slope nuisance term).
  - Clear atmospheres with **`μ ≤ 15`** (1% H₂O+CH₄+CO₂) are ruled out at **`≥ 4.9σ`** (`Δχ² = +90` all bins; `+24` with slope nuisance).
  - Heavy secondary atmospheres (`μ = 28–44`: N₂, CO₂, modern Earth) are **not robustly excluded**: their formal `Δχ² = +11` to `+27` collapses (`Δχ² = −4.6` to `−1.4`) once a linear slope nuisance absorbs the shared `4.1–4.5 μm` droop.
- **Unocculted stellar heterogeneity (BT-Settl CIFIST `log g = 5` TLS grid):** No improvement over flat (`Δχ² = −1.2`); 3σ caps are spot coverage `≤ 3–4.5%` (`2300–2700 K`) and faculae `≤ 2.5%` (`3000 K`).

## Confidence
- **High (4.5/5 — computed from 16-visit public JWST PRISM reduction, 99% injection recovery, and 8-visit LP 890-9 b control).**
- **Computed:** Flat-line `χ²`, conservative `×1.51` inflation, `Δχ²` model exclusions (with and without `< 4 μm` cut and slope nuisance), BVOC matched filters, limb-asymmetry null, and `33 s` TTVs.
- **Judgment call / caveats:** Uses MAST Level-3 `x1dints` without custom group-level `1/f` destriping; planet mass is unmeasured (`< 25 M⊕`), so scale-height exclusions scale inversely with true mass; smooth-λ empirical LD is adopted over theoretical 3D stellar LD models.

## Left out
- **Visit `o058`:** Excluded because LP 890-9 b transits `0.31 h` from planet c, leaving c's transit depth unconstrained after masking planet b.
- **Initial 15 min per visit:** Trimmed for detector settling; `o056` had 14 bins masked for a `5.3σ` flare (`o041` masked in b control); truncated end of b-visit `o046` clipped at `15σ`.
- **Heavy secondary-atmosphere exclusion claim (`μ = 28–44`):** Explicitly withheld because the LP 890-9 b control shows the same `4.1–4.5 μm` red-end droop.

## Open questions
- Does a custom group-level `1/f`-corrected extraction (e.g., Eureka! / FIREFLy / exoTEDRF) paired with 3D theoretical limb darkening (ExoTiC-LD / MPS-ATLAS) remove the shared `4.1–4.5 μm` droop seen in both LP 890-9 b and c?
- Precision radial-velocity or full dynamical TTV mass measurement of LP 890-9 c (and candidate LP 890-9 d) will anchor the exact surface gravity and tighten constraints on high-mean-molecular-weight secondary atmospheres.

## Reproduce
- Run the offline verification script directly against the attached 16-visit and 8-visit result tables:
  ```bash
  python3 findings/code/lp-890-9-c-jwst-prism/verify_lp890_9c.py
  ```
- Full end-to-end reduction script (`wave2_lp890_9c_prism.py`) operates on public MAST Level-3 GO 7073 `*_x1dints.fits` products (`CAL_VER 3.0.0`, `jwst_1584.pmap`).
- *Disclosure:* Analysis pipelines, cross-checks, and Skydex packaging were prepared with AI coding agents under Rhys Sullivan's direction.

## Corrections
- `2026-12-09`: Initial Skydex submission (candidate null result from 16-visit GO 7073 reduction + 8-visit b control).
