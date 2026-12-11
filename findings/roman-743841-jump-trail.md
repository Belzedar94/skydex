---
id: roman-743841-jump-trail
name: Roman's detector jump flags follow the trail of asteroid 2008 XX28
short_description: Recorded jump flags advance along the known asteroid’s trail in all eight Roman test exposures
claim: The detector jump flags recorded for the known asteroid (743841) 2008 XX28 progress along the predicted trail in every
  exposure of a Roman Program 1049 test. A strict clean-core search misses the asteroid in all eight frames, while allowing
  only the jump-flagged pixels recovers it in both F062 and F158.
claim_type: processing test of a known object
status: candidate
kind: asteroid-detector-calibration
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 149.92995083735266
  dec_deg: 2.2145656703612406
  epoch_mjd: 61337.445007506
identifiers:
- (743841) 2008 XX28
- 2008 XX28
- (743841)
summary_rows:
- label: Jump-trail ordering
  value: 8 of 8 exposures
- label: Jump marks
  value: '103'
- label: Clean-core search recovery
  value: 0/8 strict, 8/8 relaxed
reproduce:
  files:
  - path: findings/code/roman-743841-jump-trail/control-results.json
    label: Control results
  - path: findings/code/roman-743841-jump-trail/coordinator-jump-replay.json
    label: Coordinator jump replay
  - path: findings/code/roman-743841-jump-trail/jump-mechanism-results.json
    label: Jump mechanism results
  data_inputs: Read the four F062 and four F158 native WFI05 observations in Roman Program 1049 obtained on 24 October 2026.
    File names and resultants are in the attached records. Retrieve the exact asteroid 743841 from JPL Horizons at Roman observer
    500@-211, project its trail for each observation using its GWCS, and count and rank the (resultant, y, x) flag rows in
    the fixed detector strip. Repeat aperture detection with and without JUMP_DET while preserving the other DQ cuts.
credit:
  observed_by: Roman WFI commissioning Program 1049
  measured_by: AI-assisted archival analysis
  found_by: Aurel Prosz (@Paureel)
data:
  survey: Roman WFI commissioning Program 1049
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-11'
  sources:
  - STScI Roman commissioning and known exposure calibration issues
  - Brandt 2026 moving-object ramp fitting
  - NASA JPL Horizons and the known asteroid designation
  - SkyDex and exact asteroid, program, and mask searches
  result: The asteroid, generic Roman jump overflagging and motion in simulated near-infrared ramps were known. The channels
    checked did not report this direct dated asteroid ramp-order and clean-core mask comparison in Program 1049.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Jump-index rank follows the predicted asteroid trail
    x_label: Exposure in time order
    y_label: Rank correlation
    series:
    - label: F062
      style: points
      points:
      - - 1
        - 0.8027056248764219
      - - 2
        - 0.6712222552410425
      - - 3
        - 0.8429711822350009
      - - 4
        - 0.38538716898340303
    - label: F158
      style: points
      points:
      - - 5
        - 0.8036122484087994
      - - 6
        - 0.7278129111036711
      - - 7
        - 0.8687219087128829
      - - 8
        - 0.7600418879072101
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**(743841) 2008 XX28 · Roman WFI05 · Program 1049 · 24 October 2026**
Evidence Rank 2 from separate F062 and F158 exposure streams, with a known-orbit control from JPL. The asteroid was already cataloged. [Roman commissioning data](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets) · [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/)

## The flagged detector pixels follow the moving asteroid

JPL Horizons predicts positions for the numbered asteroid from the actual Roman spacecraft observer. The measured sky motion is **39.150″/hour**, close to the predicted **39.153″/hour**. Relaxed-mask native centroids in four F062 and four F158 exposures lie **0.015–0.110″** from the spacecraft-specific positions. A fitted speed of 38.22″/hour in F062 and 40.27″/hour in F158 captures the direction in each band. Their difference exceeds the individual short-fit formal errors.

The recorded detector jump indices encode `(resultant, y, x)`, joining the location of each flag to the order in which the detector was read. Along the fixed, independently predicted trail, later indices occur farther in the direction of motion in every exposure. The eight rank correlations are **+0.385 to +0.869**, with **103** flagged records across the selected strips. The absolute timing of each recorded index and the other causes of jump flags were not inferred. Some pixels appear in multiple resultants. [Roman jump-index data model](https://roman-pipeline.readthedocs.io/en/stable/roman/ramp_fitting/arguments.html)

## The mask can reject a detectable source

The asteroid cores have **three to five flagged pixels in every 3×3 cutout**. The clean-core aperture search misses eight of eight. Allowing `JUMP_DET` while preserving the other bad-pixel cuts gives eight of eight at S/N **5.53–14.13**. In the comparison sample, three of 1,288 similarly significant stationary source-exposures have at least three core jump flags. None of the 24 displaced control tracks gives a matching detection.

A separate fixed-centre trailed-template estimator also recovers the source from its unflagged wings in all eight frames. In that fit, restoring the flagged pixels improves the estimated S/N in six frames. This limits the missed-detection result to the clean-core search, and retaining jump-flagged pixels also produced false links in the blind trials. Legacy images resolve one such link into two stationary sources.

## Prior work

STScI had documented excess jump flags in commissioning data. Previous work modeled signal from moving objects in nondestructive ramps. Exact-object and program searches on 11 December 2026 found no earlier account of this directly sequenced example. The result gives a measured selection effect for moving-source searches using these commissioning data. [STScI calibration caveats](https://roman-docs.stsci.edu/roman-news-hub/known-issues/known-issues-for-wfi-exposure-level-data-products) · [Brandt 2026 ramp-modeling paper](https://arxiv.org/abs/2609.25632)

Use the four F062 and four F158 public WFI05 exposures of Program 1049 listed in the handoff. Get the calibrated data, DQ and jump-index arrays and a Horizons ephemeris from observer `500@-211`. Project the known motion through each GWCS before counting and ranking flags in the detector strip. Run `python3 replay_jump_coordinator.py` in the investigation folder with the documented Roman data model and astronomy dependencies.

## Confidence and open questions

The recorded order follows the independent predicted motion in two bands. The strict-mask misses apply to the clean-core aperture search. A separate trailed model can still recover the asteroid from unflagged wings. The asteroid’s discovery and orbit were previously reported.

## Reproduce

Read the four F062 and four F158 native WFI05 observations in Roman Program 1049 obtained on 24 October 2026. File names and resultants are in the attached records. Retrieve the exact asteroid 743841 from JPL Horizons at Roman observer 500@-211, project its trail for each observation using its GWCS, and count and rank the (resultant, y, x) flag rows in the fixed detector strip. Repeat aperture detection with and without JUMP_DET while preserving the other DQ cuts.

The attached tables record the derived measurements and comparisons.
