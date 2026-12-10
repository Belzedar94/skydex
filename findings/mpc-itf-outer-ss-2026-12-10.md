---
id: mpc-itf-outer-ss-2026-12-10
name: MC-KBO01
batch_count: 4
short_description: Four unlinked outer Solar System bodies (1 KBO, 3 Centaurs) linked across surveys in the MPC ITF
claim: Four outer Solar System candidates (one classical Kuiper Belt object and three Centaurs) newly linked over 3 oppositions
  (2.1–6.2 yr arcs) from unlinked MPC Isolated Tracklet File detections across 7 observatories, with DE440 N-body rms 0.10–0.26",
  zero false positives in a season-rotated control, and no identification in MPCORB, CometEls, MPC WAMO, or IMCCE SkyBoT on
  2026-12-10.
claim_type: link of existing observations
status: candidate
kind: outer-solar-system-candidates
moving: true
discoverer: Marce Coll (@MarceColl)
discovered_date: '2026-12-10'
viewer: solar-orbit
coords:
  ra_deg: 353.2979167
  dec_deg: -4.1555556
  epoch_mjd: 58723.21664
identifiers:
- 'MC-KBO01 (ITF: HvxF1et, Hy1e2Ao, IALN1Km, IYfp1LY)'
- 'MC-CEN01 (ITF: H271686, P11SERy, P11UGy9, ON01336)'
- 'MC-CEN02 (ITF: I8Qg1R7, u1168c1, p0003O)'
- 'MC-CEN03 (ITF: LA174, G0Tm0Q, 6EA886B, 7E8D3F0, 8E8DED2)'
images:
  cutout: findings/assets/mpc-itf-outer-ss-2026-12-10/mc-kbo01-2019-08-28.webp
  cutout_label: MC-KBO01 · DECam VR · 2019-08-28 05:11 UTC · 120 s · ap S/N 19.5
  fov_arcsec: 24
  scale_label: 24" DECam VR single-epoch stamp (CCD pixel frame) centred on MC-KBO01; empty sky in Legacy DR10
summary_rows:
- label: candidates
  value: 4 linked outer-SS bodies (1 KBO + 3 Centaurs)
  dim: 16 unlinked ITF tracklets · 63 obs · 7 observatories
- label: MC-KBO01 (lead)
  value: a 42.63 AU · e 0.094 · q 38.64 AU · i 13.7°
  dim: W84 · 21 obs / 3 opp (2019–2021) · rms 0.101" · H 7.96
- label: MC-CEN01 (longest)
  value: a 19.92 AU · e 0.224 · q 15.46 AU · i 22.0°
  dim: T09+F51+O18 · 6.2 yr (2019–2025) · rms 0.111" · holdout 0.68"
- label: MC-CEN02 & CEN03
  value: a 23.98 AU (e 0.604) & a 11.83 AU (i 31.6°)
  dim: W84+F51 (rms 0.101", H std 0.13) & 688+691+G96 (rms 0.262")
- label: controls
  value: 0 false positives in season-rotated control
  dim: 89/100 blind known-TNO/Centaur recovery benchmark
viewer_data:
  export_pill: 4 outer Solar System candidates · MPC ITF cross-survey · 1 KBO + 3 Centaurs
  el:
    a: 42.63291
    e: 0.09362
    i: 13.72447
    node: 356.40781
    peri: 61.27658
    M0: 304.83971
    n: 0.0035430538
    epoch: 2459107.678081
  obs_jd:
  - 2458723.71664
  - 2458723.75112
  - 2458723.7856
  - 2458723.85497
  - 2458755.55984
  - 2458755.56504
  - 2458755.57711
  - 2458755.59779
  - 2458755.62535
  - 2458755.64259
  - 2458755.65808
  - 2458755.66325
  - 2458755.67535
  - 2459140.53065
  - 2459140.58589
  - 2459140.6136
  - 2459140.66883
  - 2459491.50215
  - 2459491.55805
  - 2459491.60518
  - 2459491.63792
  dots:
  - - 229.25836
    - -0.25566
    - 15.53
  - - 229.61639
    - -22.32803
    - 11.97
  - - 355.61416
    - -6.84137
    - 13.04
reproduce:
  command: python3 findings/code/mpc-itf-outer-ss-2026-12-10/verify_orbits.py
  files:
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/MC-KBO01_ades.psv
    label: 'MC-KBO01: ADES 2022 PSV astrometry (21 obs across W84)'
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/MC-CEN01_ades.psv
    label: 'MC-CEN01: ADES 2022 PSV astrometry (15 obs across F51, O18, T09)'
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/MC-CEN02_ades.psv
    label: 'MC-CEN02: ADES 2022 PSV astrometry (10 obs across F51, W84)'
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/MC-CEN03_ades.psv
    label: 'MC-CEN03: ADES 2022 PSV astrometry (17 obs across 688, 691, G96)'
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/orbits_and_checks.json
    label: Barycentric DE440 N-body orbits, per-epoch H photometry, control & benchmark receipts
  - path: findings/code/mpc-itf-outer-ss-2026-12-10/verify_orbits.py
    label: Self-contained stdlib verification script for attached ADES PSVs and orbit receipts
  repo: null
  data_inputs: Public MPC Isolated Tracklet File (itf.txt.gz, 8,886,336 ground observations), MPCORB.DAT.gz (1,598,841 orbits),
    CometEls.txt (983 comets), ObsCodes.html, JPL DE440s SPK ephemeris, and NOIRLab Astro Data Archive DECam InstCal image
    c4d_190828_051057_ooi_VR_v1.fits.fz (downloaded 2026-12-10).
credit:
  observed_by: Original survey observers at CTIO DECam (W84), Subaru HSC (T09), Pan-STARRS 1 (F51), WFST Lenghu (O18), Lowell
    Observatory (688), Spacewatch (691), and Mt. Lemmon Survey (G96)
  measured_by: Original survey astrometry as archived in the public MPC Isolated Tracklet File (ITF)
  found_by: Marce Coll (@MarceColl), cross-survey HelioLinC + DE440 N-body linking
data:
  survey: MPC Isolated Tracklet File (W84, T09, F51, O18, 688, 691, G96) + NOIRLab DECam public archive
  release: MPC ITF, MPCORB, CometEls, and WAMO snapshots of 2026-12-10; NOIRLab InstCal public archive
  usage_rules: 100% public MPC ITF astrometry and public NOIRLab DECam archive cutouts.
known_check:
  date: '2026-12-10'
  sources:
  - MPCORB.DAT.gz (1,598,841 minor planets, full catalog, 5' cone across epochs)
  - MPC CometEls.txt (983 comets, 10' cone across epochs)
  - MPC WAMO API (all 63 observations verified status='I', iau_desig=null)
  - MPC MPChecker (live 5' cone, V<=26.0 across all 4 candidates)
  - IMCCE SkyBoT conesearch (3'-5' cone at earliest & latest epochs; live Pluto sanity check returned 14 hits)
  - Gaia DR3 ESA TAP (3" background star check across nights)
  - macrogrants/skydex existing findings
  result: "No known minor planet, comet, designated object, or Skydex duplicate matched any of the four candidates on 2026-12-10 in MPCORB, CometEls, WAMO, live MPChecker, or SkyBoT. Every linked observation remains status='I' (unlinked ITF) in MPC WAMO. Note: JPL SBDB sb_ident timed out at 75 s."
reported_to: MPC Identifications Pipeline (2026-12-10, HTTP 200 acknowledged, payload sha256 ae2eb748e83ce1cd)
---

## Evidence
**Search & orbit fitting.** We ingested all 8,886,336 ground-based observations (2,496,832 nightly tracklets, after disambiguating reused MPC `trkSub` strings by observatory and 10-day time-gap splits) from the public MPC Isolated Tracklet File (`itf.txt.gz`, downloaded 2026-12-10). Selecting 192,964 slow tracklets (`rate <= 14″/hr`, of which 114,153 clean seeds had `span >= 0.25 hr` and linear `rms <= 1.0″`), we ran a 64-core Numba HelioLinC heliocentric clustering sweep across 15 overlapping 5-year windows (`1998–2027`, 36 logarithmic distance shells `10–150 AU`, 9 radial velocity slices), fitted barycentric two-body orbits, swept the full slow-tracklet archive for extra oppositions, and upgraded surviving multi-opposition orbits to full 10-body N-body integration (`REBOUND` IAS15 with Sun + Mercury–Pluto initialized from JPL DE440s and exact light-time + topocentric ERFA/IAU-2006 observatory states).

**Season-rotated control (0 false positives).** Running the exact same HelioLinC + orbit-fit pipeline on the identical 192,964 tracklets with each calendar year's RA shifted by `41° × (year − 2000)` produced 16,767 seed clusters (vs. 200,106 in real data) and 3 multi-opposition fits—all 3 were 3-night single-DOF overfits with `H_IQR = 3.2–4.0 mag` and `holdout = 108–2,096″`. Under our pre-specified cuts (`n_oppositions >= 3`, `n_nights >= 4`, `rms <= 0.30″`, `H std <= 0.60`, `>= 3` distinct ITF tracklets), the **control yielded 0 candidates** vs. **4 verified candidates in real data**.

**Blind known-object recovery benchmark.** Injecting 100 real known MPCORB TNOs and Centaurs (`a = 12–100 AU`, `e < 0.7`, `0.12″` astrometric noise, 4 nights across 3 oppositions) into the exact same HelioLinC + orbit fitter without revealing their positions recovered **89 / 100 (89%)** with `0.090″` median RMS and `0.071%` median semi-major axis error.

**Out-of-sample prediction & physical consistency.**
- **MC-CEN01 (`T09 + F51 + O18`)**: Fitting only the 2019 Subaru HSC and 2024 Pan-STARRS 1 oppositions predicts the independent 2025-05-01 WFST (Lenghu, China) detection **1 year later to `0.68″`**, with consistent solar-red color (`g − r = +0.49`) and `H = 10.26 ± 0.27` across 6.2 years.
- **MC-KBO01 (`W84`)**: 4 distinct DECam ITF tracklets (21 observations over 3 oppositions, `rms = 0.101″`, holdout `20.5″`, `H = 7.96 ± 0.26`). Direct inspection of the public NOIRLab DECam InstCal 120 s `VR` exposure (`2019-08-28 05:11:57 UTC`, `dt = 0.06 s` from the ITF epoch) shows a crisp point source at aperture **S/N = 19.5** (peak S/N = 7.7) at the exact predicted position, while the Legacy Survey DR10 deep static stack at the same coordinates is empty sky.
- **MC-CEN02 (`W84 + F51`)**: 5 nights over 5.1 years (`rms = 0.101″`). As the eccentric Centaur (`e = 0.604`) moved inward from `r = 18.41 AU` (2020) to `14.52 AU` (2024) to `13.51 AU` (2025), its apparent brightness rose by `1.4 mag` (`23.4 r → 22.5 r → 22.0 w`), yielding a rock-steady exact per-epoch absolute magnitude **`H = 10.98 ± 0.13`**.
- **MC-CEN03 (`688 + 691 + G96`)**: 17 observations across 3 oppositions (`rms = 0.262″`, holdout `20.6″`), including same-night interleaved detections from two independent Arizona telescopes (`688` Lowell and `691` Spacewatch) on `2006-01-30`.

| Candidate | ITF tracklets (MPC stns) | Obs / Nts / Opp | Years (Arc) | DE440 RMS (max) | Holdout | a (AU) | e | q (AU) | i (°) | Exact H (std) | Est. diam (km) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **MC-KBO01** | HvxF1et, Hy1e2Ao, IALN1Km, IYfp1LY (W84) | 21 / 4 / 3 | 2019–2021 (768 d) | 0.101″ (0.374″) | 20.46″ | 42.63 | 0.094 | 38.64 | 13.7 | 7.96 (±0.26) | 68–170 |
| **MC-CEN01** | H271686, ON01336, P11SERy, P11UGy9 (F51/O18/T09) | 15 / 4 / 3 | 2019–2025 (2252 d) | 0.111″ (0.271″) | 0.68″ | 19.92 | 0.224 | 15.46 | 22.0 | 10.26 (±0.27) | 24–59 |
| **MC-CEN02** | I8Qg1R7, p0003O, u1168c1 (F51/W84) | 10 / 5 / 3 | 2020–2025 (1862 d) | 0.101″ (0.303″) | 126.08″ | 23.98 | 0.604 | 9.50 | 13.8 | 10.98 (±0.13) | 17–42 |
| **MC-CEN03** | 6EA886B, 7E8D3F0, 8E8DED2, G0Tm0Q, LA174 (688/691/G96) | 17 / 4 / 3 | 2006–2008 (770 d) | 0.262″ (0.605″) | 20.55″ | 11.83 | 0.104 | 10.60 | 31.6 | 11.39 (±0.56) | 14–35 |

## Measured
- All 63 astrometric positions, UTC timestamps, magnitudes, bands, and MPC observatory codes are taken verbatim and unrounded from the public MPC Isolated Tracklet File (`itf.txt.gz`, downloaded 2026-12-10) and are provided unchanged in the four attached ADES 2022 PSV files (`findings/code/mpc-itf-outer-ss-2026-12-10/*_ades.psv`).
- For **MC-KBO01** (`HvxF1et`, `2019-08-28T05:11:57.6Z`), direct aperture photometry on the public NOIRLab DECam InstCal `VR` frame (`120 s` exposure, local annulus `10–22 px` sky subtraction, `4 px` aperture) yields `ap_snr = 19.46`, `peak_snr = 7.66`.
- Background-star contamination check against Gaia DR3 (3″ cone across checked nights) returned **0 stars** on all four candidates.
- Note on `ON01336` (`O18`): WFST reused the `trkSub` string `ON01336` on multiple dates in 2025 (some linked to numbered main-belt asteroids `29440`, `23596`, `849838`). MPC WAMO confirms that the 3 `2025-05-01` observations (`RA ~ 217.14°, Dec ~ +2.97°`) linked in **MC-CEN01** are specifically `status = 'I'` (`iau_desig = null`).

## Inferred
- **Orbits:** Barycentric ecliptic J2000 osculating orbital elements derived from full 10-body N-body `REBOUND` (IAS15, JPL DE440s) fits. Uncertainties are formal; 3-opposition arcs constrain `(a, e, q, i)` well for recovery ephemerides, with wider formal extrapolation uncertainty for `MC-CEN02` (`126″` leave-last-opp-out on a 2-opp fit across a 4-yr gap).
- **2026-12-10 predicted positions (used for the `solar-orbit` viewer dots):**
  - `MC-KBO01`: `RA = 359.98°`, `Dec = +1.46°`, `r = 40.14 AU`
  - `MC-CEN01`: `RA = 229.26°`, `Dec = -0.26°`, `r = 15.53 AU`
  - `MC-CEN02`: `RA = 229.62°`, `Dec = -22.33°`, `r = 11.97 AU`
  - `MC-CEN03`: `RA = 355.61°`, `Dec = -6.84°`, `r = 13.04 AU`
- **Diameters:** Estimated from median per-epoch zero-phase `H` assuming standard geometric albedos `p_V = 0.25` (lower bound) to `p_V = 0.04` (upper bound): `MC-KBO01` ~68–170 km, `MC-CEN01` ~24–59 km, `MC-CEN02` ~17–42 km, `MC-CEN03` ~14–35 km.

## Confidence
High (judgment call supported by quantitative controls). All four candidates pass our pre-specified cuts where the season-rotated control produces **0** false positives, our blind known-object benchmark recovers **89 / 100** known TNOs/Centaurs, every observation is independently confirmed `status = 'I'` (`iau_desig = null`) in live MPC WAMO on 2026-12-10, and the three strongest objects show either sub-arcsecond cross-telescope holdout (`MC-CEN01`: `0.68″`), direct 19.5σ archival pixel verification against empty static sky (`MC-KBO01`), or exact distance-driven `1.4 mag` perihelion brightening (`MC-CEN02`: `H std = 0.13 mag`).

## Left out
Out of 38 raw 3-opposition fits (`rms <= 0.45″`) produced by the `tno_v2` search, 34 were intentionally withheld:
- **30 three-night links** (`n_nights == 3`, zero cross-opposition degrees of freedom): showed huge leave-one-opposition-out holdout errors (`100″–27,000″`) and large magnitude scatter (`H_IQR = 1.0–7.3 mag`), matching the 3 false positives seen in our season-rotated control.
- **1 CFEPS internal multi-opposition ITF object** (`675`, `cfeps5j`, 15 obs / 7 nights / 3 opp, 2005–2007, `a = 39.37 AU`, `rms = 0.192″`, WAMO `status = 'I'`): all observations already carry the single CFEPS identifier `cfeps5j` in the ITF, so it is not a new cross-tracklet linkage.
- **1 high-inclination Subaru HSC candidate** (`T09`, `a = 33.92 AU, i = 77.0°`, 5 nights, `rms = 0.253″`, holdout `188.5″`): one tracklet (`/17BN7O`) returned `NOT_FOUND` in WAMO and the extreme inclination (`77°`) in a crowded deep field warrants independent image verification before claiming.
- **1 long-gap candidate** (`G96 + W84 + D29`, `a = 9.08 AU`, 2009/2020/2022, `rms = 0.330″`, `max_res = 1.074″`): dropped due to an 11-year gap, `> 1″` residual, and `3 mag` brightness jump (`23.3 g` to `19.3 R`).
- **1 single-observatory 4-night `T09` candidate** (`H428951`–`H449468`, `a = 32.54 AU`, `holdout = 3,558″`): dropped due to catastrophic holdout extrapolation failure.

## Open questions
- Official Minor Planet Center (MPC) ADES submission and `MPChecker` confirmation to assign IAU provisional designations.
- Additional archival precovery/recovery cutouts (e.g., 2020–2025 DECam / Pan-STARRS / Subaru HSC / WFST frames) to extend the arcs to 4+ oppositions and tighten 2026–2027 recovery ephemerides.
- Live `JPL SBDB sb_ident` query (timed out at 75 s during our 2026-12-10 verification run) as an extra independent cross-check alongside MPCORB, CometEls, WAMO, and SkyBoT.

## Reproduce
Run `python3 findings/code/mpc-itf-outer-ss-2026-12-10/verify_orbits.py` (Python 3 stdlib only) to validate all four attached ADES 2022 PSV files and orbit/control/benchmark receipts in `orbits_and_checks.json`. The full pipeline runs HelioLinC (`numba`), barycentric + `REBOUND` IAS15 DE440 orbit fitting, season-rotated control, and 100-object blind recovery benchmark directly from public `itf.txt.gz`, `MPCORB.DAT.gz`, `CometEls.txt`, `ObsCodes.html`, and `de440s.bsp`.

## Corrections
- `2026-12-10`: Initial submission to Skydex (`reported_to: not yet`).
- `2026-12-10`: Confirmed clear in live MPC MPChecker (5′ cone, V≤26.0) for all four candidates and submitted ITF-to-ITF linkages to the MPC Identifications Pipeline (HTTP 200 receipt acknowledged; payload sha256 `ae2eb748e83ce1cd00e8f776cb9d97b4391b09d7eff5523b8ee228abdea9cca9`).
