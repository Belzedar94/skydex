---
id: jwst-cosmos-web-75-moving-object
name: Apparently uncatalogued moving object in JWST COSMOS-Web imaging
short_description: A previously unreported moving source in two independently acquired JWST COSMOS-Web passbands
claim: Eight dithered JWST NIRCam measurements on 6 January 2024 trace an apparently uncatalogued moving object across separate
  F277W and F444W observations. No reviewed Solar System orbit matches the sky trajectory.
claim_type: discovery
status: candidate
kind: moving-object-tracklet
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 150.48072771
  dec_deg: 2.255456269
  epoch_mjd: 60315.84129717014
identifiers:
- JWST 1727 observation 75 visit 1 NRCALONG
- ICRS 150.480727710 +2.255456269 at MJD UTC 60315.84129717014
summary_rows:
- label: Native detections
  value: '8'
- label: Displacement
  value: 6.17 arcsec
- label: Observing span
  value: 56.19 minutes
reproduce:
  files:
  - path: findings/code/jwst-cosmos-web-75-moving-object/candidate-1742-astrometry.csv
    label: Candidate 1742 astrometry
  - path: findings/code/jwst-cosmos-web-75-moving-object/candidate-1742-known-object-exclusions.json
    label: Candidate 1742 known object exclusions
  - path: findings/code/jwst-cosmos-web-75-moving-object/candidate-1742-linear-astrometry.json
    label: Candidate 1742 linear astrometry
  - path: findings/code/jwst-cosmos-web-75-moving-object/jwst-1742-independent-replay.json
    label: Jwst 1742 independent replay
  - path: findings/code/jwst-cosmos-web-75-moving-object/minor-planet-catalogue-check.json
    label: Minor planet catalogue check
  - path: findings/code/jwst-cosmos-web-75-moving-object/mpc-near-duplicate-check.json
    label: Mpc near duplicate check
  - path: findings/code/jwst-cosmos-web-75-moving-object/nearby-skydex-orbit-comparison.json
    label: Nearby skydex orbit comparison
  data_inputs: Read JWST COSMOS-Web PID 1727 observation 75 visit 1 NRCALONG calibrated exposure products in the astrometry
    table. Register the four F277W frames and fit the discovery path. Holding its time and position fixed, evaluate four separate
    F444W acquisitions with leave-one-epoch-out static-reference subtraction. Compare source motion with exact JWST-centered
    JPL ephemerides and catalogued astrometry.
credit:
  observed_by: JWST COSMOS-Web
  measured_by: AI-assisted archival analysis
  found_by: Aurel Prosz (@Paureel)
data:
  survey: JWST COSMOS-Web
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-11'
  sources:
  - JPL SB identification and exact JWST Horizons
  - MPC orbit export and independent eight-planet propagation
  - IMCCE SkyBoT
  - COSMOS-Web archive and exact NIRCam program, dates, and coordinates in literature
  - Minor Planet Center near-duplicate astrometry search with positive check
  - Exact live SkyDex entries and the published DECam COSMOS KBO1 orbital clone family
  result: The available published catalog and precise telescope-vantage checks found no matching body. The approximate single-night
    arc could still link to an earlier isolated report.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Measured motion across independent acquisitions
    x_label: Hours from first measurement
    y_label: East offset (arcsec)
    series:
    - label: F277W
      style: points
      points:
      - - 0.0
        - 0.0
      - - 0.09841777777777777
        - -0.5287571672183609
      - - 0.2564975
        - -1.3595659728473963
      - - 0.35491527777777776
        - -1.8875967365140436
    - label: F444W
      style: points
      points:
      - - 0.5815816666666667
        - -3.0132265609867637
      - - 0.6770127777777778
        - -3.525449020173276
      - - 0.8380791666666667
        - -4.355962691892203
      - - 0.9364969444444444
        - -4.846613710726384
images:
  fov_arcsec: 9
  scale_label: "9″ · north up, east left"
  cutout_label: "JWST NIRCam difference images · 2024-01-06 UTC"
  cutouts:
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-01.webp
    label: "JWST F277W · 19:43:23 UTC"
    crosshair: [0.228928, 0.286303]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-02.webp
    label: "JWST F277W · 19:49:18 UTC"
    crosshair: [0.287679, 0.332426]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-03.webp
    label: "JWST F277W · 19:58:47 UTC"
    crosshair: [0.379991, 0.401823]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-04.webp
    label: "JWST F277W · 20:04:41 UTC"
    crosshair: [0.438661, 0.457895]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-05.webp
    label: "JWST F444W · 20:18:17 UTC"
    crosshair: [0.563731, 0.551860]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-06.webp
    label: "JWST F444W · 20:24:00 UTC"
    crosshair: [0.620645, 0.594984]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-07.webp
    label: "JWST F444W · 20:33:40 UTC"
    crosshair: [0.712924, 0.664369]
  - src: findings/assets/jwst-cosmos-web-75-moving-object/epoch-08.webp
    label: "JWST F444W · 20:39:35 UTC"
    crosshair: [0.767441, 0.710339]
---

## Evidence

**Private research draft, 11 December 2026.** A repeatable source moves by 6.17 arcsec in eight calibrated NIRCam exposures acquired on 6 January 2024. The estimated trajectory from the four F277W discovery exposures predicts the motion in the independently acquired F444W sequence. The documented catalog and literature searches returned no identification. The short arc supports a previously unreported moving-object candidate, with orbital class and distance still open.

The viewer cycles the eight measured JWST exposures in chronological order across a fixed 9″ field. Follow the marked trail from upper left to lower right. Each frame subtracts the median of the other exposures in the same filter to suppress the stationary sky. The marker gives the measured position, and the exposures are shown at an even pace.

## Measurements

The products are from JWST COSMOS-Web program 1727, observation 75, visit 1, NRCALONG. The fitted tangent-plane position at UTC MJD 60315.84129717014 is ICRS RA 150.480727710°, Dec +2.255456269°. The angular rate is 6.57 arcsec/hr. The east and north components are −5.166 and −4.059 arcsec/hr. Their formal component errors are 0.020 and 0.041 arcsec/hr, respectively, and omit additional astrometric systematics. The eight centroids leave a two-dimensional residual RMS of 0.036 arcsec around the linear trajectory, compared with 2.111 arcsec about a constant sky position. [COSMOS-Web program information](https://www.stsci.edu/jwst-program-info/program/?program=1727) · [JWST image products](https://jwst-docs.stsci.edu/accessing-jwst-data/jwst-science-data-overview)

| Filter | Exposure midpoint UTC on 2024-01-06 | Measured RA, ICRS deg | Measured Dec, ICRS deg | Fixed-position local S/N |
| --- | --- | ---: | ---: | ---: |
| F277W | 19:43:23.725 | 150.4814058795 | +2.2559906263 | 13.00 |
| F277W | 19:49:18.029 | 150.4812588886 | +2.2558753198 | 11.49 |
| F277W | 19:58:47.116 | 150.4810279293 | +2.2557018272 | 10.29 |
| F277W | 20:04:41.420 | 150.4808811403 | +2.2555616476 | 9.35 |
| F444W | 20:18:17.419 | 150.4805682229 | +2.2553267345 | 10.62 |
| F444W | 20:24:00.971 | 150.4804258285 | +2.2552189240 | 10.87 |
| F444W | 20:33:40.810 | 150.4801949513 | +2.2550454626 | 6.61 |
| F444W | 20:39:35.114 | 150.4800585536 | +2.2549305381 | 4.56 |

The local S/N measures a positive trail-shaped difference at the original F277W prediction. The astrometry column comes from fitting the native pixel centers nearby. With four centroids fitted independently in each filter, the angular motion components are (−5.308, −4.285) arcsec/hr in F277W and (−5.164, −3.995) arcsec/hr in F444W. The largest distance between a held centroid and the independent early native-centroid fit is 0.225 arcsec. The median fitted fluxes are about 93 nJy in F277W and 173 nJy in F444W, equivalent to AB 26.48 and 25.81. These values use the FITS pixel solid angle and a simple trail template, with no full JWST point-spread-function aperture correction.

## Observational checks

The initial F277W-only blind linkage produced 1,798 loose mathematical tracks, including 33 with four detection assignments. Twenty-three time-permutation trials yielded a median of 27 four-assignment tracks, so the discovery-stage linking score alone carried little specificity. The forced F277W and F444W replays each required positive support at three positions and left one distinct moving source, with two nearly identical seed linkages. These trial counts are descriptive and do not give a global false-alarm probability.

The eight native stamps use a leave-one-frame same-band stationary reference. The candidate repeats in different detector locations spanning about 872 pixels in detector x. Six of eight native stamps favor the expected ∼7.2-pixel trail over an untrailed profile with the same number of fit parameters. The original common-grid analysis lacked adequate first-exposure F444W coverage. The native-pixel analysis retains 94% of the expected template support there and recovers the source at the position specified before opening that exposure. Four simultaneous F150W SCA frames on independent short-wave detectors give fixed-position S/N estimates 6.42, 2.87, 0.51 and −0.16. This provides one useful additional detector-level measurement. The repeating motion evidence comes from the two separated long-wave acquisitions in the same telescope instrument.

## Identity and priority

An observer-specific JPL search used the Horizons JWST state and the full detector area at 20:08 UTC. Its high-fidelity second pass found zero catalogued asteroids with nominal locations in the 0.034° half-width box, using V limit 29 and retaining objects with no catalogue magnitude. The corresponding comet search returned no matches. An independent check started with 92 IMCCE SkyBoT objects from a 0.65° geocentric cone and transformed their approximate sky positions to the JWST vantage. The nearest nominal sky position remained about 310 arcsec from the candidate. Exact JWST-centered JPL Horizons ephemerides placed the closest object, (354524) 2004 RP84, at least 308.7 arcsec away across the observed sequence. Five other exact comparisons are farther. Two more distant exact requests returned 503. These checks cover known orbit predictions and indexed literature. An unidentified historical tracklet, a faint catalogue entry outside the query limits or a known orbit with unusually poor predictions could still alter the priority assessment. [NASA/JPL small-body field identification](https://ssd-api.jpl.nasa.gov/doc/sb_ident.html) · [JWST Horizons observer code](https://jwst-docs.stsci.edu/methods-and-roadmaps/jwst-moving-target-observations/jwst-moving-target-supporting-technical-information/moving-target-ephemerides) · [IMCCE SkyBoT](https://ssp.imcce.fr/webservices/skybot/api/conesearch/)

Searches by exact exposure prefix, program, position and date did not identify a published counterpart. The COSMOS-Web survey and reduction papers describe the underlying images. The 2026 NIRCam moving-object catalog by Girmenia and Metchev uses different PID 5594 fields. The 2026 ultra-faint TNO catalog uses PID 1568 at a distinct position and date. The detections here span 56.19 minutes within one JWST visit. This arc constrains sky-plane motion, while the orbit, object type and cross-survey identification remain open. [COSMOS-Web survey](https://arxiv.org/abs/2211.07865) · [COSMOS-Web data reduction](https://arxiv.org/abs/2506.03256) · [Separate NIRCam moving-object catalog](https://arxiv.org/html/2609.27140v1#S3.SS3) · [JWST TNO program](https://arxiv.org/html/2609.09044)

A separate local fit uses native FITS WCS and a leave-one-epoch-out static same-band template. It measures positive flux at the predicted position in all eight images. The four F444W fixed scores from this implementation range from 2.46 to 8.38 on the empirical local control scale, with a coherent offset in the last frames. An independent MPC orbit propagation places the nearest nominal known asteroid 308.7″ away.

The Minor Planet Center near-duplicate astrometry lookup returned no archived match in the **eight** target observations at its 10″ and 60 s search windows. All **four** known comparison observations returned published matches with the same settings. This distinguishes a successful same-observation priority query from absence of a nominal orbit match.

SkyDex lists a separate 2013 DECam COSMOS object, CKB1301. Its 242 public orbit clones start at heliocentric distances of at least **32.77 AU**. Under a Sun-bound model, the measured JWST angular rate limits the source to about **4.90 AU from JWST**. Using a conservative **5.67 AU from the Sun**, even a radial solar-parabolic fall from the closest published DECam orbit takes **13.1 years**. Only **10.9 years** elapsed. The published DECam orbit family therefore cannot account for this track under the tested solar model. [Earlier DECam finding and orbit family](https://skydex.org/decam-cosmos-kbo1)

The MUSE and KMOS images that intersect some of the admissible geometry show no convincing counterpart. The useful MUSE trail depth is about AB 23.2 in white light. The short JWST arc remains the only measured motion. [ESO archive](https://archive.eso.org/)

## Confidence and open questions

Two independently acquired NIRCam filter sequences and the eight native images establish sky motion. The archive searches found no match. The single-visit arc leaves range, orbit, class and designation open.

## Reproduce

Read JWST COSMOS-Web PID 1727 observation 75 visit 1 NRCALONG calibrated exposure products in the astrometry table. Register the four F277W frames and fit the discovery path. Holding its time and position fixed, evaluate four separate F444W acquisitions with leave-one-epoch-out static-reference subtraction. Compare source motion with exact JWST-centered JPL ephemerides and catalogued astrometry.

The attached tables record the derived measurements and comparisons.
