---
id: gaia-dr4-periastron-heartbeats
name: Gaia DR4 periastron heartbeats (131 binaries)
batch_count: 131
short_description: Gaia DR4 orbits correctly predict when 131 eccentric binaries flicker in TESS, at about half
  the textbook size
subtitle: Pre-registered · 131-star cohort vs circular and clock-shifted controls · 5 Kepler calibrators
claim: Gaia DR4 astrometric-spectroscopic orbits predict periastron-locked flux variations in TESS across a pre-specified
  cohort of 131 eccentric binaries (median signal 0.22 of the beaming+tide model, 95% CI 0.16-0.31) while circular-orbit
  and clock-shifted controls give zero; tidal amplitudes run at 0.53 of the standard equilibrium-tide formula after
  band-specific gravity darkening, largely explained by inflated photometric radii.
claim_type: new discovery
status: candidate
kind: population-study
moving: false
discoverer: Bearn Hibbins (@bearnard), with AI agents (Claude, Gemini)
discovered_date: '2026-12-10'
viewer: data-plot
identifiers:
- TOI-2272.01 (TIC 265460043)
- TIC 394289115
- TIC 199607936
summary_rows:
- label: timing
  value: median 0.22 [0.16, 0.31]
  dim: 131 stars · controls −0.08 and −0.01
- label: tide only
  value: 0.53 of formula (44 stars)
  dim: band-specific gravity darkening (Claret 2017)
- label: calibration
  value: '5 Kepler eclipsing heartbeats: 0.81'
  dim: radii from eclipses · Kepler SAP ≈ PDCSAP
- label: radius bias
  value: Gaia photometric R1 +7% (4.5-31%)
  dim: vs eclipse radii, after flux-ratio correction
- label: reinterpreted
  value: TOI-2272.01 → heartbeat candidate
  dim: TFOP APC, "M-shaped features"
viewer_data:
  export_pill: 'Gaia DR4 orbits predict TESS heartbeats: 131 stars, controls at zero'
  plot:
    mode: scatter
    x_label: Predicted tidal pulse (ppm, standard formula, band-specific gravity darkening)
    y_label: Observed pulse in TESS (ppm)
    y_ref: 0
    legend_pos: top-left
    series:
    - label: 44 tide-dominated stars (pre-specified cohort)
      points:
      - - 178.2
        - 262.3
        - 170.7
      - - 248.2
        - -451.9
        - 373.4
      - - 288.9
        - -59.2
        - 391.1
      - - 260.2
        - -264.6
        - 591.6
      - - 338.4
        - 222.7
        - 223.3
      - - 58.8
        - 42.0
        - 210.7
      - - 268.3
        - 106.8
        - 31.8
      - - 105.7
        - -89.5
        - 148.9
      - - 373.6
        - 158.0
        - 29.4
      - - 324.0
        - -257.1
        - 948.9
      - - 187.3
        - 15.8
        - 63.5
      - - 238.9
        - 141.1
        - 122.3
      - - 311.6
        - 312.5
        - 421.2
      - - 1023.1
        - 449.8
        - 1185.7
      - - 440.7
        - 239.2
        - 180.3
      - - 29.4
        - 134.5
        - 209.1
      - - 1603.1
        - 699.7
        - 500.8
      - - 285.9
        - -331.6
        - 280.1
      - - 354.4
        - 301.2
        - 141.0
      - - 255.6
        - 412.4
        - 953.3
      - - 178.5
        - 162.5
        - 172.2
      - - 597.1
        - 991.0
        - 11301.7
      - - 333.7
        - 108.8
        - 715.6
      - - 165.5
        - 133.8
        - 403.0
      - - 313.6
        - 161.0
        - 23.0
      - - 175.0
        - -23.7
        - 78.5
      - - 92.6
        - -24.4
        - 130.7
      - - 107.9
        - 39.2
        - 506.8
      - - 169.5
        - -58.7
        - 95.3
      - - 708.7
        - 684.7
        - 1726.1
      - - 218.8
        - 181.2
        - 90.0
      - - 195.9
        - 146.9
        - 1392.9
      - - 303.3
        - 240.2
        - 169.1
      - - 1717.5
        - 898.8
        - 1174.3
      - - 309.6
        - 231.5
        - 122.3
      - - 529.4
        - 169.7
        - 1244.3
      - - 142.0
        - 11.5
        - 164.9
      - - 290.1
        - 158.4
        - 128.7
      - - 730.2
        - 1801.1
        - 7095.8
      - - 856.7
        - 432.2
        - 87.7
      - - 94.2
        - 80.5
        - 62.0
      - - 97.0
        - 65.0
        - 96.3
      - - 356.9
        - 53.3
        - 105.2
      - - 254.2
        - 411.4
        - 3777.8
reproduce:
  command: null
  files:
  - path: findings/code/gaia-dr4-periastron-heartbeats/tide_cohort_amplitudes.csv
    label: Per-star predicted and observed tidal amplitudes, old and band-specific gravity darkening
  repo: null
  data_inputs: Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source and ap_xp (ESA Gaia archive); TESS SPOC/TESS-SPOC
    light curves (MAST); Kepler light curves for KIC 6117415, 3230227, 4544587, 4142768, 3858884.
credit:
  observed_by: ESA Gaia; NASA TESS; NASA Kepler
  measured_by: Bearn Hibbins (@bearnard), with AI agents (Claude, Gemini)
  found_by: Bearn Hibbins (@bearnard), with AI agents (Claude, Gemini)
data:
  survey: Gaia; TESS; Kepler
  release: Gaia DR4; TESS SPOC sectors to 2025; Kepler DR25
  usage_rules: Public archive data
known_check:
  date: '2026-12-10'
  sources:
  - 'Literature search (arXiv API, web): no published population comparison of observed heartbeat amplitudes with
    amplitudes predicted from independently known masses, radii and orbits found'
  - Callahan et al. 2025/2026 (arXiv:2506.14869, 2608.12474) use Gaia DR3 / APOGEE orbits to find heartbeats but
    fit amplitudes freely
  - 'Gaia DR4 papers 1-10 Dec 2026: none on heartbeat amplitudes (search may miss body-text mentions)'
  - 'ExoFOP-TESS for TOI-2272.01: disp_tess PC, disp_tfop APC, note "M-shaped features; likely stellar variability"'
  result: Method and population result apparently new as of the check date; individual heartbeat systems in the
    sample other than those listed were not individually vetted.
reported_to: not yet
---

## Evidence
- **Pre-registered.** Sample, detection rules, controls and injection tests were committed to version control before any TESS data were downloaded (661 eccentric Gaia DR4 binaries, P = 27-200 d, e ≥ 0.4, G ≤ 12), with dated amendments before data. The population analysis is pre-specified but not blind: an earlier pass had looked at the same light curves, and 10 previously inspected stars are excluded from the headline.
- **Controls at zero.** With the same template fit: real orbits give a median signal of 0.220 (95% CI 0.161-0.311) in units of the predicted amplitude; four clock-shifted versions of the same stars give −0.012 (−0.049 to 0.031); matched circular-orbit binaries give −0.075 (−0.109 to 0.041).
- **Injection-recovery** through the full pipeline (host-star geometry, three eccentricity bins) shows amplitude bias below 5% at 3000-10000 ppm; completeness is limited at low amplitude and high eccentricity, so this is not a census.
- **Calibration on independent radii.** The unchanged model on 5 Kepler eclipsing heartbeat binaries with published eclipse+RV solutions (Cheng et al. 2020; Guo et al. 2017, 2019; Hambleton et al. 2013; Maceroni et al. 2014) gives 0.62-0.96 (median 0.81) with band-specific gravity darkening; Kepler SAP and PDCSAP agree to under 1%.

## Measured
- 131-star cohort (non-quarantined, non-eclipsing, predicted SNR ≥ 5): median ratio 0.220 [0.161, 0.311].
- 44 tide-dominated stars, two-template fit (tide and beaming separately): tidal ratio 0.40 [0.31, 0.63] with bolometric gravity darkening; 0.53 [0.40, 0.73] (noise-weighted 0.46) with band-specific coefficients (Claret 2017 TESS; Claret & Bloemen 2011 Kepler). Controls remain consistent with zero.
- Gaia photometric primary radii exceed eclipse radii by 4.5-31% (median 7%) on the 5 calibrators, after Gaia flux-ratio dilution correction.
- Individually detected tidal pulses (calibrated uncertainties): TIC 394289115 (7.0 sigma), TIC 199607936 (5.4 sigma); both appeared in an earlier exploratory list and are not blind detections.

## Inferred
- The original ~0.4 tidal deficit is mostly explained by (1) using the bolometric gravity-darkening exponent instead of the band-specific coefficient and (2) photometric radii of binary primaries running high (amplitude scales as R³). A residual of ~0.7-0.8 with real star-to-star scatter remains, comparable to known differences between the simple formula and fuller models.
- TOI-2272.01 (TFOP ambiguous planet candidate, "M-shaped features") is consistent with an eccentric heartbeat binary at the Gaia DR4 period (32.79 d, e = 0.66); blind equilibrium-tide R² = 0.67 across 4 passages.

## Confidence
High for the timing result (controls at zero, independent orbit and photometry). Moderate for the amplitude calibration (5 calibrators, shorter periods than the main sample). Probabilities and classifications are judgment calls unless stated.

## Left out
Stars without Gaia DR4 masses or with fewer than two fully covered TESS passages; stars whose Gaia geometry allows eclipses are excluded from the tidal amplitude cohort; 24 targets lost to archive timeouts. Beaming amplitudes are not interpreted because raw-flux (SAP) controls failed.

## Open questions
- Does the residual ~0.75 ratio persist with full binary-star models (e.g. PHOEBE/ellc) on the calibrators?
- How general is the photometric-radius inflation for binary primaries?
- Radial velocities for TOI-2272.01 and the two individual detections.

## Reproduce
Analysis code, pre-registration files and frozen inputs live in a private repository with offline reproduction scripts and SHA-256 manifests; available on request. Plain-language write-up: https://hibbins.org/explorations/rules-first/. Done with AI coding agents under human direction; agreement between AI systems is not independent confirmation.

## Corrections
None yet.
