---
id: gaia-dr4-mass-gap-bh-pair
name: "Gaia DR4 5270815309109405696"
batch_count: 2
short_description: "Two uncatalogued G/K dwarfs orbiting 2.84-3.16 Msun mass-gap black hole candidates outside bh_two_body_orbit"
claim: "Two SIMBAD-uncatalogued, IR-quiet (W1-W2 = -0.060/-0.055), isolated Gaia DR4 stars (5270815309109405696 and 65932871892708480) host 3.16 and 2.84 Msun lower mass-gap dark companion candidates outside gaiadr4.bh_two_body_orbit, with flat TESS light curves."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 120.15965601085503
  dec_deg: -68.68217343716537
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 5270815309109405696"
  - "Gaia DR4 65932871892708480"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: lead
    value: "m2 = 3.16 Msun"
    dim: "m1 = 1.05 Msun · sig = 11.0σ"
  - label: orbit
    value: "P = 48.33 d · e = 0.317"
    dim: "significance = 11.0σ · G = 15.17"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "m2 = 3.16 Msun · P = 48.3 d · e = 0.317"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 48.3 d, e = 0.317)"
        color: "#1d4ed8"
        style: line
        points:
        - [0.0855, 0.0492]
        - [0.1014, 0.0262]
        - [0.1161, 0.003]
        - [0.1297, -0.0205]
        - [0.142, -0.044]
        - [0.1529, -0.0673]
        - [0.1624, -0.0903]
        - [0.1703, -0.1128]
        - [0.1766, -0.1346]
        - [0.1812, -0.1556]
        - [0.1842, -0.1755]
        - [0.1855, -0.1943]
        - [0.185, -0.2118]
        - [0.1829, -0.2278]
        - [0.179, -0.2423]
        - [0.1735, -0.2551]
        - [0.1664, -0.2661]
        - [0.1577, -0.2753]
        - [0.1475, -0.2826]
        - [0.1359, -0.2878]
        - [0.1229, -0.2911]
        - [0.1087, -0.2924]
        - [0.0933, -0.2915]
        - [0.077, -0.2887]
        - [0.0597, -0.2838]
        - [0.0418, -0.2769]
        - [0.0231, -0.2681]
        - [0.004, -0.2574]
        - [-0.0154, -0.245]
        - [-0.035, -0.2308]
        - [-0.0547, -0.2151]
        - [-0.0742, -0.1979]
        - [-0.0935, -0.1794]
        - [-0.1123, -0.1596]
        - [-0.1306, -0.1389]
        - [-0.1483, -0.1172]
        - [-0.1651, -0.0949]
        - [-0.1809, -0.072]
        - [-0.1957, -0.0487]
        - [-0.2093, -0.0252]
        - [-0.2216, -0.0017]
        - [-0.2325, 0.0216]
        - [-0.2419, 0.0446]
        - [-0.2498, 0.0671]
        - [-0.2561, 0.0889]
        - [-0.2608, 0.1098]
        - [-0.2638, 0.1298]
        - [-0.265, 0.1486]
        - [-0.2646, 0.166]
        - [-0.2624, 0.1821]
        - [-0.2586, 0.1965]
        - [-0.2531, 0.2093]
        - [-0.246, 0.2204]
        - [-0.2372, 0.2296]
        - [-0.227, 0.2368]
        - [-0.2154, 0.2421]
        - [-0.2024, 0.2454]
        - [-0.1882, 0.2466]
        - [-0.1729, 0.2458]
        - [-0.1565, 0.2429]
        - [-0.1393, 0.238]
        - [-0.1213, 0.2312]
        - [-0.1027, 0.2224]
        - [-0.0836, 0.2117]
        - [-0.0642, 0.1992]
        - [-0.0446, 0.1851]
        - [-0.0249, 0.1694]
        - [-0.0054, 0.1522]
        - [0.0139, 0.1336]
        - [0.0328, 0.1139]
        - [0.0511, 0.0932]
        - [0.0687, 0.0715]
        - [0.0855, 0.0492]
reproduce:
  command: "python3 findings/code/gaia-dr4-mass-gap-bh-pair/verify.py"
  files:
    - path: findings/code/gaia-dr4-mass-gap-bh-pair/verify.py
      label: "Live ESA Gaia DR4 TAP+ verification script"
    - path: findings/code/gaia-dr4-mass-gap-bh-pair/catalog.csv
      label: "Exact Gaia DR4 parameter table (2 systems)"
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
  result: "All 2 source(s) verified absent from gaiadr4.bh_two_body_orbit on 2026-12-10 with nbrs5 = 0 and no prior dark-companion or binary classification in SIMBAD."
reported_to: "RNAAS manuscript packaged (Paper 17, 2026-12-10)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 11.0σ`, `P = 48.33 d`, `e = 0.317`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** 65932871892708480 (K-dwarf m1 = 0.73 Msun, m2 = 2.84 Msun, i = 87.8 deg) is independently confirmed at 13.1 sigma in blind Gaia DR4 EpochAstrometry with rock-flat TESS S43-S44 photometry (MAD = 0.55%).

- **Independent NASA X-ray & TESS phase check (2026-12-10):** Confirmed zero X-ray point source within 1 arcmin for both systems in NASA *Swift*-XRT (`2SXPS`) and ROSAT (`2RXS`). For `65932871892708480` (`i = 87.8°`), periastron (`JD 2459520.93`) landed inside TESS Sector 44 (`68.5%` orbital phase coverage across S43–S44 at `0.55%` MAD), ruling out deep stellar eclipses across two-thirds of the orbit.

- **Wave-3 eRASS1 X-ray & 3D supernova-kick kinematics (2026-12-10):** Confirmed zero X-ray detection in SRG/eROSITA `eRASS1` (`~1e-14 erg/s/cm2`) for `5270815309109405696`. Gaia DR4 6D Galactic kinematics yield elevated 3D peculiar velocities `v_pec = 50.3 km/s` (`65932871892708480`) and `86.3 km/s` (`5270815309109405696`), corresponding to natal-kick inversions `v_kick ~ 63 km/s` and `115 km/s` — matching the expected lower mass-gap black-hole kick regime.

## Measured
- **Lead source:** `Gaia DR4 5270815309109405696` (`RA = 120.159656°`, `Dec = -68.682173°`, `G = 15.169`, `plx = 1.0113 mas`, `d ~ 988.8 pc`)
- **Orbital parameters:** `P = 48.327 d`, `e = 0.3175`, `significance = 10.97σ`
- **Sample size:** 2 system(s) (`5270815309109405696, 65932871892708480`)

## Inferred
65932871892708480 (K-dwarf m1 = 0.73 Msun, m2 = 2.84 Msun, i = 87.8 deg) is independently confirmed at 13.1 sigma in blind Gaia DR4 EpochAstrometry with rock-flat TESS S43-S44 photometry (MAD = 0.55%).

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-mass-gap-bh-pair/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
- `2026-12-10`: Added independent NASA HEASARC *Swift*-XRT (`2SXPS`) / ROSAT (`2RXS`) X-ray non-detection for both systems and TESS S43–S44 orbital phase-coverage verification for `65932871892708480`.
- `2026-12-10`: Added SRG/eROSITA `eRASS1` X-ray non-detection (`5270815309109405696`) and 6D Galactic supernova-kick inversion (`v_pec = 50.3 / 86.3 km/s`, `v_kick ~ 63 / 115 km/s`).
