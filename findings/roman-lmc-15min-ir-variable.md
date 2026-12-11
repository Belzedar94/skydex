---
id: roman-lmc-15min-ir-variable
name: "Roman LMC 15.17356-min IR Variable (05:21:31.81 −69:10:50.8)"
short_description: "Uncataloged 15.17-minute infrared variable resolved 0.46″ from a brighter star in the LMC by Roman"
claim: "An uncataloged 15.17356-minute (0.01053719 d) periodic near-infrared variable candidate toward the Large Magellanic Cloud at RA 80.382557°, Dec −69.180780° (ICRS) is cleanly resolved 0.459″ NNW of a brighter neighbor across 835 barycentric Roman WFI F146 exposures (Programs 1006 & 1018) and independently detected in all seven infrared WFI bands (F087–F213, 0/1999 shuffle exceedances each) while silent in optical F062."
claim_type: new discovery
status: candidate
kind: variable-star-candidate
moving: false
discoverer: "Valentin Horner (@ValXp)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-lmc-15min-ir-variable/f146_mean.webp
      label: "Roman WFI F146 median image · centered on fainter variable (0.459″ NNW of brighter neighbor) · N up, E left"
    - src: findings/assets/roman-lmc-15min-ir-variable/f146_diff.webp
      label: "Roman WFI F146 cross-visit phase difference map · periodic signal peaks directly on fainter star · N up, E left"
  cutout_label: "Roman WFI F146 (Program 1006 registered sky grid) · 3.03″ × 3.03″ · N up, E left"
  crosshair: true
  fov_arcsec: 3.025
  scale_label: "3.03″ across · 55 × 55 registered pixels (0.055″/px)"
coords:
  ra_deg: 80.382557
  dec_deg: -69.180780
  epoch_mjd: 61353.9045
identifiers:
  - "Roman-LMC J052131.81-691050.8"
summary_rows:
  - label: period
    value: "15.17356 min (0.01053719 d)"
    dim: "conditional 95% CI 15.17326–15.17379 min (favored in 493/500 block resamples across 835 F146 epochs)"
  - label: localization
    value: "0.459″ NNW of brighter star (PA 349.5°)"
    dim: "diff-image peaks 0.051″ & 0.031″ from variable (vs 0.507″ & 0.443″ from neighbor); neighbor modulation <0.3%"
  - label: infrared amplitude
    value: "20.1% (F087) rising to 47.5% (F213)"
    dim: "0/1999 null block-shuffle exceedances in all 7 IR bands (F087–F213); silent in optical F062 (2.0%, 1472/1999)"
  - label: data
    value: "Roman WFI Programs 1006 & 1018"
    dim: "409/432 eight-band exposures (Nov 9–10, 12 detectors) + 795 F146 exposures (Nov 17 WFI08 & Nov 29–30 WFI09)"
  - label: known check
    value: "0 matches in SIMBAD, TNS, VSX, OGLE-IV, Gaia DR3 (2″), VMC DR6 (1″)"
    dim: "checked 2026-12-10 UTC; nearest Gaia DR3 source is 2.18″ away, nearest VMC DR6 source is 1.20″ away"
  - label: AI disclosure
    value: "Fully AI-researched & AI-authored"
    dim: "Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
viewer_data:
  export_pill: "15.17356-min LMC IR variable · Roman WFI F146 (835 epochs, Programs 1006 & 1018)"
  plot:
    mode: phase
    x_label: "Phase (P = 15.17356 min, T0 = 2461354.4045 BJD_TDB)"
    y_label: "Relative F146 flux (median-normalized)"
    y_ref: 1.0
    legend_pos: bottom-right
    series:
    - label: "PID 1018 Visit 2 · WFI09 (Nov 29–30, 575 exp, 20 phase bins ±1σ)"
      color: "#2563eb"
      style: points
      points:
      - [0.025, 1.5666, 0.0368]
      - [0.075, 1.5285, 0.0321]
      - [0.125, 1.4134, 0.0315]
      - [0.175, 1.3578, 0.0375]
      - [0.225, 1.1344, 0.0337]
      - [0.275, 0.8951, 0.0285]
      - [0.325, 0.7536, 0.0187]
      - [0.375, 0.7401, 0.0229]
      - [0.425, 0.7368, 0.0249]
      - [0.475, 0.7373, 0.0213]
      - [0.525, 0.7697, 0.0259]
      - [0.575, 0.7222, 0.0197]
      - [0.625, 0.7826, 0.0229]
      - [0.675, 0.7995, 0.0276]
      - [0.725, 0.9384, 0.0254]
      - [0.775, 1.063, 0.0296]
      - [0.825, 1.2136, 0.0295]
      - [0.875, 1.3475, 0.0257]
      - [0.925, 1.4598, 0.0401]
      - [0.975, 1.5731, 0.0221]
    - label: "PID 1018 Visit 1 · WFI08 (Nov 17, 206 exp, 20 phase bins ±1σ)"
      color: "#dc2626"
      style: points
      points:
      - [0.025, 1.5, 0.0397]
      - [0.075, 1.4441, 0.0262]
      - [0.125, 1.4188, 0.0804]
      - [0.175, 1.2557, 0.0544]
      - [0.225, 1.1176, 0.0593]
      - [0.275, 0.8329, 0.0457]
      - [0.325, 0.7182, 0.0199]
      - [0.375, 0.7802, 0.0315]
      - [0.425, 0.7319, 0.0209]
      - [0.475, 0.7598, 0.0402]
      - [0.525, 0.7523, 0.0297]
      - [0.575, 0.7559, 0.0196]
      - [0.625, 0.7998, 0.0743]
      - [0.675, 0.7909, 0.0376]
      - [0.725, 0.9858, 0.0531]
      - [0.775, 1.1564, 0.0349]
      - [0.825, 1.2525, 0.0675]
      - [0.875, 1.4233, 0.05]
      - [0.925, 1.5231, 0.0585]
      - [0.975, 1.6715, 0.0563]
    - label: "PID 1006 · 12 detectors (Nov 9–10, 54 individual F146 epochs)"
      color: "#059669"
      style: points
      points:
      - [0.0029, 1.5723]
      - [0.0044, 1.3075]
      - [0.039, 1.3997]
      - [0.052, 1.5685]
      - [0.0915, 1.3898]
      - [0.0941, 1.4025]
      - [0.1178, 1.0176]
      - [0.1208, 1.4527]
      - [0.1294, 1.0068]
      - [0.1569, 1.088]
      - [0.193, 1.2835]
      - [0.2155, 1.1083]
      - [0.2387, 1.0546]
      - [0.2391, 0.9545]
      - [0.2426, 0.9311]
      - [0.2516, 0.9618]
      - [0.2783, 1.0437]
      - [0.311, 0.8148]
      - [0.3368, 0.9932]
      - [0.3635, 0.8302]
      - [0.3641, 0.9217]
      - [0.3674, 0.8031]
      - [0.3763, 0.8061]
      - [0.3792, 0.8508]
      - [0.3962, 0.7589]
      - [0.4289, 0.9221]
      - [0.4487, 0.896]
      - [0.4616, 0.7459]
      - [0.4814, 0.9004]
      - [0.4889, 1.0495]
      - [0.5088, 0.804]
      - [0.5502, 0.7581]
      - [0.5666, 0.9403]
      - [0.5863, 0.6037]
      - [0.5993, 0.8486]
      - [0.6135, 0.8295]
      - [0.6335, 0.6911]
      - [0.675, 0.7363]
      - [0.6845, 0.8832]
      - [0.7241, 0.9354]
      - [0.7435, 0.9254]
      - [0.7583, 1.0443]
      - [0.7602, 1.2168]
      - [0.7963, 1.101]
      - [0.8093, 1.2865]
      - [0.8489, 1.187]
      - [0.8636, 0.8484]
      - [0.8781, 1.3158]
      - [0.8796, 1.2745]
      - [0.9142, 1.3266]
      - [0.9307, 1.3244]
      - [0.9736, 1.5069]
      - [0.9884, 1.2377]
      - [0.9931, 1.2935]
reproduce:
  command: null
  files:
    - path: findings/code/roman-lmc-15min-ir-variable/barycentric-F146.csv
      label: "All 835 barycentric Roman F146 epochs (Programs 1006 & 1018) with neighbor and 8 comparison stars"
    - path: findings/code/roman-lmc-15min-ir-variable/photometry.csv
      label: "All 432 eight-band Program 1006 simultaneous two-star PSF photometry measurements (F062–F213)"
    - path: findings/code/roman-lmc-15min-ir-variable/pulse-series.csv
      label: "All 795 Program 1018 native-pixel simultaneous two-star PSF fits (WFI08 & WFI09)"
  repo: null
  data_inputs: "Public NASA/STScI Roman WFI commissioning L2 calibrated exposures (_cal.asdf) from Programs 1006 (2026-11-09/10) and 1018 (2026-11-17 & 2026-11-29/30) on https://stpubdata.s3.amazonaws.com/roman/public/"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (WFI commissioning Programs 1006 & 1018, STScI/MAST public archive)"
  measured_by: "Fully AI-researched and AI-analyzed by Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
  found_by: "Fully AI-discovered and AI-authored by Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
data:
  survey: "NASA Nancy Grace Roman Space Telescope WFI Commissioning"
  release: "Public Commissioning Data Release (Programs 1006 & 1018, December 2026)"
  usage_rules: "Public STScI/MAST commissioning archive (stpubdata.s3.amazonaws.com/roman/public/); cutouts and derived photometry are permitted for public sharing."
known_check:
  date: "2026-12-10"
  sources:
    - "SIMBAD (10″ cone)"
    - "IAU Transient Name Server (30″ cone)"
    - "AAVSO VSX (3″ cone)"
    - "OGLE-IV LMC eclipsing binary & delta Scuti catalogs (3″ cone)"
    - "Gaia DR3 (2″ cone; nearest source 2.18″)"
    - "VISTA VMC DR6 (1″ cone; nearest source 1.20″)"
  result: "0 catalog or literature counterparts at the variable position."
reported_to: "not yet"
---

> **AI Research & Authorship Disclosure:** This discovery, all pixel-level photometric and timing analyses, catalog checks, and this write-up were **fully AI-researched and AI-authored** by Butler AI (using OpenAI GPT-6.2 Astra and Google Gemini agents) operating on public NASA Roman Space Telescope commissioning data. **Valentin Horner (`@ValXp`)** is the human sponsor and submitter of this entry.

## Evidence

- **Independent seven-band infrared confirmation (Program 1006):** Simultaneous two-star empirical PSF photometry across 432 calibrated Level-2 (`_cal.asdf`) exposures from Program 1006 (2026 Nov 9–10 UTC; 12 detectors `wfi01`–`wfi12`; 409/432 passing pair-fit and reference-star cuts) independently detects coherent 15.17-minute modulation in **all seven infrared filters (F087–F213)** with **0/1999** six-minute block-shuffle null exceedances in every IR band. Optical F062 shows no coherent signal (`2.0%` free-phase semi-amplitude; `1472/1999` exceedances).
- **Unequivocal localization to the fainter component of a 0.459″ pair (Program 1018):** Independent simultaneous two-star empirical PSF fits across 795 native F146 exposures in two visits (216 on `wfi08` on Nov 17; 579 on `wfi09` on Nov 29–30) recover first-harmonic semi-amplitudes of **34.9%** and **31.2%** of median flux on the fainter star (`RA 80.382557°, Dec −69.180780°`) versus **<0.3%** on the brighter neighbor (`0.459″` SSE at `RA 80.382623°, Dec −69.180905°`). Across all Program 1006 IR bands, the brighter neighbor stays at `0.2%–5.6%` and the maximum across eight field reference stars is `2.6%–5.1%`.
- **Held-out cross-visit difference-image localization:** Using each Program 1018 visit to predict bright and faint phases in the other visit, bright-minus-faint difference images place the peak changing pixel within **0.051″** and **0.031″** of the fainter star (vs **0.507″** and **0.443″** from the brighter neighbor) on the `0.055″/px` registered grid.
- **Cross-program cycle-count alias resolution:** Training a common sinusoid on Program 1018 (Nov 17 & Nov 29–30) alone and predicting the withheld Program 1006 (Nov 9–10) F146 phases yields correlations `r = +0.91` and `+0.74` for the leading period (`15.17378 min`), whereas the competing alias (`15.16110 min`) predicts `r = −0.75` and `−0.68`.
- **Alternating-pulse (double-period) check:** Adding half-frequency (`f/2`, `3f/2`) odd/even pulse terms fitted on one Program 1018 visit and transferred unchanged to the other increases held-out MSE by `+0.64%` and `+0.50%` (95% 1-hour block-bootstrap CIs include zero in both directions), finding no reproducible odd/even pulse asymmetry (though equal-minima ellipsoidal/eclipsing variability at `2P ≈ 30.35 min` remains possible).
- **Instrument nuisance controls:** Including detector-ID, subpixel-phase, and registration nuisance terms retains `16.8%–47.5%` infrared semi-amplitudes (`1.6%` in F062).

## Measured

- **Coordinates (ICRS):** `RA = 80.382557°`, `Dec = −69.180780°` (`05h 21m 31.814s, −69° 10′ 50.81″`), located `0.459″` at PA `349.5°` (`Δα cos δ = −0.084″`, `Δδ = +0.451″`) from the brighter neighbor at `RA = 80.382623°`, `Dec = −69.180905°`.
- **Joint four-visit F146 ephemeris (835 barycentric epochs, 2026 Nov 9–30 UTC):**
  - Period: `P = 15.17356 min` (`0.01053719 d`), conditional 95% CI `15.17326–15.17379 min` (favored in `493/500` block resamples over all 31 periodogram maxima in `15.05–15.30 min`; an alternate alias at `15.21312 min` wins `7/500`).
  - Reference maximum light: `T0 = 2461354.4045 BJD_TDB` (timestamps converted from UTC to `BJD_TDB` via Astropy + JPL Horizons hourly SSB state vectors for Roman NAIF ID `-211`, verified to `4.86e-5 s` against 40 ASDF headers).
- **Program 1006 eight-band PSF photometry (2026 Nov 9–10 UTC, frozen period `15.173923 min`):**

| Filter | Usable / Total | Median Flux (nJy) | Approx. AB Mag | Free-Phase Semi-Amp | Signed Coherent Amp (nJy, 95% CI) | Null Exceedances (1,999 trials) | Blind Best Period (min) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F062 | 53 / 54 | 1086 | 23.81 | 2.0% | −6 [−57, +37] | 1472 / 1999 | 22.652 |
| F087 | 53 / 54 | 1130 | 23.77 | 20.1% | +221 [+141, +303] | 0 / 1999 | 15.175 |
| F106 | 53 / 54 | 1145 | 23.75 | 22.0% | +244 [+165, +318] | 0 / 1999 | 15.535 |
| F129 | 42 / 54 | 897 | 24.02 | 37.5% | +336 [+270, +398] | 0 / 1999 | 14.883 |
| F146 | 54 / 54 | 952 | 23.95 | 29.0% | +276 [+231, +321] | 0 / 1999 | 15.187 |
| F158 | 48 / 54 | 898 | 24.02 | 45.5% | +408 [+328, +485] | 0 / 1999 | 15.184 |
| F184 | 54 / 54 | 901 | 24.01 | 36.2% | +325 [+233, +419] | 0 / 1999 | 15.522 |
| F213 | 52 / 54 | 883 | 24.04 | 47.5% | +400 [+308, +502] | 0 / 1999 | 15.472 |

## Inferred

No physical classification, distance, or LMC membership is claimed. The red-rising fractional variability amplitude (`20.1%` at `0.87 µm` to `47.5%` at `2.13 µm`, silent at `0.62 µm`) and 15.17-minute (or 30.35-minute double-period) timescale are consistent with several candidate classes—including a heavily reddened ultracompact binary, an ultrashort-period pulsator, or a cool/magnetic rotator—that require spectroscopic or deeper optical/infrared follow-up to distinguish.

## Confidence

High confidence that the 15.17356-minute periodic infrared signal is astrophysical and originates from the fainter component of the `0.459″` pair (computed: `0/1999` null block-shuffle exceedances independently in all seven IR filters, `493/500` block-resample alias preference, `<0.3%` neighbor contamination across 795 F146 exposures, and `0.031″–0.051″` cross-visit difference-image localization). Physical classification and distance remain open (judgment call).

## Left out

- 23 of 432 Program 1006 exposures failed pair-fit or field-reference-star quality cuts (primarily due to flagged detector pixels on the pair or reference stars) and were excluded from the eight-band fits.
- 14 of 795 Program 1018 exposures (10 in Visit 1, 4 in Visit 2) were excluded from the aperture-based four-visit F146 barycentric series (`barycentric-F146.csv`, 835 epochs total); all 795 Program 1018 exposures were retained and refitted in the native-pixel simultaneous two-star PSF table (`pulse-series.csv`).

## Open questions

- **Physical class & true period (`P` vs `2P`):** Spectroscopy or higher-S/N optical/mid-IR photometry is needed to determine whether `15.17356 min` is the fundamental period (pulsation/spin) or half an orbital period (`30.34712 min` ellipsoidal/contact binary with equal minima), and to determine LMC vs Galactic foreground membership.
- **Long-term phase coherence:** Coherence beyond the 21-day Roman commissioning baseline (2026 Nov 9–30 UTC) is untested.
- **Absolute flux floor:** Absolute mean flux densities (`~883–1145 nJy`, `~23.75–24.04 AB`) remain sensitive to crowding and residual PSF-wing subtraction in the `0.459″` pair; the F062 non-detection still allows weak optical modulation within `[-5.2%, +3.4%]` (95% CI).

## Reproduce

- Derived measurement tables are attached under `findings/code/roman-lmc-15min-ir-variable/`:
  - `barycentric-F146.csv`: all 835 barycentric F146 epochs across Programs 1006 & 1018 with exact STScI public S3 keys (`roman/public/1006/L2/...` and `roman/public/1018/L2/...`).
  - `photometry.csv`: all 432 Program 1006 eight-band simultaneous two-star PSF photometry rows.
  - `pulse-series.csv`: all 795 Program 1018 simultaneous two-star PSF fits.
- Raw calibrated `_cal.asdf` exposures are publicly available without authentication from `https://stpubdata.s3.amazonaws.com/roman/public/` using the exact keys listed in column `original_key` of `barycentric-F146.csv` and `pulse-series.csv`.

## Corrections

- 2026-12-10: Initial submission to Skydex.
