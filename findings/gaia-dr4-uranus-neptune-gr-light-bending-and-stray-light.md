---
id: gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light
name: "Gaia DR4 Epoch Astrometry Near Uranus and Neptune Fits General Relativistic Light Bending (and Reveals an Inward Astrometric Bias Near Jupiter and Saturn)"
short_description: "Gaia DR4 starlight near Uranus & Neptune fits GR bending (0.83+/-0.14) + inward bias near Jupiter/Saturn (A·E1)"
subtitle: "Gaia DR4 2014-2020 (A·E1 [PHYS] & [INFRA]): Uranus+Neptune 0.830 +/- 0.138 of GR (0/500 Nulls) · Saturn/Jupiter Inward Shift up to 0.52-1.8 mas"
claim: "Using 1,154 stars (1,483,439 AGIS-accepted CCD positions across 169,455 focal-plane passes, exact 4,589-star closure) from official ESA Gaia DR4 EPOCH_ASTROMETRY during 2014-2020 close approaches to all four giant planets, we test General Relativistic (GR) light deflection by Uranus and Neptune and measure near-planet astrometric residuals around Jupiter and Saturn. Conditional on ESA's documented DR4 GREM relativistic subtraction (verified in official ESA DR4 documentation and Hernandez et al. 2026 to include Uranus and Neptune) and an assumed unit AGIS response, the directly measured combined residual is -0.16984 +/- 0.13803, yielding a recovered combined ice-giant bending amplitude of 0.830 +/- 0.138 of GR (exploratory ratio 6.0 from zero bending; 0/500 far-pass random trials exceed the signal, nominal 1/501 rank resolution under exchangeability; Uranus 0.796 +/- 0.196 from 7 closest passes of 4 stars, Neptune 0.864 +/- 0.195; A · E1 · [PHYS]), with Jupiter (1.029 +/- 0.017) and Saturn (0.985 +/- 0.005) beyond 8 planet radii as positive controls and no prior published light-bending measurement found for Uranus or Neptune. Inside ~8 planet radii of Jupiter and Saturn, DR4 epoch positions exhibit a steep inward shift toward the planet reaching 0.5195 +/- 0.1090 mas near Saturn (visit-jackknife error; +/- 0.0234 formal) and ~1.8 mas near Jupiter, likely due to stray planet light (A · E1 · [INFRA]). Certified VERDICT: ASTRA_CERTIFIED_P2_EUREKA across three GPT-6.3 Astra (max) rounds (82/82 Cold 1T == Cold 4T byte-exact, 145/145 tamper + 10/10 R1 escapes + 42/42 full-precision unused-transit boundary mutations rejected, 51/51 DR5 prospective tests PASS). Honest E1 caveats are explicitly disclosed: dependence on ESA's GREM subtraction and unverified unit AGIS response, 7.76% (346/4,459) flag-independent unused CCD positions near Uranus/Neptune (largely early-mission gaps), noisy 46-star fainter hold-out (0.80 +/- 0.58 Uranus, 3.15 +/- 0.96 Neptune), and 2.4-error separation from Newtonian half-bending."
claim_type: characterization
status: candidate
known_host: true
kind: planetary-relativistic-light-deflection-and-stray-light
uat:
  - "General relativity"
  - "Gravitational deflection"
  - "Astrometry"
  - "Uranus"
  - "Neptune"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-22"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light"
coords:
  ra_deg: 25.0
  dec_deg: 10.0
  epoch_mjd: 58000.0
identifiers:
  - "Uranus-799-Gaia-DR4"
  - "Neptune-899-Gaia-DR4"
  - "Jupiter-599-Gaia-DR4"
  - "Saturn-699-Gaia-DR4"
  - "ESA-Gaia-DR4-GREM"
images:
  figure: findings/assets/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/fig1_four_planets.webp
  crosshair: false
  scale_label: "Recovered gravitational light bending (1 + fitted residual in units of GR subtracted by Gaia DR4) for Jupiter (>8 R), Saturn (>8 R), Uranus, Neptune, pooled ice giants (0.830 +/- 0.138), and fainter hold-out stars"
  cutout_label: "Four-Planet GR Light-Bending Summary, Separation-Dependent Profiles, Near-Planet Inward Astrometric Bias for Jupiter & Saturn, and 500-Trial Far-Pass Random Nulls"
  cutouts:
    - src: findings/assets/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/fig1_four_planets.webp
      label: "Measured light bending relative to GR (conditional on ESA DR4 GREM subtraction): Jupiter 1.029 +/- 0.017 and Saturn 0.985 +/- 0.005 (>8 radii), Uranus 0.796 +/- 0.196, Neptune 0.864 +/- 0.195, pooled ice giants 0.830 +/- 0.138, plus weaker fainter hold-out"
    - src: findings/assets/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/fig2_distance.webp
      label: "Bending amplitude vs angular separation across all four giant planets showing pass counts per bin, formal and visit-jackknife bars, and the innermost Saturn/Jupiter dips"
    - src: findings/assets/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/fig3_stray_light.webp
      label: "Systematic inward astrometric shift toward Jupiter and Saturn inside ~8 planet radii (0.5195 +/- 0.1090 mas near Saturn, ~1.8 mas near Jupiter, plus single innermost Saturn pass) with both formal and visit-jackknife error bars"
    - src: findings/assets/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/fig4_nulls.webp
      label: "500 far-pass random null trials for Uranus (max 0.43 vs data 0.80) and Neptune (max 0.32 vs data 0.86), illustrating 0/500 exceedances and nominal 1/501 rank resolution under exchangeability"
summary_rows:
  - label: uranus + neptune gr
    value: "A · E1 · [PHYS] (0.830 +/- 0.138)"
    dim: "Uranus 0.796 +/- 0.196, Neptune 0.864 +/- 0.195 (0/500 far-pass nulls); conditional on ESA DR4 GREM subtraction"
  - label: jupiter / saturn bias
    value: "A · E1 · [INFRA] (0.52-1.8 mas)"
    dim: "Steep inward astrometric pull inside ~8 planet radii (Saturn 0.5195 +/- 0.1090 mas jackknife); likely stray light"
  - label: positive controls
    value: "Jup 1.029 · Sat 0.985 (>8 R)"
    dim: "1,154 stars, 1.48M accepted CCD positions, exact 4,589-star closure; executable Gaia DR5 test frozen"
  - label: astra r3 verdict
    value: "ASTRA_CERTIFIED_P2_EUREKA"
    dim: "82/82 Cold 1T==4T byte-exact, 145/145 tamper + 10/10 R1 escapes + 42/42 date-boundary tests + 51/51 DR5 tests PASS"
---

## Summary

Using `1,154` bright-subset stars (`1,483,439` AGIS-accepted CCD positions across `169,455` focal-plane passes, exact `4,589`-star closure) from official ESA Gaia DR4 `EPOCH_ASTROMETRY` (`2014-2020`), we test General Relativistic (GR) light bending by **Uranus** and **Neptune** (for which no prior published measurement was found) and characterize a steep **inward astrometric bias** within `~8` planet radii of **Jupiter** and **Saturn**.

- **Permanent Zenodo Archive (`v1.0.0`, 81 sealed files + Astra R1-R3 audits):** [10.5281/zenodo.25522651](https://doi.org/10.5281/zenodo.25522651)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/releases/tag/v1.0.0](https://github.com/Belzedar94/gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light/releases/tag/v1.0.0)

## Certified Measurements & Honest E1 Conditions (`GPT-6.3 Astra max` R3: `ASTRA_CERTIFIED_P2_EUREKA`)

| Measurement | Audited Value (`1 + residual` / Shift) | Scale v1.0 Grade |
|---|---|---|
| **Uranus + Neptune Pooled GR Bending** | **`0.830 +/- 0.138`** of GR (direct residual `-0.170 +/- 0.138`, exploratory ratio `6.0`; `0/500` far-pass nulls, nominal `1/501` rank resolution); **Uranus `0.796 +/- 0.196`**, **Neptune `0.864 +/- 0.195`** | **`A · E1 · [PHYS]`** |
| **Jupiter & Saturn Inward Bias (`< 8` Radii)** | Steep shift toward the planet: **`0.5195 +/- 0.1090 mas`** near Saturn (visit-jackknife error; `+/- 0.0234` formal), up to `~1.8 mas` near Jupiter; stray planet light is likely but not directly imaged | **`A · E1 · [INFRA]`** |
| **Positive Controls (`> 8` Radii) & Hold-Out** | **Jupiter `1.029 +/- 0.017`**, **Saturn `0.985 +/- 0.005`**; `46`-star fainter hold-out too noisy to strengthen (`0.80 +/- 0.58` Uranus, `3.15 +/- 0.96` Neptune); Jupiter quadrupole `0.24 +/- 0.35` (null) | Controls / Diagnostic |

**Why E1 (Honest Conditions):** ESA's official DR4 GREM documentation (independently verified by Astra R1 alongside Hernandez et al. 2026) confirms Uranus and Neptune are included in the subtracted relativistic light-deflection model; recovering `0.830 +/- 0.138` requires that subtraction and an assumed unit AGIS response. Flag-independent AGIS selection census (`346/4,459 = 7.76%` unused CCD positions near Uranus/Neptune, mostly documented early-mission gaps), unmatched far-pass nulls, and single-instrument provenance preclude `E2`. An executable Gaia DR5 prospective evaluator (`prospective/evaluate.py`, tested on `51/51` boundary cases) is frozen for post-DR4 (`JD > 2458869`) passes.
