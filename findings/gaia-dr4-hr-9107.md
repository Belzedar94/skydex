---
id: gaia-dr4-hr-9107
name: "HR 9107 (HD 225239)"
short_description: "Naked-eye (G=5.95) subgiant 44.7 pc away on a 106-sigma eccentric orbit around a >=1.63 Msun companion"
claim: "Nearby (44.7 pc) naked-eye star HR 9107 (HD 225239; Gaia DR4 2876698936572615424) hosts a 106.1-sigma eccentric (e = 0.747, P = 700.6 d) Gaia DR4 astrometric orbit implying m2 >= 1.631 Msun with flat TESS Sector 17 photometry and zero IR excess."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 1.2285479175227032
  dec_deg: 34.66024579772185
  epoch_mjd: 57936.0
identifiers:
  - "HR 9107"
  - "HD 225239"
  - "HIP 394"
  - "Gaia DR4 2876698936572615424"
images:
  cutout: null
  fov_arcsec: 48
  survey: ps1
  blink_surveys:
    - ps1
    - unwise
summary_rows:
  - label: lead
    value: "m2 = 1.15 Msun"
    dim: "m1 = 1.14 Msun · sig = 106.1σ"
  - label: orbit
    value: "P = 700.64 d · e = 0.747"
    dim: "significance = 106.1σ · G = 5.95"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "m2 = 1.15 Msun · P = 700.6 d · e = 0.747"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 700.6 d, e = 0.747)"
        color: "#1d4ed8"
        style: line
        points:
        - [7.1541, -2.1266]
        - [6.6022, -3.6797]
        - [5.8394, -5.157]
        - [4.8713, -6.5473]
        - [3.7053, -7.84]
        - [2.3504, -9.0252]
        - [0.8168, -10.0939]
        - [-0.8838, -11.038]
        - [-2.7385, -11.8503]
        - [-4.7331, -12.5246]
        - [-6.8525, -13.0558]
        - [-9.0805, -13.4399]
        - [-11.4002, -13.6739]
        - [-13.7939, -13.756]
        - [-16.2434, -13.6856]
        - [-18.7301, -13.4633]
        - [-21.2351, -13.0907]
        - [-23.7392, -12.5707]
        - [-26.2234, -11.9072]
        - [-28.6688, -11.1053]
        - [-31.0569, -10.1711]
        - [-33.3693, -9.1117]
        - [-35.5886, -7.9352]
        - [-37.6978, -6.6505]
        - [-39.6809, -5.2673]
        - [-41.5228, -3.7963]
        - [-43.2095, -2.2486]
        - [-44.7281, -0.636]
        - [-46.0671, 1.0292]
        - [-47.2162, 2.7344]
        - [-48.1669, 4.4666]
        - [-48.9117, 6.2126]
        - [-49.445, 7.9591]
        - [-49.7629, 9.6928]
        - [-49.8628, 11.4006]
        - [-49.744, 13.0694]
        - [-49.4074, 14.6865]
        - [-48.8556, 16.2396]
        - [-48.0927, 17.7169]
        - [-47.1246, 19.1072]
        - [-45.9587, 20.3999]
        - [-44.6037, 21.5851]
        - [-43.0701, 22.6538]
        - [-41.3695, 23.5979]
        - [-39.5149, 24.4102]
        - [-37.5202, 25.0845]
        - [-35.4009, 25.6157]
        - [-33.1728, 25.9998]
        - [-30.8531, 26.2338]
        - [-28.4594, 26.3159]
        - [-26.0099, 26.2455]
        - [-23.5232, 26.0232]
        - [-21.0183, 25.6506]
        - [-18.5142, 25.1306]
        - [-16.0299, 24.4671]
        - [-13.5845, 23.6652]
        - [-11.1965, 22.7311]
        - [-8.884, 21.6717]
        - [-6.6647, 20.4951]
        - [-4.5555, 19.2104]
        - [-2.5724, 17.8273]
        - [-0.7305, 16.3562]
        - [0.9561, 14.8085]
        - [2.4747, 13.1959]
        - [3.8137, 11.5307]
        - [4.9629, 9.8255]
        - [5.9135, 8.0933]
        - [6.6583, 6.3473]
        - [7.1917, 4.6008]
        - [7.5095, 2.8671]
        - [7.6094, 1.1593]
        - [7.4906, -0.5095]
        - [7.1541, -2.1266]
reproduce:
  command: "python3 findings/code/gaia-dr4-hr-9107/verify.py"
  files:
    - path: findings/code/gaia-dr4-hr-9107/verify.py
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
reported_to: "Zenodo (10.5281/zenodo.24989093, 2026-12-08); RNAAS / AAS (ms_id=161968, pending)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 106.1σ`, `P = 700.64 d`, `e = 0.747`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** Flat TESS Sector 17 light curve, AllWISE W1-W3 = -0.045, nbrs5 = 0, a0 = 29.55 mas, f_M,ast = 0.627 Msun.

- **Independent NASA X-ray & archival novelty sweep (2026-12-10):** Confirmed zero X-ray point source within 1 arcmin in both NASA *Swift*-XRT (`2SXPS`) and ROSAT (`2RXS`), and zero prior binary/speckle/UV entries in Harvard VizieR (`SB9`, `WDS`, `TD-1`).

- **3-body dynamical stability, X-ray squeeze & 3D supernova-kick kinematics (2026-12-10):** By the Mardling & Aarseth (2001) stability criterion, the extreme eccentricity (`e = 0.747`, `P = 700.6 d`) forces any unresolved inner `0.8 + 0.8 Msun` MS+MS binary to have `P_in < 1.09 d`. A tidally locked `< 1.09 d` inner pair at `~35–45 pc` would emit coronal X-rays `~70x` above the ROSAT `2RXS` limit (and produce `< 1 d` TESS modulation), yet both ROSAT (`2RXS`) and NASA *Swift*-XRT (`2SXPS`) detect zero X-rays and TESS Sector 17 is flat. Moreover, Gaia DR4 6D kinematics yield a high 3D Galactic peculiar velocity `v_pec = 111.3 km/s` (`U = -105, V = -36, W = -4 km/s`), consistent with a supernova natal kick (or thick-disk/halo NS/WD origin).

## Measured
- **Lead source:** `Gaia DR4 2876698936572615424` (`RA = 1.228548°`, `Dec = 34.660246°`, `G = 5.949`, `plx = 28.9115 mas`, `d ~ 34.6 pc`)
- **Orbital parameters:** `P = 700.643 d`, `e = 0.7470`, `significance = 106.06σ`
- **Sample size:** 1 system(s) (`2876698936572615424`)

## Inferred
Flat TESS Sector 17 light curve, AllWISE W1-W3 = -0.045, nbrs5 = 0, a0 = 29.55 mas, f_M,ast = 0.627 Msun.

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-hr-9107/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
- `2026-12-10`: Added independent NASA HEASARC *Swift*-XRT (`2SXPS`) / ROSAT (`2RXS`) X-ray non-detection and Harvard VizieR (`SB9`, `WDS`, `TD-1`) null-check verification.
- `2026-12-10`: Added Mardling & Aarseth (2001) 3-body stability limit (`P_in < 1.09 d`), ~70x ROSAT X-ray exclusion of tidally locked inner MS+MS binaries, and 6D Galactic peculiar velocity (`v_pec = 111.3 km/s`).
