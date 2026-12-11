---
id: roman-1020-oct25-moving-object-3371617
name: Eastward-moving object candidate in Roman Program 1020 on October 25
short_description: A Roman single-visit moving source corroborated in six native filter acquisitions
claim: Roman WFI05 images on 25 October 2026 show an apparently uncatalogued moving object in 12 distinct exposures, with
  six independent native filter acquisitions corroborating the trail.
claim_type: discovery
status: candidate
kind: moving-object-tracklet
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 337.1617425147229
  dec_deg: -8.501941497468142
  epoch_mjd: 61338.19758940972
identifiers:
- Roman 1020 2026-10-25 WFI05 eastward-moving track at RA 337.161743
- ICRS 337.161742515 -8.501941497 at MJD UTC 61338.19758940972
summary_rows:
- label: Measured exposures
  value: '12'
- label: Arc
  value: 2.120 hours
- label: Motion
  value: 8.184 arcsec/hour
reproduce:
  files:
  - path: findings/code/roman-1020-oct25-moving-object-3371617/astrometry.csv
    label: Astrometry
  - path: findings/code/roman-1020-oct25-moving-object-3371617/motion-fit.json
    label: Motion fit
  - path: findings/code/roman-1020-oct25-moving-object-3371617/native-holdouts.json
    label: Native holdouts
  - path: findings/code/roman-1020-oct25-moving-object-3371617/prior-and-catalogue-checks.json
    label: Prior and catalogue checks
  data_inputs: Use WFI05 products of Roman Program 1020 visit 03006001, acquired on 2026-10-25. Register the Level 4 centroids
    in a common tangent plane. Train the moving path on the discovery subset and evaluate the fixed trail in the six held-out
    Level 2 calibrated exposures. Repeat using local-plane subtraction and an independently defined trail aperture with nearby
    controls.
credit:
  observed_by: Roman Program 1020
  measured_by: AI-assisted archival analysis
  found_by: Aurel Prosz (@Paureel)
data:
  survey: Roman Program 1020
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-11'
  sources:
  - Exact individually reported SkyDex Program 1020 tracks and their detection table
  - Same-detector replay of the prior selection
  - MPC published near-duplicate astrometry lookup
  - MPC orbit catalogue and precise Roman-centered JPL Horizons
  result: No match was found in the cited public position tables, MPC astrometry, or the tested orbit predictions. The earlier
    same-detector workflow linked the path before rejecting it under its published extended-source cut. Unpublished tracks
    and additional dates are unavailable for exact comparison.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Measured eastward motion
    x_label: Hours from first position
    y_label: East offset (arcsec)
    series:
    - label: fixed-prediction native holdout
      style: points
      points:
      - - 0.0
        - 0.0
      - - 0.40983861111111114
        - 3.3979155601299795
      - - 0.8136061111111111
        - 6.66306141227703
      - - 1.2208427777777777
        - 9.979211901500642
      - - 1.6194066666666664
        - 13.189768566539962
      - - 2.021439722222222
        - 16.50435497907331
    - label: registered Level 4 centroid
      style: points
      points:
      - - 0.10180916666666666
        - 0.9187082106654144
      - - 0.5107805555555556
        - 4.258483474771539
      - - 0.9119461111111111
        - 7.357625768859197
      - - 1.3200502777777776
        - 10.813111782001032
      - - 1.7177466666666668
        - 14.006043764681314
      - - 2.1197797222222223
        - 17.35801872674916
images:
  fov_arcsec: 20.0
  scale_label: 20″ · north up, east left
  cutouts:
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-01.webp
    label: Roman F062 · 03:55:42 UTC
    crosshair:
    - 0.914453
    - 0.457893
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-02.webp
    label: Roman F106 · 04:20:18 UTC
    crosshair:
    - 0.744557
    - 0.475619
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-03.webp
    label: Roman F129 · 04:44:31 UTC
    crosshair:
    - 0.581299
    - 0.492205
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-04.webp
    label: Roman F158 · 05:08:57 UTC
    crosshair:
    - 0.415492
    - 0.50909
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-05.webp
    label: Roman F184 · 05:32:52 UTC
    crosshair:
    - 0.254964
    - 0.52454
  - src: findings/assets/roman-1020-oct25-moving-object-3371617/epoch-06.webp
    label: Roman F087 · 05:56:59 UTC
    crosshair:
    - 0.089235
    - 0.540656
---

## Evidence

The calibrated Roman images show a moving source over **2.120 hours** on 25 October 2026. The velocity is **8.184″/hour**. The six chronological cutouts show the actual held-out exposures on a fixed 20″ sky field. Each crosshair marks the measured center of the trail. The sequence plays at an even pace and the filter changes between frames.

## Measurements

The combined fit uses 12 distinct acquisition times from registered Level 4 centroids and held-out Level 2 measurements. At UTC 2026-10-25T04:44:31.725 the fitted ICRS position is (337.161742515°, -8.501941497°). The east and north rates are +8.143 and -0.814″/hour. Moving and fixed fits have two-dimensional RMS residuals of 0.049″ and 5.658″, respectively. All observed motion is on one date. [Roman archive](https://roman.ipac.caltech.edu/) · [Public archive data](https://registry.opendata.aws/stpubdata/)

The position and direction were frozen from the discovery subset before evaluating the held-out native data. The trail fit restores only pixels flagged `JUMP_DET` in its more sensitive branch. The results with that flag masked are included in the attachment. An independent aperture with a fitted local background and displaced controls again detects positive flux at each predicted position. Both methods use the same six held-out acquisitions. Their scores express local empirical noise and do not estimate a global false-alarm probability.

| UTC midpoint | Filter | Native trail score | Independent aperture score | Centroid offset |
| --- | --- | ---: | ---: | ---: |
| 03:55:42.743 | F062 | 8.31 | 5.72 | 0.056″ |
| 04:20:18.162 | F106 | 7.37 | 10.42 | 0.015″ |
| 04:44:31.725 | F129 | 10.65 | 9.44 | 0.020″ |
| 05:08:57.777 | F158 | 19.08 | 10.77 | 0.024″ |
| 05:32:52.607 | F184 | 12.58 | 7.81 | 0.045″ |
| 05:56:59.926 | F087 | 7.47 | 8.57 | 0.002″ |

## Identity and prior work

The MPC published astrometry lookup returned zero matches for the 5 queried Roman centroids at a 10″ and 60 s tolerance. Four archived Webb measurements were recovered in a cross-station positive check. The independent catalogue propagation used Roman's observer state. The nearest tested exact nominal orbit, 2025 DP39, was 275.2″ from the trail at the median epoch and differed in motion by 4.60″/hour. A separate known Roman asteroid recovered with a median position error of 0.074″. [MPC near-duplicate service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/cnd/) · [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/)

Two sparse historical arcs received a separate search of bound two-body linkage models over the Roman-observed position and motion. The tests sample a finite set of orbital families and omit possible planet-close-encounter histories.

- `2015 HH419` has a best residual RMS of 7467.4″ against its historical astrometry in the tested two-body linkage family.
- `2015 FB577` has a best residual RMS of 436.2″ against its historical astrometry in the tested two-body linkage family.

The earlier Program 1020 report searched the same field and made some tracks available only as aggregate counts. Among 26 individually located same-date tracks, the closest, `SH-R1020-041`, differs by 335.0″ and 9.40″/hour. The same-detector replay links this trail before quality selection, but 9 of 10 inputs were flagged extended and the earlier cut allows a maximum of 60%. No listed prior row matched the trail. Unpublished tracks and detections outside the screened orbital catalogue leave priority provisional. [Earlier Roman report and tables](https://skydex.org/roman-1020-kbo-candidates)

## Confidence and open questions

The observations establish sky motion. The single-date arc leaves distance, orbit, physical class and formal designation open.

## Reproduce

Use WFI05 products of Roman Program 1020 visit 03006001, acquired on 2026-10-25. Register the Level 4 centroids in a common tangent plane. Train the moving path on the discovery subset and evaluate the fixed trail in the six held-out Level 2 calibrated exposures. Repeat using local-plane subtraction and an independently defined trail aperture with nearby controls.

The attached tables record the derived measurements and comparisons.
