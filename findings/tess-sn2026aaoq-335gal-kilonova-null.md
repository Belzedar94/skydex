---
id: tess-sn2026aaoq-335gal-kilonova-null
name: 'SN 2026aaoq: Early Concave 200-s TESS Optical Rise and Zero-Overlap 335-Galaxy Southern TESS Kilonova Null'
short_description: Early 200-s TESS rise of SN 2026aaoq (43.22 h pre-GOTO, A E2) and zero-overlap 335-galaxy kilonova null (B E2)
subtitle: NASA TESS Sectors 90-111 (kilonovae-in-tess hunt) | SN 2026aaoq A / E2 / [PHYS] + Kilonova Null B / E2 / [NULL]
claim: Resolves an early concave 200-second optical rise in the known Type IIP supernova SN 2026aaoq (GOTO26itj / ATLAS26kvb, z = 0.03145) in TESS Sector 107 starting 43.22 h before GOTO-S discovery (n = 0.4654; 43.22-45.62 h across four shared-pixel reductions; block-bootstrap SD(lead) = 0.396-0.453 h, SD(n) = 0.0147-0.0189; chi2 = 56.56 vs 177.68 and 83.85 for two specified time-valid Morag, Sapir & Waxman 2023 Appendix A shock-cooling fits on 51 2-hr bins; no distinct breakout pulse at Delta chi2 = 3.49) on JPL Horizons ICRF/FRAME source-vector BTJD_TDB, while prior Sectors 105-106 fail the fast-transient detector. In parallel, a zero-overlap blind fast-transient search across 335 active massive Southern GLADE+ galaxies in TESS Sectors 90-111 (297/335 in S99-S111; 0/360 name and 0/360 <120 arcsec overlap with all 54 distinct prior kilonovae-in-tess host centers; 2,989,400 cadences; 21.8529 source-frame gal-yr; 351.94 MWEG stellar-mass proxy) yields 0/335 promoted maxima across all nine sequential detector gates, paired with a pre-detector stratified 24-cube real-SPOC-PRF conditional sensitivity benchmark (576 trials, 130/576 raw = 130/576 timing-matched recoveries; conditional fixed-exposure 95% CL bounds < 5.295 MWEG^-1 yr^-1 for at2017gfo_proxy, < 63.59 for red_proxy, and < 1.599 for blue_proxy). Credits GOTO-S (M. Pursiainen et al.), ATLAS (J. Tonry et al.), Supernova Alliance (L. Rauf et al.), Mo et al. (2023), and prior SkyDex kilonovae-in-tess surveys.
claim_type: characterization
status: candidate
known_host: true
kind: kilonovae-in-tess
hunt: kilonovae-in-tess
uat:
- Type II supernovae
- Kilonovae
- Time domain astronomy
- Transient sources
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/tess-sn2026aaoq-335gal-kilonova-null
  command: python -B -W error::RuntimeWarning reproduce_all.py --check-manifest
coords:
  ra_deg: 20.387071
  dec_deg: -37.244244
identifiers:
- SN 2026aaoq
- GOTO26itj
- ATLAS26kvb
- WISEA J012132.97-371441.7
images:
  figure: findings/assets/tess-sn2026aaoq-335gal-kilonova-null/fig1_sn2026aaoq_first_light_and_baseline.webp
---

## Summary

Building strictly without host-center overlap on the two existing SkyDex `/hunt: kilonovae-in-tess` surveys (`tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound`, 41 hosts; `tess-cvz-extended-kilonova-null`, 25 hosts; **54 distinct prior centers** total), this study delivers two independently verified TESS archival results:

1. **Known TNS Supernova Used as a Targeted Positive Control (`SN 2026aaoq`, `A / E2 / [PHYS]`):**
   - Known Type IIP supernova **SN 2026aaoq** (`GOTO26itj` / `ATLAS26kvb`, `z = 0.03145`, `d_L = 142.67 Mpc`; discovered by M. Pursiainen et al. / GOTO-S `2026TNSTR3572....1P`; follow-up by J. Tonry et al. / ATLAS; classified by L. Rauf et al. / Supernova Alliance `2026TNSCR3825....1R`) passes the fast-transient detector in TESS Sector 107 (`S/N = 15.974`, PASS) and fails in prior Sectors 105 (`S/N = 6.122`, FAIL) and 106 (`S/N = 5.373`, FAIL).
   - Using JPL Horizons `-95` vectors explicitly requested in `ICRF / FRAME` (verified against rotated `ECLIPTIC` vectors to `< 1 ms` across all `28,779` FFI-keyed cadences; GOTO-S UTC converted to source `BTJD_TDB = 4288.119866`), the 200-s SPOC-PRF column-sky light curve resolves an early concave optical rise starting **`43.22 h`** before GOTO-S discovery (`n = 0.4654`, `BTJD_TDB = 4286.319171`, uninterrupted 200-s sampling within `+/-24 h` of onset; `43.22-45.62 h` across 4 shared-pixel reductions; gap-aware block-bootstrap `SD(lead) = 0.396-0.453 h`, `SD(n) = 0.0147-0.0189`).
   - On the exact same `N = 51` valid 2-hr bins (`t >= -1.60 d`, TESS-only likelihood, HEASARC v2.0 photon response), the empirical power law yields `chi2 = 56.56` (`48` nominal dof) versus `177.68` (`v_s* <= 2.0`) and `83.85` (`v_s* <= 3.5`, `E_51 ~ 17.0`) for two time-valid Morag, Sapir & Waxman (2023) Appendix A shock-cooling fits (`26.06` vs `93.25` and `42.54` with a 5% systematic floor). No distinct shock-breakout pulse is detected (`Delta chi2 = 3.49`, `Delta BIC = -21.46` in a simultaneous 7-parameter Gaussian test). Unique confined-CSM identification, shell radii, and tight two-band `T_bb`/`v_ph` bounds are explicitly withheld (5.17% / 10.44% of conditional two-band color draws exceed the analytic Rayleigh-Jeans limit `-0.7177 AB`).
   - Raw-cube precursor injections across Sectors 105-107 quantify PCA detrending attenuation (`1 d = 98.9-99.3%`, `5 d = 62.3-64.4%`, `10 d = 17-47%`, `20 d = 6-31%`, full-sector `0.0%`), replacing uncalibrated continuous-coverage or SN 2020tlf exclusion claims.

2. **Zero-Overlap 335-Galaxy Southern TESS S90-S111 Blind Detector Null & Stratified 24-Cube Benchmark (`B / E2 / [NULL]`):**
   - Queued `360` massive Southern GLADE+ galaxies (`318/360` queued and `297/335` active in Sectors 99-111; `d_L = 19.11-99.78 Mpc`, `M_* >= 2 x 10^10 M_sun`, `Dec <= -18.29 deg`) with machine-verified **`0/360` name overlap and `0/360` `< 120"` coordinate overlap** against all `54` distinct prior `/hunt: kilonovae-in-tess` centers (closest pair `NGC 1533` to `NGC 1546` = `2,391.504"`).
   - Active science-pixel vetting retains **`335/360` active fields** (`2,989,400` cadences, `21.8529` source-frame gal-yr, `351.94` MWEG stellar-mass proxy). All nine sequential detector gates yield **`335 -> 335 -> 160 -> 39 -> 12 -> 9 -> 4 -> 0 -> 0 -> 0`** (**`0/335` promoted maxima**; `recur_max < 0.45` vetoes the final four fields).
   - A conditional 24-cube benchmark sampled on pre-detector observable strata (`8` full `<= 45 Mpc`, `8` full `> 45 Mpc`, `6` partial S111, `2` long S97/98; `17/24` naturally at `S/N >= 5.5`, `0/29` survey fields with `S/N >= 10` sampled) using measured **STScI SPOC PRF v2.0** injections (`576` trials, `130/576` raw = `130/576` timing-matched recoveries, `0/24` untreated passes) yields conditional fixed-exposure one-sided 95% CL bounds (`rho_* = 0.01 MWEG Mpc^-3`):

| Model Proxy | Peak `M_AB` | `T_MWEG` (MWEG-yr) | Nominal `R_95` (`MWEG^-1 yr^-1`) | Four-Stratum `p05` Sensitivity (`MWEG^-1 yr^-1`) | Volumetric `R_95` (`Gpc^-3 yr^-1`) |
|---|---:|---:|---:|---:|---:|
| `at2017gfo_proxy` | `-15.97` | `0.5658` | `< 5.295` | `9.05` | `< 5.29e7` |
| `red_proxy` | `-14.66` | `0.0471` | `< 63.59` | `201.58` | `< 6.36e8` |
| `blue_proxy` | `-16.74` | `1.8737` | `< 1.599` | `2.28` | `< 1.60e7` |

## Reproducibility and Archives

- **GitHub Archive (`v1.0.0`):** https://github.com/Belzedar94/tess-sn2026aaoq-335gal-kilonova-null/releases/tag/v1.0.0
- **Zenodo Permanent DOI:** https://doi.org/10.5281/zenodo.25395611 (`https://zenodo.org/records/25395611`)
- **Offline Verification:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B -W error::RuntimeWarning reproduce_all.py --check-manifest` followed by `python -B -W error::RuntimeWarning code/generate_docs_v7.py` reproduces all 9 outputs (JSON, CSV, 4 figures, 3 Markdown reports) byte-identically (`53/53` manifest checksum pass, zero warnings, zero network access).
