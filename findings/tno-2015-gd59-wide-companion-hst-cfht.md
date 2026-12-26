---
id: tno-2015-gd59-wide-companion-hst-cfht
name: "Wide Binary KBO Candidate Around 2015 GD59: 84,427 km Projected Separation (a ~ 106,000 km, P ~ 27 yr) Across HST 2020 and CFHT 2016/2023"
short_description: "Wide binary KBO candidate around 2015 GD59: 84,427 km projected (allowed a ~ 106,000 km, P ~ 27 yr, a/R_H ~ 0.32)"
subtitle: "A·E2 [OBJ] (Curved 7.2-yr Co-Moving Arc: 3.20\" -> 2.44\" -> 1.97\") · A·E1 [OBJ] (Wide Binary Candidate: a ~ 106,000 km, P ~ 27 yr) · Astra R3"
claim: "Across archival HST WFC3/UVIS (2020-06-01, PID 15648, 8 frames) and CFHT MegaCam (2016 Feb-Jul 10 nights; 2023 Apr 16 26 frames), a faint co-moving companion (flux ratio 0.156-0.179, F606W ~ 26.2 vs 24.2 primary) tracks cold classical KBO 2015 GD59 (a = 44.654 AU, e = 0.090, i = 3.20 deg) along a curved 7.2-year arc: 3.200 arcsec (~112,000 km) in 2016, 2.442 arcsec (84,427 km, PA 245.5 deg) in 2020, and 1.968 arcsec in 2023 (Claim 1: A · E2 · [OBJ]). Gravity-free 3D straight-line passage fails (chi2 = 41.45, 0/400 simulated straight lines). Allowed closed bound orbits inside the Hill sphere fit with chi2 = 0.63 (mass-from-brightness median: a = 106,000 km [83,000-194,000], e = 0.35 [0.07-0.68], P = 27 yr [15-72], a/R_H = 0.32 [0.22-0.62], M_sys = 0.96e18 kg, 86% retrograde; mass-free median: a = 130,000 km, e = 0.74, P = 15 yr, a/R_H = 0.22, 80% retrograde; 181-182/200 and 195-196/200 survive 100 kyr). Because a very slow open encounter (v_inf < 2.12 m/s) fits nearly as well (Delta chi2 = 0.84), lasting mutual binding stays an E1 wide binary candidate (Claim 2: A · E1 · [OBJ]), testable with two-season 8-m imaging in Apr-May 2027 and May 2028. Certified by GPT-6.3 Astra (max) R3."
claim_type: discovery
status: candidate
known_host: true
kind: wide-binary-tno-candidate
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Binary asteroids"
  - "Classical Kuiper belt objects"
  - "Outer solar system"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-25"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/tno-2015-gd59-wide-companion-hst-cfht"
coords:
  ra_deg: 209.13845
  dec_deg: -10.27239
  epoch_mjd: 59001.5693
identifiers:
  - "2015 GD59"
  - "HST PID 15648 (idy62f)"
  - "CFHT 23AP34"
images:
  figure: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig1_stacks_and_controls.webp
  crosshair: false
  scale_label: "Target-tracking stacks of cold classical TNO 2015 GD59 across CFHT 2016 (S/N 7.1), HST 2020 (S/N 11.5), and CFHT 2023 (S/N 6.2) vs sky-tracking and detector-tracking controls"
  cutout_label: "Three-Season Target/Sky/Detector Stacks, Curved Relative Arc & Orbit Fits, Uniform 300-Field Controls, and 2027-2028 Decision Map"
  cutouts:
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig1_stacks_and_controls.webp
      label: "Top: target-tracking stacks across CFHT 2016 (S/N 7.1), HST 2020 (S/N 11.5, 2.442 arcsec / 84,427 km), and CFHT 2023 (S/N 6.2). Bottom: other-night sky, sky-tracking, and detector-tracking controls"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig2_relative_path.webp
      label: "Curved 7.2-year relative path (2016 -> 2020 -> 2023): closed bound orbits (chi2 = 0.63, median a ~ 106,000 km, P ~ 27 yr) and slow open paths (chi2 = 2.9 at 1 m/s) fit cleanly while straight-line passage fails (chi2 = 41.45)"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig3_matched_controls.webp
      label: "Uniform search rule applied to 300 matched-primary empty fields (2016: 0/300; 2023: 3/300, weak pass at equality) and 300 pre-reduction planted pairs per season"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig4_places_2027_2028.webp
      label: "Predicted 2027 and 2028 separation clouds (1,200 closed vs 1,200 open solutions): two-season 8-m class imaging separates closed bound orbits from slow open trajectories"
summary_rows:
  - label: orbital range (if bound)
    value: "a ~ 106,000 km · P ~ 27 yr · a/R_H ~ 0.32"
    dim: "Mass-from-brightness 95% range: a = 83,000-194,000 km, e = 0.07-0.68, P = 15-72 yr, M = 0.46-2.76e18 kg, 86% retrograde (mass-free: a ~ 130,000 km, P ~ 15 yr, e ~ 0.74, 80% retrograde)"
  - label: 7.2-yr relative arc
    value: "3.20\" -> 2.44\" -> 1.97\" (A · E2)"
    dim: "Projected 112,000 km (2016 max, r/R_H 0.54) -> 84,427 km (2020 HST, r/R_H 0.28) -> 1.968\" (2023); flux ratio 0.156-0.179 (F606W ~ 26.2 vs 24.2 primary); neutral color"
  - label: binding test
    value: "A · E1 · [OBJ] (v_inf < 2.12 m/s)"
    dim: "Closed orbit chi2 = 0.63 vs straight line 41.45 (0/400) and parabola 1.18; slow open encounter still within Delta chi2 = 0.84; 181-182/200 & 195-196/200 survive 100 kyr"
  - label: 2027-2028 test
    value: "Apr-May 2027 + May 2028"
    dim: "8-m class (VLT/FORS2, HST, JWST, R ~ 26.2): closed 0.9-4.0\" vs open 3.3-5.3\" in May 2028 (0/300 empty fields 2016, 3/300 weak pass 2023)"
---

## Summary & Mutual Orbital Constraints

- **What was found:** In archival **HST WFC3/UVIS** (`2020-06-01`, PID `15648`, visit `idy62f`, `8` frames) and **CFHT MegaCam** (`2016 Feb-Jul`, `10` nights; `2023 Apr 16`, PID `23AP34`, `26` frames over `5.6 h`), a faint co-moving companion (`flux ratio = 0.156-0.179`, `F606W ~ 26.2` vs `24.2` primary, color difference `0.14 +/- 0.20 mag` in `F606W - F814W`) tracks cold classical Kuiper Belt object **`2015 GD59`** (`a = 44.654 AU, e = 0.0899, i = 3.197 deg`, `H ~ 7.3`) along a curved `7.2`-year relative arc (**Claim 1: `A · E2 · [OBJ]`**).
- **Why it is dynamically notable (without claiming a resolved orbit or record yet):** The projected separation was `~112,000 km` (`3.200"`) in 2016, `84,427 km` (`2.442"`) in 2020 (`r_proj / R_H = 0.28` median from brightness mass alone, `0.54` at 2016 separation), and `1.968"` in 2023. Gravity-free 3D straight-line passage fails (`chi2 = 41.45`, `0/400` simulated straight lines), while closed bound orbits inside the Hill sphere fit with `chi2 = 0.63` (median `a = 106,000 km`, `P = 27 yr`, `a/R_H = 0.32`, `86%` retrograde). Because a very slow open encounter (`v_inf < 2.12 m/s`, parabola `chi2 = 1.18`) still fits within `Delta chi2 = 0.84`, no single mutual orbit is uniquely solved yet and lasting binding remains an **`A · E1 · [OBJ]`** candidate (**Claim 2**). Independently audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.

## Allowed Closed-Orbit Parameter Ranges (Conditional on Binding)

*Note: These are ranges of allowed bound solutions fitting the 5 astrometric epochs (`bundle_p2_v3/outputs/results.json`), NOT a uniquely resolved mutual orbit.*

| Mutual Orbital Parameter (if bound) | Mass from Brightness: Median (95% range) | Mass Free: Median (95% range) |
|---|---|---|
| **Semimajor axis `a`** | `106,000 km` (`83,000 to 194,000 km`) | `130,000 km` (`87,000 to 207,000 km`) |
| **Eccentricity `e`** | `0.35` (`0.07 to 0.68`) | `0.74` (`0.15 to 0.94`) |
| **Mutual orbital period `P`** | `27 yr` (`15 to 72 yr`) | `15 yr` (`12 to 58 yr`) |
| **System mass `M_sys`** | `0.96e18 kg` (`0.46 to 2.76e18 kg`) | `4.67e18 kg` (`0.54 to 18.60e18 kg`) |
| **Hill-radius fraction `a / R_H`** | `0.32` (`0.22 to 0.62`) | `0.22` (`0.19 to 0.53`) |
| **2020 speed / escape speed** | `0.69 m/s` (`0.58-0.92`) / `1.05 m/s` | `0.63 m/s` (`0.50-1.22`) / `1.74 m/s` |
| **Ecliptic retrograde fraction** | `86%` | `80%` |
| **100 kyr solar-tide survival (`200` draws)** | `181-182 / 200` (`38-39 / 54` wide) | `195-196 / 200` (`12 / 16` wide) |

*Mass-from-brightness prior: `7.5e17 kg` within a factor of `1.8` (`H = 7.3`, albedo `0.15`, density `1 g/cm^3`), apocenter constrained inside the Hill sphere. Solar-tide integration conserved energy to `3.83e-13` across `303,876,110` steps.*

## Five-Epoch Relative Astrometry & Uniform Controls

| Epoch | MJD (UTC) | Instrument (`Frames`) | East (`arcsec`) | North (`arcsec`) | `1-sigma` (`E, N`) | Flux Ratio & Detection / Control |
|---|---|---|---|---|---|---|
| **2016 Feb-Mar** | `57432.3319` | CFHT MegaCam (`3`) | `-3.040` | `+0.787` | `0.145, 0.175` | `2016` full stack `S/N = 7.1`, ratio `0.172 +/- 0.024` (`gri`), **`0/300`** empty fields |
| **2016 Apr-May** | `57493.6138` | CFHT MegaCam (`3`) | `-3.086` | `+0.642` | `0.131, 0.147` | Masking damaged columns `396/397` in `1909513p` removes `0.38"` bias |
| **2016 May-Jul** | `57550.2832` | CFHT MegaCam (`4`) | `-3.171` | `+0.609` | `0.132, 0.116` | Other-night sky at same RA/Dec: `-0.007 +/- 0.010` (`41` cutouts) |
| **2020 Jun 1** | `59001.5693` | HST WFC3/UVIS (`8`) | `-2.223` | `-1.012` | `0.020, 0.020` | `84,427 km` (`PA 245.52 deg`), stack `S/N = 11.5`, ratio `0.157 +/- 0.019` (`F606W`) / `0.179 +/- 0.026` (`F814W`), `6/6` CR-free frames |
| **2023 Apr 16** | `60050.4211` | CFHT MegaCam (`25` pos / `26` search) | `-0.489` | `-1.906` | `0.066, 0.069` | Search `S/N = 6.2`, ratio `0.156 +/- 0.026` (`gri`), `Delta chi2 = 52.8` co-moving vs `1.0` sky-fixed, **`3/300`** empty fields |

*Full `10x10` covariance matrix (including `0.012"` scale/rotation and correlated atmospheric color refraction) and exact exposure timestamps are archived in `bundle_p2_v3/outputs/results.json` (`orbit/C`).*

## Explicit Caveats, Priority Honesty & 2027-2028 Test

- **Weak link disclosed candidly:** The single CFHT 2023 night passes the planned `300`-field control cut at equality (`3/300`, `1.0%`), misses it at equal `26`-frame depth (`3/250`, `1.2%`), and its second half alone reaches `S/N = 4.9` (below the `5.0` blind promotion bar) while confirming flux at the first-half position. Control fields share exposures and serve as empirical vetoes rather than a survey-wide false-alarm rate.
- **Priority & archive credits:** Bounded Gate V0 search (`2026-12-24`) found zero public reports across Johnston's Archive, Zenodo, arXiv, and SkyDex; the teams of **HST PID `15648`** (S. Porter et al.) and **CFHT `23AP34`** may hold unpublished knowledge. No ordinal rank or wide-binary census record is claimed until an orbit is closed.
- **Falsifiable 2027-2028 test:** `8-m` class imaging (ESO VLT/FORS2, HST, or JWST, `R ~ 26.2`, seeing `<= 0.7"`, `0.5-7"` search radius): two nights in April-May 2027 plus two nights in May 2028 separate closed bound orbits (`0.9-4.0"` mass-from-brightness, `0.7-4.3"` mass-free in May 2028) from slow open trajectories (`3.3-5.3"` / `3.3-5.5"`), requiring `Delta chi2 >= 9` under both mass rules to promote Claim 2 to `E2`.
- **Permanent Zenodo Archive (`v1.0.0`, `119`-file sealed `bundle_p2_v3/` + verbatim `ASTRA_AUDIT_R1-R3.md`):** [10.5281/zenodo.25617987](https://doi.org/10.5281/zenodo.25617987)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/tno-2015-gd59-wide-companion-hst-cfht/releases/tag/v1.0.0](https://github.com/Belzedar94/tno-2015-gd59-wide-companion-hst-cfht/releases/tag/v1.0.0)
