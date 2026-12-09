---
id: pbt08-tno-candidate
name: PBT08
short_description: "TNO candidate on a 34° inclined orbit, ~50 AU away, seen in four oppositions"
subtitle: "Archival DECam (W84) 2017–2022 · a 46.6 AU · e 0.23 · i 34.1° · H_V ≈ 5.65"
claim: "A trans-Neptunian object candidate, PBT08, recovered in archival DECam data over four oppositions (2017, 2019, 2021, 2022; 14 positions on 11 nights) with a two-body orbit fit at 0.10″ rms, matching no known object in the sources checked on 2026-12-09."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-10-31"
viewer: solar-orbit
coords:
  ra_deg: 204.4310416
  dec_deg: 15.9487114
  epoch_mjd: 57814.401560
identifiers:
  - "PBT08 (MPC trkSub)"
summary_rows:
  - label: orbit
    value: "a 46.56 AU · e 0.227 · i 34.10°"
    dim: "q 35.99 AU · barycentric two-body fit, rms 0.10″"
  - label: arc
    value: "14 positions / 11 nights / 4 oppositions"
    dim: "2017-03-02 – 2022-04-24, DECam W84"
  - label: size
    value: "H_V ≈ 5.65 ± 0.18"
    dim: "≈ 200–490 km for albedo 0.25–0.04"
  - label: today
    value: "≈ 49.8 AU from Earth, RA 210.64° Dec +8.25°"
    dim: "predicted for 2026-12-09"
  - label: MPC
    value: "submitted 2026-11-07, in processing"
    dim: "WAMO 2026-12-09: whatcode queue; SARC review of archival W84 data"
viewer_data:
  export_pill: "TNO candidate PBT08 · archival DECam · 4 oppositions"
  el:
    a: 46.559097
    e: 0.227063
    i: 34.096963
    node: 56.344923
    peri: 260.095386
    M0: 259.428736
    n: 0.0031044762
    epoch: 2458621.488592
  obs_jd:
  - 2457814.902361
  - 2457840.753590
  - 2457843.792806
  - 2457844.750212
  - 2457865.729927
  - 2458520.868845
  - 2458520.871218
  - 2458548.789221
  - 2458549.780342
  - 2459298.810584
  - 2459298.814176
  - 2459365.656688
  - 2459693.659908
  - 2459693.660409
reproduce:
  command: null
  files:
    - path: findings/code/pbt08-tno-candidate/PBT08_ades.psv
      label: "The ADES PSV file submitted to the MPC (2026-11-07T10:54:17.573_0000CJ9T), unchanged"
    - path: findings/code/pbt08-tno-candidate/orbit.json
      label: "Barycentric state, elements, fit rms, H_V and the MPC submission ID"
  repo: null
  data_inputs: "NOIRLab Source Catalog DR2 (DECam) detections and NOIRLab Astro Data Archive InstCal images; MPC isolated tracklet file and JPL TNO/Centaur list of 2026-12-09 for the identity checks"
credit:
  observed_by: "DECam on the Blanco 4 m (CTIO, MPC code W84); observers as listed in the ADES file header"
  measured_by: "9 positions from NOIRLab Source Catalog DR2 (Gaia DR2 frame); 5 positions (2021, 2022) from PSF fits on the archival images by Paul Barbaste"
  found_by: "Paul Barbaste (H Company)"
data:
  survey: "DECam (W84) public archive via NOIRLab Source Catalog DR2 and the NOIRLab Astro Data Archive"
  release: "NSC DR2; InstCal images (CP WCS referred to Gaia DR2)"
  usage_rules: "Public archive data. The MPC requires SARC review for archival W84 astrometry; this submission is held for that review."
known_check:
  date: "2026-12-09"
  sources:
    - "JPL list of 9,622 TNOs and Centaurs (2026-12-09): nearest catalogued orbit to today's predicted position, and the reverse test (each catalogued orbit at its own first and last observation dates against PBT08's orbit)"
    - "MPC isolated tracklet file of 2026-12-09, all stations: 268,723 lines near the 2000–2026 track tested along the orbit"
    - "JPL Small-Body Identification at the predicted position for 2026-12-09 (±0.1°)"
    - "MPC WAMO status of the submission (2026-12-09)"
    - "Earlier, 2026-11-02 to 2026-11-12: SkyBoT and JPL identification at several epochs, blind recovery of the 2017 arc by an independent linking pipeline, ITF and JPL reverse tests of 2026-11-12"
    - "Not run: MPChecker"
  result: "No match. Nearest catalogued TNO today: (2021 RK220) at 658″; no catalogued orbit within 120″ in the reverse test; no isolated MPC tracklet within 20″ of the orbit; JPL identification finds only main-belt asteroid 855874 (2011 LS36) at 304″."
reported_to: "MPC: ADES file submitted 2026-11-07 (2026-11-07T10:54:17.573_0000CJ9T, 14 positions). WAMO on 2026-12-09: all 14 positions in the 'whatcode' processing queue; the MPC asked for SARC review of archival W84 astrometry, still pending."
---

## Evidence
This is a candidate. It has not been confirmed by an independent team, and the MPC has not yet processed the submission (held for SARC review of archival W84 data).

**How it was found.** A multi-night, parallax-based search for distant TNOs (50–150 AU) in single-night NOIRLab Source Catalog DR2 detections over the DECam sky outside DES linked four 2017 detections into one track. Follow-up on archival images then recovered the object in 2019, 2021 and 2022.

**Four oppositions.** 14 positions on 11 nights from 2017-03-02 to 2022-04-24 fit one barycentric two-body orbit at 0.10″ rms (max 0.17″). An independent numerical test-particle integration of the same positions gives the same fit (rms 0.10″), and holding out each season in turn predicts it to 0.12–0.41″ rms.

**Independent link.** A separate linking pipeline, run blind on the 2017 arc alone, recovered the same orbit.

**Images.** The object is seen in the single-epoch cutouts at all four epochs (matched-filter S/N 12–15, point-like), and Legacy Survey DR10 coadds show nothing static at the member positions. A 2017-03-01 z-band exposure outside the search selection also holds it at S/N 7.8.

## Measured
- 14 positions (Gaia DR2 frame), times at mid-exposure from the CCD headers: 9 from NSC DR2, 5 from PSF fits on the 2021 and 2022 InstCal images. Uncertainties 0.10″ (NSC) and 0.05–0.07″ (pixel fits).
- Magnitudes in g, r, i, z calibrated on PS1: g ≈ 22.9, r ≈ 22.3, i ≈ 22.3.
- The submitted ADES file is attached unchanged.

## Inferred
- Barycentric ecliptic J2000 two-body orbit (mu = GM_sun × 1.0013414): a = 46.56 AU, e = 0.227, i = 34.10°, q = 35.99 AU. Heliocentric distance ≈ 50.7 AU in 2019; ≈ 49.8 AU from Earth on 2026-12-09.
- H_V ≈ 5.65 ± 0.18 (median of 14 epochs); diameter ≈ 197–492 km for albedos 0.25–0.04.

## Confidence
Judgment call, high for the object being real: four oppositions, a sub-0.2″ fit, an independent blind link and clean single-epoch images. Novelty rests on the identity checks listed above; MPChecker was not run and the MPC's own processing is pending.

## Left out
- A single-night NSC z detection on 2015-04-09 that fitted the arc was rejected: it is a static red source in Legacy Survey DR10.

## Open questions
- SARC review and MPC processing (designation or identification).
- MPChecker; recovery near the predicted position with a 4 m-class telescope.

## Reproduce
The attached ADES file is exactly what was submitted; `orbit.json` gives the state vector and elements fitted to it.

## Corrections
