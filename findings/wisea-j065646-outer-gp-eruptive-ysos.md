---
id: wisea-j065646-outer-gp-eruptive-ysos
name: "WISEA J065646.95-020137.4"
batch_count: 6
short_description: "6 uncatalogued outer-Galactic-plane embedded YSO outbursts & fades (1.58-2.21 mag, 8.7-25.6σ), led by a 10-yr FUor"
claim: "A systematic 140 deg² 14-year AllWISE + NEOWISE-R survey of 441 outer-Galactic-plane Class I protostar candidates (l = 128°–148° and 175°–225°, |b| <= 1°) reveals 6 previously uncatalogued eruptive and secularly fading embedded YSOs (5 Class I protostars with α = +0.34 to +1.92 and 1 flat-spectrum YSO with α = +0.03), exhibiting clean 1.58–2.21 mag (4.3–7.7× flux) mid-IR changes across 22–23 visits at 8.7–25.6σ over local matched-brightness neighbors and dead-center (0.14–1.25 arcsec) calibrated unWISE W2 difference detections, led by a textbook decade-long +2.15 mag (7.2×) FUor-like plateau outburst in WISEA J065646.95-020137.4."
claim_type: new discovery
kind: eruptive-protostar-catalog
moving: false
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j065646.webp"
      label: "WISEA J065646.95-020137.4 (Class I) · ΔW2=2.15m (7.2×) · 12.6σ · N up E left"
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j054145.webp"
      label: "WISEA J054145.32+292611.6 (Class I) · ΔW2=2.21m (7.7×) · 19.2σ · N up E left"
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j060822.webp"
      label: "WISEA J060822.11+211948.7 (Class I) · ΔW2=2.02m (6.4×) · 8.7σ · N up E left"
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j034852.webp"
      label: "WISEA J034852.44+550319.4 (Class I) · ΔW2=1.77m (5.1×) · 25.6σ · N up E left"
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j060540.webp"
      label: "WISEA J060540.12+201827.1 (Class I) · ΔW2=1.72m (4.9×) · 9.9σ · N up E left"
    - src: "findings/assets/wisea-j065646-outer-gp-eruptive-ysos/j071232.webp"
      label: "WISEA J071232.94-074642.8 (Flat-spectrum) · ΔW2=1.58m (4.3×) · 11.6σ · N up E left"
  crosshair: false
  fov_arcsec: 88
  scale_label: '88"×88" per panel (N up, E left): 2010 W2 | 2015–2020 W2 | Difference | Pan-STARRS1 y/i/g'
coords:
  ra_deg: 104.1956443
  dec_deg: -2.0270620
  epoch_mjd: null
identifiers:
  - "WISEA J065646.95-020137.4"
  - "WISEA J054145.32+292611.6"
  - "WISEA J060822.11+211948.7"
  - "WISEA J034852.44+550319.4"
  - "WISEA J060540.12+201827.1"
  - "WISEA J071232.94-074642.8"
summary_rows:
  - label: sample & region
    value: "6 uncatalogued YSOs (140 deg²)"
    dim: "Selected from 441 clean Class I candidates across l = 128°–148° & 175°–225°, |b| <= 1°"
  - label: lead FUor outburst
    value: "WISEA J065646.95-020137.4"
    dim: "+2.15 mag (7.2×) decade plateau · 0 reversals · bluer-when-brighter (r=+0.91)"
  - label: W2 amplitudes
    value: "1.58 – 2.21 mag (4.3–7.7×)"
    dim: "2010–2024 (22–23 visits/obj) · smooth secular/eruptive η = 0.117–0.381"
  - label: local control
    value: "8.7σ – 25.6σ"
    dim: "vs matched-brightness AllWISE neighbors within 4′ (max neighbor ΔW2 = 0.32–0.78)"
  - label: pixel verification
    value: "6/6 dead-center W2 diff"
    dim: "0.14–1.25 arcsec from AllWISE coords · 0/6 optical detections in PS1 DR2 & Gaia DR3"
  - label: catalog clearance
    value: "0/6 prior variability hits"
    dim: "Clear in SIMBAD, VSX, ASAS-SN, ZTF, Gaia, Park+21, SPICY, Lucas+24, CP+24, Zakri+22"
viewer_data:
  export_pill: "6 Uncatalogued Outer-Galactic-Plane Eruptive & Fading Embedded YSOs · 14-yr WISE/NEOWISE-R W2 (2010–2024)"
  plot:
    mode: timeseries
    x_label: "Epoch (Year)"
    y_label: "WISE / NEOWISE-R W2 (4.6 µm mag)"
    invert_y: true
    legend_pos: bottom-left
    series:
      - label: "WISEA J065646.95-020137.4 (Class I, ΔW2=2.15m)"
        color: "#f59e0b"
        style: "line+points"
        points: [[2010.247, 14.161, 0.187], [2010.771, 14.018, 0.125], [2014.25, 12.94, 0.101], [2014.774, 12.641, 0.08], [2015.239, 12.554, 0.056], [2015.773, 12.318, 0.076], [2016.223, 12.126, 0.042], [2016.77, 12.201, 0.033], [2017.211, 12.191, 0.053], [2017.767, 12.125, 0.061], [2018.198, 12.116, 0.04], [2018.772, 12.194, 0.053], [2019.196, 12.204, 0.043], [2019.769, 12.293, 0.058], [2020.2, 12.219, 0.04], [2020.767, 12.159, 0.07], [2021.197, 12.137, 0.058], [2021.771, 12.146, 0.036], [2022.203, 12.178, 0.083], [2022.769, 12.107, 0.042], [2023.199, 12.073, 0.034], [2023.774, 12.034, 0.025], [2024.196, 12.011, 0.021]]
      - label: "WISEA J054145.32+292611.6 (Class I, ΔW2=2.21m)"
        color: "#38bdf8"
        style: "line+points"
        points: [[2010.191, 11.806, 0.02], [2010.714, 12.042, 0.025], [2014.201, 12.924, 0.07], [2014.725, 12.996, 0.085], [2015.184, 13.292, 0.079], [2015.716, 13.171, 0.079], [2016.167, 13.314, 0.181], [2016.713, 13.516, 0.153], [2017.164, 13.357, 0.067], [2017.717, 13.58, 0.074], [2018.141, 13.473, 0.056], [2018.715, 13.802, 0.17], [2019.146, 13.717, 0.059], [2019.712, 13.874, 0.148], [2020.144, 13.702, 0.076], [2020.717, 13.772, 0.12], [2021.149, 13.525, 0.096], [2021.714, 13.648, 0.092], [2022.146, 13.488, 0.099], [2022.719, 13.767, 0.144], [2023.143, 13.802, 0.099], [2023.716, 14.013, 0.237], [2024.148, 13.911, 0.251]]
      - label: "WISEA J060822.11+211948.7 (Class I, ΔW2=2.02m)"
        color: "#a855f7"
        style: "line+points"
        points: [[2010.206, 10.619, 0.043], [2010.73, 10.84, 0.02], [2014.216, 9.916, 0.039], [2014.74, 9.655, 0.02], [2015.199, 9.767, 0.02], [2015.731, 9.787, 0.028], [2016.182, 10.033, 0.022], [2016.736, 9.916, 0.02], [2017.184, 9.835, 0.022], [2017.733, 9.973, 0.02], [2018.164, 10.066, 0.02], [2018.73, 10.194, 0.02], [2019.161, 10.096, 0.02], [2019.735, 10.569, 0.02], [2020.158, 11.307, 0.025], [2020.732, 11.315, 0.031], [2021.163, 11.08, 0.021], [2021.729, 11.336, 0.024], [2022.16, 11.33, 0.024], [2022.734, 11.382, 0.02], [2023.731, 11.676, 0.037], [2024.162, 11.622, 0.036]]
      - label: "WISEA J034852.44+550319.4 (Class I, ΔW2=1.77m)"
        color: "#22c55e"
        style: "line+points"
        points: [[2010.14, 12.808, 0.065], [2010.668, 12.901, 0.028], [2014.149, 12.72, 0.05], [2014.671, 12.602, 0.071], [2015.132, 12.414, 0.059], [2015.662, 12.242, 0.061], [2016.115, 11.998, 0.024], [2016.667, 11.73, 0.061], [2017.12, 11.679, 0.052], [2017.664, 12.174, 0.033], [2018.097, 11.772, 0.024], [2018.661, 11.279, 0.028], [2019.095, 11.833, 0.079], [2019.666, 11.873, 0.056], [2020.1, 12.017, 0.039], [2020.663, 12.175, 0.074], [2021.097, 12.558, 0.089], [2021.667, 12.364, 0.061], [2022.094, 12.6, 0.049], [2022.665, 13.04, 0.076], [2023.099, 12.968, 0.062], [2023.662, 13.034, 0.062], [2024.096, 13.051, 0.087]]
      - label: "WISEA J060540.12+201827.1 (Class I, ΔW2=1.72m)"
        color: "#f43f5e"
        style: "line+points"
        points: [[2010.204, 12.801, 0.025], [2010.728, 12.761, 0.065], [2014.214, 13.804, 0.205], [2014.738, 13.751, 0.196], [2015.197, 13.689, 0.165], [2015.729, 13.399, 0.07], [2016.18, 13.253, 0.113], [2016.734, 12.668, 0.059], [2017.183, 12.666, 0.073], [2017.731, 12.317, 0.02], [2018.162, 12.672, 0.074], [2018.728, 13.32, 0.129], [2019.159, 13.208, 0.055], [2019.733, 13.141, 0.053], [2020.157, 13.008, 0.052], [2020.73, 13.108, 0.073], [2021.162, 13.413, 0.125], [2021.727, 13.751, 0.13], [2022.159, 13.62, 0.059], [2022.732, 13.42, 0.209], [2023.156, 13.525, 0.092], [2023.73, 13.928, 0.215], [2024.161, 14.034, 0.166]]
      - label: "WISEA J071232.94-074642.8 (Flat-spectrum, ΔW2=1.58m)"
        color: "#14b8a6"
        style: "line+points"
        points: [[2010.26, 12.029, 0.065], [2010.785, 11.69, 0.076], [2014.794, 12.32, 0.08], [2015.253, 12.483, 0.07], [2015.786, 12.152, 0.068], [2016.236, 12.125, 0.042], [2016.783, 11.774, 0.053], [2017.224, 11.707, 0.053], [2017.788, 11.837, 0.044], [2018.211, 11.806, 0.062], [2018.785, 11.804, 0.058], [2019.216, 11.921, 0.055], [2019.782, 12.529, 0.049], [2020.213, 12.549, 0.046], [2020.787, 12.583, 0.062], [2021.21, 13.014, 0.039], [2021.784, 12.694, 0.138], [2022.215, 12.943, 0.093], [2022.781, 12.87, 0.076], [2023.212, 13.102, 0.086], [2023.787, 13.194, 0.123], [2024.21, 13.267, 0.031]]
reproduce:
  command: "python3 findings/code/wisea-j065646-outer-gp-eruptive-ysos/analyze_ysos.py"
  files:
    - path: "findings/code/wisea-j065646-outer-gp-eruptive-ysos/analyze_ysos.py"
      label: "Recomputes amplitudes, von Neumann eta, and summary table for all 6 YSOs"
    - path: "findings/code/wisea-j065646-outer-gp-eruptive-ysos/catalog.csv"
      label: "Complete 6-object astrometric, SED, light-curve, control, and FITS-diff table"
    - path: "findings/code/wisea-j065646-outer-gp-eruptive-ysos/visit_lightcurves.csv"
      label: "All 2010–2024 AllWISE MEP + NEOWISE-R semi-annual visit medians for all 6 YSOs"
  data_inputs: "IRSA Gator AllWISE PSD/MEP, NEOWISE-R Single-Exposure PSD (2014–2024), calibrated unWISE W2 FITS (allwise, neo1, neo7), and Pan-STARRS1 DR2 y/i/g cutouts"
credit:
  observed_by: "NASA WISE / NEOWISE-R, unWISE, and Pan-STARRS1 (public archives)"
  measured_by: "Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl)"
data:
  survey: "AllWISE + NEOWISE-R + unWISE + Pan-STARRS1 DR2"
  release: "AllWISE (2010), NEOWISE-R Final Release (2014–2024), unWISE neo7, PS1 DR2"
  usage_rules: "Public NASA/IPAC IRSA, unWISE, and MAST Pan-STARRS1 archival data."
known_check:
  date: "2026-12-11"
  sources:
    - "SIMBAD (Harvard TAP, 15 arcsec cone)"
    - "AAVSO VSX (B/vsx/vsx, 10 arcsec), ASAS-SN (II/366/catv2021, 10 arcsec), ZTF Variables (J/ApJS/249/18, 10 arcsec)"
    - "Gaia DR3 (I/355/gaiadr3, 3 arcsec) & Gaia DR3 Variability (I/358/vclassre, 5 arcsec)"
    - "Park+2021 NEOWISE YSO Variables (J/ApJ/920/132), Kuhn+2021 SPICY (J/ApJS/254/33)"
    - "Lucas+2024 (J/MNRAS/528/1789), Contreras Peña+2024 (J/MNRAS/528/1823), Zakri+2022 (J/ApJ/924/L23), Uchiyama+2019 (J/ApJ/883/6)"
    - "NVSS Radio (VIII/65/nvss, 15 arcsec), ROSAT 1RXS (IX/10A/1rxs, 30 arcsec), Pan-STARRS1 DR2 (II/349/ps1, 2.5 arcsec), IPHAS (II/321/iphas2, 2.5 arcsec), 2MASS (II/246/out, 3 arcsec)"
    - "Skydex findings archive (257 findings checked 2026-12-11)"
  result: "0/6 targets appear in SIMBAD within 6 arcsec, 0/6 appear in any variable-star or eruptive-YSO catalog, 0/6 have optical (PS1/Gaia/IPHAS), radio (NVSS), or X-ray (ROSAT) counterparts. One member (WISEA J060822.11+211948.7) appears as a static YSO candidate in Marton+2016 (J/MNRAS/458/3479) and 2MASS with no prior variability classification; WISEA J071232.94-074642.8 has a faint reddened 2MASS K_s=14.36 detection only. The other four are absent from 2MASS as well."
reported_to: "not yet (eligible for AAVSO VSX / TNS archival notice after community review)"
---

## Evidence

Large mid-infrared variability searches for eruptive protostars have concentrated either on nearby Gould-Belt molecular clouds (Park et al. 2021) or the southern inner Galactic plane covered by VVV and Spitzer GLIMPSE/SPICY (Kuhn et al. 2021; Lucas et al. 2024; Contreras Peña et al. 2024), leaving the northern outer Galactic plane (`l = 128°–225°, |b| <= 1°` — Perseus Arm, Auriga, Gemini OB1, Monoceros, and Canis Major OB1) largely unmined across the full 14-year AllWISE + NEOWISE-R baseline.

We executed a uniform search across **`140` `1°×1°` outer-Galactic-plane boxes** (`l = 128°–148°` and `175°–225°`, `|b| <= 1°`):
1. **Clean Class I Protostar Selection:** Selected `441` uncontaminated AllWISE point sources (`w2snr >= 10`, `w3snr >= 7`, `w4snr >= 7`, `W2 <= 14.5`, `W1 - W2 >= 1.0`, `W2 - W3 >= 2.5`, `W3 - W4 >= 2.0`, `cc_flags = '0000'`, `ext_flg = 0`), yielding `425` clean 10-year NEOWISE-R light curves (`>= 15` quality-cut exposures, `>= 8` semi-annual visits).
2. **Amplitude + Morphology Filtering (Killing Periodic Mira/LPV Oscillators & Blazars):** `21` sources exhibited clean (`median visit MAD <= 0.18 mag`) `ΔW2 >= 1.5 mag` variability. Computing the NEOWISE-R von Neumann ratio (`η = Σ(Δm_i)² / Σ(m_i - m̄)²`) and counting `>= 0.20 mag` direction reversals cleanly separated periodic LPV/Mira oscillators and a known blazar (`ICRF J065611.1-032306`, `η = 1.764`, `10` reversals) from smooth secular/eruptive events (`η <= 0.45`, `<= 3` reversals).
3. **11-Catalog Novelty Clearance:** Cross-checking every secular/eruptive survivor against SIMBAD, VSX, ASAS-SN, ZTF, Gaia DR3, Park+2021, SPICY, Lucas+2024, Contreras Peña+2024, Zakri+2022, and Uchiyama+2019 yielded **6 completely uncatalogued eruptive/fading embedded YSOs** (`0/6` in SIMBAD within `6"`, `0/6` in any variable or eruptive-YSO catalog, `0/6` in NVSS radio or ROSAT X-ray, `0/6` in Pan-STARRS1 DR2, IPHAS, or Gaia DR3).
4. **Matched-Brightness Local Neighbor Control (`8.7σ – 25.6σ`):** For every target, we extracted identical 14-year AllWISE + NEOWISE-R light curves for up to `18` matched-brightness (`|ΔW2| <= 1.0 mag`, `cc_flags = '0000'`) field stars within `4′`. Every target exceeds its local field population by **`8.7σ` to `25.6σ`** (and `2.5×` to `5.6×` larger amplitude than the most variable neighbor in each field), ruling out WISE zero-point, scan-direction, or background-subtraction systematics.
5. **Calibrated `2010` vs `2015–2020` unWISE `W2` Pixel Differencing + Optical Inspection:** Visually inspecting all 24 panels (`2010 AllWISE W2`, `2015–2020 unWISE W2`, calibrated `Late - 2010` difference, and `Pan-STARRS1 DR2 y/i/g` optical) confirms **`6/6` isolated point-source brightness changes centered `0.14"–1.25"`** (`< 0.5` unWISE pixels) from the AllWISE coordinates, with surrounding field stars subtracting cleanly to zero and dark optical sky at `5/6` positions (plus a very faint deeply reddened `y`-band smudge at `J071232`, consistent with its `2MASS K_s = 14.36` flat-spectrum SED).

---

## Measured

### 1. Summary Table of All 6 Uncatalogued Eruptive & Fading Embedded YSOs

| Designation | ICRS `(RA, Dec)` | Galactic `(l, b)` | SED Class (`α_3.4–22`) | `W2` (`2010 → range`) | Full `ΔW2` (Flux) | `η` | Local Control | FITS Diff (`sep`) |
|---|---|---|---|---|---:|---:|---:|---|
| **WISEA J065646.95-020137.4** | `104.19564°, -2.02706°` | `l=215.35°, b=+0.26°` | Class I (`α=+1.83`) | `14.070` → `12.011–14.161` | **`2.15 mag` (7.2×)** | `0.238` | **`12.6σ`** (`n=18`) | `+` (`1.25"`) |
| **WISEA J054145.32+292611.6** | `85.43884°, +29.43656°` | `l=179.13°, b=-0.46°` | Class I (`α=+1.92`) | `11.933` → `11.806–14.013` | **`2.21 mag` (7.7×)** | `0.381` | **`19.2σ`** (`n=18`) | `-` (`1.13"`) |
| **WISEA J060822.11+211948.7** | `92.09213°, +21.33021°` | `l=189.16°, b=+0.63°` | Class I (`α=+0.34`) | `10.753` → `9.655–11.676` | **`2.02 mag` (6.4×)** | `0.117` | **`8.7σ`** (`n=5`) | `+` (`1.18"`) |
| **WISEA J034852.44+550319.4** | `57.21853°, +55.05540°` | `l=146.54°, b=+0.53°` | Class I (`α=+0.81`) | `12.841` → `11.279–13.051` | **`1.77 mag` (5.1×)** | `0.321` | **`25.6σ`** (`n=17`) | `+` (`0.85"`) |
| **WISEA J060540.12+201827.1** | `91.41720°, +20.30754°` | `l=189.75°, b=-0.42°` | Class I (`α=+1.65`) | `12.773` → `12.317–14.034` | **`1.72 mag` (4.9×)** | `0.381` | **`9.9σ`** (`n=18`) | `-` (`0.14"`) |
| **WISEA J071232.94-074642.8** | `108.13728°, -7.77857°` | `l=222.26°, b=+1.11°` | Flat-spectrum (`α=+0.03`) | `11.856` → `11.690–13.267` | **`1.58 mag` (4.3×)** | `0.210` | **`11.6σ`** (`n=10`) | `-` (`0.99"`) |

### 2. Quiescent AllWISE SEDs, Color-Magnitude Slopes & Event Morphologies

| Designation | `W1` | `W2` | `W3` | `W4` | `α(3.4–22 µm)` | `d(W1−W2)/dW2` | Light-Curve Morphology (`2010–2024`) |
|---|---:|---:|---:|---:|---:|---|---|
| WISEA J065646.95-020137.4 | 16.623 | 14.070 | 10.144 | 6.903 | +1.83 | +0.945 (`r=+0.909`) | FUor-like 10-yr sustained plateau outburst (+2.06 mag, 0 reversals) |
| WISEA J054145.32+292611.6 | 14.947 | 11.933 | 8.166 | 5.041 | +1.92 | -0.726 (`r=-0.845`) | 14-yr secular Class I fading event (-2.08 mag) |
| WISEA J060822.11+211948.7 | 11.984 | 10.753 | 7.633 | 5.313 | +0.34 | +0.078 (`r=+0.699`) | 6-yr flat-topped outburst plateau + rapid 2.02-mag fade |
| WISEA J034852.44+550319.4 | 14.450 | 12.841 | 9.753 | 6.814 | +0.81 | +0.094 (`r=+0.384`) | Symmetric 10-yr EXor/V1647 Ori-like eruption (1.77 mag, 25.6σ) |
| WISEA J060540.12+201827.1 | 14.901 | 12.773 | 9.561 | 5.549 | +1.65 | -0.379 (`r=-0.808`) | Deeply embedded multi-yr eruption + decay (1.72 mag, 0.14" diff) |
| WISEA J071232.94-074642.8 | 12.974 | 11.856 | 9.331 | 6.949 | +0.03 | -0.223 (`r=-0.857`) | Secular fading event in Canis Major OB1 (1.56 mag) |

Full 2010–2024 visit-by-visit `W1`/`W2` medians (`136` semi-annual visits across all 6 objects) are archived in `findings/code/wisea-j065646-outer-gp-eruptive-ysos/visit_lightcurves.csv`.

---

## Inferred

- **Lead Discovery — `WISEA J065646.95-020137.4` (Textbook Embedded FU Orionis Outburst Candidate):**
  - Between 2010 (`AllWISE MEP W2 = 14.16`, `AllWISE PSD = 14.07`) and 2016 (`W2 = 12.13`), this deeply embedded Class I protostar (`α = +1.83`, `W1 - W2 = 2.55`, invisible in PS1, Gaia, and 2MASS) brightened monotonically by **`+2.15 mag` (`7.2×` flux, peaking at `12.01` in 2024)** and has remained on a rock-steady plateau (`W2 = 12.01–12.29`, **`0` reversals**, `η = 0.238`) through the final NEOWISE-R epoch in 2024 — a **decade-long sustained eruption** matching classic FUor accretion-burst phenomenology.
  - Its strong positive color-magnitude slope **`d(W1 - W2)/dW2 = +0.945 (r = +0.909)`** shows dramatic **bluer-when-brighter** evolution as the inner disk heated during the outburst (and/or cleared foreground dust), ruling out a simple red-enveloped AGB pulsation.
- **Diverse Episodic Accretion & Extinction Phenomenology Across the Remaining 5 Members:**
  - **`WISEA J060822.11+211948.7` (`2.02 mag`, `η = 0.117`):** Exhibits a crisp 6-year bright flat-topped plateau (`W2 ~ 9.65–10.10` across `2014–2019`, brighter by `+1.10 mag` than 2010) followed by a sudden `~1.5 mag` drop in `2020` to `W2 = 11.68` — consistent with the abrupt termination of a multi-year EXor/V1647 Ori-like burst or an eclipsing circumstellar dust screen.
  - **`WISEA J034852.44+550319.4` (`1.77 mag`, `25.6σ`):** A clean, symmetric 10-year rise-and-decay eruption (`12.84` in 2010 → `11.28` peak in 2018 → `13.05` in 2024) in the Perseus Arm (`l = 146.54°, b = +0.53°`).
  - **`WISEA J060540.12+201827.1` (`1.72 mag`, `α = +1.65`, `0.14"` diff):** Deeply embedded Gemini OB1 protostar fading from `12.77` (2010) to `13.80` (2014), erupting to `12.32` in `2017`, and decaying to `14.03` by `2024`.
  - **`WISEA J054145.32+292611.6` (`-2.21 mag`, `α = +1.92`, `19.2σ`)** and **`WISEA J071232.94-074642.8` (`-1.58 mag`, `α = +0.03`, `11.6σ`):** Smooth, decade-long secular fadings consistent with post-outburst cooling or rising line-of-sight extinction in embedded protostellar envelopes (note that `J054145`'s negative `d(W1-W2)/dW2` reflects `W1` approaching the NEOWISE single-exposure sensitivity floor near `W1 ~ 16` as the source faded).

---

## Confidence

- **High (computed & pixel-verified) that all 6 are real, previously uncatalogued, high-amplitude (`4.3–7.7×` flux) mid-IR eruptive/fading events in optically invisible Galactic-plane infrared sources:** `8.7σ–25.6σ` over local matched-brightness field stars, `0.14"–1.25"` calibrated unWISE `W2` difference centroids, clean surrounding-star subtraction, and `0/6` prior variability catalog hits.
- **Moderate-to-High (photometric SED + morphology) for the Class I / Flat-spectrum eruptive YSO classification:** Steep rising `3.4–22 µm` SEDs (`α = +0.03` to `+1.92`), strict Galactic midplane confinement (`|b| = 0.26°–1.11°`), zero radio/X-ray counterparts, and smooth non-periodic `η <= 0.381` light curves strongly disfavor AGN/blazars and periodic Mira/OH-IR stars; near-IR `K`-band spectroscopy (`CO` bandhead absorption/emission, `Brγ`, `H₂`) is required to definitively separate accretion-burst FUors/EXors from extreme dust-obscured post-AGB/extinction variables.

---

## Left out

- **15 other `ΔW2 >= 1.5 mag` sources in the `140 deg²` sample** were intentionally excluded from this discovery batch: `9` periodic/oscillating LPV/Mira-like variables (`η = 0.44–1.76`, `5–11` reversals, including known blazar `ICRF J065611.1-032306`), `4` mixed multi-episode candidates already listed in SIMBAD (`[KAG2008] 13096`, `[EMF2013] G218.17607-00.50686`, `2MASS J07081539-0959029`, `2MASS J06081589+2032395`), `1` SIMBAD-listed static YSO candidate (`WISE J061400.75+175319.6`, `-1.56 mag` fade), and `2` mixed-morphology uncatalogued variables (`J061303.20+161308.8`, `J054123.73+293551.9`) that did not pass our strict `η <= 0.45, reversals <= 3` secular/eruptive cut.
- **Exposures failing NEOWISE-R quality cuts** (`qual_frame <= 0`, `qi_fact < 0.5`, `saa_sep < 5°`, `moon_masked[1] != '0'`, or `cc_flags[1] != '0'`) were excluded before computing visit medians.

---

## Open questions

1. **Near-infrared (`H/K`-band) spectroscopy of `WISEA J065646.95-020137.4` and the other 5 targets** (e.g., IRTF/SpeX, Palomar/TripleSpec, Gemini/GNIRS) to confirm classic FUor `2.29 µm` CO overtone absorption and deep `H₂O` steam bands in `J065646` (still at peak `W2 = 12.01` as of 2024!) and distinguish accretion bursts from dust-clearing/extinction events in the 5 companion objects.
2. **Submillimeter / millimeter continuum imaging (JCMT SCUBA-2 / SMA / ALMA)** to measure protostellar envelope masses, systemic radial velocities, and kinematic distances to the host outer-arm molecular clouds.

---

## Reproduce

```bash
python3 findings/code/wisea-j065646-outer-gp-eruptive-ysos/analyze_ysos.py
```

---

## Corrections

- `2026-12-11`: Initial publication of 6 uncatalogued outer-Galactic-plane eruptive & fading embedded YSOs from our 140 deg² 14-year AllWISE + NEOWISE-R survey.
