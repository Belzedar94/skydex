---
id: gaia-dr4-toi1408-d-3d-orbit
name: "TOI-1408 d: Joint Gaia DR4 1D-AL + 520-RV Orbital Constraint and Mid-2027 Test"
short_description: "Joint Gaia DR4 1D-AL + 520-RV constraint on TOI-1408 d and falsifiable mid-2027 RV test (B E2)"
subtitle: "Gaia DR4 700 AL CCDs + 34 RVS + 520 Korth RVs + 18 FFOREST RVs (targets Peter Gao and David Nataf hunts) · Primary B · E2 · [OBJ]"
claim: "Combines 700 Gaia DR4 along-scan (AL) CCD measurements, 34 Gaia DR4 RVS epochs, all 520/520 ground radial velocities from Korth et al. (2024) through BJD 2460480.63 (11 labelled series), and 18/19 out-of-transit FFOREST radial velocities from Galazutdinov et al. (2023) to place a conditional 3D orbital constraint on the previously reported outer companion TOI-1408 d (Gaia DR4 2275130045974715904, d = 140.35 pc; crediting Korth et al. 2024, Baluev 2026, ESA Gaia DR4 JerkColour sig = 19.13, Espinoza-Retamal et al. 2026, and prior SkyDex accelerations). Under split early (Dec 2019) vs late (2021-2024) TRES calibration, the conditional short-orbit posterior yields P = 7.51 [6.37, 8.87] yr, M = 15.92 [14.15, 18.15] M_Jup, i = 87.4 [72.7, 102.8] deg, Omega = 289.3 [284.0, 295.5] deg, and node-marginalized 3D mutual inclination 89.67 [8.60, 169.12] deg (95% central intervals). Freeing the TRES zero point leaves independent sky acceleration plus quadratic RV drift competitive (Delta BIC = +0.90 with RVS, +6.73 ground-only) and long-period branches viable (A25 Delta ln L = -2.61, B40 -2.17), so unique orbital identification stays E1 while providing a frozen mid-2027 RV discriminant (+235.7 m/s short median and +310.8 [+174.7, +379.7] m/s for 7.0-7.6 yr vs A25 -108.2 m/s and B40 -36.5 m/s, alongside explicit quadratic +61.2 m/s and cubic +240.6 m/s trend templates)."
claim_type: candidate
status: candidate
kind: hot-jupiter-outer-giant-companions
hunt: hot-jupiter-outer-giant-companions
uat:
  - "Hot Jupiters"
  - "Astrometric exoplanet detection"
  - "Exoplanet dynamics"
  - "Space astrometry"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-17"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gaia-dr4-toi1408-d-3d-orbit"
coords:
  ra_deg: 313.511069
  dec_deg: 72.580662
identifiers:
  - "TOI-1408"
  - "TOI-1408 d"
  - "TIC 364186197"
  - "Gaia DR4 2275130045974715904"
  - "BD+72 969"
images:
  figure: "findings/assets/gaia-dr4-toi1408-d-3d-orbit/fig1_toi1408_d_astrometry_and_rv_orbit.webp"
---

## Executive Summaries

**For astronomers:** Combining 700 Gaia DR4 along-scan (AL) CCD observations, 34 Gaia RVS epochs, all 520/520 Korth et al. (2024) radial velocities, and 18/19 FFOREST velocities constrains the known outer companion TOI-1408 d to a conditional short orbit of `P = 7.51 [6.37, 8.87] yr`, `M = 15.92 [14.15, 18.15] M_Jup`, and node-marginalized 3D mutual inclination `89.67 [8.60, 169.12] deg` (95% intervals) under split early/late TRES zero points. Because freeing the December 2019 vs 2021-2024 TRES offset makes independent sky curvature plus quadratic RV drift competitive (`Delta BIC = +0.90` with RVS; `+6.73` ground-only) and leaves 25-40 yr branches viable, we certify the conditional measurement and frozen mid-2027 RV test at `B · E2 · [OBJ]` while keeping unique orbital identification at `E1`.

**Plain-language summary:** TOI-1408 hosts a close-in hot Jupiter and a known outer companion that bends the star's sky track in Gaia DR4 and shifts its spectra from the ground. Combining all 520 published spectra with Gaia while testing instrument calibration shifts shows current data allow either a ~7.5-year massive companion or a wider decades-long orbit, setting up a decisive mid-2027 velocity test where the two families diverge by more than 300 m/s.

## Introduction and Prior Art

TOI-1408 (`Gaia DR4 2275130045974715904`, `d = 140.35 pc`) hosts transiting inner planets `b` (`4.425 d`, `i_b = 82.4 ± 0.2 deg`) and `c` (`2.196 d`, `i_c = 82.6 ± 0.3 deg`). Addressing both Peter Gao's `hot-jupiter-outer-giant-companions` and David Nataf's `gaia-dr4-known-exoplanet-astrometry` hunts without claiming discovery priority, we build directly on Korth et al. (2024, arXiv:2407.17798; tentative `~2530 d`, `14.6 M_Jup` RV fit), Baluev (2026, arXiv:2610.02434; named `companion d`, `48 M_Jup` assuming coplanar `82.21 deg`), ESA Gaia DR4 `nss_acceleration_astro` (`JerkColour`, sig `19.13`), Espinoza-Retamal et al. (2026, arXiv:2612.06423; 17-host DR4+RV framework), and prior SkyDex accelerations (`gaia-dr4-hot-jupiter-outer-giant-companions`, `gaia-dr4-known-planet-hosts-census`).

## Methods and Results

We calibrate ESA's AL convention (`AL = dRA* sin psi + dDec cos psi`) on `HD 209458` (`chi^2 = 688.397` vs `688.387` archive) and fit all `700` AL CCDs (79 transits, `Delta chi^2 = 406.43`, joint Wald radius `20.16`, transit-cluster radius `18.65`; 16 quiet controls peak at `8.76`), `34` RVS epochs, all `520/520` Korth RVs through BJD `2460480.63` (11 labelled series), and `18/19` out-of-transit FFOREST RVs. Reduced ExoFOP TRES FITS headers reveal a ~550 d gap between December 2019 (`2019-12-06/13`) and 2021-2024; we model split vs shared TRES zero points, within-night/within-transit covariance, uncertain jitters, parallax, inner clocks, stellar mass (`1.312 ± 0.009` and `± 0.040 M_sun`), 14,224 multi-start node/eccentricity profiles, full `[0, 360) deg` angular posteriors, and 150 blind zero-truth-start simulations (`29/30` short recovery, `3/30` long, `30/30` trends identified).

With shared TRES, the short orbit beats a quadratic trend (`Delta BIC = -36.38`), but with split TRES (`+19.7 m/s` step) the trend ties (`Delta BIC = +0.90` with RVS; `+6.73` ground-only) and long orbits survive (`A25 Delta ln L = -2.61`, `B40 -2.17`). Marginalizing the unknown inner node `Omega_b` yields 3D `i_mut = 89.67 [8.60, 169.12] deg` (refuting claims of proven coplanarity), and the `2022-09-08` Keck NIRC2 AO curve is blind below `60 mas` (leaving a `53.3 mas`, `0.08 M_sun` stellar alternative unvetoed).

| Model Family (Outer RV change vs `2024.45`, HARPS-N tie) | `2026.99` (m/s) | `2027.50` (m/s) | `2028.00` (m/s) |
|---|---:|---:|---:|
| Split short (`5.5-9.0 yr`) | +79.2 [-76.8, +380.4] | +234.9 [-60.3, +389.8] | +307.8 [-14.3, +392.3] |
| Restricted short (`7.0-7.6 yr`) | +93.5 [+38.8, +146.9] | +310.6 [+174.9, +385.3] | +395.5 [+289.0, +454.9] |
| Long branches `A25` / `B40` | -96.5 / -35.8 | -108.4 / -36.5 | -120.7 / -37.2 |
| Fixed-clock quadratic / cubic trend | +27 / +151 | +61.2 / +240.6 | +104 / +350 |

## Conclusion

Collecting 6-10 phase-distributed out-of-transit RVs across `2027.0-2028.0` on a spectrograph tied to the 2024 baseline will decisively separate the rising short orbit from declining long-period branches, while requiring frozen reference covariance and cubic-trend templates to exclude non-orbital curvature. Complete raw inputs, offline code (`33/33` byte-identical replay), and tables are archived in the linked GitHub `v1.0.0` release.
