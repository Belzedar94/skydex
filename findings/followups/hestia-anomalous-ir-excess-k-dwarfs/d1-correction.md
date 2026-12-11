---
parent: hestia-anomalous-ir-excess-k-dwarfs
id: d1-correction
title: "Correction to the D1 SED screen: 9 unexplained excesses, 4 already on Skydex (credit to @pharaouk and @Belzedar94)"
kind: refinement
author: Paul Barbaste (@Paulhb7)
date: 2026-12-11
summary: "Two fixes to the D1 screen. Gaia DR3 1227155036451758208 was published first by @pharaouk (elg-4-j141635). 6308812594204740352 (@Belzedar94's entry) is not explained by an R CrB census: it is only a colour-selected candidate there."
reproduce:
  command: null
  files:
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/d1-correction/corrections.csv
      label: "The two corrected verdicts, with the Skydex entries and the evidence"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/d1-correction/README.md
      label: "How each correction was checked"
  data_inputs: "Skydex pull requests #83 and #102; Karambelkar et al. 2024 public data (Zenodo 10.5281/zenodo.12683154); Gaia DR3"
evidence:
  - label: Priority, 1227155036451758208
    value: "@pharaouk added it to Skydex on 2026-12-10 at 11:45 UTC (elg-4-j141635, PR #102), after my prior-art check of that morning and before my follow-up was merged (2026-12-11, 04:50 UTC). Priority is theirs; the two excess fits agree (183 K and 186 K)."
  - label: Verdict, 6308812594204740352
    value: "In Karambelkar et al. 2024 it is only Toi 2237 of the Tisserand et al. 2020 WISE colour-selected list (lc-pri C, col-pri 2-b), a category they did not observe; it is not among their 453 classified sources. Gaia puts it on the main sequence at ~285 pc, so an R CrB star is excluded."
  - label: Revised count
    value: "9 unexplained: 4 already on Skydex (gaia-dr4-4404112795931977984 by @RhysSullivan, gaia-dr4-1768914166695591296 and gaia-dr4-6308812594204740352 by @Belzedar94, elg-4-j141635 by @pharaouk), 1 is Hestia-2 (Bulutoglulari 2026), 4 unpublished."
  - label: Unpublished 4
    value: "3258544344053011584, 1281536228726977024, 4418985580479758976, 4582145718700356096 (unchanged from the D1 table)."
---

## What changes

The D1 follow-up listed 8 unexplained excesses, "2 already on Skydex" and 5 unpublished. Two verdicts were wrong:

1. **Gaia DR3 1227155036451758208 was published first by @pharaouk.** It became [elg-4-j141635](https://skydex.org/elg-4-j141635) on 2026-12-10 at 11:45 UTC. My prior-art search ran earlier that morning and found nothing, but my follow-up was only merged on 2026-12-11, so it should have cited this entry. The credit for this star is @pharaouk's. Our independent fits agree (183 K with f_IR = 1.76% there, 186 K with gamma = 0.014 here).

2. **Gaia DR3 6308812594204740352 is not explained by the literature.** My table called it a dusty evolved star from the infrared R CrB census of Karambelkar et al. (2024). Their public data show it is only a WISE colour-selected candidate (Tisserand et al. 2020, Toi 2237, light-curve priority C, colour priority 2-b), a category they did not follow up spectroscopically. Gaia places it on the main sequence at about 285 pc, which rules out an R CrB supergiant. It is therefore an unexplained excess, and it is already @Belzedar94's entry [gaia-dr4-6308812594204740352](https://skydex.org/gaia-dr4-6308812594204740352), published on 2026-12-10 at 07:40 UTC. Our excess fits differ (442 K, gamma = 0.017 here against 691 K, f_IR = 3.38% there, with more data); I do not adjudicate between them.

## Revised D1 result

9 unexplained excesses among 176,053 main-sequence stars at 100-300 pc:
- 4 already on Skydex: by @RhysSullivan, @Belzedar94 (two) and @pharaouk;
- 1 is Hestia-2, first reported by Bulutoglulari (2026);
- 4 unpublished: 3258544344053011584, 1281536228726977024, 4418985580479758976, 4582145718700356096.

Natural explanations (debris disks, unresolved background galaxies, unrecognised youth) remain favoured for all of them.

## Lesson for my own process
A prior-art check is only valid on the day it runs. On a registry that grows by dozens of entries a day, I now repeat the Skydex check just before a follow-up is merged, and I treat colour-selected candidate lists as labels, not explanations.
