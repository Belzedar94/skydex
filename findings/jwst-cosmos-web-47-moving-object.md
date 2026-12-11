---
id: jwst-cosmos-web-47-moving-object
name: Apparently uncatalogued moving object in the first COSMOS-Web epoch
short_description: A moving source with four calibrated JWST positions and earlier read-group corroboration
claim: Four calibrated JWST F444W positions trace an apparently uncatalogued moving source. Earlier F277W raw read groups
  corroborate the predicted direction.
claim_type: discovery
status: candidate
kind: moving-object-tracklet
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 149.97365126687865
  dec_deg: 2.393012594665136
  epoch_mjd: 59950.06397793982
identifiers:
- JWST 1727 observation 47 visit 1 NRCBLONG moving track
- ICRS 149.973651267 +2.393012595 at MJD UTC 59950.06397793982
summary_rows:
- label: Native F444W positions
  value: '4'
- label: Arc
  value: 21.12 minutes
- label: Motion
  value: 1.90 arcsec
reproduce:
  files:
  - path: findings/code/jwst-cosmos-web-47-moving-object/astrometry.csv
    label: Astrometry
  - path: findings/code/jwst-cosmos-web-47-moving-object/candidate-159-independent-aperture-replay.json
    label: Candidate 159 independent aperture replay
  - path: findings/code/jwst-cosmos-web-47-moving-object/candidate-159-raw-group-f277w-motion.json
    label: Candidate 159 raw group f277w motion
  - path: findings/code/jwst-cosmos-web-47-moving-object/candidate-159-raw-group-motion.json
    label: Candidate 159 raw group motion
  - path: findings/code/jwst-cosmos-web-47-moving-object/motion-fit.json
    label: Motion fit
  - path: findings/code/jwst-cosmos-web-47-moving-object/priority-checks.json
    label: Priority checks
  data_inputs: Use public COSMOS-Web program 1727 observation 47 visit 1 NRCBLONG calibrated and raw products. Fit sky motion
    in the four F444W calibrated images. Compare the inferred direction with time-ordered raw F444W and earlier F277W group
    increments. Use the same fixed position and velocity in the early filter and compare reversed, permuted and displaced
    trials.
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
  - Exact date and exposure search in the COSMOS-Web literature and the current SkyDex catalogue
  - MPC published near-duplicate astrometry lookup
  - Observer-specific JPL Horizons and MPC orbital propagation
  - Bound linkage tests of broad-uncertainty short arcs and published DECam COSMOS orbital samples
  result: No matching public observation or well-fitting known orbit was found in the covered catalogues and finite linkage
    tests.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Measured JWST motion
    x_label: Minutes from first position
    y_label: East offset (arcsec)
    series:
    - label: F444W
      style: points
      points:
      - - 0.0
        - 0.0
      - - 5.90505
        - -0.5352007970355693
      - - 15.38985
        - -1.3301741442639512
      - - 21.1157
        - -1.8560472166596933
images:
  fov_arcsec: 6.0
  scale_label: 6″ · north up, east left
  cutouts:
  - src: findings/assets/jwst-cosmos-web-47-moving-object/epoch-01.webp
    label: JWST F444W · 01:21:31 UTC
    crosshair:
    - 0.344941
    - 0.532935
  - src: findings/assets/jwst-cosmos-web-47-moving-object/epoch-02.webp
    label: JWST F444W · 01:27:25 UTC
    crosshair:
    - 0.434141
    - 0.514217
  - src: findings/assets/jwst-cosmos-web-47-moving-object/epoch-03.webp
    label: JWST F444W · 01:36:54 UTC
    crosshair:
    - 0.566636
    - 0.484301
  - src: findings/assets/jwst-cosmos-web-47-moving-object/epoch-04.webp
    label: JWST F444W · 01:42:38 UTC
    crosshair:
    - 0.654282
    - 0.468548
---

## Evidence

The blink shows the four measured F444W positions in chronological order across a fixed 6″ sky field. Each frame removes the median of the other three calibrated exposures to suppress the stationary sky. Crosshairs mark the measured centroids.

A native-pixel search recovered an infrared source moving 1.896 arcseconds over 21.116 minutes on 6 January 2023. At 01:32:07.694 UTC its JWST apparent ICRS position was RA 149.973651267°, Dec +2.393012595°. The measured east and north velocities were −5.233 and +1.104 arcseconds per hour. The resulting total motion was 5.348 arcseconds per hour toward position angle 281.92°. The four late F444W positions have a two-dimensional residual RMS of 0.013 arcseconds for a constant-velocity fit and 0.730 arcseconds for a fixed position. Formal component errors are 0.065 and 0.021 arcseconds per hour, before any WCS, timing or trail-centroid systematics.

The F444W detection is visible in four dither positions. The native fixed-prediction image scores are 28.20, 21.54, 23.77 and 21.39. The median fitted flux is about 250 nJy (AB 25.40) and depends on the ramp-fit and trail model. A nominal integration-averaged trail was a worse fit than a point profile in the calibrated product. Jump flags affect roughly 42–51% of the expected trail-template support across the four F444W integrations. A separate analysis of nondestructive raw read differences found motion along the fitted direction within each integration. A model fixed from the inter-exposure positions yields combined formal S/N 46.38 in acquisition order, −24.68 when reversed, and at most 32.22 under the other group permutations. This uses the F444W acquisition a second way.

The preset search required S/N above 3 at three individual held F277W positions. The candidate failed that rule. A supplementary matched-flux sum gives formal S/N 4.21 using the original F444W trajectory and 5.38 after refining the trajectory solely with native F444W centroids. A later test fixed that refined trajectory before inspecting the earlier F277W raw stripes. At the predicted sky positions and velocity, all four early exposures have positive group-difference motion contrasts (2.61, 2.38, 3.13 and 4.65). The combined formal S/N is 6.49 in acquisition order, −3.92 in reverse, and at most 5.31 under other group permutations. The strongest nearby spatial or velocity adjustment barely improves the primary score. Approximately 0.18% of the correlated spatial controls reach it. This fraction and the formal S/N are descriptive and omit search-level selection effects. The calibrated flux sum and raw-group result share the early F277W photons. The early F277W and late F444W sequences were separate acquisitions with the same detector, and their first-to-last midpoint span is 55.83 minutes. The weaker F277W signal supports the predicted motion but supplies no independently precise four-position orbit fit.

Exact WCS header checks of 62 neighboring JWST products found no predicted footprint overlap under the two tested trajectories. Four same-night calibrated 130-second DECam i exposures partially cover the admissible CTIO corridor. Their pixel contrasts show no repeatable optical source in the time-ordered corridor. The nominal median 5σ sensitivity in the tested coverage is approximately i = 21.84 AB, before accounting for correlated scene residuals. The optical test supplies no additional detection. Distance, orbit, physical type and formal discovery status remain undetermined.

An independent tapered-aperture analysis of the four F277W raw read sequences gives positive contrasts in every acquisition, a combined local score of 6.33 in the correct order, −2.44 reversed, and 4.31 for the strongest other permutation. Correlated spatial structure is important. In this simpler analysis 36 of 432 same-shift controls reached the score, compared with about 0.18% under the original covariance-weighted test. The tests share the same F277W photons and corroborate the direction rather than providing a second precise astrometric track.

## Identity and prior work

The MPC published astrometry service returned no match for the four F444W positions within 10″ and 60 s. Four archival comparison positions were recovered. Orbit propagation started with 1,598,841 published elliptic asteroid records. Exact observer-specific calculations for 16 alternatives place the nearest nominal known asteroid, (244805) 2003 SQ273, 319.0″ away with 13.67″/hour rate disagreement. The exact visit and coordinate search found no earlier identified track. Published JWST moving-object surveys using different programs cover separate fields. [MPC near-duplicate service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/cnd/) · [COSMOS-Web program](https://www.stsci.edu/jwst-program-info/program/?program=1727) · [COSMOS-Web survey](https://arxiv.org/abs/2211.07865) · [Separate moving-object survey](https://arxiv.org/html/2609.27140v1#S3.SS3)

The formal prediction uncertainties for several short-arc objects are wide. In finite, observer-specific solar two-body linkage searches, `2025 UN34` misses its WFST positions by 3064″ RMS at the best tested fit. The three broad-uncertainty earlier tracks also give poor linked fits, at 2014 WD624 (116″ RMS), 2014 WV625 (79″ RMS), 2016 EC391 (2409″ RMS). These tests omit planet-close-encounter histories. For the earlier DECam candidate CKB1301, the nearest of its 242 published orbital clones misses the Webb position by 6.70°. The evidence distinguishes the measured Webb motion from the tested published families. [DECam COSMOS orbit families](https://skydex.org/decam-cosmos-kbo1) · [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/)

## Confidence and open questions

The observations establish sky motion within one visit. Distance, orbit, physical class and formal designation remain open.

## Reproduce

Use public COSMOS-Web program 1727 observation 47 visit 1 NRCBLONG calibrated and raw products. Fit sky motion in the four F444W calibrated images. Compare the inferred direction with time-ordered raw F444W and earlier F277W group increments. Use the same fixed position and velocity in the early filter and compare reversed, permuted and displaced trials.

The attached tables record the derived measurements and comparisons.
