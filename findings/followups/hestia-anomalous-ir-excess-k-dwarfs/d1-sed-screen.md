---
parent: hestia-anomalous-ir-excess-k-dwarfs
id: d1-sed-screen
title: "D1 SED screen (Hephaistos-style, 100-300 pc): 8 unexplained warm-excess stars, natural explanations favoured"
kind: follow-up
author: Paul Barbaste (@Paulhb7)
date: 2026-12-10
summary: "The third Project Hestia screen (star + warm blackbody SED fits, Legacy DR10 deblending, radio and image vetoes) leaves 8 unexplained excesses among 176,053 main-sequence stars at 100-300 pc: 2 already on Skydex, 1 is Hestia-2, 5 are unpublished. None needs an artificial origin."
reproduce:
  command: null
  files:
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/d1-sed-screen/d1_survivors_21.csv
      label: "The 21 stars left after the individual vetoes, with verdicts and the 2026-12-10 prior-art result"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/d1-sed-screen/README.md
      label: "Column definitions"
  data_inputs: "Gaia DR3 x AllWISE x 2MASS (NOIRLab Astro Data Lab), Legacy Surveys DR10 Tractor forced photometry, RACS / VLASS / NVSS radio, SIMBAD (CfA mirror), Gaia DR4 for individual checks"
plot:
  mode: scatter
  title: "D1 survivors: excess temperature vs fractional luminosity"
  x_label: "Fractional IR luminosity gamma (log scale)"
  y_label: "Blackbody temperature of the excess (K)"
  x_log: true
  series:
    - label: "Unexplained (8)"
      color: "#d4a24c"
      style: points
      points: [[0.17, 136], [0.091, 436], [0.033, 620], [0.02, 243], [0.017, 303], [0.014, 186], [0.014, 290], [0.012, 184]]
    - label: "Explained by the literature (7)"
      color: "#1d4ed8"
      style: points
      points: [[2.16, 212], [0.086, 261], [0.083, 641], [0.039, 253], [0.028, 230], [0.022, 177], [0.017, 442]]
    - label: "Rejected or doubtful after inspection (6)"
      color: "#6b7280"
      style: points
      points: [[0.062, 122], [0.031, 145], [0.111, 156], [0.462, 165], [0.077, 170], [0.032, 217]]
evidence:
  - label: Funnel
    value: "1,232,260 Gaia-AllWISE pairs < 300 pc (W3, W4 S/N > 3.5) -> 176,053 main-sequence stars 100-300 pc -> 26,593 with a 100-700 K W3+W4 excess (z >= 3) -> 6,560 after quality cuts -> 3,208 with gamma >= 0.01 -> 649 without AllWISE nebulosity flags -> 21 after individual vetoes -> 8 unexplained after image inspection and literature"
  - label: Vetoes on the 649
    value: "248 untestable (no Legacy DR10 coverage, mostly Galactic plane); 161 young stars with disks; 151 WISE confusion or neighbours holding the flux; 72 background galaxies or AGN (Tractor deblending, radio, SIMBAD); 1 known debris disk"
  - label: Hephaistos control
    value: "6 of the 7 Suazo et al. (2024) candidates recovered blind (G sits exactly at W4 S/N 3.5), all 6 then vetoed: A radio counterpart (RACS) and SIMBAD galaxy within 5 arcsec; B radio and neighbour holding W3/W4; C no W3 flux on the star after deblending; D, E neighbour holds the W3 (and W4) flux; F deblended z = 0.6. Agrees with the hz-hosts-300k-hephaistos-f entry, except that A falls here on the radio veto (as in Ren et al. 2024) rather than keeping its excess"
  - label: Chance alignment
    value: "456 random positions: 5.6e-4 Legacy DR10 W3-detected galaxies per arcsec^2 (deeper than the 1.28e-4 AllWISE lower bound quoted in hz-hosts-300k-hephaistos-f), i.e. ~0.7% of stars have such a galaxy within 2 arcsec: enough to account for the 8 survivors on its own"
  - label: Unexplained 8
    value: "4404112795931977984 and 1768914166695591296 are already Skydex entries (gaia-dr4-4404112795931977984, gaia-dr4-1768914166695591296); 5628404318169472 is Hestia-2, recovered independently of the SPHEREx screen; 3258544344053011584, 1281536228726977024, 1227155036451758208, 4418985580479758976, 4582145718700356096 have no publication found"
  - label: Prior art (2026-12-10)
    value: "SIMBAD (CfA mirror) 5 and 30 arcsec, VizieR (CfA mirror) cones on Cotten & Song 2016, Patel et al. 2014, McDonald et al. 2017, BANYAN Sigma members, Marton et al. 2016 YSO candidates, Gaia DR3 variability classes, VSX (each with a positive control), NED, OpenAlex, arXiv, Zenodo, Skydex. Only survey entries and machine-learning YSO-candidate labels found (Marton+2016: class I/II for 3258544344053011584 and 1281536228726977024, class III for 1227155036451758208 and 4582145718700356096); 1281536228726977024 is a Gaia DR3 SOLAR_LIKE variable"
---

## The five unpublished excesses

| Gaia DR3 | d (pc) | Teff (K, approx.) | T excess (K) | gamma | deblended z(W3) | Prior labels |
|---|---|---|---|---|---|---|
| 3258544344053011584 | 162 | 3250 | 436 | 0.09 | 52 | Marton+2016 YSO class I/II candidate; 1.3 mag above the main sequence |
| 1281536228726977024 | 136 | 4130 | 243 | 0.02 | 56 | Marton+2016 YSO class I/II candidate; Gaia DR3 SOLAR_LIKE variable |
| 1227155036451758208 | 106 | 3835 | 186 | 0.014 | 25 | Marton+2016 YSO class III candidate |
| 4418985580479758976 | 256 | 4475 | 290 | 0.014 | 50 | none |
| 4582145718700356096 | 299 | 5694 | 184 | 0.012 | 52 | Marton+2016 YSO class III candidate; a BY Dra star (ZTF) 21.6 arcsec away |

In each case the W3/W4 source is compact and on the star in the Legacy DR10 Tractor model, with no radio counterpart and no SIMBAD reference.

## Natural explanations, most likely first
1. Warm or extreme debris disks: the same SED shape as the known extreme debris disks found next to them in this screen (TYC 4209-1322-1, TYC 8105-370-1).
2. A background galaxy within 2 arcsec that Legacy DR10 cannot separate: the measured chance-alignment rate alone can produce the survivors, and JWST/MIRI resolved such galaxies on Hephaistos D and E.
3. Unrecognised youth: four of the five carry machine-learning YSO-candidate labels, and 3258544344053011584 sits 1.3 mag above the main sequence.

No survivor requires an artificial origin; these are anomalous-excess candidates for follow-up, not technosignatures.

## Limitations
- 248 of the 649 stars could not be tested (no Legacy DR10 coverage) and are not cleared.
- No H-alpha or lithium youth veto; Teff from a BP-RP table; the Gaia DR4 variability flag was not used as a veto.
- CDS Strasbourg was unreachable: the VizieR all-catalogue cone and the Moor et al. 2021 tables could not be queried directly (the two Moor disks above are identified through SIMBAD).

## What would decide
Sub-arcsecond mid-infrared imaging (JWST/MIRI or VLT/VISIR) to separate a background galaxy, optical spectra for youth indicators (Li 6708, H-alpha), and far-infrared/sub-mm photometry for cold dust.
