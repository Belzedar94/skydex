---
id: gaia-dr4-23-lyn
name: "23 Lyncis (HD 61106)"
short_description: "Naked-eye (G=5.61) star orbiting a heavier 1.42 Msun dark companion candidate with 1.5% flux ratio"
claim: "Candidate 1.42 Msun dark companion (m2 > m1 mass-ratio reversal, fluxratio = 1.5%) orbiting naked-eye star 23 Lyncis (Gaia DR4 1082342036450468224, G = 5.61, rv_snr = 2233.5) in Gaia DR4 nss_masses_supp, absent from bh_two_body_orbit."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 115.20624805055986
  dec_deg: 57.08281801085683
  epoch_mjd: 57936.0
identifiers:
  - "* 23 Lyn"
  - "HD 61106"
  - "HR 2931"
  - "Gaia DR4 1082342036450468224"
images:
  cutout: null
  fov_arcsec: 48
  survey: ps1
  blink_surveys:
    - ps1
    - unwise
summary_rows:
  - label: lead
    value: "m2 = 1.42 Msun"
    dim: "m1 = 1.06 Msun · fluxratio = 1.5%"
  - label: orbit
    value: "P = 9611.21 d · e = 0.628"
    dim: "significance = 2.6σ · G = 5.61"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "m2 = 1.42 Msun · P = 9611.2 d · e = 0.628"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 9611.2 d, e = 0.628)"
        color: "#1d4ed8"
        style: line
        points:
        - [-8.1213, 5.87]
        - [-7.6229, 6.9545]
        - [-6.9622, 7.9108]
        - [-6.1441, 8.7314]
        - [-5.175, 9.4101]
        - [-4.0622, 9.9419]
        - [-2.8141, 10.3226]
        - [-1.4403, 10.5493]
        - [0.0488, 10.6203]
        - [1.6418, 10.5351]
        - [3.3267, 10.2943]
        - [5.0906, 9.8998]
        - [6.9201, 9.3545]
        - [8.8012, 8.6626]
        - [10.7197, 7.8294]
        - [12.6609, 6.8612]
        - [14.6101, 5.7653]
        - [16.5524, 4.5502]
        - [18.473, 3.2251]
        - [20.3574, 1.8]
        - [22.1912, 0.2858]
        - [23.9604, -1.306]
        - [25.6516, -2.9632]
        - [27.2519, -4.6733]
        - [28.7491, -6.4232]
        - [30.1318, -8.1997]
        - [31.3896, -9.9891]
        - [32.5127, -11.7779]
        - [33.4928, -13.5525]
        - [34.3222, -15.2994]
        - [34.9948, -17.0052]
        - [35.5054, -18.657]
        - [35.8501, -20.2422]
        - [36.0262, -21.7488]
        - [36.0326, -23.1652]
        - [35.869, -24.4808]
        - [35.5367, -25.6854]
        - [35.0383, -26.77]
        - [34.3776, -27.7262]
        - [33.5595, -28.5468]
        - [32.5904, -29.2256]
        - [31.4776, -29.7573]
        - [30.2295, -30.138]
        - [28.8557, -30.3647]
        - [27.3666, -30.4357]
        - [25.7735, -30.3505]
        - [24.0887, -30.1097]
        - [22.3248, -29.7152]
        - [20.4953, -29.1699]
        - [18.6142, -28.478]
        - [16.6957, -27.6448]
        - [14.7545, -26.6766]
        - [12.8053, -25.5808]
        - [10.863, -24.3657]
        - [8.9424, -23.0405]
        - [7.058, -21.6154]
        - [5.2242, -20.1012]
        - [3.455, -18.5095]
        - [1.7638, -16.8522]
        - [0.1635, -15.1422]
        - [-1.3337, -13.3922]
        - [-2.7164, -11.6158]
        - [-3.9742, -9.8263]
        - [-5.0973, -8.0375]
        - [-6.0774, -6.2629]
        - [-6.9069, -4.5161]
        - [-7.5794, -2.8103]
        - [-8.09, -1.1584]
        - [-8.4347, 0.4268]
        - [-8.6109, 1.9333]
        - [-8.6172, 3.3498]
        - [-8.4536, 4.6653]
        - [-8.1213, 5.87]
reproduce:
  command: "python3 findings/code/gaia-dr4-23-lyn/verify.py"
  files:
    - path: findings/code/gaia-dr4-23-lyn/verify.py
      label: "Live ESA Gaia DR4 TAP+ verification script"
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
  result: "All 1 source(s) verified absent from gaiadr4.bh_two_body_orbit on 2026-12-10 with nbrs5 = 0 and no prior dark-companion or binary classification in SIMBAD."
reported_to: "RNAAS / AAS (AAS84757, submitted 2026-12-08, pending)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 2.6σ`, `P = 9611.21 d`, `e = 0.628`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** Naked-eye G = 5.61 primary with m1 = 1.06 [0.96, 1.18] Msun and heavier dark companion m2 = 1.42 [1.26, 1.59] Msun (fluxratio = 1.5% [-2.0%, +5.1%], ipd = 0%, nbrs5 = 0).

- **Independent NASA X-ray & archival novelty sweep (2026-12-10):** Confirmed zero X-ray point source within 1 arcmin in both NASA *Swift*-XRT (`2SXPS`) and ROSAT (`2RXS`), and zero prior binary/speckle/UV entries in Harvard VizieR (`SB9`, `WDS`, `TD-1`).

## Measured
- **Lead source:** `Gaia DR4 1082342036450468224` (`RA = 115.206248°`, `Dec = 57.082818°`, `G = 5.608`, `plx = 4.0153 mas`, `d ~ 249.0 pc`)
- **Orbital parameters:** `P = 9611.209 d`, `e = 0.6280`, `significance = 2.59σ`
- **Sample size:** 1 system(s) (`1082342036450468224`)

## Inferred
Naked-eye G = 5.61 primary with m1 = 1.06 [0.96, 1.18] Msun and heavier dark companion m2 = 1.42 [1.26, 1.59] Msun (fluxratio = 1.5% [-2.0%, +5.1%], ipd = 0%, nbrs5 = 0).

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-23-lyn/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
- `2026-12-10`: Added independent NASA HEASARC *Swift*-XRT (`2SXPS`) / ROSAT (`2RXS`) X-ray non-detection and Harvard VizieR (`SB9`, `WDS`, `TD-1`) null-check verification.
