---
id: "wisea-j091750-vela-fuor-ice-protostar"
name: "WISEA J091750.25-482635.0"
short_description: "Dust-shrouded Vela protostar with water and CO2 ice that brightened 5.0x into an 8-year plateau"
subtitle: "Eight-year sustained mid-IR eruption plateau (2017–2026) and 6.15\"/px SPHEREx DR1 H2O + CO2 solid-ice absorption in the Vela Molecular Ridge"
claim: "Candidate uncatalogued FU Orionis (FUor) step-outburst protostar in the Vela Molecular Ridge showing a sustained +1.648 mag W1 / +1.305 mag W2 eruption plateau (peak ΔW1=1.757, ΔW2=1.382 mag, r=0.9979) and native 6.15\"/px SPHEREx DR1 Level-2 3.05 um H2O (tau=1.44, 8.7sigma) and 4.27 um CO2 (core tau=1.578, 13.6sigma) solid-ice absorption"
claim_type: "new discovery"
kind: "fuor-ice-protostar-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j091750-vela-fuor-ice-protostar/spherex_l2_4p26_co2.webp"
      label: "2025 SPHEREx DR1 L2 4.26 um CO2 ice core (0.589 mJy, absorbed) · 75\"×75\" N up E left"
    - src: "findings/assets/wisea-j091750-vela-fuor-ice-protostar/spherex_l2_4p96_cont.webp"
      label: "2025 SPHEREx DR1 L2 4.97 um continuum (5.374 mJy, 9.12× brighter) · 75\"×75\" N up E left"
    - src: "findings/assets/wisea-j091750-vela-fuor-ice-protostar/unwise_w2_2016_neo3.webp"
      label: "2010–2016 unWISE neo3 W2 (pre-outburst quiescence) · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j091750-vela-fuor-ice-protostar/unwise_w2_2024_neo11.webp"
      label: "2010–2024 unWISE neo11 W2 (post-outburst, 1.893× cumulative) · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j091750-vela-fuor-ice-protostar/decaps2_optical.webp"
      label: "DECaPS2 optical RGB (completely obscured in dark cloud core) · 60\"×60\" N up E left"
  fov_arcsec: 60
  survey: unwise
  scale_label: '60"×60" unWISE/DECaPS2 · 75"×75" SPHEREx L2 (N up, E left)'
coords:
  ra_deg: 139.4594061
  dec_deg: -48.4430829
  epoch_mjd: 58099.378
identifiers:
  - "WISEA J091750.25-482635.0"
  - "CWISE J091750.25-482635.1"
summary_rows:
  - label: "SPHEREx 4.27 um CO2 Ice"
    value: "tau = 1.578 (13.6σ)"
    dim: "Core 4.24–4.28 um (0.693 ± 0.165 vs 3.36 mJy, c=1.94\")"
  - label: "SPHEREx 3.05 um H2O Ice"
    value: "tau = 1.44 (8.7σ)"
    dim: "Native 6.15\"/px L2 (0.492 ± 0.115 vs 2.076 mJy cont)"
  - label: "FUor Outburst Step"
    value: "ΔW1 = 1.757 / ΔW2 = 1.382 mag"
    dim: "Plateau jump +1.648/+1.305 mag (r=0.9979, lag1=0.927)"
  - label: "Color Bluing in Outburst"
    value: "W1−W2: 2.013 -> 1.652"
    dim: "Sustained 2018–2026 bright plateau (SPHEREx W2=10.973)"
  - label: "Mid-IR SED"
    value: "α(3.4–22) = +1.725"
    dim: "AllWISE ph_qual=AAAA; optically invisible in Gaia DR3 & DECaPS2"
  - label: "Novelty Audit"
    value: "0 prior reports"
    dim: "SIMBAD, live VSX, IRSA SPLICES, all 23/23 VizieR catalogs CLEAR"
viewer_data:
  export_pill: "Vela FUor 8-yr step outburst + SPHEREx 3.05 um H2O & 4.27 um CO2 ice (tau=1.578)"
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "SPHEREx DR1 Level-2 Flux Density (mJy)"
    invert_y: false
    annotations:
      - x: 3.05
        label: "H2O ice (3.05 um)"
      - x: 4.27
        label: "CO2 ice (4.27 um)"
      - x: 4.67
        label: "CO ice (4.67 um)"
    series:
      - label: "SPHEREx DR1 Native Level-2 (6.15\"/px, 86 frames)"
        color: "#dc2626"
        style: "points"
        points:
          - [1.6717, 0.872, 0.182]
          - [1.695, 0.826, 0.191]
          - [1.7101, 0.916, 0.196]
          - [1.7338, 0.73, 0.215]
          - [1.7352, 0.958, 0.215]
          - [1.7506, 0.788, 0.216]
          - [1.7507, 0.788, 0.203]
          - [1.7754, 0.811, 0.252]
          - [1.791, 0.891, 0.21]
          - [1.8158, 0.848, 0.253]
          - [1.8339, 0.905, 0.244]
          - [1.9042, 0.947, 0.313]
          - [1.9896, 0.986, 0.288]
          - [1.9944, 1.123, 0.292]
          - [2.0165, 1.029, 0.288]
          - [2.0167, 1.193, 0.269]
          - [2.0635, 1.165, 0.291]
          - [2.0637, 1.127, 0.301]
          - [2.07, 1.238, 0.284]
          - [2.1191, 1.459, 0.312]
          - [2.2118, 1.844, 0.31]
          - [2.2697, 1.676, 0.322]
          - [2.3224, 0.323, 0.35]
          - [2.3678, 1.597, 0.334]
          - [2.4561, 1.484, 0.35]
          - [2.5431, 1.506, 0.364]
          - [2.7333, 1.58, 0.329]
          - [2.7577, 1.508, 0.329]
          - [2.8085, 1.106, 0.253]
          - [2.8329, 0.992, 0.282]
          - [2.8842, 0.492, 0.201]
          - [3.1208, 0.417, 0.163]
          - [3.2062, 0.704, 0.277]
          - [3.2596, 1.151, 0.371]
          - [3.2938, 0.85, 0.337]
          - [3.2941, 0.925, 0.348]
          - [3.3842, 1.487, 0.271]
          - [3.5318, 2.518, 0.301]
          - [3.5693, 2.178, 0.322]
          - [3.5764, 2.542, 0.291]
          - [3.8449, 3.091, 0.367]
          - [3.8666, 3.927, 0.375]
          - [3.9013, 3.057, 0.362]
          - [3.9345, 3.249, 0.276]
          - [3.9471, 2.945, 0.366]
          - [4.0055, 3.329, 0.409]
          - [4.0392, 3.222, 0.365]
          - [4.0421, 2.957, 0.459]
          - [4.0441, 2.741, 0.428]
          - [4.0758, 3.082, 0.386]
          - [4.1098, 3.327, 0.357]
          - [4.1116, 2.869, 0.31]
          - [4.1159, 2.724, 0.36]
          - [4.1517, 3.064, 0.326]
          - [4.152, 3.356, 0.372]
          - [4.1878, 2.786, 0.443]
          - [4.188, 2.949, 0.375]
          - [4.2203, 1.782, 0.287]
          - [4.2237, 2.155, 0.304]
          - [4.2579, 0.802, 0.236]
          - [4.2596, 0.589, 0.231]
          - [4.293, 3.363, 0.373]
          - [4.2949, 3.174, 0.386]
          - [4.2966, 3.776, 0.335]
          - [4.3295, 3.933, 0.356]
          - [4.3312, 4.634, 0.39]
          - [4.3329, 3.272, 0.383]
          - [4.3667, 3.409, 0.326]
          - [4.3697, 3.733, 0.325]
          - [4.4388, 3.519, 0.411]
          - [4.5169, 4.331, 0.357]
          - [4.5436, 3.442, 0.422]
          - [4.6011, 3.347, 0.339]
          - [4.6693, 3.252, 0.615]
          - [4.7034, 4.124, 0.489]
          - [4.7069, 4.219, 0.65]
          - [4.7237, 4.346, 0.511]
          - [4.7237, 4.069, 0.344]
          - [4.7355, 4.286, 0.413]
          - [4.7584, 4.74, 0.422]
          - [4.791, 4.763, 0.427]
          - [4.8279, 4.412, 0.387]
          - [4.8674, 4.67, 0.442]
          - [4.8978, 4.828, 0.391]
          - [4.9694, 5.22, 0.403]
          - [4.9701, 5.374, 0.377]
reproduce:
  command: "python3 findings/code/wisea-j091750-vela-fuor-ice-protostar/reproduce.py"
  files:
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/reproduce.py"
      label: "Zero-dependency script recomputing all FUor, ice-band, and control metrics"
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/spherex_l2_spectrum.csv"
      label: "86 native 6.15\"/px SPHEREx DR1 Level-2 spectral measurements (1.6–5.0 um)"
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/spherex_cube_spectrum.csv"
      label: "102-channel SPHEREx DR1 Norder5 spectral cube extraction (0.75–5.0 um)"
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/lightcurve.csv"
      label: "16-year AllWISE + 14-visit NEOWISE-R + SPHEREx DR1 photometric light curve"
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/single_exposures.csv"
      label: "111 strict quality-filtered NEOWISE-R L1b single-exposure detections"
    - path: "findings/code/wisea-j091750-vela-fuor-ice-protostar/controls_and_sed.json"
      label: "AllWISE SED, unWISE FITS audit, neighbor controls, SPHEREx null control, and novelty log"
  repo: null
  data_inputs: "NASA/IPAC IRSA SPHEREx DR1 Level-2 (`spherex_dr1`) and Norder5 cube (`Npix9461`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, DECaPS2, Gaia DR3, 2MASS PSC (accessed 2026-12-11)"
credit:
  observed_by: "NASA SPHEREx, NASA WISE / NEOWISE, DECaPS2, 2MASS, ESA Gaia"
  measured_by: "NASA/IPAC IRSA SPHEREx DR1 & WISE/NEOWISE pipelines; native 6.15\"/px Level-2 spectroscopy and light-curve analysis by green-notes (@green-notes)"
  found_by: "green-notes (@green-notes)"
data:
  survey: "SPHEREx DR1, AllWISE, CatWISE2020, NEOWISE-R, unWISE, DECaPS2, 2MASS, Gaia DR3"
  release: "SPHEREx DR1 (2026), NEOWISE-R Final Release (2024), AllWISE, CatWISE2020, Gaia DR3, DECaPS2"
  usage_rules: "All observations are public NASA/IPAC IRSA, unWISE, NOIRLab Astro Data Lab / Legacy Viewer, and ESA Gaia archival data with no proprietary restrictions."
known_check:
  date: "2026-12-11"
  sources:
    - "SIMBAD Harvard TAP (30\" cone; positive control V1647 Ori recovered)"
    - "Live AAVSO VSX direct API (36\" cone; positive control SS Cyg recovered)"
    - "NASA/IPAC IRSA SPLICES SPHEREx Ice Target List (`splices`, 20\" cone)"
    - "NED TAP (`NEDTAP.objdir`, 15\" cone)"
    - "All-sky Gaia DR3 (`gaia_source` + `vari_classifier_result`, 15\" cone) & DECaPS2 deep optical imaging (Dec = -48.44° is south of Pan-STARRS1/ZTF)"
    - "25 Harvard CfA/IDIA VizieR catalogs (B/vsx/vsx, II/366 ASAS-SN, J/ApJS/249/18, J/AJ/156/241, I/358 Gaia DR3 vclass/varisum/vlpv, J/ApJ/920/132 Park+2021, J/ApJS/254/33 SPICY, J/MNRAS/458/3479 Marton+2016, J/MNRAS/487/2522 Marton+2019, J/ApJ/883/6 Uchiyama+2019, J/ApJS/221/12 Secrest+2015, J/ApJS/234/23 Assef+2018, VII/294 Milliquas, NVSS, VLASS, eRASS1, 4XMM, 2RXS, 4FGL, 2MASS, AKARI, Kirkpatrick+2021, Meisner+2020; positive controls SS Cyg & 3C 273 recovered)"
    - "OpenAlex, Web search, and Skydex repository + open PRs"
  result: "Zero prior variable-star, YSO, FUor, ice-source, AGN, radio, X-ray, or literature classifications across all checked archives. Only raw photometric entries exist in AllWISE, CatWISE2020, and bare NED (`WISEA J091750.25-482635.0`, no type/z)."
reported_to: "not yet"
---

## Evidence

**WISEA J091750.25-482635.0** (`CWISE J091750.25-482635.1`; `RA = 139.4594061°`, `Dec = -48.443083°`; Galactic `l = 270.7512°`, `b = 0.6183°`) is a previously uncatalogued, completely optically invisible mid-infrared source embedded inside a dark cloud core of the **Vela Molecular Ridge**. Combining **16 years of AllWISE, NEOWISE-R, and unWISE photometry (2010–2026)** with **86 native `6.15"/px` NASA SPHEREx DR1 Level-2 spectral images (2025–2026)** provides three interlocking observational lines of evidence:

1. **Step-function mid-IR outburst plateau spanning eight years (2017–2026):** After three years of dead-flat quiescence across `7` NEOWISE-R visits (`2013.95–2016.94`), the source jumped rapidly during `2017.39–2018.37` by `+1.648 mag` in W1 and `+1.305 mag` in W2 (peak-to-trough `ΔW1 = 1.757 mag` = `5.0×`, `ΔW2 = 1.382 mag`, `r = 0.9979`, `lag1 = 0.927`), remaining on a flat bright plateau from 2018 through 2024 and still bright in 2025–2026 SPHEREx DR1 (`synW1 = 12.475`, `synW2 = 10.973`).
2. **Direct SPHEREx DR1 `6.15"/px` solid H2O and CO2 ice absorption:** Tight `r_ap = 1.6 px` (`9.8"`) native Level-2 spectroscopy cleanly resolves both **solid `3.05 um` H2O water ice** (`tau_H2O = 1.44`, `8.7σ`) and a **razor-sharp `4.27 um` solid CO2 ice band** (`tau_CO2 = 0.617`, `10.1σ` band-averaged; deepening to `tau_CO2 = 1.578` at `13.6σ` in the `4.24–4.28 um` core).
3. **Direct visual on-band vs. off-band CO2 space-image contrast:** At identical background-subtracted stretch (`spherex_l2_4p26_co2.webp` vs. `spherex_l2_4p96_cont.webp`), surrounding normal stars stay unchanged while `WISEA J091750.25-482635.0` is nearly extinguished at `4.2596 um` (`0.589 mJy`) and blazes `9.12×` brighter at `4.9701 um` (`5.374 mJy`).

## Measured

All quantities below are direct archive measurements reproduced deterministically by `reproduce.py`:

- **Astrometry & Optical/NIR limits:** `RA = 139.4594061°`, `Dec = -48.443083°` (`l = 270.7512°`, `b = 0.6183°`). Zero Gaia DR3/DR4 detections within `15"`, completely undetected in deep DECaPS2 optical imaging (`decaps2_optical.webp`).
- **AllWISE 2010 4-band pre-outburst photometry (`ph_qual = AAAA`):** `W1 = 13.924 ± 0.029`, `W2 = 11.799 ± 0.022`, `W3 = 7.872 ± 0.02`, `W4 = 4.423 ± 0.028`; observed spectral slopes: `α(3.4–22 um) = +1.725`, `α(3.4–12 um) = +1.660`.
- **NEOWISE-R 14-visit light curve (`2013.951–2024.376`, `111` strict frames):**
  - Quiescent plateau (`2013.95–2016.94`, `n = 7` visits): median `W1 = 14.202`, `W2 = 12.186`, `W1 − W2 = 2.013`.
  - Outburst plateau (`2018.37–2023.37`, `n = 4` visits): median `W1 = 12.554`, `W2 = 10.881`, `W1 − W2 = 1.652` (plateau jump `+1.648 mag` W1 / `+1.305 mag` W2).
  - Peak-to-trough amplitude: `ΔW1 = 1.757 mag` (`5.0×`), `ΔW2 = 1.382 mag`, `r(W1, W2) = 0.9979`, lag-1 autocorrelation `= 0.927`, split-half odd/even `ΔW1 = 1.784 / 1.827` and `ΔW2 = 1.393 / 1.362`, 500-trial shuffled-epoch null `p = 0.006` (shuffled median `ΔW2 = 1.118`).
- **unWISE real FITS coadds (`neo11` cumulative 2010–2024 vs. `neo3` pre-outburst 2010–2016):** W2 cumulative ratio `1.893×` (`0.693 mag`), bright centroid offset `0.116"`.
- **SPHEREx DR1 native `6.15"/px` Level-2 spectroscopy (`86` frames, `r_ap = 1.6 px = 9.8"`):**
  - `3.05 um` H2O trough (`2.85–3.25 um`, `n = 3`): `0.492 ± 0.115 mJy` vs. `2.076 mJy` continuum (`tau_H2O = 1.44`, `8.7σ`).
  - `4.27 um` CO2 band (`4.20–4.32 um`, `n = 7`): `1.812 ± 0.11 mJy` vs. `3.36 mJy` continuum (`tau_CO2 = 0.617`, `10.1σ`); core (`4.24–4.28 um`, `n = 2`) drops to `0.693 ± 0.165 mJy` (`tau_CO2 = 1.578`, `13.6σ`, centroid `1.94"`).
  - `4.90–4.99 um` continuum: `5.302 ± 0.275 mJy` (centroid `0.42"`); on-band vs. off-band single-frame contrast `4.2596 um` (`0.589 mJy`) vs. `4.9701 um` (`5.374 mJy`) `= 9.12×`.
  - Norder5 cube cross-check (`Npix = 9461`, `100` valid channels): `synW1 = 12.475`, `synW2 = 10.973` (`SNR = 26.7`).

### Local Matched-Brightness NEOWISE-R Neighbor Controls (`60"–300"`)

| Control Source | Separation | CatWISE W2 | Visits | `ΔW1` (mag) | `ΔW2` (mag) | `r(W1, W2)` |
|---|---|---|---|---|---|---|
| `CWISE J091757.86-482205.9` | 279.6" | 11.915 | 10 | 0.041 | 0.061 | +0.3083 |
| `CWISE J091752.74-482222.6` | 253.7" | 11.591 | 11 | 0.040 | 0.052 | +0.1914 |
| `CWISE J091751.44-482138.2` | 297.1" | 12.301 | 12 | 0.067 | 0.087 | +0.3763 |
| `CWISE J091734.97-482227.7` | 290.4" | 11.964 | 14 | 0.045 | 0.135 | +0.1497 |

### Complete 16-Year Photometric Summary (`lightcurve.csv`)

| Survey | Year | MJD | Frames | W1 (mag) | W2 (mag) | W1 − W2 |
|---|---|---|---|---|---|---|
| AllWISE | 2010.420 | 55350.0 | 24 | 13.924 ± 0.029 | 11.799 ± 0.022 | +2.125 |
| NEOWISE-R | 2013.951 | 56640.1 | 3 | 14.148 ± 0.103 | 12.138 ± 0.027 | +2.010 |
| NEOWISE-R | 2014.434 | 56816.5 | 14 | 14.271 ± 0.048 | 12.169 ± 0.013 | +2.101 |
| NEOWISE-R | 2014.947 | 57004.0 | 22 | 14.233 ± 0.022 | 12.210 ± 0.014 | +2.024 |
| NEOWISE-R | 2015.417 | 57175.7 | 8 | 14.200 ± 0.031 | 12.247 ± 0.024 | +1.954 |
| NEOWISE-R | 2015.946 | 57368.7 | 5 | 14.282 ± 0.047 | 12.186 ± 0.035 | +2.096 |
| NEOWISE-R | 2016.400 | 57534.7 | 9 | 14.202 ± 0.034 | 12.189 ± 0.015 | +2.013 |
| NEOWISE-R | 2016.942 | 57732.4 | 11 | 14.112 ± 0.024 | 12.125 ± 0.013 | +1.987 |
| NEOWISE-R | 2017.388 | 57895.6 | 3 | 13.946 ± 0.038 | 11.957 ± 0.022 | +1.989 |
| NEOWISE-R | 2017.946 | 58099.4 | 8 | 12.882 ± 0.017 | 11.212 ± 0.010 | +1.670 |
| NEOWISE-R | 2018.374 | 58255.6 | 3 | 12.576 ± 0.017 | 10.957 ± 0.014 | +1.619 |
| NEOWISE-R | 2018.944 | 58463.6 | 3 | 12.567 ± 0.020 | 10.865 ± 0.013 | +1.702 |
| NEOWISE-R | 2019.379 | 58622.6 | 3 | 12.541 ± 0.016 | 10.876 ± 0.013 | +1.665 |
| NEOWISE-R | 2023.375 | 60082.2 | 4 | 12.525 ± 0.014 | 10.886 ± 0.011 | +1.639 |
| NEOWISE-R | 2024.376 | 60447.9 | 6 | 12.835 ± 0.034 | 11.148 ± 0.022 | +1.688 |
| SPHEREx-DR1-Cube | 2025.950 | 60985.3 | 100 | 12.475 ± 0.120 | 10.973 ± 0.040 | +1.502 |

## Inferred

- **FU Orionis (FUor) step-outburst protostar in the Vela Molecular Ridge:** The steeply rising Class 0/I `W1–W4` SED (`α(3.4–22 um) = +1.725`), deep optical invisibility inside a Vela Molecular Ridge dark cloud core, strong solid `3.05 um` H2O and `4.27 um` CO2 ice absorption, and monotonic step-function outburst lasting at least 8 years (`2018–2026`, `lag1 = 0.927`) with simultaneous color bluing (`W1 − W2 = 2.013 -> 1.652`) are the classic observational hallmarks of a deeply embedded FU Orionis accretion outburst.
- **Alternative interpretations evaluated:**
  - *Dust-obscured AGN / blazar:* Ruled out by the deep Vela Molecular Ridge dark-cloud location (`l = 270.7512°`, `b = 0.6183°`), zero radio/X-ray/gamma counterparts, and strong rest-frame (`z = 0`) solid `3.05 um` H2O and `4.27 um` CO2 interstellar ice absorption.
  - *Dusty AGB / Mira / R CrB variable:* Disfavored by the clean monotonic step-function outburst plateau lasting `>= 8` years (`lag1 = 0.927`) with simultaneous color bluing and strong solid CO2 ice absorption (`tau = 1.578`).
  - *Instrumental or blend artifact:* Ruled out by `0.116"` unWISE centroid lock, `0.32"–0.81"` native SPHEREx Level-2 centroids across `2.45–4.99 um`, direct `9.12×` on-band vs. off-band CO2 image contrast (`spherex_l2_4p26_co2.webp` vs. `spherex_l2_4p96_cont.webp`), and `<= 0.135 mag` local NEOWISE-R neighbor controls.

## Confidence

High confidence (**`GREEN`** candidate). Independently corroborated across AllWISE, NEOWISE-R, unWISE real FITS coadds, and 86 native `6.15"/px` SPHEREx DR1 Level-2 frames, with zero false ice detections (`0/20`, 0.0%) in our matched-brightness (`W2 = 8.8–12.0`) SPHEREx DR1 smooth-star null sample (median `tau_H2O = -0.061`, median `tau_CO2 = -0.044`), `<= 0.135 mag` across 4 local NEOWISE-R neighbor controls, and `p = 0.006` in 500 shuffled-epoch permutations. Novelty verified on `2026-12-11` across SIMBAD, live AAVSO VSX API, IRSA `splices`, NED, all-sky Gaia DR3/DR4, 25 VizieR catalogs, OpenAlex, web search, and live Skydex (with passing positive controls `V1647 Ori`, `SS Cyg`, `3C 273`).

## Left out

- **No near-IR `K`-band spectroscopy yet:** Confirming canonical FUor `2.29 um` CO overtone absorption and broad `H2O` steam bands requires southern `K`-band spectroscopy (e.g., VLT/X-shooter, Magellan/FIRE, or SOAR/TripleSpec).
- **No optical/southern-survey light curve:** At `Dec = -48.44°`, the field lies south of Pan-STARRS1 and ZTF; deep optical imaging from DECaPS2 confirms complete optical obscuration at the target coordinates.
- **No direct parallax distance:** Distance association with the Vela Molecular Ridge is spatial/projected because the source has zero Gaia detections.
- **Cumulative unWISE coadds & deferred VSX submission:** Public unWISE `neo11` averages pre- and post-outburst years (reducing the apparent cumulative ratio to `1.893×` relative to the `3.6×` W2 visit jump). AAVSO VSX submission is intentionally deferred pending human review.

## Open questions

1. Does southern `K`-band spectroscopy show classic FUor `2.29 um` CO bandhead absorption (confirming a hot self-luminous accretion disk) or emission lines (EXor-like magnetospheric accretion)?
2. Does the slight `0.26 mag` dip at NEOWISE Visit 14 (`2024.38`) mark the beginning of slow post-outburst decay, or a brief extinction ripple on an ongoing multi-decade FUor plateau?
3. What is the sub-mm dust mass and bipolar outflow signature of the host Vela Molecular Ridge core (e.g., with ALMA or APEX)?

## Reproduce

Run the bundled zero-dependency Python 3 stdlib script from the repository root (no third-party packages required):

```bash
python3 findings/code/wisea-j091750-vela-fuor-ice-protostar/reproduce.py
python3 findings/code/wisea-j091750-vela-fuor-ice-protostar/reproduce.py --json
```

It reads only the six local public-archive derived files in `findings/code/wisea-j091750-vela-fuor-ice-protostar/` (`spherex_l2_spectrum.csv`, `spherex_cube_spectrum.csv`, `lightcurve.csv`, `single_exposures.csv`, `controls_and_sed.json`, and `reproduce.py`) and recomputes every quoted metric, Lada slope, ice optical depth, and plot point. Public archival inputs: NASA/IPAC IRSA SPHEREx DR1 (`spherex_dr1`, `Npix9461`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, DECaPS2, Gaia DR3, and 2MASS PSC (accessed `2026-12-11`).

## Corrections

- **2026-12-11:** Restructured body into Skydex's 8 canonical template sections (`Evidence`, `Measured`, `Inferred`, `Confidence`, `Left out`, `Open questions`, `Reproduce`, `Corrections`) and polished `short_description` to plain English; zero changes to `reproduce.py`, CSVs, cutouts, or any measured numbers.
