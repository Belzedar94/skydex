---
parent: xmm40d
id: symplectic-100myr-dynamics
title: "200-Myr hybrid symplectic dynamics: borderline detached/weakly-diffusing eTNO (q = 37.4-42.8 AU, 25/25 survive, no Kozai or MMR lock)"
kind: refinement
author: Nassim Louissi (@OortCloudd)
date: 2026-12-10
summary: "25 covariance clones integrated over [-100, +100] Myr (Sun+inner+JSUN): 25/25 survive with q in 37.39-42.79 AU (d_min_N=6.14 AU). Straddles Gladman+2008 1.5 AU threshold (6/25 Detached incl. nominal 1.39 AU; med 1.79 AU); omega circulates ~9x (P=22.9 Myr)."
reproduce:
  command: python3 findings/code/xmm40d/verify_xmm40d.py
  files:
    - path: findings/code/xmm40d/hybrid_symplectic.c
      label: Democratic Heliocentric symplectic + adaptive DOPRI5 C integrator
    - path: findings/code/xmm40d/dynamics_100myr_summary.json
      label: Derived +-10 Myr high-res MMR scan and +-100 Myr secular stability metrics
  data_inputs: "5-opposition N-body orbit fit & covariance matrix from XMM40D W84+X05 astrometry; IAU 2015 / Astropy planetary ephemerides (Sun+inner+JSUN)"
plot:
  mode: timeseries
  x_label: Time from present (Myr)
  y_label: Barycentric Perihelion q (AU)
  y_suffix: " AU"
  x_min: -100
  x_max: 100
  y_min: 35.9
  y_max: 44.3
  y_ref: 38.0
  series:
    - label: "Nominal q(t) [AU]"
      color: "#0f766e"
      style: line
      points:
        - [-100.0, 38.528]
        - [-97.5, 37.664]
        - [-95.0, 38.091]
        - [-92.5, 38.775]
        - [-90.0, 38.48]
        - [-87.5, 37.99]
        - [-85.0, 37.975]
        - [-82.5, 38.782]
        - [-80.0, 38.814]
        - [-77.5, 38.291]
        - [-75.0, 38.342]
        - [-72.5, 39.159]
        - [-70.0, 38.886]
        - [-67.5, 38.272]
        - [-65.0, 38.465]
        - [-62.5, 39.124]
        - [-60.0, 38.54]
        - [-57.5, 38.083]
        - [-55.0, 38.71]
        - [-52.5, 38.933]
        - [-50.0, 38.196]
        - [-47.5, 37.982]
        - [-45.0, 38.584]
        - [-42.5, 38.59]
        - [-40.0, 37.856]
        - [-37.5, 37.876]
        - [-35.0, 38.8]
        - [-32.5, 38.672]
        - [-30.0, 37.918]
        - [-27.5, 38.05]
        - [-25.0, 38.74]
        - [-22.5, 38.693]
        - [-20.0, 38.334]
        - [-17.5, 38.2]
        - [-15.0, 38.949]
        - [-12.5, 39.042]
        - [-10.0, 38.962]
        - [-7.5, 39.034]
        - [-5.0, 39.284]
        - [-2.5, 39.985]
        - [-0.0, 39.974]
        - [2.5, 39.311]
        - [5.0, 39.132]
        - [7.5, 39.588]
        - [10.0, 40.195]
        - [12.5, 39.567]
        - [15.0, 38.99]
        - [17.5, 39.632]
        - [20.0, 40.184]
        - [22.5, 39.783]
        - [25.0, 39.266]
        - [27.5, 39.342]
        - [30.0, 39.443]
        - [32.5, 40.13]
        - [35.0, 40.04]
        - [37.5, 39.694]
        - [40.0, 39.38]
        - [42.5, 39.687]
        - [45.0, 40.318]
        - [47.5, 40.235]
        - [50.0, 40.146]
        - [52.5, 40.139]
        - [55.0, 40.219]
        - [57.5, 40.791]
        - [60.0, 41.127]
        - [62.5, 40.613]
        - [65.0, 40.078]
        - [67.5, 40.158]
        - [70.0, 40.664]
        - [72.5, 40.969]
        - [75.0, 40.469]
        - [77.5, 40.346]
        - [80.0, 40.281]
        - [82.5, 40.89]
        - [85.0, 41.304]
        - [87.5, 40.99]
        - [90.0, 40.387]
        - [92.5, 40.277]
        - [95.0, 40.201]
        - [97.5, 40.746]
        - [100.0, 40.757]
    - label: "25-clone min q(t) [AU]"
      color: "#dc2626"
      style: line
      points:
        - [-100.0, 38.065]
        - [-97.5, 37.664]
        - [-95.0, 37.625]
        - [-92.5, 37.517]
        - [-90.0, 37.749]
        - [-87.5, 37.99]
        - [-85.0, 37.975]
        - [-82.5, 37.552]
        - [-80.0, 37.445]
        - [-77.5, 37.694]
        - [-75.0, 37.794]
        - [-72.5, 37.818]
        - [-70.0, 37.893]
        - [-67.5, 37.587]
        - [-65.0, 37.497]
        - [-62.5, 38.282]
        - [-60.0, 37.975]
        - [-57.5, 37.457]
        - [-55.0, 37.735]
        - [-52.5, 37.978]
        - [-50.0, 37.769]
        - [-47.5, 37.558]
        - [-45.0, 38.108]
        - [-42.5, 38.044]
        - [-40.0, 37.856]
        - [-37.5, 37.876]
        - [-35.0, 38.215]
        - [-32.5, 38.235]
        - [-30.0, 37.918]
        - [-27.5, 38.05]
        - [-25.0, 38.74]
        - [-22.5, 38.693]
        - [-20.0, 38.334]
        - [-17.5, 38.2]
        - [-15.0, 38.899]
        - [-12.5, 39.042]
        - [-10.0, 38.962]
        - [-7.5, 38.966]
        - [-5.0, 39.11]
        - [-2.5, 39.912]
        - [-0.0, 39.973]
        - [2.5, 39.212]
        - [5.0, 39.063]
        - [7.5, 39.417]
        - [10.0, 39.436]
        - [12.5, 39.037]
        - [15.0, 38.369]
        - [17.5, 39.098]
        - [20.0, 39.049]
        - [22.5, 38.723]
        - [25.0, 38.763]
        - [27.5, 38.858]
        - [30.0, 39.309]
        - [32.5, 39.38]
        - [35.0, 38.865]
        - [37.5, 38.606]
        - [40.0, 39.013]
        - [42.5, 39.366]
        - [45.0, 38.842]
        - [47.5, 38.941]
        - [50.0, 38.847]
        - [52.5, 39.096]
        - [55.0, 39.063]
        - [57.5, 38.905]
        - [60.0, 38.866]
        - [62.5, 38.842]
        - [65.0, 38.528]
        - [67.5, 39.197]
        - [70.0, 38.705]
        - [72.5, 38.613]
        - [75.0, 38.463]
        - [77.5, 39.033]
        - [80.0, 38.924]
        - [82.5, 38.963]
        - [85.0, 38.556]
        - [87.5, 38.75]
        - [90.0, 39.039]
        - [92.5, 38.627]
        - [95.0, 38.93]
        - [97.5, 38.509]
        - [100.0, 38.613]
    - label: "25-clone max q(t) [AU]"
      color: "#2563eb"
      style: line
      points:
        - [-100.0, 40.371]
        - [-97.5, 40.376]
        - [-95.0, 39.993]
        - [-92.5, 40.15]
        - [-90.0, 40.431]
        - [-87.5, 40.593]
        - [-85.0, 40.142]
        - [-82.5, 40.053]
        - [-80.0, 40.563]
        - [-77.5, 40.67]
        - [-75.0, 40.339]
        - [-72.5, 40.139]
        - [-70.0, 40.011]
        - [-67.5, 40.608]
        - [-65.0, 40.638]
        - [-62.5, 40.159]
        - [-60.0, 40.138]
        - [-57.5, 40.521]
        - [-55.0, 40.624]
        - [-52.5, 40.593]
        - [-50.0, 40.317]
        - [-47.5, 40.387]
        - [-45.0, 40.461]
        - [-42.5, 40.184]
        - [-40.0, 40.62]
        - [-37.5, 40.643]
        - [-35.0, 40.486]
        - [-32.5, 40.133]
        - [-30.0, 40.143]
        - [-27.5, 40.404]
        - [-25.0, 40.778]
        - [-22.5, 40.515]
        - [-20.0, 40.001]
        - [-17.5, 39.837]
        - [-15.0, 40.667]
        - [-12.5, 40.584]
        - [-10.0, 40.062]
        - [-7.5, 39.651]
        - [-5.0, 39.907]
        - [-2.5, 40.121]
        - [-0.0, 39.975]
        - [2.5, 39.785]
        - [5.0, 39.65]
        - [7.5, 40.043]
        - [10.0, 40.703]
        - [12.5, 40.611]
        - [15.0, 40.154]
        - [17.5, 39.872]
        - [20.0, 40.567]
        - [22.5, 40.756]
        - [25.0, 40.965]
        - [27.5, 41.523]
        - [30.0, 42.032]
        - [32.5, 42.013]
        - [35.0, 42.14]
        - [37.5, 42.262]
        - [40.0, 42.788]
        - [42.5, 42.453]
        - [45.0, 41.724]
        - [47.5, 41.589]
        - [50.0, 42.098]
        - [52.5, 42.565]
        - [55.0, 42.226]
        - [57.5, 41.354]
        - [60.0, 41.366]
        - [62.5, 42.039]
        - [65.0, 42.467]
        - [67.5, 41.964]
        - [70.0, 41.363]
        - [72.5, 41.559]
        - [75.0, 41.976]
        - [77.5, 42.327]
        - [80.0, 42.289]
        - [82.5, 42.032]
        - [85.0, 41.74]
        - [87.5, 41.919]
        - [90.0, 42.459]
        - [92.5, 42.696]
        - [95.0, 42.453]
        - [97.5, 42.174]
        - [100.0, 41.931]
evidence:
  - label: 200-Myr survival (25 clones)
    value: "25/25 backward (-100 Myr) & 25/25 forward (+100 Myr) bound; min Neptune distance 6.14 AU (0 close encounters)"
  - label: Gladman+2008 10-Myr test (1.5 AU)
    value: "Clone-by-clone max-min in [0,+10] Myr: nominal 1.386 AU (<1.5 AU Detached), median 1.792 AU; 6/25 Detached (<1.5 AU) vs 19/25 Weakly Scattering (>1.5 AU)"
  - label: Diffusive a-evolution (sqrt(t))
    value: "Fwd median delta-a grows from 1.79 AU (10 Myr) to 5.37 AU (100 Myr, ratio 3.00x ~ sqrt(10)); 200-Myr median 9.36 AU (nom 8.39 AU)"
  - label: Perihelion elevation (200 Myr)
    value: "q in 37.39-42.79 AU across all 25 clones (nominal 37.61-41.32 AU; 20/25 stay strictly > 38.0 AU for all 200 Myr)"
  - label: Secular & Kozai-Lidov (200 Myr)
    value: "No Kozai lock: omega directly completes 8.0-9.9 full prograde cycles (25/25 clones; P_omega = 22.9 Myr, P_Omega = 36.3 Myr, P_varpi = 63.0 Myr); H_K conserved to 1.22%"
  - label: Neptune MMR audit (10 Myr)
    value: "0/25 clones librating in 5:1, 11:2, 16:3, 17:3, 23:4, 29:5, 35:6, 40:7, 41:7, or 6:1 MMRs (2-kyr sampling)"
  - label: Integrator conservation
    value: "max |dE/E| = 2.07e-06, max |dL/L| = 8.17e-09 (dt = 150 d for +-100 Myr; dt = 100 d for +-10 Myr)"
---

## Findings
- **Strict Gladman et al. (2008) 10-Myr forward classification (1.5 AU absolute max-min threshold, 25 covariance clones, `dt = 100 d`, `2-kyr` sampling):** `XMM40D` sits right on the **detached / weakly-scattering transition boundary**. Its **nominal orbit** has `a_max - a_min = 1.3857 AU < 1.5 AU` (formally **Detached**), while across all `25` covariance clones **`6/25` (`24%`) satisfy `a_max - a_min < 1.5 AU` (Detached)** and **`19/25` (`76%`) exceed `1.5 AU`** (`median = 1.7918 AU`, p16-p84 `1.38-2.61 AU`, range `1.03-4.56 AU` — formally **Weakly Scattering**). No clone is locked in any Neptune mean-motion resonance (`0/25` across `5:1` to `6:1` up to 7th order).
- **200-Myr long-term survival & stochastic `sqrt(t)` random-walk diffusion (`[-100, +100] Myr`, 25 clones, `dt = 150 d`):** **`25/25` backward and `25/25` forward survive bound** with zero close planetary encounters (`d_min(Neptune) = 6.14 AU`). Because `Delta_a` scales as `a^2 Delta_E` at `a ~ 97 AU`, weak distant Neptune kicks at perihelion (`q ~ 39-40 AU`) drive slow diffusive `a`-drift whose median grows from `1.79 AU` (`10 Myr`) to `5.37 AU` (`100 Myr`, ratio **`3.00x`**, matching `sqrt(10) = 3.16x` random-walk scaling) and `9.36 AU` over `200 Myr` (`nom = 8.39 AU`). Meanwhile perihelion remains stably elevated in **`q = 37.39-42.79 AU`** (`20/25` clones strictly `> 38.0 AU` across the entire `200 Myr`).
- **Directly resolved apsidal circulation (no Kozai-Lidov mechanism):** Over the `200-Myr` integration (no extrapolation required), argument of perihelion `omega` directly completes **`8.0-9.9` full prograde revolutions** across all `25/25` clones (`8.98` cycles nominal; median **`P_omega = 22.87 Myr`**), node `Omega` completes `~5.7` retrograde cycles (**`P_Omega = 36.28 Myr`**), and longitude of perihelion `varpi = Omega + omega` completes `~3.3` prograde cycles (**`P_varpi = 62.98 Myr`**). The Kozai integral `H_K = sqrt(1 - e^2) cos(i)` is conserved to `1.22%` while `i` oscillates smoothly within `18.5-28.4 deg`.
- **Verification figure:** Compressed 4-panel summary figure saved at `findings/assets/xmm40d/xmm40d_100myr_dynamics.webp`.
