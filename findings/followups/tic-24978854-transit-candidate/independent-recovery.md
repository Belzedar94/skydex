---
parent: tic-24978854-transit-candidate
id: independent-recovery
title: "Independent recovery in 3 of 3 sectors; any-phase secondary limit"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-11
summary: "Blind recovery at P = 4.31695 d in 3 of 3 TESS sectors; fixed-ephemeris depths of 19.4 and 18.4 ppt match the entry's 20.7 ppt; any-phase secondary limit 2.5 ppt. Spotted star, so location tests are weak. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI (sectors 30, 97, 108); Gaia DR4 epoch photometry and radial velocities"
  - label: "Blind recovery"
    value: "P = 4.31695 d in 3 of 3 sectors; depths at the fixed ephemeris 19.4 ppt (sector 30) and 18.4 ppt (sector 108)"
  - label: "Secondary limit"
    value: "any phase 0.15-0.85: < 2.52 ppt; phase 0.5: < 1.41 ppt"
---

## Findings
- Blind search, no period supplied: recovered at P = 4.31695 d in all 3 sectors. At the fixed ephemeris the depths are 19.4 ppt (sector 30) and 18.4 ppt (sector 108), matching the entry's 20.7 ppt. Sector 97 is diluted in this pipeline's aperture, so I do not quote a joint depth or radius. Odd/even difference 1.2 sigma.
- Secondary eclipse: phase-0.5 limit 1.41 ppt; any-phase (0.15-0.85) limit 2.52 ppt.
- Location: difference images are weak on this spotted star. The only Gaia neighbour (G 20.8, 1.35 px) fits worse than the target by delta chi-square 60 in sectors 30 and 108.
- Gaia DR4: only one visit falls in transit on a rotating star, so I do not quote a depth from it. No usable epoch velocities.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every available TESS full-frame sector blind, on one shared period grid (0.3-13 d). Each sector's periodogram is normalised and the periodograms are summed, so a dip too weak to stand out in one sector can stand out when the sectors agree on one period;
- fits the difference image in each sector to locate the source of the dip;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits, and adds Gaia DR4 epoch photometry and radial velocities where they exist.

Preliminary. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion.
