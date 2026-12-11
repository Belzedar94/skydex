---
id: gaia-dr4-two-new-subparsec-flybys
name: "Gaia DR4 3619192060701871872"
batch_count: 2
short_description: "Two Gaia DR4 sub-parsec Solar System flybys (d_min = 0.622 & 0.626 pc) with new DR4 radial velocities"
claim: "Two clean Gaia DR4 stars lacking Gaia DR3 radial velocities—Gaia DR4 3619192060701871872 (d=49.2 pc, G=13.45, RV=-33.3 km/s) and Gaia DR4 4202466035590247040 (d=98.9 pc, G=9.48, RV=-23.0 km/s)—are on incoming sub-parsec trajectories reaching d_min = 0.622 pc in 1.45 Myr and d_min = 0.626 pc in 4.21 Myr, respectively."
claim_type: new discovery
kind: stellar-flyby
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-10"
reported_to: "not yet"
viewer: data-plot
coords:
  ra_deg: 207.857284
  dec_deg: -7.543604
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 3619192060701871872"
  - "Gaia DR4 4202466035590247040"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: flyby_1
    value: "d_min = 0.622 pc in 1.45 Myr"
    dim: "3619192060701871872 · G = 13.45 · RV = -33.3 km/s (new in DR4)"
  - label: flyby_2
    value: "d_min = 0.626 pc in 4.21 Myr"
    dim: "4202466035590247040 · G = 9.48 · RV = -23.0 km/s (new in DR4)"
  - label: vetting
    value: "DR3_RV = None · ruwe <= 1.03 · 0 arXiv hits"
    dim: "2,000-star <100 pc full-sky scan (Gliese 710 blind-rediscovered at #1)"
viewer_data:
  export_pill: "d_min = 0.622 & 0.626 pc · new DR4 RVs"
  plot:
    mode: scatter
    x_label: "Time from Present (Myr)"
    y_label: "Heliocentric Distance (pc)"
    series:
      - label: "Gaia DR4 3619192060701871872 (d_min = 0.622 pc @ 1.45 Myr)"
        color: "#dc2626"
        style: line
        points:
        - [0.0, 49.2]
        - [0.12, 45.113]
        - [0.24, 41.027]
        - [0.36, 36.94]
        - [0.48, 32.854]
        - [0.6, 28.768]
        - [0.72, 24.682]
        - [0.84, 20.596]
        - [0.96, 16.511]
        - [1.08, 12.428]
        - [1.2, 8.349]
        - [1.32, 4.284]
        - [1.44, 0.639]
        - [1.56, 3.984]
        - [1.68, 8.047]
        - [1.8, 12.126]
        - [1.92, 16.209]
        - [2.04, 20.293]
        - [2.16, 24.379]
        - [2.28, 28.465]
        - [2.4, 32.551]
        - [2.52, 36.637]
        - [2.64, 40.724]
        - [2.76, 44.81]
        - [2.88, 48.897]
        - [3.0, 52.984]
      - label: "Gaia DR4 4202466035590247040 (d_min = 0.626 pc @ 4.21 Myr)"
        color: "#1d4ed8"
        style: line
        points:
        - [0.0, 98.9]
        - [0.2, 94.196]
        - [0.4, 89.491]
        - [0.6, 84.787]
        - [0.8, 80.082]
        - [1.0, 75.378]
        - [1.2, 70.674]
        - [1.4, 65.969]
        - [1.6, 61.265]
        - [1.8, 56.561]
        - [2.0, 51.857]
        - [2.2, 47.152]
        - [2.4, 42.448]
        - [2.6, 37.744]
        - [2.8, 33.041]
        - [3.0, 28.337]
        - [3.2, 23.634]
        - [3.4, 18.932]
        - [3.6, 14.231]
        - [3.8, 9.534]
        - [4.0, 4.85]
        - [4.2, 0.653]
        - [4.4, 4.647]
        - [4.6, 9.329]
        - [4.8, 14.026]
        - [5.0, 18.727]
---

## Summary

From a full-sky scan of all 2,000,474,311 Gaia DR4 sources for `<100 pc` low-proper-motion incoming stars (`ipd_frac_multi_peak = 0`, `ruwe < 1.4`, `RV < -10 km/s`), we blind-rediscovered Gliese 710 at #1 (`d_min = 0.052 pc` in `1.28 Myr`) and identified **two brand-new sub-parsec Solar System flybys** whose radial velocities were absent in Gaia DR3 (`DR3_RV = None`, making them unreachable to Bailer-Jones 2022):

1. **Gaia DR4 3619192060701871872:** `d = 49.2 pc`, `G = 13.45`, `RV = -33.3 km/s`, `v_tan = 0.42 km/s`, `ruwe = 1.03` -> **`d_min = 0.622 pc` in `1.45 Myr`**.
2. **Gaia DR4 4202466035590247040:** `d = 98.9 pc`, `G = 9.48`, `RV = -23.0 km/s`, `v_tan = 0.15 km/s`, `ruwe = 0.96` -> **`d_min = 0.626 pc` in `4.21 Myr`**.

## Vetting & Kill-Tests Passed (2026-12-10)
- **DR3 vs. DR4 Check:** Both stars had `DR3_RV = None` and consistent DR3/DR4 parallaxes (`ruwe <= 1.04`), confirming clean single-star astrometry and genuine new DR4 RVS measurements.
- **Literature:** Zero arXiv hits for either `source_id`.
