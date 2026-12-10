---
id: tic-185167010-oscillations
name: Nine TESS sectors resolve the oscillation spacing of TIC 185167010
short_description: Five peaks repeat at 8.70 µHz spacing in the aperture of a known oscillating red giant.
claim: Nine TESS sectors give an oscillation envelope centered at 102 µHz and five radial-like peaks spaced by 8.695 µHz in the TIC 185167010 aperture.
claim_type: revised measurement
kind: red-giant asteroseismology
moving: false
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-10"
viewer: figure
coords: {ra_deg: 128.57711627886064, dec_deg: -39.870024377451585}
identifiers: ["TIC 185167010", "Gaia DR3 5528575842938066688"]
images:
  fov_arcsec: 90
  survey: auto
  figure: findings/assets/tic-185167010-oscillations/seismology.webp
  figure_caption: The broad power envelope and five oscillation peaks in two groups of TESS observations. The later four sectors use peak windows fixed from the earlier five.
summary_rows:
  - {label: "Envelope center", value: "102 µHz", dim: "working sensitivity ±4 µHz"}
  - {label: "Large spacing", value: "8.70 µHz", dim: "working sensitivity ±0.17 µHz"}
  - {label: "Previous envelope center", value: "65.2 ± 10.3 µHz", dim: "Hon et al. 2021"}
reproduce:
  command: python3 findings/code/tic-185167010-oscillations/measure.py
  files:
    - {label: "Periodograms, split measurements and figure", path: findings/code/tic-185167010-oscillations/measure.py}
    - {label: "Detrended TESS photometry for all nine sectors", path: findings/code/tic-185167010-oscillations/light-curves.csv}
    - {label: "Raw input URLs for seven QLP products and two TESScut cutouts", path: findings/code/tic-185167010-oscillations/products.csv}
  data_inputs: MAST QLP target 185167010 in sectors 8, 34, 35, 61, 62, 88 and 89. Public TESS full-frame images via 9 by 9 pixel TESScut requests in sectors 109 and 110.
credit:
  observed_by: NASA TESS mission
  measured_by: "Rob Sneiderman (@Robby955) using TESS, MIT QLP and MAST TESScut products"
  found_by: "Hon et al. (2021) identified the oscillations. Rob Sneiderman (@Robby955) measured the nine-sector envelope and spacing."
data:
  survey: TESS
  release: Public QLP light curves and TESScut full-frame images
  usage_rules: Derived photometry and original analysis. Archive product links and credits appear below.
known_check:
  date: "2026-12-10"
  sources: [Hon et al. 2021 Table 1, Theodoridis et al. Table 2]
  result: Hon reports an oscillation detection and a 65.2 µHz center. Theodoridis uses this value for the source. The measurement here compares nine TESS sectors and tests a fixed series of peak windows in later seasons.
reported_to: not yet
---

## Evidence

Hon et al. identified oscillations in this red giant and reported a frequency of maximum power (νmax) of 65.2 ± 10.3 µHz. That number has already entered another analysis. Theodoridis et al. list it alongside a seismic host mass of 0.9058 ± 0.0502 solar masses for this TIC. A nine-sector measurement therefore matters to anyone using the published host parameters. [Hon catalog row](https://vizier.cfa.harvard.edu/viz-bin/VizieR-5?-source=J/ApJ/919/131/table1&recno=65335) · [Theodoridis et al. Table 2](https://zenodo.org/records/18050974)

Gaia also already lists a binary orbit for this source (DR3 SB1, 291.2 days). The present measurement concerns the oscillations in its TESS aperture. [Gaia DR3 orbital solutions](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_non--single_stars_tables/ssec_dm_nss_two_body_orbit.html)

The fitted oscillation envelope is centered near 102 µHz in both the earlier five sectors and the later four. Five peaks recur at the frequencies selected from the earlier data. The later power spectra had previously been inspected for broad envelopes. The peak spacing and windows were fixed before measuring the later peaks.

![The nine-sector envelope and the oscillation peaks in earlier and later TESS observations](assets/tic-185167010-oscillations/seismology.webp)

## Measured

The first five sectors (8, 34–35 and 61–62) give an envelope center of 101.88 µHz and a spacing of 8.677 µHz. In sectors 88–89 and 109–110 those measurements are 101.58 and 8.722 µHz, respectively. Combining all nine sectors gives a center of 102.05 µHz and a spacing of 8.695 µHz.

The five all-sector maxima are 88.350, 97.150, 105.725, 114.400 and 123.200 µHz. A straight line through their relative orders gives the spacing. The envelope center comes from a separate fit to the broadband spectrum. It includes granulation, a white-noise floor and finite-integration attenuation.

## Inferred

A large acoustic spacing (Δν) near 8.70 µHz is consistent with successive radial orders in the measured spectrum. This identifies an observable that can be used to revisit the stellar density. Calculating a revised mass would require a stellar model and assumptions about which source supplies the light.

## Confidence

The spacing recurs in disjoint observing seasons. Across alternate extraction, background models and fitted frequency intervals, full-sample envelope centers span 100.02–103.03 µHz. Whole-season resampling conditional on the five peak windows gives a 2.5th–97.5th percentile range of 8.54–8.73 µHz. Five observing seasons limit uncertainty calibration. The ±4 µHz and ±0.17 µHz values above are working sensitivity allowances.

## Left out

We used quality-zero samples with positive finite flux, binned to 30 minutes. We divided out a centered two-day running median and removed excursions exceeding seven scaled median absolute deviations. Sectors 109 and 110 use a local 1.6-pixel-radius aperture with background estimated from the fainter half of the pixels beyond three pixels from the target. TESS apertures can include multiple stars. The analysis makes no companion classification.

## Open questions

Mode identification remains conditional. Searches allowing different peak patterns also give aliases near 4.4 and 13.05 µHz. Subpixel source attribution and the implications for the published host mass remain open. Independent time series or resolved spectroscopy would help distinguish these possibilities.

## Reproduce

From the repository root, run the following in a Python environment with NumPy, SciPy and Astropy. Matplotlib and Pillow enable the optional figure. The input CSV contains 9,677 timestamped fluxes in parts per million. The script starts with the detrended fluxes, computes Lomb–Scargle spectra at the measured timestamps, averages power by season and prints the measurements and individual peak locations. It replays the fixed-window measurement. The extraction, wider spacing search and uncertainty sensitivity runs are described above and are outside this compact replay.

```sh
python3 findings/code/tic-185167010-oscillations/measure.py
python3 findings/code/tic-185167010-oscillations/measure.py --figure seismology.webp
```

The original public product links are in the manifest. QLP corrected flux was used when available in the seven pipeline light curves. [Product manifest](code/tic-185167010-oscillations/products.csv) · [MIT QLP at MAST](https://archive.stsci.edu/hlsp/qlp) · [TESScut at MAST](https://mast.stsci.edu/tesscut/)

## Corrections

Initial measurement, 2026-12-10.
