---
id: decam-nsc-highlat-tnos-mpc-2026-11-17
name: PBQ3P08
batch_count: 2
short_description: "Two TNO candidates at 30 and 38 AU from a high-latitude DECam archive search"
claim: "Two trans-Neptunian object candidates linked over 6–7 nights (2015–2018) in NOIRLab Source Catalog DR2 DECam detections at high ecliptic latitude, seen on independent nights, with no identification in the sources checked on 2026-12-09, submitted to the MPC on 2026-11-17."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-16"
viewer: solar-orbit
coords:
  ra_deg: 155.4210116
  dec_deg: 19.8120706
  epoch_mjd: 57078.213204
identifiers:
  - "PBQ3P08 (MPC trkSub)"
  - "PBQ3P13 (MPC trkSub)"
images:
  fov_arcsec: 21
  scale_label: "21″ DECam stamp in the CCD pixel frame (not rotated to north up), centred on the predicted position"
  cutouts:
  - src: findings/assets/decam-nsc-highlat-tnos-mpc-2026-11-17/2015-02-25_r.webp
    label: "DECam r · 2015-02-25 · 30 s · S/N 11.2"
  - src: findings/assets/decam-nsc-highlat-tnos-mpc-2026-11-17/2016-01-15_r.webp
    label: "DECam r · 2016-01-15 · 42 s · S/N 17.5"
summary_rows:
  - label: candidates
    value: "2 TNOs submitted to the MPC"
    dim: "2026-11-17, 08:50 UTC"
  - label: PBQ3P08
    value: "a 45.3 AU · e 0.35 · i 18.2°"
    dim: "30.0 AU at mid-arc · H_V 7.5 · 14 positions / 7 nights"
  - label: PBQ3P13
    value: "a 42.8 AU · e 0.10 · i 37.0°"
    dim: "38.5 AU at mid-arc · H_V 6.5 · 7 positions / 6 nights"
  - label: search
    value: "10,902 deg², NSC DR2 high ecliptic latitude"
    dim: "no dwarf-planet candidate found"
  - label: status
    value: "MPC processing, SARC review pending"
    dim: "archival W84 astrometry"
viewer_data:
  export_pill: "2 TNO candidates · archival DECam · high ecliptic latitude"
  orbits_file: findings/code/decam-nsc-highlat-tnos-mpc-2026-11-17/orbits.json
  el:
    a: 45.274114
    e: 0.349035
    i: 18.216188
    node: 122.708978
    peri: 15.337948
    M0: 9.652394
    n: 0.0032375779
    epoch: 2458181.710031
  obs_jd:
  - 2457078.713204
  - 2457078.714404
  - 2457078.715025
  - 2457078.715693
  - 2457078.716343
  - 2457078.71699
  - 2457402.818016
  - 2457402.819029
  - 2457818.632878
  - 2457865.530311
  - 2458168.747292
  - 2458170.770369
  - 2458193.654909
  - 2458193.66435
reproduce:
  command: null
  files:
    - path: findings/code/decam-nsc-highlat-tnos-mpc-2026-11-17/PBQ3P08_ades.psv
      label: "PBQ3P08: the ADES 2022 PSV file submitted to the MPC (2026-11-17T08:50:44.174_0000CKxB)"
    - path: findings/code/decam-nsc-highlat-tnos-mpc-2026-11-17/PBQ3P13_ades.psv
      label: "PBQ3P13: the ADES 2022 PSV file submitted to the MPC (2026-11-17T08:50:45.511_0000CKxC)"
    - path: findings/code/decam-nsc-highlat-tnos-mpc-2026-11-17/orbits.json
      label: "Orbit, arc, rms and H_V for each object, with its MPC submission ID"
  repo: null
  data_inputs: "NOIRLab Source Catalog DR2 (DECam) detections; NOIRLab Astro Data Archive images for the image checks; MPC isolated tracklet file of 2026-11-15"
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
    - "MPC isolated tracklet file of 2026-12-09, all stations: 1,238,539 tracklet lines near the 2000–2026 tracks tested along each orbit (20″)"
    - "JPL Small-Body Identification at each predicted 2026-12-09 position (±0.1°)"
    - "MPC WAMO status of each submission (2026-12-09)"
    - "Earlier checks (2026-11-12/16): IMCCE SkyBoT, arXiv:2611.14330 table of distant objects"
    - "Not run: MPChecker"
  result: "No match. Nearest catalogued TNO/Centaur to any predicted position: 5544″; no catalogued orbit within 120″ in the reverse test; no isolated MPC tracklet within 20″ of any orbit; JPL identification finds only main-belt asteroids near PBQ3P08 (≥ 259″ away, moving 39–78″/h) and no object within 0.1° of PBQ3P13."
reported_to: "MPC: 2 ADES files submitted 2026-11-17 (PBQ3P08 2026-11-17T08:50:44.174_0000CKxB, PBQ3P13 2026-11-17T08:50:45.511_0000CKxC). MPC WAMO on 2026-12-09: PBQ3P08: in the whatcode queue; PBQ3P13: in the whatcode queue. The MPC asked for SARC review of archival W84 astrometry, still pending; no designation or identification yet."
---

## Evidence
These are candidates. None has been confirmed by an independent team, and the MPC has not accepted these submissions: like earlier archival W84 submissions, they wait for SARC review.

**How they were found.** Search Q3 linked NOIRLab Source Catalog DR2 (DECam) detections over 10,902 deg² at high ecliptic latitude, looking for distant dwarf-planet-size objects. It found no dwarf-planet candidate; three real objects without designation came out, of which these two passed every check.

**Images.** Both are seen in the exposures of the linked nights and on nights that were not used to build the link: PBQ3P08 on 2016-02-27, 2016-02-28 and 2021-04-28; PBQ3P13 on 2017-05-14, 2017-07-23, 2018-09-07 and 2018-09-15. Cutouts on this page: PBQ3P08.

| object | MPC submission ID | positions / nights | arc | a (AU) | e | i (°) | q (AU) | H_V |
|---|---|---|---|---|---|---|---|---|
| PBQ3P08 | 2026-11-17T08:50:44.174_0000CKxB | 14 / 7 | 2015-02-25 – 2018-03-16 | 45.3 | 0.349 | 18.2 | 29.5 | 7.5 |
| PBQ3P13 | 2026-11-17T08:50:45.511_0000CKxC | 7 / 6 | 2016-07-24 – 2018-05-18 | 42.8 | 0.102 | 37.0 | 38.5 | 6.5 |

## Measured
- Positions: NOIRLab Source Catalog DR2 single-exposure detections (Gaia DR2 frame), times at mid-exposure from the CCD headers. The submitted ADES files are attached unchanged.
- PBQ3P08 has 4 nights with a single exposure; PBQ3P13 has 7 positions, 5 of them single-exposure nights.

## Inferred
- Barycentric ecliptic J2000 two-body orbits (mu = GM_sun × 1.0013414), formal only. Distance at mid-arc: about 30.0 AU (PBQ3P08) and 38.5 AU (PBQ3P13).
- Neither is a dwarf-planet candidate (H_V 7.5 and 6.5).

## Confidence
Judgment call. Short arcs for PBQ3P13 in particular; the independent image nights are the main evidence that both are real.

## Left out
- Q3 object P06 is real but an isolated tracklet from another team lies on its orbit; P11 is only probable; P09 and P10 duplicate an object of arXiv:2611.14330; P07 and P12 are not objects. None of these is in this entry.

## Open questions
- SARC review and MPC processing; MPChecker; recovery near the predicted positions.

## Reproduce
The attached ADES files are exactly what was submitted; `orbits.json` gives each orbit with its submission ID.

## Corrections

