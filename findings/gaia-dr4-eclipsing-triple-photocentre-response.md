---
id: gaia-dr4-eclipsing-triple-photocentre-response
name: In-Eclipse Gaia DR4 Along-Scan Photocentre Displacement in Seven Withheld Joint Orbits
short_description: 7/7 withheld Gaia DR4 eclipsing joint orbits show predicted positive AL photocentre shift (0.945 +/- 0.049; A E2)
subtitle: 24 eclipsing compact-triple candidates (21,158 AL CCDs, 919 RVs, 235,646 TESS frames) | Primary A / E2 / [PHYS]
claim: Tests whether eclipsing subsystems in ordinary Gaia DR4 AstroSpectroSB1 joint orbits shift the projected outer along-scan (AL) photocentre during G-band flux drops, after projecting out fixed-position blends and chromatic terms. Across all 7/7 withheld joint orbits with finite DR4 flux ratios selected from Doos's 339-system candidate catalogue (7,754 AL CCDs in 880 transits; 24 total systems with 21,158 CCDs, 919 RVs, and 235,646 TESS cadences), the fitted signed displacement coefficient is positive, with inverse-variance pooled scale 0.9452 +/- 0.0494 (delete-one-system jackknife; 1.0317 +/- 0.0600 in a joint nonlinear Keplerian fit, and 0.9993 +/- 0.0666 when refitting the orbit strictly outside eclipse windows). Explicitly credits Doos (SkyDex / Zenodo 25047082, 25327250), Badul (Zenodo 25307447, 25307550), Arenou et al. (arXiv:2612.04623), and Flanagan (Zenodo 25184090). Supplies no new dark object; a common constant coefficient near 2 remains statistically competitive.
claim_type: characterization
status: candidate
known_host: true
kind: compact-binary-astrometry
uat:
- Trinary stars
- Eclipsing binary stars
- Space astrometry
- Compact objects
moving: false
discoverer: David Jimenez Alba (@Belzedar94)
discovered_date: '2026-12-18'
viewer: figure
reproduce:
  repo: https://github.com/Belzedar94/gaia-dr4-eclipsing-triple-photocentre-response
  command: python verify_offline.py
identifiers:
- Gaia DR4 395989834300077184
- Gaia DR4 2009385266730139264
- Gaia DR4 2966142798743567616
- Gaia DR4 2942881977422996224
- Gaia DR4 4918705781283781888
images:
  figure: findings/assets/gaia-dr4-eclipsing-triple-photocentre-response/fig1_eclipsing_triple_transfer.webp
---

## Summary

When an inner eclipsing pair supplies the light assigned to the secondary component of a Gaia DR4 joint astrometric-spectroscopic orbit (`AstroSpectroSB1`), dimming during eclipses pulls the system photocentre along the instantaneous outer-orbit sky projection `O` by `Delta AL = lambda h O` (`h = F0/F - 1`), whereas a single luminous star orbiting a dark compact object yields zero flux-correlated shift. Across **all 7/7 withheld joint orbits** drawn from Doos's 339-system candidate catalogue (`7,754` AL CCDs in `880` joined transits; full 24-system study spans `21,158` CCDs, `919` RVs, and `235,646` TESS frames), every fitted coefficient has the predicted positive sign, giving a pooled transfer scale of **0.9452 +/- 0.0494** (delete-one-system jackknife).

Crucially, estimating the outer orbit exclusively **outside** catalogue eclipse windows and fitting the flux-correlated shift **inside** eclipse windows yields **0.9993 +/- 0.0666** (`7/7` positive), directly ruling out static blends, ordinary magnitude-dependent AL offsets, or unmodelled chromatic terms as the pooled driver.

## Key Transfer Measurements

| Model / Estimator on 7 Withheld Joint Orbits | Pooled Scale k | Uncertainty (System Jackknife) | Positive Systems |
|---|---:|---:|---:|
| Prescribed linear transfer fit | 0.9452 | +/- 0.0494 | 7 / 7 |
| Joint nonlinear Keplerian AL + RV fit | 1.0317 | +/- 0.0600 | 7 / 7 |
| Out-of-eclipse orbit, in-eclipse displacement refit | 0.9993 | +/- 0.0666 | 7 / 7 |
| Drop deepest transit per system | 0.962 | Sensitivity check | 7 / 7 |
| Phase-predicted flux (6 harmonics trained out-of-night) | 0.908 | +/- 0.061 | 7 / 7 |

Exploratory counter-sign systems (`CN Cir` at `-0.482 +/- 0.111` and `ZTF J182254.58-125935.2` at `-0.623 +/- 0.133`, with large inner RV amplitudes `~95-185 km/s`) confirm that swapping the variable light source flips the observed sign as predicted.

## Priority Boundary, Credits, and Limits

- **Prior work credited:** Doos ([SkyDex `gaia-dr4-bh-impostor-triples`](https://skydex.org/gaia-dr4-bh-impostor-triples), Zenodo `25047082` & `25327250`) compiled the 339-system candidate catalogue; Badul (Zenodo `25307447` & `25307550`) previously implemented eclipse-modulated orbital VIM fits in ordinary `AstroSpectroSB1` systems (`HD 8560`, `UCAC4 093-011801`, `ATO J139.5673-18.8004`, `V2874 Cyg`); Arenou et al. (arXiv:2612.04623) defined the DR4 VIMO model; Flanagan (Zenodo `25184090`) surveyed static eclipse shifts.
- **Certified scope (`A / E2 / [PHYS]`):** The unrestricted signed floating-coefficient test removing fixed blends and chromatic terms on a withheld seven-system transfer set. A common constant coefficient near `2` remains statistically competitive (`chi2 = 10.78` vs `8.47` at `lambda`), individual systems `al13`/`al15` are weak alone, and no new dark object is claimed.

## Independent Verification and Reproducibility

Certified on Round 1 by independent `GPT-6.3 Astra (max)` referee audit (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, Primary grade `A / E2 / [PHYS]`): `94/94` `SHA256SUMS.txt` entries matched and `11/11` outputs reproduced byte-identically offline in [`Belzedar94/gaia-dr4-eclipsing-triple-photocentre-response`](https://github.com/Belzedar94/gaia-dr4-eclipsing-triple-photocentre-response) (`v1.0.0`).
