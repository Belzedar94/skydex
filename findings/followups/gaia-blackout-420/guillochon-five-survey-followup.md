---
parent: gaia-blackout-420
id: guillochon-five-survey-followup
title: Five-survey + Gaia DR4 follow-up, NEOWISE W1 dip, and coordinate audit
kind: follow-up
author: James Guillochon (@guillochon)
date: 2026-12-09
summary: Independent analysis across five archival surveys plus Gaia DR4 epoch BP/RP spectra, adding a 6.6-sigma NEOWISE W1 dip, an ATLAS second dip, a two-population dust model, and a coordinate audit.
repo: https://github.com/guillochon/gaia-blackout-420
evidence:
  - label: Surveys checked
    value: ASAS-SN, ZTF, ATLAS, NEOWISE W1 (6.6 sigma dip), Gaia DR4 epoch BP/RP spectra
  - label: Coordinate audit
    value: Real sky position RA 2.6297967 deg, Dec +56.2951055 deg (~420 pc; 10 arcsec scale bar is ~4,200 AU)
  - label: Physical model
    value: Two-population dust occultation model consistent with a ~15 AU circum-secondary disk
---

## Independent analysis
- Independently checked the main occultation event across ASAS-SN, ZTF, ATLAS, NEOWISE, and Gaia DR4 epoch BP/RP spectrophotometry.
- Identified an additional dip in ATLAS photometry and a 6.6-sigma mid-infrared dip in NEOWISE W1, supporting an optically thick dusty occultation rather than an instrumental artifact.
- Fit a two-population dust grain model consistent with a ~15 AU substellar circum-secondary disk.

## Audit notes
- Flagged a coordinate and scale-bar discrepancy on the original entry: Gaia DR3/DR4 position is RA 2.6297967 deg, Dec +56.2951055 deg at ~420 pc, where 10 arcsec spans ~4,200 AU.
- Full reproduction notebooks, photometry tables, and scripts are published in the linked repository.
