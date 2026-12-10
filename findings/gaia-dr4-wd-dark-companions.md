---
id: gaia-dr4-wd-dark-companions
name: "GALEX J185807.8-701322"
batch_count: 3
short_description: "Three isolated Gaia DR4 white-dwarf & faint-host multi-orbit binaries with massive dark companions"
claim: "Three flagship isolated (nbrs5 = 0) Gaia DR4 white-dwarf and faint-host binaries (GALEX J185807.8-701322, SDSS J1217+0403, LP 522-46) host dark compact or sub-stellar companions with multi-orbit DR4 astrometric solutions."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 284.53247907146374
  dec_deg: -70.22314708618231
  epoch_mjd: 57936.0
identifiers:
  - "GALEX J185807.8-701322"
  - "Gaia DR4 6421088124566374912"
  - "SDSS J1217+0403"
  - "Gaia DR4 3893966162580541184"
  - "LP 522-46"
  - "Gaia DR4 2813020961166816512"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: lead
    value: "P = 929.32 d, e = 0.004"
    dim: "m1 = 0.65 Msun · sig = 120.5σ"
  - label: orbit
    value: "P = 929.32 d · e = 0.004"
    dim: "significance = 120.5σ · G = 17.84"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "P = 929.32 d, e = 0.004 · P = 929.3 d · e = 0.004"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 929.3 d, e = 0.004)"
        color: "#1d4ed8"
        style: line
        points:
        - [4.1772, -3.8903]
        - [3.7825, -3.485]
        - [3.3589, -3.053]
        - [2.9096, -2.5977]
        - [2.438, -2.1224]
        - [1.9478, -1.6309]
        - [1.4426, -1.1268]
        - [0.9262, -0.6141]
        - [0.4027, -0.0965]
        - [-0.124, 0.4219]
        - [-0.6499, 0.9372]
        - [-1.171, 1.4455]
        - [-1.6833, 1.943]
        - [-2.183, 2.4257]
        - [-2.6661, 2.8902]
        - [-3.1291, 3.3327]
        - [-3.5684, 3.7501]
        - [-3.9807, 4.139]
        - [-4.3629, 4.4965]
        - [-4.7119, 4.82]
        - [-5.0253, 5.1068]
        - [-5.3005, 5.355]
        - [-5.5355, 5.5625]
        - [-5.7285, 5.7278]
        - [-5.8781, 5.8496]
        - [-5.983, 5.9271]
        - [-6.0426, 5.9595]
        - [-6.0563, 5.9467]
        - [-6.024, 5.8888]
        - [-5.946, 5.7862]
        - [-5.8229, 5.6397]
        - [-5.6557, 5.4504]
        - [-5.4455, 5.2197]
        - [-5.194, 4.9494]
        - [-4.9031, 4.6416]
        - [-4.575, 4.2986]
        - [-4.2123, 3.923]
        - [-3.8176, 3.5176]
        - [-3.394, 3.0857]
        - [-2.9447, 2.6303]
        - [-2.4731, 2.1551]
        - [-1.9828, 1.6635]
        - [-1.4776, 1.1595]
        - [-0.9613, 0.6467]
        - [-0.4378, 0.1292]
        - [0.089, -0.3892]
        - [0.6149, -0.9046]
        - [1.136, -1.4129]
        - [1.6483, -1.9103]
        - [2.1479, -2.3931]
        - [2.6311, -2.8575]
        - [3.0941, -3.3001]
        - [3.5334, -3.7174]
        - [3.9457, -4.1063]
        - [4.3278, -4.4639]
        - [4.6769, -4.7873]
        - [4.9902, -5.0742]
        - [5.2654, -5.3223]
        - [5.5004, -5.5298]
        - [5.6935, -5.6951]
        - [5.843, -5.817]
        - [5.948, -5.8944]
        - [6.0075, -5.9269]
        - [6.0212, -5.9141]
        - [5.989, -5.8562]
        - [5.911, -5.7536]
        - [5.7879, -5.607]
        - [5.6206, -5.4177]
        - [5.4104, -5.1871]
        - [5.1589, -4.9168]
        - [4.868, -4.609]
        - [4.54, -4.2659]
        - [4.1772, -3.8903]
reproduce:
  command: "python3 findings/code/gaia-dr4-wd-dark-companions/verify.py"
  files:
    - path: findings/code/gaia-dr4-wd-dark-companions/verify.py
      label: "Live ESA Gaia DR4 TAP+ verification script"
    - path: findings/code/gaia-dr4-wd-dark-companions/catalog.csv
      label: "Exact Gaia DR4 parameter table (3 systems)"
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
  result: "All 3 source(s) verified absent from gaiadr4.bh_two_body_orbit on 2026-12-10 with nbrs5 = 0 and no prior dark-companion or binary classification in SIMBAD."
reported_to: "Zenodo (10.5281/zenodo.24988884, 24988741, 24988804); RNAAS / AAS (ms_id=161967, 161962, 161966, pending)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 120.5σ`, `P = 929.32 d`, `e = 0.004`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** Representative flagships from Papers 12A, 14, and 15 (all nbrs5 = 0, absent from bh_two_body_orbit, with inner MS+MS binaries >28x too bright for the WD hosts).

## Measured
- **Lead source:** `Gaia DR4 6421088124566374912` (`RA = 284.532479°`, `Dec = -70.223147°`, `G = 17.838`, `plx = 5.8410 mas`, `d ~ 171.2 pc`)
- **Orbital parameters:** `P = 929.320 d`, `e = 0.0042`, `significance = 120.51σ`
- **Sample size:** 3 system(s) (`6421088124566374912, 3893966162580541184, 2813020961166816512`)

## Inferred
Representative flagships from Papers 12A, 14, and 15 (all nbrs5 = 0, absent from bh_two_body_orbit, with inner MS+MS binaries >28x too bright for the WD hosts).

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-wd-dark-companions/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
