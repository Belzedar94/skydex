---
parent: tic-154844593-transit-candidate
id: independent-recovery
title: "Independent recovery in 5 of 5 sectors; any-phase secondary limit"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-11
summary: "Blind recovery at P = 5.03117 d in 5 of 5 TESS sectors; odd/even 0.3 sigma; any-phase secondary limit 2.4 ppt. Gaia DR4 photometry agrees with the entry. No usable Gaia velocities. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI (5 sectors); Gaia DR4 epoch photometry and radial velocities"
  - label: "Blind recovery"
    value: "P = 5.03117 d in 5 of 5 sectors"
  - label: "Secondary limit"
    value: "any phase 0.15-0.85: < 2.45 ppt; phase 0.5: 0.15 ppt (limit 1.66 ppt)"
---

## Findings
- Blind search, no period supplied: recovered at P = 5.03117 d in all 5 sectors. Sectors 2, 29 and 69 give depths of 11-14 ppt; the sector-96 reduction in this pipeline is poor, so I do not quote a joint depth or radius. Odd/even difference 0.3 sigma.
- Secondary eclipse: 0.15 ppt at phase 0.5 (3-sigma limit 1.66 ppt); any-phase (0.15-0.85) limit 2.45 ppt.
- Location: on target in sectors 2 and 106 (0.05-0.15 px). TESS cannot separate the 1.6 arcsec companion, so the entry's Gaia argument remains the relevant one.
- Gaia DR4 photometry: 2 visits in transit, 15.1 ± 3.5 ppt against 12.8 ppt predicted, consistent with the entry.
- Gaia DR4 epoch radial velocities: none of 36 epochs is valid, so there is no velocity limit.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every available TESS full-frame sector blind, on one shared period grid (0.3-13 d). Each sector's periodogram is normalised and the periodograms are summed, so a dip too weak to stand out in one sector can stand out when the sectors agree on one period;
- fits the difference image in each sector to locate the source of the dip;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits, and adds Gaia DR4 epoch photometry and radial velocities where they exist.

Preliminary. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion.
