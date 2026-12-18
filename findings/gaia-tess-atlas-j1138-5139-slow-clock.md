---
id: gaia-tess-atlas-j1138-5139-slow-clock
name: 'ATLAS J1138-5139: Slow Apparent Orbital Chirp Across 11.41 Years of Gaia + TESS Timing'
short_description: Apparent Pdot = (-1.723 +/- 0.322)e-12 s/s in 27.68-min binary ATLAS J1138-5139 over 11.41 yr (A E2)
subtitle: Gaia DR4 G (125) + TESS S37/S90/S99/S100 timings | Primary A / E2 / [PHYS]
claim: Measures an apparent orbital period derivative of Pdot = (-1.723 +/- 0.322) x 10^-12 s/s (-0.0544 ms/yr; day-clustered error; six-season deletion scale 0.462 x 10^-12 s/s) in the 27.68-minute mass-transferring double white dwarf ATLAS / SMSS J1138-5139 (Gaia DR4 5369709061413007360, TIC 938779482) across 11.41 years of 125 Gaia DR4 G visits and four TESS sector timings (S37, S90, S99, S100; held-out S100 residual -1.17 +/- 2.09 s). Under stable intra-instrument waveforms, this apparent rate is roughly half the published point-mass gravitational-wave predictions (-3.720 +/- 0.193 x 10^-12 s/s from Kosakowski et al., ApJ 987, 205, 2025, Delta chi2 = 35.01; -3.581 from Chickles et al., Delta chi2 = 30.36; constant period Delta chi2 = 27.48). Credits Kosakowski et al. (2025), Chickles et al., and Ranaivomanana et al. (A&A 704, A70). Allowing relative Gaia-to-TESS phase drift yields Pdot = -2.74 +/- 1.11 x 10^-12 s/s (Delta chi2 = 0.75 vs journal GR), so intrinsic inspiral and mass-transfer
  rates remain E1.
claim_type: characterization
status: candidate
known_host: true
kind: compact-binary-timing
uat:
- White dwarf stars
- Compact binary stars
- Mass transfer
- Gravitational wave sources
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-tess-atlas-j1138-5139-slow-clock
  command: python verify_offline.py
coords:
  ra_deg: 174.54544
  dec_deg: -51.663651
identifiers:
- ATLAS J1138-5139
- SMSS J1138-5139
- TIC 938779482
- Gaia DR4 5369709061413007360
images:
  figure: findings/assets/gaia-tess-atlas-j1138-5139-slow-clock/fig1_j1138_slow_clock.webp
---

## Summary

Combining **11.41 years** of `125` Gaia DR4 `G` visits and four TESS sector timings (`S37, S90, S99`, plus held-out `S100`) for the known 27.68-minute mass-transferring double white dwarf **ATLAS / SMSS J1138-5139** (`Gaia DR4 5369709061413007360`, `TIC 938779482`) gives an apparent orbital period derivative of **Pdot = (-1.723 +/- 0.322) x 10^-12 s/s** (`-0.0544 ms/yr`, day-clustered; six-season deletion scale `0.462 x 10^-12 s/s`; `chi2 = 115.29 / 113 dof`).

Assuming stable intra-instrument waveforms with independent Gaia and TESS phase zero points, this apparent optical rate is about half the published point-mass gravitational-radiation predictions (`-3.720 x 10^-12 s/s` from Kosakowski et al. 2025, `Delta chi2 = 35.01`; `-3.581` from Chickles et al., `Delta chi2 = 30.36`), while strongly disfavoring a constant period (`Delta chi2 = 27.48`). Held-out TESS Sector 100 (`-18.80 +/- 2.09 s` vs forecast `-17.63 +/- 1.44 s`) matches within `-1.17 s`, though S100 alone does not yet separate the refitted alternatives.

## Model Comparison

| Refitted Clock Model (Fixed Nuisance Terms) | D = Pdot / 10^-12 (s/s) | Increase in chi2 (Fixed Phase) | Increase in chi2 (Free Relative Drift) |
|---|---:|---:|---:|
| Free quadratic, independent G phase | -1.723 | 0.00 | 0.00 (best D = -2.736 +/- 1.11) |
| Constant period | 0.000 | +27.48 | Viable only with strong drift |
| Chickles et al. point-mass GR (1.02 + 0.24 M_sun) | -3.581 | +30.36 | +0.56 |
| Kosakowski et al. ApJ 987, 205 (1.02 + 0.25 M_sun) | -3.720 | +35.01 | +0.75 |

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Kosakowski et al. (ApJ 987, 205, 2025, DOI:10.3847/1538-4357/add1cf) and Chickles et al. characterized the binary, accretion, and masses while leaving `Pdot` for future observations; Ranaivomanana et al. (A&A 704, A70, arXiv:2510.23776) independently recovered its Gaia DR3 period (`1660.92192 s`) without measuring a derivative.
- **Physical limits (`E1`):** Because allowing a relative linear phase drift between Gaia `G` and TESS (`-4.24 +/- 4.46 s/yr`) shifts `D` to `-2.74 +/- 1.11` and reduces the cost of the Kosakowski et al. point-mass GR rate to just `Delta chi2 = 0.75`, intrinsic inspiral slowing, conservative mass-transfer rates, and accretion-spot drift remain E1. Prospective future-epoch timings in `replay/predictions.csv` provide the clean discriminant.

## Independent Verification and Reproducibility

Certified on Round 2 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `72/72` `SHA256SUMS.txt` entries matched and `12/12` outputs reproduced byte-identically offline in [`Belzedar94/gaia-tess-atlas-j1138-5139-slow-clock`](https://github.com/Belzedar94/gaia-tess-atlas-j1138-5139-slow-clock) (`v1.0.0`).
