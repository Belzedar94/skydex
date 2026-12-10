---
id: gaia-dr4-hr-6266
name: HR 6266 (HD 152293)
short_description: "Naked-eye (V=5.84) F3 II star orbiting a 2.94 Msun mass-gap dark companion candidate every 4.38 yr"
claim: "Candidate 2.94 Msun lower mass-gap dark companion orbiting naked-eye star HR 6266 (HD 152293; Gaia DR4 5964984862850305920) on a 91.6-sigma 3D AstroSpectroSB1 orbit (P = 1599.06 d, e = 0.2347, fluxratio = -0.0036) absent from gaiadr4.bh_two_body_orbit."
claim_type: new discovery
kind: dark-companion
moving: false
discoverer: "Nolan Andrews (@hybridnoise)"
discovered_date: "2026-12-08"
viewer: data-plot
coords:
  ra_deg: 253.6122533007979
  dec_deg: -42.47892904321944
  epoch_mjd: 57936.0
identifiers:
  - "HR 6266"
  - "HD 152293"
  - "HIP 82716"
  - "Gaia DR4 5964984862850305920"
  - "Gaia DR3 5964984862850305920"
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys:
    - dss2
    - unwise
  scale_label: "10\" (~6,912 AU at 691 pc)"
summary_rows:
  - label: companion
    value: "m2 = 2.945 Msun (dark)"
    dim: "[2.780, 3.115] Msun · fluxratio = -0.36%"
  - label: primary
    value: "F3 II · V = 5.84 · m1 = 6.328 Msun"
    dim: "[6.202, 6.455] Msun · M_G = -2.63"
  - label: orbit
    value: "P = 1599.06 d · e = 0.2347 · i = 52.76°"
    dim: "a0 = 2.714 mas · K1 = 9.95 km/s · f(M) = 0.1499 Msun"
  - label: significance
    value: "91.62σ · gof = -0.090"
    dim: "448/499 AL astrometry + 27/30 RVS transits"
  - label: vetting
    value: "nbrs5 = 0 · vari = False · in_bh = False"
    dim: "SIMBAD: single star (*), no X-ray/UV counterpart"
viewer_data:
  export_pill: "P = 1599.1 d · e = 0.235 · m2 = 2.94 Msun"
  plot:
    mode: scatter
    x_label: "Sky-Plane Photocentre Orbit Δα* (mas, East left)"
    y_label: "Sky-Plane Photocentre Orbit Δδ (mas, North up)"
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    legend_pos: top-right
    annotations:
      - x: 0.0
        y: 0.25
        text: "Barycenter"
        align: center
        color: "#64748b"
      - x: 1.2748
        y: -0.0598
        text: "Periastron (e=0.235)"
        align: left
        color: "#059669"
    series:
      - label: "Gaia DR4 AstroSpectroSB1 orbit (a0 = 2.714 mas)"
        color: "#1d4ed8"
        style: line
        points:
        - [1.2748, -0.0598]
        - [1.2892, -0.2872]
        - [1.2907, -0.5123]
        - [1.2795, -0.7334]
        - [1.2556, -0.9487]
        - [1.2191, -1.1567]
        - [1.1704, -1.3557]
        - [1.1098, -1.5443]
        - [1.0378, -1.721]
        - [0.9549, -1.8845]
        - [0.8618, -2.0334]
        - [0.7591, -2.1668]
        - [0.6477, -2.2835]
        - [0.5284, -2.3827]
        - [0.402, -2.4637]
        - [0.2697, -2.5257]
        - [0.1323, -2.5684]
        - [-0.0091, -2.5914]
        - [-0.1534, -2.5945]
        - [-0.2995, -2.5778]
        - [-0.4462, -2.5412]
        - [-0.5926, -2.4853]
        - [-0.7374, -2.4102]
        - [-0.8796, -2.3167]
        - [-1.0181, -2.2054]
        - [-1.1518, -2.0772]
        - [-1.2797, -1.933]
        - [-1.4009, -1.774]
        - [-1.5143, -1.6013]
        - [-1.6192, -1.4163]
        - [-1.7148, -1.2204]
        - [-1.8003, -1.0151]
        - [-1.8751, -0.8019]
        - [-1.9385, -0.5824]
        - [-1.9902, -0.3584]
        - [-2.0297, -0.1316]
        - [-2.0568, 0.0965]
        - [-2.0712, 0.3239]
        - [-2.0727, 0.549]
        - [-2.0615, 0.7701]
        - [-2.0376, 0.9854]
        - [-2.0011, 1.1934]
        - [-1.9524, 1.3924]
        - [-1.8918, 1.581]
        - [-1.8198, 1.7577]
        - [-1.7369, 1.9211]
        - [-1.6438, 2.0701]
        - [-1.5411, 2.2035]
        - [-1.4297, 2.3202]
        - [-1.3104, 2.4194]
        - [-1.184, 2.5003]
        - [-1.0517, 2.5624]
        - [-0.9143, 2.6051]
        - [-0.7729, 2.6281]
        - [-0.6286, 2.6312]
        - [-0.4825, 2.6144]
        - [-0.3358, 2.5779]
        - [-0.1894, 2.5219]
        - [-0.0446, 2.4469]
        - [0.0976, 2.3534]
        - [0.2361, 2.2421]
        - [0.3698, 2.1138]
        - [0.4977, 1.9697]
        - [0.6189, 1.8107]
        - [0.7323, 1.638]
        - [0.8372, 1.453]
        - [0.9328, 1.2571]
        - [1.0183, 1.0518]
        - [1.0931, 0.8386]
        - [1.1565, 0.6191]
        - [1.2082, 0.3951]
        - [1.2477, 0.1682]
        - [1.2748, -0.0598]
reproduce:
  command: "python3 findings/code/gaia-dr4-hr-6266/verify_hr6266.py"
  files:
    - path: findings/code/gaia-dr4-hr-6266/verify_hr6266.py
      label: "Live ESA Gaia DR4 TAP query, f(M), and Campbell sky-plane orbit verification"
  repo: null
  data_inputs: "ESA Gaia DR4 TAP+ (gaiadr4.gaia_source, gaiadr4.nss_two_body_orbit_supp, gaiadr4.nss_masses_supp, gaiadr4.bh_two_body_orbit) for source_id=5964984862850305920"
credit:
  observed_by: "ESA Gaia mission (DR4)"
  measured_by: "ESA Gaia DPAC (NSS AstroSpectroSB1) & Nolan Andrews"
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
  result: "Listed in SIMBAD only as a single star (HD 152293, otype=*, F3 II) with no binary flag or X-ray counterpart; absent from gaiadr4.bh_two_body_orbit, vari_summary, and vari_eclipsing_binary; zero Gaia neighbors within 5 arcsec."
reported_to: "Zenodo (10.5281/zenodo.24964203, 2026-12-08); RNAAS / AAS (ms_id=161883, pending)"
---

## Evidence
- **91.62σ 3D joint orbit:** `gaiadr4.nss_two_body_orbit_supp` (`solution_type = AstroSpectroSB1`, `flags = 0`) combines 448 good along-scan astrometric observations (of 499) with 27 good RVS radial-velocity transits (of 30) to yield `significance = 91.618`, `gof = -0.0897`, and `bic = -203.58`.
- **Clean isolation & photometry:** Zero Gaia DR4 neighbors within 5 arcsec (`nbrs5 = 0`), `vari_summary = False`, `vari_eclipsing_binary = False`, and AllWISE `W1 - W2 = +0.268`, `W1 - W4 = +0.071`.
- **Zero optical flux ratio:** `gaiadr4.nss_masses_supp` (`combination_method = ASTROSPECTROSB1_M1`) measures `fluxratio = -0.0036 [-0.0208, +0.0139]`, consistent with a dark companion in the Gaia `G` band.
- **Absent from official BH table:** Confirmed absent from `gaiadr4.bh_two_body_orbit` via live TAP query on 2026-12-10.
- **Independent NASA X-ray non-detection:** Live HEASARC queries confirm zero X-ray point source within 1 arcmin in both the NASA *Swift*-XRT Point Source Catalog (`2SXPS`, covering 1,064 s of archival *Swift* exposure on MJD 56111, `obs_id 00043202001`/`00043203001`) and the Second ROSAT All-Sky Survey (`2RXS`), confirming the companion is X-ray quiet (dormant).

- **Wave-2/3 eRASS1, RVS SB2 & 125-yr Tycho-2 verification (2026-12-10):** Confirmed zero X-ray detection in SRG/eROSITA `eRASS1` (`~10x` deeper than ROSAT, down to `~1e-14 erg/s/cm2`), `rv_assumed_sb2 = False` in Gaia DR4 RVS at `SNR = 1,218` (`30` transits), and 125-year `Tycho-2` (1891–1991) vs. Gaia DR4 proper motion consistent with an isolated 2-body system (`dPM = (-1.07, +0.22) mas/yr`, `1.1 sigma`).

## Measured
- **Position (ICRS, DR4 NSS):** `RA = 253.61225330° ± 0.0276 mas`, `Dec = -42.47892904° ± 0.0237 mas`
- **Parallax (NSS):** `1.4468 ± 0.0183 mas` (`79.0σ`, `d = 691.2 pc`)
- **Photometry:** `G = 5.682`, `BP - RP = 0.837`, `V = 5.84` (F3 II)
- **Orbital elements:** `P = 1599.063 ± 12.839 d`, `e = 0.2347 ± 0.0064`, `i = 52.762 ± 0.987°`, `ω = 97.664 ± 1.679°`, `Ω = 350.148 ± 0.565°`, `a0 = 2.7144 ± 0.0296 mas`, `K1 = 9.949 ± 0.296 km/s`, `γ = -28.620 ± 0.084 km/s`
- **Masses (`nss_masses_supp`):** `m1 = 6.3276 [6.2021, 6.4548] Msun`, `m2 = 2.9448 [2.7800, 3.1151] Msun`, `fluxratio = -0.0036 [-0.0208, +0.0139]`

## Inferred
- **Spectroscopic mass function:** `f(M) = 0.1499 Msun`, independently requiring `m2 >= 2.1 Msun` even for an edge-on (`i = 90°`) orbit given `m1 = 6.33 Msun`.
- **Physical separation:** `a = 5.62 AU` (`a1 = 1.79 AU`) at `d = 691.2 pc`.
- **Companion nature:** The companion mass `2.945 [2.780, 3.115] Msun` lies squarely in the lower black-hole mass gap (`2.2–5.0 Msun`). Because the F3 II primary is luminous (`M_G = -2.63`, `L1 ~ 950 Lsun`), a dark compact remnant (dormant mass-gap black hole) must be distinguished from a faint non-compact stellar companion (a `2.94 Msun` B9V star or an unresolved inner F+F tight binary).

## Confidence
High confidence in the 3D orbital solution (`91.62σ`, `gof = -0.090`, `flags = 0`, 448 astrometric + 27 RVS transits) and companion mass (`2.78–3.12 Msun`). The compact-remnant vs. faint-stellar-companion classification remains a **candidate** pending UV/optical spectroscopic follow-up.

## Left out
No Gaia DR4 detections were manually dropped; the published ESA DPAC `AstroSpectroSB1` solution uses 448/499 AL astrometric transits and 27/30 RVS transits per standard DPAC outlier rejection.

## Open questions
A single short ultraviolet spectrum (*HST*/STIS or *Swift*/UVOT) will decisively separate a dormant `2.94 Msun` mass-gap black hole from a `2.94 Msun` B9V star (which would outshine the `T_eff ~ 6600 K` F3 II primary by `>5x` at `< 1700 Å`). High-SNR optical spectroscopy can test for an unresolved inner F+F binary.

## Reproduce
Run `python3 findings/code/gaia-dr4-hr-6266/verify_hr6266.py` (Python 3 stdlib only; queries live ESA Gaia DR4 TAP+ and recomputes `f(M)` and the Campbell sky-plane orbit). Full RNAAS manuscript archived at Zenodo (`10.5281/zenodo.24964203`).

## Corrections
- `2026-12-10`: Initial Skydex submission with live-verified Gaia DR4 TAP parameters and same-day SIMBAD/BH-table check.
- `2026-12-10`: Added independent NASA HEASARC *Swift*-XRT (`2SXPS`, 1,064 s archival exposure) and ROSAT (`2RXS`) X-ray non-detection verification.
- `2026-12-10`: Added SRG/eROSITA `eRASS1` X-ray non-detection, Gaia DR4 RVS `SNR = 1,218` (`rv_assumed_sb2 = False`), and 125-year `Tycho-2` proper-motion isolation check.
