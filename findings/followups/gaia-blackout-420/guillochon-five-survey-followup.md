---
parent: gaia-blackout-420
id: guillochon-five-survey-followup
title: Five-survey + Gaia DR4 follow-up, NEOWISE W1 dip, and coordinate audit
kind: follow-up
author: James Guillochon (@guillochon)
date: 2026-12-09
summary: Independent analysis across archival surveys plus Gaia DR4 epoch BP/RP spectra, confirming the dip in ATLAS and NEOWISE W1 (6.8-sigma visit mean), identifying recovery substructure and 2020 short dips, modeling dust opacity, and auditing the coordinates.
repo: https://github.com/guillochon/gaia-blackout-420
evidence:
  - label: Surveys checked
    value: Gaia DR4 (G + epoch BP/RP), ZTF, ATLAS, NEOWISE W1/W2, Pan-STARRS1, SPHEREx; TESS & ASAS-SN (below limit / blended)
  - label: Coordinate audit
    value: Real sky position RA 2.6297967 deg, Dec +56.2951055 deg (~420 pc; 10 arcsec scale bar is ~4,200 AU; main entry updated)
  - label: Physical model
    value: Non-ISM dusty occultation (large grains or optically thick clumps + small dust) consistent with a ~15 AU circum-secondary disk
---

## Independent analysis
- Independently confirmed the main occultation event across Gaia DR4 (photometry and 10 complete epoch BP/RP spectra), ZTF, ATLAS, and NEOWISE W1 (~6.8-sigma visit-mean dip, with a ~2.3-sigma W2 dip), with Pan-STARRS1 and SPHEREx constraining the quiescent baseline and photosphere (ASAS-SN is below the survey limit; TESS is severely blended).
- Identified post-minimum substructure in late November and December 13, 2019 (ZTF + ATLAS) as well as a 10-night episode of brief reddened dips between May and November 2020.
- Modeled the optical-to-3.4 um wavelength dependence, ruling out pure optically thin interstellar dust and showing consistency with either large (>3 um) + small grains or partial covering by optically thick clumps plus small dust in a circum-secondary disk.

## Audit notes
- Flagged a coordinate and scale-bar discrepancy on the original entry (now corrected in `findings/gaia-blackout-420.md`): Gaia DR3/DR4 position is RA 2.6297967 deg, Dec +56.2951055 deg at ~420 pc, where 10 arcsec spans ~4,200 AU.
- Full reproduction scripts, photometry tables, and manuscript are in the linked repository.
