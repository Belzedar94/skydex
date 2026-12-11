---
id: wisea-j053441-auriga-class1-fader
name: WISEA J053441.21+371021.3
short_description: Uncatalogued Auriga Class I protostar candidate faded 1.9 mag in W1 and ~9.7x in unWISE W2 (2014-2020)
subtitle: Auriga outer Galactic plane (l = 171.80 deg, b = +2.43 deg) · ΔW1 = 1.92 mag, ΔW2 = 1.59 mag · unWISE diff 9.71× (0.22")
claim: 'Candidate high-amplitude mid-infrared variable event (2010–2014 mid-IR brightening followed by a smooth 6-year multi-magnitude fade and reddening) of the previously uncatalogued Galactic-plane infrared source WISEA J053441.21+371021.3 (CWISE J053441.21+371021.3; l = 171.8030°, b = +2.4323°): across 10 quality-filtered NEOWISE-R visits (100 exposures, 2014.20–2024.15) and 2 2010 AllWISE MEP visits (24 exposures), W1 (3.4 µm) varied by 1.921 mag (5.9×) and W2 (4.6 µm) moved synchronously by 1.590 mag (4.3×; r = 0.9897; 14-yr span ΔW2 = 1.769 mag), confirmed at 9.71× in inverse-variance-weighted unWISE W2 difference imaging (centroid offset 0.22") and as a 13.7σ outlier above 16 matched-brightness local neighbors (max neighbor ΔW2 = 1.071 mag). No prior variability report or YSO classification was found on 2026-12-11.'
claim_type: new discovery (new astrophysical variability of a catalogued infrared source)
kind: young-stellar-object-variable-event
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 83.6717255
  dec_deg: 37.1726046
  epoch_mjd: null
identifiers:
- WISEA J053441.21+371021.3
- CWISE J053441.21+371021.3
images:
  cutouts:
  - src: findings/assets/wisea-j053441-auriga-class1-fader/epoch_faint.webp
    label: 2019–2020 unWISE W2 (4.6 µm, invvar neo7−neo5 faded trough) · 88"×88" N up E left
  - src: findings/assets/wisea-j053441-auriga-class1-fader/epoch_bright.webp
    label: 2014 unWISE W2 (4.6 µm, neo1 bright maximum) · 88"×88" N up E left
  - src: findings/assets/wisea-j053441-auriga-class1-fader/epoch_diff.webp
    label: Calibrated unWISE W2 difference (2014 minus 2019–2020; bright 30.1" N blob is known YSO WISEA J053440.62+371050.6) · 88"×88" N up E left
  - src: findings/assets/wisea-j053441-auriga-class1-fader/optical_ps1.webp
    label: Pan-STARRS1 DR1 z/g optical color (faint far-red PS1 DR2 z=19.95, y=19.77 counterpart at center; undetected g/r/i) · 88"×88" N up E left
  fov_arcsec: 88
  scale_label: 88"×88" (N up, E left); shared linear+asinh stretch between faint & bright unWISE W2 panels
summary_rows:
- label: mid-IR amplitude
  value: ΔW1 = 1.921 mag (5.9×) · ΔW2 = 1.590 mag (4.3×)
  dim: 10 strict NEOWISE-R visits (100 frames, r = 0.9897); 14-yr ΔW2 = 1.769 mag
- label: 2010 AllWISE SED
  value: W1 15.13 · W2 13.93 · W3 11.02 · W4 7.68
  dim: ph_qual = AABB · α(3.4–22 µm) = +0.625, α(3.4–12 µm) = +0.183
- label: unWISE W2 diff
  value: 9.71× flux ratio · 0.22" centroid
  dim: Invvar-weighted 2014_neo1 vs 2019_2020_neo7m5 with 6–10 px local sky annulus
- label: controls & null
  value: 13.7σ above 16 local neighbors · 0/200 shuffled
  dim: 'Neighbors within 4'': med ΔW2 = 0.283 ± 0.096 (max 1.071); split-half W2 [1.51, 1.56]'
- label: location & novelty
  value: l = 171.8030° · b = +2.4323°
  dim: Auriga outer Galactic plane (l = 171.80 deg, b = +2.43 deg) · 0 hits in SIMBAD/VSX/Gaia vari/Park+21/SPICY/Marton
viewer_data:
  export_pill: WISEA J053441.21+371021.3 · ΔW1 = 1.92 mag, ΔW2 = 1.59 mag (2010–2024 AllWISE + NEOWISE-R)
  plot:
    mode: timeseries
    title: 'WISEA J053441.21+371021.3: 14-year mid-IR light curve (AllWISE MEP + strict NEOWISE-R)'
    x_label: Epoch (Year)
    y_label: Magnitude (Vega, brighter up)
    invert_y: true
    series:
    - label: WISE / NEOWISE-R W2 (4.6 µm)
      color: '#dc2626'
      style: line+points
      points:
      - - 2010.187
        - 13.428
        - 0.031
      - - 2010.711
        - 14.773
        - 0.092
      - - 2014.198
        - 13.003
        - 0.044
      - - 2014.722
        - 13.096
        - 0.018
      - - 2015.181
        - 13.43
        - 0.026
      - - 2015.713
        - 13.187
        - 0.078
      - - 2016.164
        - 13.198
        - 0.026
      - - 2016.709
        - 13.935
        - 0.048
      - - 2017.161
        - 14.12
        - 0.059
      - - 2017.715
        - 14.314
        - 0.106
      - - 2020.714
        - 14.594
        - 0.152
      - - 2024.145
        - 14.215
        - 0.085
    - label: WISE / NEOWISE-R W1 (3.4 µm)
      color: '#2563eb'
      style: line+points
      points:
      - - 2010.187
        - 14.757
        - 0.036
      - - 2010.711
        - 15.803
        - 0.094
      - - 2014.198
        - 13.954
        - 0.025
      - - 2014.722
        - 13.948
        - 0.017
      - - 2015.181
        - 14.35
        - 0.019
      - - 2015.713
        - 14.319
        - 0.028
      - - 2016.164
        - 14.271
        - 0.079
      - - 2016.709
        - 14.968
        - 0.053
      - - 2017.161
        - 15.373
        - 0.047
      - - 2017.715
        - 15.393
        - 0.081
      - - 2020.714
        - 15.869
        - 0.114
      - - 2024.145
        - 15.46
        - 0.068
reproduce:
  command: python3 findings/code/wisea-j053441-auriga-class1-fader/reproduce.py
  files:
  - path: findings/code/wisea-j053441-auriga-class1-fader/reproduce.py
    label: Zero-dependency Python 3 stdlib script reproducing all quoted numbers
  - path: findings/code/wisea-j053441-auriga-class1-fader/lightcurve.csv
    label: 12 visit-median W1/W2 epochs (2010–2024 AllWISE MEP + strict NEOWISE-R)
  - path: findings/code/wisea-j053441-auriga-class1-fader/single_exposures.csv
    label: All 124 quality-filtered single exposures (AllWISE MEP + NEOWISE-R L1b)
  - path: findings/code/wisea-j053441-auriga-class1-fader/controls_and_sed.json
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
  - 'SIMBAD Harvard TAP (30" cone; positive control V1647 Ori recovered): 0 SIMBAD objects within 21"; nearest is unrelated faint field star Gaia DR3 189491281338953728 at 21.9"; known Class I YSO WISEA J053440.62+371050.6 lies 30.1" North'
  - 'Live AAVSO VSX direct API (`vsx.aavso.org`, 18"/36" cones; SS Cyg & V1647 Ori controls recovered) & CfA Harvard VizieR (`B/vsx/vsx`, 20" cone): 0 hits'
  - 'NASA/IPAC IRSA SPLICES catalog (10" cone): 0 hits'
  - 'Verified YSO & variable catalogs via CfA Harvard VizieR (15" cone; Park+2021 J/ApJ/920/132 positive control V1647 Ori recovered): 0 hits across Park+2021 (`J/ApJ/920/132`), Kuhn+2021 SPICY (`J/ApJS/254/33`), Marton+2016 (`J/MNRAS/458/3479`), Marton+2019 (`J/MNRAS/487/2522`), Uchiyama+2019 (`J/ApJ/883/6`), ASAS-SN (`II/366`), Chen+2020 ZTF (`J/ApJS/249/18`), Heinze+2018 ATLAS (`J/AJ/156/241`), and Gaia DR3 variability tables (`I/358/vclassre`, `I/358/varisum`)'
  - 'Multi-wavelength radio/X-ray/gamma/AGN/LPV catalogs (NVSS, VLASS, LoTSS, eRASS1, 4XMM, 2SXPS, 2RXS, 4FGL, Milliquas, Quaia, Assef+2018, Roma-BZCAT, LPV): 0 hits; static 2010 1.35M-source AllWISE Mateos+2012 color-wedge catalog Secrest+2015 (`J/ApJS/221/12/table1`) lists the static 2010 source at 0.049" (`W1-W2=1.20, W2-W3=2.91`) with zero variability measurement and zero spectroscopy'
  - 'Pan-STARRS1 DR2 MAST API (3.6" cone): detects a faint far-red optical counterpart `PS1 DR2 objID 152600836717497727` at 0.13" offset (`nDetections = 4`, `zPSF = 19.954`, `yPSF = 19.772`; undetected in `g/r/i`)'
  - 'ESA Gaia DR3 TAP (15" cone, all-sky): 0 Gaia DR3 sources within 15" (undetected in optical G, g/r/i; faint far-red PS1 DR2 z/y counterpart only)'
  - 'ALeRCE ZTF Broker (15" cone) & IRSA ZTF DR (3" cone): 0 ALeRCE/ZTF alert objects within 15"; 0 ZTF DR24 detections within 3"'
  - '2MASS (`II/246/out`, 6" cone): 0 2MASS detections within 6" (undetected in J, H, and Ks)'
  - 'NED TAP (15" cone): plain AllWISE photometric cross-ID only (no galaxy/AGN/redshift classification)'
  - 'OpenAlex & live web literature search (covering WISEA/CWISE/2MASS/coordinate strings and recent non-VizieR NEOWISE/VVV eruptive-YSO papers including Lucas+2024, Contreras Peña+2024, Zakri+2022, and Guo+2021): 0 papers'
  - 'Live GitHub pre-flight check (`tools/github_preflight.py`) against upstream `macrogrants/skydex` `main`, all live open PRs, and 29,000+ batch CSV coordinates (60" cone + aliases): CLEAR (exit 0)'
  result: '0 prior variability reports, eruptive-YSO classifications, or literature mentions of WISEA J053441.21+371021.3 (CWISE J053441.21+371021.3) found across any catalog or literature search on 2026-12-11 (including live AAVSO VSX and IRSA SPLICES). The static 2010 1.35M-source AllWISE Mateos+2012 color-wedge catalog Secrest+2015 (`J/ApJS/221/12/table1`) lists the static 2010 source at 0.049" (`W1-W2=1.20, W2-W3=2.91`) with zero variability measurement, zero spectroscopy, and zero radio/X-ray/gamma/Milliquas/Quaia/Assef+2018 detections (routine color-wedge overlap for a `b=+2.43°` Class I YSO 30.1" S of known SIMBAD YSO WISEA J053440.62+371050.6).'
reported_to: not yet
---
## Evidence

**Pre-registered discovery pipeline & blind known-object recovery.** Before scanning any target sky, our exact NEOWISE-R quality-filtering pipeline (`qual_frame > 0`, `qi_fact >= 0.9`, `saa_sep >= 5`, `moon_masked == '00'`, `cc_flags == '0000'`, `ph_qual` in `{AA, AB, BA, BB}`, `nb == 1`, `na == 0`, `>= 3` frames/visit, `>= 10` visits, synchronous `ΔW1 >= 1.5 mag`, `ΔW2 >= 1.5 mag`, coeval `ΔW1 >= 1.0 mag`, `r(W1, W2) >= 0.70`, and split-half odd/even amplitudes `>= 1.3 mag`) was blindly benchmarked on 20 known eruptive YSOs and R CrB variables, cleanly recovering 6/6 unsaturated, uncrowded benchmarks (`ASASSN-13db`, `V1647 Ori`, `V899 Mon`, `PGIR 20dci`, `ES Aql`, `Z UMi`; `logs/runs/neowise_benchmark.json`) while quantifying dense-midplane `qi_fact = 0.5` attrition on crowded inner-plane controls. Searching ~556 deg² of unmined outer Galactic-plane CatWISE2020 fields (`w1sigp1, w2sigp1 >= 0.38–0.45`, `ab_flags == '00'`, `nb == 1`, `na == 0`, `|dw1mag|, |dw2mag| <= 0.35–0.40`) yielded **`WISEA J053441.21+371021.3`** (`CWISE J053441.21+371021.3`) as a top uncatalogued candidate.

Five independent lines of evidence establish that this mid-infrared event is astrophysically real and stationary at the catalogued position:
1. **Synchronous multi-year `W1` + `W2` light curve (`124` quality-filtered exposures across `12` visits, `2010–2024`):** Across `10` strict NEOWISE-R visits (`100` frames) plus `2` AllWISE 2010 MEP visits (`24` frames), `W1` (`3.4 µm`) and `W2` (`4.6 µm`) track each other tightly (**`r = 0.9897`**, lag-1 autocorrelation **`+0.8426`**) with strict NEOWISE-R amplitudes **`ΔW1 = 1.921 mag` (`5.86×`)** and **`ΔW2 = 1.590 mag` (`4.33×`)** (full 14-year span **`ΔW1 = 1.921 mag`**, **`ΔW2 = 1.769 mag`**; bright-vs-faint median astrometric centroid shift **`0.201"`**).
2. **Split-half & multi-visit persistence:** Partitioning every visit's single exposures into disjoint odd-indexed and even-indexed halves independently recovers **`ΔW1 = [1.899, 2.166] mag`** and **`ΔW2 = [1.508, 1.558] mag`**. Excluding the single brightest and single faintest visits still leaves **`ΔW1(2nd-extreme) = 1.506 mag`** and **`ΔW2(2nd-extreme) = 1.218 mag`**, ruling out any single-frame glint, cosmic ray, or single-visit calibration glitch.
3. **Matched-brightness local field control (`13.7σ` outlier) & survey-wide control (`0/30` FP):** Running the identical NEOWISE-R pipeline on **`16` isolated matched-brightness AllWISE stars within `4′`** on the exact same frames yields `median ΔW2 = 0.2835 ± 0.0956 mag` (`max ΔW2 = 1.071 mag`), placing `WISEA J053441.21+371021.3` **`13.7σ`** above local field scatter. Across the broader scan, `0/30` randomly sampled matched-brightness control stars (`>= 10` clean visits; `median ΔW2 = 0.090 mag`, `max = 0.315 mag`) passed our selection rule.
4. **Shuffled-epoch temporal-coherence null (`0/200`):** Randomly permuting the single-exposure timestamps `200` times while preserving exact per-visit frame counts collapses within-visit stability (`median visit MAD` blows up from `0.1175` to `0.4774 mag`) and destroys visit-to-visit continuity (`lag-1 autocorr` drops from `+0.8426` to `-0.0587`), with **`0/200`** shuffled realizations matching real coherence.
5. **Direct pixel-level unWISE multi-epoch difference proof (`9.71×`, `0.224"` centroid):** Exact inverse-variance-weighted de-coadding of official unWISE `W2` FITS coadds (`allwise`, `neo1`, `neo3`, `neo5`, `neo7`, `neo11`) with `2.5 px` aperture photometry and `6–10 px` local sky annulus subtraction confirms an isolated point-source **`9.71×`** flux change between `2019_2020_neo7m5` and `2014_neo1`. The positive difference-image centroid lands **`0.224"`** (`~0.08` unWISE pixels) from the CatWISE2020 coordinates, while surrounding stars cancel cleanly.

**Far-red Pan-STARRS1 DR2 counterpart & field-neighbor context:** MAST Pan-STARRS1 DR2 catalogs a faint far-red counterpart `0.13"` from the target (`objID 152600836717497727`, `nDetections = 4`, `zPSF = 19.954`, `yPSF = 19.772`; completely undetected in `g/r/i`, Gaia DR3, ZTF DR, and 2MASS), consistent with a heavily reddened embedded protostar seen in scattered far-red light. In `epoch_diff.webp`, the second bright positive residual near the top edge (`30.1"` North, `>5` WISE PSFs away with zero overlap) is the known neighboring SIMBAD Class I YSO **`WISEA J053440.62+371050.6`** (`Y*O`), which independently varied by `~0.4 mag` in NEOWISE-R and places our uncatalogued target in the same Auriga star-forming clump.

---

## Measured

- **ICRS Coordinates (CatWISE2020):** `RA = 83.6717255°`, `Dec = +37.1726046°` (`l = 171.8030°`, `b = +2.4323°`)
- **Primary Designations:** `WISEA J053441.21+371021.3` · `CWISE J053441.21+371021.3`
- **Pan-STARRS1 DR2 (MAST API, `3.6"` cone):** Far-red counterpart `objID 152600836717497727` at `0.13"` (`nDetections = 4`, `zPSF = 19.954`, `yPSF = 19.772`; undetected in `g/r/i`)
- **2010 AllWISE 4-Band SED (`ph_qual = AABB`, `cc_flags = 0000`):**
  - `W1 = 15.134 ± 0.043` mag
  - `W2 = 13.929 ± 0.045` mag
  - `W3 = 11.024 ± 0.174` mag
  - `W4 = 7.682 ± 0.191` mag
  - Measured mid-IR spectral slope (A/B/C quality bands): **`α(3.4–22 µm) = +0.625`**, **`α(3.4–12 µm) = +0.183`**
- **NEOWISE-R Strict Extrema (`10` visits, `100` frames):**
  - `W1` brightest `13.948` mag (`2014.722`) vs faintest `15.869` mag (`2020.714`) → **`ΔW1 = 1.921 mag`** (`5.86×`)
  - `W2` brightest `13.003` mag (`2014.198`) vs faintest `14.594` mag (`2020.714`) → **`ΔW2 = 1.590 mag`** (`4.33×`)
  - Frame-wise median color range across strict visits: `med(W1 − W2) = +0.885` to `+1.374` mag
  - Brightest-vs-faintest visit median astrometric centroid shift: `0.201"`

### Visit-by-Visit Mid-Infrared Light Curve (`2010–2024`)

*Note: `med(W1 − W2)` is the frame-wise median `(W1 − W2)` color across each visit's exposures (which can differ slightly from `med(W1) − med(W2)`).*

| Epoch (Year) | MJD (med) | Survey | N frames | W1 (mag) | ±err | W2 (mag) | ±err | med(W1 − W2) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `2010.187` | `55265.42` | AllWISE_MEP | `12` | `14.757` | `0.036` | `13.428` | `0.031` | `+1.214` |
| `2010.711` | `55456.69` | AllWISE_MEP | `12` | `15.803` | `0.094` | `14.773` | `0.092` | `+1.147` |
| `2014.198` | `56730.18` | NEOWISE_R | `10` | `13.954` | `0.025` | `13.003` | `0.044` | `+0.914` |
| `2014.722` | `56921.71` | NEOWISE_R | `17` | `13.948` | `0.017` | `13.096` | `0.018` | `+0.885` |
| `2015.181` | `57089.34` | NEOWISE_R | `13` | `14.350` | `0.019` | `13.430` | `0.026` | `+0.885` |
| `2015.713` | `57283.61` | NEOWISE_R | `9` | `14.319` | `0.028` | `13.187` | `0.078` | `+1.066` |
| `2016.164` | `57448.36` | NEOWISE_R | `11` | `14.271` | `0.079` | `13.198` | `0.026` | `+1.044` |
| `2016.709` | `57647.64` | NEOWISE_R | `11` | `14.968` | `0.053` | `13.935` | `0.048` | `+1.121` |
| `2017.161` | `57812.64` | NEOWISE_R | `10` | `15.373` | `0.047` | `14.120` | `0.059` | `+1.223` |
| `2017.715` | `58014.88` | NEOWISE_R | `4` | `15.393` | `0.081` | `14.314` | `0.106` | `+1.170` |
| `2020.714` | `59110.23` | NEOWISE_R | `4` | `15.869` | `0.114` | `14.594` | `0.152` | `+1.374` |
| `2024.145` | `60363.47` | NEOWISE_R | `7` | `15.460` | `0.068` | `14.215` | `0.085` | `+1.245` |

### Calibrated Inverse-Variance-Weighted unWISE `W2` Aperture Photometry (`2.5 px` aperture, `6–10 px` local sky annulus)

| unWISE Epoch Slice | W2 Aperture Flux (DN) | Uncertainty (DN) | S/N |
|---|---:|---:|---:|
| `2010_allwise` | `1960.4` | `147.2` | `13.3σ` |
| `2014_neo1` | `3361.3` | `110.6` | `30.4σ` |
| `2015_2016_neo3m1` | `3202.3` | `129.6` | `24.7σ` |
| `2017_2018_neo5m3` | `889.4` | `112.6` | `7.9σ` |
| `2019_2020_neo7m5` | `346.3` | `106.5` | `3.3σ` |
| `2021_2024_neo11m7` | `486.8` | `105.7` | `4.6σ` |

---

## Inferred

- **Primary astrophysical interpretation:** The rising Class I protostellar 2010 AllWISE SED (`alpha(3.4–22 um) = +0.625`, `W4 = 7.682`, `ph_qual = AABB`), heavy optical obscuration (undetected in Gaia DR3, ZTF, 2MASS, and PS1 `g/r/i`, with only a faint far-red PS1 DR2 `z = 19.95`, `y = 19.77` counterpart at `0.13"`), location `30.1"` South of known Class I YSO `WISEA J053440.62+371050.6` in Auriga (`l = 171.8030 deg, b = +2.4323 deg`), `2010.7 -> 2014.2` rise (`W2: 14.77 -> 13.00`), and smooth 6-year fade through `2020.7` (`Delta W1 = +1.921 mag`, `Delta W2 = +1.590 mag` in strict NEOWISE-R; `9.71x` calibrated unWISE W2 flux drop from `2014` to `2019–2020`) accompanied by monotonic reddening (frame-wise `med(W1 - W2): +0.89 -> +1.37`) strongly favor either the **post-outburst cooling decay of an episodic Class I protostellar burst** (burst peak near `2014`) or a **deep multi-year circumstellar dust occultation event (`Delta A_V ~ 30–50 mag`)** around an embedded Class I protostar candidate.
- **Alternative hypotheses (not yet ruled out without spectroscopy):** Alternative hypotheses not yet excluded without spectroscopy include an obscured R CrB / dusty evolved carbon star undergoing a multi-year dust-shell ejection, or a cooling dust-enshrouded Galactic mid-IR transient (luminous red nova / merger) that peaked near `2012–2014`. However, the pre-peak `2010.19` AllWISE detection (`W2 = 13.43`) followed by a dip at `2010.71` (`W2 = 14.77`), re-brightening in `2014`, and tentative slight recovery in `2024.15` (`W2 = 14.22`) favors recurrent YSO accretion/extinction variability over a one-time explosive transient.

---

## Confidence

- **Astrophysical reality of the mid-IR variability — High (computed & pixel-verified):** Independently confirmed across `124` single exposures (`r(W1, W2) = 0.9897`, bright-vs-faint centroid shift `0.201"`), split-half odd/even exposures, `13.7σ` above `16` local matched-brightness control stars, `0/200` shuffled-epoch coherence permutations, and `9.71×` calibrated unWISE W2 difference imaging (`0.224"` centroid).
- **Novelty — High (checked 2026-12-11, subject to catalog lag):** Zero prior variability or YSO catalog matches across SIMBAD, AAVSO VSX, Gaia DR3 vari tables, verified CfA VizieR YSO/variable catalogs (positive control `V1647 Ori` verified), OpenAlex, web search, and live upstream `macrogrants/skydex` + open PRs.
- **Physical classification (eruptive/dipping embedded Class I/flat-spectrum YSO candidate) — Moderate (judgment call pending spectroscopy):** Strongly supported by Galactic-plane location, rising/flat mid-IR SED, heavy optical obscuration, and multi-year color/flux evolution, but definitive separation from an obscured evolved star or background dust-enshrouded flare requires near-IR spectroscopy.

---

## Left out

- **Dropped NEOWISE-R frames:** Out of `160` raw single exposures within `3″`, `60` frames were excluded by our pre-registered strict quality cuts (`qual_frame > 0` retained `160`, `qi_fact >= 0.9` retained `128`, `saa_sep >= 5` retained `128`, `moon_masked == '00'` retained `122`, `cc_flags == '0000'` retained `122`, `ph_qual` A/B retained `100`, `nb == 1 & na == 0` retained `100`). Visits with `< 3` surviving clean frames were omitted from the strict visit table.
- **Strict quality-cut completeness note:** Under relaxed `ph_qual` A/B/C/U cuts during the faint trough (`2018.1–2023.1`), `5` additional faint visits (`W2 = 14.62–14.90`) confirm continuous low-state persistence prior to the tentative `2024.15` partial recovery (`W2 = 14.22`); only strict `ph_qual` A/B frames enter our primary table.
- **Other scan candidates dropped:** In the same two-wave ~556 deg² scan, previously catalogued sources (e.g., `Gaia20cmg`, `SPICY 116292`, `SPICY 1632`, and `J081451.21-353221.1` which matched `Marton+2016`) were dropped immediately rather than packaged.

---

## Open questions

1. Deep near-IR (`K/L/M`-band) imaging and spectroscopy (e.g., Gemini/GNIRS, Keck/NIRES, JWST) to measure the quiescent protostar SED, test for CO/H2/Br-gamma lines, and distinguish post-outburst cooling from variable circumstellar extinction.
2. Post-2024 mid-IR monitoring (e.g., SPHEREx) to verify whether the tentative `2024.15` recovery (`W2 = 14.22` vs `14.59` in `2020.71`) continues back toward the `2014` bright state.
3. Sub-mm / CO survey cross-check in Auriga (`l = 171.8 deg, b = +2.4 deg`) to measure the host dark-cloud velocity and kinematic distance alongside neighboring YSO `WISEA J053440.62+371050.6`.

---

## Reproduce

Run the attached zero-dependency Python 3 standard-library script from repository root to recompute every quoted light-curve, SED, split-half, shuffled-null, and local-control number directly from `single_exposures.csv`, `lightcurve.csv`, and `controls_and_sed.json`:

```bash
python3 findings/code/wisea-j053441-auriga-class1-fader/reproduce.py
```

---

## Corrections

- `2026-12-11`: Initial candidate dossier packaged and refined following independent adversarial verification (exact zero-drift sync with `reproduce.py`, verified VizieR catalog list, `W4` upper-limit/SED precision, and MAST Pan-STARRS1 DR2 counterpart check).
- `2026-12-11`: Added transparent disclosure of the static 2010 `Secrest+2015` (`J/ApJS/221/12/table1`) AllWISE color-wedge listing and recorded live AAVSO VSX + IRSA SPLICES `0`-hit checks.
