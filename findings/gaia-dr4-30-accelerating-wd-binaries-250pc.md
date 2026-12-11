---
id: gaia-dr4-30-accelerating-wd-binaries-250pc
name: "Gaia DR4 4557629495620225792"
batch_count: 30
short_description: "Volume-limited Gaia DR4 census of 30 accelerating <250 pc white dwarf binaries missed by the NSS pipeline"
claim: "Thirty isolated, SIMBAD-unpublished, AllWISE W1-undetected white dwarfs within 250 pc (led by Gaia DR4 4557629495620225792, dpm = 15.54 mas/yr, ipd_harm = 0.02) show strong DR3-to-DR4 astrometric acceleration (RUWE >= 2.0, up to 12.57) yet lack any solution in gaiadr4.nss_two_body_orbit or nss_acceleration_astro."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-10"
reported_to: "submitted to AAS RNAAS (ms_id=162122) and Zenodo (DOI: 10.5281/zenodo.25070507)"
viewer: data-plot
coords:
  ra_deg: 264.285280
  dec_deg: 24.339834
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 4557629495620225792"
  - "Gaia DR4 1684128763493271040"
  - "Gaia DR4 6327970313008070784"
  - "Gaia DR4 5793586530680665088"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: lead
    value: "dpm = 15.54 mas/yr (8.3 km/s)"
    dim: "d = 113.0 pc · RUWE 2.43 -> 6.19 · ipd_harm = 0.02"
  - label: census
    value: "30 isolated <250 pc WDs"
    dim: "3 unresolved accelerators + 27 partially resolved DWDs"
  - label: vetting
    value: "0 <3\" blends · 30/30 W1=None · 0 binary refs"
    dim: "Gaia DR4 TAP + DR3 + SIMBAD has_ref + AllWISE (2026-12-10)"
viewer_data:
  export_pill: "N=30 <250 pc WDs · dpm up to 15.54 mas/yr"
  plot:
    mode: scatter
    x_label: "Gaia DR4 ipd_gof_harmonic_amplitude"
    y_label: "DR3 -> DR4 Proper-Motion Shift dpm (mas/yr)"
    series:
      - label: "Subpop A: Unresolved rapid accelerators (N=3, ipd_harm < 0.15)"
        color: "#dc2626"
        style: points
        points:
        - [0.02, 15.54]
        - [0.05, 8.48]
        - [0.01, 2.77]
      - label: "Subpop B: Partially resolved DWD candidates (N=27, ipd_harm >= 0.15)"
        color: "#1d4ed8"
        style: points
        points:
        - [3.14, 0.63]
        - [2.48, 0.75]
        - [0.99, 4.62]
        - [0.98, 3.23]
        - [0.94, 2.75]
        - [2.02, 0.7]
        - [1.81, 2.65]
        - [2.08, 0.66]
        - [1.42, 7.6]
        - [2.06, 1.25]
        - [1.08, 1.35]
        - [0.62, 6.72]
        - [1.83, 1.49]
        - [1.16, 0.51]
        - [2.08, 0.89]
        - [2.27, 2.45]
        - [1.6, 0.86]
        - [1.67, 1.94]
        - [1.68, 3.64]
        - [1.87, 0.98]
        - [1.81, 0.54]
        - [1.42, 1.58]
        - [2.0, 1.1]
        - [2.26, 1.48]
        - [2.74, 1.13]
        - [3.08, 1.08]
        - [1.71, 0.35]
---

## Summary

From a full-sky scan of all 2,000,474,311 Gaia DR4 sources, we identified a volume-limited sample of **30 isolated, previously unpublished `<250 pc` accelerating white dwarf binaries** (`RUWE >= 2.0`, up to `12.57`; `ipd_frac_multi_peak = 0`; `visibility_periods_used >= 18`) that lack any solution in `gaiadr4.nss_two_body_orbit` or `gaiadr4.nss_acceleration_astro`.

- **Preprint & Full 30-Star CSV:** [Zenodo 10.5281/zenodo.25070507](https://zenodo.org/records/25070507) (submitted to AAS RNAAS, `ms_id=162122`).

## Two Physical Subpopulations

1. **Subpopulation A — Unresolved Rapid Accelerators (`N = 3`, `ipd_gof_harmonic_amplitude < 0.15`):**
   - **Gaia DR4 4557629495620225792** (`113.0 pc`, DA, `G = 17.95`, `BP-RP = -0.27`, `RUWE: 2.43 -> 6.19`, `dpm = 15.54 mas/yr` = `8.3 km/s`, `ipd_harm = 0.02`, 0 arXiv hits)
   - **Gaia DR4 1684128763493271040** (`128.9 pc`, DC, `G = 18.43`, `RUWE: 1.64 -> 2.94`, `dpm = 8.48 mas/yr`, `ipd_harm = 0.05`, 0 arXiv hits)
   - **Gaia DR4 6626657040444220928** (`210.0 pc`, DA, `G = 17.31`, `RUWE: 1.49 -> 2.12`, `dpm = 2.77 mas/yr`, `ipd_harm = 0.01`, 0 arXiv hits)
2. **Subpopulation B — Partially Resolved Intermediate Binaries (`N = 27`, `ipd_gof_harmonic_amplitude = 0.62–3.14`):**
   - Led by **6327970313008070784** (`92.8 pc`, `RUWE: 4.42 -> 12.57`, `dpm = 7.60 mas/yr`), **2931128885321830400** (`106.1 pc`, `dpm = 6.72 mas/yr`), and **5793586530680665088** (`70.4 pc`, `RUWE: 3.14 -> 5.73`).

## Vetting & Kill-Tests Passed (2026-12-10)

- **SIMBAD `has_ref` Bibliography Audit (Rule 13):** J2000 back-propagated `15"` SIMBAD TAP `has_ref` queries removed 7 previously published binary systems (Sirius B, two Munday+2024 DWDs, GD 185, Ross 137) plus 1 source near bright HD 46500. All 30 remaining WDs have zero prior binary publications.
- **Close-Neighbor Blend Audit (`<3"`):** Batched Gaia DR4 cone searches removed 6 candidates with neighbors within `3"` (`dG <= 2.5`), leaving 30 isolated WDs with zero close blending neighbors.
- **AllWISE Infrared Vetting:** J2010 back-propagated AllWISE queries return `W1` non-detections (`W1 >= 17 mag`) for all 30 targets, ruling out luminous early/mid M-dwarf companions.
- **DR3->DR4 Trajectory:** Independent DR3 and DR4 astrometry confirms genuine orbital curvature growth and multi-mas/yr proper-motion acceleration.
