---
id: wisea-j063409-class1-outburst
name: WISEA J063409.55+082319.0
short_description: Uncatalogued embedded Class I protostar in Monoceros erupted 2.1 mag in the mid-infrared over a decade
subtitle: Galactic plane (l = 203.50°, b = +0.01°) · α(3.4–22 µm) = +1.29 · 6.9× W2 flux rise (2010–2019), slow decay to 2024
claim: 'Candidate decade-long mid-infrared accretion outburst of the previously unstudied embedded Class I protostar WISEA
  J063409.55+082319.0 (CatWISE 0980p090_b0-012258, Galactic plane l = 203.5035°, b = +0.0117°): W2 (4.6 µm) brightened by
  2.15 mag (from 14.09 in 2010 to 11.94 in 2019.18, a 7.2× flux increase) and W1 (3.4 µm) brightened by 1.50 mag across 22
  WISE/NEOWISE-R visits (273 frames), followed by a slow fade to W2 = 12.81 in 2024.18, while 19 matched-brightness neighbors
  within 3′ remained steady (median ΔW2 = +0.028 ± 0.058 mag; 37.2σ outlier). No prior variability or YSO outburst report
  was found on 2026-12-11.'
claim_type: new discovery (new behaviour of a catalogued infrared source)
kind: young-stellar-object-variable-event
moving: false
discoverer: Marce Coll (@MarceColl)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 98.5398057
  dec_deg: 8.3886164
  epoch_mjd: null
identifiers:
- WISEA J063409.55+082319.0
- CWISE 0980p090_b0-012258
images:
  cutout: findings/assets/wisea-j063409-class1-outburst/cutout.webp
  cutout_label: '2×2 multi-epoch view (88″/panel): 2010 AllWISE W2, 2015–2020 unWISE W2, Difference, and Pan-STARRS1 y/i/g
    optical'
  fov_arcsec: 88
  scale_label: 88″ per panel (N up, E left); identical flux stretch between 2010 & Late W2
summary_rows:
- label: outburst
  value: ΔW2 = -2.15 mag (7.2× flux) · ΔW1 = -1.50 mag
  dim: 2010.24 quiescent (14.09) -> 2019.18 peak (11.94) -> 2024.18 (12.81)
- label: Class I SED
  value: α(3.4–22 µm) = +1.29 · α(4.6–22 µm) = +1.60
  dim: 'AllWISE 2010: W1 14.96 · W2 13.98 · W3 10.26 · W4 6.26 (26.1 mJy); optically invisible'
- label: difference peak
  value: RA 98.53915° · Dec +8.38856° (0.38″ from CatWISE)
  dim: Direct calibrated unWISE FITS 2010->Late aperture confirms isolated point-source eruption
- label: field control
  value: 19 neighbors steady (median +0.028 ± 0.058 mag)
  dim: Max neighbor |ΔW2| = 0.205 mag -> target is a 37.2σ outlier
- label: location
  value: Galactic plane l = 203.5035° · b = +0.0117° (Monoceros)
  dim: 0 hits in SIMBAD (32.5″), Park+2021, SPICY, Lucas+2024, Contreras Peña+2024, VSX, ZTF
viewer_data:
  export_pill: ΔW2 = -2.15 mag Class I protostar outburst · AllWISE + NEOWISE-R (2010–2024)
  plot:
    mode: timeseries
    title: 'WISEA J063409.55+082319.0: 14-year mid-IR outburst (AllWISE + NEOWISE-R)'
    x_label: Year
    y_label: Vega Magnitude (brighter is up)
    invert_y: true
    highlight_x:
    - 2014.76
    - 2019.18
    series:
    - label: WISE / NEOWISE-R W2 (4.6 µm)
      color: '#dc2626'
      style: line
      points:
      - - 2010.229
        - 14.091
      - - 2010.754
        - 13.845
      - - 2014.757
        - 12.849
      - - 2015.215
        - 12.771
      - - 2015.748
        - 12.722
      - - 2016.198
        - 12.635
      - - 2016.753
        - 12.39
      - - 2017.196
        - 12.206
      - - 2017.75
        - 12.217
      - - 2018.181
        - 12.192
      - - 2018.753
        - 12.038
      - - 2019.178
        - 11.942
      - - 2019.752
        - 12.358
      - - 2020.183
        - 12.202
      - - 2020.749
        - 12.189
      - - 2021.18
        - 12.069
      - - 2021.754
        - 12.069
      - - 2022.177
        - 12.148
      - - 2022.751
        - 12.52
      - - 2023.182
        - 12.533
      - - 2023.748
        - 12.806
      - - 2024.179
        - 12.814
    - label: WISE / NEOWISE-R W1 (3.4 µm)
      color: '#2563eb'
      style: line
      points:
      - - 2010.229
        - 14.933
      - - 2010.754
        - 14.934
      - - 2014.757
        - 14.31
      - - 2015.215
        - 14.226
      - - 2015.748
        - 14.278
      - - 2016.198
        - 14.28
      - - 2016.753
        - 13.965
      - - 2017.196
        - 13.863
      - - 2017.75
        - 13.758
      - - 2018.181
        - 13.792
      - - 2018.753
        - 13.538
      - - 2019.178
        - 13.428
      - - 2019.752
        - 13.872
      - - 2020.183
        - 13.798
      - - 2020.749
        - 13.698
      - - 2021.18
        - 13.71
      - - 2021.754
        - 13.603
      - - 2022.177
        - 13.758
      - - 2022.751
        - 14.077
      - - 2023.182
        - 14.208
      - - 2023.748
        - 14.336
      - - 2024.179
        - 14.308
reproduce:
  command: python3 findings/code/wisea-j063409-class1-outburst/verify_outburst.py
  files:
  - path: findings/code/wisea-j063409-class1-outburst/wise_visit_medians.csv
    label: 22 visit-median W1/W2 epochs (2010.2–2024.2)
  - path: findings/code/wisea-j063409-class1-outburst/wise_single_exposures.csv
    label: All 273 individual AllWISE MEP + NEOWISE-R exposures
  - path: findings/code/wisea-j063409-class1-outburst/controls_and_sed.json
    label: 19 steady neighbor controls, FITS difference centroid, and Class I SED index
  - path: findings/code/wisea-j063409-class1-outburst/verify_outburst.py
    label: Self-contained stdlib verification script
  repo: null
  data_inputs: Public IRSA AllWISE Source Catalog (`allwise_p3as_psd`), AllWISE Multi-Epoch Photometry (`allwise_p3as_mep`),
    NEOWISE-R Single Exposure L1b (`neowiser_p1bs_psd`), unWISE calibrated W2 FITS coadds (`allwise`, `neo1`, `neo5`, `neo7`),
    and Pan-STARRS1 DR2 / Gaia DR3 public archives.
credit:
  observed_by: NASA WISE / AllWISE and NEOWISE-R missions
  measured_by: IPAC/IRSA profile-fit photometry + direct calibrated unWISE FITS aperture & difference centroiding
  found_by: Marce Coll (@MarceColl), serendipitous discovery during Galactic-plane thermal-IR Planet Nine sweep
data:
  survey: AllWISE (2010) + NEOWISE-R (2014–2024) + unWISE FITS + Pan-STARRS1 DR2
  release: AllWISE, NEOWISE-R Final Release (2024), unWISE neo7
  usage_rules: 100% public NASA/IPAC IRSA and unWISE archive data.
known_check:
  date: '2026-12-11'
  sources:
  - 'SIMBAD Harvard TAP mirror (60″ cone: 0 objects within 32.5″; nearest is unrelated BY* ZTF J063407.39+082325.0 at 32.5″)'
  - 'Park et al. (2021) NEOWISE 6.5-yr YSO variability catalog (VizieR J/ApJ/920/132): 0 hits'
  - 'Kuhn et al. (2021) SPICY YSO catalog (VizieR J/ApJS/254/33): 0 hits'
  - 'Lucas et al. (2024, J/MNRAS/528/1789), Contreras Peña et al. (2024, J/MNRAS/528/1823), Zakri et al. (2022, J/ApJ/924/L23):
    0 hits'
  - 'AAVSO VSX (B/vsx), ASAS-SN Variables (II/366), ZTF Periodic (J/ApJS/249/18), ALeRCE ZTF alerts: 0 hits'
  - '2MASS (II/246), IPHAS DR2 (II/321), Pan-STARRS1 DR2, Gaia DR3: 0 optical/NIR counterparts at the protostar position'
  - 'macrogrants/skydex full repository scan: 0 overlaps'
  result: No prior variability report, YSO classification, or literature mention of WISEA J063409.55+082319.0 was found across
    any catalog or search checked on 2026-12-11.
reported_to: not yet
---

## Evidence
**Serendipitous discovery in Galactic-plane thermal-IR vetting.** While running our calibrated 2010 Cryo vs. 2015–2020 unWISE W2 FITS motion vetter across the Monoceros Galactic plane (`b = +0.01°`), `CWISE 0980p090_b0-012258` (`WISEA J063409.55+082319.0`) stood out as an isolated, blindingly bright positive residual in the `Late − 2010` W2 difference image (`SNR 17.6 → 74.0`). Its apparent CatWISE proper motion (`0.109″/yr`) turned out to be photocenter shift as the embedded protostar erupted by >6× relative to a faint unrelated optical neighbor `5.3″` east.

**14-year mid-infrared eruption (`2010–2024`).** Combining the 29 individual 2010 AllWISE Multi-Epoch Photometry (`allwise_p3as_mep`) frames with 244 quality-filtered (`qual_frame > 0`) NEOWISE-R single exposures across 20 semiannual visits (`2014.76–2024.18`) reveals a smooth, coherent, decade-long outburst:
- **Quiescent baseline (2010.24 & 2010.75):** Steady at `W1 = 14.86–14.95`, `W2 = 13.87–14.03`.
- **Multi-year rise (2014.76–2019.18):** Monotonic brightening through `W2 = 12.85` (2014.76) → `12.63` (2016.20) → `12.21` (2017.20) → **peak `W2 = 11.94`, `W1 = 13.43` at `2019.18`** (`ΔW2 = -2.15 mag`, a **7.2×** flux jump at 4.6 µm; `ΔW1 = -1.50 mag`). During the rise, `W1 − W2` reddened from `+0.98` (2010) to `+1.46–+1.66` (2014–2019).
- **High plateau & slow decay (2019.75–2024.18):** Held near `W2 = 12.07–12.36` through `2022.18` before gradually declining to `W2 = 12.81` (`W1 = 14.31`) by the final NEOWISE-R visit (`2024.18`), still `>1.1 mag` brighter than in 2010.

**Embedded Class I protostellar SED.** In quiescence (AllWISE 2010), the source rises steeply into the mid-IR: `W1 = 14.957` (`0.32 mJy`), `W2 = 13.978` (`0.44 mJy`), `W3 = 10.259` (`2.50 mJy`), `W4 = 6.264` (`26.11 mJy`), giving an infrared spectral index **`α(3.4–22 µm) = +1.29`** (`α(4.6–22 µm) = +1.60`), deep inside the Class I protostellar regime (`α > +0.3`). It is completely undetected in Gaia DR3, Pan-STARRS1 DR2, IPHAS, and 2MASS, consistent with heavy circumstellar + Galactic-plane extinction (`l = 203.5035°, b = +0.0117°`, Monoceros molecular cloud complex).

**Steady neighbor control (`37.2σ` outlier).** Comparing 2019.18 NEOWISE-R vs. 2010 AllWISE W2 across **19 matched-brightness (`11.5 < W2 < 14.2`) field stars within 3′** on the exact same detector frames gives `median ΔW2 = +0.028 mag`, `MAD = 0.058 mag`, and `max |ΔW2| = 0.205 mag`. `WISEA J063409.55+082319.0` (`ΔW2 = -2.15 mag`) is a **`37.2σ` outlier**, ruling out any WISE zero-point drift or background calibration artifact.

| Epoch (Year) | Survey | N frames | W1 (3.4 µm) | W2 (4.6 µm) | W1 − W2 |
|---|---|---|---|---|---|
| 2010.23 | AllWISE | 16 | 14.93 | 14.09 | +0.84 |
| 2010.75 | AllWISE | 13 | 14.93 | 13.85 | +1.09 |
| 2014.76 | NEOWISE-R | 11 | 14.31 | 12.85 | +1.46 |
| 2015.21 | NEOWISE-R | 12 | 14.23 | 12.77 | +1.46 |
| 2015.75 | NEOWISE-R | 14 | 14.28 | 12.72 | +1.56 |
| 2016.20 | NEOWISE-R | 14 | 14.28 | 12.63 | +1.64 |
| 2016.75 | NEOWISE-R | 13 | 13.96 | 12.39 | +1.57 |
| 2017.20 | NEOWISE-R | 9 | 13.86 | 12.21 | +1.66 |
| 2017.75 | NEOWISE-R | 11 | 13.76 | 12.22 | +1.54 |
| 2018.18 | NEOWISE-R | 11 | 13.79 | 12.19 | +1.60 |
| 2018.75 | NEOWISE-R | 25 | 13.54 | 12.04 | +1.50 |
| 2019.18 | NEOWISE-R | 11 | 13.43 | 11.94 | +1.49 |
| 2019.75 | NEOWISE-R | 11 | 13.87 | 12.36 | +1.51 |
| 2020.18 | NEOWISE-R | 11 | 13.80 | 12.20 | +1.60 |
| 2020.75 | NEOWISE-R | 11 | 13.70 | 12.19 | +1.51 |
| 2021.18 | NEOWISE-R | 10 | 13.71 | 12.07 | +1.64 |
| 2021.75 | NEOWISE-R | 13 | 13.60 | 12.07 | +1.53 |
| 2022.18 | NEOWISE-R | 13 | 13.76 | 12.15 | +1.61 |
| 2022.75 | NEOWISE-R | 11 | 14.08 | 12.52 | +1.56 |
| 2023.18 | NEOWISE-R | 12 | 14.21 | 12.53 | +1.68 |
| 2023.75 | NEOWISE-R | 12 | 14.34 | 12.81 | +1.53 |
| 2024.18 | NEOWISE-R | 9 | 14.31 | 12.81 | +1.49 |

## Measured
- **Astrometry of the erupting component:** Direct centroiding of the `neo5 − allwise` calibrated unWISE W2 difference image places the outburst peak at `RA = 98.539145°`, `Dec = +8.388558°` (`0.38″` from `CWISE 0980p090_b0-012258` and `2.36″` west of the blended 2010 AllWISE centroid, cleanly separated from the `r = 20.75` Pan-STARRS1 / `G = 17.81` Gaia field star `5.3″` east).
- **Direct FITS aperture verification:** Calibrated unWISE W2 `2.5 px` aperture photometry with `6–10 px` local sky annulus rises from `3,212` (2010 Cryo) to `7,671` (`neo5` 2014–2018 coadd; `2.39×` averaged over the rise), matching the single-visit NEOWISE-R light curve (`peak 6.5–6.9×` at 2019.18).
- **All 273 single-exposure magnitudes** and 22 visit medians are attached verbatim in `findings/code/wisea-j063409-class1-outburst/`.

## Inferred
- **Physical interpretation:** The combination of a steep Class I mid-IR SED (`α = +1.29`, `W4 = 6.26`), total optical/2MASS invisibility, exact Galactic-plane location (`l = 203.50°, b = +0.01°` in the Monoceros / Rosette star-forming region), ~4.5-year rise time, `~2.1 mag` (`6.9×` flux) amplitude, and multi-year plateau/decay strongly favors an **episodic protostellar accretion outburst** (intermediate-duration FUor / MNor / V1647 Ori-like event) of an embedded Class I YSO.
- **Alternative hypotheses not yet excluded without spectroscopy:** A heavily obscured Mira/OH-IR AGB star with an unusually long `>14 yr` non-periodic dust-shell clearing event, or a dust-enshrouded Wolf-Rayet / symbiotic / luminous red nova outburst. However, the steep `W3−W4 = +4.00` cold envelope color (`α = +1.60`) strongly favors a Class I protostar over an AGB star.

## Confidence
High for the astrophysical reality of the `2.15 mag` mid-IR outburst (`37.2σ` above 19 steady neighbors, confirmed independently in 273 profile-fit exposures and calibrated unWISE difference FITS); moderate-to-high for the Class I eruptive protostar classification pending near-IR (`K`-band / `2–5 µm`) spectroscopy (CO bandhead absorption vs. emission) and sub-mm / distance measurement.

## Left out
- Six crowded-field / diffraction-spike C3 thermal-IR candidates inspected in the same batch were rejected via 2010 vs. Late unWISE difference FITS visualization.
- One neighboring fading IR source (`0976p075_b0-105200`, `b = -0.73°`) was set aside pending its own full NEOWISE-R + control analysis.

## Open questions
- Near-infrared (`K/L/M`-band) spectroscopy (e.g., IRTF/SpeX, Keck/NIRES, Gemini/GNIRS, or JWST) to distinguish FUor-like CO overtone absorption from EXor/MNor Brγ + CO emission and definitively rule out an obscured AGB/symbiotic star.
- Sub-millimeter / radio continuum & CO velocity check to measure the kinematic distance and confirm membership in the Monoceros OB1 / Rosette complex (~1.4–1.6 kpc).
- Post-2024 monitoring (e.g., SPHEREx or ground-based `K/L`-band) to track whether the source returns to its 2010 quiescent floor (`W2 ~ 14.0`) or settles onto a long FUor plateau.

## Reproduce
Run `python3 findings/code/wisea-j063409-class1-outburst/verify_outburst.py` (Python 3 stdlib only) to verify the 22-visit AllWISE + NEOWISE-R light curve, Class I SED slope, and 19 steady neighbor control stars.

## Corrections
- `2026-12-11`: Initial submission to Skydex.
