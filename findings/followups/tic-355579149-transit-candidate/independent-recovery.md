---
parent: tic-355579149-transit-candidate
id: independent-recovery
title: "Independent recovery in 8 of 8 sectors; a Gaia DR4 radial-velocity limit"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-11
summary: "Blind recovery at P = 2.411020 d in 8 of 8 TESS sectors, on target, no significant secondary. Gaia DR4 velocities give K < 5.4 km/s (3 sigma), under 34 Jupiter masses for a companion of the bright star. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI sectors 1, 27, 67, 94, 95, 102, 104, 105; Gaia DR4 epoch photometry and radial velocities"
  - label: "Blind recovery"
    value: "P = 2.411020 d in 8 of 8 sectors; box depth 6.79 ± 0.16 ppt (QLP box at the same ephemeris: 7.83 ± 0.63 ppt)"
  - label: "Gaia DR4 velocity"
    value: "K = -2.1 ± 1.8 km/s (22 valid of 36 epochs), < 5.4 km/s at 3 sigma"
---

## Findings
- Blind search, no period supplied: recovered at P = 2.411020 d in all 8 sectors. Box depth 6.79 ± 0.16 ppt; the QLP box at the same ephemeris is 7.83 ± 0.63 ppt. Model b = 0.87 and radius 1.15 Rjup, matching the entry. Odd/even difference 0.35 sigma.
- Secondary eclipse: 0.12 ppt at phase 0.5 (3-sigma limit 0.45 ppt); any-phase (0.15-0.85) limit 0.64 ppt. The deepest box is 0.31 ppt at phase 0.38 (2.8 sigma, about a 6% chance among 25 boxes), the same phase as the entry's 0.39, and not significant.
- Location: difference images peak on the target in 8 of 8 sectors (offsets 0.06-0.24 px). No Gaia star within 4 px.
- Gaia DR4 photometry: 2 G-band visits in transit, 6.3 ± 1.9 ppt against 7.4 ppt predicted.
- Gaia DR4 epoch radial velocities (22 valid of 36), phased on the transit ephemeris: K = -2.1 ± 1.8 km/s, so K < 5.4 km/s (3 sigma). For a companion orbiting the bright star this is under 34 Jupiter masses, and 0.08 solar masses is excluded at 8.5 sigma (the entry quotes about 79 Jupiter masses). This does not address the entry's scenario of an unresolved companion star, so the 'eclipsing companion candidate' framing stands.
- The depth in the earlier follow-up (4.92 ppt) is shallower than both measurements above at the same ephemeris.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every available TESS full-frame sector blind, on one shared period grid (0.3-13 d). Each sector's periodogram is normalised and the periodograms are summed, so a dip too weak to stand out in one sector can stand out when the sectors agree on one period;
- fits the difference image in each sector to locate the source of the dip;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits, and adds Gaia DR4 epoch photometry and radial velocities where they exist.

Preliminary. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion. The harness's vetting profile for G and F stars is not calibrated on known planets (the closest profile recovers only 18 of 42 known planets as candidates), so a negative result on such a star would carry little weight; the recoveries above are positive detections.
