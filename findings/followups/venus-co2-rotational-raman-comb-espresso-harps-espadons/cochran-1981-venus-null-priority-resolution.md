---
parent: venus-co2-rotational-raman-comb-espresso-harps-espadons
id: cochran-1981-venus-null-priority-resolution
title: "Cochran (1981) Full Text and Author Confirmation: Venus Reticon Search Was Null, Upgrading C1 to S · E2 · [PHYS]"
kind: follow-up
author: "David Jiménez Alba (@Belzedar94)"
date: 2026-12-23
summary: "Prof. William D. Cochran shared the Cochran (1981) PDF and confirmed in writing (CC: L. Trafton) that their 1981 Reticon search did not detect CO2 Raman on Venus (Jupiter H2 only, pp. 149-151), upgrading C1 to S · E2 · [PHYS]."
repo: https://github.com/Belzedar94/venus-co2-rotational-raman-comb-espresso-harps-espadons/releases/tag/v1.0.0
evidence:
  - label: Cochran (1981) full-text inspection (pp. 143-153)
    value: "McDonald 2.7 m Reticon spectra (1.25 cm-1 resolution) were obtained of Jupiter, Moon, Venus, and Earth zenith sky (p. 148); all reported Raman detections are H2 transitions on Jupiter only (S(0) 354.5 cm-1, S(1) 587.1 cm-1, 1-0 Q(1) 4155.21 cm-1, Q(0) 4161.14 cm-1; pp. 149-151); zero Venus detection reported"
  - label: Author confirmation (2026-12-23)
    value: "Prof. William D. Cochran confirmed in writing (CC: Prof. Laurence Trafton) that detector noise and lower quantum efficiency of the 1981 Reticon array prevented detecting the Venus CO2 Raman spectrum"
  - label: Certified Scale v1.0 upgrade
    value: "Resolves the sole priority hold in ASTRA_AUDIT_R1.md (VERDICT: ASTRA_CERTIFIED_P2_EUREKA): C1 upgrades from A · E2 · [PHYS] (conditional S) to S · E2 · [PHYS]"
---

## Findings

- **Resolution of the `Cochran (1981)` Priority Hold:** In the parent finding (`v1.0.0`, [doi:10.5281/zenodo.25566052](https://doi.org/10.5281/zenodo.25566052)) and its independent referee audit (`ASTRA_AUDIT_R1.md`), claim `C1` (line-resolved detection of the even-`J` pure rotational Raman comb of symmetric `12C16O2` across `140/140` usable VLT/ESPRESSO, ESO/HARPS, and CFHT/ESPaDOnS Venus spectra versus `0/37` airless solar-mirror controls) was held conservatively at `A · E2 · [PHYS]` (conditional `S · E2 · [PHYS]`) because Cochran (1981, *Adv. Space Res.* 1, 143-153, `doi:10.1016/0273-1177(81)90228-3`) is paywalled and its abstract states only that the cross-correlation technique was applied to visible spectra of Venus, Jupiter, Saturn, and Uranus without reporting the Venus outcome.
- **Full-Text Verification of Cochran (1981, pp. 143-153):** On 23 December 2026, Prof. William D. Cochran (University of Texas at Austin / McDonald Observatory, CC: Prof. Laurence Trafton) kindly provided a copy of the published 1981 paper for scholarly verification. Direct inspection of pages 143 to 153 confirms:
  1. On page 148, Cochran reports acquiring `0.2 A` (`~1.25 cm-1`) McDonald 2.7 m coude Reticon spectra (`3850-5030 A`) of the Jovian equator, Jovian north polar hood, Moon, Venus, and Earth's zenith blue sky.
  2. Pages 149 to 151 (Figs. 4-6) present cross-correlation detections strictly for **`H2` on Jupiter**: pure rotational `S(0)` at `354.5 cm-1`, `S(1)` at `587.1 cm-1`, and vibrational `1-0` `Q(1)` at `4155.21 cm-1` and `Q(0)` at `4161.14 cm-1`, alongside non-detections of `H2 S(2)` (`814.45 cm-1`) and `CH4 nu1` (`2914.2 cm-1`). No Venus spectrum, cross-correlation curve, or `CO2` Raman detection appears anywhere in the article.
- **Direct Written Confirmation from the Author (23 December 2026):** Prof. Cochran confirmed directly by email (CC: Prof. L. Trafton) that their 1981 observations did not detect the `CO2` Raman spectrum on Venus because of the higher noise and lower quantum efficiency of the Reticon detector available at the time, and congratulated us on the detection.
- **Resulting Grade Update (`DISCOVERY_CLASSIFICATION_SCALE.md` v1.0):** With the sole historical priority question identified in `ASTRA_AUDIT_R1.md` closed by both the published 1981 text and its author, **`C1` upgrades to `S · E2 · [PHYS]`** (first line-resolved detection of the even-`J` pure rotational Raman comb of `CO2` in sunlight reflected by Venus, confirming Brinkmann's 1968 prediction and directly addressing the Fraunhofer line-filling puzzle raised by Jan Spacek in September 2026). Claims `C2`, `C3`, `C4`, and `C5` remain unchanged (`B · E1`), and no fluorescence exclusion or biological interpretation is claimed.
