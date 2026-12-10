---
id: gaia-dr4-pi-sculptoris
name: "pi Sculptoris (HD 10537)"
short_description: "Naked-eye (G=4.98) star orbiting a heavier 1.68 Msun dark companion candidate every 9.31 yr"
claim: "Candidate 1.68 Msun dark companion (m2 > m1 mass-ratio reversal, fluxratio = 3.4%) orbiting naked-eye star pi Sculptoris (Gaia DR4 5021530047130652800, G = 4.98) on a 3399-day Gaia DR4 AstroSpectroSB1 orbit absent from bh_two_body_orbit."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 25.535478708930786
  dec_deg: -32.327016674924195
  epoch_mjd: 57936.0
identifiers:
  - "pi Scl"
  - "HD 10537"
  - "HR 500"
  - "Gaia DR4 5021530047130652800"
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
summary_rows:
  - label: lead
    value: "m2 = 1.68 Msun"
    dim: "m1 = 1.32 Msun · fluxratio = 3.4%"
  - label: orbit
    value: "P = 3038.66 d · e = 0.140"
    dim: "significance = 9.8σ · G = 4.98"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "m2 = 1.68 Msun · P = 3038.7 d · e = 0.140"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 3038.7 d, e = 0.140)"
        color: "#1d4ed8"
        style: line
        points:
        - [14.9276, -28.7927]
        - [17.7913, -26.8227]
        - [20.501, -24.6128]
        - [23.0362, -22.1799]
        - [25.3776, -19.5425]
        - [27.5073, -16.7206]
        - [29.4092, -13.7359]
        - [31.0688, -10.6108]
        - [32.4734, -7.3694]
        - [33.6123, -4.0361]
        - [34.4769, -0.6364]
        - [35.0606, 2.8038]
        - [35.359, 6.2584]
        - [35.3698, 9.701]
        - [35.0929, 13.1056]
        - [34.5303, 16.446]
        - [33.6865, 19.6971]
        - [32.5678, 22.8339]
        - [31.1828, 25.8326]
        - [29.5419, 28.6704]
        - [27.6576, 31.3257]
        - [25.5444, 33.7783]
        - [23.2183, 36.0096]
        - [20.6969, 38.0025]
        - [17.9995, 39.7418]
        - [15.1466, 41.2144]
        - [12.1599, 42.4091]
        - [9.0622, 43.3166]
        - [5.877, 43.9303]
        - [2.6286, 44.2452]
        - [-0.6584, 44.2592]
        - [-3.9588, 43.972]
        - [-7.2476, 43.3858]
        - [-10.4998, 42.5052]
        - [-13.6906, 41.3367]
        - [-16.7957, 39.8894]
        - [-19.7914, 38.1742]
        - [-22.6551, 36.2041]
        - [-25.3648, 33.9942]
        - [-27.9, 31.5613]
        - [-30.2414, 28.9239]
        - [-32.3711, 26.1021]
        - [-34.273, 23.1173]
        - [-35.9326, 19.9923]
        - [-37.3372, 16.7508]
        - [-38.4761, 13.4175]
        - [-39.3407, 10.0178]
        - [-39.9244, 6.5776]
        - [-40.2228, 3.123]
        - [-40.2336, -0.3196]
        - [-39.9567, -3.7241]
        - [-39.3942, -7.0646]
        - [-38.5503, -10.3156]
        - [-37.4316, -13.4524]
        - [-36.0466, -16.4512]
        - [-34.4057, -19.289]
        - [-32.5214, -21.9443]
        - [-30.4082, -24.3969]
        - [-28.0821, -26.6282]
        - [-25.5607, -28.621]
        - [-22.8633, -30.3604]
        - [-20.0104, -31.833]
        - [-17.0238, -33.0276]
        - [-13.926, -33.9352]
        - [-10.7408, -34.5488]
        - [-7.4924, -34.8638]
        - [-4.2055, -34.8777]
        - [-0.905, -34.5905]
        - [2.3838, -34.0044]
        - [5.636, -33.1237]
        - [8.8268, -31.9553]
        - [11.9318, -30.5079]
        - [14.9276, -28.7927]
reproduce:
  command: "python3 findings/code/gaia-dr4-pi-sculptoris/verify.py"
  files:
    - path: findings/code/gaia-dr4-pi-sculptoris/verify.py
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
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 9.8σ`, `P = 3038.66 d`, `e = 0.140`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** Because m2 = 1.68 [1.44, 1.94] Msun exceeds m1 = 1.31 Msun while optical fluxratio = 3.4%, a single main-sequence companion is strongly ruled out.

- **Independent NASA X-ray & archival novelty sweep (2026-12-10):** Confirmed zero X-ray point source within 1 arcmin in both NASA *Swift*-XRT (`2SXPS`) and ROSAT (`2RXS`), and zero prior binary/speckle/UV entries in Harvard VizieR (`SB9`, `WDS`, `TD-1`).

- **Wave-2/3 eRASS1 10x-deeper X-ray & RVS SB2 verification (2026-12-10):** Confirmed zero X-ray detection in SRG/eROSITA `eRASS1` within 30 arcsec (`L_X < 5.5e27 erg/s` at `67.8 pc`, squeezing out active tidally spun-up inner K+K pairs), and `rv_assumed_sb2 = False` in Gaia DR4 RVS at `SNR = 2,337` (`66` transits).

## Measured
- **Lead source:** `Gaia DR4 5021530047130652800` (`RA = 25.535479°`, `Dec = -32.327017°`, `G = 4.981`, `plx = 14.7451 mas`, `d ~ 67.8 pc`)
- **Orbital parameters:** `P = 3038.663 d`, `e = 0.1401`, `significance = 9.84σ`
- **Sample size:** 1 system(s) (`5021530047130652800`)

## Inferred
Because m2 = 1.68 [1.44, 1.94] Msun exceeds m1 = 1.31 Msun while optical fluxratio = 3.4%, a single main-sequence companion is strongly ruled out.

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-pi-sculptoris/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
- `2026-12-10`: Added independent NASA HEASARC *Swift*-XRT (`2SXPS`) / ROSAT (`2RXS`) X-ray non-detection and Harvard VizieR (`SB9`, `WDS`, `TD-1`) null-check verification.
- `2026-12-10`: Added SRG/eROSITA `eRASS1` X-ray upper limit (`L_X < 5.5e27 erg/s`) and Gaia DR4 RVS `SNR = 2,337` (`rv_assumed_sb2 = False`) verification.
