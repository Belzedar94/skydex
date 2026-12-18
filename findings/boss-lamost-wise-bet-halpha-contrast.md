---
id: boss-lamost-wise-bet-halpha-contrast
name: H-alpha Contrast Between Fading and Building WISE Segments in 43 Matched BeT Star Pairs
short_description: Fading WISE segments show +2.986 +/- 0.861 A stronger H-alpha EW across 43 matched BeT star pairs (A E2)
subtitle: SDSS-V BOSS DR20 + LAMOST DR9/11 LRS & MRS + WISE BeT (episodic-mass-ejections hunt) | Primary A / E2 / [PHYS]
claim: Measures a signed population contrast of +2.986 +/- 0.861 Angstrom in emission-positive net H-alpha equivalent width (median +3.185 A, 31/43 pairs positive, p = 0.000587) between fading and building WISE/NEOWISE infrared segments across 43 disjoint, one-to-one pairs of Be transition (BeT) stars matched in interpolated baseline-relative W1 brightening and survey mode across BOSS DR20 (7 pairs, +4.21 +/- 1.69 A), LAMOST LRS (9 pairs, +3.17 +/- 2.45 A), and LAMOST MRS (27 pairs, +2.61 +/- 1.05 A). Survives excluding W1-saturated pairs (+3.307 +/- 0.898 A, 29/39 positive) and nebular-line coverage exclusions (+2.945 +/- 0.922 A, 28/40 positive). Explicitly credits Jian et al. (2024), Jia et al. (2026, DOI:10.12149/101801), Gao & Yuan (2025) for Pair 10, Labadie-Bartz et al., and Maryeva et al. (2026). Matching infrared colour largely removes the contrast; physical hysteresis within individual disks stays E1.
claim_type: characterization
status: candidate
known_host: true
kind: episodic-mass-ejections-massive-stars
hunt: episodic-mass-ejections-massive-stars
uat:
- Classical Be stars
- Circumstellar disks
- Emission line stars
- Massive stars
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/boss-lamost-wise-bet-halpha-contrast
  command: python verify_offline.py
identifiers:
- Jia et al. 2026 BeT Catalog (43 matched pairs, 86 distinct Gaia DR3/DR4 stars)
images:
  figure: findings/assets/boss-lamost-wise-bet-halpha-contrast/fig1_bet_halpha_contrast.webp
---

## Summary

Across **43 disjoint, one-to-one matched pairs** of classical Be transition (BeT) stars selected from BOSS DR20 (`7` pairs), LAMOST LRS (`9` pairs), and LAMOST MRS (`27` pairs) at matched interpolated `W1` brightening and survey mode, stars observed during a **fading WISE infrared segment** exhibit **+2.986 +/- 0.861 Angstrom** stronger emission-positive net H-alpha equivalent width than stars on a building segment (`5.999` vs `3.012 A`; median `+3.185 A`; `31/43` pairs positive). The sign holds independently in every spectrograph mode and strengthens when excluding all NEOWISE-R `W1`-saturated pairs (**+3.307 +/- 0.898 A**, `29/39` positive).

This population diagnostic targets the [`episodic-mass-ejections-massive-stars`](https://skydex.org/hunts/episodic-mass-ejections-massive-stars) hunt by showing quantitatively that a single `W1` brightening level does not uniquely specify mean H-alpha disk emission strength without knowing the infrared segment direction.

## Key Measurements and Sensitivity Checks

| Subset / Check | Accepted Pairs | Positive | Mean Contrast +/- SE (A) |
|---|---:|---:|---:|
| Combined primary sample | 43 | 31/43 | +2.986 +/- 0.861 |
| SDSS-V BOSS DR20 | 7 | 6/7 | +4.211 +/- 1.691 |
| LAMOST LRS | 9 | 7/9 | +3.173 +/- 2.449 |
| LAMOST MRS | 27 | 18/27 | +2.607 +/- 1.048 |
| Exclude all NEOWISE-R flagged/saturated pairs | 39 | 29/39 | +3.307 +/- 0.898 |
| Exclude Pair 10 (Gao & Yuan 2025 prior) | 42 | 30/42 | +2.870 +/- 0.873 |
| Strict [N II] + [S II] nebular coverage | 40 | 28/40 | +2.945 +/- 0.922 |

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Jian et al. (2024, A&A 682, A59) established clockwise WISE colour-magnitude loops and H-alpha relations; Jia et al. (2026, MNRAS, DOI:10.12149/101801) released the 3,300 BeT catalogue and epoch WISE light curves; Gao & Yuan (2025) analyzed EPIC 202060631 (Pair 10); Labadie-Bartz et al. (2017-2025) and Maryeva et al. (2026) documented delayed line decay in individual Be outbursts.
- **Strongest physical rival (`E1`):** Matching infrared colour (`W1-W2`) largely removes the contrast (`+0.505 +/- 1.107 A` across 22 pairs), consistent with coupling to the known colour-magnitude loop and disk state. Therefore, individual-disk hysteresis, viscosity, event incidence, or new mass-ejection discoveries are not claimed (E1).

## Independent Verification and Reproducibility

Certified on Round 1 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `176/176` `SHA256SUMS.txt` hashes matched and `10/10` outputs reproduced byte-identically offline in [`Belzedar94/boss-lamost-wise-bet-halpha-contrast`](https://github.com/Belzedar94/boss-lamost-wise-bet-halpha-contrast) (`v1.0.0`).
