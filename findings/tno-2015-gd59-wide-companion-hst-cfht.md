---
id: tno-2015-gd59-wide-companion-hst-cfht
name: "Co-Moving Wide Companion to Cold Classical TNO 2015 GD59 Across HST 2020 and CFHT 2016/2023"
short_description: "Co-moving wide companion (84,427 km) to cold classical TNO 2015 GD59 across HST 2020 and CFHT 2016/2023"
subtitle: "A·E2 [OBJ] (Co-Moving Curved Arc: 84,427 km in HST + CFHT 2016/2023) · A·E1 [OBJ] (Lasting Binding Candidate) · Astra R3"
claim: "Across archival HST WFC3/UVIS (2020-06-01, PID 15648, 8 frames) and CFHT MegaCam (2016 Feb-Jul 10 nights; 2023 Apr 16 26 frames), a faint co-moving secondary source (flux ratio 0.156-0.179, projected separation 2.442 arcsec / 84,427 km in 2020; 3.200 arcsec in 2016; 1.968 arcsec in 2023) tracks cold classical TNO 2015 GD59 along a curved relative path over 7.2 years (Claim 1: A · E2 · [OBJ]). Gravity-free 3D straight-line passage is excluded (chi2 = 41.45, 0/400 simulated straight lines), while closed bound orbits inside the Hill sphere fit with chi2 = 0.63 (median a = 106,354 km, 181-182/200 mass-from-brightness and 195-196/200 mass-free orbits surviving 100,000 yr with energy conserved to 3.83e-13 across 303,876,110 drifts). Because a very slow gravitational encounter (asymptotic speed at infinity v_inf < 2.12 m/s) fits nearly as well (Delta BIC < 1), long-lived mutual binding stays an E1 candidate (Claim 2: A · E1 · [OBJ]), cleanly testable with resolved two-season 8-m class imaging in April-May 2027 and May 2028. Certified across 3 rounds by GPT-6.3 Astra (max) R3 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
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
      label: "Top: target-tracking stacks across CFHT 2016 (S/N 7.1), HST 2020 (S/N 11.5, 2.442 arcsec), and CFHT 2023 (S/N 6.2). Bottom: other-night sky, sky-tracking, and detector-tracking controls"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig2_relative_path.webp
      label: "Curved 7.2-year relative path (2016 -> 2020 -> 2023): closed bound orbits (chi2 = 0.63) and slow open paths (chi2 = 2.9 at 1 m/s) fit cleanly while straight-line passage fails (chi2 = 41.45)"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig3_matched_controls.webp
      label: "Uniform search rule applied to 300 matched-primary empty fields (2016: 0/300; 2023: 3/300, weak pass at equality) and 300 pre-reduction planted pairs per season"
    - src: findings/assets/tno-2015-gd59-wide-companion-hst-cfht/fig4_places_2027_2028.webp
      label: "Predicted 2027 and 2028 separation clouds (1,200 closed vs 1,200 open solutions): two-season 8-m class imaging separates closed bound orbits from slow open trajectories"
summary_rows:
  - label: claim 1 (co-moving arc)
    value: "A · E2 · [OBJ] (HST + CFHT)"
    dim: "2016 S/N 7.1 (3.20 arcsec), 2020 HST S/N 11.5 (2.44 arcsec / 84,427 km), 2023 S/N 6.2 (1.97 arcsec); flux ratio 0.156-0.179"
  - label: claim 2 (lasting binding)
    value: "A · E1 · [OBJ] (v_inf < 2.12 m/s)"
    dim: "Closed orbit chi2 = 0.63 (a = 106,354 km, 181-182/200 & 195-196/200 100 kyr survival) vs straight line 41.45; slow open path still allowed"
  - label: uniform controls
    value: "0/300 (2016) · 3/300 (2023)"
    dim: "Same search rule on 300 matched empty fields & 300 planted pairs/season; 2023 equal-depth 3/250 & half-night S/N 4.9 disclosed honestly"
  - label: follow-up test
    value: "Apr-May 2027 + May 2028"
    dim: "8-m class (VLT/FORS2, HST, or JWST, R ~ 26.2): two nights in 2027 + second season in 2028 separate closed vs slow open orbits"
---

## Executive Summary

- **For astronomers:** Across archival **HST WFC3/UVIS** (`2020-06-01`, PID `15648`, visit `idy62f`, `8` frames) and **CFHT MegaCam** (`2016 Feb-Jul`, `10` nights; `2023 Apr 16`, PID `23AP34`, `26` frames over `5.6 h`), we recover a faint co-moving secondary source (`flux ratio = 0.156-0.179`, `F606W ~ 26.2`) moving with cold classical trans-Neptunian object **`2015 GD59`** (`a = 44.654 AU, e = 0.090, i = 3.20 deg`) along a curved relative path over `7.2` years: `3.200"` (`E = -3.13"`, `N = +0.66"`, search `S/N = 7.1`) in 2016, `2.442"` (`PA = 245.52 deg`, `84,427 km` projected, stack `S/N = 11.5`) in 2020, and `1.968"` (`E = -0.49"`, `N = -1.91"`, search `S/N = 6.2`) in 2023 (**Claim 1: `A · E2 · [OBJ]`**). Masking two damaged detector columns (`396/397`) in CFHT frame `1909513p` removes a `0.38"` astrometric bias. A gravity-free 3D straight-line passage fails (`chi2 = 41.45`, `0/400` simulated straight lines), whereas closed bound orbits inside the Hill sphere fit with `chi2 = 0.63` (median `a = 106,354 km`, `181-182/200` mass-from-brightness and `195-196/200` mass-free orbits surviving `100,000 yr` under solar perturbations with energy conserved to `3.83e-13` across `303,876,110` drifts). Because a very slow open gravitational encounter (`v_inf < 2.12 m/s`, `2.13 m/s` mass-free) fits nearly as well (`Delta BIC < 1`), lasting mutual binding stays an **`A · E1 · [OBJ]`** candidate (**Claim 2**). Independently audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Searching archival Hubble and Canada-France-Hawaii Telescope images of the distant Kuiper Belt object `2015 GD59` (`~45` times farther from the Sun than Earth), we found a faint companion moving alongside it across three separate years (`2016`, `2020`, and `2023`) at a projected separation of roughly `84,400 km` (over one-fifth of the Earth-Moon distance). Its curving track rules out a chance straight-line flyby, and most bound orbits fitting the data survive for at least `100,000` years, though a remarkably slow open encounter (`< 2.1 m/s`) cannot yet be ruled out. Two seasons of deep `8-m` telescope imaging in `2027` and `2028` will decisively distinguish a permanent wide binary from a slow passing encounter.

## Three-Season Measurements & Uniform Controls (`GPT-6.3 Astra max` R3 Certified)

| Epoch | Instrument & Data | Separation & Offset (`E, N`) | Flux Ratio | Detection & Control Check |
|---|---|---|---|---|
| **2016 Feb 4 - Jul 7** | CFHT MegaCam (`10` frames, `10` nights) | `3.200"` (`-3.13"`, `+0.66"`) | `0.172 +/- 0.024` (`gri`) | Search `S/N = 7.1` (next `3.5`); other-night sky `-0.007 +/- 0.010`; **`0/300`** empty fields (`0/294` eligible) |
| **2020 Jun 1** | HST WFC3/UVIS (`idy62f`, `8` frames) | `2.442"` (`-2.22"`, `-1.01"`, `84,427 km`) | `0.157 +/- 0.019` (`F606W`) | Stack `S/N = 11.5` (vs `2.2` sky, `5.4` detector); seen in `6/6` CR-free frames (`S/N 2.7-6.2`) |
| **2023 Apr 16** | CFHT MegaCam (`26` frames, `5.6 h`) | `1.968"` (`-0.49"`, `-1.91"`) | `0.156 +/- 0.026` (`gri`) | Search `S/N = 6.2` (next `2.4`); `Delta chi2 = 52.8` co-moving vs `1.0` sky-fixed; **`3/300`** empty fields (`2/274` eligible) |

## Explicit Caveats, Priority Honesty & Follow-Up Protocol

- **Weak link disclosed candidly:** The single CFHT 2023 night passes the planned `300`-field control cut at equality (`3/300`, `1.0%`), misses it at equal `26`-frame depth (`3/250`, `1.2%`), and its second half alone reaches `S/N = 4.9` (below the `5.0` blind promotion bar) while confirming flux at the first-half position. Control fields share exposures and provide empirical vetoes rather than a survey-wide false-alarm rate.
- **Priority & archive credits:** Bounded Gate V0 search (`2026-12-24`) found zero public reports across Johnston's Archive, Zenodo, arXiv, and SkyDex; the teams of **HST PID `15648`** (S. Porter et al.) and **CFHT `23AP34`** may hold unpublished knowledge. No ordinal rank or wide-binary census change is claimed.
- **Falsifiable 2027-2028 test:** `8-m` class imaging (ESO VLT/FORS2, HST, or JWST, `R ~ 26.2`, seeing `<= 0.7"`): two nights in April-May 2027 (confirming co-motion) plus a second season in May 2028 separate closed bound orbits (`0.9-4.0"` mass-from-brightness; `0.7-4.3"` mass-free) from slow open paths (`3.3-5.3"` / `3.3-5.5"`).
- **Permanent Zenodo Archive (`v1.0.0`, `119`-file sealed `bundle_p2_v3/` + verbatim `ASTRA_AUDIT_R1-R3.md`):** [10.5281/zenodo.25617987](https://doi.org/10.5281/zenodo.25617987)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/tno-2015-gd59-wide-companion-hst-cfht/releases/tag/v1.0.0](https://github.com/Belzedar94/tno-2015-gd59-wide-companion-hst-cfht/releases/tag/v1.0.0)
