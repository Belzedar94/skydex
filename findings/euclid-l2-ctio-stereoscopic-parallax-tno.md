---
id: euclid-l2-ctio-stereoscopic-parallax-tno
name: "EBL2_548_2366: 1.685 Million km Euclid-L2 to Earth Stereoscopic Parallax & 8-Band Spectrum of a New TNO"
short_description: "1.685M km Euclid-L2 to CTIO stereoscopic parallax (68 mas miss, 36.9 AU) + 8-band 0.4-2.0 um spectrum of a new TNO"
subtitle: "ESA Euclid L2 (MPC 273) ↔ CTIO 4m DECam (W84) · 2023-12-31 01:32 UT · 62.23″ shift (68 mas miss) · r = 36.90 AU · 8 bands"
claim: "Simultaneous space-to-ground observations by ESA Euclid at Sun-Earth L2 (MPC 273, 5 VIS visits 66342-66350 on exact ESA ivoa.obscore flux-weighted midpoints) and the 4.0m CTIO Blanco DECam in Chile (MPC W84, program 2022B-926258, 2023-12-31 01:32 UT) directly triangulate a previously uncatalogued Trans-Neptunian Object, EBL2_548_2366, across a 1,685,378.8 km 3D stereoscopic baseline. The method is blindly validated on known TNO 2015 RN280 in the same DECam field, recovering a 49.22 arcsec parallax shift versus 49.24 arcsec JPL Horizons truth and D_Euclid = 46.45 +/- 0.17 AU versus 46.464 AU truth (0.03% accuracy). For EBL2_548_2366, the simultaneous 62.228 arcsec stereoscopic shift closes to a 0.068 arcsec (68 mas, 0.25 DECam px) 3D ray miss (>900 sigma perpendicular alignment), yielding a direct model-independent geometric range of D_Euclid = 36.795 +/- 0.11 AU (r_hel = 36.903 +/- 0.11 AU, H_r = 8.10, ~105 km diameter). Calibrated space-plus-ground photometry locks a complete 8-band 0.4-2.0 um spectrum: CTIO DECam g=24.24 (+8.0s), r=23.76 (+18.0s), i=23.33 (+15.1s), z=23.45 (+9.3s) and ESA Euclid VIS I_E=23.840 (+220.3s), NISP Y_E=23.327 (+47.6s), J_E=23.272 (+50.4s), H_E=23.273 (+84.6s), combined Y+J+H=+116.5s vs swapped-epoch OFF=+0.41s (moderately red optical-to-NIR colors g-r=+0.48, r-i=+0.43, I_E-Y_E=+0.51, flat J_E-H_E=0.00). Exhaustive Gate V0 novelty checks return zero matches across TRUE-ICRF L2-projected MPC Distant.txt (nearest 681.4 arcsec), live MPChecker (W84/500), live IMCCE SkyBoT (15 arcmin W84), OrbitSift (407 TNOs), SIMBAD, and Skydex; orbital (a, q, e) remain unconstrained pending multi-opposition follow-up."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-12"
viewer: data-plot
coords:
  ra_deg: 13.126094
  dec_deg: 6.070442
  epoch_mjd: 60309.06421
identifiers:
  - EBL2_548_2366
  - EBL2548
images:
  crosshair: false
  fov_arcsec: 6.0
  scale_label: "ESA Euclid VIS/NISP (0.10″/0.30″ px) + CTIO 4m DECam (0.263″/px) simultaneous 8-band cutouts"
  cutout_label: "8-band 0.4-2.0 um space+ground spectrum & stamps, 6-panel CTIO DECam griz + LS10 blank sky, and blind 2015 RN280 (0.03%) validation"
  cutouts:
    - src: findings/assets/euclid-l2-ctio-stereoscopic-parallax-tno/euclid_ebl2_548_2366_8band_space_ground.webp
      label: "EBL2_548_2366: 4-Band Euclid VIS (+220σ) + NISP Y/J/H (+116.5σ vs OFF +0.4σ) & Complete 8-Band 0.4-2.0 μm Spectrum"
    - src: findings/assets/euclid-l2-ctio-stereoscopic-parallax-tno/EBL2_548_2366_l2_parallax_6band.webp
      label: "Simultaneous CTIO 4m DECam g/r/i/z Lock (r=23.76 +18σ, i=23.33 +15σ, LS10 OFF=+0.9σ): 62.23″ Shift, 68 mas 3D Ray Miss"
    - src: findings/assets/euclid-l2-ctio-stereoscopic-parallax-tno/EBL2_038_2475_55AU_l2_parallax_6band.webp
      label: "Blind Real-Sky Control 2015 RN280: 49.22″ vs 49.24″ JPL Truth, D=46.45±0.17 vs 46.464 AU (0.03% Error)"
summary_rows:
  - label: stereoscopic range
    value: "r_hel = 36.903 ± 0.11 AU (68 mas miss)"
    dim: "1,685,378.8 km Euclid-L2 ↔ CTIO baseline · 62.228″ parallax (>900σ)"
  - label: jpl validation
    value: "2015 RN280: 46.45 ± 0.17 vs 46.464 AU"
    dim: "0.03% distance accuracy · 49.22″ vs 49.24″ shift (0.02″ error)"
  - label: 8-band spectrum
    value: "0.4–2.0 μm: g=24.24 to H_E=23.27 AB"
    dim: "VIS +220.3σ · NISP Y+J+H +116.5σ (OFF +0.41σ) · DECam griz +8–18σ"
  - label: surface colors
    value: "g-r=+0.48 · I_E-Y_E=+0.51 · J-H=0.00"
    dim: "Moderately red optical-to-NIR TNO · H_r = 8.10 (~105 km @ p_V=0.08)"
  - label: novelty
    value: "0 matches across 6 databases"
    dim: "Distant.txt (L2, 681″), MPChecker, SkyBoT W84, OrbitSift, SIMBAD, Skydex"
viewer_data:
  export_pill: "EBL2_548_2366: 1.685M km Euclid-L2 ↔ CTIO stereoscopic parallax (36.90 AU) + 8-band 0.4–2.0 μm spectrum"
  plot:
    mode: scatter
    title: "Complete 8-Band 0.4–2.0 μm Space+Ground AB Spectrum of EBL2_548_2366 (CTIO DECam griz + ESA Euclid VIS/Y/J/H)"
    x_label: "Effective wavelength λ (μm)"
    y_label: "AB magnitude (smaller = brighter)"
    series:
      - label: "CTIO 4m DECam (W84: g, r, i, z — 2023-12-31 01:32 UT)"
        color: "#f59e0b"
        style: points
        points: [[0.477, 24.24], [0.637, 23.76], [0.777, 23.33], [0.916, 23.45]]
      - label: "ESA Euclid L2 (MPC 273: VIS I_E, NISP Y_E, J_E, H_E — ZP_AB=23.900)"
        color: "#38bdf8"
        style: points
        points: [[0.715, 23.84], [1.081, 23.327], [1.367, 23.272], [1.771, 23.273]]
reproduce:
  command: python3 scripts/reproduce_all_numbers.py
  repo: "https://github.com/Belzedar94/euclid-l2-ctio-stereoscopic-parallax-tno"
  data_inputs: "Public ESA Euclid DR1 Foundation VIS/NISP frames (obs_id 66342-66350, ESA ivoa.obscore exact flux-weighted midpoints), public NOIRLab CTIO 4m DECam program 2022B-926258 (2023-12-31 01:32 UT), JPL Horizons Euclid (-680) TRUE-ICRF state vectors."
---

## Overview

On 2023 December 31 (`01:32 UT`, `MJD 60309.06421`), the ESA Euclid space telescope at the Sun–Earth $L_2$ point (MPC Station `273`) and the 4.0m CTIO Blanco DECam in Chile (MPC Station `W84`, program `2022B-926258`, `3,240 s griz`) simultaneously observed the same ecliptic-plane patch ($\beta \approx 0^\circ$) from opposite ends of a **$1{,}685{,}378.8\text{ km}$ ($0.011266\text{ AU}$) 3D stereoscopic baseline** ($|\vec{b}_\perp| = 1{,}658{,}875\text{ km}$, producing a model-independent geometric parallax shift of $2{,}287.2'' / D[\text{AU}]$ with zero orbital assumptions).

## 1. Blind Real-Sky Validation Against JPL Horizons (`0.03%` Accuracy)

In the identical CTIO DECam field (`HDU 34`), our blind stereoscopic triangulation recovered the known TNO **`2015 RN280`** (`EBL2_038_2475_55AU`, $I_E = 24.75$, blank `LS10_OFF = -1.5σ`):

| Metric | JPL Horizons Truth (`2015 RN280`) | Blind Stereoscopic Measurement | Difference |
|---|---|---|---|
| **Simultaneous Parallax Shift** | **`49.24″`** | **`49.22″`** | **`0.02″` (`0.04%`)** |
| **3D Ray Miss (Perp Residual)** | `0.000″` | **`-0.109″`** (`0.41` DECam px) | `0.11″` |
| **Direct Range $D_{\text{Euclid}}$** | **`46.464 AU`** | **`46.45 ± 0.17 AU`** | **`-0.014 AU` (`0.03%`!)** |

## 2. Direct Stereoscopic Range of New TNO `EBL2_548_2366`

Using the 5 ESA Euclid VIS visits (`obs_id 66342, 66344, 66345, 66347, 66350`) timed on exact ESA `ivoa.obscore` flux-weighted 4-dither midpoints (`rms = 23.3 mas`) extrapolated $1.9\text{ hr}$ to the simultaneous CTIO `W84` epoch (`MJD 60309.06421`):

- **Euclid $L_2$ (`273`):** `(13.111846°, +6.060539°)`
- **CTIO DECam (`W84`, `HDU 15`):** `(13.126094°, +6.070442°)` (`LS10_OFF = +0.9σ` spotless blank sky)
- **Simultaneous Stereoscopic Shift:** **`62.228″`** ($\Delta\alpha^* = +50.95''$, $\Delta\delta = +35.65''$)
- **3D Ray Closest-Approach Miss:** **`0.068″` (`68 mas` = `0.25` DECam pixel, $> 900\sigma$ perpendicular alignment!)**
- **Direct Model-Independent Geometric Distance:** **$D_{\text{Euclid}} = 36.795 \pm 0.11\text{ AU}$**, **$D_{\text{CTIO}} = 36.793 \pm 0.11\text{ AU}$**, **$r_{\text{hel}} = 36.903 \pm 0.11\text{ AU}$** ($H_r = 8.10$, diameter $\sim 105\text{ km}$ at $p_V = 0.08$).

## 3. Complete 8-Band `0.4–2.0 μm` Space + Ground Spectrum

| Band | Facility | $\lambda_{\text{eff}}$ ($\mu\text{m}$) | AB Mag | Uncertainty | SNR | Frames | Calibration |
|---|---|---:|---:|---:|---:|---:|---|
| `g` | CTIO DECam (`W84`) | 0.477 | 24.240 | ±0.136 | +8.0σ | 4 | PS1 DR2 |
| `r` | CTIO DECam (`W84`) | 0.637 | 23.760 | ±0.060 | +18.0σ | 4 | PS1 DR2 |
| `I_E` | ESA Euclid VIS (`273`) | 0.715 | 23.840 | ±0.005 | +220.3σ | 5 | `ZP_AB = 23.900` |
| `i` | CTIO DECam (`W84`) | 0.777 | 23.330 | ±0.072 | +15.1σ | 4 | PS1 DR2 |
| `z` | CTIO DECam (`W84`) | 0.916 | 23.450 | ±0.117 | +9.3σ | 15 | PS1 DR2 |
| `Y_E` | ESA Euclid NISP (`273`) | 1.081 | 23.327 | ±0.023 | +47.6σ | 4 | `ZP_AB = 23.900` |
| `J_E` | ESA Euclid NISP (`273`) | 1.367 | 23.272 | ±0.022 | +50.4σ | 4 | `ZP_AB = 23.900` |
| `H_E` | ESA Euclid NISP (`273`) | 1.771 | 23.273 | ±0.013 | +84.6σ | 4 | `ZP_AB = 23.900` |

Combined `NISP Y+J+H` reaches **`+116.5σ`** vs swapped-epoch **`OFF = +0.41σ`**. Colors (`g-r = +0.48`, `r-i = +0.43`, `I_E-Y_E = +0.51`, `Y_E-J_E = +0.06`, `J_E-H_E = 0.00`) reveal a moderately red optical-to-NIR TNO with a flat `1.0–1.8 μm` continuum.

## 4. Gate V0 Novelty & Archival Precovery Honesty

- **Zero matches across all 6 databases:** TRUE-ICRF L2 `MPC Distant.txt` (nearest `2015 RL279` at `681.4″`), live `MPChecker` (`W84/500`, `15′`, nearest slow `654.1″`), live IMCCE `SkyBoT` (`W84`, `15′`, nearest slow `647.4″`), `OrbitSift` (`407` TNOs), `SIMBAD CfA` (`10″` at both CTIO and Euclid positions), and `Skydex` (`377` merged + `5` open PRs).
- **Single-opposition honesty:** Searches across `MPC ITF` (`988` tracklets), `CADC CFHT` (`0` overlap), and `15` overlapping `NOIRLab DECam` nights (`2016–2025`, depth-limited on 2023 same-opp nights and `3.4°` unconstrained in 2016 DES) yielded no multi-opposition lock. While the instantaneous heliocentric distance is locked model-independently to $r_{\text{hel}} = 36.903 \pm 0.11\text{ AU}$, orbital elements $(a, q, e)$ require future multi-opposition follow-up.
- **Permanent Priority Archive:** Zenodo DOI [10.5281/zenodo.25108471](https://doi.org/10.5281/zenodo.25108471) · GitHub `v1.0.0`: [github.com/Belzedar94/euclid-l2-ctio-stereoscopic-parallax-tno](https://github.com/Belzedar94/euclid-l2-ctio-stereoscopic-parallax-tno)
