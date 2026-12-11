---
id: mpc-itf-trojans-centaur-2026-12-11
name: MC-TRJ01
batch_count: 17
short_description: Seventeen unlinked Solar System bodies (16 Jupiter Trojans, 1 Centaur) newly linked across surveys in the
  MPC ITF
claim: Seventeen outer Solar System candidates (16 Jupiter Trojans — 8 L4 Greek and 8 L5 Trojan — plus 1 Centaur, MC-CEN04
  at a = 9.95 AU) newly linked over 3 oppositions (2.1–4.3 yr arcs) from 77 unlinked MPC Isolated Tracklet File tracklets
  (271 observations across 6 observatories), with full 10-body DE440 N-body rms 0.092–0.216", 0 false positives in a matched
  season-rotated control, and 100% unlinked status ('I', iau_desig=null) in live MPC WAMO with no matches in MPCORB, CometEls,
  IMCCE SkyBoT, or Skydex on 2026-12-11.
claim_type: link of existing observations
status: candidate
kind: outer-solar-system-candidates
moving: true
discoverer: Marce Coll (@MarceColl)
discovered_date: '2026-12-11'
viewer: solar-orbit
coords:
  ra_deg: 327.6049583
  dec_deg: -30.1972778
  epoch_mjd: 58720.31869
identifiers:
- 'MC-TRJ01 (ITF: Hvic1QB, P116FP5, P11m72u, P11muaS)'
- 'MC-TRJ02 (ITF: P116ATc, P116SaO, P11o4mi, P11ouuc, P21Bizr)'
- 'MC-TRJ03 (ITF: P11XHDB, P12ggWf, P22eVBI, P22rfcQ)'
- 'MC-TRJ04 (ITF: P12guu3, P21IQ5l, P21X5jq, P22eVs5)'
- 'MC-TRJ05 (ITF: MYr9487, OXj1911, P11IPLk, P11YoRK, P11ZWMb)'
- 'MC-TRJ06 (ITF: C08X245, P10QLDv, P114ozH, P116gwh)'
- 'MC-TRJ07 (ITF: C0Q7UJ5, MDJC563, P11QAT5, P227DsE)'
- 'MC-TRJ08 (ITF: P11JI6N, P11hL7g, P11i1Q9, P21vEcm)'
- 'MC-TRJ09 (ITF: P11IG71, P21JGun, P21wbMC, P2210nz)'
- 'MC-TRJ10 (ITF: C08AP55, C090PT5, C090UJ5, P10S44y, P116s1i)'
- 'MC-TRJ11 (ITF: P116gwa, P11CwOv, P11oNYt, P11otX5)'
- 'MC-TRJ12 (ITF: C0EA1Z5, P113UuM, P114tRa, P21lXXK, P21nEqZ)'
- 'MC-TRJ13 (ITF: P11IGjY, P11ZUnJ, P120rcH, P21I1DG, P21vLF7)'
- 'MC-TRJ14 (ITF: C1J4545, C1J47C5, C1JV4M5, P21Ydja, P2202Yx, P22f04X)'
- 'MC-TRJ15 (ITF: IZa1731, P11HV0w, P21XBx6, P21Yh3R, P21Yh3Y)'
- 'MC-TRJ16 (ITF: C1EC995, C6Q5P32, P11pwqy, P21pu2l, P2273oC)'
- 'MC-CEN04 (ITF: C232JY2, P10LcSl, P10X793, P11eogV)'
images:
  cutout: findings/assets/mpc-itf-trojans-centaur-2026-12-11/mc-trj01-2019-08-25.webp
  cutout_label: MC-TRJ01 (Hvic1QB) · DECam r · 2019-08-25 07:38 UTC · 170 s · ap S/N 16.0
  fov_arcsec: 19
  scale_label: 19" DECam r single-epoch stamp centred on MC-TRJ01 (Hvic1QB); empty sky in Legacy DR10 deep stack
summary_rows:
- label: candidates
  value: 17 linked bodies (16 Jupiter Trojans [8 L4 / 8 L5] + 1 Centaur)
  dim: 77 unlinked ITF tracklets · 271 obs · F51, F52, G96, O18, V00, W84
- label: MC-TRJ01 (lead)
  value: L4 Trojan · a 5.19 AU · e 0.048 · i 14.4°
  dim: W84+F51 · 14 obs / 3 opp (2019–2021) · rms 0.106" · DECam ap S/N 16.0
- label: MC-CEN04 (Centaur)
  value: a 9.95 AU · e 0.307 · q 6.89 AU · i 22.4°
  dim: F51+G96 · 15 obs / 3 opp · rms 0.177" · holdout 25.2" · H 14.05
- label: precision
  value: DE440 N-body rms 0.092"–0.216" (median 0.123")
  dim: 'Best leave-one-opposition-out holdout: 0.37" (MC-TRJ12, F51+F52+V00)'
- label: controls
  value: 0 false positives in matched season-rotated control
  dim: 505,704 tracklets · 106,133 control clusters -> 0 multi-opp fits; blind recovery of Phase 1 MC-CEN01
viewer_data:
  export_pill: 17 linked Solar System bodies · MPC ITF Batch 2 · 16 Jupiter Trojans (8 L4, 8 L5) + 1 Centaur
  el:
    a: 5.16581
    e: 0.05115
    i: 14.3882
    node: 75.53897
    peri: 63.60188
    M0: 216.07838
    n: 0.0840017052
    epoch: 2459106.929231
  obs_jd:
  - 2458720.81869
  - 2458720.82331
  - 2458720.8325
  - 2458720.83711
  - 2459110.91062
  - 2459110.921329
  - 2459110.932043
  - 2459490.88719
  - 2459490.90331
  - 2459490.9137
  - 2459493.00415
  - 2459493.01548
  - 2459493.02682
  - 2459493.03817
  dots:
  - - 180.4402
    - -20.86392
    - 5.18
  - - 43.02444
    - 37.41543
    - 5.07
  - - 50.05008
    - 35.59744
    - 5.09
  - - 73.35183
    - 17.82766
    - 5.23
  - - 190.98484
    - -18.3914
    - 5.22
  - - 197.31054
    - -12.86304
    - 5.25
  - - 59.63321
    - 15.41448
    - 5.78
  - - 67.43722
    - 54.36268
    - 5.23
  - - 212.54268
    - -25.25041
    - 5.28
  - - 190.27272
    - -21.50407
    - 5.41
  - - 197.70427
    - -5.67542
    - 5.41
  - - 85.23745
    - 17.11708
    - 5.15
  - - 58.48694
    - 30.50949
    - 5.39
  - - 50.30407
    - 10.25922
    - 5.13
  - - 214.51655
    - -14.6304
    - 5.66
  - - 263.0961
    - -7.65659
    - 10.03
reproduce:
  command: python3 findings/code/mpc-itf-trojans-centaur-2026-12-11/verify_orbits.py
  files:
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ01_ades.psv
    label: 'MC-TRJ01: ADES 2022 PSV astrometry (14 obs across F51, W84)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ02_ades.psv
    label: 'MC-TRJ02: ADES 2022 PSV astrometry (18 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ03_ades.psv
    label: 'MC-TRJ03: ADES 2022 PSV astrometry (13 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ04_ades.psv
    label: 'MC-TRJ04: ADES 2022 PSV astrometry (13 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ05_ades.psv
    label: 'MC-TRJ05: ADES 2022 PSV astrometry (16 obs across F51, O18)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ06_ades.psv
    label: 'MC-TRJ06: ADES 2022 PSV astrometry (14 obs across F51, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ07_ades.psv
    label: 'MC-TRJ07: ADES 2022 PSV astrometry (18 obs across F51, F52, O18, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ08_ades.psv
    label: 'MC-TRJ08: ADES 2022 PSV astrometry (13 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ09_ades.psv
    label: 'MC-TRJ09: ADES 2022 PSV astrometry (14 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ10_ades.psv
    label: 'MC-TRJ10: ADES 2022 PSV astrometry (20 obs across F51, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ11_ades.psv
    label: 'MC-TRJ11: ADES 2022 PSV astrometry (15 obs across F51)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ12_ades.psv
    label: 'MC-TRJ12: ADES 2022 PSV astrometry (18 obs across F51, F52, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ13_ades.psv
    label: 'MC-TRJ13: ADES 2022 PSV astrometry (16 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ14_ades.psv
    label: 'MC-TRJ14: ADES 2022 PSV astrometry (22 obs across F52, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ15_ades.psv
    label: 'MC-TRJ15: ADES 2022 PSV astrometry (15 obs across F51, F52)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-TRJ16_ades.psv
    label: 'MC-TRJ16: ADES 2022 PSV astrometry (17 obs across F51, F52, G96, V00)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/MC-CEN04_ades.psv
    label: 'MC-CEN04: ADES 2022 PSV astrometry (15 obs across F51, G96)'
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/orbits_and_checks.json
    label: DE440 N-body orbits (helio & bary), L4/L5 Δλ, per-epoch H photometry, control & WAMO receipts
  - path: findings/code/mpc-itf-trojans-centaur-2026-12-11/verify_orbits.py
    label: Self-contained stdlib verification script for all 17 ADES PSVs and DE440 orbit receipts
  repo: null
  data_inputs: Public MPC Isolated Tracklet File (itf.txt.gz, 8,886,336 ground observations), MPCORB.DAT.gz (1,598,841 orbits),
    CometEls.txt (983 comets), ObsCodes.html, JPL DE440s SPK ephemeris, and public NOIRLab Astro Data Archive DECam InstCal
    frame for Hvic1QB.
credit:
  observed_by: Original survey observers at Pan-STARRS 1 (F51), Pan-STARRS 2 (F52), CTIO DECam (W84), Bok Telescope / Spacewatch
    (V00), WFST Lenghu (O18), and Mt. Lemmon Survey (G96)
  measured_by: Original survey astrometry as archived in the public MPC Isolated Tracklet File (ITF)
  found_by: Marce Coll (@MarceColl), cross-survey HelioLinC + DE440 N-body linking (Batch 2)
data:
  survey: MPC Isolated Tracklet File (F51, F52, W84, V00, O18, G96) + NOIRLab DECam public archive
  release: MPC ITF, MPCORB, CometEls, and live WAMO snapshots of 2026-12-11; NOIRLab InstCal public archive
  usage_rules: 100% public MPC ITF astrometry and public NOIRLab DECam archive cutouts.
known_check:
  date: '2026-12-11'
  sources:
  - MPCORB.DAT.gz (1,598,841 minor planets, full catalog, 3' cone across earliest & latest epochs)
  - MPC CometEls.txt (983 comets)
  - MPC WAMO API (all 81 verbatim 80-col tracklet lines verified status='I', iau_desig=null on 2026-12-11)
  - IMCCE SkyBoT conesearch (earliest & latest epochs; live Pluto sanity check returned 14 hits)
  - 'Gaia DR3 ESA TAP (3" background star check across all checked nights: 0 stars)'
  - macrogrants/skydex full repository scan (1,130 files checked; 0 overlaps)
  result: 'No known minor planet, comet, designated object, or Skydex duplicate matched any of the 17 candidates on 2026-12-11.
    Every linked tracklet remains status=''I'' (unlinked ITF) in live MPC WAMO. Note: JPL SBDB sb_ident returned HTTP errors
    during our automated check; independent clearance rests on full MPCORB + CometEls + IMCCE SkyBoT + live MPC WAMO.'
reported_to: not yet
---

## Evidence
**Search & DE440 N-body orbit fitting.** Extending our Phase 1 outer-Solar-System search (`mpc-itf-outer-ss-2026-12-10`) inward to the Jupiter Trojan and inner-Centaur region (`r = 4.2–18.0 AU`, `rate <= 25″/hr`), we clustered **505,704 slow ITF tracklets** (`396,365` clean seeds with `span >= 0.35 hr`) across 8 overlapping 2.5-year windows (`2015–2027`, 30 logarithmic distance shells) using our 64-core Numba HelioLinC pipeline. Out of `1,853,169` unique seed clusters, parallel barycentric fitting produced **25** distinct multi-opposition (`>= 3` opp) orbits. Upgrading all 25 to full 10-body N-body integration (`REBOUND` IAS15 with Sun + Mercury–Pluto from JPL DE440s, exact light-time, and ERFA IAU-2006 topocentric states) cleanly separated **17 genuine, novel 3-opposition bodies** (`rms = 0.092″–0.216″`) from 6 perturbed false fits, 1 blind recovery of our own Phase 1 `MC-CEN01`, and 1 candidate near known Trojan `2020 RO55` / `2014 DT94`.

**Matched season-rotated control (0 false positives).** Running the identical HelioLinC + orbit-fitting pipeline on the same 505,704 tracklets with calendar-year RA offsets produced `106,133` seed clusters (17.5× fewer than real data) and **`0` multi-opposition orbits** (vs. `25` raw / `17` verified novel bodies in real data).

**Built-in blind recovery sanity check.** Without any prior list, the sweep independently blind-recovered our own Phase 1 Centaur **MC-CEN01** (`T09 + F51 + O18`, `a = 19.85 AU`, `rms = 0.111″`, `holdout = 6.23″`), which is excluded from this batch to prevent duplication.

**Highlights across the 17 new bodies:**
- **MC-TRJ01 (lead, L4 Greek Trojan, `W84 + F51`)**: `a = 5.19 AU, i = 14.4°`, `DE440 rms = 0.106″`, `H = 15.21 ± 0.21`. Directly verified in the public NOIRLab DECam `W84` InstCal exposure (`2019-08-25`, `Hvic1QB`, aperture **S/N = 16.0**) against empty static sky in Legacy Survey DR10.
- **MC-TRJ12 (sub-arcsecond holdout, L4 Greek Trojan, `F51 + F52 + V00`)**: Fitting only the first 2 oppositions predicts the held-out 3rd opposition (Bok/Spacewatch `V00`) a full year later to **`0.37″`** (`DE440 rms = 0.126″`, `H = 15.52 ± 0.15`).
- **MC-TRJ07 (4-telescope L4 Trojan, `F51 + F52 + O18 + V00`)**: Linked independently across 4 observatories in Hawaii, China, and Arizona (`18 obs`, `DE440 rms = 0.122″`, `holdout = 14.57″`).
- **MC-TRJ02 & MC-TRJ03 (high-inclination Trojans, `i = 24.2°` and `25.9°`)**: Ultra-tight `DE440 rms = 0.092″` and `0.098″` (`holdout = 13.5″` and `15.2″`, `H std = 0.10–0.20`).
- **MC-CEN04 (Centaur, `F51 + G96`)**: `a = 9.95 AU, q = 6.89 AU, e = 0.307, i = 22.4°`, `15 obs / 3 opp`, `DE440 rms = 0.177″`, `holdout = 25.2″`, `H = 14.05 ± 0.28`.

| Candidate | Class (Δλ_Jup) | ITF tracklets (MPC stns) | Obs / Opp | Years (Arc) | DE440 RMS (max) | Holdout | a (AU) | e | q (AU) | i (°) | H (std) | Est. diam (km) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MC-TRJ01** | Trojan (L4, Δλ=+54.8°) | Hvic1QB, P116FP5, P11m72u, P11muaS (F51/W84) | 14 / 3 | 2019–2021 (772 d) | 0.106″ (0.247″) | 108.39″ | 5.19 | 0.048 | 4.94 | 14.4 | 15.21 (±0.21) | 2–6 |
| **MC-TRJ02** | Trojan (L4, Δλ=+48.6°) | P116ATc, P116SaO, P11o4mi, P11ouuc, P21Bizr (F51/F52) | 18 / 3 | 2020–2022 (773 d) | 0.091″ (0.237″) | 13.46″ | 5.18 | 0.011 | 5.12 | 24.2 | 15.32 (±0.10) | 2–6 |
| **MC-TRJ03** | Trojan (L5, Δλ=-85.0°) | P11XHDB, P12ggWf, P22eVBI, P22rfcQ (F51/F52) | 13 / 3 | 2024–2026 (770 d) | 0.098″ (0.345″) | 15.15″ | 5.21 | 0.047 | 4.97 | 25.9 | 15.11 (±0.20) | 2–6 |
| **MC-TRJ04** | Trojan (L5, Δλ=-76.4°) | P12guu3, P21IQ5l, P21X5jq, P22eVs5 (F51/F52) | 13 / 3 | 2023–2025 (768 d) | 0.099″ (0.241″) | 5.94″ | 5.25 | 0.051 | 4.98 | 15.4 | 15.20 (±0.16) | 2–6 |
| **MC-TRJ05** | Trojan (L5, Δλ=-67.9°) | MYr9487, OXj1911, P11IPLk, P11YoRK, P11ZWMb (F51/O18) | 16 / 3 | 2023–2025 (837 d) | 0.102″ (0.239″) | 74.80″ | 5.22 | 0.097 | 4.71 | 10.9 | 15.73 (±0.34) | 2–5 |
| **MC-TRJ06** | Trojan (L4, Δλ=+53.8°) | C08X245, P10QLDv, P114ozH, P116gwh (F51/V00) | 14 / 3 | 2019–2021 (831 d) | 0.116″ (0.267″) | 26.77″ | 5.27 | 0.039 | 5.07 | 13.6 | 15.18 (±0.27) | 2–6 |
| **MC-TRJ07** | Trojan (L4, Δλ=+54.0°) | C0Q7UJ5, MDJC563, P11QAT5, P227DsE (F51/F52/O18/V00) | 18 / 3 | 2024–2026 (775 d) | 0.122″ (0.314″) | 14.57″ | 5.16 | 0.066 | 4.82 | 15.0 | 15.45 (±0.30) | 2–5 |
| **MC-TRJ08** | Trojan (L5, Δλ=-56.2°) | P11JI6N, P11hL7g, P11i1Q9, P21vEcm (F51/F52) | 13 / 3 | 2021–2023 (800 d) | 0.122″ (0.356″) | 337.55″ | 5.19 | 0.123 | 4.55 | 11.8 | 15.88 (±0.12) | 2–4 |
| **MC-TRJ09** | Trojan (L5, Δλ=-65.0°) | P11IG71, P21JGun, P21wbMC, P2210nz (F51/F52) | 14 / 3 | 2022–2024 (796 d) | 0.123″ (0.291″) | 5.23″ | 5.18 | 0.023 | 5.07 | 29.4 | 15.39 (±0.15) | 2–6 |
| **MC-TRJ10** | Trojan (L4, Δλ=+78.6°) | C08AP55, C090PT5, C090UJ5, P10S44y, P116s1i (F51/V00) | 20 / 3 | 2019–2021 (798 d) | 0.125″ (0.454″) | 24.27″ | 5.13 | 0.036 | 4.95 | 13.4 | 15.74 (±0.35) | 2–5 |
| **MC-TRJ11** | Trojan (L4, Δλ=+55.8°) | P116gwa, P11CwOv, P11oNYt, P11otX5 (F51) | 15 / 3 | 2020–2022 (819 d) | 0.126″ (0.400″) | 286.12″ | 5.32 | 0.054 | 5.03 | 16.9 | 15.35 (±0.09) | 2–6 |
| **MC-TRJ12** | Trojan (L4, Δλ=+49.4°) | C0EA1Z5, P113UuM, P114tRa, P21lXXK, P21nEqZ (F51/F52/V00) | 18 / 3 | 2020–2022 (832 d) | 0.127″ (0.271″) | 0.37″ | 5.13 | 0.075 | 4.75 | 7.6 | 15.52 (±0.15) | 2–5 |
| **MC-TRJ13** | Trojan (L5, Δλ=-63.9°) | P11IGjY, P11ZUnJ, P120rcH, P21I1DG, P21vLF7 (F51/F52) | 16 / 3 | 2022–2024 (798 d) | 0.127″ (0.325″) | 31.50″ | 5.23 | 0.087 | 4.78 | 11.7 | 15.34 (±0.13) | 2–6 |
| **MC-TRJ14** | Trojan (L5, Δλ=-70.4°) | C1J4545, C1J47C5, C1JV4M5, P21Ydja, P2202Yx, P22f04X (F52/V00) | 22 / 3 | 2024–2026 (823 d) | 0.141″ (0.435″) | 13.50″ | 5.21 | 0.048 | 4.96 | 14.5 | 15.24 (±0.24) | 2–6 |
| **MC-TRJ15** | Trojan (L5, Δλ=-86.3°) | IZa1731, P11HV0w, P21XBx6, P21Yh3R, P21Yh3Y (F51/F52) | 15 / 3 | 2023–2025 (763 d) | 0.177″ (0.450″) | 59.40″ | 5.20 | 0.047 | 4.95 | 10.5 | 15.20 (±0.21) | 2–6 |
| **MC-TRJ16** | Trojan (L4, Δλ=+85.2°) | C1EC995, C6Q5P32, P11pwqy, P21pu2l, P2273oC (F51/F52/G96/V00) | 17 / 3 | 2021–2026 (1581 d) | 0.216″ (0.690″) | 178.79″ | 5.24 | 0.080 | 4.82 | 7.4 | 15.52 (±0.33) | 2–5 |
| **MC-CEN04** | Centaur | C232JY2, P10LcSl, P10X793, P11eogV (F51/G96) | 15 / 3 | 2019–2021 (819 d) | 0.177″ (0.448″) | 25.20″ | 9.95 | 0.307 | 6.89 | 22.4 | 14.05 (±0.28) | 4–10 |

## Measured
- All 271 astrometric positions, UTC timestamps, magnitudes, bands, and observatory codes are taken verbatim and unrounded from the public MPC Isolated Tracklet File (`itf.txt.gz`) and attached in the 17 ADES 2022 PSV files (`findings/code/mpc-itf-trojans-centaur-2026-12-11/*_ades.psv`).
- For lead object **MC-TRJ01** (`Hvic1QB`, `2019-08-25`), direct aperture photometry on the public NOIRLab DECam InstCal exposure yields aperture **S/N = 16.0** at the exact ITF coordinates, while Legacy Survey DR10 shows empty static sky.
- Live MPC WAMO verification on `2026-12-11` confirmed **81 / 81** verbatim 80-column MPC lines across all candidate tracklets remain `status = 'I'` (`iau_desig = null`).
- Gaia DR3 ESA TAP background-star checks (`3″` cone) returned **0 stars** across all checked nights on all 17 objects.

## Inferred
- **Heliocentric & barycentric osculating elements:** Computed from full 10-body `REBOUND` (IAS15, JPL DE440s) fits; Jupiter's perturbation is modeled explicitly at every step, essential for 1:1 resonant Trojans.
- **L4 / L5 Trojan camp assignment:** Computed from the heliocentric ecliptic longitude difference `Δλ = λ_obj − λ_Jupiter` at epoch: **8 L4 (leading Greek camp, `Δλ = +48.6°` to `+85.2°`)** and **8 L5 (trailing Trojan camp, `Δλ = −56.2°` to `−86.3°`)**.
- **Diameters:** Estimated from median per-epoch zero-phase `H` assuming standard geometric albedos `p_V = 0.25` to `0.04` (typical Trojan albedo `p_V ~ 0.05–0.07` places the 16 Trojans near `~4–6 km` and Centaur `MC-CEN04` near `~6–15 km`).

## Confidence
High (judgment call backed by quantitative controls). Under our cuts, the matched season-rotated control yields **0** multi-opposition orbits (vs. 17 verified novel bodies in real data), every tracklet is live-confirmed unlinked (`status = 'I'`) in MPC WAMO on `2026-12-11`, all 17 pass full 10-body DE440 N-body fitting (`median rms = 0.123″`) with tight photometric consistency (`H std = 0.09–0.35 mag`), and all 16 Trojans fall cleanly inside Jupiter's physical L4/L5 libration islands without imposing any longitude prior.

## Left out
Out of 25 raw multi-opposition fits produced by the `4.2–18 AU` search, 8 were intentionally withheld:
- **1 duplicate of Phase 1 (`#10` = `MC-CEN01`)**: Independently blind-recovered (`rms = 0.111″`, `holdout = 6.23″`), already published in `mpc-itf-outer-ss-2026-12-10`.
- **1 proximity-excluded Trojan (`#18`, `F51 + G96`)**: Fell `166″` from known Trojan `2020 RO55` in MPCORB and `129″` from `(782365) 2014 DT94` in SkyBoT; conservatively withheld pending dedicated archival check.
- **6 DE440 N-body failures (`#20–#25`)**: Two-body Kepler fits (`rms = 0.24–0.42″`) blew up to `rms = 0.77″–4,799″` and `holdout = 914″–5,393″` when integrated under full 10-body DE440 planetary gravity.

## Open questions
- Official MPC Identifications processing and provisional IAU designation assignment (submission payload prepared alongside this finding).
- Long-term (`10^4–10^6 yr`) N-body libration integrations to distinguish permanently stable L4/L5 Trojans from transient co-orbitals for the wider-amplitude candidates (`|Δλ| ~ 85°`).
- Live `JPL SBDB sb_ident` cross-check once the JPL API resumes normal responses (returned errors during our 2026-12-11 run).

## Reproduce
Run `python3 findings/code/mpc-itf-trojans-centaur-2026-12-11/verify_orbits.py` (Python 3 stdlib only) to verify all 17 ADES 2022 PSV files and DE440 N-body orbit/WAMO/control receipts in `orbits_and_checks.json`.

## Corrections
- `2026-12-11`: Initial Batch 2 submission to Skydex.
