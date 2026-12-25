---
id: neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast
name: "Epoch-Association Inconsistencies in NASA/IPAC NEOWISE V2.0 and Within-Object Asteroid Diurnal Thermal Contrast (WISE All-Sky x Gaia DR4)"
short_description: "NEOWISE V2.0 paired epoch-association forensics (S·E2) & WISE x Gaia DR4 asteroid thermal contrast (A·E2)"
subtitle: "S·E2 [INFRA] (NEOWISE V2.0 Paired Dates: 37.6-44.8% Count Discordance, eta z -1.43 -> -7.93) · A·E2 [PHYS] (WISE x Gaia DR4 W3 z=-27.1) · Astra R5"
claim: "A substantial subset of paired cryogenic main-belt thermal fits distributed in NASA/IPAC IRSA NEOWISE V2.0 (neowisesbpropv2; direct SBN PDS4 CSV returned HTTP 403 and was not bypassed) shows epoch-to-fit associations inconsistent with dated WISE All-Sky exposures and MPC C51 astrometry, verified upstream of Ilpo Vaatainen (2026, Zenodo 24495908, ICARUS-D-26-00687 in revision) (Primary: S · E2 · [INFRA]). Separating four diagnostics: (a) conditional frame-count discordance (|dN|>=4) is 124/330 = 37.58% (Wilson 32.52-42.92%, rising from 2.70% to 55.71% with asteroid number; not a catalog-wide census); (b) holding Vaatainen's beaming-parameter outcome fixed across all 1,435 strict IRSA V2.0 pairs (z=-1.432), diagnostically reversing 391 of 980 V2-separated pairs shifts z to -7.930 (-1.523 to -10.190 on those 980), replicated out-of-sample across 3,641 non-Vaatainen IRSA V2.0 pairs (292/652 = 44.79% W3, 303/660 = 45.91% W4, 443/486 = 91.15% count-vs-model agreement; 22/261 count-agreement controls still favor reversal photometrically); (c) raw WISE All-Sky photometry on Vaatainen's 1,328 pairs gives a distinct new observable (W3 -0.1197 mag z=-25.60, W4 z=-22.11, 100 dln S +1.185% z=+11.91); and (d) users should verify or quarantine ambiguous paired dates rather than apply bulk swaps. Independently, signing opposite-side WISE All-Sky photometry by Gaia DR4 SsoSource spin across 1,613 numbered asteroids (1,604 JPL MBA/IMB/OMB + 9 other classes) yields a brighter, bluer afternoon: W3 = -0.0972 +/- 0.0036 mag (z=-27.12), W4 = -0.0741 +/- 0.0032 mag (z=-23.30), W3-W4 = -0.0231 +/- 0.0022 mag (z=-10.68), and 100 dln(T_col*sqrt(r)) = +0.950 +/- 0.094% (z=+10.09) (Secondary: A · E2 · [PHYS]), surviving 814 swap-audit-excluded pairs (W3 z=-13.60), matched W1 reflected-light control (N=224 z=+0.07; common 4-band N=154 W1 z=-0.36 vs W3 -12.08), low-projection control (N=123 z=-0.03), 0/10,000 global and 192-stratum shuffles, and a disjoint 14,448-object single-side scan/spin contrast (z=+8.02). Exact sin|beta| scaling, quantitative thermal inertias, roughness attribution, and orbital drift are explicitly withdrawn from E2. Certified across 5 rounds by GPT-6.3 Astra (max) R5 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: archive-forensics-and-asteroid-thermophysics
batch_count: 1613
uat:
  - "Main belt asteroids"
  - "Asteroid rotation"
  - "Infrared astronomy"
  - "Catalogs"
  - "Solar system astronomy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-25"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast"
coords:
  ra_deg: 191.5
  dec_deg: -4.2
  epoch_mjd: 55366.0
identifiers:
  - "IRSA neowisesbpropv2 (NEOWISE V2.0)"
  - "WISE allsky_4band_p1ba_mch"
  - "Gaia DR4 SsoSource"
  - "(4599) Rowan"
  - "(4848) Tutenchamun"
  - "(7342) Uchinoura"
  - "(8016) 1990 QW10"
images:
  figure: findings/assets/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/fig3_neowise_v2_epoch_swap_bug.webp
  crosshair: false
  scale_label: "NASA/IPAC IRSA NEOWISE V2.0 epoch-association forensics: Masiero+2011 bimodal residual mirror (r=+0.963/-0.963), conditional count discordance rising 2.7% -> 55.7% with Wilson 95% CIs, and separated archive tests"
  cutout_label: "NEOWISE V2.0 Archive Forensics, 4-Band Reflected-Light Control vs Thermal Contrast, Period & Pole-Latitude Geometry, and Subgroup/Control Matrix Across 1,613 Paired + 14,448 Single-Side Asteroids"
  cutouts:
    - src: findings/assets/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/fig3_neowise_v2_epoch_swap_bug.webp
      label: "Primary S·E2 [INFRA]: Masiero+2011 forward residual candidates (N=287, r=+0.963/-0.963), conditional count discordance 124/330 = 37.6% (2.7% to 55.7% with Wilson 95% CIs), OOS IRSA V2.0 292/652 (44.8%), fixed-outcome eta shift (-1.43 -> -7.93), and quarantine warning"
    - src: findings/assets/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/fig1_within_object_multiband_and_nulls.webp
      label: "Secondary A·E2 [PHYS]: 4-band WISE afternoon-minus-morning contrast showing matched W1 reflected-light control (z=+0.07; common 4-band N=154 W1 z=-0.36) vs W3 (-27.1) & W4 (-23.3), plus 10,000 spin shuffles (0/10,000)"
    - src: findings/assets/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/fig2_period_obliquity_tpm_scaling.webp
      label: "Spin-period trend (N=2,183) with illustrative periodic Fourier smooth-sphere TPM (withdrawn from E2) and pole-latitude trend showing low-projection control (0-20 deg, z=-0.03) and formal rejection of exact sin|beta|"
    - src: findings/assets/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/fig4_population_cross_section_and_confounders.webp
      label: "Stability across 19 paired subgroups (incl. Chawla+26 p>=0.8 z=-35.3, disjoint swap-excluded N=814 z=-13.6) and 12 disjoint single-side 100 dE scan/spin cross-sections (N=14,448, z=+8.0)"
summary_rows:
  - label: primary [infra]
    value: "S · E2 · [INFRA] (IRSA V2.0)"
    dim: "37.6% (124/330) & OOS 44.8% (292/652) count discordance; fixed-outcome eta z -1.43 -> -7.93 (1,435 pairs); quarantine dates, reject bulk swaps"
  - label: secondary [phys]
    value: "A · E2 · [PHYS] (N=1,613)"
    dim: "WISE x Gaia DR4: W3 -0.0972 mag (z=-27.12), W4 -0.0741 (z=-23.30), W3-W4 -0.0231 (-10.68), 100 dln S +0.95% (+10.09); 814 disjoint z=-13.6"
  - label: controls
    value: "W1 +0.07 · Low-Proj -0.03"
    dim: "Matched W1 (N=224 +0.07; common N=154 -0.36 vs W3 -12.08), 0/10,000 global & 192-stratum shuffles, disjoint single-side N=14,448 z=+8.02"
  - label: astra r5 seal
    value: "CERTIFIED (27/27 · 16/16)"
    dim: "5-round GPT-6.3 Astra (max) audit: 2x cold pinned runs (54/54 byte-identical, 0 B stderr), 16/16 built-in & 14/14 independent tamper rejections"
---

## Executive Summary

- **For astronomers:** Auditing paired cryogenic main-belt asteroid fits distributed in **NASA/IPAC IRSA `NEOWISE V2.0` (`neowisesbpropv2`)** against dated **WISE All-Sky** single exposures (`allsky_4band_p1ba_mch`) and **MPC `C51`** astrometry reveals a substantial epoch-to-fit association inconsistency upstream of Ilpo Vaatainen's (2026) extraction (`Primary: S · E2 · [INFRA]`). Separating four distinct diagnostics: (a) conditional frame-count discordance (`|dN| >= 4`) is **`124/330 = 37.58%`** (Wilson 95% CI `32.52-42.92%`, rising from `1/37 = 2.70%` for `num < 2,000` to `39/70 = 55.71%` for `num >= 50,000`; conditional fraction, not a catalog-wide census); (b) holding Vaatainen's beaming-parameter (`eta`) outcome and estimator fixed across all `1,435` strict IRSA V2.0 pairs (`z = -1.432`), diagnostically reversing `391` of `980` V2-separated pairs shifts `z` to **`-7.930`** (`-1.523 -> -10.190` on those `980`), replicated out-of-sample across `3,641` non-Vaatainen IRSA V2.0 pairs (**`292/652 = 44.79%`** W3, **`303/660 = 45.91%`** W4, **`443/486 = 91.15%`** count-vs-model agreement, noting `22/261` count-agreement controls still favor reversal photometrically); (c) measuring raw WISE All-Sky photometry directly on Vaatainen's `1,328` D&H pairs gives a distinct new observable (`W3 -0.1197 mag z = -25.60`, `W4 z = -22.11`, `100 dln S +1.185% z = +11.91`); and (d) users deriving geometry-dependent physics should **quarantine ambiguous paired `NEOWISE V2.0` dates or verify against single exposures and reject bulk automated swapping**. Independently, signing opposite-side raw WISE All-Sky photometry by **ESA Gaia DR4 `SsoSource`** spin across **`N = 1,613`** numbered asteroids (`1,604` JPL `MBA/IMB/OMB` + `9` other classes) yields a brighter, bluer afternoon: **`W3 = -0.0972 +/- 0.0036 mag (z = -27.12)`**, **`W4 = -0.0741 +/- 0.0032 mag (z = -23.30)`**, **`W3 - W4 = -0.0231 +/- 0.0022 mag (z = -10.68)`**, and **`100 dln S = +0.950 +/- 0.094% (z = +10.09)`** (`Secondary: A · E2 · [PHYS]`), surviving `814` swap-audit-excluded pairs (`W3 z = -13.60`), matched W1 reflected-light control (`N = 224: z = +0.07`; common 4-band `N = 154: W1 z = -0.36` vs `W3 z = -12.08`), low-projection control (`N = 123: W3 z = -0.03`), `0/10,000` global and `192`-stratum time-stratified shuffles, and a disjoint `N = 14,448` single-side `100 dE` scan/spin contrast (`z = +8.02`). Independently audited across 5 rounds and certified by **`GPT-6.3 Astra (max)` R5 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Rotating asteroids absorb sunlight on their morning side and stay warmer on their afternoon side, just like Earth's afternoon heat. When we compared two-visit thermal fits in NASA's widely used `NEOWISE V2.0` asteroid catalog against the raw dated WISE spacecraft frames and Minor Planet Center observations, we discovered that in a large fraction of paired entries (`37.6%` in our initial selection and `44.8%` in an independent holdout of `3,641` other asteroids), the two visit dates and thermal fits are mismatched with the underlying dated frames. Researchers should check or quarantine ambiguous paired dates rather than blindly swapping them. Measuring the raw dated WISE frames directly alongside Gaia DR4 asteroid spin directions across `1,613` asteroids reveals a crisp afternoon thermal excess in infrared bands `W3` and `W4` (`z = -27.1` and `-23.3`) while reflected sunlight (`W1`) stays flat (`z = +0.07`), confirming diurnal heat storage without relying on the affected catalog pairings.

## Key Certified Diagnostics (`GPT-6.3 Astra max` R5)

| Finding / Control | Scale v1.0 Grade | Quantitative Result | Explicit Scope / Caveat |
|---|---|---|---|
| **1. IRSA `NEOWISE V2.0` Epoch Forensics** | **`S · E2 · [INFRA]`** | `124/330 = 37.58%` (`|dN|>=4`, `2.70% -> 55.71%`); OOS `292/652 = 44.79%` W3 (`443/486` count-model agree); fixed-outcome `eta z`: `-1.432 -> -7.930` (`1,435` pairs) | Endorses per-fit verification/quarantine; rejects bulk automated swaps; fit-member lists & production cause unresolved (`<= E1`); direct SBN PDS4 CSV returned HTTP 403 |
| **2. WISE All-Sky x Gaia DR4 Thermal Contrast** | **`A · E2 · [PHYS]`** | `N = 1,613` (`1,604` MBA/IMB/OMB + `9` other): `W3 = -0.0972 mag (z = -27.12)`, `W4 = -0.0741 (-23.30)`, `W3-W4 = -0.0231 (-10.68)`, `100 dln S = +0.950% (+10.09)` | Disjoint `814` swap-excluded `W3 z = -13.60`; Chawla+26 `p>=0.8` (`N=933`) `W3 z = -35.28`; exact `sin\|beta\|` rejected; inertia/roughness/drift withdrawn from E2 |
| **3. Reflected-Light & Geometric Controls** | Supports `A · E2` | `W1` (`N=224`): `+0.0018 +/- 0.0248 mag (z = +0.07)`; common 4-band (`N=154`): `W1 -0.36` vs `W3 -12.08`; low-proj `0-20 deg` (`N=123`): `-0.03`; slow `>300 h` (`N=181`): `-1.34` | `0/10,000` global & `192`-stratum time-stratified shuffles (`p_MC >= 1/10,001`); disjoint `N=14,448` single-side `100 dE` `z = +8.02` (`+3.75` w/ lon harmonics) |

## Prior Art Credits, Explicit Withdrawals & Reproducibility

- **Credits:** **Ilpo Vaatainen (2026)** (`10.5281/zenodo.23656991` / `10.5281/zenodo.24495908`, *Icarus* `ICARUS-D-26-00687` **in revision**, priority on population test `z = -9.73` & weak two-epoch paired result `z = -1.432`), **E. M. MacLennan & J. P. Emery (2019)** (`arXiv:1811.02849`), **J. Durech & J. Hanus (2026)** (`10.5281/zenodo.22812438`), **Gaia Collaboration / Cellino et al. (2026)** (`arXiv:2612.05482v2`), and **S. H. Chawla (2026)** (`10.5281/zenodo.25573171`).
- **Explicit E2 withdrawals:** Exact `sin|beta|` flux scaling (`W3 chi2 = 21.15/4, p = 2.96e-4`; `W4 p = 6.84e-4`), 100% thermal purity, strict bin-by-bin monotonicity, quantitative smooth-sphere thermal inertias (`36.2 / 56.4 SI` retained strictly as illustrative periodic Fourier diagnostics), surface-roughness attribution, and Yarkovsky orbital drift measurements.
- **Permanent Zenodo Archive (`v1.0.0`, `27`-payload sealed `bundle_p2_v5/` + verbatim `ASTRA_AUDIT_R1-R5.md`):** [10.5281/zenodo.25623660](https://doi.org/10.5281/zenodo.25623660)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `8e47a0277851f79cbad8ef4880ba213b1d615bb7d99ed49f6593d70f731600cb`):** [https://github.com/Belzedar94/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/releases/tag/v1.0.0](https://github.com/Belzedar94/neowise-v2-epoch-association-forensics-and-gaia-dr4-asteroid-thermal-contrast/releases/tag/v1.0.0)
