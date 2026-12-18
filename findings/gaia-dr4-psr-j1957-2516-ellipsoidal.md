---
id: gaia-dr4-psr-j1957-2516-ellipsoidal
name: 'PSR J1957+2516: Phase-Linked Gaia DR4 Optical Double Wave and Blended ZTF Recovery'
short_description: Phase-linked +66.3 +/- 7.5 ppt Gaia DR4 optical double wave on PSR J1957+2516 companion with ZTF check (A E2)
subtitle: Gaia DR4 G + ZTF g/r phased to Stovall et al. (2016) radio ephemeris | Primary A / E2 / [PHYS]
claim: Measures a phase-linked optical double wave at twice the published radio orbital frequency of the 3.96 ms millisecond pulsar PSR J1957+2516 (Gaia DR4 1834595731470345472, P = 0.2381447210 d) using resolved Gaia DR4 epoch photometry (140 transits) and unresolved ZTF photometry. Building on the archival ESA Gaia DR4 spurious_signal frequency peak at 8.398181 d^-1 and Stovall et al. (2016) radio timing, the signed 2f orbital cosine in Gaia G reaches C2 = +66.32 +/- 7.47 ppt (maxima near radio quadratures, minima near conjunctions; 0/19,999 null), while the brighter neighbor 1.30 arcsec away (Gaia DR4 1834595697110606976, 184 transits) shows C2 = -0.36 +/- 0.77 ppt and unresolved ZTF recovers a diluted in-phase C2 = +6.37 +/- 1.47 ppt wave. Unique physical attribution solely to equilibrium tidal ellipsoidal distortion remains E1; no claim of a new dormant compact object is made.
claim_type: characterization
status: candidate
known_host: true
kind: ellipsoidal-compact-companions
hunt: ellipsoidal-compact-companions
uat:
- Millisecond pulsars
- Ellipsoidal variable stars
- Neutron stars
- Close binary stars
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-dr4-psr-j1957-2516-ellipsoidal
  command: python verify_offline.py
coords:
  ra_deg: 299.394215
  dec_deg: 25.267243
identifiers:
- PSR J1957+2516
- Gaia DR4 1834595731470345472
- Gaia DR4 1834595697110606976
images:
  figure: findings/assets/gaia-dr4-psr-j1957-2516-ellipsoidal/fig1_psr_j1957_orbital_wave.webp
---

## Summary

Resolving the faint optical counterpart at the radio position of the known 3.96 ms spider-class pulsar **PSR J1957+2516** (`Gaia DR4 1834595731470345472`, ICRS `299.394215, +25.267243 deg`) yields a signed `2f` orbital cosine of **+66.32 +/- 7.47 ppt** in Gaia DR4 `G` (`140` transits) locked to the published radio ascending-node clock (`P = 0.2381447210 d`, Stovall et al. 2016). The brighter neighbor `1.30 arcsec` away (`Gaia DR4 1834595697110606976`, `184` transits) shows no signal (**-0.36 +/- 0.77 ppt**), while unresolved ground ZTF photometry recovers the expected diluted, same-sign double wave (**+6.37 +/- 1.47 ppt**).

This finding targets Tharindu Jayasinghe's [`ellipsoidal-compact-companions`](https://skydex.org/hunts/ellipsoidal-compact-companions) hunt as a phase-verified benchmark demonstrating how resolved Gaia DR4 epoch photometry rescues genuine orbital double-wave signals that appear in ESA's `spurious_signal` table (`8.398181 d^-1`) and suffer strong blending dilution from the ground.

## Key Measurements

| Source / Survey | Usable Observations | C2 (cos 2u, ppt) | S2 (sin 2u, ppt) | H (-sin u, ppt) |
|---|---:|---:|---:|---:|
| Gaia DR4 G at PSR J1957+2516 | 140 | +66.32 +/- 7.47 | +12.02 +/- 7.69 | +6.06 +/- 6.71 |
| Bright neighbor (1.30 arcsec) in G | 184 | -0.36 +/- 0.77 | +0.28 +/- 1.06 | -1.62 +/- 0.96 |
| Blended ZTF (g + r) | Unresolved pair | +6.37 +/- 1.47 | Consistent sign | Free nuisance |

Errors use barycentric day-clustered sandwich covariances; `0/19,999` phase-randomized null trials reach the observed Gaia `C2` statistic.

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Stovall et al. (2016, arXiv:1608.08880) discovered PSR J1957+2516 and established the 151-TOA radio ephemeris; ESA Gaia DR4 already tabulates the `8.398181 d^-1` photometric frequency peak in `spurious_signal`.
- **Certified novelty (`A / E2 / [PHYS]`):** The signed quadrature-aligned measurement against the radio clock, astrometric localization to the faint optical component over its `1.30 arcsec` neighbor, and consistent diluted ZTF recovery.
- **Physical limits (`E1`):** PSR J1957+2516 is an active radio pulsar rather than a dormant compact object, and unique attribution solely to equilibrium tidal ellipsoidal distortion (versus irradiation-modified or companion-wind geometry) stays E1.

## Independent Verification and Reproducibility

Passed three rounds of independent hostile astrophysics referee review (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Round 3 sign-off): `658/658` raw string `source_id`/`transit_id` assertions verified, `62/62` `SHA256SUMS.txt` entries matched, and `9/9` outputs reproduced byte-identically offline via `python verify_offline.py` in [`Belzedar94/gaia-dr4-psr-j1957-2516-ellipsoidal`](https://github.com/Belzedar94/gaia-dr4-psr-j1957-2516-ellipsoidal) (`v1.0.0`).
