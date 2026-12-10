---
id: hd-45618-heartbeat
name: HD 45618
short_description: 'Bright A star that pulses every 32.6 days as its companion swings past: heartbeat candidate
  confirmed by Gaia DR4 timing'
subtitle: 8 of 8 TESS periastron passages · Gaia DR4 orbit P = 32.647 d, e = 0.85
claim: 'Independent confirmation of the heartbeat-binary candidate HD 45618 first reported by Ahuja (2026, Zenodo
  10.5281/zenodo.24737005): the periastron times of the Gaia DR4 astrometric-spectroscopic orbit, measured without
  photometry, predict the TESS dip-then-brightening in 8 of 8 fully covered passages, and an equilibrium-tide model
  from the Gaia geometry is preferred over a grazing eclipse.'
claim_type: confirmation
status: candidate
kind: heartbeat-binary
moving: false
discoverer: Ahaan Ahuja (first report, 2026-12-02); Gaia DR4 confirmation by Bearn Hibbins (@bearnard), with AI
  agents (Claude, Gemini)
discovered_date: '2026-12-02'
viewer: data-plot
coords:
  ra_deg: 101.126965
  dec_deg: 82.115071
  epoch_mjd: null
identifiers:
- HD 45618
- HR 2350
- HIP 32296
- TIC 141521914
- Gaia DR4 1143461757535195392
- Gaia DR3 1143461757535195392
images:
  cutout: null
  survey: auto
  fov_arcsec: 120
  blink_surveys:
  - dss2
  - ps1
summary_rows:
- label: pulse
  value: dip ~0.18% then rise ~0.15%
  dim: median of 8 passages · 1.5 h smoothing
- label: orbit
  value: P = 32.64685 d · e = 0.853
  dim: Gaia DR4 AstroSpectroSB1 · i = 103.4 ± 3.3°
- label: timing
  value: TESS-only P = 32.64839 ± 0.00049 d
  dim: dip-time scatter 0.015 d
- label: host
  value: A5V, G = 6.60
  dim: hybrid δ Sct/γ Dor pulsator (Dürfeldt-Pedros+ 2024)
- label: model
  value: tide preferred over eclipse
  dim: ΔBIC = 186 vs eclipse-only
viewer_data:
  export_pill: 'Pulse at every periastron: 8 of 8 TESS passages'
  plot:
    mode: phase
    x_label: Hours from Gaia DR4 periastron
    y_label: Relative flux (ppm)
    y_ref: 0
    legend_pos: bottom-left
    series:
    - label: TESS, 10 sectors folded (pulsations removed)
      points:
      - - -31.15
        - 302.0
      - - -30.75
        - 57.0
      - - -30.36
        - 181.0
      - - -29.97
        - 160.0
      - - -29.58
        - 239.0
      - - -29.19
        - 178.0
      - - -28.79
        - 216.0
      - - -28.4
        - 274.0
      - - -28.01
        - 242.0
      - - -27.62
        - 236.0
      - - -27.23
        - 282.0
      - - -26.84
        - 246.0
      - - -26.44
        - 291.0
      - - -26.05
        - 168.0
      - - -25.66
        - 239.0
      - - -25.27
        - 88.0
      - - -24.88
        - 171.0
      - - -24.49
        - 293.0
      - - -24.09
        - 112.0
      - - -23.7
        - 237.0
      - - -23.31
        - 188.0
      - - -22.92
        - 171.0
      - - -22.53
        - 206.0
      - - -22.13
        - 130.0
      - - -21.74
        - 151.0
      - - -21.35
        - 83.0
      - - -20.96
        - 98.0
      - - -20.57
        - 45.0
      - - -20.18
        - 137.0
      - - -19.78
        - 106.0
      - - -19.39
        - 63.0
      - - -19.0
        - 229.0
      - - -18.61
        - 49.0
      - - -18.22
        - 184.0
      - - -17.83
        - 130.0
      - - -17.43
        - 188.0
      - - -17.04
        - 220.0
      - - -16.65
        - 109.0
      - - -16.26
        - 141.0
      - - -15.87
        - 257.0
      - - -15.47
        - 308.0
      - - -15.08
        - 257.0
      - - -14.69
        - 295.0
      - - -14.3
        - 249.0
      - - -13.91
        - 221.0
      - - -13.52
        - 195.0
      - - -13.12
        - 49.0
      - - -12.73
        - 43.0
      - - -12.34
        - 46.0
      - - -11.95
        - -219.0
      - - -11.56
        - -79.0
      - - -11.17
        - -139.0
      - - -10.77
        - -125.0
      - - -10.38
        - -174.0
      - - -9.99
        - -151.0
      - - -9.6
        - -165.0
      - - -9.21
        - -349.0
      - - -8.81
        - -94.0
      - - -8.42
        - -262.0
      - - -8.03
        - -265.0
      - - -7.64
        - -273.0
      - - -7.25
        - -278.0
      - - -6.86
        - -276.0
      - - -6.46
        - -376.0
      - - -6.07
        - -308.0
      - - -5.68
        - -439.0
      - - -5.29
        - -406.0
      - - -4.9
        - -495.0
      - - -4.51
        - -612.0
      - - -4.11
        - -681.0
      - - -3.72
        - -770.0
      - - -3.33
        - -941.0
      - - -2.94
        - -1022.0
      - - -2.55
        - -1179.0
      - - -2.15
        - -1292.0
      - - -1.76
        - -1373.0
      - - -1.37
        - -1286.0
      - - -0.98
        - -1455.0
      - - -0.59
        - -1317.0
      - - -0.2
        - -1228.0
      - - 0.2
        - -1236.0
      - - 0.59
        - -1078.0
      - - 0.98
        - -926.0
      - - 1.37
        - -736.0
      - - 1.76
        - -537.0
      - - 2.15
        - -96.0
      - - 2.55
        - 356.0
      - - 2.94
        - 486.0
      - - 3.33
        - 998.0
      - - 3.72
        - 1283.0
      - - 4.11
        - 1499.0
      - - 4.51
        - 1569.0
      - - 4.9
        - 1646.0
      - - 5.29
        - 1502.0
      - - 5.68
        - 1522.0
      - - 6.07
        - 1149.0
      - - 6.46
        - 1184.0
      - - 6.86
        - 1170.0
      - - 7.25
        - 806.0
      - - 7.64
        - 870.0
      - - 8.03
        - 457.0
      - - 8.42
        - 474.0
      - - 8.81
        - 99.0
      - - 9.21
        - 41.0
      - - 9.6
        - 40.0
      - - 9.99
        - -66.0
      - - 10.38
        - -108.0
      - - 10.77
        - -176.0
      - - 11.17
        - -230.0
      - - 11.56
        - -264.0
      - - 11.95
        - -142.0
      - - 12.34
        - -175.0
      - - 12.73
        - -159.0
      - - 13.12
        - -70.0
      - - 13.52
        - -192.0
      - - 13.91
        - -165.0
      - - 14.3
        - -134.0
      - - 14.69
        - -142.0
      - - 15.08
        - -126.0
      - - 15.47
        - -130.0
      - - 15.87
        - -168.0
      - - 16.26
        - -267.0
      - - 16.65
        - -175.0
      - - 17.04
        - -270.0
      - - 17.43
        - -348.0
      - - 17.83
        - -278.0
      - - 18.22
        - -346.0
      - - 18.61
        - -428.0
      - - 19.0
        - -272.0
      - - 19.39
        - -394.0
      - - 19.78
        - -411.0
      - - 20.18
        - -296.0
      - - 20.57
        - -374.0
      - - 20.96
        - -297.0
      - - 21.35
        - -377.0
      - - 21.74
        - -215.0
      - - 22.13
        - -218.0
      - - 22.53
        - -122.0
      - - 22.92
        - -159.0
      - - 23.31
        - -136.0
      - - 23.7
        - -37.0
      - - 24.09
        - -96.0
      - - 24.49
        - -125.0
      - - 24.88
        - -29.0
      - - 25.27
        - -105.0
      - - 25.66
        - -75.0
      - - 26.05
        - -89.0
      - - 26.44
        - -106.0
      - - 26.84
        - -30.0
      - - 27.23
        - -166.0
      - - 27.62
        - -187.0
      - - 28.01
        - -108.0
      - - 28.4
        - -78.0
      - - 28.79
        - -165.0
      - - 29.19
        - -85.0
      - - 29.58
        - -157.0
      - - 29.97
        - -222.0
      - - 30.36
        - -47.0
      - - 30.75
        - -66.0
      - - 31.15
        - -84.0
    - label: Equilibrium-tide shape (Kumar+ 1995) from Gaia e, i, ω; amplitude and 0.13 d shift fitted
      points:
      - - -31.34
        - 126.0
      - - -30.71
        - 126.0
      - - -30.09
        - 126.0
      - - -29.45
        - 126.0
      - - -28.83
        - 126.0
      - - -28.2
        - 126.0
      - - -27.57
        - 125.0
      - - -26.95
        - 125.0
      - - -26.31
        - 124.0
      - - -25.68
        - 123.0
      - - -25.06
        - 122.0
      - - -24.43
        - 121.0
      - - -23.8
        - 120.0
      - - -23.17
        - 119.0
      - - -22.54
        - 117.0
      - - -21.92
        - 115.0
      - - -21.29
        - 113.0
      - - -20.66
        - 110.0
      - - -20.03
        - 107.0
      - - -19.4
        - 103.0
      - - -18.77
        - 98.0
      - - -18.15
        - 93.0
      - - -17.52
        - 87.0
      - - -16.88
        - 80.0
      - - -16.26
        - 72.0
      - - -15.63
        - 63.0
      - - -15.0
        - 52.0
      - - -14.38
        - 39.0
      - - -13.74
        - 23.0
      - - -13.12
        - 6.0
      - - -12.49
        - -15.0
      - - -11.86
        - -40.0
      - - -11.24
        - -68.0
      - - -10.6
        - -102.0
      - - -9.97
        - -141.0
      - - -9.35
        - -187.0
      - - -8.72
        - -240.0
      - - -8.09
        - -303.0
      - - -7.46
        - -376.0
      - - -6.83
        - -459.0
      - - -6.21
        - -555.0
      - - -5.58
        - -662.0
      - - -4.95
        - -781.0
      - - -4.32
        - -910.0
      - - -3.69
        - -1044.0
      - - -3.06
        - -1175.0
      - - -2.44
        - -1292.0
      - - -1.81
        - -1378.0
      - - -1.18
        - -1413.0
      - - -0.55
        - -1373.0
      - - 0.08
        - -1237.0
      - - 0.71
        - -992.0
      - - 1.33
        - -643.0
      - - 1.97
        - -216.0
      - - 2.59
        - 241.0
      - - 3.22
        - 668.0
      - - 3.85
        - 1011.0
      - - 4.47
        - 1231.0
      - - 5.11
        - 1319.0
      - - 5.74
        - 1290.0
      - - 6.36
        - 1173.0
      - - 6.99
        - 1004.0
      - - 7.62
        - 813.0
      - - 8.25
        - 624.0
      - - 8.88
        - 452.0
      - - 9.5
        - 304.0
      - - 10.13
        - 182.0
      - - 10.76
        - 86.0
      - - 11.39
        - 12.0
      - - 12.02
        - -43.0
      - - 12.65
        - -82.0
      - - 13.27
        - -109.0
      - - 13.9
        - -126.0
      - - 14.53
        - -135.0
      - - 15.16
        - -139.0
      - - 15.79
        - -138.0
      - - 16.41
        - -135.0
      - - 17.04
        - -129.0
      - - 17.68
        - -122.0
      - - 18.3
        - -113.0
      - - 18.93
        - -105.0
      - - 19.56
        - -96.0
      - - 20.18
        - -86.0
      - - 20.82
        - -77.0
      - - 21.45
        - -68.0
      - - 22.07
        - -60.0
      - - 22.7
        - -52.0
      - - 23.33
        - -44.0
      - - 23.96
        - -36.0
      - - 24.59
        - -29.0
      - - 25.21
        - -22.0
      - - 25.84
        - -15.0
      - - 26.47
        - -9.0
      - - 27.1
        - -3.0
      - - 27.73
        - 2.0
      - - 28.36
        - 7.0
      - - 28.98
        - 12.0
      - - 29.61
        - 17.0
      - - 30.24
        - 21.0
      - - 30.87
        - 25.0
reproduce:
  command: null
  files:
  - path: findings/code/hd-45618-heartbeat/dip_timing.csv
    label: Per-passage dip times, depths and O-C vs both Gaia DR4 solutions
  repo: null
  data_inputs: TESS SPOC 2-min PDCSAP light curves, sectors 19, 20, 40, 47, 52, 59, 60, 73, 74, 86 (MAST); Gaia
    DR4 nss_two_body_orbit and nss_masses for source 1143461757535195392 (ESA Gaia archive).
credit:
  observed_by: NASA TESS; ESA Gaia
  measured_by: Bearn Hibbins (@bearnard), with AI agents (Claude, Gemini)
  found_by: Ahaan Ahuja (Zenodo, 2026-12-02); found independently by Bearn Hibbins (@bearnard), with AI agents (Claude,
    Gemini) on 2026-12-04, unaware of that report
data:
  survey: TESS; Gaia
  release: TESS SPOC sectors 19-86; Gaia DR4
  usage_rules: Public archive data
known_check:
  date: '2026-12-10'
  sources:
  - 'Ahuja 2026, "Eclipsing binaries, eclipsing-binary candidates and new variable stars from a TESS light-curve
    search", Zenodo 10.5281/zenodo.24737005 (published 2026-12-02): lists HD 45618 as a heartbeat binary candidate
    (P = 32.6493 d, dip -1202 ± 23 ppm then +989 ± 34 ppm, 8 of 8 orbits) and a gamma Dor pulsator; no heartbeat
    model fitted, grazing eclipse left open. Found by the Skydex checker on 2026-12-10; missed by our earlier search.'
  - 'SIMBAD (CfA mirror): HD 45618, PM*, A5V, 41 refs; no binary or heartbeat classification'
  - 'AAVSO VSX: no entry within 30"'
  - 'GCVS: no entry'
  - 'ExoFOP-TESS: no TOI/CTOI/TCE'
  - 'Dürfeldt-Pedros et al. 2024 (A&A 690, A104) catalogue: hybrid pulsator, binary flag empty'
  - 'TESS heartbeat catalogues: Solanki et al. 2025 (VizieR J/ApJS/276/17), arXiv:2506.14869, arXiv:2608.12474,
    arXiv:2508.01156 full tables: no match; arXiv:2611.37910 (688 candidates) no match but its periods stop at 29
    d'
  - Kołaczek-Szymański et al. 2021 not checked (not reachable in VizieR)
  result: 'Previously reported as a heartbeat candidate by Ahuja (2026). New here: timing by the independent Gaia
    DR4 orbit, rejection of the DR4 alternative solution, and a tide-versus-eclipse model comparison.'
reported_to: not yet
---

## Evidence
- **Prior report.** Ahuja (2026, Zenodo) first reported the periodic dip-then-brightening and suggested a heartbeat binary, noting a grazing eclipse could also explain the dip. We found the same feature independently two days later and learned of that report only on 2026-12-10. This entry adds the Gaia DR4 timing and model comparison.
- **Independent timing.** The periastron times come from Gaia DR4's astrometric-spectroscopic orbit, measured without reference to brightness. Folding TESS on them shows the same dip-then-rise in all 8 passages with full two-sided coverage (sectors 19, 20, 40, 47, 52, 59, 74, 86; 2019-2024); two further passages fall in data gaps or at sector edges and are excluded.
- **Timing from TESS alone.** Fitting a linear ephemeris to the 8 dip times gives P = 32.64839 ± 0.00049 d (scatter 0.015 d), against the Gaia DR4 period 32.64685 ± 0.00066 d.
- **The alternative Gaia DR4 solution is disfavoured.** DR4 also lists an OrbitalAlternative solution (P = 32.66073 d); its predicted periastron runs 0.56-1.28 d late and drifts across the passages.
- **Not an instrument artefact.** The feature appears in both SAP and PDCSAP flux (profile correlation 0.98) at different positions within the sectors.
- **Survives removing the pulsations.** After fitting and subtracting the 12 strongest frequencies above 1 c/d per sector, using only data away from periastron, the median dip is 1540 ppm and the median rise 1676 ppm (before: 1775 and 1523 ppm).
- **Controls.** The same pipeline on 28 circular-orbit Gaia DR4 binaries gave no passing signal.

## Measured
- Gaia DR4 AstroSpectroSB1: P = 32.64685 ± 0.00066 d, e = 0.8526, i = 103.4 ± 3.3°, ω = 329.8°; nss_masses M1 = 1.52, M2 = 0.30 Msun; G = 6.60.
- Per passage (1.5 h moving median, PDCSAP): dip 1532-2096 ppm (median 1775), rise 1447-1667 ppm (median 1523); table attached.
- Fitted phase shift for the tide model: +0.0038 to +0.0040 in phase (about +0.13 d), roughly 2.5 sigma from the propagated Gaia ephemeris uncertainty.

## Inferred
- **Heartbeat (equilibrium tide) over grazing eclipse.** The Gaia inclination allows a grazing eclipse within about 1 sigma, but an equilibrium-tide model from Gaia e, i, ω is preferred over an eclipse-only model by ΔBIC = 186, and adding an eclipse improves nothing.
- **Amplitude.** The observed pulse is below the simple equilibrium-tide prediction; in our population study (linked companion finding) such amplitudes run at about 0.5-0.8 of the standard formula once band-specific gravity darkening and photometric-radius biases are accounted for.

## Confidence
High that a periastron-locked brightness feature exists (8 of 8 passages, independent timing, two Gaia solutions distinguishable). Moderate that it is a tidal heartbeat rather than a grazing eclipse or pulsation-related effect (judgment call). Novelty is a judgment based on the sources listed.

## Left out
Two passages without full coverage (sectors 60 and 73). FFI-only sectors were not used for timing.

## Open questions
- Our dip and rise amplitudes (median 1540/1676 ppm after pulsation removal, 1.5 h smoothing) are larger than Ahuja's (1202/989 ppm, averaged over fixed windows); the difference is likely the averaging window and should be reconciled.
- Radial velocities through periastron would confirm the orbit timing directly; multi-colour photometry would separate the tidal and temperature terms.
- Are any of the pulsation modes tidally excited (harmonics of the orbital frequency)?

## Reproduce
Analysis code and frozen inputs live in a private repository with an offline reproduction script that verifies SHA-256 hashes of all 47 archived TESS files; available on request. This analysis was done with AI coding agents under human direction; two AI systems built and checked it, which is not independent confirmation.

## Corrections
- 2026-12-10: before posting, re-framed from new discovery to confirmation after finding Ahuja (2026).
