---
parent: els25a
id: symplectic-100myr-dynamics
title: "Corrected JPL DE441 multi-scale dynamics: circulating today (P_circ = 26.4 kyr), recurrent temporary 1:-1 captures, and 200-Myr survival"
kind: refinement
author: Nassim Louissi (@OortCloudd)
date: 2026-12-11
summary: "JPL DE441 rerun (fixing prior plan94 -0.1075 AU Neptune error found by Wolk & Shapley): 0/65 clones librate today (P_circ = 26.40 kyr), 50/65 capture in +-2 Myr, 32/32 survive +-50 Myr (32/32 +100, 29/32 -100 Myr) with 21.6 Myr median true 1:-1 libration/200 Myr."
reproduce:
  command: "python3 findings/code/els25a/verify_els25a.py --live-de441"
  files:
    - path: findings/code/els25a/hybrid_symplectic.c
      label: "Democratic Heliocentric symplectic + adaptive DOPRI5 C integrator (exact JPL DE441 GMs + a_N guard)"
    - path: findings/code/els25a/dynamics_100myr_summary.json
      label: "Derived 72-obs DE441 fit, +-2 Myr (65-clone) & +-100 Myr (32-clone, 5-kyr alias-free) metrics, and 19-unused-DES audit"
  data_inputs: "72-observation JPL DE441 N-body orbit fit & covariance (47 Rubin X05 + 23 DECam W84 + 2 ESO VST 309); live JPL Horizons DE441 barycentric vectors (Sun+inner+JSUN); live JPL SBDB query"
images:
  figure: findings/assets/els25a/els25a_100myr_dynamics.webp
  figure_caption: "Corrected JPL DE441 dynamics: (A) controlled DE441 circulation (P_circ = 26.4 kyr) vs prior plan94 fake libration; (B) temporary 1:-1 captures vs proximity zone across +-2 Myr (65 clones); (C) 200-Myr evolution & survival (32 clones, 5-kyr alias-free); (D) Niku/Drac nodal precession (+154.9 deg/Myr)."
plot:
  mode: timeseries
  x_label: Time from present (Myr)
  y_label: Clone Fraction (%)
  y_suffix: "%"
  x_min: -100
  x_max: 100
  y_min: 0
  y_max: 105
  y_ref: 50
  series:
    - label: "Bound surviving clones (32/32 +-50 Myr; 29/32 -100 Myr, 32/32 +100 Myr)"
      color: "#0f766e"
      style: line
      points:
        - [-100.0, 90.6]
        - [-97.5, 90.6]
        - [-95.0, 90.6]
        - [-92.5, 93.8]
        - [-90.0, 93.8]
        - [-87.5, 93.8]
        - [-85.0, 93.8]
        - [-82.5, 93.8]
        - [-80.0, 93.8]
        - [-77.5, 93.8]
        - [-75.0, 93.8]
        - [-72.5, 93.8]
        - [-70.0, 93.8]
        - [-67.5, 96.9]
        - [-65.0, 96.9]
        - [-62.5, 96.9]
        - [-60.0, 96.9]
        - [-57.5, 96.9]
        - [-55.0, 100.0]
        - [-52.5, 100.0]
        - [-50.0, 100.0]
        - [-47.5, 100.0]
        - [-45.0, 100.0]
        - [-42.5, 100.0]
        - [-40.0, 100.0]
        - [-37.5, 100.0]
        - [-35.0, 100.0]
        - [-32.5, 100.0]
        - [-30.0, 100.0]
        - [-27.5, 100.0]
        - [-25.0, 100.0]
        - [-22.5, 100.0]
        - [-20.0, 100.0]
        - [-17.5, 100.0]
        - [-15.0, 100.0]
        - [-12.5, 100.0]
        - [-10.0, 100.0]
        - [-7.5, 100.0]
        - [-5.0, 100.0]
        - [-2.5, 100.0]
        - [0.0, 100.0]
        - [2.5, 100.0]
        - [5.0, 100.0]
        - [7.5, 100.0]
        - [10.0, 100.0]
        - [12.5, 100.0]
        - [15.0, 100.0]
        - [17.5, 100.0]
        - [20.0, 100.0]
        - [22.5, 100.0]
        - [25.0, 100.0]
        - [27.5, 100.0]
        - [30.0, 100.0]
        - [32.5, 100.0]
        - [35.0, 100.0]
        - [37.5, 100.0]
        - [40.0, 100.0]
        - [42.5, 100.0]
        - [45.0, 100.0]
        - [47.5, 100.0]
        - [50.0, 100.0]
        - [52.5, 100.0]
        - [55.0, 100.0]
        - [57.5, 100.0]
        - [60.0, 100.0]
        - [62.5, 100.0]
        - [65.0, 100.0]
        - [67.5, 100.0]
        - [70.0, 100.0]
        - [72.5, 100.0]
        - [75.0, 100.0]
        - [77.5, 100.0]
        - [80.0, 100.0]
        - [82.5, 100.0]
        - [85.0, 100.0]
        - [87.5, 100.0]
        - [90.0, 100.0]
        - [92.5, 100.0]
        - [95.0, 100.0]
        - [97.5, 100.0]
        - [100.0, 100.0]
    - label: "True 1:-1 resonant libration (150-kyr span < 330 deg; 0% at t = 0)"
      color: "#1d4ed8"
      style: line
      points:
        - [-100.0, 7.6]
        - [-97.5, 11.6]
        - [-95.0, 9.7]
        - [-92.5, 9.5]
        - [-90.0, 8.3]
        - [-87.5, 6.5]
        - [-85.0, 8.1]
        - [-82.5, 7.1]
        - [-80.0, 8.0]
        - [-77.5, 7.2]
        - [-75.0, 8.9]
        - [-72.5, 7.8]
        - [-70.0, 6.2]
        - [-67.5, 4.6]
        - [-65.0, 2.9]
        - [-62.5, 7.9]
        - [-60.0, 6.1]
        - [-57.5, 5.4]
        - [-55.0, 7.9]
        - [-52.5, 8.5]
        - [-50.0, 7.2]
        - [-47.5, 5.7]
        - [-45.0, 9.1]
        - [-42.5, 6.4]
        - [-40.0, 4.9]
        - [-37.5, 10.2]
        - [-35.0, 8.5]
        - [-32.5, 9.8]
        - [-30.0, 13.5]
        - [-27.5, 11.3]
        - [-25.0, 11.8]
        - [-22.5, 12.7]
        - [-20.0, 16.4]
        - [-17.5, 10.5]
        - [-15.0, 8.0]
        - [-12.5, 9.2]
        - [-10.0, 19.3]
        - [-7.5, 19.7]
        - [-5.0, 21.0]
        - [-2.5, 27.6]
        - [0.0, 0.0]
        - [2.5, 45.8]
        - [5.0, 32.1]
        - [7.5, 23.8]
        - [10.0, 23.2]
        - [12.5, 21.6]
        - [15.0, 18.0]
        - [17.5, 19.1]
        - [20.0, 15.1]
        - [22.5, 11.2]
        - [25.0, 12.7]
        - [27.5, 19.2]
        - [30.0, 13.3]
        - [32.5, 7.5]
        - [35.0, 11.5]
        - [37.5, 11.9]
        - [40.0, 5.3]
        - [42.5, 4.8]
        - [45.0, 7.2]
        - [47.5, 2.8]
        - [50.0, 6.0]
        - [52.5, 12.9]
        - [55.0, 10.6]
        - [57.5, 6.5]
        - [60.0, 15.3]
        - [62.5, 13.7]
        - [65.0, 12.7]
        - [67.5, 8.6]
        - [70.0, 11.5]
        - [72.5, 12.3]
        - [75.0, 7.9]
        - [77.5, 11.2]
        - [80.0, 12.8]
        - [82.5, 7.0]
        - [85.0, 7.0]
        - [87.5, 10.7]
        - [90.0, 5.9]
        - [92.5, 7.0]
        - [95.0, 11.4]
        - [97.5, 6.9]
        - [100.0, 9.6]
    - label: "Neptune co-orbital proximity zone |a - a_N| < 0.45 AU (%)"
      color: "#93c5fd"
      style: line
      points:
        - [-100.0, 13.5]
        - [-97.5, 14.4]
        - [-95.0, 15.7]
        - [-92.5, 8.6]
        - [-90.0, 6.9]
        - [-87.5, 12.6]
        - [-85.0, 11.7]
        - [-82.5, 6.5]
        - [-80.0, 11.1]
        - [-77.5, 9.5]
        - [-75.0, 7.8]
        - [-72.5, 7.8]
        - [-70.0, 3.9]
        - [-67.5, 4.6]
        - [-65.0, 5.5]
        - [-62.5, 6.7]
        - [-60.0, 5.6]
        - [-57.5, 6.4]
        - [-55.0, 7.3]
        - [-52.5, 6.5]
        - [-50.0, 2.4]
        - [-47.5, 6.5]
        - [-45.0, 10.5]
        - [-42.5, 12.3]
        - [-40.0, 11.2]
        - [-37.5, 12.1]
        - [-35.0, 12.2]
        - [-32.5, 6.4]
        - [-30.0, 6.8]
        - [-27.5, 12.3]
        - [-25.0, 16.8]
        - [-22.5, 24.0]
        - [-20.0, 32.3]
        - [-17.5, 34.6]
        - [-15.0, 28.4]
        - [-12.5, 30.7]
        - [-10.0, 37.1]
        - [-7.5, 37.7]
        - [-5.0, 48.5]
        - [-2.5, 67.2]
        - [0.0, 100.0]
        - [2.5, 49.9]
        - [5.0, 41.6]
        - [7.5, 35.0]
        - [10.0, 30.6]
        - [12.5, 27.6]
        - [15.0, 29.6]
        - [17.5, 30.7]
        - [20.0, 26.0]
        - [22.5, 20.9]
        - [25.0, 26.0]
        - [27.5, 20.0]
        - [30.0, 14.9]
        - [32.5, 11.4]
        - [35.0, 15.0]
        - [37.5, 15.2]
        - [40.0, 9.3]
        - [42.5, 11.9]
        - [45.0, 16.1]
        - [47.5, 11.4]
        - [50.0, 14.9]
        - [52.5, 10.6]
        - [55.0, 10.2]
        - [57.5, 9.2]
        - [60.0, 16.1]
        - [62.5, 5.6]
        - [65.0, 5.6]
        - [67.5, 12.1]
        - [70.0, 10.9]
        - [72.5, 7.0]
        - [75.0, 3.5]
        - [77.5, 5.1]
        - [80.0, 7.7]
        - [82.5, 5.1]
        - [85.0, 6.0]
        - [87.5, 6.8]
        - [90.0, 9.3]
        - [92.5, 6.8]
        - [95.0, 6.2]
        - [97.5, 6.1]
        - [100.0, 1.6]
evidence:
  - label: Ephemeris fix (DE441)
    value: "Replaced Astropy builtin (ERFA plan94, a_N = 29.96194 AU, da = -0.10751 AU, |dv| = 11.75 m/s) with live JPL Horizons DE441 (a_N = 30.06946 AU) in fit, C integrator, and verify script"
  - label: Present 1:-1 state (65 clones)
    value: "0/65 clones librate at t = 0 (confirming Shapley 0/64 & Wolk 0/65); phi* circulates at +272.7 deg/20 kyr (P_circ = 26.40 kyr, range 26.27-26.49 kyr)"
  - label: Temporary 1:-1 captures (+-2 Myr)
    value: "Wolk/Shapley 150-kyr (<330 deg) criterion: 30/65 (46%) capture within +-300 kyr, 50/65 (77%) within +-2 Myr (mean libration duty cycle 30.8%)"
  - label: 200-Myr survival (32 clones)
    value: "32/32 (100%) survive +-50 Myr & +100 Myr; 29/32 (90.6%) survive -100 Myr (3 bwd ejections at -55.4, -69.1, -93.4 Myr); 0/32 Jupiter-crossing, 0/32 bound prograde flips"
  - label: 200-Myr true 1:-1 stickiness
    value: "32/32 (100%) clones librate temporarily (5-kyr alias-free); cumulative median 21.6 Myr / 200 Myr (10.8%, max 42.2 Myr); single episode med 0.30 Myr, longest/clone med 3.83 Myr (max 21.5 Myr)"
  - label: Niku/Drac precession (DE441)
    value: "Prograde nodal drift dOmega/dt = +154.9 deg/Myr (p16-p84: 147.6-167.9, P_Omega = 2.32 Myr); +-25 deg corridor crossed in ~0.33 Myr"
---

## Erratum (2026-12-11) — Correction of the `plan94` Ephemeris Artifact
The initial `2026-12-10` version of this follow-up initialized the giant planets using `astropy`'s default `builtin` ephemeris (`ERFA plan94`), which has a `11.75 m/s` velocity offset on Neptune (`a_N = 29.96194` vs true JPL DE441 `30.06946 AU`, `da = -0.10751 AU`). That inward shift accidentally placed Neptune on top of ELS25A (`a_bary = 29.94725 AU`), turning present-day circulation into spurious `1:-1` libration (`~3.6 Myr` continuous capture, `-88 kyr` Uranus injection).

We warmly credit **Sam Shapley (`@samshapley`, `els25a-independent-check`)** for first demonstrating `0/64` present-day libration under JPL `DE440s` and **Joshua Wolk (`@WoshuaJolk`, `ephemeris-and-zero-des-audit`)** for isolating the exact `ERFA plan94` root cause. The entire orbit fit (now 72 observations including **James Guillochon's `@guillochon`** 2 ESO VST `309` Nov 2017 precoveries) and both `±2 Myr` and `±100 Myr` ensembles have been completely re-run from **live JPL Horizons DE441** initial vectors, with exact DE441 GMs and an explicit startup `a_N in [30.02, 30.12] AU` guard added to `hybrid_symplectic.c` and `verify_els25a.py`.

## Corrected Findings (JPL DE441, 72-Observation Orbit)
- **Controlled C-integrator root-cause verification (`[-150, +150] kyr`, `dt = 25 d`):** Running the exact same `hybrid_symplectic.c` binary on the 72-obs nominal orbit reproduces both camps identically: `plan94` produces fake `66-kyr` libration (immediately flagged by the new `a_N` guard), whereas **JPL DE441** produces monotonic circulation (`+272.6 deg / 20 kyr`, `P_circ = 26.41 kyr`, 150-kyr span `1823 deg`).
- **Present-day circulation & Uranus-driven temporary `1:-1` captures (`[-2, +2] Myr`, 65 DE441 clones, `dt = 40 d`, 1-kyr cadence, `1.60M` `DOPRI5` handovers, `max|dE/E| = 1.94e-7`, `max|dL/L| = 2.46e-12`):** **`0/65` clones librate at `t = 0`** (`P_circ = 26.40 kyr`, range `26.27-26.49 kyr`). Because ELS25A's ascending node lies at `r_asc = 20.09 AU` near Uranus (`a_U = 19.19 AU`), `82%` bwd / `97%` fwd of clones experience Uranus Hill-sphere flybys (`median d_min = 0.264 AU` bwd / `0.060 AU` fwd) that repeatedly inject clones across Neptune's `1:-1` separatrix. Using the exact Wolk/Shapley `150-kyr` (`span(phi*) < 330 deg`) libration criterion, **`30/65` (`46%`)** capture temporarily inside `[-300, +300] kyr` and **`50/65` (`77%`)** inside `[-2, +2] Myr`, with a **mean true libration duty cycle of `30.8%`** over `[-2, +2] Myr` (`0%` at `t = 0`, rising to `16.9%` at `+200 kyr`, `30.8%` at `+500 kyr`, `27.7%` at `+1 Myr`, and `35.4-40.0%` between `-1 Myr` and `-200 kyr`).
- **200-Myr retrograde longevity & alias-free true `1:-1` stickiness (`[-100, +100] Myr`, 32 DE441 clones, `dt = 120 d`, 5-kyr alias-free recording, `32.7M` `DOPRI5` handovers, `max|dE/E| = 1.76e-6`, `max|dL/L| = 9.34e-9`):**
  - **Survival:** **`32/32` (`100%`) survive `±50 Myr`** (confirming Shapley's `32/32`), **`32/32` (`100%`) survive `+100 Myr`**, and **`29/32` (`90.6%`) survive `-100 Myr`** (`3` clones ejected backward at `-55.4`, `-69.1`, and `-93.4 Myr`; `tau_1/2 >> 100 Myr`). Zero clones cross Jupiter (`0/32` with `q < 5.2 AU`), and `0/32` flip prograde while bound (bound `i = 113.6-179.9 deg`, `q = 6.73-32.30 AU`, `a = 18.5-4116 AU`; only 1 escaping clone dipped to `i = 74.2 deg` during hyperbolic ejection at `-93.4 Myr`).
  - **True `1:-1` resonant libration across 200 Myr (5-kyr alias-free sampling, avoiding the `25-kyr` vs `26.4-kyr` aliasing pitfall):** **`32/32` (`100%`) clones enter temporary `1:-1` libration** both backward (`32/32`) and forward (`32/32`), spending a **median `21.6 Myr` out of `200 Myr` (`10.8%`, `p16-p84: 15.0-31.9 Myr`, max `42.2 Myr`)** in true `1:-1` libration (`11.5 Myr` forward, `8.4 Myr` backward), compared to `31.7 Myr` (`15.8%`) in the co-orbital proximity zone `|a - a_N| < 0.45 AU`. Median episode duration is `0.30 Myr` (`p16-p84: 0.18-1.08 Myr`), and the longest single temporary capture per clone has median `3.83 Myr` (max `21.5 Myr`).
- **Niku/Drac orbital plane precession (DE441):** With Uranus `0.127 AU` closer in DE441 (`19.186` vs `19.059 AU`), nodal precession strengthens slightly to **`dOmega/dt = +154.9 deg/Myr`** (`p16-p84: 147.6-167.9 deg/Myr`, `P_Omega = 2.32 Myr`), crossing the `+/-25 deg` Niku/Drac corridor in only **`~0.33 Myr`**.
- **Updated verification figure:** Compressed 4-panel DE441 summary figure at `findings/assets/els25a/els25a_100myr_dynamics.webp`.
