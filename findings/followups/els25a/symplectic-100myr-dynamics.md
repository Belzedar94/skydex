---
parent: els25a
id: symplectic-100myr-dynamics
title: "Multi-scale retrograde 1:-1 dynamics: 100% 200-Myr survival, ~3.6-Myr Uranus-triggered capture, and transient Niku/Drac crossing"
kind: refinement
author: Nassim Louissi (@OortCloudd)
date: 2026-12-10
summary: "Hybrid symplectic + adaptive DOPRI5 integrations (+-2 Myr, 51 clones; +-100 Myr, 31 clones, 30.6M handovers): 31/31 (100%) survive +-100 Myr (tau_1/2 >> 100 Myr), median 3.6-Myr current 1:-1 capture (32.4 Myr cumulative/200 Myr), Omega sweeps Niku/Drac in ~0.35 Myr."
reproduce:
  command: python3 findings/code/els25a/verify_els25a.py
  files:
    - path: findings/code/els25a/hybrid_symplectic.c
      label: Democratic Heliocentric symplectic + adaptive DOPRI5 C integrator
    - path: findings/code/els25a/dynamics_100myr_summary.json
      label: Derived +-2 Myr high-res capture and +-100 Myr survival/precession metrics
  data_inputs: "12-year N-body orbit fit & covariance matrix from ELS25A W84+X05 astrometry; IAU 2015 / Astropy planetary ephemerides (Sun+inner+JSUN); live JPL SBDB comparative query"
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
    - label: "Bound surviving clones (31/31 = 100%)"
      color: "#0f766e"
      style: line
      points:
        - [-100.0, 100.0]
        - [-97.5, 100.0]
        - [-95.0, 100.0]
        - [-92.5, 100.0]
        - [-90.0, 100.0]
        - [-87.5, 100.0]
        - [-85.0, 100.0]
        - [-82.5, 100.0]
        - [-80.0, 100.0]
        - [-77.5, 100.0]
        - [-75.0, 100.0]
        - [-72.5, 100.0]
        - [-70.0, 100.0]
        - [-67.5, 100.0]
        - [-65.0, 100.0]
        - [-62.5, 100.0]
        - [-60.0, 100.0]
        - [-57.5, 100.0]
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
        - [-0.0, 100.0]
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
    - label: "In Neptune 1:-1 co-orbital zone |a - a_N| < 0.45 AU (%)"
      color: "#2563eb"
      style: line
      points:
        - [-100.0, 12.9]
        - [-97.5, 9.7]
        - [-95.0, 9.7]
        - [-92.5, 12.9]
        - [-90.0, 9.7]
        - [-87.5, 12.9]
        - [-85.0, 9.7]
        - [-82.5, 12.9]
        - [-80.0, 6.5]
        - [-77.5, 9.7]
        - [-75.0, 12.9]
        - [-72.5, 3.2]
        - [-70.0, 9.7]
        - [-67.5, 6.5]
        - [-65.0, 12.9]
        - [-62.5, 12.9]
        - [-60.0, 12.9]
        - [-57.5, 12.9]
        - [-55.0, 12.9]
        - [-52.5, 16.1]
        - [-50.0, 3.2]
        - [-47.5, 12.9]
        - [-45.0, 6.5]
        - [-42.5, 16.1]
        - [-40.0, 12.9]
        - [-37.5, 12.9]
        - [-35.0, 12.9]
        - [-32.5, 9.7]
        - [-30.0, 12.9]
        - [-27.5, 22.6]
        - [-25.0, 19.4]
        - [-22.5, 22.6]
        - [-20.0, 25.8]
        - [-17.5, 19.4]
        - [-15.0, 19.4]
        - [-12.5, 29.0]
        - [-10.0, 25.8]
        - [-7.5, 48.4]
        - [-5.0, 38.7]
        - [-2.5, 32.3]
        - [-0.0, 100.0]
        - [2.5, 51.6]
        - [5.0, 41.9]
        - [7.5, 38.7]
        - [10.0, 35.5]
        - [12.5, 51.6]
        - [15.0, 38.7]
        - [17.5, 32.3]
        - [20.0, 29.0]
        - [22.5, 19.4]
        - [25.0, 19.4]
        - [27.5, 16.1]
        - [30.0, 22.6]
        - [32.5, 25.8]
        - [35.0, 19.4]
        - [37.5, 9.7]
        - [40.0, 9.7]
        - [42.5, 6.5]
        - [45.0, 12.9]
        - [47.5, 9.7]
        - [50.0, 12.9]
        - [52.5, 16.1]
        - [55.0, 9.7]
        - [57.5, 6.5]
        - [60.0, 6.5]
        - [62.5, 12.9]
        - [65.0, 12.9]
        - [67.5, 12.9]
        - [70.0, 9.7]
        - [72.5, 12.9]
        - [75.0, 16.1]
        - [77.5, 6.5]
        - [80.0, 16.1]
        - [82.5, 12.9]
        - [85.0, 22.6]
        - [87.5, 25.8]
        - [90.0, 22.6]
        - [92.5, 25.8]
        - [95.0, 22.6]
        - [97.5, 19.4]
        - [100.0, 12.9]
evidence:
  - label: 200-Myr bound survival (31 clones)
    value: "31/31 (100%) survive backward (-100 Myr) & forward (+100 Myr); tau_1/2 >> 100 Myr; 0/31 ejected, 0/31 flipped prograde (i in 114.1-179.9 deg)"
  - label: Present 1:-1 capture episode
    value: "Untruncated median 3.60 Myr (IQR 0.57-7.94 Myr, max 15.8 Myr); 51-clone +-2 Myr hires: 100% at +200 kyr, 67% at +1 Myr, 59% at +2 Myr"
  - label: Cumulative 1:-1 stickiness (200 Myr)
    value: "Median 32.4 Myr out of 200 Myr (16%; p16-p84 7.4-67.6 Myr, max 89.7 Myr); 28/31 revisit 1:-1 past +1 Myr"
  - label: Uranus capture mechanism
    value: "Ascending node at r_asc = 20.09 AU crosses Uranus (19.2 AU); 100% of 51 clones experience Uranus Hill-sphere encounters (median d_min = 0.077 AU bwd, 0.073 AU fwd)"
  - label: Niku/Drac plane precession
    value: "Prograde nodal drift dOmega/dt = +129.9 deg/Myr (P_Omega = 2.77 Myr); +-25 deg corridor around Omega=250.5 deg crossed in ~0.35 Myr"
  - label: JPL SBDB uniqueness (2026-12-10)
    value: "0 known retrograde bodies with a in 28-32 AU have q > 7.62 AU (all 10 known are low-q Damocloids/comets); smallest a among all 11 known i>=90 deg, q>=15 AU bodies"
---

## Findings
- **Extraordinary 200-Myr retrograde dynamical longevity (`[-100, +100] Myr`, 31 clones, `dt = 120 d` + `30.6M` adaptive `DOPRI5` close-encounter handovers, `max|dE/E| = 1.76e-06`):** **`31/31` (`100%`) of covariance clones survive bound** both backward to `-100 Myr` and forward to `+100 Myr` (`tau_1/2 >> 100 Myr`), with **`0/31` ejections, `0/31` Jupiter-crossing orbits (`q < 5.2 AU`), and `0/31` prograde flips** (`i` evolves across `114.1-179.9 deg`, `q` across `5.74-30.72 AU`, `a` across `21.19-460.7 AU`; only `3/31` fwd / `2/31` bwd briefly cross Saturn `q < 10 AU`). Despite deep Uranus (`median d_min = 0.014 AU`) and Neptune (`0.031 AU`) approaches, high retrograde encounter speeds (`v_rel ~ 12.5 km/s`) suppress gravitational deflection cross-sections by `~25x` compared to prograde Centaurs (Greenstreet et al. 2012; Namouni & Morais 2018).
- **Uranus-triggered Myr-scale retrograde `1:-1` Neptune co-orbital stickiness (`[-2, +2] Myr`, 51 clones, `dt = 50 d` + `[-100, +100] Myr`, 31 clones):** Because `ELS25A`'s ascending node lies at `r_asc = 20.09 AU` (within `0.9 AU` of Uranus), `100%` of clones undergo Uranus Hill-sphere flybys (`median d_min = 0.077 AU` bwd) that inject/extract it into Neptune's `1:-1` retrograde resonance. Inside capture, `phi*` executes coherent libration cycles (`P_lib ~ 66 kyr`) punctuated by single-cycle separatrix slips while `omega` remains locked near `~346 deg`. Across `51` high-res clones, **`100%` remain co-orbital at `+200 kyr`**, **`67%` at `+1 Myr`**, and **`59%` at `+2 Myr`**. Untruncated across `[-100, +100] Myr` (`31` clones), the **present continuous co-orbital episode has median duration `3.60 Myr`** (`IQR 0.57-7.94 Myr`, max `15.8 Myr`), and clones spend a **median cumulative `32.4 Myr` out of `200 Myr`** (`16%`, max `89.7 Myr`; `16.9 Myr` forward; `28/31` revisit `1:-1` past `+1 Myr`, `12.9%` still co-orbital at `+/-100 Myr`)!
- **Transient Niku/Drac orbital plane membership:** Under pure 4-giant-planet perturbations, `ELS25A`'s retrograde node precesses prograde at **`dOmega/dt = +129.9 deg/Myr`** (`P_Omega ~ 2.77 Myr`; `+151.7 deg/Myr` over `+/-5 Myr`), crossing the `+/-25 deg` corridor around the Chen et al. (2016) Niku/Drac plane (`Taowu 243.9 deg`, `Drac 261.1 deg`) in only **`~0.35 Myr`**. Its current nodal alignment is therefore dynamically transient absent an external secular perturber.
- **Uniqueness in JPL SBDB (queried 2026-12-10):** Among all 10 known retrograde bodies (`i >= 90 deg`) with `a in [28, 32] AU`, every previously catalogued object is a low-perihelion Damocloid or Halley-type comet (`q <= 7.62 AU`). Among all 11 known high-perihelion retrograde bodies (`i >= 90 deg, q >= 15 AU`), `ELS25A` (`a = 29.95 AU, q = 19.87 AU`) has the smallest semi-major axis (`5.7 AU` inside `(471325) Taowu`) and is the **first high-perihelion retrograde `1:-1` Neptune co-orbital candidate**.
- **Verification figure:** Compressed 4-panel summary figure saved at `findings/assets/els25a/els25a_100myr_dynamics.webp`.
