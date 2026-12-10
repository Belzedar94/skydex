---
id: tic-37442154-kai-biel
short_description: Two uncataloged TESS transit candidates hidden inside blended wide pairs, localized with Gaia
  DR4, ZTF, and FEROS.
claim: 'Two uncataloged TESS transit candidates in blended wide pairs: TIC 37442154 (P=3.10 d, 57/57 TESS, ZTF-resolved,
  4.5σ FEROS RV) and TIC 364028341 (P=4.69 d, 8/8 TESS, M95<4.5 M_Jup)'
kind: planet-candidate
moving: false
discoverer: David Jiménez Alba (@Belzedar94)
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 92.458195
  dec_deg: -27.77275
  epoch_mjd: 59215.0587
identifiers:
- TIC 37442154
- HATS600-018
- Gaia DR4 2898028981116021376
- TIC 37442158
- TIC 364028341
- Gaia DR4 4551022839491104384
- Gaia DR3 4551022839486360960
- TIC 364028342
images:
  cutouts:
  - src: findings/assets/tic-37442154-kai-biel/cutout.webp
    label: 'DSS2 COLOR: Kai pair TIC 37442154 / 37442158 (14.36" sep · blended in 21" TESS px)'
  - src: findings/assets/tic-37442154-kai-biel/biel_pair.webp
    label: '2MASS COLOR: Biel pair TIC 364028341 / 364028342 (6.41" sep · blended in TESS)'
  fov_arcsec: 90.0
  scale_label: 21" (1 TESS pixel)
summary_rows:
- label: kai (tic 37442154)
  value: P = 3.099665 d · 57/57 TESS
  dim: 6080 ppm · ZTF resolved 0.98 ± 0.22% (1,173 exp)
- label: kai feros rv
  value: K = 83.2 ± 18.5 m/s (4.5σ)
  dim: 22 raw spectra · red 86.1 vs blue 80.9 m/s · ~0.61 M_Jup
- label: biel (tic 364028341)
  value: P = 4.687300 d · 8/8 TESS
  dim: 3351 ppm · 68 flat Gaia DR4 RVs (M95 < 4.47 M_Jup)
- label: novelty
  value: 0 TOIs · 0 Gaia DR4 exoplanets
  dim: 0 CTOIs · 0 ExoMiner++ · 0 SIMBAD within 30"
- label: caveats
  value: Both strictly candidate status
  dim: Kai Dec 2017 R-B shift flagged · needs quadrature RVs
viewer_data:
  export_pill: 57/57 (Kai) & 8/8 (Biel) held-out TESS transits · 0 TOIs
  plot:
    mode: timeseries
    x_label: Hours from Mid-Transit (Held-Out TESS Sectors)
    y_label: Blended TESS Flux Change (%)
    y_suffix: '%'
    x_min: -4.3
    x_max: 4.3
    y_min: -0.82
    y_max: 0.16
    y_ref: 0.0
    legend_pos: bottom-right
    annotations:
    - x: 0.0
      y: -0.72
      text: 'Kai: -0.61% TESS / -0.98% ZTF'
      align: center
    - x: 1.6
      y: -0.4
      text: 'Biel: -0.34% TESS'
      align: left
    series:
    - label: Kai (TIC 37442154, P=3.10 d · 57 held-out transits)
      color: '#38bdf8'
      style: line+points
      points:
      - - -2.507
        - 0.0605
      - - -2.321
        - -0.0236
      - - -2.136
        - -0.1062
      - - -1.95
        - 0.0382
      - - -1.764
        - 0.051
      - - -1.579
        - 0.0344
      - - -1.393
        - -0.0269
      - - -1.207
        - -0.049
      - - -1.021
        - -0.1621
      - - -0.836
        - -0.4682
      - - -0.65
        - -0.555
      - - -0.464
        - -0.6634
      - - -0.279
        - -0.5756
      - - -0.093
        - -0.4469
      - - 0.093
        - -0.7057
      - - 0.279
        - -0.6405
      - - 0.464
        - -0.7112
      - - 0.65
        - -0.4575
      - - 0.836
        - -0.374
      - - 1.021
        - -0.1892
      - - 1.207
        - 0.1191
      - - 1.393
        - 0.0108
      - - 1.579
        - 0.0577
      - - 1.764
        - -0.1908
      - - 1.95
        - -0.06
      - - 2.136
        - -0.0597
      - - 2.321
        - 0.0551
      - - 2.507
        - -0.0795
    - label: Biel (TIC 364028341, P=4.69 d · 8 held-out transits)
      color: '#c084fc'
      style: line+points
      points:
      - - -4.05
        - 0.0161
      - - -3.75
        - 0.01
      - - -3.45
        - 0.0214
      - - -3.15
        - 0.0305
      - - -2.85
        - 0.0319
      - - -2.55
        - 0.0019
      - - -2.25
        - -0.0314
      - - -1.95
        - -0.0834
      - - -1.65
        - -0.2666
      - - -1.35
        - -0.2924
      - - -1.05
        - -0.349
      - - -0.75
        - -0.3137
      - - -0.45
        - -0.3344
      - - -0.15
        - -0.391
      - - 0.15
        - -0.3696
      - - 0.45
        - -0.3755
      - - 0.75
        - -0.34
      - - 1.05
        - -0.3589
      - - 1.35
        - -0.3119
      - - 1.65
        - -0.294
      - - 1.95
        - -0.0859
      - - 2.25
        - -0.0045
      - - 2.55
        - -0.0066
      - - 2.85
        - -0.0556
      - - 3.15
        - 0.0055
      - - 3.45
        - 0.0306
      - - 3.75
        - -0.0383
      - - 4.05
        - -0.0228
reproduce:
  command: python3 findings/code/tic-37442154-kai-biel/reproduce_all_numbers.py
  files:
  - path: findings/code/tic-37442154-kai-biel/reproduce_all_numbers.py
    label: 100% offline verification script
  - path: findings/code/tic-37442154-kai-biel/pixel-events.csv
    label: All 65 held-out TESS transit events (57 Kai + 8 Biel)
  - path: findings/code/tic-37442154-kai-biel/kai_feros_velocities.csv
    label: 22 raw-reduced ESO FEROS RVs (sim, red, blue, unmasked)
  - path: findings/code/tic-37442154-kai-biel/ztf_paired_depths.csv
    label: Resolved ZTF matched-exposure host/twin transit depths
  - path: findings/code/tic-37442154-kai-biel/biel_gaia_rv_summary.csv
    label: 68 Gaia DR4 epoch RV summary for Biel
  - path: findings/code/tic-37442154-kai-biel/adversarial_referee_results.json
    label: Adversarial vetting & novelty summary JSON
  repo: https://github.com/Belzedar94/tic-37442154-kai-biel/tree/v1.0.0
  data_inputs: 'Public archives: ESA Gaia DR4, NASA TESS (S6,26,33,53,79,80,87,98,107-110), ZTF DR24, ESO FEROS
    & UVES (HATS600-018), El-Badry+ 2021 wide binaries.'
credit:
  observed_by: ESA Gaia, NASA TESS, ZTF, ESO 2.2m/FEROS & VLT/UVES
  measured_by: 'David Jiménez Alba (with AI assistance: Claude & Google Antigravity, independently verified offline)'
  found_by: David Jiménez Alba (@Belzedar94)
data:
  survey: Gaia DR4 + TESS + ZTF + ESO FEROS/UVES
  release: Gaia DR4 / TESS / ZTF DR24 / ESO Archive
  usage_rules: Public archive data; bundle MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - NASA Exoplanet Archive
  - ExoFOP-TESS (TOI/CTOI)
  - Gaia DR4 Exoplanets (9,595)
  - ExoMiner++ 2.0
  - SIMBAD
  - OpenAlex
  - Zenodo
  - Skydex
  result: 0 TESS TOIs, 0 CTOIs, 0 ExoMiner++ hits, 0 of 9,595 Gaia DR4 exoplanet candidates, 0 SIMBAD entries within
    30", 0 OpenAlex/Zenodo/Skydex hits as of 2026-12-10. Kai was targeted by HATSouth as HATS600-018 with unpublished
    ESO FEROS/UVES spectra.
reported_to: 13-page manuscript prepared; GitHub v1.0.0 release published (2026-12-10)
---

## Evidence
Wide stellar pairs narrower than one `21"` TESS pixel dilute transit signals and confound standard automated pipelines. Searching 13,089 El-Badry+ (2021) wide pairs in **Gaia DR4** + **TESS**, we localized two completely uncataloged transit candidates (**0 TOIs, 0 CTOIs, 0 Gaia DR4 Exoplanets, 0 ExoMiner++ hits**):
- **Kai (`TIC 37442154` / `HATS600-018`, `14.36"` twin pair):** Predicting transit times from Gaia DR4 + Sector 33 recovers positive flux deficits in **57 of 57 held-out TESS windows** across 7 later sectors (`P = 3.099665 +/- 0.000004 d`, `6080 +/- 300 ppm` blended, `20.3σ` vs max `2.88σ` across 201 shifted phases). Matched-exposure **ZTF** ground photometry resolves the pair and measures `0.98 +/- 0.22%` dimming on `TIC 37442154` over 9 cycles (1,173 exposures). Re-reducing **22 archival ESO FEROS spectra** from raw CCD images with simultaneous ThAr+Ne lamp drift gives **`K = +83.2 +/- 18.5 m/s` (`4.51σ`, perm `p = 0.00030`)** right in phase with TESS — consistent in **red (`+86.1 +/- 19.6 m/s`, `4.4σ`) and blue (`+80.9 +/- 28.4 m/s`, `2.9σ`) orders** (`~0.61-0.64 M_Jup` for circular edge-on orbit).
- **Biel (`TIC 364028341`, `6.41"` pair):** Predicting from Gaia DR4 + Sector 53 recovers **8 of 8 held-out TESS windows** (`P = 4.687300 +/- 0.000010 d`, `3351 +/- 93 ppm`, `36.2σ` vs max `2.83σ` across 201 shifts), with 6 resolved Gaia DR4 dips favoring `TIC 364028341` and **68 flat Gaia DR4 epoch RVs** (`K = -0.344 +/- 0.320 km/s`, `M_95 < 4.47 M_Jup` circular).

## Measured
- **Kai (`TIC 37442154`):** `d = 882.7 pc`, `G = 14.407`, `RUWE = 1.087`, `P = 3.099665 d`, `T0 = 2215.0587 BTJD`, `dur = 2.29 h`, `K_FEROS = 83.2 +/- 18.5 m/s`.
- **Biel (`TIC 364028341`):** `d = 534.8 pc`, `G = 11.863`, `RUWE = 1.000`, `P = 4.687300 d`, `T0 = 2758.3639 BTJD`, `dur = 4.125 h`, `K_Gaia = -0.34 +/- 0.32 km/s`.

## Caveats & Follow-Up
Both targets are strictly reported as **planet candidates**, not confirmed planets. In Kai, two Dec 2017 FEROS visits exhibit a `+202 +/- 73 m/s` red-vs-blue order offset; two clean quadrature RV spectra and high-contrast imaging are needed to confirm planetary mass and rule out a faint unresolved blend. In Biel, 4 of 6 Gaia dips entered selection and ground ZTF does not recover the shallower dip; high-resolution RVs of `TIC 364028341` are needed.
