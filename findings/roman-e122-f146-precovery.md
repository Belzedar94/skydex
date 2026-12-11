---
id: roman-e122-f146-precovery
name: Earlier Roman images extend the observed arc of ROMAN-1083E-122 by 3.87 hours
short_description: Six earlier F146 images extend the observed arc of a reported Roman moving-object candidate by 40%
claim: Six separately acquired F146 images show the same motion as the already reported Roman F106 and F158 track ROMAN-1083E-122.
  The first F146 detection extends the previously reported 9.635-hour arc to 13.510 hours. This is a precovery of a known
  tracklet, with official identification and dynamical class open.
claim_type: precovery
status: candidate
kind: moving-object-tracklet
moving: true
discoverer: Aurel Prosz (@Paureel)
discovered_date: '2026-12-11'
viewer: data-plot
coords:
  ra_deg: 303.3818401386381
  dec_deg: -19.846435583112417
  epoch_mjd: 61313.682605636575
identifiers:
- ROMAN-1083E-122
summary_rows:
- label: Earlier F146 positions
  value: '6'
- label: Arc extension
  value: 3.874 h
- label: Expanded observing span
  value: 13.510 h
reproduce:
  files:
  - path: findings/code/roman-e122-f146-precovery/blind-3-later-native.json
    label: Blind 3 later native
  - path: findings/code/roman-e122-f146-precovery/e122-coordinator-differential.json
    label: E122 coordinator differential
  - path: findings/code/roman-e122-f146-precovery/e122-f146-new-epochs.csv
    label: E122 f146 new epochs
  - path: findings/code/roman-e122-f146-precovery/e122-precovery-linkage.json
    label: E122 precovery linkage
  data_inputs: Read the public Roman 1083 WFI05 F146 cal.asdf exposures 0001, 0005, 0010, 0015, 0020 and 0024 under visit
    r0108301001001001001, plus the later F106 exposures listed in the native receipt. Register stationary stars and subtract
    a median scene while masking the moving source. Fit motion using discovery images, keep 0010 and 0020 as tests, then compare
    the earliest published F106 centroid and the exact endpoints of the pinned E-122 catalogue track.
credit:
  observed_by: Roman WFI commissioning Program 1083 Dataset K
  measured_by: AI-assisted archival analysis
  found_by: Aurel Prosz (@Paureel)
data:
  survey: Roman WFI commissioning Program 1083 Dataset K
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-11'
  sources:
  - Pinned three-filter Roman Program 1083 community catalogue and per-epoch tables
  - Exact F146 detector and exposure queries
  - SkyDex and exact track-name searches
  - JPL Roman-observer field ephemeris and independent archive coverage
  result: E-122 and its associated 29 F106 and ten F158 positions were previously reported. All six verified F146 measurements
    precede those positions and were absent from the pinned catalogue and searched reports. The catalogue's physical classification
    remains provisional.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Earlier F146 motion of the reported Roman track
    x_label: Hours from first F146 image
    y_label: East offsets (arcsec)
    series:
    - label: Discovery F146
      style: points
      points:
      - - 0.0
        - 0.0
      - - 0.344180277781561
        - -0.2589601290058439
      - - 1.2046315277111717
        - -0.958144658409006
      - - 1.9790375000447966
        - -1.6052205560563328
    - label: Held-out F146
      style: points
      points:
      - - 0.774405972159002
        - -0.6232572268051063
      - - 1.6348572222632356
        - -1.3280572200815468
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**ROMAN-1083E-122 · Program 1083 Dataset K · Roman WFI05 · 30 September 2026 UTC**
Evidence Rank 2 from separate F146 and F106 acquisitions. The public community catalogue already identified the later F106 and F158 track. [STScI Dataset K](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/high-cadence-time-series-datasets) · [Pinned catalogue and detections](https://huggingface.co/datasets/rpinho1/roman-1083-ecl-moving-objects/tree/07a344509baf1a7c5350e25d3eb0db1e62a77b53)

## The F146 track predicts the later published object

A blind native-pixel search links a source in four F146 discovery exposures. Its fitted motion predicts detections in two withheld F146 images. The first position is **303.38184014°, −19.84643558°** at **MJD 61313.68260563658 UTC**. The east and north velocities in the adopted local tangent frame are **−0.813 and −0.171″/hour**. The six residuals from that fit are 0.008–0.013″, describing internal consistency.

The F146-only path predicts the first later F106 centroid to within **0.035″**. That is the same detector centroid as the earliest E-122 row in the public catalogue. Separately measured native F106 flux at three predicted positions gives signed matched-PSF S/N **7.85, 7.61 and 5.63**. Two of those F106 footprints contain pixels marked as affected by guide-window readout, which limits individual calibration. The published F158 measurements end at MJD 61314.24550358797 UTC. Combining that endpoint with the first F146 detection extends the arc from **9.635 to 13.510 hours**, a **40.2%** increase. [Roman data quality flags](https://roman-docs.stsci.edu/data-handbook/wfi-data-levels-and-products/data-quality-information)

## The early detections survive a separate image reduction

An independent replay removes the static scene from the six F146 images and fits the remaining point source at a linear extrapolation from later catalogue positions. All six have fixed-position S/N **7.39–8.84**. Their fitted positions lie within **0.085″** of that extrapolation. Nearby displaced controls have S/N at most 2.09. A free quadratic fitted to the scarce later points that survive strict blend and S/N cuts extrapolates poorly. Without static-scene subtraction, the independent linear search also has lower recovery. These checks identify the limits of simple reverse extrapolation and aperture-only measurement.

## Interpretation and priority

The pinned catalogue contains 29 F106 and ten F158 measurements for E-122 and zero F146 measurements. All six F146 positions are earlier than the pinned arc. Exact-track and per-exposure checks through 11 December 2026 yielded no earlier report of these positions. The original catalogue gives a circular-kinematic ambiguity between a nearer and more distant orbit. The longer arc does not establish a unique distance or dynamical class. A search of public ground coverage recovered no independent detection at the available depth. [Pinned companion tables](https://huggingface.co/datasets/rpinho1/roman-1083-ecl-moving-objects/tree/07a344509baf1a7c5350e25d3eb0db1e62a77b53)

Use the six earlier `r0108301001001001001` WFI05 F146 products at exposure numbers 1, 5, 10, 15, 20 and 24, with the three later F106 native checks in the attached receipt. Register stationary sources before linking and compare predictions with the exact catalogue times and detector positions.

## Confidence and open questions

The earlier detections and later catalogue arc are measurements from separate Roman observing bands. The overall arc still lacks an additional facility or widely separated observing date for a firm orbit or dynamical class. The previously reported candidate identity and attribution are preserved in the linked community dataset.

## Reproduce

Read the public Roman 1083 WFI05 F146 cal.asdf exposures 0001, 0005, 0010, 0015, 0020 and 0024 under visit r0108301001001001001, plus the later F106 exposures listed in the native receipt. Register stationary stars and subtract a median scene while masking the moving source. Fit motion using discovery images, keep 0010 and 0020 as tests, then compare the earliest published F106 centroid and the exact endpoints of the pinned E-122 catalogue track.

The attached tables record the derived measurements and comparisons.
