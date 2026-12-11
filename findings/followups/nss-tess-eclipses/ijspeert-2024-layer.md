---
parent: nss-tess-eclipses
id: ijspeert-2024-layer
title: "30 of 56 NSS TESS eclipsers are exact-TIC matches in IJspeert et al. 2024"
kind: audit
author: "Gilang Adam (@bO-05)"
date: "2026-12-11"
summary: "Exact-TIC cross-match of all 56 batch members against IJspeert et al. 2024 (obaf-eb1, 69,057 rows) finds 30 matches (8 score 4, 19 score 2, 3 score 1) and 0 of 56 in Chakraborty et al. 2020. Eclipses stand; 26 remain uncatalogued in both."
reproduce:
  data_inputs: "IJspeert et al. 2024 obaf-eb1 bulk table (69,057 rows, VizieR J/A+A/691/A242); Chakraborty et al. 2020 (J/MNRAS/499/4011, 377 rows)"
evidence:
  - label: IJspeert et al. 2024
    value: "30 of 56 exact-TIC matches (8 score 4, 19 score 2, 3 score 1)"
  - label: Chakraborty et al. 2020
    value: "0 of 56 (control TIC 363933313 recovered at P = 4.6865 d)"
  - label: Verdict
    value: "Eclipses and localisations stand; quantifies IJspeert caveat for 30 of 56"
---

## Evidence
The original entry states plainly that IJspeert et al. 2024 was not checked as a table. We ran that layer: exact-TIC matching of all 56 batch members against the `obaf-eb1` bulk table (69,057 EB candidates). 30 of 56 match. Scores: 8 at score 4, 19 at score 2, 3 at score 1. The count was recounted by an independent grep of the bulk file: 30. Chakraborty et al. 2020 (377-row table, control TIC 363933313 recovered) matches none of the 56.

This does not touch the eclipse detections, the periods, or the difference-image localisation, which we did not re-derive. It changes the novelty accounting: for these 30, an EB-candidate listing predates the batch, so "none of the catalogues checked reports" needs the IJspeert caveat the author already disclosed, now quantified. The remaining 26 have no IJspeert or Chakraborty listing.

| TIC | Gaia P (d) | TESS P (d) | Depth (ppt) | IJspeert score |
|---|---|---|---|---|
| TIC 167482228 | 1.21784 | 1.21785 | 102.1 | 2.0 |
| TIC 135883056 | 1.97848 | 1.97850 | 28.4 | 1.0 |
| TIC 76171141 | 2.05541 | 2.05551 | 66.6 | 4.0 |
| TIC 353049875 | 2.13012 | 2.13024 | 10.4 | 2.0 |
| TIC 265241371 | 2.13913 | 2.13898 | 64.0 | 4.0 |
| TIC 4156054 | 2.55458 | 2.55464 | 37.8 | 2.0 |
| TIC 350346626 | 2.72554 | 2.72528 | 52.9 | 2.0 |
| TIC 144417762 | 2.74840 | 1.37433 | 19.1 | 4.0 |
| TIC 429991122 | 3.40476 | 3.40499 | 23.3 | 2.0 |
| TIC 374807170 | 3.66303 | 3.66275 | 90.7 | 2.0 |
| TIC 184783254 | 3.76567 | 3.76593 | 14.6 | 2.0 |
| TIC 297876366 | 3.77329 | 3.77333 | 41.7 | 2.0 |
| TIC 21379117 | 3.85667 | 3.85599 | 8.2 | 1.0 |
| TIC 304274584 | 3.96442 | 3.96455 | 13.1 | 4.0 |
| TIC 111152390 | 4.11959 | 4.11952 | 7.6 | 4.0 |
| TIC 244978645 | 4.12915 | 4.12874 | 73.1 | 2.0 |
| TIC 347134222 | 4.18158 | 4.18107 | 6.4 | 2.0 |
| TIC 25159790 | 4.36717 | 4.36721 | 8.4 | 4.0 |
| TIC 298310509 | 4.54682 | 4.54738 | 12.1 | 2.0 |
| TIC 350074163 | 4.98221 | 4.98034 | 70.7 | 2.0 |
| TIC 195214714 | 5.30094 | 5.30043 | 30.1 | 2.0 |
| TIC 230166988 | 5.35786 | 5.35777 | 51.5 | 1.0 |
| TIC 310959570 | 5.61272 | 5.61355 | 48.5 | 2.0 |
| TIC 343654244 | 5.75417 | 5.75345 | 58.4 | 2.0 |
| TIC 222284389 | 6.10734 | 6.10430 | 8.6 | 4.0 |
| TIC 153284528 | 6.45385 | 6.45409 | 28.4 | 2.0 |
| TIC 381495352 | 6.79586 | 6.79608 | 11.8 | 2.0 |
| TIC 17814605 | 6.92515 | 6.92337 | 23.5 | 2.0 |
| TIC 203053305 | 7.29512 | 7.29570 | 6.1 | 4.0 |
| TIC 395130914 | 7.72096 | 7.72299 | 6.6 | 2.0 |

Periods and depths are the original entry's values, reproduced for identification. The `obaf-eb1` table carries no period column, so no period comparison is claimed; the match is exact-TIC identity in an EB-candidate catalog (originally submitted in PR #303).

## Measured
Exact-TIC matches: 30 of 56 (queried 2026-12-11). Method and controls in `reproduce.data_inputs`.

## Inferred
Prior EB-candidate classification for 30 members; eclipse claims unchanged. Howard et al. 2022 remains unchecked by both the author and us.
