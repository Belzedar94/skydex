---
id: jwst-k2-18b-nine-visit-ttv-3d-dynamics
name: 'K2-18 b: Nine-Visit JWST Transit Timing Variability, 3D Dynamical Analysis, and Frozen 2027-2028 Forecast'
short_description: Nine-visit JWST transit timing variability of K2-18 b (+134 s step), 3D 9.21 d dynamics, and frozen 2027 forecast
subtitle: JWST Cycles 1-3 (E0-E32 incl. 2372/006) + 164 RVs + 5 T14 | Claims A / A / S-E1 / B-NULL
claim: Synthesizes all nine full public JWST transit visits of K2-18 b (E0 through E32, 2023-2025, including 2372/006 public 2026-12-10) with 164 HARPS/CARMENES radial velocities and five G395H transit durations. Establishes rapid transit timing variability across all nine JWST visits (chi2 = 374.57 / 7; G395H alone 167.75 / 3; seven common-band 2.89-3.06 um visits 125.77 / 5; one-orbit step E21 to E22 = +133.99 +/- 8.03 s, confirmed by simultaneous four-stream correlated shared-geometry modeling at +135.33 +/- 6.54 s; A / E2 / [PHYS]). Across a 142-row 3D N-body search ledger spanning 17 dynamical families, a 9.21 d non-transiting companion strongly outperforms Cloutier 8.997/8.962 d aliases and H6 jitter nulls (H5b circular-b Row 133 achieves BIC = 1028.37 with opposing E21/E22 flux-shape penalty Delta chi2 = +67.94, reported side-by-side with shape-compatible eccentric modes H1_alt = 1034.20 and H1_opt = 1039.36; universal circular-b rejection explicitly withdrawn; A / E2 / [PHYS]). Freezes a complete 3x3 (E44, E48, E55) prospective scoring protocol ahead of E44 on 2027-01-09 (separating the 3D 9.21 d modes from the secondary ~0.30 alias by +196 to +200 s, with fitted-jitter H6 SDs 55.32 and 59.10 s and candid historical 7-visit HST tension chi2 = 118.0-167.2; causal K2-18 c attribution S / E1 / [PHYS]), alongside a single-visit GP-covariance residual dip null across 3,105 templates (max SNR = 2.92; B / E2 / [NULL]). Credits Cloutier et al. (2017, 2019), Radica et al. (2022), Wu et al. (ExoEcho III, 2026), and Exo-Spectra v2.0.
claim_type: characterization
status: candidate
known_host: true
kind: exoplanet
uat:
- Exoplanets
- Transit timing variation method
- Exoplanet dynamics
- James Webb Space Telescope
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/jwst-k2-18b-nine-visit-ttv-3d-dynamics
  command: python -B -W error::RuntimeWarning verify_offline.py --check-manifest
coords:
  ra_deg: 172.56013
  dec_deg: 7.587813
identifiers:
- K2-18 b
- K2-18 c
- EPIC 201912552
- TIC 388804061
- Gaia DR3 3910747531814692736
images:
  figure: findings/assets/jwst-k2-18b-nine-visit-ttv-3d-dynamics/fig1_k218b_jwst_timing_and_3d_dynamics.webp
---

## Summary

Synthesizing all nine full public **JWST** transits of the temperate sub-Neptune **K2-18 b** (`E0` through `E32`, `2023-2025`, incorporating `jw02372-o006` released `2026-12-10`) with **164 HARPS/CARMENES radial velocities** (`Cloutier et al. 2017, 2019`; `Radica et al. 2022`), five `G395H` transit durations, and seven archival **HST** epochs, this pre-access archive freezes four separately graded falsifiable results ahead of **`E44` on 2027-01-09**:

1. **Rapid Nine-Visit JWST Timing Variability (`A / E2 / [PHYS]`):**
   - Weighted linear ephemeris residuals across all nine JWST GP transit centers yield `chi2 = 374.57 / 7` (`G395H` alone `167.75 / 3`; four mode intercepts + one slope `266.28 / 4`; seven common-band `2.89-3.06 um` centers `125.77 / 5`).
   - Consecutive orbits `E21 -> E22` exhibit a `+133.99 +/- 8.03 s` step (`+143.71 +/- 14.53 s` in common band), independently confirmed by simultaneous four-stream correlated-detector shared-geometry modeling (`+135.33 +/- 6.54 s` at `lambda = 0.5`; `b = 0.6168 +/- 0.0067`).
2. **Restricted 3D `9.21 d` Dynamical Existence (`A / E2 / [PHYS]`):**
   - Across a sealed 142-row 3D N-body search ledger spanning 17 three-body and four-body families (`N = 178`: `9` JWST centers, `164` RVs, `5` `G395H` durations), `9.21 d` non-transiting companion solutions strongly beat Cloutier `8.997 / 8.962 d` aliases and `H6` timing-jitter nulls.
   - Mode `H5b` (`e_b = 0`, Row 133, `P_c = 9.20727 d`) achieves the lowest common-data `BIC = 1028.37` but incurs a strong opposing `E21/E22` photometric flux-shape penalty (`b = 0.6685`, `Delta chi2 = +67.94`), reported side-by-side with shape-compatible eccentric modes `H1_alt` (`BIC = 1034.20`, flux `+7.95`), `H1_opt` (`BIC = 1039.36`, flux `+3.66`), and free-node `H1b` (`BIC = 1056.76`, flux `+5.17`). Universal rejection of circular-`b` solutions is explicitly withdrawn. All four modes survive 10,000-orbit (`~902 yr`) `VODE` and `IAS15` integrations.
3. **Causal Attribution to `K2-18 c` and Frozen 2027-2028 Prospective Test (`S / E1 / [PHYS]`):**
   - Uncoupled-phase controls `C2` and `C4` trail by `+10.37` and `+12.77` relative to `H5b` (`+4.54` and `+6.93` relative to `H1_alt`). Historical 7-visit HST timing tension (`chi2 = 118.0-167.2`) remains open and is documented candidly.
   - Pre-access protocol `p2_bundle_v6_frozen_2026-12-18` freezes complete `3x3` `(E44, E48, E55)` covariances across all 11 comparators and 3 mixture components (with rank-2 PSD linear ephemeris verified explicitly, fitted-jitter `H6` SDs `55.32 / 59.10 s` verified to `1.82e-12 s^2`, and consistent `sigma_cal^2` marginals unit-tested across all 54 scores):

| Epoch | Approx. Geocentric UTC | JWST Elongation | Role | Three-Mode Mean `BJD_TDB` | `H1` minus Secondary Peak | `H1` minus Fixed Radica | `H5b` minus `H1` |
|---|---|---|---|---:|---:|---:|---:|
| **`E44`** | `2027-01-09 07:48:10` | `117.94 deg` | Primary | `2461414.8285987` | `+199.95 s` | `+17.36 s` | `-4.11 s` |
| **`E48`** | `2027-05-21 02:04:35` | `110.47 deg` | Primary | `2461546.5893846` | `+195.81 s` | `+25.38 s` | `-4.98 s` |
| **`E55`** | `2028-01-06 15:59:09` | `114.97 deg` | Backup | `2461777.1695817` | `+185.61 s` | `+40.33 s` | `-10.22 s` |

4. **Single-Visit Residual Exomoon Dip Null (`B / E2 / [NULL]`):**
   - Scanning `3,105` GP-covariance templates across 16 streams yields max `SNR = 2.92 < 5.0` (`E21 NRS2`, invariant with or without the 300 s covariance floor). Stacked `0.33 R_earth` exclusion claims are explicitly withheld (`0/120` single-visit recovery at `0.33 R_earth`; `116/120` at `0.65 R_earth`).

## Reproducibility and Archives

- **GitHub Archive (`v1.0.0`):** https://github.com/Belzedar94/jwst-k2-18b-nine-visit-ttv-3d-dynamics/releases/tag/v1.0.0
- **Zenodo Permanent DOI:** https://doi.org/10.5281/zenodo.25400746 (`https://zenodo.org/records/25400746`)
- **Offline Verification:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B -W error::RuntimeWarning verify_offline.py --check-manifest` reproduces all 19 generated products (`94/94` archive files byte-identically, zero warnings, zero network access).
