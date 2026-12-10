---
id: decam-archive-tnos-mpc-2026-11-15
name: PBFP08
batch_count: 11
short_description: "Eleven distant TNO candidates found in archival DECam data, one on a 310 AU orbit"
claim: "Eleven trans-Neptunian object candidates linked over 4–6 oppositions (2013–2019) in NOIRLab Source Catalog DR2 DECam detections, with orbit fits at 0.07–0.14″ rms, no identification in the sources checked on 2026-12-09, submitted to the MPC on 2026-11-15."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-13"
viewer: solar-orbit
coords:
  ra_deg: 188.8277153
  dec_deg: -7.1441376
  epoch_mjd: 56397.994022
identifiers:
  - "PBFP08 (MPC trkSub)"
  - "PBFE49 (MPC trkSub)"
  - "PBFE61 (MPC trkSub)"
  - "PBFE14 (MPC trkSub)"
  - "PBFE26 (MPC trkSub)"
  - "PBFE27 (MPC trkSub)"
  - "PBFE33 (MPC trkSub)"
  - "PBFE34 (MPC trkSub)"
  - "PBFE43 (MPC trkSub)"
  - "PBFE46 (MPC trkSub)"
  - "PBFP15 (MPC trkSub)"
images:
  fov_arcsec: 21
  scale_label: "21″ DECam stamp in the CCD pixel frame (not rotated to north up), centred on the predicted position"
  cutouts:
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2013-04-16_r.webp
    label: "DECam r · 2013-04-16 · 60 s · S/N 15.5"
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2015-04-19_VR.webp
    label: "DECam VR · 2015-04-19 · 40 s · S/N 26.7"
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2015-04-21_VR.webp
    label: "DECam VR · 2015-04-21 · 40 s · S/N 14.7"
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2015-04-22_VR.webp
    label: "DECam VR · 2015-04-22 · 40 s · S/N 15.6"
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2017-03-02_r.webp
    label: "DECam r · 2017-03-02 · 42 s · S/N 18.4"
  - src: findings/assets/decam-archive-tnos-mpc-2026-11-15/2017-05-20_g.webp
    label: "DECam g · 2017-05-20 · 175 s · S/N 13.2"
summary_rows:
  - label: candidates
    value: "11 TNOs submitted to the MPC"
    dim: "2026-11-15, two sends (14:39 and 17:37 UTC)"
  - label: widest orbit
    value: "PBFP08: a 309.9 AU · e 0.881 · q 36.7 AU"
    dim: "i 20.1° · H_V 6.8 · 115–288 km"
  - label: farthest now
    value: "PBFE49 at 54.3 AU (2026)"
    dim: "a 50.9 AU · H_V 6.0 · 170–426 km"
  - label: arcs
    value: "8–18 nights · 4–6 oppositions"
    dim: "rms 0.068–0.143″ · 2013–2019"
  - label: status
    value: "MPC processing, SARC review pending"
    dim: "archival W84 astrometry"
viewer_data:
  export_pill: "11 TNO candidates · archival DECam · PBFP08 a ≈ 310 AU"
  orbits_file: findings/code/decam-archive-tnos-mpc-2026-11-15/orbits.json
  el:
    a: 309.88443
    e: 0.88144
    i: 20.06885
    node: 199.54477
    peri: 346.11395
    M0: 0.47675
    n: 0.0001807988
    epoch: 2458186.506947
  obs_jd:
  - 2456398.494022
  - 2456398.498133
  - 2456398.502419
  - 2457131.589457
  - 2457131.592637
  - 2457131.595815
  - 2457133.588423
  - 2457133.591581
  - 2457133.594766
  - 2457133.597948
  - 2457133.601128
  - 2457134.587704
  - 2457134.590886
  - 2457591.543115
  - 2457814.790799
  - 2457878.517379
  - 2457893.62292
  - 2458142.873778
  - 2458143.863055
  - 2458184.803391
  - 2458186.854995
  - 2458187.860665
  - 2458215.689156
  - 2458222.644979
  - 2458233.527076
  - 2458241.656317
  - 2458241.657845
  - 2458520.88519
  dots:
  - [358.85286, -8.77901, 54.31]
  - [171.08525, 17.18502, 43.0]
  - [239.90694, -20.50559, 47.27]
  - [152.01782, 17.30093, 43.69]
  - [149.52975, 15.55682, 42.44]
  - [203.07013, -18.67869, 41.04]
  - [209.11056, -16.94369, 35.96]
  - [260.57984, -30.30934, 33.0]
  - [232.45553, -22.46157, 38.85]
  - [227.97436, -21.60355, 39.52]
reproduce:
  command: null
  files:
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFP08_ades.psv
      label: "PBFP08: the ADES 2022 PSV file submitted to the MPC (2026-11-15T14:39:38.932_0000CKdA)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE49_ades.psv
      label: "PBFE49: the ADES 2022 PSV file submitted to the MPC (2026-11-15T14:39:40.299_0000CKdB)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE61_ades.psv
      label: "PBFE61: the ADES 2022 PSV file submitted to the MPC (2026-11-15T14:39:41.490_0000CKdC)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE14_ades.psv
      label: "PBFE14: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:31.896_0000CKgF)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE26_ades.psv
      label: "PBFE26: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:33.161_0000CKgG)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE27_ades.psv
      label: "PBFE27: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:34.399_0000CKgH)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE33_ades.psv
      label: "PBFE33: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:35.620_0000CKgI)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE34_ades.psv
      label: "PBFE34: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:36.838_0000CKgJ)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE43_ades.psv
      label: "PBFE43: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:38.097_0000CKgK)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFE46_ades.psv
      label: "PBFE46: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:39.319_0000CKgL)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/PBFP15_ades.psv
      label: "PBFP15: the ADES 2022 PSV file submitted to the MPC (2026-11-15T17:37:40.572_0000CKgM)"
    - path: findings/code/decam-archive-tnos-mpc-2026-11-15/orbits.json
      label: "Orbit, arc, rms and H_V for each object, with its MPC submission ID"
  repo: null
  data_inputs: "NOIRLab Source Catalog DR2 (DECam) detections; NOIRLab Astro Data Archive InstCal images for the image checks; MPC isolated tracklet file and JPL SBDB copies of 2026-11-12"
credit:
  observed_by: "DECam on the Blanco 4 m (CTIO, MPC code W84); observers as listed in each ADES file header"
  measured_by: "NOIRLab Source Catalog DR2 single-exposure positions (Gaia DR2 frame); no position in these files is an own image measurement"
  found_by: "Paul Barbaste (H Company), search and linking run with AI agents"
data:
  survey: "DECam (W84) public archive via NOIRLab Source Catalog DR2"
  release: "NSC DR2; NOIRLab Astro Data Archive InstCal images for the image checks"
  usage_rules: "Public archive data. The MPC requires SARC review for archival W84 astrometry; these submissions are held for that review."
known_check:
  date: "2026-12-09"
  sources:
    - "JPL list of 9,622 TNOs and Centaurs of 2026-12-09, both directions: nearest catalogued orbit to each object's predicted 2026-12-09 position, and each catalogued orbit at its own first and last observation dates against our orbits (reverse test, 120″)"
    - "MPC isolated tracklet file of 2026-12-09, all stations: 8,588,045 tracklet lines near the 2000–2026 tracks tested along each orbit (20″)"
    - "JPL Small-Body Identification at each predicted 2026-12-09 position (±0.1°)"
    - "MPC WAMO status of each submission (2026-12-09)"
    - "Earlier checks (2026-11-12/16): IMCCE SkyBoT, arXiv:2611.14330 table of distant objects"
    - "Not run: MPChecker"
  result: "No match. Nearest catalogued TNO/Centaur to any predicted position: 486″; no catalogued orbit within 120″ in the reverse test; no isolated MPC tracklet within 20″ of any orbit; JPL identification finds only main-belt asteroids (≥ 33″ away, moving 15–85″/h), no TNO."
reported_to: "MPC: 11 ADES files submitted 2026-11-15 (IDs listed in the table and in orbits.json). MPC WAMO on 2026-12-09: PBFP08: all positions flagged near-duplicate; PBFE49: all positions flagged near-duplicate; PBFE61: in the whatcode queue; PBFE14: in the whatcode queue; PBFE26: in the whatcode queue; PBFE27: in the whatcode queue; PBFE33: in the whatcode queue; PBFE34: all positions flagged near-duplicate; PBFE43: in the whatcode queue; PBFE46: 13 of 14 in the whatcode queue, 1 of 14 flagged near-duplicate; PBFP15: all positions flagged near-duplicate. The MPC asked for SARC review of archival W84 astrometry, still pending; no designation or identification yet."
---

## Evidence
These are candidates. None has been confirmed by an independent team, and the MPC has not accepted these submissions: they are held for SARC review of archival W84 astrometry.

**How they were found.** An independent implementation of anchored precovery (the technique announced on 2026-11-11 by Wolk, DePue and Farritor): short arcs from a search of NOIRLab Source Catalog DR2 (DECam) detections were used as anchors, a grid of possible orbits was tested against every other archive season, and full barycentric two-body orbits (with light time) were fitted to the linked detections. 49,466 anchor tracks and 163 isolated MPC tracklets were run.

**Known-object recovery.** The same linking recovered 184 objects in the JPL Small-Body Database, 28 objects designated in 2025–2026 from short arcs, and 12 other designated objects, before any unidentified object was kept.

**Selection.** At least 8 nights over 4 or more oppositions, rms ≤ 0.15″, and no identification (below).

**Images.** Each object was looked for in the public DECam images at the predicted position, including nights not used for the orbit. Examples: PBFP08 is a point source in all 45 exposures measured (2013–2018, S/N 3.6 and up); PBFE61 is a point source in 19 exposures, 8 of them outside the linked nights (2015–2021, S/N 5.3–18). Cutouts on this page: PBFP08, six linked nights.

| object | MPC submission ID | positions / nights | years | rms (″) | a (AU) | e | i (°) | q (AU) | r 2026 (AU) | H_V | diameter (km) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PBFP08 | 2026-11-15T14:39:38.932_0000CKdA | 28 / 18 | 2013–2019 | 0.103 | 309.9 | 0.881 | 20.1 | 36.7 | 39.8 | 6.82 | 115–288 |
| PBFE49 | 2026-11-15T14:39:40.299_0000CKdB | 15 / 8 | 2014–2018 | 0.076 | 50.9 | 0.242 | 7.7 | 38.6 | 54.3 | 5.97 | 170–426 |
| PBFE61 | 2026-11-15T14:39:41.490_0000CKdC | 12 / 8 | 2015–2018 | 0.109 | 62.9 | 0.435 | 13.4 | 35.6 | 43.0 | 6.07 | 163–407 |
| PBFE14 | 2026-11-15T17:37:31.896_0000CKgF | 9 / 8 | 2014–2019 | 0.101 | 46.0 | 0.034 | 4.8 | 44.5 | 47.3 | 6.39 | 140–350 |
| PBFE26 | 2026-11-15T17:37:33.161_0000CKgG | 10 / 9 | 2014–2018 | 0.097 | 44.3 | 0.124 | 8.6 | 38.8 | 43.7 | 6.39 | 140–351 |
| PBFE27 | 2026-11-15T17:37:34.399_0000CKgH | 10 / 8 | 2014–2018 | 0.102 | 43.8 | 0.054 | 3.0 | 41.5 | 42.4 | 6.83 | 114–286 |
| PBFE33 | 2026-11-15T17:37:35.620_0000CKgI | 19 / 10 | 2013–2019 | 0.100 | 42.6 | 0.066 | 25.6 | 39.7 | 41.0 | 6.82 | 115–287 |
| PBFE34 | 2026-11-15T17:37:36.838_0000CKgJ | 10 / 8 | 2013–2018 | 0.143 | 151.0 | 0.789 | 13.0 | 31.9 | 36.0 | 8.05 | 65–163 |
| PBFE43 | 2026-11-15T17:37:38.097_0000CKgK | 14 / 11 | 2013–2019 | 0.068 | 55.5 | 0.425 | 7.8 | 31.9 | 33.0 | 7.63 | 79–198 |
| PBFE46 | 2026-11-15T17:37:39.319_0000CKgL | 14 / 8 | 2014–2019 | 0.101 | 43.7 | 0.156 | 3.7 | 36.9 | 38.9 | 7.50 | 84–210 |
| PBFP15 | 2026-11-15T17:37:40.572_0000CKgM | 19 / 12 | 2013–2019 | 0.088 | 53.7 | 0.267 | 7.3 | 39.4 | 39.5 | 7.35 | 90–225 |

**MPC near-duplicate flags.** On 2026-12-09 the MPC's WAMO service flags all positions of PBFP08, PBFE49, PBFE34 and PBFP15, and one of the 14 positions of PBFE46, as near-duplicates: the MPC already holds nearly identical observations. WAMO does not say which submission they duplicate, and none of these objects matches a catalogued object or an isolated tracklet in the checks above. Until the MPC processes the batch, whether these detections were also reported by someone else is open.

## Measured
- Positions: NOIRLab Source Catalog DR2 single-exposure detections (Gaia DR2 frame), one row per exposure, times at mid-exposure from the CCD headers (the catalogue gives exposure starts). Every row carries note Z and the exposure name in obsSubID.
- Magnitudes as given by NSC DR2 (photCat ATLAS2 is the submitter's reading of the NSC DR2 photometric calibration).
- The submitted ADES files are attached unchanged (`findings/code/<id>/*.psv`).

## Inferred
- Orbits: barycentric ecliptic J2000 two-body elements (mu = GM_sun × 1.0013414), formal uncertainties only. The panel shows PBFP08's orbit; dots show the other ten objects' positions on 2026-11-15 (heliocentric distance from each orbit).
- Diameters from H_V for geometric albedos 0.25 to 0.04. None is a dwarf-planet candidate.

## Confidence
Judgment call. Each object is a multi-opposition link with images showing a point source where predicted, and no identification in the sources checked on 2026-12-09. MPChecker was not run for these eleven.

## Left out
- PBFE03 was sent the same day as a new object by mistake; it is 2015 HN198, so its positions are precovery data. Not part of this entry.
- 13 other solid unidentified links were not submitted; 10 of them lie on an isolated MPC tracklet already reported by another team (they would be identifications). 34 weaker links (fewer nights or oppositions) were not retained.
- Files held back for rms > 0.15″ or a residual > 0.5″.

## Open questions
- SARC review and MPC processing; MPChecker for each object; new observations near the predicted 2026–2027 positions would confirm the orbits.

## Reproduce
The attached ADES files are exactly what was submitted; `orbits.json` gives each orbit with its submission ID.

## Corrections

