---
id: "wisea-j035615-perseus-class0-fader"
name: "WISEA J035615.75+534127.1"
short_description: "Deeply embedded Perseus protostar with saturated CO2 and CO ice that faded 7.9x over eight years"
subtitle: "Deeply embedded optically/2MASS-invisible Class 0/I protostar (α=+2.33, W1−W2=+3.31) with saturated 4.27 um CO2 ice absorption in SPHEREx DR1"
claim: "Candidate uncatalogued extreme Class 0/I protostar (α(3.4–22 um)=+2.327, W1−W2=+3.305, undetected in Gaia/PS1/2MASS) showing a 2.25 mag W2 / 1.72 mag W1 synchronous mid-IR fade (2015–2024, r=0.9424), sustained faded state in 2025–2026 SPHEREx DR1 native 6.15\"/px Level-2 frames (W2=13.321, 6.53× below 2015 peak), saturated 4.27 um CO2 ice absorption (8.2sigma drop, tau>1.05), and 4.67 um CO ice absorption (tau=0.98, 5.7sigma)"
claim_type: "new discovery"
kind: "vanishing-class0-ice-protostar-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j035615-perseus-class0-fader/unwise_w2_2015_neo2.webp"
      label: "2010–2015 unWISE neo2 W2 (bright peak, F=14,981, c=0.068\") · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j035615-perseus-class0-fader/unwise_w2_2024_neo11.webp"
      label: "2010–2024 unWISE neo11 W2 (faded, F=7,777, 1.926× cumulative drop) · 60\"×60\" N up E left"
    - src: "findings/assets/wisea-j035615-perseus-class0-fader/spherex_l2_4p9_faded.webp"
      label: "2025–2026 SPHEREx DR1 L2 4.91 um (1.76 mJy faded core) · 75\"×75\" N up E left"
    - src: "findings/assets/wisea-j035615-perseus-class0-fader/ps1_yig_optical.webp"
      label: "Pan-STARRS1 DR2 y/i/g optical (completely optically invisible at center) · 60\"×60\" N up E left"
  fov_arcsec: 60
  survey: unwise
  scale_label: '60"×60" unWISE/PS1 · 75"×75" SPHEREx L2 (N up, E left)'
coords:
  ra_deg: 59.0656461
  dec_deg: 53.6908847
  epoch_mjd: 57266.0
identifiers:
  - "WISEA J035615.75+534127.1"
  - "CWISE J035615.77+534127.1"
summary_rows:
  - label: "SPHEREx 4.27 um CO2 Ice"
    value: "Saturated (tau > 1.05)"
    dim: "-0.097 ± 0.073 vs 0.629 mJy cont (8.2σ drop, n=3)"
  - label: "SPHEREx 4.67 um CO Ice"
    value: "tau = 0.98 (5.7σ)"
    dim: "0.333 ± 0.084 vs 0.886 mJy (native 6.15\"/px L2)"
  - label: "Mid-IR Fade Amplitude"
    value: "ΔW2 = 2.248 / ΔW1 = 1.716 mag"
    dim: "2015 peak W2=11.285 -> 2023 W2=13.533 -> 2025-26 SPHEREx W2=13.321"
  - label: "Class 0/I Extreme SED"
    value: "α(3.4–22 um) = +2.327"
    dim: "AllWISE AAAA (W1=14.935, W2=11.99, W3=8.387, W4=4.201); W1−W2=+3.31"
  - label: "Optical / NIR Obscuration"
    value: "Undetected < 3.5 um"
    dim: "0 Gaia DR3, 0 PS1 DR2, 0 2MASS J/H/Ks; SPHEREx 1.6–3.4 um = -0.108 ± 0.017 mJy"
  - label: "Novelty Audit"
    value: "0 prior reports"
    dim: "SIMBAD, live VSX, IRSA SPLICES, all 25/25 VizieR catalogs CLEAR"
viewer_data:
  export_pill: "Perseus Class 0/I fader (α=+2.33, ΔW2=2.248 mag) + saturated SPHEREx CO2 & CO ice"
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "SPHEREx DR1 Native Level-2 Flux Density (mJy)"
    invert_y: false
    annotations:
      - x: 3.05
        label: "H2O ice (extinguished)"
      - x: 4.27
        label: "CO2 ice (saturated!)"
      - x: 4.67
        label: "CO ice (4.67 um)"
    series:
      - label: "SPHEREx DR1 Native Level-2 (6.15\"/px, 88 frames)"
        color: "#dc2626"
        style: "points"
        points:
          - [1.6363, -0.093, 0.126]
          - [1.6504, -0.053, 0.129]
          - [1.6747, 0.067, 0.117]
          - [1.7133, -0.122, 0.108]
          - [1.7276, -0.008, 0.133]
          - [1.7793, -0.135, 0.12]
          - [1.8094, -0.126, 0.112]
          - [1.822, -0.138, 0.151]
          - [1.8518, 0.022, 0.133]
          - [1.8646, -0.011, 0.14]
          - [1.9387, -0.058, 0.12]
          - [1.9388, -0.087, 0.116]
          - [1.9836, -0.092, 0.102]
          - [1.9838, -0.031, 0.146]
          - [2.0771, -0.078, 0.11]
          - [2.1258, -0.007, 0.1]
          - [2.1415, -0.015, 0.132]
          - [2.1749, 0.082, 0.111]
          - [2.2423, -0.018, 0.132]
          - [2.2759, -0.007, 0.116]
          - [2.2944, -0.158, 0.135]
          - [2.3929, 0.005, 0.116]
          - [2.3998, 0.116, 0.13]
          - [2.5835, -0.536, 0.139]
          - [2.5836, -0.099, 0.096]
          - [2.6548, -0.036, 0.108]
          - [2.6751, -0.117, 0.093]
          - [2.7368, -0.123, 0.097]
          - [2.8021, -0.131, 0.106]
          - [2.8901, -0.198, 0.098]
          - [2.9691, -0.185, 0.089]
          - [3.0407, -0.141, 0.076]
          - [3.0504, -0.144, 0.073]
          - [3.125, -0.204, 0.086]
          - [3.1345, -0.157, 0.075]
          - [3.2102, -0.159, 0.106]
          - [3.308, -0.276, 0.103]
          - [3.398, -0.222, 0.096]
          - [3.48, 0.0, 0.091]
          - [3.5393, 0.096, 0.076]
          - [3.5825, -0.041, 0.096]
          - [3.6344, 0.194, 0.091]
          - [3.635, 0.168, 0.082]
          - [3.7323, 0.233, 0.083]
          - [3.8261, 0.321, 0.138]
          - [3.859, 0.218, 0.182]
          - [3.8924, 0.285, 0.149]
          - [3.8928, 0.344, 0.134]
          - [3.8929, 0.18, 0.12]
          - [3.9264, 0.226, 0.15]
          - [3.9436, 0.215, 0.126]
          - [3.9603, 0.391, 0.143]
          - [4.0129, 0.282, 0.143]
          - [4.0664, 0.52, 0.165]
          - [4.1018, 0.593, 0.137]
          - [4.1381, 0.531, 0.129]
          - [4.1737, 0.62, 0.166]
          - [4.191, 0.724, 0.134]
          - [4.2099, 0.286, 0.173]
          - [4.227, 0.042, 0.123]
          - [4.2463, -0.195, 0.129]
          - [4.2634, -0.151, 0.129]
          - [4.3258, 0.783, 0.189]
          - [4.3366, 0.676, 0.128]
          - [4.3628, 0.892, 0.139]
          - [4.4005, 0.53, 0.157]
          - [4.4225, 0.444, 0.188]
          - [4.4645, 0.627, 0.154]
          - [4.4866, 0.623, 0.147]
          - [4.5197, 0.766, 0.167]
          - [4.5296, 1.242, 0.171]
          - [4.5298, 0.671, 0.169]
          - [4.6057, 0.148, 0.127]
          - [4.641, 0.571, 0.159]
          - [4.6643, 0.387, 0.161]
          - [4.6978, 1.034, 0.162]
          - [4.6989, 1.242, 0.2]
          - [4.7099, 0.904, 0.198]
          - [4.7331, 1.267, 0.172]
          - [4.7439, 0.863, 0.159]
          - [4.7787, 0.727, 0.189]
          - [4.8133, 0.993, 0.162]
          - [4.836, 1.063, 0.191]
          - [4.9144, 1.765, 0.218]
          - [4.9146, 0.997, 0.225]
          - [4.9201, 0.945, 0.302]
          - [4.9558, 1.257, 0.223]
          - [4.9856, 1.284, 0.191]
reproduce:
  command: "python3 findings/code/wisea-j035615-perseus-class0-fader/reproduce.py"
  files:
    - path: "findings/code/wisea-j035615-perseus-class0-fader/reproduce.py"
      label: "Zero-dependency script recomputing all fading, SED, and SPHEREx ice metrics"
    - path: "findings/code/wisea-j035615-perseus-class0-fader/spherex_l2_spectrum.csv"
      label: "88 native 6.15\"/px SPHEREx DR1 Level-2 flux measurements (1.6–5.0 um)"
    - path: "findings/code/wisea-j035615-perseus-class0-fader/lightcurve.csv"
      label: "AllWISE + 13-visit NEOWISE-R mid-IR light curve (2010–2024)"
    - path: "findings/code/wisea-j035615-perseus-class0-fader/single_exposures.csv"
      label: "104 strict quality-filtered NEOWISE-R L1b single exposures"
    - path: "findings/code/wisea-j035615-perseus-class0-fader/controls_and_sed.json"
      label: "AllWISE SED, unWISE FITS audit, neighbor controls, SPHEREx null control, and novelty log"
  repo: null
  data_inputs: "NASA/IPAC IRSA SPHEREx DR1 Level-2 (`spherex_dr1`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, Pan-STARRS1 DR2, Gaia DR3, 2MASS PSC (accessed 2026-12-11)"
credit:
  observed_by: "NASA SPHEREx, NASA WISE / NEOWISE, Pan-STARRS1, 2MASS, ESA Gaia"
  measured_by: "NASA/IPAC IRSA SPHEREx DR1 & WISE/NEOWISE pipelines; native 6.15\"/px Level-2 spectroscopy and light-curve analysis by green-notes (@green-notes)"
  found_by: "green-notes (@green-notes)"
data:
  survey: "SPHEREx DR1, AllWISE, CatWISE2020, NEOWISE-R, unWISE, Pan-STARRS1 DR2, 2MASS, Gaia DR3"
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
  result: "Zero prior variable-star, YSO, ice-source, AGN, radio, X-ray, or literature classifications across all checked archives. Undetected in Gaia DR3 (15\"), Pan-STARRS1 DR2 (at target), and 2MASS (6\"); only raw AllWISE/CatWISE2020 mid-IR catalog entries exist."
reported_to: "not yet"
---

## Evidence

**WISEA J035615.75+534127.1** (`CWISE J035615.77+534127.1`; `RA = 59.0656461°`, `Dec = +53.6908847°`; Galactic `l = 148.2365°`, `b = 0.1564°`) is a previously uncatalogued, ultra-red mid-infrared source in the outer Perseus Galactic plane that is completely invisible across Gaia DR3, Pan-STARRS1 DR2, ZTF DR, and 2MASS `J/H/Ks` yet shines brightly at `22 um` (`W4 = 4.201`). Combining **14 years of WISE/NEOWISE-R/unWISE mid-IR photometry (2010–2024)** with **88 native `6.15"/px` NASA SPHEREx DR1 Level-2 spectral images (2025–2026)** yields three independent lines of evidence:

1. **Dramatic 7.9× (`2.25 mag`) synchronous mid-IR fade sustained into 2025–2026:** After peaking in `2015.664` at `W2 = 11.285` (`5.26 mJy`, `W1 = 14.59`), the source faded synchronously across W1 and W2 by `ΔW2 = 2.248 mag` (`7.9×`) and `ΔW1 = 1.716 mag` (`r = 0.9424`) to `W2 = 13.533` in `2023.664`. Native `6.15"/px` SPHEREx DR1 Level-2 frames in 2025–2026 recover the faded source cleanly at `24.2σ` (`W2 = 13.321`, `6.53×` / `2.036 mag` below its 2015 peak).
2. **Saturated `4.27 um` solid CO2 ice absorption:** Completely extinguished below `3.5 um`, the steeply rising red continuum (`0.564 mJy` at `4.05–4.19 um`, `0.724 mJy` at `4.32–4.55 um`) plunges all the way to zero flux (`-0.097 ± 0.073 mJy`, `n = 3` frames) across `4.21–4.28 um` — an `8.2σ` drop giving a 3σ lower limit `tau_CO2 > 1.05`.
3. **`4.67 um` solid CO ice absorption:** A second distinct absorption trough appears right at `4.60–4.68 um` (`tau_CO = 0.98`, `5.7σ`), cleanly resolved in native `6.15"/px` SPHEREx Level-2 images even though this faded `W2 ~ 13.3` object was below the noise floor of the coarser `14"/px` Norder5 cube.

## Measured

All values below are direct archive measurements reproduced deterministically by `reproduce.py`:

- **Astrometry & Optical/NIR non-detections:** `RA = 59.0656461°`, `Dec = +53.6908847°` (`l = 148.2365°`, `b = 0.1564°`). Zero detections in Gaia DR3/DR4 (`15"`), 2MASS `J/H/Ks` (`6"`), ZTF DR (`3"`), and Pan-STARRS1 DR2 at target coordinates (nearest faint 2-det `y = 15.95` PS1 source lies `7.61"` away).
- **AllWISE 2010 4-band photometry (`ph_qual = AAAA`, `cc_flags = 0000`, `ext_flg = 0`):** `W1 = 14.935 ± 0.033`, `W2 = 11.99 ± 0.022`, `W3 = 8.387 ± 0.024`, `W4 = 4.201 ± 0.025`; observed Lada slopes `α(3.4–22 um) = +2.327` and `α(3.4–12 um) = +2.029`.
- **NEOWISE-R 13-visit light curve (`2014.15–2023.664`, `104` strict frames):** Peak `2015.664` (`W1 = 14.59`, `W2 = 11.285`, `W1 − W2 = +3.305`), trough `2023.664` (`W1 = 16.306`, `W2 = 13.533`), `ΔW2 = 2.248 mag` (`7.9×`), `ΔW1 = 1.716 mag`, `r(W1, W2) = 0.9424`, split-half odd/even `ΔW2 = 2.243 / 2.261`, 500-trial shuffled-epoch null `p = 0.0` (shuffled median `ΔW2 = 1.246`).
- **unWISE real FITS coadds (`neo2` bright peak vs. `neo11` cumulative 2010–2024):** W2 flux `14,981 -> 7,777` (`1.926×`, `0.712 mag` cumulative ratio), bright centroid offset `0.068"`.
- **SPHEREx DR1 native `6.15"/px` Level-2 spectroscopy (`88` frames, `r_ap = 1.6 px = 9.8"`):**
  - `1.60–3.40 um` (`n = 38`): `-0.108 ± 0.017 mJy` (undetected below `3.5 um`).
  - `4.27 um` CO2 core (`4.21–4.28 um`, `n = 3`): `-0.097 ± 0.073 mJy` vs. `0.629 mJy` interpolated continuum (`0.564 ± 0.073 mJy` at `4.05–4.19 um`; `0.724 ± 0.05 mJy` at `4.32–4.55 um`), `8.2σ` drop (`tau_CO2 > 1.05` 3σ).
  - `4.67 um` CO dip (`4.60–4.68 um`, `n = 3`): `0.333 ± 0.084 mJy` vs. `0.886 mJy` continuum (`tau_CO = 0.98`, `5.7σ`).
  - `4.30–4.99 um` synthetic W2: `0.806 ± 0.033 mJy` (`24.2σ`, `W2 = 13.321`, `6.53×` / `-2.036 mag` below 2015 peak); `4.70–4.99 um` flux `1.08 ± 0.059 mJy` (`n = 11`, centroid `0.89"`).

### Local Matched-Brightness NEOWISE-R Neighbor Controls (`60"–300"`)

| Control Source | Separation | CatWISE W2 | Visits | `ΔW1` (mag) | `ΔW2` (mag) | `r(W1, W2)` |
|---|---|---|---|---|---|---|
| `CWISE J035639.26+534134.5` | 209.0" | 12.322 | 21 | 0.045 | 0.075 | +0.2039 |
| `CWISE J035604.16+534502.6` | 238.8" | 13.373 | 21 | 0.076 | 0.220 | +0.3630 |
| `CWISE J035557.48+534513.5` | 278.4" | 12.051 | 21 | 0.039 | 0.098 | +0.0298 |
| `CWISE J035635.81+533954.2` | 201.0" | 12.281 | 21 | 0.059 | 0.070 | -0.0547 |

### Complete 2010–2024 WISE / NEOWISE-R Photometric Summary (`lightcurve.csv`)

| Survey | Year | MJD | Frames | W1 (mag) | W2 (mag) | W1 − W2 |
|---|---|---|---|---|---|---|
| AllWISE | 2010.140 | 55245.0 | 24 | 14.935 ± 0.033 | 11.990 ± 0.022 | +2.945 |
| NEOWISE-R | 2014.150 | 56712.8 | 5 | 15.211 ± 0.058 | 12.127 ± 0.018 | +3.084 |
| NEOWISE-R | 2014.674 | 56904.0 | 11 | 15.133 ± 0.057 | 11.959 ± 0.013 | +3.174 |
| NEOWISE-R | 2015.134 | 57072.0 | 12 | 15.056 ± 0.074 | 11.784 ± 0.018 | +3.271 |
| NEOWISE-R | 2015.664 | 57265.8 | 11 | 14.590 ± 0.025 | 11.285 ± 0.010 | +3.305 |
| NEOWISE-R | 2016.117 | 57431.1 | 12 | 15.524 ± 0.064 | 12.131 ± 0.017 | +3.393 |
| NEOWISE-R | 2016.669 | 57632.9 | 6 | 15.912 ± 0.094 | 12.964 ± 0.053 | +2.948 |
| NEOWISE-R | 2017.122 | 57798.2 | 10 | 15.546 ± 0.059 | 12.815 ± 0.020 | +2.732 |
| NEOWISE-R | 2017.667 | 57997.2 | 5 | 15.900 ± 0.105 | 13.207 ± 0.049 | +2.693 |
| NEOWISE-R | 2018.100 | 58155.4 | 4 | 16.306 ± 0.160 | 13.316 ± 0.062 | +2.990 |
| NEOWISE-R | 2021.098 | 59250.7 | 3 | 16.184 ± 0.180 | 13.307 ± 0.060 | +2.877 |
| NEOWISE-R | 2021.671 | 59459.7 | 6 | 15.269 ± 0.059 | 12.357 ± 0.022 | +2.912 |
| NEOWISE-R | 2022.668 | 59823.9 | 7 | 16.055 ± 0.099 | 12.715 ± 0.033 | +3.340 |
| NEOWISE-R | 2023.664 | 60187.7 | 4 | 16.110 ± 0.140 | 13.533 ± 0.070 | +2.577 |

## Inferred

- **Deeply embedded Class 0/I fading protostar with cold CO freeze-out envelope:** The extraordinarily steep rising `3.4–22 um` SED (`α = +2.327`, `W4 = 4.201`), complete extinction below `3.5 um` (undetected in Gaia, PS1, 2MASS, and SPHEREx `1.6–3.4 um`), saturated solid `4.27 um` CO2 ice absorption (`tau > 1.05`), and `4.67 um` solid CO ice absorption (`tau = 0.98`) point to an extremely young, cold, dense Class 0/I protostellar core undergoing a major multi-year accretion decay or deep circumstellar dust-obscuration event (`2015–2026`).
- **Alternative interpretations evaluated:**
  - *Dust-obscured AGN / ULIRG:* Ruled out by the Galactic-plane location (`l = 148.2365°`, `b = 0.1564°`), zero radio/X-ray/gamma counterparts, and saturated rest-frame (`z = 0`) solid `4.27 um` CO2 and `4.67 um` CO interstellar ice bands.
  - *Dusty carbon / OH-IR AGB star:* Disfavored by the extraordinarily steep Class 0/I `W1–W4` SED (`α = +2.327`), non-periodic secular multi-year fading (`2015–2026`), and saturated solid CO2 + CO ice absorption typical of dense cold protostellar envelopes.
  - *Instrumental or blend artifact:* Ruled out by `0.068"` unWISE bright centroid lock, `0.89"` native SPHEREx `6.15"/px` Level-2 centroid at `4.7–5.0 um`, complete optical/2MASS isolation, `<= 0.220 mag` local NEOWISE-R neighbor controls, and `p = 0.0` shuffled-epoch null test.

## Confidence

High confidence (**`GREEN`** candidate). The `2.25 mag` (`7.9×`) fade and cold solid-ice bands are independently verified across AllWISE, NEOWISE-R (`104` strict frames, split-half `ΔW2 = 2.243/2.261`, `p = 0.0`), real unWISE coadds (`0.068"` centroid), and 88 native `6.15"/px` SPHEREx DR1 Level-2 frames (`24.2σ` recovery), with `0/20` (0.0%) false ice detections in our 20-star SPHEREx null control sample (median `tau_CO2 = -0.044`) and `<= 0.220 mag` across 4 local NEOWISE-R neighbor controls. Novelty verified on `2026-12-11` across SIMBAD, live AAVSO VSX API, IRSA `splices`, NED, all 25/25 VizieR catalogs, OpenAlex, web search, and live Skydex (with passing positive controls `V1647 Ori`, `SS Cyg`, `3C 273`).

## Left out

- **No far-IR / sub-mm continuum or molecular-line data yet:** Determining the bolometric temperature (`T_bol`), envelope mass, and kinematic distance to the outer Perseus-arm host cloud requires far-IR/sub-mm observations (e.g., Herschel/SCUBA-2/SMA/NOEMA).
- **`3.05 um` H2O ice depth not directly measurable:** Because the source is totally extinguished below `3.5 um` (`-0.108 ± 0.017 mJy` across `1.6–3.4 um`), the `3.05 um` H2O ice band sits below detection and solid-ice characterization relies on `4.27 um` CO2 and `4.67 um` CO.
- **Norder5 cube omitted from bundled tables:** At `W2 ~ 13.3` in its faded 2025–2026 state, the source fell below the noise floor of the coarse `14"/px` Norder5 cube; all SPHEREx metrics and plot points come from the `2.3×` finer native `6.15"/px` Level-2 images.
- **Cumulative unWISE coadds & deferred VSX submission:** Public unWISE `neo11` averages bright and faded years (`1.926×` cumulative ratio vs. `7.9×` single-visit fade). AAVSO VSX submission is intentionally deferred pending human review.

## Open questions

1. Was the 2015.66 peak (`W2 = 11.29`) the tail of an earlier FUor/EXor outburst now decaying back to a faint Class 0 quiescent baseline, or the onset of a long-duration circumstellar dust eclipse?
2. Does the source re-brighten in future mid-IR epochs (e.g., SPHEREx later releases or JWST/NEO Surveyor), and does `tau_CO` / `tau_CO2` change with luminosity?
3. What is the exact sub-mm continuum luminosity and bipolar molecular outflow velocity of this extreme `α = +2.33` Class 0/I core?

## Reproduce

Run the bundled zero-dependency Python 3 stdlib script from the repository root (no third-party packages required):

```bash
python3 findings/code/wisea-j035615-perseus-class0-fader/reproduce.py
python3 findings/code/wisea-j035615-perseus-class0-fader/reproduce.py --json
```

It reads only the five local public-archive derived files in `findings/code/wisea-j035615-perseus-class0-fader/` (`spherex_l2_spectrum.csv`, `lightcurve.csv`, `single_exposures.csv`, `controls_and_sed.json`, and `reproduce.py`) and recomputes every quoted fading amplitude, Lada slope, CO2/CO ice metric, and interactive plot point. Public archival inputs: NASA/IPAC IRSA SPHEREx DR1 (`spherex_dr1`), AllWISE (`allwise_p3as_psd`), CatWISE2020 (`catwise_2020`), NEOWISE-R Final Release (`neowiser_p1bs_psd`), unWISE coadds, Pan-STARRS1 DR2, Gaia DR3, and 2MASS PSC (accessed `2026-12-11`).

## Corrections

- **2026-12-11:** Restructured body into Skydex's 8 canonical template sections (`Evidence`, `Measured`, `Inferred`, `Confidence`, `Left out`, `Open questions`, `Reproduce`, `Corrections`) and polished `short_description` to plain English; zero changes to `reproduce.py`, CSVs, cutouts, or any measured numbers.
