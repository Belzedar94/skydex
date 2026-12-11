---
id: roman-1020-oct25-moving-object-3372179
name: Northeast-moving object candidate in Roman Program 1020 on October 25
short_description: A Roman single-visit moving source corroborated in six native filter acquisitions
claim: Roman WFI05 images on 25 October 2026 show an apparently uncatalogued moving object in 23 distinct exposures, with
  six independent native filter acquisitions corroborating the trail.
claim_type: discovery
status: candidate
kind: moving-object-tracklet
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 337.2179049079699
  dec_deg: -8.491506716415252
  epoch_mjd: 61338.19758940972
identifiers:
- Roman 1020 2026-10-25 WFI05 northeast-moving track at RA 337.217905
- ICRS 337.217904908 -8.491506716 at MJD UTC 61338.19758940972
summary_rows:
- label: Measured exposures
  value: '23'
- label: Arc
  value: 2.336 hours
- label: Motion
  value: 6.925 arcsec/hour
reproduce:
  files:
  - path: findings/code/roman-1020-oct25-moving-object-3372179/astrometry.csv
    label: Astrometry
  - path: findings/code/roman-1020-oct25-moving-object-3372179/focused-nbody-check.json
    label: Focused nbody check
  - path: findings/code/roman-1020-oct25-moving-object-3372179/motion-fit.json
    label: Motion fit
  - path: findings/code/roman-1020-oct25-moving-object-3372179/native-holdouts.json
    label: Native holdouts
  - path: findings/code/roman-1020-oct25-moving-object-3372179/prior-and-catalogue-checks.json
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
    - label: registered Level 4 centroid
      style: points
      points:
      - - 0.0
        - 0.0
      - - 0.2148927777777778
        - 0.6859835067447367
      - - 0.31323305555555553
        - 1.00782999936639
      - - 0.42284777777777777
        - 1.32300461652259
      - - 0.6238641666666667
        - 1.9511986576600515
      - - 0.7274077777777778
        - 2.289245719533604
      - - 0.8274825
        - 2.644171674795922
      - - 1.0250297222222222
        - 3.2875861768726553
      - - 1.128573611111111
        - 3.5889432544943674
      - - 1.2338519444444445
        - 3.9511020320026793
      - - 1.433133888888889
        - 4.583948576990549
      - - 1.5340755555555554
        - 4.935309588555536
      - - 1.8308302777777776
        - 5.9034299962429175
      - - 1.9291702777777777
        - 6.240506390590399
      - - 2.0344486111111113
        - 6.51293398395938
      - - 2.2328633333333334
        - 7.152116144749613
      - - 2.3364072222222223
        - 7.513346997130979
    - label: fixed-prediction native holdout
      style: points
      points:
      - - 0.11308361111111111
        - 0.37493414010227244
      - - 0.5229222222222222
        - 1.6903938798109233
      - - 0.9266897222222222
        - 2.9267767386485604
      - - 1.333926388888889
        - 4.269434820155463
      - - 1.7324902777777778
        - 5.5861070227202925
      - - 2.134523333333333
        - 6.851049417561114
images:
  fov_arcsec: 20.0
  scale_label: 20″ · north up, east left
  cutouts:
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-01.webp
    label: Roman F062 · 03:55:42 UTC
    crosshair:
    - 0.662076
    - 0.814674
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-02.webp
    label: Roman F106 · 04:20:18 UTC
    crosshair:
    - 0.596303
    - 0.684062
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-03.webp
    label: Roman F129 · 04:44:31 UTC
    crosshair:
    - 0.534484
    - 0.560343
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-04.webp
    label: Roman F158 · 05:08:57 UTC
    crosshair:
    - 0.467351
    - 0.435994
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-05.webp
    label: Roman F184 · 05:32:52 UTC
    crosshair:
    - 0.401516
    - 0.312848
  - src: findings/assets/roman-1020-oct25-moving-object-3372179/epoch-06.webp
    label: Roman F087 · 05:56:59 UTC
    crosshair:
    - 0.338268
    - 0.192079
---

## Evidence

The calibrated Roman images show a moving source over **2.336 hours** on 25 October 2026. The velocity is **6.925″/hour**. The six chronological cutouts show the actual held-out exposures on a fixed 20″ sky field. Each crosshair marks the measured center of the trail. The sequence plays at an even pace and the filter changes between frames.

## Measurements

The combined fit uses 23 distinct acquisition times from registered Level 4 centroids and held-out Level 2 measurements. At UTC 2026-10-25T04:44:31.725 the fitted ICRS position is (337.217904908°, -8.491506716°). The east and north rates are +3.220 and +6.131″/hour. Moving and fixed fits have two-dimensional RMS residuals of 0.043″ and 4.903″, respectively. All observed motion is on one date. [Roman archive](https://roman.ipac.caltech.edu/) · [Public archive data](https://registry.opendata.aws/stpubdata/)

The position and direction were frozen from the discovery subset before evaluating the held-out native data. The trail fit restores only pixels flagged `JUMP_DET` in its more sensitive branch. The results with that flag masked are included in the attachment. An independent aperture with a fitted local background and displaced controls again detects positive flux at each predicted position. Both methods use the same six held-out acquisitions. Their scores express local empirical noise and do not estimate a global false-alarm probability.

| UTC midpoint | Filter | Native trail score | Independent aperture score | Centroid offset |
| --- | --- | ---: | ---: | ---: |
| 03:55:42.743 | F062 | 11.59 | 5.94 | 0.092″ |
| 04:20:18.162 | F106 | 16.37 | 6.73 | 0.033″ |
| 04:44:31.725 | F129 | 9.75 | 8.12 | 0.042″ |
| 05:08:57.777 | F158 | 15.76 | 8.56 | 0.021″ |
| 05:32:52.607 | F184 | 9.78 | 5.25 | 0.057″ |
| 05:56:59.926 | F087 | 11.91 | 4.24 | 0.007″ |

## Identity and prior work

The MPC published astrometry lookup returned zero matches for the 6 queried Roman centroids at a 10″ and 60 s tolerance. Four archived Webb measurements were recovered in a cross-station positive check. The independent catalogue propagation used Roman's observer state. The nearest tested exact nominal orbit, (143400) 2003 BX34, was 308.2″ from the trail at the median epoch and differed in motion by 10.48″/hour. A separate known Roman asteroid recovered with a median position error of 0.074″. [MPC near-duplicate service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/cnd/) · [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/)

Two sparse historical arcs received a separate search of bound two-body linkage models over the Roman-observed position and motion. The tests sample a finite set of orbital families and omit possible planet-close-encounter histories.

- `2015 HH419` has a best residual RMS of 122.5″ against its historical astrometry in the tested two-body linkage family.
- `2015 FB577` has a best residual RMS of 288.1″ against its historical astrometry in the tested two-body linkage family. A targeted eight-planet refit of the strongest `2015 HH419` branch still misses its historical positions by 128.1″ RMS, compared with 0.042″ in that object’s own fit.

The earlier Program 1020 report searched the same field and made some tracks available only as aggregate counts. Among 26 individually located same-date tracks, the closest, `SH-R1020-049`, differs by 158.0″ and 8.04″/hour. The same-detector replay links this trail before quality selection, but 22 of 23 inputs were flagged extended and the earlier cut allows a maximum of 60%. No listed prior row matched the trail. Unpublished tracks and detections outside the screened orbital catalogue leave priority provisional. [Earlier Roman report and tables](https://skydex.org/roman-1020-kbo-candidates)

## Confidence and open questions

The observations establish sky motion. The single-date arc leaves distance, orbit, physical class and formal designation open.

## Reproduce

Use WFI05 products of Roman Program 1020 visit 03006001, acquired on 2026-10-25. Register the Level 4 centroids in a common tangent plane. Train the moving path on the discovery subset and evaluate the fixed trail in the six held-out Level 2 calibrated exposures. Repeat using local-plane subtraction and an independently defined trail aperture with nearby controls.

The attached tables record the derived measurements and comparisons.
