---
parent: tic-201816114-transit-candidate
id: independent-recovery
title: "Independent recovery in 6 of 7 sectors; V-shape test"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-11
summary: "Blind recovery at P = 10.84843 d in 6 of 7 TESS sectors. The transit fails an independent V-shape test (ingress fraction 0.42 against 0.35 for a planet), supporting the entry's eclipsing-companion framing. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI (7 sectors); Gaia DR4 epoch data"
  - label: "Blind recovery"
    value: "P = 10.84843 d in 6 of 7 sectors; box depth 16.8 ppt"
  - label: "V-shape test"
    value: "ingress fraction 0.42 against a planet limit of 0.35; impact parameter unconstrained"
---

## Findings
- Blind search, no period supplied: recovered at P = 10.84843 d in 6 of 7 sectors. Box depth 16.8 ppt.
- Shape: the transit fails a V-shape test (ingress fraction 0.42 against a limit of 0.35 for a planet), and the impact parameter is unconstrained. This supports the entry's framing as an eclipsing companion candidate.
- Secondary eclipse: any-phase (0.15-0.85) limit 3.3 ppt; nothing significant.
- Location: a companion within 0.2 px carries 13% of the light, so TESS cannot tell which star dips. No Gaia visit falls in transit and no epoch velocities are valid.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every available TESS full-frame sector blind, on one shared period grid (0.3-13 d). Each sector's periodogram is normalised and the periodograms are summed, so a dip too weak to stand out in one sector can stand out when the sectors agree on one period;
- fits the difference image in each sector to locate the source of the dip;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits, and adds Gaia DR4 epoch photometry and radial velocities where they exist.

Preliminary. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion.
