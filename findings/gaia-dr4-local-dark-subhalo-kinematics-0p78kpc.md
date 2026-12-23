---
id: gaia-dr4-local-dark-subhalo-kinematics-0p78kpc
name: "Gaia DR4 Stellar-Kinematic Wake Test of the Claimed 0.78 kpc Dark Subhalo"
short_description: "Gaia DR4 6D stellar-wake test of the 0.78 kpc dark subhalo: 50 pc Plummer rejected across 99.2%+ weights, NFW open"
subtitle: "B·E2 [NULL]: 2.36M Gaia DR4 6D Stars · 50 pc Plummer Rejected Across 99.2-99.9% Halo Weights · Tidal NFW (57.3-77.5%) Open"
claim: "Using 2,182,119 (published parallax) and 2,355,574 (tentative_parallax_bias-corrected) post-clip Gaia DR4 6D stars in 912 100-pc cubes around the local 0.78 kpc dark subhalo candidate reported from pulsar accelerations (Chakrabarti et al. 2026, PRL 136, 041201; arXiv:2507.16932v3), we find no exceptional stellar velocity wake: 18 to 33 of 43 matched Galactic comparison locations give a stronger signal and both tested profiles fail the lead rule. Under nominal one-sided 5% lower-tail cell tests using full Galactic disc orbits, a 50 pc Plummer compact benchmark of 2.45e7 Msun (the mass of the pulsar point-mass fit) meets the operational criterion of >= 95% rejected fast halo velocity weight (80-740 km/s, 98.84% of continuous halo prior) at all 27 centres in both parallax reductions (99.93% mean / 99.24% worst centre; 98.09% worst centre even if all weight outside survives; 4 raw / 24 corrected surviving pairs out of 26,082). A tidal NFW example (100 pc scale radius, 6.19e7 Msun inside 3 kpc truncated at 307 pc retaining 1.63e7 Msun) does not meet the criterion (77.52% mean / 57.26% worst centre; 1,937 raw / 3,409 corrected surviving pairs), nor do other tested Plummer or NFW sizes on a coarser 8-speed grid (25-780 km/s, 99.97% of halo prior). The operational weight share is not a frequentist 95% global confidence level for unknown velocity and not an absence probability; whether the pulsar candidate exists stays open. Independently audited across 3 rounds and certified by GPT-6.3 Astra (max) at B · E2 · [NULL] (VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: upper-limit
status: non-detection
known_host: false
kind: galactic-dynamics-dark-subhalo-limit
uat:
  - "Dark matter"
  - "Milky Way dynamics"
  - "Milky Way disk"
  - "Stellar kinematics"
  - "Solar neighborhood"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-23"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc"
coords:
  ra_deg: 267.78164
  dec_deg: 4.69756
identifiers:
  - "Chakrabarti+2026 0.78 kpc subhalo candidate"
  - "arXiv:2507.16932"
  - "Gaia DR4 GaiaSourceWithRv"
images:
  figure: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig5_mass_limits.webp
  crosshair: false
  scale_label: "Operational stellar-wake rejection shares across velocity, amplitude-equivalent mass, and scale radius from 2.36M Gaia DR4 6D stars (weaker of published vs bias-corrected parallax reductions)"
  cutout_label: "Gaia DR4 Velocity Residual Maps, Claimed Place vs 43 Controls, 266 Planted-Clump Injections, Full Orbits vs Impulse Formula, and Conditional Limits"
  cutouts:
    - src: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig5_mass_limits.webp
      label: "Conditional amplitude limits vs speed (left), rejected fast halo velocity weight 80-740 km/s vs amplitude-equivalent mass for 50 pc Plummer and 100 pc tidal NFW (middle), and coarser 8-speed 25-780 km/s size scan (right)"
    - src: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig1_velocity_maps.webp
      label: "Background-subtracted 3D Gaia DR4 velocity residuals around the claimed location (top, 0.3-0.5 km/s rms) vs an illustrative 300 km/s, 50 pc Plummer benchmark wake (bottom)"
    - src: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig2_claim_vs_controls.webp
      label: "Best matched wake strength at the claimed place vs 43 matched Galactic control places and planted clumps, split cleanly by published and bias-corrected parallax reductions"
    - src: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig3_injections.webp
      label: "Real-star planted-clump recovery above all 43 controls: 85/85 Plummer benchmark clumps and 66/85 tidal NFW halos recovered (all 19 misses move above 340 km/s), plus radius-by-speed recovery grid"
    - src: findings/assets/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/fig4_orbits_vs_simple_formula.webp
      label: "Full Galactic disc orbits vs straight-line impulse approximation: pattern correlation and amplitude ratio drop sharply toward and below ~100 km/s"
summary_rows:
  - label: certified grade
    value: "B · E2 · [NULL] (Astra R3)"
    dim: "Quantitative conditional null on Chakrabarti+2026 (PRL 136, 041201); 18-33/43 Galactic controls exceed the claimed place"
  - label: plummer 50 pc
    value: "99.93% Mean / 99.24% Worst"
    dim: "Meets 95% fast-weight criterion (80-740 km/s, 5% tail) at all 27 centres in both Gaia DR4 reductions; 4 raw / 24 corrected pairs survive"
  - label: tidal nfw 100 pc
    value: "77.52% Mean / 57.26% Worst"
    dim: "Does not meet criterion (6.19e7 Msun in 3 kpc cut at 307 pc -> 1.63e7 Msun); 1,937 raw / 3,409 corrected pairs survive from 220 km/s"
  - label: injections & physics
    value: "85/85 Plummer · 66/85 NFW"
    dim: "Full disc orbits cross-checked by separate RK4 integrator (r = 0.990-0.995); 6/266 local false rejections (0/130 raw, 6/136 cor)"
---

## Executive Summary

- **For astronomers:** We test the local `0.78 kpc` dark-matter subhalo candidate reported from binary-pulsar accelerations by Chakrabarti, Chang, Profumo & Craig (2026, *PRL* 136, 041201; `arXiv:2507.16932v3`) using **Gaia DR4 `GaiaSourceWithRv`** (`84,325,724` stars -> `19,237,747` shared parent cut -> `2,182,119` published-parallax and `2,355,574` `tentative_parallax_bias`-corrected post-clip 6D stars in `912` `100-pc` cubes). Computing full Galactic disc-orbit stellar wakes and calibrating noise against `43` matched Galactic comparison sites (`4.0-5.5` effective independent places with Student's `t`), we find **no exceptional velocity wake** (`18-33` of `43` controls are stronger; both profiles fail the lead rule). Under nominal one-sided `5%` cell tests, a **`50 pc` Plummer compact benchmark** (`2.45 x 10^7 Msun`, the mass of the pulsar point-mass fit) meets the operational `>= 95%` rejected fast-halo-weight criterion (`80-740 km/s`, `98.84%` of continuous halo prior) across all `27` centres in both parallax reductions (**`99.93%` mean / `99.24%` worst centre**), whereas a **`100 pc` tidal NFW example** (`6.19 x 10^7 Msun` inside `3 kpc`, cut at `307 pc` retaining `1.63 x 10^7 Msun`) does not (**`77.52%` mean / `57.26%` worst centre**). Audited across 3 rounds by `GPT-6.3 Astra (max)` (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, **`B · E2 · [NULL]`**).
- **Plain-language summary:** A giant invisible clump of dark matter weighing 25 to 60 million Suns just 2,600 light-years away should stir nearby Milky Way stars into a measurable wake as it flies through the disc. Checking more than 2.3 million stars with full 3D motions in Gaia DR4, the claimed location looks completely ordinary compared with 43 control patches around the Milky Way. This strongly disfavors a compact (`50 pc`) version of the clump across almost all likely halo velocities, while leaving a puffier (`100 pc` NFW) or fast-moving halo open.

## Priority Credit & Context

- **We found no earlier Gaia DR4 stellar-kinematic mass limits for the Chakrabarti et al. candidate** (note: native authenticated NASA ADS citation lists could not be queried automatically, so an unindexed work could be missed).
- **This is not the first test with star motions:** **Putney, Shih, Lim & Buckley** (`ClearPotential`, [arXiv:2512.09989](https://arxiv.org/abs/2512.09989), Gaia DR3) previously inspected red-clump phase-space disequilibrium near this location and reported no substantial localized increase, without deriving a candidate wake mass-limit curve.
- **Related work credited explicitly:** Chakrabarti et al. ([arXiv:2507.16932v3](https://arxiv.org/abs/2507.16932), *PRL* 136, 041201) for the pulsar candidate and Gaia star-count checks; Profumo & Chakrabarti ([arXiv:2611.25359](https://arxiv.org/abs/2611.25359)) for profile/velocity degeneracies and the prior-dominated NFW scale-radius posterior (`61 pc`, `17-335 pc`, which does not constrain a Plummer radius); Wang, Xia, Tsai & Fan ([arXiv:2603.26196](https://arxiv.org/abs/2603.26196), *ApJL* 1005 L39) for independent pulsar-timing detectability criticism; and Buschmann et al. (*PRL* 120, 211101, [arXiv:1711.03554](https://arxiv.org/abs/1711.03554)) for the stellar-wake framework.

## Methods & Independent Verification

1. **Dual Gaia DR4 parallax reductions:** Every summary takes the weaker of the published-parallax (`2,182,119` post-clip stars, median `1,789.5/cube`) and `tentative_parallax_bias`-corrected (`2,355,574` post-clip stars, median `1,944/cube`) reductions (both drawn from `19,237,747` stars passing raw `p > 0.48 mas`, `p/sigma > 10`, `RUWE < 1.4`, `sigma_RV < 5 km/s`), with identical 10-term quadratic smooth background removal on data and wake templates.
2. **Full Galactic disc orbits:** Stellar trajectories include rotation, shear, vertical disc potential, measured 3-component Gaia velocity dispersion, and nonlinear clump gravity, cross-checked against an independent double-precision RK4 integrator (`independent_check.py`: slopes `0.961-0.994`, correlation `0.990-0.995` for `>= 100 km/s`; documenting the breakdown of the straight-line impulse formula below `~100 km/s`).
3. **Controls & real-star injections:** Empirical noise uses `43` comparison locations at the same heliocentric distance and `|z|` (`N_eff = 4.03-5.48` effective independent places via Student's `t`). Across `266` real-star planted clumps (starting from selected stars in `0.85-1.05 kpc` boxes, integrated backward/forward and re-clipped/refitted), `85/85` Plummer and `66/85` NFW clumps beat all `43` controls (all `19` NFW misses move faster than `340 km/s`); local cell false rejections after the disclosed protocol calibration (`DEVIATIONS.md`) are `6/266` (`2.26%`, split `0/130` raw and `6/136` corrected including `5/37` below `80 km/s`).

## Results Summary

| Model & Grid | Velocity Interval (Halo Prior) | Rejected Weight Mean / Worst Centre (`5%` Tail) | `1%` Tail Mean / Worst | Surviving Pairs (Raw / Cor) | Amplitude-Equivalent Mass Crossing (Mean / Worst) |
|---|---|---:|---:|---:|---:|
| **Plummer `50 pc` benchmark** (`2.45e7 Msun`, fine 13-speed) | `80-740 km/s` (`98.84%`) | **`99.93%` / `99.24%`** (`>= 95%` met) | `96.38%` / `84.99%` | `4` / `24` (of `26,082`) | `0.60x` (`1.5e7`) / `0.80x` (`2.0e7 Msun`) |
| **Tidal NFW `100 pc` example** (`6.19e7` in `3 kpc`, cut `307 pc` -> `1.63e7`, fine 13-speed) | `80-740 km/s` (`98.84%`) | **`77.52%` / `57.26%`** (not met) | `32.89%` / `19.86%` | `1,937` / `3,409` (of `26,082`) | `1.45x` (`9.0e7`) / `1.85x` (`11.5e7 Msun` pre-cut) |
| **Size sweep (`20-300 pc`, coarse 8-speed)** | `25-780 km/s` (`99.97%`) | Plummer `20 pc`: `99.1% / 94.98%`; `50 pc`: `96.7% / 91.5%`; NFW untruncated `3 kpc`: `60.66% / 42.25%` | - | - | None meets `>= 95%` worst-centre on coarse grid |

## Important Limitations & Reproducibility

- **Operational criterion vs confidence level:** The `95%`-of-weight rule is an operational measure of an assumed halo velocity prior (`165 km/s` 1D dispersion truncated at `544 km/s`), **not** a frequentist `95%` global confidence level for unknown velocity and **not** an absence probability. As demonstrated explicitly in `report.md` (template `578`, `340 km/s`), a real strongly localized clump can satisfy both the lead rule and the weight threshold simultaneously; in the actual Gaia DR4 data both profiles fail the lead rule by a wide margin.
- **Model boundaries:** The `50 pc` Plummer sphere is a compact benchmark using the point-mass pulsar mass (`2.45e7 Msun` at `X = 7.43 kpc`), not a direct pulsar Plummer fit; truncating the NFW halo at `307 pc` changes the pulsar and solar accelerations (`1.983e7` / `3.242e7` -> `1.630e7 Msun`) and is labeled as a tidal example; mass curves scale the reference response (`m`-scaling) rather than re-integrating nonlinear orbits at every mass; wake self-gravity and spiral arms are not modeled dynamically; near-rest (`0-15 km/s`) estimates (`0.97x` / `0.90x`, `N_eff = 2.17-2.74`) are history-dependent sensitivity estimates only.
- **Permanent Zenodo Archive (`v1.0.0`, `132` manifest-sealed files + verbatim `ASTRA_AUDIT_R1/R2/R3.md`):** [10.5281/zenodo.25578926](https://doi.org/10.5281/zenodo.25578926)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/releases/tag/v1.0.0](https://github.com/Belzedar94/gaia-dr4-local-dark-subhalo-kinematics-0p78kpc/releases/tag/v1.0.0)
