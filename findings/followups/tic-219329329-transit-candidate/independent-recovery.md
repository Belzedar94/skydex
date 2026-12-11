---
parent: tic-219329329-transit-candidate
id: independent-recovery
title: "Independent recovery in 6 of 6 sectors; a Gaia DR4 radial-velocity limit"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-11
summary: "Blind recovery at P = 3.48160 d in 6 of 6 TESS sectors, on target, odd/even equal. Gaia DR4 velocities give K < 3.0 km/s (3 sigma), under 24 Jupiter masses. Five Gaia visits in transit are shallower than predicted. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI and TESS-SPOC (6 sectors); QLP; Gaia DR4 epoch photometry and radial velocities"
  - label: "Blind recovery"
    value: "P = 3.48160 d in 6 of 6 sectors; box depth 6.35 ± 0.21 ppt (TESS-SPOC sector 68: 6.28 ± 0.15 ppt)"
  - label: "Gaia DR4 velocity"
    value: "K = -0.55 ± 0.99 km/s (60 valid epochs), < 3.0 km/s at 3 sigma"
---

## Findings
- Blind search, no period supplied: recovered at P = 3.48160 d in all 6 sectors. Box depth 6.35 ± 0.21 ppt; TESS-SPOC sector 68 gives 6.28 ± 0.15 ppt (ratio 0.99); QLP 0.96 ± 0.13 of ours. Model b = 0.86 and radius 1.16 Rjup, matching the entry. Odd/even difference 0.0 sigma.
- Secondary eclipse: any-phase (0.15-0.85) limit 0.65 ppt; phase-0.5 limit 0.45 ppt. This is looser than the entry's 0.34 ppt but consistent with it.
- Location: on target in every sector. The two Gaia neighbours (G 20.6-20.9) fit worse than the target by delta chi-square 10-122 in every sector.
- Gaia DR4 epoch radial velocities (60 valid): K = -0.55 ± 0.99 km/s, so K < 3.0 km/s (3 sigma), under 24 Jupiter masses for a companion of the bright star; 0.08 solar masses is excluded at 11 sigma (the entry quotes about 55 Jupiter masses).
- Open item: 5 Gaia G-band visits in transit give 5.1 ± 0.6 ppt against 7.2 ppt predicted (ratio 0.71 ± 0.09), shallower in G than in TESS. The entry says the epochs are low by about the TESS depth. I have not explained the difference.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every available TESS full-frame sector blind, on one shared period grid (0.3-13 d). Each sector's periodogram is normalised and the periodograms are summed, so a dip too weak to stand out in one sector can stand out when the sectors agree on one period;
- fits the difference image in each sector to locate the source of the dip;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits, and adds Gaia DR4 epoch photometry and radial velocities where they exist.

Preliminary. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion. The harness's vetting profile for G and F stars is not calibrated on known planets (the closest profile recovers only 18 of 42 known planets as candidates), so a negative result on such a star would carry little weight; the recoveries above are positive detections.
