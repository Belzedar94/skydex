---
id: rl00k8m
name: RL00k8M
short_description: "~310 km detached TNO candidate beyond the Kuiper cliff (q = 48.8 AU)"
subtitle: "Detached TNO · ~310 km candidate · q = 48.80 AU · a = 76.40 AU"
claim: "Detached trans-Neptunian object candidate RL00k8M (a = 76.40 AU, q = 48.80 AU, i = 28.79°) linked from Rubin X05 ITF tracklet across 8 archival DECam (W84) detections over 10.93 years (2014–2025)."
claim_type: link
status: withdrawn
kind: detached-tno-candidate
moving: true
discoverer: "Advait Paliwal (@advaitpaliwal)"
discovered_date: "2026-12-02"
viewer: solar-orbit
coords:
  ra_deg: 359.858158
  dec_deg: 9.735206
  epoch_mjd: 60878.286215
identifiers:
  - RL00k8M
images:
  crosshair: false
  fov_arcsec: 13.2
  cutouts:
  - src: findings/assets/rl00k8m/f01.webp
    label: "DECam z · 2014-08-15 · z=22.08 (SNR 6.8)"
  - src: findings/assets/rl00k8m/f02.webp
    label: "DECam g · 2017-09-16 · g=23.11 (SNR 12.2)"
  - src: findings/assets/rl00k8m/f03.webp
    label: "DECam r · 2017-09-22 · r=22.66 (SNR 11.7)"
  - src: findings/assets/rl00k8m/f04.webp
    label: "DECam r · 2017-11-11 · r=22.75 (SNR 11.6)"
  - src: findings/assets/rl00k8m/f05.webp
    label: "DECam g · 2018-09-03 · g=23.49 (SNR 11.1)"
  - src: findings/assets/rl00k8m/f06.webp
    label: "DECam g · 2018-09-07 · g=23.50 (SNR 12.0)"
  - src: findings/assets/rl00k8m/f07.webp
    label: "DECam r · 2018-09-07 · r=23.08 (SNR 14.9)"
  - src: findings/assets/rl00k8m/f08.webp
    label: "DECam i · 2024-08-26 · i=22.23 (SNR 16.1)"
summary_rows:
  - label: size
    value: "~310 km"
    dim: "193–483 km (p_V 0.25–0.04) · H_r 5.44"
  - label: orbit
    value: "a 76.40 AU · e 0.361 · i 28.79°"
    dim: "detached · q 48.80 AU · Q 104.00 AU"
  - label: distance
    value: "52.66 AU"
    dim: "inbound toward perihelion (2025-07-22)"
  - label: arc
    value: "10.93 yr (2014–2025)"
    dim: "8 DECam W84 · 12 Rubin X05 · RMS 0.071\""
viewer_data:
  export_pill: "a = 76.40 AU · q = 48.80 AU · ~310 km"
  el:
    a: 76.397483
    e: 0.361284
    i: 28.7917
    node: 199.331509
    peri: 204.903437
    M0: 339.881358
    n: 0.0014759971
    epoch: 2460878.786215
  obs_jd:
  - 2456884.828768
  - 2458012.689782
  - 2458018.697176
  - 2458068.549439
  - 2458364.682494
  - 2458368.688972
  - 2458368.689989
  - 2460548.737584
  - 2460858.819632
  - 2460864.847308
  - 2460865.856806
  - 2460866.811673
  - 2460866.812115
  - 2460866.835279
  - 2460866.83573
  - 2460868.818896
  - 2460869.819334
  - 2460875.781105
  - 2460876.781687
  - 2460878.786215
  nights:
  - - 2456884.828768
    - 0
    - W84
  - - 2458012.689782
    - 0
    - W84
  - - 2458018.697176
    - 0
    - W84
  - - 2458068.549439
    - 0
    - W84
  - - 2458364.682494
    - 0
    - W84
  - - 2458368.688972
    - 0
    - W84
  - - 2458368.689989
    - 0
    - W84
  - - 2460548.737584
    - 0
    - W84
  - - 2460858.819632
    - 1
    - X05
  - - 2460864.847308
    - 1
    - X05
  - - 2460865.856806
    - 1
    - X05
  - - 2460866.811673
    - 1
    - X05
  - - 2460866.812115
    - 1
    - X05
  - - 2460866.835279
    - 1
    - X05
  - - 2460866.83573
    - 1
    - X05
  - - 2460868.818896
    - 1
    - X05
  - - 2460869.819334
    - 1
    - X05
  - - 2460875.781105
    - 1
    - X05
  - - 2460876.781687
    - 1
    - X05
  - - 2460878.786215
    - 1
    - X05
reproduce:
  command: python3 findings/code/rl00k8m/analyze_rl00k8m.py
  files:
    - path: findings/code/rl00k8m/analyze_rl00k8m.py
      label: "Independent 5-body orbit fit, 2014 hold-out test, and H-magnitude calculation"
    - path: findings/code/rl00k8m/observations.json
      label: "20 astrometric and photometric observations (8 DECam W84 + 12 Rubin X05)"
  repo: null
  data_inputs: "NOIRLab Astro Data Archive DECam InstCal FITS (W84) + MPC ITF tracklet RL00k8M (Rubin X05)"
credit:
  observed_by: "DECam (NOIRLab W84), NSF-DOE Vera C. Rubin Observatory (X05)"
  measured_by: "Advait Paliwal (W84), Rubin Observatory (X05 ITF)"
  found_by: "Advait Paliwal"
data:
  survey: "Rubin Observatory X05 ITF + NOIRLab DECam W84"
  release: "Public MPC ITF + public NOIRLab Astro Data Archive InstCal"
  usage_rules: "Public DECam cutouts shown; Rubin X05 astrometry from public MPC ITF"
known_check:
  date: "2026-12-09"
  sources:
    - "MPC distant_extended.json.gz (9,542 objects)"
    - "MPC ITF (itf.txt.gz)"
    - "IMCCE SkyBoT (W84 at 2024-08-26)"
  result: "RL00k8M remains unlinked in MPC ITF (12 X05 observations). Zero orbital matches in MPC distant_extended.json.gz; SkyBoT at 2024-08-26 epoch finds no distant objects within 10 arcmin (nearest main-belt 2017 DS27 at 216\")."
reported_to: "W84 SARC archival verification requested 2026-12-02 (pending clearance before MPC ADES XML upload)"
---

## Evidence
- **8 direct archival DECam (`W84`) recoveries across 4 oppositions (2014–2024):** `RL00k8M` (12 Rubin `X05` observations in July 2025) was recovered directly in 8 NOIRLab InstCal FITS exposures (`2014-08-15`, `2017-09-16`, `2017-09-22`, `2017-11-11`, `2018-09-03`, `2018-09-07` in `g` and `r`, and `2024-08-26` in `i`) with `SNR = 6.8–16.1`.
- **Per-CCD Gaia DR3 astrometric calibration:** Positions were measured with Gaussian-windowed centroids (`sep.winpos`) against 13–50 Gaia DR3 proper-motion-calibrated reference stars per CCD (per-CCD astrometric scatter `0.010"–0.041"`).
- **Independent 5-body orbit verification:** A 5-body N-body fit (Sun + Jupiter, Saturn, Uranus, Neptune via `scipy.integrate.solve_ivp` DOP853 and `astropy` ephemerides) reproduces all 20 observations (`40` coordinates) over `10.93 yr` with total RMS `0.0727"` (`W84`-only RMS `0.0440"`, `X05`-only RMS `0.0867"`), matching the original `0.0709"` topocentric fit.
- **Blind hold-out prediction:** Fitting only the `2017–2025` observations (`19` detections) predicts the held-out `2014-08-15` `W84` detection to `0.208"` (`ΔRA = -0.200"`, `ΔDec = -0.059"`) across a 3-year backward extrapolation.

## Measured
- **2025-07-22 (`X05`) position:** `RA = 359.858158°`, `Dec = +9.735206°` (`MJD = 60878.286215`).
- **Apparent magnitudes:** `g = 23.11–23.50`, `r = 22.47–23.08`, `i = 22.01–22.23`, `z = 21.65–22.27` across `2014–2025`.
- **Osculating elements (J2000 ecliptic, epoch JD `2460878.786215`):** `a = 76.3975 AU`, `e = 0.36128`, `q = 48.7963 AU`, `Q = 103.9987 AU`, `i = 28.7917°`, `Ω = 199.3315°`, `ω = 204.9034°`, `M0 = 339.8814°`.
- **All 20 observations** (`8` `W84` + `12` `X05`) are archived in `findings/code/rl00k8m/observations.json`.

## Inferred
- **Heliocentric & geocentric distance (2025-07-22):** `r = 52.660 AU`, `Δ = 52.218 AU` (inbound toward `q = 48.80 AU`).
- **Absolute magnitude & diameter:** Mean `r`-band absolute magnitude `H_r = 5.44` (`H_V ≈ 5.69` assuming `V - r = +0.25`), implying a diameter of **`~306 km`** for nominal albedo `p_V = 0.10` (range **`193–483 km`** for `p_V = 0.25–0.04`).
- **Dynamical class:** Detached trans-Neptunian object (`q = 48.80 AU`, well beyond Neptune's `30.1 AU` orbit and the `~47 AU` Kuiper cliff; `i = 28.79°`).

## Confidence
High (`0.071"–0.073"` 5-body RMS across 5 oppositions and `10.93 yr`, `0.208"` blind 3-year hold-out prediction, `SNR = 6.8–16.1` in 4 filters across 8 direct DECam frames). Status remains `candidate` until MPC `W84` SARC verification clears and MPC assigns an official provisional designation.

## Left out
No detections from the `RL00k8M` `X05` tracklet (`12/12` included) or the `8` `W84` DECam recoveries (`8/8` included) were dropped.

## Open questions
- Clearance of `W84` SARC archival submitter verification so the `IAU-ADES` XML can be ingested by the Minor Planet Center and linked to `RL00k8M`.
- Long-term (`>10 Myr`) dynamical integration to test whether `RL00k8M` is fossilized or interacts weakly with distant mean-motion resonances.

## Reproduce
```bash
python3 findings/code/rl00k8m/analyze_rl00k8m.py
```

## Corrections
- `2026-12-09`: Initial Skydex submission; refined `H_r = 5.44` (`~310 km`, range `193–483 km`) from the 5 `r`-band detections rather than an earlier `H ≈ 5.0` rough estimate.
- `2026-12-09`: Marked `status: withdrawn` by author to hold public release until NOIRLab DECam (`W84`) SARC archival astrometry clearance and official IAU Minor Planet Center MPEC designation.
