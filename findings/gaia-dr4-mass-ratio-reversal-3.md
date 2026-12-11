---
id: gaia-dr4-mass-ratio-reversal-3
name: "UCAC2 11528655"
batch_count: 3
short_description: "Three Gaia DR4 stars orbiting heavier dark companions (m2 = 0.95-2.38 Msun > m1, zero optical flux)"
claim: "Three isolated (nbrs5 = 0, ipd = 0%) Gaia DR4 binaries (UCAC2 11528655, TYC 3285-170-1, Gaia DR4 5711064197286404992) exhibit m2 > m1 mass-ratio reversals (m2 = 0.95-2.38 Msun) with near-zero optical flux ratios, absent from bh_two_body_orbit."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 171.83432729443882
  dec_deg: -47.3140009918363
  epoch_mjd: 57936.0
identifiers:
  - "UCAC2 11528655"
  - "Gaia DR4 5373830443304690176"
  - "TYC 3285-170-1"
  - "Gaia DR4 356597326269550208"
  - "Gaia DR4 5711064197286404992"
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
    dim: "m1 = 0.98 Msun · fluxratio = -18.5%"
  - label: orbit
    value: "P = 3223.91 d · e = 0.378"
    dim: "significance = 3.6σ · G = 11.95"
  - label: vetting
    value: "nbrs5 = 0 · ipd = 0% · in_bh = False"
    dim: "Live Gaia DR4 TAP + SIMBAD checked 2026-12-10"
viewer_data:
  export_pill: "m2 = 1.68 Msun · P = 3223.9 d · e = 0.378"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    series:
      - label: "Gaia DR4 NSS Keplerian orbit (P = 3223.9 d, e = 0.378)"
        color: "#1d4ed8"
        style: line
        points:
        - [0.0776, 0.4655]
        - [0.1658, 0.5302]
        - [0.2524, 0.5888]
        - [0.3367, 0.6407]
        - [0.4181, 0.6856]
        - [0.4959, 0.7231]
        - [0.5697, 0.753]
        - [0.6387, 0.775]
        - [0.7025, 0.7889]
        - [0.7606, 0.7947]
        - [0.8126, 0.7923]
        - [0.858, 0.7817]
        - [0.8965, 0.763]
        - [0.9279, 0.7363]
        - [0.9518, 0.7019]
        - [0.9681, 0.66]
        - [0.9767, 0.611]
        - [0.9775, 0.5551]
        - [0.9705, 0.4928]
        - [0.9558, 0.4247]
        - [0.9334, 0.3511]
        - [0.9036, 0.2728]
        - [0.8665, 0.1902]
        - [0.8225, 0.104]
        - [0.7719, 0.0149]
        - [0.715, -0.0765]
        - [0.6523, -0.1695]
        - [0.5843, -0.2633]
        - [0.5115, -0.3573]
        - [0.4345, -0.4507]
        - [0.3538, -0.5428]
        - [0.27, -0.6329]
        - [0.1838, -0.7204]
        - [0.0959, -0.8045]
        - [0.0069, -0.8847]
        - [-0.0826, -0.9603]
        - [-0.1717, -1.0307]
        - [-0.2599, -1.0955]
        - [-0.3465, -1.154]
        - [-0.4308, -1.2059]
        - [-0.5122, -1.2508]
        - [-0.5901, -1.2883]
        - [-0.6638, -1.3182]
        - [-0.7329, -1.3402]
        - [-0.7967, -1.3541]
        - [-0.8548, -1.3599]
        - [-0.9067, -1.3575]
        - [-0.9521, -1.3469]
        - [-0.9907, -1.3282]
        - [-1.022, -1.3016]
        - [-1.0459, -1.2672]
        - [-1.0623, -1.2253]
        - [-1.0709, -1.1762]
        - [-1.0717, -1.1203]
        - [-1.0647, -1.0581]
        - [-1.05, -0.9899]
        - [-1.0276, -0.9164]
        - [-0.9978, -0.838]
        - [-0.9607, -0.7554]
        - [-0.9167, -0.6692]
        - [-0.866, -0.5801]
        - [-0.8092, -0.4887]
        - [-0.7465, -0.3958]
        - [-0.6785, -0.3019]
        - [-0.6057, -0.208]
        - [-0.5287, -0.1146]
        - [-0.4479, -0.0224]
        - [-0.3642, 0.0677]
        - [-0.278, 0.1552]
        - [-0.1901, 0.2393]
        - [-0.101, 0.3195]
        - [-0.0116, 0.3951]
        - [0.0776, 0.4655]
reproduce:
  command: "python3 findings/code/gaia-dr4-mass-ratio-reversal-3/verify.py"
  files:
    - path: findings/code/gaia-dr4-mass-ratio-reversal-3/verify.py
      label: "Live ESA Gaia DR4 TAP+ verification script"
    - path: findings/code/gaia-dr4-mass-ratio-reversal-3/catalog.csv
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
reported_to: "RNAAS / AAS (AAS84757, submitted 2026-12-08, pending)"
---

## Evidence
- **Live Gaia DR4 NSS solution:** Verified directly via ESA Gaia DR4 TAP+ on 2026-12-10 (`significance = 3.6σ`, `P = 3223.91 d`, `e = 0.378`, `in_bh_two_body_orbit = False`).
- **Isolation & artifact rejection:** Zero Gaia neighbors within 5 arcsec (`nbrs5 = 0`), `ipd_frac_multi_peak = 0%`, and clean AllWISE infrared colors.
- **Physical highlight:** Lead object UCAC2 11528655 has m1 = 0.98 Msun, m2 = 1.67 [1.53, 1.81] Msun (1.70x m1), fluxratio = -18.5%, 106.7 sigma, gof = -1.46. TYC 3285-170-1 reaches m2 = 2.38 Msun > m1 = 2.05 Msun (heavy NS / lower mass-gap BH).

## Measured
- **Lead source:** `Gaia DR4 5373830443304690176` (`RA = 171.834327°`, `Dec = -47.314001°`, `G = 11.954`, `plx = 0.3031 mas`, `d ~ 3299.6 pc`)
- **Orbital parameters:** `P = 3223.908 d`, `e = 0.3778`, `significance = 3.59σ`
- **Sample size:** 3 system(s) (`5373830443304690176, 356597326269550208, 5711064197286404992`)

## Inferred
Lead object UCAC2 11528655 has m1 = 0.98 Msun, m2 = 1.67 [1.53, 1.81] Msun (1.70x m1), fluxratio = -18.5%, 106.7 sigma, gof = -1.46. TYC 3285-170-1 reaches m2 = 2.38 Msun > m1 = 2.05 Msun (heavy NS / lower mass-gap BH).

## Confidence
High confidence in the Gaia DR4 orbital solutions and isolation vetting (`nbrs5 = 0`, `ipd = 0%`). Compact-object vs. faint hierarchical inner-binary nature remains a **candidate** pending spectroscopic / UV follow-up.

## Left out
No Gaia DR4 detections were manually dropped; published ESA DPAC NSS solutions are used as released.

## Open questions
Targeted radial-velocity and/or UV spectroscopic follow-up will definitively distinguish single compact remnants (black holes / neutron stars / heavy white dwarfs) from unresolved inner binaries.

## Reproduce
Run `python3 findings/code/gaia-dr4-mass-ratio-reversal-3/verify.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters.
