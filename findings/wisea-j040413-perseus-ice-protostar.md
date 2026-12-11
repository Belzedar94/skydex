---
id: "wisea-j040413-perseus-ice-protostar"
name: "WISEA J040413.40+510731.0"
short_description: "Embedded Perseus protostar in water and CO2 ice that varied 4.5x then faded in 2025-26"
subtitle: "SPHEREx DR1 6.15\"/px solid-ice spectroscopy and 16-year (2010–2026) mid-IR light curve in the NGC 1491 / Sh 2-206 Perseus-arm complex"
claim: "Candidate uncatalogued eruptive Class I protostar in Perseus showing SPHEREx DR1 3.05 um H2O (tau=0.96, 13.6sigma) and 4.27 um CO2 (tau=0.363, 11.1sigma) solid-ice absorption, a 1.63 mag W1 / 1.53 mag W2 synchronous 2010–2024 NEOWISE-R light curve, and a real-time -0.596 mag (9.8sigma) 161-day intra-SPHEREx fade between Aug 2025 and Feb 2026"
claim_type: "new discovery"
kind: "eruptive-ice-protostar-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j040413-perseus-ice-protostar/unwise_w2_2010_allwise.webp"
      label: "2010 AllWISE W2 (faint quiescence, F=15,230) · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j040413-perseus-ice-protostar/unwise_w2_2016_neo3.webp"
      label: "2016 unWISE neo3 W2 (outburst peak, F=33,019, 2.17×) · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j040413-perseus-ice-protostar/spherex_l2_4p98_aug2025.webp"
      label: "2025 Aug 31 SPHEREx DR1 L2 4.98 um (8.05 mJy) · 90\"×90\" N up E left"
    - src: "findings/assets/wisea-j040413-perseus-ice-protostar/spherex_l2_4p98_feb2026.webp"
      label: "2026 Feb 10 SPHEREx DR1 L2 4.98 um (4.65 mJy, -0.60 mag) · 90\"×90\" N up E left"
    - src: "findings/assets/wisea-j040413-perseus-ice-protostar/ps1_yig_optical.webp"
      label: "Pan-STARRS1 DR2 y/i/g optical (optically invisible at center) · 60\"×60\" N up E left"
  fov_arcsec: 60
  survey: unwise
  scale_label: '60"×60" unWISE/PS1 · 90"×90" SPHEREx L2 (N up, E left)'
coords:
  ra_deg: 61.0558632
  dec_deg: 51.1252936
  epoch_mjd: 60920.372
identifiers:
  - "WISEA J040413.40+510731.0"
  - "CWISE J040413.40+510731.0"
  - "2MASS J04041340+5107310"
summary_rows:
  - label: "SPHEREx 3.05 um H2O Ice"
    value: "tau = 0.96 (13.6σ)"
    dim: "Native 6.15\"/px L2 (0.575 ± 0.053 vs 1.502 mJy cont)"
  - label: "SPHEREx 4.27 um CO2 Ice"
    value: "tau = 0.363 (11.1σ)"
    dim: "Core 4.254 um: 1.18 ± 0.172 mJy (tau=1.099, c=0.43\")"
  - label: "Intra-SPHEREx 161d Fade"
    value: "-0.596 mag (9.8σ)"
    dim: "4.98 um Aug 2025 -> Feb 2026 (3 field ctrls <= 0.064 mag)"
  - label: "NEOWISE-R Amplitude"
    value: "ΔW1 = 1.632 / ΔW2 = 1.529 mag"
    dim: "20 visits (2014.152–2024.1), r = 0.9898, p = 0.0"
  - label: "AllWISE Class I SED"
    value: "α(3.4–22 um) = +1.200"
    dim: "AAAA detections (W1=14.023, W2=11.768, W3=8.581, W4=5.597)"
  - label: "Novelty Audit"
    value: "0 prior reports"
    dim: "SIMBAD, live VSX, IRSA SPLICES, 23/23 VizieR catalogs CLEAR"
viewer_data:
  export_pill: "SPHEREx H2O+CO2 ice + 16-yr 1.63 mag eruption + 161-day -0.60 mag live fade"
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
        label: "CO / Pf-beta (4.67 um)"
    series:
      - label: "SPHEREx DR1 L2 Aug–Sep 2025 (6.15\"/px, bright state)"
        color: "#dc2626"
        style: "points"
        points:
          - [1.6842, 1.289, 0.127]
          - [1.7237, 1.219, 0.135]
          - [1.848, 1.242, 0.166]
          - [1.8915, 0.962, 0.197]
          - [1.9806, 0.983, 0.113]
          - [2.0269, 0.932, 0.132]
          - [2.1223, 1.105, 0.128]
          - [2.1791, 0.905, 0.103]
          - [2.1791, 1.055, 0.121]
          - [2.2298, 1.186, 0.121]
          - [2.2814, 1.006, 0.102]
          - [2.3335, 0.819, 0.099]
          - [2.3868, 1.285, 0.162]
          - [2.4448, 1.034, 0.141]
          - [2.5069, 0.928, 0.111]
          - [2.7189, 0.868, 0.106]
          - [2.7922, 0.885, 0.119]
          - [2.8693, 0.734, 0.114]
          - [3.0303, 0.599, 0.111]
          - [3.3251, 1.458, 0.232]
          - [3.5074, 1.306, 0.135]
          - [3.7986, 1.706, 0.103]
          - [3.7986, 1.948, 0.098]
          - [3.8121, 2.205, 0.17]
          - [3.8465, 2.294, 0.175]
          - [3.8794, 2.364, 0.175]
          - [3.948, 2.625, 0.154]
          - [3.9828, 2.444, 0.132]
          - [4.1245, 3.406, 0.157]
          - [4.1607, 3.363, 0.17]
          - [4.2539, 1.18, 0.172]
          - [4.2894, 3.481, 0.17]
          - [4.3638, 4.074, 0.154]
          - [4.4623, 5.713, 0.17]
          - [4.5275, 6.416, 0.199]
          - [4.6281, 6.255, 0.213]
          - [4.6625, 6.335, 0.257]
          - [4.6965, 7.866, 0.225]
          - [4.7313, 7.007, 0.214]
          - [4.8349, 4.608, 0.176]
          - [4.8351, 7.511, 0.234]
          - [4.8395, 5.694, 0.217]
          - [4.9826, 8.016, 0.235]
      - label: "SPHEREx DR1 L2 Feb 2026 (6.15\"/px, faded state)"
        color: "#2563eb"
        style: "points"
        points:
          - [1.6733, 0.944, 0.116]
          - [1.7519, 1.043, 0.143]
          - [1.835, 1.354, 0.15]
          - [1.8781, 1.239, 0.171]
          - [1.9033, 1.09, 0.131]
          - [1.9471, 1.13, 0.127]
          - [2.0867, 1.218, 0.141]
          - [2.1356, 1.064, 0.155]
          - [2.2881, 1.037, 0.127]
          - [2.3941, 1.034, 0.161]
          - [2.4337, 0.957, 0.153]
          - [2.486, 1.044, 0.121]
          - [2.5553, 1.042, 0.119]
          - [2.8239, 0.725, 0.135]
          - [2.9022, 0.465, 0.097]
          - [3.0638, 0.564, 0.1]
          - [3.1488, 0.727, 0.119]
          - [3.3232, 1.413, 0.25]
          - [3.414, 1.798, 0.188]
          - [3.5995, 2.091, 0.116]
          - [3.7973, 2.22, 0.097]
          - [3.8451, 2.245, 0.117]
          - [3.8786, 2.323, 0.134]
          - [3.9122, 2.515, 0.149]
          - [4.0119, 2.77, 0.153]
          - [4.0824, 3.208, 0.182]
          - [4.1182, 2.935, 0.141]
          - [4.1902, 2.444, 0.162]
          - [4.2264, 2.272, 0.167]
          - [4.337, 2.934, 0.177]
          - [4.3736, 2.988, 0.204]
          - [4.422, 3.898, 0.217]
          - [4.5169, 3.51, 0.167]
          - [4.5499, 3.514, 0.213]
          - [4.6033, 3.84, 0.225]
          - [4.6174, 3.955, 0.206]
          - [4.7054, 5.325, 0.213]
          - [4.7401, 5.161, 0.173]
          - [4.7748, 5.106, 0.228]
          - [4.8096, 4.906, 0.193]
          - [4.9157, 5.048, 0.235]
          - [4.9519, 5.146, 0.278]
          - [4.9883, 4.714, 0.243]
reproduce:
  command: "python3 findings/code/wisea-j040413-perseus-ice-protostar/reproduce.py"
  files:
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/reproduce.py"
      label: "Zero-dependency script recomputing all metrics and plot series"
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/spherex_l2_spectrum.csv"
      label: "86 native 6.15\"/px SPHEREx DR1 Level-2 spectral flux measurements (1.6–5.0 um)"
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/spherex_cube_spectrum.csv"
      label: "102-channel SPHEREx DR1 Norder5 spectral cube extraction (0.75–5.0 um)"
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/lightcurve.csv"
      label: "16-year AllWISE + 20-visit NEOWISE-R + SPHEREx DR1 photometric light curve"
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/single_exposures.csv"
      label: "185 strict quality-filtered NEOWISE-R L1b single-exposure detections"
    - path: "findings/code/wisea-j040413-perseus-ice-protostar/controls_and_sed.json"
      label: "AllWISE SED, unWISE FITS audit, neighbor controls, SPHEREx differential controls, and novelty log"
  repo: null
  data_inputs: "NASA/IPAC IRSA SPHEREx DR1 Level-2 (`spherex_dr1`) and Norder5 cube (`Npix445`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, 2MASS PSC, Pan-STARRS1 DR2, Gaia DR3 (accessed 2026-12-11)"
credit:
  observed_by: "NASA SPHEREx, NASA WISE / NEOWISE, 2MASS, Pan-STARRS1, ESA Gaia"
  measured_by: "NASA/IPAC IRSA SPHEREx DR1 & WISE/NEOWISE pipelines; native Level-2 aperture spectroscopy and differential epoch analysis by green-notes (@green-notes)"
  found_by: "green-notes (@green-notes)"
data:
  survey: "SPHEREx DR1, AllWISE, CatWISE2020, NEOWISE-R, unWISE, 2MASS, Pan-STARRS1 DR2, Gaia DR3"
  release: "SPHEREx DR1 (2026), NEOWISE-R Final Release (2024), AllWISE, CatWISE2020, PS1 DR2, Gaia DR3"
  usage_rules: "All observations are public NASA/IPAC IRSA, unWISE, MAST, and ESA Gaia archival data with no proprietary restrictions."
known_check:
  date: "2026-12-11"
  sources:
    - "SIMBAD Harvard TAP (30\" cone; positive control V1647 Ori recovered)"
    - "Live AAVSO VSX direct API (36\" cone; positive control SS Cyg recovered)"
    - "NASA/IPAC IRSA SPLICES SPHEREx Ice Target List (`splices`, 20\" cone)"
    - "NED TAP (`NEDTAP.objdir`, 15\" cone)"
    - "25 Harvard CfA/IDIA VizieR catalogs (B/vsx/vsx, II/366 ASAS-SN, J/ApJS/249/18 ZTF, J/AJ/156/241 ATLAS, I/358 Gaia DR3 vclass/varisum/vlpv, J/ApJ/920/132 Park+2021, J/ApJS/254/33 SPICY, J/MNRAS/458/3479 Marton+2016, J/MNRAS/487/2522 Marton+2019, J/ApJ/883/6 Uchiyama+2019, J/ApJS/221/12 Secrest+2015, J/ApJS/234/23 Assef+2018, VII/294 Milliquas, NVSS, VLASS, eRASS1, 4XMM, 2RXS, 4FGL, 2MASS, AKARI, Kirkpatrick+2021, Meisner+2020; positive controls SS Cyg & 3C 273 recovered)"
    - "Gaia DR3 (`gaia_source` + `vari_classifier_result`, 15\" cone), Pan-STARRS1 DR2 (`mean.csv`, 10\" cone), ALeRCE/ZTF DR, OpenAlex, Web search, and Skydex repository + open PRs"
  result: "Zero prior variable-star, YSO, ice-source, AGN, radio, X-ray, or literature classifications across all checked archives. Only raw photometric entries exist in AllWISE, CatWISE2020, 2MASS (`Ks=15.157`, `UUC`), and bare NED (`WISEA J040413.40+510731.0`, no type/z). Unrelated field star Gaia DR3 250728096112776704 (`G=18.47`) lies 3.83\" SW, and a single-detection ZTF alert (`ZTF22aabhctw`, `ndet=1`) lies 12.74\" away."
reported_to: "not yet"
---

## Evidence

**WISEA J040413.40+510731.0** (`RA = 61.0558632°`, `Dec = +51.1252936°`; Galactic `l = 150.8312°`, `b = -0.9936°`) is a previously uncatalogued, optically invisible mid-infrared source in Perseus (in the field of the NGC 1491 / Sh 2-206 molecular complex). Combining **86 native `6.15"/px` NASA SPHEREx DR1 Level-2 spectral images** (2025 Aug – 2026 Feb) with **16 years of AllWISE, NEOWISE-R, and unWISE photometry (2010–2026)** yields three independent observational lines of evidence:

1. **Direct SPHEREx DR1 solid-ice absorption bands:** Native `6.15"/px` Level-2 spectroscopy (`r_ap = 1.6 px = 9.8"`) resolves both a broad `3.05 um` H2O water-ice absorption trough (`tau_H2O = 0.96`, `13.6σ`) and a sharp `4.27 um` solid CO2 ice absorption band (`tau_CO2 = 0.363`, `11.1σ`; deepest core exposure `2025W38_1A_0046_1` at `4.2539 um` reaches `tau = 1.099`, `13.3σ`), corroborated independently in the Norder5 spectral cube (`Npix = 445`, `tau_CO2 = 0.486`, `8.4σ`).
2. **Real-time 161-day intra-SPHEREx mid-IR fade (2025 Aug -> 2026 Feb):** Between SPHEREx Epoch 1 (`MJD 60909–60934`) and Epoch 2 (`MJD 61073–61093`), the `4.45–5.00 um` native Level-2 continuum dropped by `-0.375 mag` (`20.3σ`). Matched-wavelength differential photometry at `4.98 um` (`2025W36_1A_0320_1` vs. `2026W07_1A_0339_4`) confirms a `-0.596 mag` (`9.8σ`) fade while three simultaneous constant field stars on the exact same frames remain steady within `±0.016–0.064 mag`.
3. **16-year synchronous mid-IR light curve corroborated in real unWISE images:** Across 20 strict NEOWISE-R semi-annual visits (`2014–2024`, `185` single exposures), W1 and W2 move in lockstep (`r = 0.9898`) over `ΔW1 = 1.632 mag` (`4.5×`) and `ΔW2 = 1.529 mag`, corroborated directly in real unWISE W2 coadds (`2.168×` cumulative ratio locked to `0.11"` of the AllWISE position).

## Measured

All values below are direct measurements reproduced deterministically by `reproduce.py` with no model assumptions:

- **Astrometry & Optical/NIR limits:** `RA = 61.0558632°`, `Dec = +51.1252936°` (`l = 150.8312°`, `b = -0.9936°`). Zero detections at target coordinates in Pan-STARRS1 DR2 (`g, r, i, z, y`), Gaia DR3, and ZTF DR; 2MASS `Ks = 15.157 ± 0.162` (`ph_qual = UUC`, `J > 16.66`, `H > 16.00`). Unrelated foreground star `Gaia DR3 250728096112776704` (`G = 18.471`, `2MASS J04041331+5107275`, `Ks = 15.227`) sits `3.83"` SW.
- **AllWISE 2010 4-band photometry (`ph_qual = AAAA`, `cc_flags = 0000`, `ext_flg = 0`):** `W1 = 14.023 ± 0.029`, `W2 = 11.768 ± 0.022`, `W3 = 8.581 ± 0.03`, `W4 = 5.597 ± 0.044`; observed Lada slopes `α(3.4–22 um) = +1.200` and `α(3.4–12 um) = +1.206`.
- **NEOWISE-R 20-visit photometry (`2014.152–2024.1`, `185` strict frames):** Brightest visit `2015.135` (`W1 = 12.43`, `W2 = 10.515`), faintest visit `2021.1` (`W1 = 14.062`, `W2 = 12.044`), `ΔW1 = 1.632 mag` (`4.5×`), `ΔW2 = 1.529 mag`, `r(W1, W2) = 0.9898`, split-half odd/even amplitudes `ΔW1 = 1.624 / 1.634` and `ΔW2 = 1.548 / 1.517`, 500-trial shuffled-epoch null `p = 0.0` (shuffled median `ΔW2 = 0.735`).
- **unWISE real FITS coadds (`allwise` vs. `neo3`):** W2 flux `15,230 -> 33,019` (`2.168×`, `0.84 mag` cumulative-coadd ratio), bright centroid offset `0.11"`.
- **SPHEREx DR1 native `6.15"/px` Level-2 spectroscopy (`86` frames, `r_ap = 1.6 px = 9.8"`):**
  - `3.05 um` H2O band (`2.90–3.20 um`, `n = 4`): `0.575 ± 0.053 mJy` vs. `1.502 mJy` continuum (`tau_H2O = 0.96`, `13.6σ`, centroid `1.15"`).
  - `4.27 um` CO2 band (`4.20–4.34 um`, `n = 4`): `2.464 ± 0.086 mJy` vs. `3.543 mJy` continuum (`tau_CO2 = 0.363`, `11.1σ`, centroid `0.56"`); deepest core exposure `2025W38_1A_0046_1` at `4.2539 um` measures `1.18 ± 0.172 mJy` (`tau = 1.099`, `13.3σ`, centroid `0.43"`).
  - Norder5 spectral cube cross-check (`Npix = 445`, `100` valid channels): `synW1 = 12.452`, `synW2 = 10.855` (`SNR = 76.3`), `tau_CO2 = 0.486` (`8.4σ`).
  - 161-day `4.45–5.00 um` Epoch 1 (`n = 10`) vs. Epoch 2 (`n = 11`) fade: `6.364 ± 0.066 mJy -> 4.507 ± 0.063 mJy` (`-0.375 mag`, `20.3σ`).

### SPHEREx DR1 Differential Epoch Control (`4.98 um`, 161-Day Baseline)

Identical `r_ap = 1.6 px` (`9.8"`) and `r_ap = 2.2 px` (`13.5"`) photometry on `2025W36_1A_0320_1` (`MJD 60920.372`) vs. `2026W07_1A_0339_4` (`MJD 61081.468`) for the target and three non-variable CatWISE2020 field stars (`w2sigp1 <= 0.03`) within `9'`:

| Source | Wavelength Ep1 / Ep2 (um) | Ep1 Flux `r=1.6px` (mJy) | Ep2 Flux `r=1.6px` (mJy) | `Δmag (r=1.6px)` | `Δmag (r=2.2px)` |
|---|---|---|---|---|---|
| `TARGET_J040413` | 4.9826 / 4.9883 | 8.046 ± 0.246 | 4.645 ± 0.245 | -0.596 mag (+9.8σ) | -0.630 mag |
| `CTRL_J040356.82+510431.6` | 4.9901 / 4.9808 | 50.807 ± 0.201 | 53.271 ± 0.173 | +0.051 mag (-9.3σ) | +0.016 mag |
| `CTRL_J040429.73+511233.4` | 4.9691 / 5.0021 | 48.600 ± 0.261 | 47.024 ± 0.203 | -0.036 mag (+4.8σ) | -0.031 mag |
| `CTRL_J040422.87+510707.7` | 4.9847 / 4.9863 | 36.923 ± 0.219 | 38.334 ± 0.200 | +0.041 mag (-4.8σ) | +0.064 mag |

### Local Matched-Brightness NEOWISE-R Neighbor Controls (`60"–300"`)

| Control Source | Separation | CatWISE W2 | Visits | `ΔW1` (mag) | `ΔW2` (mag) | `r(W1, W2)` |
|---|---|---|---|---|---|---|
| `CWISE J040434.11+510513.0` | 238.9" | 11.524 | 19 | 0.029 | 0.053 | -0.0214 |
| `CWISE J040405.15+511057.3` | 220.4" | 11.410 | 20 | 0.024 | 0.051 | +0.2130 |
| `CWISE J040426.62+510800.8` | 127.9" | 11.992 | 20 | 0.040 | 0.104 | +0.3943 |
| `CWISE J040421.15+510935.3` | 144.0" | 11.507 | 20 | 0.024 | 0.062 | -0.0715 |

### Complete 16-Year Photometric Summary (`lightcurve.csv`)

| Survey | Year | MJD | Frames | W1 (mag) | W2 (mag) | W1 − W2 |
|---|---|---|---|---|---|---|
| AllWISE | 2010.150 | 55250.0 | 24 | 14.023 ± 0.029 | 11.768 ± 0.022 | +2.255 |
| NEOWISE-R | 2014.152 | 56713.6 | 10 | 12.721 ± 0.017 | 10.688 ± 0.016 | +2.033 |
| NEOWISE-R | 2014.675 | 56904.6 | 12 | 12.634 ± 0.009 | 10.684 ± 0.006 | +1.950 |
| NEOWISE-R | 2015.135 | 57072.7 | 14 | 12.430 ± 0.026 | 10.515 ± 0.017 | +1.915 |
| NEOWISE-R | 2015.666 | 57266.5 | 11 | 12.878 ± 0.013 | 11.011 ± 0.013 | +1.867 |
| NEOWISE-R | 2016.119 | 57432.1 | 15 | 12.561 ± 0.031 | 10.732 ± 0.022 | +1.829 |
| NEOWISE-R | 2016.671 | 57633.4 | 13 | 12.655 ± 0.013 | 10.773 ± 0.009 | +1.882 |
| NEOWISE-R | 2017.123 | 57798.9 | 13 | 13.028 ± 0.011 | 11.101 ± 0.016 | +1.927 |
| NEOWISE-R | 2017.668 | 57997.7 | 5 | 12.836 ± 0.015 | 10.919 ± 0.010 | +1.917 |
| NEOWISE-R | 2018.101 | 58155.8 | 11 | 13.325 ± 0.015 | 11.354 ± 0.010 | +1.971 |
| NEOWISE-R | 2018.673 | 58364.8 | 6 | 13.271 ± 0.056 | 11.255 ± 0.049 | +2.015 |
| NEOWISE-R | 2019.098 | 58520.1 | 10 | 13.507 ± 0.022 | 11.431 ± 0.018 | +2.076 |
| NEOWISE-R | 2019.669 | 58728.8 | 8 | 13.678 ± 0.021 | 11.642 ± 0.012 | +2.037 |
| NEOWISE-R | 2020.103 | 58887.3 | 11 | 13.549 ± 0.021 | 11.481 ± 0.024 | +2.068 |
| NEOWISE-R | 2020.667 | 59092.9 | 4 | 13.733 ± 0.073 | 11.627 ± 0.051 | +2.106 |
| NEOWISE-R | 2021.100 | 59251.4 | 9 | 14.062 ± 0.022 | 12.044 ± 0.013 | +2.018 |
| NEOWISE-R | 2021.672 | 59460.2 | 5 | 13.359 ± 0.024 | 11.275 ± 0.015 | +2.084 |
| NEOWISE-R | 2022.098 | 59615.7 | 7 | 13.450 ± 0.035 | 11.299 ± 0.020 | +2.151 |
| NEOWISE-R | 2022.669 | 59824.6 | 4 | 13.416 ± 0.022 | 11.371 ± 0.041 | +2.045 |
| NEOWISE-R | 2023.103 | 59982.7 | 8 | 12.959 ± 0.043 | 10.982 ± 0.019 | +1.976 |
| NEOWISE-R | 2024.100 | 60347.0 | 8 | 13.941 ± 0.030 | 11.807 ± 0.018 | +2.134 |
| SPHEREx-DR1-Cube | 2025.890 | 61000.3 | 100 | 12.452 ± 0.090 | 10.855 ± 0.020 | +1.597 |

## Inferred

- **Deeply embedded eruptive Class I protostar:** The steeply rising `3.4–22 um` SED (`α = +1.200 > +0.3`), total optical non-detection (`Gaia`, `PS1`, `ZTF`), and strong rest-frame solid `3.05 um` H2O and `4.27 um` CO2 ice absorption bands indicate a young Class I protostar embedded inside a cold, dense icy circumstellar envelope in the NGC 1491 / Sh 2-206 Perseus-arm star-forming complex.
- **Episodic accretion / extinction-coupled variability:** The recurring multi-year brightening episodes (2014–2016 outburst peak `+1.59 mag` in W1 above 2010 quiescence, 2022–2023 re-brightening, bright 2025 Aug SPHEREx Epoch 1 followed by the 161-day `-0.60 mag` decline to 2026 Feb) accompanied by color bluing when brighter (`W1 − W2 = 2.26 -> 1.83`) are physically characteristic of episodic magnetospheric accretion bursts (EXor / variable Class I accretion) and/or variable inner-wall dust extinction.
- **Alternative interpretations evaluated:**
  - *Dust-obscured AGN / blazar:* Ruled out by the Galactic-plane star-forming environment (`b = -0.9936°`), zero radio (NVSS/VLASS) or X-ray/gamma (eRASS1/4XMM/2RXS/4FGL) counterparts, and strong rest-frame (`z = 0`) solid H2O and CO2 interstellar ice absorption.
  - *Dusty AGB / Mira / OH-IR star:* Disfavored by the steeply rising Class I `W1–W4` SED (`α = +1.200`), irregular non-periodic multi-year eruptive behavior (bluer when brighter), and strong solid `4.27 um` CO2 ice absorption typical of protostellar envelopes.
  - *Instrumental or neighbor-blend artifact:* Ruled out by `0.11"` unWISE centroid stability across 9 coadds, `0.20"–0.56"` native SPHEREx Level-2 `3.8–5.0 um` centroids, `<= 0.064 mag` simultaneous SPHEREx field control stars across both `1.6 px` and `2.2 px` apertures, and `<= 0.104 mag` local NEOWISE-R neighbor controls.

## Confidence

High confidence (**`GREEN`** candidate). The physical reality of both the `16`-year mid-IR variability and the solid-ice absorption is independently confirmed across four space/ground missions (AllWISE, NEOWISE-R, unWISE, and SPHEREx DR1 native `6.15"/px` Level-2 + Norder5 cube), backed by four empirical control tests: (1) `0/20` (0.0%) false ice detections in our matched-brightness (`W2 = 8.8–12.0`) SPHEREx DR1 smooth-star null sample (median `tau_H2O = -0.061`, median `tau_CO2 = -0.044`), (2) `<= 0.064 mag` constancy on 3 simultaneous field stars on the exact same SPHEREx `4.98 um` frames, (3) `<= 0.104 mag` amplitude on 4 local NEOWISE-R neighbor controls, and (4) `p = 0.0` in 500-trial shuffled-epoch permutations. Novelty was verified on `2026-12-11` with passing positive controls (`V1647 Ori`, `SS Cyg`, `3C 273`) across SIMBAD, live AAVSO VSX API, IRSA `splices`, NED, 25 VizieR catalogs, OpenAlex, web search, and live Skydex.

## Left out

- **No ground-based near-IR or sub-mm spectroscopy yet:** Ground-based `K/L/M`-band spectroscopy (to measure CO overtone, `Br-γ`, or `Pf-β` accretion emission) and sub-mm/mm continuum mapping (envelope mass and outflow geometry) have not yet been obtained.
- **No direct parallax distance to the target:** Because the protostar is optically invisible in Gaia DR3, association with the Perseus-arm NGC 1491 / Sh 2-206 complex is spatial/projected rather than kinematic.
- **Norder5 `<3 um` aperture contamination excluded from primary analysis:** Because the unrelated `3.83"` SW optical star (`G = 18.47`, `Ks = 15.23`) and a `14.7"` `G = 16.76` star fall inside the `r = 22.4"` (`13.98"/px`) Norder5 cube aperture, all primary spectral metrics and plot points come strictly from the `2.3×` finer native `6.15"/px` Level-2 images (`r_ap = 9.8"`).
- **unWISE coadd averaging & external submission:** Public unWISE `neoN` cutouts are cumulative multi-year averages (diluting single-visit peak-to-trough amplitude from `1.53 mag` to `0.84 mag` in `neo3` vs. `allwise`). Submission to AAVSO VSX is intentionally deferred pending human review.

## Open questions

1. Did the observed `-0.60 mag` fade between August 2025 and February 2026 continue into a deep 2026–2027 quiescent minimum, or stabilize at an intermediate plateau?
2. Does the solid `3.05 um` H2O or `4.27 um` CO2 ice optical depth vary between bright accretion states and faint states (testing thermal processing vs. variable envelope extinction)?
3. Do follow-up `K`-band or `4.67 um` high-resolution spectra confirm magnetospheric accretion (`Br-γ` / `Pf-β`) or warm CO fundamental emission from an active inner disk?

## Reproduce

Run the bundled zero-dependency Python 3 stdlib script from the repository root (no third-party packages required):

```bash
python3 findings/code/wisea-j040413-perseus-ice-protostar/reproduce.py
python3 findings/code/wisea-j040413-perseus-ice-protostar/reproduce.py --json
```

It reads only the six local public-archive derived files in `findings/code/wisea-j040413-perseus-ice-protostar/` (`spherex_l2_spectrum.csv`, `spherex_cube_spectrum.csv`, `lightcurve.csv`, `single_exposures.csv`, `controls_and_sed.json`, and `reproduce.py`), recomputes every quoted metric, Lada slope, ice optical depth, differential control comparison, and interactive plot point, and reproduces all numbers reported above. Public archival inputs: NASA/IPAC IRSA SPHEREx DR1 (`spherex_dr1`, `Npix445`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, 2MASS PSC, Pan-STARRS1 DR2, and Gaia DR3 (accessed `2026-12-11`).

## Corrections

- **2026-12-11:** Restructured body into Skydex's 8 canonical template sections (`Evidence`, `Measured`, `Inferred`, `Confidence`, `Left out`, `Open questions`, `Reproduce`, `Corrections`) and polished `short_description` to plain English; zero changes to `reproduce.py`, CSVs, cutouts, or any measured numbers.
