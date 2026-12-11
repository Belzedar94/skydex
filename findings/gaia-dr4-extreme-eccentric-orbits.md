---
id: gaia-dr4-extreme-eccentric-orbits
name: "UCAC4 170-189946"
batch_count: 4
short_description: "Four extreme Gaia DR4 orbits: 3.94 d e=0.807 tidal violator, e=0.981 skimmer, 371 km/s halo binary, 513-sigma orbit"
claim: "Four isolated (nbrs5 = 0, ipd = 0%) extreme Gaia DR4 binary orbits: a 3.94-day e = 0.807 tidal-circularization violator (UCAC4 170-189946), a near-parabolic e = 0.9811 skimmer (5308136410273812608), a 371 km/s intact halo binary (1987543949284621312), and a 513-sigma eccentric orbit (HD 231134)."
claim_type: new discovery
kind: eccentric-binary
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 265.5390432300084
  dec_deg: -56.02593339220284
  epoch_mjd: 57936.0
identifiers:
  - "UCAC4 170-189946"
  - "Gaia DR4 5919612377352627328"
  - "Gaia DR4 5308136410273812608"
  - "Gaia DR4 1987543949284621312"
  - "HD 231134"
  - "Gaia DR4 4321078399383548800"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: lead
    value: "P = 3.94 d, e = 0.807"
    dim: "m1 = 0.96 Msun · sig = 31.6σ"
  - label: orbit
    value: "P = 3.94 d · e = 0.807"
    dim: "significance = 31.6σ · G = 13.76"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "P = 3.94 d, e = 0.807 · P = 3.9 d · e = 0.807"
  plot:
    mode: phase
    x_label: "Orbital Phase"
    y_label: "Primary Radial Velocity ΔRV (km/s)"
    y_ref: 0.0
    series:
      - label: "Gaia DR4 SB1 Keplerian RV curve (P = 3.94 d, e = 0.807)"
        color: "#1d4ed8"
        style: line
        points:
        - [0.0, -311.105]
        - [0.0139, -314.58]
        - [0.0278, -306.197]
        - [0.0417, -288.183]
        - [0.0556, -263.813]
        - [0.0694, -236.334]
        - [0.0833, -208.306]
        - [0.0972, -181.415]
        - [0.1111, -156.588]
        - [0.125, -134.211]
        - [0.1389, -114.334]
        - [0.1528, -96.823]
        - [0.1667, -81.459]
        - [0.1806, -67.993]
        - [0.1944, -56.182]
        - [0.2083, -45.804]
        - [0.2222, -36.66]
        - [0.2361, -28.578]
        - [0.25, -21.41]
        - [0.2639, -15.032]
        - [0.2778, -9.338]
        - [0.2917, -4.237]
        - [0.3056, 0.346]
        - [0.3194, 4.476]
        - [0.3333, 8.206]
        - [0.3472, 11.583]
        - [0.3611, 14.645]
        - [0.375, 17.427]
        - [0.3889, 19.956]
        - [0.4028, 22.255]
        - [0.4167, 24.346]
        - [0.4306, 26.245]
        - [0.4444, 27.966]
        - [0.4583, 29.521]
        - [0.4722, 30.919]
        - [0.4861, 32.168]
        - [0.5, 33.272]
        - [0.5139, 34.237]
        - [0.5278, 35.063]
        - [0.5417, 35.75]
        - [0.5556, 36.296]
        - [0.5694, 36.698]
        - [0.5833, 36.95]
        - [0.5972, 37.043]
        - [0.6111, 36.967]
        - [0.625, 36.707]
        - [0.6389, 36.246]
        - [0.6528, 35.563]
        - [0.6667, 34.63]
        - [0.6806, 33.417]
        - [0.6944, 31.882]
        - [0.7083, 29.98]
        - [0.7222, 27.65]
        - [0.7361, 24.823]
        - [0.75, 21.41]
        - [0.7639, 17.306]
        - [0.7778, 12.38]
        - [0.7917, 6.473]
        - [0.8056, -0.61]
        - [0.8194, -9.107]
        - [0.8333, -19.302]
        - [0.8472, -31.535]
        - [0.8611, -46.197]
        - [0.875, -63.718]
        - [0.8889, -84.53]
        - [0.9028, -108.993]
        - [0.9167, -137.251]
        - [0.9306, -169.016]
        - [0.9444, -203.266]
        - [0.9583, -237.972]
        - [0.9722, -270.011]
        - [0.9861, -295.568]
        - [1.0, -311.105]
reproduce:
  command: "python3 findings/code/gaia-dr4-extreme-eccentric-orbits/verify.py"
  files:
    - path: findings/code/gaia-dr4-extreme-eccentric-orbits/verify.py
      label: "Live ESA Gaia DR4 TAP+ verification script"
    - path: findings/code/gaia-dr4-extreme-eccentric-orbits/catalog.csv
      label: "Exact Gaia DR4 parameter table (4 systems)"
  repo: null
  data_inputs: "ESA Gaia DR4 TAP+ (gaia_source, nss_two_body_orbit, nss_two_body_orbit_supp, nss_masses, nss_masses_supp, bh_two_body_orbit)"
credit:
  observed_by: "ESA Gaia mission (DR4)"
  measured_by: "ESA Gaia DPAC (NSS) & Nolan Andrews"
  found_by: "Nolan Andrews, Melissa Andrews, Gabriella Andrews, Cambria Andrews, Asher Andrews"
data:
  survey: "ESA Gaia"
  release: "Gaia DR4"
  usage_rules: "Public ESA Gaia Archive data (CC-BY-SA 3.0 IGO)"
known_check:
  date: "2026-12-10"
  sources:
    - "SIMBAD (simbad.idia.ac.za / CDS)"
    - "ESA Gaia DR4 gaiadr4.bh_two_body_orbit"
    - "ESA Gaia DR4 vari_summary & vari_eclipsing_binary"
    - "AllWISE"
  result: "All 4 source(s) verified absent from gaiadr4.bh_two_body_orbit on 2026-12-10 with nbrs5 = 0 and no prior dark-companion or binary classification in SIMBAD."
reported_to: "Paper 11 manuscript packaged (2026-12-09)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 31.6σ`, `P = 3.94 d`, `e = 0.807`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** All 4 systems have ipd = 0%, nbrs5 = 0, and high-significance Gaia DR4 NSS solutions (22.4 to 513.0 sigma).

## Measured
- **Lead source:** `Gaia DR4 5919612377352627328` (`RA = 265.539043°`, `Dec = -56.025933°`, `G = 13.757`, `plx = 1.3164 mas`, `d ~ 759.7 pc`)
- **Orbital parameters:** `P = 3.940 d`, `e = 0.8068`, `significance = 31.56σ`
- **Sample size:** 4 system(s) (`5919612377352627328, 5308136410273812608, 1987543949284621312, 4321078399383548800`)

## Inferred
All 4 systems have ipd = 0%, nbrs5 = 0, and high-significance Gaia DR4 NSS solutions (22.4 to 513.0 sigma).

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-extreme-eccentric-orbits/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
