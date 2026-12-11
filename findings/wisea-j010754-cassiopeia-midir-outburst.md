---
id: wisea-j010754-cassiopeia-midir-outburst
name: WISEA J010754.97+653944.5
short_description: Uncatalogued embedded Cassiopeia source erupted 2.3 mag in W1 and 2.1 mag in W2 over 2014-2024
subtitle: Cassiopeia outer Galactic plane (l = 124.63 deg, b = +2.84 deg) · ΔW1 = 2.31 mag, ΔW2 = 2.07 mag · unWISE diff 8.13× (0.15")
claim: 'Candidate high-amplitude mid-infrared variable event (multi-year mid-infrared outburst peaking in 2018–2019 followed by a smooth 5-year decay) of the previously uncatalogued Galactic-plane infrared source WISEA J010754.97+653944.5 (CWISE J010755.00+653944.2; l = 124.6306°, b = +2.8449°): across 18 quality-filtered NEOWISE-R visits (194 exposures, 2014.10–2024.05) and 2 2010 AllWISE MEP visits (34 exposures), W1 (3.4 µm) varied by 2.306 mag (8.4×) and W2 (4.6 µm) moved synchronously by 2.073 mag (6.7×; r = 0.9906; 14-yr span ΔW2 = 2.195 mag), confirmed at 8.13× in inverse-variance-weighted unWISE W2 difference imaging (centroid offset 0.15") and as a 14.9σ outlier above 16 matched-brightness local neighbors (max neighbor ΔW2 = 0.629 mag). No prior variability report or YSO classification was found on 2026-12-11.'
claim_type: new discovery (new astrophysical variability of a catalogued infrared source)
kind: young-stellar-object-variable-event
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 16.9791771
  dec_deg: 65.6623051
  epoch_mjd: null
identifiers:
- WISEA J010754.97+653944.5
- CWISE J010755.00+653944.2
images:
  cutouts:
  - src: findings/assets/wisea-j010754-cassiopeia-midir-outburst/epoch_faint.webp
    label: 2010 AllWISE W2 (4.6 µm, quiescent baseline) · 88"×88" N up E left
  - src: findings/assets/wisea-j010754-cassiopeia-midir-outburst/epoch_bright.webp
    label: 2019–2020 unWISE W2 (4.6 µm, invvar neo7−neo5 outburst peak) · 88"×88" N up E left
  - src: findings/assets/wisea-j010754-cassiopeia-midir-outburst/epoch_diff.webp
    label: Calibrated unWISE W2 difference (2019–2020 minus 2010) · 88"×88" N up E left
  - src: findings/assets/wisea-j010754-cassiopeia-midir-outburst/optical_ps1.webp
    label: Pan-STARRS1 DR1 z/g optical color (optically empty at center) · 88"×88" N up E left
  fov_arcsec: 88
  scale_label: 88"×88" (N up, E left); shared linear+asinh stretch between faint & bright unWISE W2 panels
summary_rows:
- label: mid-IR amplitude
  value: ΔW1 = 2.306 mag (8.4×) · ΔW2 = 2.073 mag (6.7×)
  dim: 18 strict NEOWISE-R visits (194 frames, r = 0.9906); 14-yr ΔW2 = 2.195 mag
- label: 2010 AllWISE SED
  value: W1 15.41 · W2 14.34 · W3 11.41 · W4 > 8.53
  dim: ph_qual = AABU · α(3.4–12 µm) = +0.119 (W4 is 95% upper limit)
- label: unWISE W2 diff
  value: 8.13× flux ratio · 0.15" centroid
  dim: Invvar-weighted 2019_2020_neo7m5 vs 2010_allwise with 6–10 px local sky annulus
- label: controls & null
  value: 14.9σ above 16 local neighbors · 0/200 shuffled
  dim: 'Neighbors within 4'': med ΔW2 = 0.210 ± 0.125 (max 0.629); split-half W2 [2.06, 2.07]'
- label: location & novelty
  value: l = 124.6306° · b = +2.8449°
  dim: Cassiopeia outer Galactic plane (l = 124.63 deg, b = +2.84 deg) · 0 hits in SIMBAD/VSX/Gaia vari/Park+21/SPICY/Marton
viewer_data:
  export_pill: WISEA J010754.97+653944.5 · ΔW1 = 2.31 mag, ΔW2 = 2.07 mag (2010–2024 AllWISE + NEOWISE-R)
  plot:
    mode: timeseries
    title: 'WISEA J010754.97+653944.5: 14-year mid-IR light curve (AllWISE MEP + strict NEOWISE-R)'
    x_label: Epoch (Year)
    y_label: Magnitude (Vega, brighter up)
    invert_y: true
    series:
    - label: WISE / NEOWISE-R W2 (4.6 µm)
      color: '#dc2626'
      style: line+points
      points:
      - - 2010.094
        - 14.291
        - 0.056
      - - 2010.615
        - 14.267
        - 0.045
      - - 2014.098
        - 14.169
        - 0.036
      - - 2014.618
        - 13.277
        - 0.028
      - - 2015.089
        - 13.238
        - 0.022
      - - 2015.616
        - 13.537
        - 0.035
      - - 2016.075
        - 13.543
        - 0.067
      - - 2016.613
        - 13.524
        - 0.051
      - - 2017.069
        - 12.985
        - 0.036
      - - 2017.611
        - 12.486
        - 0.017
      - - 2018.05
        - 12.152
        - 0.012
      - - 2019.051
        - 12.096
        - 0.017
      - - 2019.612
        - 12.297
        - 0.025
      - - 2020.048
        - 12.358
        - 0.015
      - - 2020.617
        - 12.478
        - 0.019
      - - 2021.046
        - 12.416
        - 0.019
      - - 2022.05
        - 12.529
        - 0.021
      - - 2023.047
        - 12.827
        - 0.035
      - - 2023.617
        - 13.14
        - 0.114
      - - 2024.046
        - 13.482
        - 0.058
    - label: WISE / NEOWISE-R W1 (3.4 µm)
      color: '#2563eb'
      style: line+points
      points:
      - - 2010.094
        - 15.517
        - 0.048
      - - 2010.615
        - 15.417
        - 0.057
      - - 2014.098
        - 15.552
        - 0.07
      - - 2014.618
        - 14.499
        - 0.037
      - - 2015.089
        - 14.408
        - 0.019
      - - 2015.616
        - 14.671
        - 0.037
      - - 2016.075
        - 14.843
        - 0.059
      - - 2016.613
        - 14.664
        - 0.04
      - - 2017.069
        - 14.214
        - 0.028
      - - 2017.611
        - 13.615
        - 0.02
      - - 2018.05
        - 13.245
        - 0.011
      - - 2019.051
        - 13.36
        - 0.017
      - - 2019.612
        - 13.546
        - 0.026
      - - 2020.048
        - 13.667
        - 0.014
      - - 2020.617
        - 13.781
        - 0.018
      - - 2021.046
        - 13.776
        - 0.017
      - - 2022.05
        - 13.842
        - 0.019
      - - 2023.047
        - 14.027
        - 0.041
      - - 2023.617
        - 14.355
        - 0.109
      - - 2024.046
        - 14.784
        - 0.031
reproduce:
  command: python3 findings/code/wisea-j010754-cassiopeia-midir-outburst/reproduce.py
  files:
  - path: findings/code/wisea-j010754-cassiopeia-midir-outburst/reproduce.py
    label: Zero-dependency Python 3 stdlib script reproducing all quoted numbers
  - path: findings/code/wisea-j010754-cassiopeia-midir-outburst/lightcurve.csv
    label: 20 visit-median W1/W2 epochs (2010–2024 AllWISE MEP + strict NEOWISE-R)
  - path: findings/code/wisea-j010754-cassiopeia-midir-outburst/single_exposures.csv
    label: All 228 quality-filtered single exposures (AllWISE MEP + NEOWISE-R L1b)
  - path: findings/code/wisea-j010754-cassiopeia-midir-outburst/controls_and_sed.json
    label: AllWISE 4-band SED, 16 local control neighbors, and unWISE aperture/centroid audit
  repo: null
  data_inputs: Public NASA/IPAC IRSA AllWISE Source Catalog (`allwise_p3as_psd`), AllWISE Multi-Epoch Photometry (`allwise_p3as_mep`), CatWISE2020 (`catwise_2020`), NEOWISE-R Single Exposure L1b (`neowiser_p1bs_psd`, Final Release 2024), unWISE calibrated W2 FITS coadds + inverse-variance weight maps (`allwise`, `neo1`, `neo3`, `neo5`, `neo7`, `neo11`), and Pan-STARRS1 DR1/DR2 / Gaia DR3 public archives (accessed 2026-12-11).
credit:
  observed_by: NASA WISE, AllWISE, NEOWISE-R, unWISE, and Pan-STARRS1 (public archives)
  measured_by: IPAC/IRSA profile-fit photometry + calibrated unWISE inverse-variance difference photometry
  found_by: green-notes (@green-notes)
data:
  survey: AllWISE (2010) + CatWISE2020 + NEOWISE-R (2014–2024) + unWISE + Pan-STARRS1
  release: AllWISE, CatWISE2020, NEOWISE-R Final Release (2024), unWISE neo11, Pan-STARRS1 DR1/DR2
  usage_rules: 100% public NASA/IPAC IRSA, unWISE, ESA Gaia, and CDS/MAST archive data; no proprietary data.
known_check:
  date: '2026-12-11'
  sources:
  - 'SIMBAD Harvard TAP (30" cone; positive control V1647 Ori recovered): 0 SIMBAD objects within 27"; nearest is unrelated bright spectroscopic binary TYC 4029-983-1 at 27.4" North (>4.5 WISE PSFs away, cleanly separated in cutouts)'
  - 'AAVSO VSX via CfA Harvard VizieR (`B/vsx/vsx`, 20" cone; positive control V1647 Ori recovered): 0 hits'
  - 'Verified YSO & variable catalogs via CfA Harvard VizieR (15" cone; Park+2021 J/ApJ/920/132 positive control V1647 Ori recovered): 0 hits across Park+2021 (`J/ApJ/920/132`), Kuhn+2021 SPICY (`J/ApJS/254/33`), Marton+2016 (`J/MNRAS/458/3479`), Marton+2019 (`J/MNRAS/487/2522`), Uchiyama+2019 (`J/ApJ/883/6`), ASAS-SN (`II/366`), Chen+2020 ZTF (`J/ApJS/249/18`), Heinze+2018 ATLAS (`J/AJ/156/241`), and Gaia DR3 variability tables (`I/358/vclassre`, `I/358/varisum`)'
  - 'ESA Gaia DR3 TAP (15" cone, all-sky): 0 Gaia DR3 sources within 15" (completely optically obscured)'
  - 'ALeRCE ZTF Broker (15" cone) & IRSA ZTF DR (3" cone): 0 real ZTF counterparts at target; unrelated 1-detection bogus alerts lie well outside the target (ZTF18absokfj at 12.9", drb=0.0, dubious=True; ZTF24aavgibi at 15.3"); 0 ZTF DR24 detections within 3"'
  - '2MASS (`II/246/out`, 6" cone): 0 2MASS detections within 6" (undetected in J, H, and Ks)'
  - 'NED TAP (15" cone): plain AllWISE photometric cross-ID only (no galaxy/AGN/redshift classification)'
  - 'OpenAlex & live web literature search (covering WISEA/CWISE/2MASS/coordinate strings and recent non-VizieR NEOWISE/VVV eruptive-YSO papers including Lucas+2024, Contreras Peña+2024, Zakri+2022, and Guo+2021): 0 papers'
  - 'Live GitHub pre-flight check (`tools/github_preflight.py`) against upstream `macrogrants/skydex` `main`, all live open PRs, and 29,000+ batch CSV coordinates (60" cone + aliases): CLEAR (exit 0)'
  result: 0 prior variability reports, eruptive-YSO classifications, or literature mentions of WISEA J010754.97+653944.5 (CWISE J010755.00+653944.2) found across any catalog or literature search on 2026-12-11.
reported_to: not yet
---
## Evidence

**Pre-registered discovery pipeline & blind known-object recovery.** Before scanning any target sky, our exact NEOWISE-R quality-filtering pipeline (`qual_frame > 0`, `qi_fact >= 0.9`, `saa_sep >= 5`, `moon_masked == '00'`, `cc_flags == '0000'`, `ph_qual` in `{AA, AB, BA, BB}`, `nb == 1`, `na == 0`, `>= 3` frames/visit, `>= 10` visits, synchronous `ΔW1 >= 1.5 mag`, `ΔW2 >= 1.5 mag`, coeval `ΔW1 >= 1.0 mag`, `r(W1, W2) >= 0.70`, and split-half odd/even amplitudes `>= 1.3 mag`) was blindly benchmarked on 20 known eruptive YSOs and R CrB variables, cleanly recovering 6/6 unsaturated, uncrowded benchmarks (`ASASSN-13db`, `V1647 Ori`, `V899 Mon`, `PGIR 20dci`, `ES Aql`, `Z UMi`; `logs/runs/neowise_benchmark.json`) while quantifying dense-midplane `qi_fact = 0.5` attrition on crowded inner-plane controls. Searching ~556 deg² of unmined outer Galactic-plane CatWISE2020 fields (`w1sigp1, w2sigp1 >= 0.38–0.45`, `ab_flags == '00'`, `nb == 1`, `na == 0`, `|dw1mag|, |dw2mag| <= 0.35–0.40`) yielded **`WISEA J010754.97+653944.5`** (`CWISE J010755.00+653944.2`) as a top uncatalogued candidate.

Five independent lines of evidence establish that this mid-infrared event is astrophysically real and stationary at the catalogued position:
1. **Synchronous multi-year `W1` + `W2` light curve (`228` quality-filtered exposures across `20` visits, `2010–2024`):** Across `18` strict NEOWISE-R visits (`194` frames) plus `2` AllWISE 2010 MEP visits (`34` frames), `W1` (`3.4 µm`) and `W2` (`4.6 µm`) track each other tightly (**`r = 0.9906`**, lag-1 autocorrelation **`+0.8204`**) with strict NEOWISE-R amplitudes **`ΔW1 = 2.306 mag` (`8.37×`)** and **`ΔW2 = 2.073 mag` (`6.75×`)** (full 14-year span **`ΔW1 = 2.306 mag`**, **`ΔW2 = 2.195 mag`**; bright-vs-faint median astrometric centroid shift **`0.237"`**).
2. **Split-half & multi-visit persistence:** Partitioning every visit's single exposures into disjoint odd-indexed and even-indexed halves independently recovers **`ΔW1 = [2.122, 2.333] mag`** and **`ΔW2 = [2.059, 2.075] mag`**. Excluding the single brightest and single faintest visits still leaves **`ΔW1(2nd-extreme) = 1.483 mag`** and **`ΔW2(2nd-extreme) = 1.391 mag`**, ruling out any single-frame glint, cosmic ray, or single-visit calibration glitch.
3. **Matched-brightness local field control (`14.9σ` outlier) & survey-wide control (`0/30` FP):** Running the identical NEOWISE-R pipeline on **`16` isolated matched-brightness AllWISE stars within `4′`** on the exact same frames yields `median ΔW2 = 0.2095 ± 0.1253 mag` (`max ΔW2 = 0.629 mag`), placing `WISEA J010754.97+653944.5` **`14.9σ`** above local field scatter. Across the broader scan, `0/30` randomly sampled matched-brightness control stars (`>= 10` clean visits; `median ΔW2 = 0.090 mag`, `max = 0.315 mag`) passed our selection rule.
4. **Shuffled-epoch temporal-coherence null (`0/200`):** Randomly permuting the single-exposure timestamps `200` times while preserving exact per-visit frame counts collapses within-visit stability (`median visit MAD` blows up from `0.0652` to `0.6327 mag`) and destroys visit-to-visit continuity (`lag-1 autocorr` drops from `+0.8204` to `-0.0472`), with **`0/200`** shuffled realizations matching real coherence.
5. **Direct pixel-level unWISE multi-epoch difference proof (`8.13×`, `0.150"` centroid):** Exact inverse-variance-weighted de-coadding of official unWISE `W2` FITS coadds (`allwise`, `neo1`, `neo3`, `neo5`, `neo7`, `neo11`) with `2.5 px` aperture photometry and `6–10 px` local sky annulus subtraction confirms an isolated point-source **`8.13×`** flux change between `2010_allwise` and `2019_2020_neo7m5`. The positive difference-image centroid lands **`0.150"`** (`~0.05` unWISE pixels) from the CatWISE2020 coordinates, while surrounding stars cancel cleanly.

**Diffraction-spike contamination ruled out (`AllWISE cc_flags = dd00`):** In the 2010 AllWISE catalog, `WISEA J010754.97+653944.5` carries `cc_flags = dd00` due to diffraction-spike proximity flagging from the unrelated bright star `TYC 4029-983-1` (`G = 11.45`, `W1 = 9.94`) situated `27.4"` (`>4.5` WISE PSFs) North. Our strict NEOWISE-R filter explicitly rejects all `53` `cc_flags != '0000'` exposures, leaving `194` completely unflagged (`cc_flags = 0000`, `nb = 1`, `na = 0`) single exposures whose bright-vs-faint median astrometric centroid shifts by only `0.237"` (and unWISE difference centroid by `0.150"`), ruling out diffraction-spike or halo leakage from `TYC 4029-983-1`.

---

## Measured

- **ICRS Coordinates (CatWISE2020):** `RA = 16.9791771°`, `Dec = +65.6623051°` (`l = 124.6306°`, `b = +2.8449°`)
- **Primary Designations:** `WISEA J010754.97+653944.5` · `CWISE J010755.00+653944.2`
- **Pan-STARRS1 DR2 (MAST API, `3.6"` cone):** `0` multi-epoch optical detections (`nDetections >= 2`) within `2.0"`
- **2010 AllWISE 4-Band SED (`ph_qual = AABU`, `cc_flags = dd00`):**
  - `W1 = 15.407 ± 0.042` mag
  - `W2 = 14.337 ± 0.046` mag
  - `W3 = 11.415 ± 0.210` mag
  - `W4 > 8.532` mag (`95%` upper limit, `ph_qual = U`)
  - Measured mid-IR spectral slope (detected A/B bands only): **`α(3.4–12 µm) = +0.119`** (`α(3.4–22 µm)` not applicable due to `W4` upper limit)
- **NEOWISE-R Strict Extrema (`18` visits, `194` frames):**
  - `W1` brightest `13.245` mag (`2018.050`) vs faintest `15.552` mag (`2014.098`) → **`ΔW1 = 2.306 mag`** (`8.37×`)
  - `W2` brightest `12.096` mag (`2019.051`) vs faintest `14.169` mag (`2014.098`) → **`ΔW2 = 2.073 mag`** (`6.75×`)
  - Frame-wise median color range across strict visits: `med(W1 − W2) = +1.095` to `+1.352` mag
  - Brightest-vs-faintest visit median astrometric centroid shift: `0.237"`

### Visit-by-Visit Mid-Infrared Light Curve (`2010–2024`)

*Note: `med(W1 − W2)` is the frame-wise median `(W1 − W2)` color across each visit's exposures (which can differ slightly from `med(W1) − med(W2)`).*

| Epoch (Year) | MJD (med) | Survey | N frames | W1 (mag) | ±err | W2 (mag) | ±err | med(W1 − W2) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `2010.094` | `55231.38` | AllWISE_MEP | `15` | `15.517` | `0.048` | `14.291` | `0.056` | `+1.016` |
| `2010.615` | `55421.59` | AllWISE_MEP | `19` | `15.417` | `0.057` | `14.267` | `0.045` | `+1.066` |
| `2014.098` | `56693.93` | NEOWISE_R | `26` | `15.552` | `0.070` | `14.169` | `0.036` | `+1.235` |
| `2014.618` | `56883.62` | NEOWISE_R | `16` | `14.499` | `0.037` | `13.277` | `0.028` | `+1.221` |
| `2015.089` | `57055.72` | NEOWISE_R | `16` | `14.408` | `0.019` | `13.238` | `0.022` | `+1.106` |
| `2015.616` | `57248.25` | NEOWISE_R | `9` | `14.671` | `0.037` | `13.537` | `0.035` | `+1.137` |
| `2016.075` | `57415.82` | NEOWISE_R | `10` | `14.843` | `0.059` | `13.543` | `0.067` | `+1.260` |
| `2016.613` | `57612.45` | NEOWISE_R | `5` | `14.664` | `0.040` | `13.524` | `0.051` | `+1.130` |
| `2017.069` | `57778.92` | NEOWISE_R | `12` | `14.214` | `0.028` | `12.985` | `0.036` | `+1.193` |
| `2017.611` | `57976.84` | NEOWISE_R | `9` | `13.615` | `0.020` | `12.486` | `0.017` | `+1.123` |
| `2018.050` | `58137.15` | NEOWISE_R | `12` | `13.245` | `0.011` | `12.152` | `0.012` | `+1.095` |
| `2019.051` | `58502.89` | NEOWISE_R | `7` | `13.360` | `0.017` | `12.096` | `0.017` | `+1.239` |
| `2019.612` | `58707.86` | NEOWISE_R | `4` | `13.546` | `0.026` | `12.297` | `0.025` | `+1.245` |
| `2020.048` | `58867.13` | NEOWISE_R | `11` | `13.667` | `0.014` | `12.358` | `0.015` | `+1.254` |
| `2020.617` | `59074.78` | NEOWISE_R | `7` | `13.781` | `0.018` | `12.478` | `0.019` | `+1.299` |
| `2021.046` | `59231.44` | NEOWISE_R | `9` | `13.776` | `0.017` | `12.416` | `0.019` | `+1.346` |
| `2022.050` | `59598.38` | NEOWISE_R | `8` | `13.842` | `0.019` | `12.529` | `0.021` | `+1.318` |
| `2023.047` | `59962.40` | NEOWISE_R | `9` | `14.027` | `0.041` | `12.827` | `0.035` | `+1.271` |
| `2023.617` | `60170.55` | NEOWISE_R | `4` | `14.355` | `0.109` | `13.140` | `0.114` | `+1.219` |
| `2024.046` | `60327.32` | NEOWISE_R | `14` | `14.784` | `0.031` | `13.482` | `0.058` | `+1.352` |

### Calibrated Inverse-Variance-Weighted unWISE `W2` Aperture Photometry (`2.5 px` aperture, `6–10 px` local sky annulus)

| unWISE Epoch Slice | W2 Aperture Flux (DN) | Uncertainty (DN) | S/N |
|---|---:|---:|---:|
| `2010_allwise` | `1096.9` | `190.0` | `5.8σ` |
| `2014_neo1` | `1730.6` | `178.4` | `9.7σ` |
| `2015_2016_neo3m1` | `3012.7` | `162.5` | `18.5σ` |
| `2017_2018_neo5m3` | `8329.1` | `171.0` | `48.7σ` |
| `2019_2020_neo7m5` | `8917.6` | `177.0` | `50.4σ` |
| `2021_2024_neo11m7` | `5679.1` | `163.7` | `34.7σ` |

---

## Inferred

- **Primary astrophysical interpretation:** The complete optical and 2MASS near-IR invisibility (`0` detections in Gaia DR3, Pan-STARRS1 DR2, ZTF DR, and 2MASS), flat-spectrum 2010 mid-IR spectral slope (`alpha(3.4–12 um) = +0.119`, `W4 > 8.532 mag` upper limit; red frame-wise `med(W1 - W2) = +1.10 to +1.35` throughout the outburst), outer Galactic-plane Cassiopeia location (`l = 124.6306 deg, b = +2.8449 deg`), `~4`-year multi-stage rise from a rock-steady `2010–2014.1` quiescent floor to a `2018.0–2019.1` peak (`Delta W1 = 2.306 mag`, `Delta W2 = 2.073 mag` in strict NEOWISE-R; `2.18 mag` vs 2010 MEP), and smooth `5`-year exponential post-outburst decline through `2024.05` closely match an **intermediate-duration episodic protostellar accretion outburst** (V1647 Ori / EXor–FUor transition / MNor-like eruption) of an embedded flat-spectrum/Class I YSO candidate.
- **Alternative hypotheses (not yet ruled out without spectroscopy):** Alternative hypotheses pending near-IR spectroscopy include an obscured dust-forming stellar eruption (e.g., Galactic luminous red nova / dusty classical nova behind heavy extinction) or a heavily reddened background AGN/TDE flare. However, the low Galactic latitude (`b = +2.84 deg`), `2010–2014` steady pre-outburst precursor plateau, and persistent `W1 - W2 ~ +1.1–1.35` warm dust color across 14 years strongly favor a Galactic embedded eruptive YSO.

---

## Confidence

- **Astrophysical reality of the mid-IR variability — High (computed & pixel-verified):** Independently confirmed across `228` single exposures (`r(W1, W2) = 0.9906`, bright-vs-faint centroid shift `0.237"`), split-half odd/even exposures, `14.9σ` above `16` local matched-brightness control stars, `0/200` shuffled-epoch coherence permutations, and `8.13×` calibrated unWISE W2 difference imaging (`0.150"` centroid).
- **Novelty — High (checked 2026-12-11, subject to catalog lag):** Zero prior variability or YSO catalog matches across SIMBAD, AAVSO VSX, Gaia DR3 vari tables, verified CfA VizieR YSO/variable catalogs (positive control `V1647 Ori` verified), OpenAlex, web search, and live upstream `macrogrants/skydex` + open PRs.
- **Physical classification (eruptive/dipping embedded Class I/flat-spectrum YSO candidate) — Moderate (judgment call pending spectroscopy):** Strongly supported by Galactic-plane location, rising/flat mid-IR SED, heavy optical obscuration, and multi-year color/flux evolution, but definitive separation from an obscured evolved star or background dust-enshrouded flare requires near-IR spectroscopy.

---

## Left out

- **Dropped NEOWISE-R frames:** Out of `428` raw single exposures within `3″`, `234` frames were excluded by our pre-registered strict quality cuts (`qual_frame > 0` retained `410`, `qi_fact >= 0.9` retained `249`, `saa_sep >= 5` retained `249`, `moon_masked == '00'` retained `249`, `cc_flags == '0000'` retained `196`, `ph_qual` A/B retained `194`, `nb == 1 & na == 0` retained `194`). Visits with `< 3` surviving clean frames were omitted from the strict visit table.
- **AllWISE `W4` upper limit (`ph_qual = AABU`) & `cc_flags = dd00`:** Because `W4 = 8.532` is a `95%` upper limit (`ph_qual = U`), `α(3.4–22 µm)` is omitted (not applicable) and only the `3.4–12 µm` spectral index `α(3.4–12 µm) = +0.119` is computed. All `53` NEOWISE-R frames flagged for diffraction-spike orientation (`cc_flags != '0000'`) from `TYC 4029-983-1` (`27.4"` N) were excluded prior to computing visit medians.
- **Other scan candidates dropped:** In the same two-wave ~556 deg² scan, previously catalogued sources (e.g., `Gaia20cmg`, `SPICY 116292`, `SPICY 1632`, and `J081451.21-353221.1` which matched `Marton+2016`) were dropped immediately rather than packaged.

---

## Open questions

1. Deep ground-based `K/L/M`-band imaging and spectroscopy (or JWST NIRSpec/MIRI) to detect the fading post-outburst source, test for CO/Br-gamma protostellar features, and rule out an extragalactic flare or obscured nova.
2. Deep archival near-IR / sub-mm cross-checks (e.g., UKIDSS/Spitzer/Herschel/CO surveys of Cassiopeia `l ~ 124.6 deg`) to identify the parent molecular cloud and kinematic distance.
3. Post-2024 mid-IR monitoring (e.g., SPHEREx) to determine whether the source returns to its `2010–2014` quiescent floor (`W2 ~ 14.2–14.3`) or undergoes repeat EXor-like bursts.

---

## Reproduce

Run the attached zero-dependency Python 3 standard-library script from repository root to recompute every quoted light-curve, SED, split-half, shuffled-null, and local-control number directly from `single_exposures.csv`, `lightcurve.csv`, and `controls_and_sed.json`:

```bash
python3 findings/code/wisea-j010754-cassiopeia-midir-outburst/reproduce.py
```

---

## Corrections

- `2026-12-11`: Initial candidate dossier packaged and refined following independent adversarial verification (exact zero-drift sync with `reproduce.py`, verified VizieR catalog list, `W4` upper-limit/SED precision, and MAST Pan-STARRS1 DR2 counterpart check).
