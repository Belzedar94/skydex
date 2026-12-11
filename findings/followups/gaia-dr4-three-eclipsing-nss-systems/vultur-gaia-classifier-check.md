---
parent: gaia-dr4-three-eclipsing-nss-systems
id: vultur-gaia-classifier-check
title: "Gaia DR4 classifier already flags all three NSS eclipsers as ECL; one is in IJspeert 2024"
kind: audit
author: "Gilang Adam (@bO-05)"
date: "2026-12-11"
summary: "All three systems carry Gaia DR4 vari_classifier_result eclipsing probabilities of 0.85–0.99, and TIC 431663416 matches IJspeert et al. 2024 (score 1). Eclipses and vari_eclipsing_binary/VSX absence stand."
reproduce:
  data_inputs: "Gaia DR4 ESA TAP (vari_classifier_result, vari_eclipsing_binary, nss_two_body_orbit); IJspeert et al. 2024 obaf-eb1 bulk; Chakraborty et al. 2020; ASAS-SN II/366; VSX B/vsx/vsx; Kostov et al. 2025 tables 2-3"
evidence:
  - label: Gaia DR4 classifier
    value: "prob_ecl 0.871 / 0.846 / 0.987 (vari_eclipsing_binary empty for all 3)"
  - label: IJspeert+2024 check
    value: "TIC 431663416 exact-TIC match (score 1); VSX/ASAS-SN/Chakraborty/Kostov empty"
  - label: Verdict
    value: "Eclipses and orbits stand; narrow 'missed by Gaia' wording"
---

## Evidence
The original claim is that three detached eclipsing Gaia DR4 NSS binaries were missed by Gaia `vari_eclipsing_binary` and VSX. That specific statement checks out: `vari_eclipsing_binary` is empty for all three `source_id`s, and VSX/ASAS-SN/Chakraborty/Kostov cones at TIC 431663416 and TIC 49621708 are empty.

Two facts the entry does not carry:
1. Gaia DR4 `vari_classifier_result` already classifies these stars as eclipsing with high probability: Gaia DR4 `1942136386795126144` `prob_ecl = 0.871`, `1944007480709599872` best class `ECL` at `0.846`, and `2438047943740137984` best class `ECL` at `0.987`. So Gaia's variability pipeline had flagged all three as eclipsing; only the dedicated eclipsing-binary table missed them.
2. TIC `431663416` (the 33.137 d system) is an exact-TIC match in the IJspeert et al. 2024 EB-candidate catalog (score 1).

NSS periods reproduce exactly from TAP (135.4009 d, 33.1371 d, and the triple's 2090.59 d outer plus 11.5622 d inner SB1). We did not re-derive the TESS eclipses.

## Measured
`prob_ecl` values and catalogue matches as above, queried 2026-12-11 (originally submitted in PR #303).

## Inferred
Eclipse and orbit claims unchanged. Novelty wording should narrow from "missed by Gaia" to "absent from `vari_eclipsing_binary` and VSX; classifier-flagged as ECL; one system previously EB-candidate-listed."
