---
id: soho-c2-kreutz-candidate-20261104
name: SOHO C2 Kreutz comet candidate (2026-11-04)
short_description: "Faint sungrazing comet candidate in SOHO's C2 coronagraph, also seen in CCOR-2"
claim: "Candidate faint Kreutz-group sungrazing comet in SOHO/LASCO C2 images of 2026-11-04 (03:24–05:48 UT, mag ~8.6), recovered as a point source in independent CCOR-2 co-moving stacks; no Sungrazer report within 3 h in perihelion time as of 2026-12-10."
claim_type: new discovery
status: reported
kind: comet
moving: true
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-06"
viewer: figure
images:
  cutouts:
  - src: findings/assets/soho-c2-kreutz-candidate-20261104/c2_comoving_stack.webp
    label: "LASCO C2 · co-moving stack of 12 frames along the track · peak 11.7σ"
  - src: findings/assets/soho-c2-kreutz-candidate-20261104/ccor2_comoving_stack.webp
    label: "CCOR-2 · co-moving stack along the fitted Kreutz path · 2026-11-04 00:00–02:59 UT · 6.6σ"
  cutout_label: "Co-moving stacks centred on the predicted position (difference images)"
  fov_arcsec: null
  scale_label: "LASCO C2 / CCOR-2 pixels; see c2_positions.txt"
  figure: findings/assets/soho-c2-kreutz-candidate-20261104/c2_strip.webp
  figure_caption: "LASCO C2 difference images, 2026-11-04 03:12–05:24 UT, with the predicted track (red ticks); frames marked * were used in the linked track. Last panel: co-moving stack."
coords:
  ra_deg: 217.685
  dec_deg: -16.556
  epoch_mjd: 61348.15041
identifiers:
- "SOHO LASCO C2 track 983 (2026-11-04)"
summary_rows:
- label: first image
  value: "2026-11-04 03:24 UT (secure from 03:36)"
  dim: "LASCO C2, 11 frames to ~05:48 UT"
- label: brightness
  value: "mag ~8.6 ± 0.6"
  dim: "C2 orange, Hipparcos zero point"
- label: group
  value: "Kreutz"
  dim: "path within 0.02° of Kreutz orbits, speed within 1%"
- label: independent check
  value: "CCOR-2 co-moving stacks: 5.9σ and 6.6σ"
  dim: "2026-11-03 21:00–23:59 and 11-04 00:00–02:59 UT"
- label: reported
  value: "Sungrazer Project, 2026-12-10"
  dim: "archive claim"
viewer_data: {}
reproduce:
  command: null
  files:
  - path: findings/code/soho-c2-kreutz-candidate-20261104/c2_positions.txt
    label: "Frame-by-frame positions: UT, LASCO file, JPEG x/y (origin top-left), S/N, used-in-track flag, RA/Dec J2000"
  repo: null
  data_inputs: "SOHO/LASCO level-0.5 C2 FITS (NASA SDAC, umbra.nascom.nasa.gov), 2026-11-03/04; CCOR-2 images (NOAA SWPC)."
credit:
  observed_by: "SOHO/LASCO (ESA/NASA, NRL); CCOR-2 (NOAA)"
  measured_by: "Paul Barbaste (H Company), automated detection pipeline"
  found_by: "Paul Barbaste (H Company)"
data:
  survey: "SOHO/LASCO C2; GOES-19 CCOR-2"
  release: "LASCO level 0.5 (near-real-time); CCOR-2 public images"
  usage_rules: "Public data. Sungrazer Project rules apply to discovery credit (first report with two or more accurate positions)."
known_check:
  date: "2026-12-10"
  sources:
  - "Sungrazer Project reports page: 630 reports parsed (2026-05-20 to 2026-11-04) and all 166 reports filed from 2026-11-04 to 2026-12-09 11:37 UT re-read on 2026-12-10 (C2, C3, CCOR-1, CCOR-2)"
  - "Kreutz perihelion-time matching of every report (C2, C3, CCOR-1, CCOR-2) within ±3 h"
  - "Direct position match of the reports filed since 2026-11-04 (±40 px, ±30 min)"
  result: "No report within 3 h in perihelion time (nearest: 8.7 h, a retracted CCOR-2 report; 9.7 h, a different comet); no position match among the 166 later reports, 35 of them in C2."
reported_to: "Sungrazer Project (sungrazer.nrl.navy.mil), 2026-12-10, archive claim; report ID to be added once it appears on the public reports page"
---

## Evidence
This is a candidate. The Sungrazer Project administrator decides whether it is a comet.

**Detection.** An automated pipeline searched every LASCO C2 and C3 image from 2026-10-26 to 2026-11-06 (about 1,180 C2 and 1,170 C3 frames): median-subtracted difference images, peaks above 3.5σ, linking of at least 5 aligned detections at non-stellar velocities, then rejection of stars (Hipparcos projected into each frame), planets (JPL Horizons from SOHO), CME structures and already-reported comets. The track appears as a point source on 9 to 11 consecutive frames, S/N 3.9–6.1 per frame from 03:36 to 04:48 UT, moving about 13 px per 12-min frame toward the Sun.

**Blind recovery of known comets.** Run on the same windows, the pipeline recovered without help every reported C2 comet whose per-frame S/N exceeds about 3.5 (7 comets, positions matching the reports to 0.1 px for one of them), and two bright reported Kreutz comets in C3. It missed one faint reported Kreutz (S/N 1.5–4), which sets the detection limit.

**Out-of-sample check.** A Kreutz path fitted to the C2 track alone predicts where the comet was earlier in CCOR-2. Co-moving stacks along that path show a point source 1–2 px from the prediction in two independent windows (2026-11-03 21:00–23:59 UT, 5.9σ; 2026-11-04 00:00–02:59 UT, 6.6σ). The time-reversed null stack shows no source.

## Measured
- Positions: JPEG 1024 x/y (origin top-left) and RA/Dec J2000 as seen from SOHO, frame by frame (`c2_positions.txt`). RA 14h30m44s, Dec −16°33′ at 03:36 UT.
- Motion: about 65 px/h (≈0.21°/h).
- Brightness: mag ≈ 8.6 ± 0.6 (C2 orange, zero point from Hipparcos stars).

## Inferred
- Group: Kreutz, from position, direction (0.1°) and speed (1%) against known Kreutz orbits.
- Perihelion time: 2026-11-04 ≈ 13:00 UT (±1 h), from the Kreutz path fitted to one track.

## Confidence
Judgment call: medium to good. A point source on consecutive frames with a Kreutz direction and speed, confirmed in a second instrument; but faint (S/N 4–6), as expected for small Kreutz fragments.

## Left out
- A second, weaker candidate on 2026-11-04 from 07:12 UT (possibly a fragment of this one) is not included: it was not seen in CCOR-2 and needs a visual check first.
- C3 and STEREO-A were not searched in depth for this object.

## Open questions
- Confirmation by the Sungrazer Project administrator from the C2 frames.
- Whether the 07:12 UT candidate is a companion fragment.

## Reproduce
Inputs: public LASCO level-0.5 C2 FITS for 2026-11-03/04 (NASA SDAC) and CCOR-2 images (NOAA SWPC). `c2_positions.txt` lists every frame used, with its LASCO file name, so each position can be checked directly on the public images.

## Corrections
