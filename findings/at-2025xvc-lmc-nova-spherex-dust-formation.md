---
id: at-2025xvc-lmc-nova-spherex-dust-formation
name: "AT 2025xvc (LMCN 2025-09a): Multi-Epoch NASA SPHEREx Infrared Dust Formation Record in the Large Magellanic Cloud"
short_description: "AT 2025xvc (LMCN 2025-09a): NASA SPHEREx dust onset (+65 d), 209 mJy peak, delayed 1.23 um drop & hotter colour (S . E2)"
subtitle: "S . E2 . [PHYS] (0 -> ~209 mJy at 4.34 um, onset +65 d, delayed ~2-3.5x 1.23 um drop, hotter post-gap colour) | Certified"
claim: "Using multi-epoch 0.75-5.05 um NASA SPHEREx (DR1+QR3) embedded-EPSF PSF spectrophotometry (449 measured frames from 469 frozen cutouts out of 9,120 archival exposures spanning MJD 60789.8-61366.9 with disclosed coverage gaps) anchored to our Priority Lock #65 TESS 200-second pre-breakout timestamp (MJD 60933.79823, doi:10.5281/zenodo.25846183), we track dust formation around classical Fe II nova AT 2025xvc (LMCN 2025-09a) in the Large Magellanic Cloud (d = 49.59 +/- 0.54 kpc). From no visible 4 um emission prior to eruption (-15.0 uJy bundle / -24.6 uJy independent Opus R2 check), dust emission turns on around day +65 (+65.47 d bundle / +65.21 d Opus; 95% bootstrap range +57.4 to +66.9 d), surges to ~209 mJy (+208.82 +/- 7.1 mJy empirical 3.38% plateau scatter; +/- 0.85 mJy / 244.5 sigma photon noise only; 209.9 mJy Opus; clean peak frame on day +110.76 at 4.339 um; 2D localization 0.19 arcsec; peak blackbody model integral 7,750 L_sun in 1.5-5.0 um and 13,846 L_sun extrapolated 0.4-60 um, R_bb = 25.1 AU). Near-infrared 1.23 um light remains on the pre-dip fade through days +76 to +77 while 4 um dust reaches ~82 mJy, then drops by an extra ~2 to 3.5 times (3.1-3.5x vs power-law fade; 1.8-2.2x vs exponential on a fair pre-dip fit) starting roughly two weeks after dust onset. Across the +130.9 to +165.3 d gap, both multi-band blackbody colour temperature (853 -> 974 K) and single-detector D5 spectral slope (2.13 -> 0.80 bundle; 2.36 -> 0.76 +/- 0.07 over 7 frames in Opus R2) shift to a hotter colour. Presence of Br-alpha (days +45 and +73; not detected at peak), O I 1.129 um (days +98 and +115, 4 on-line frames), and Pa-beta (days +92 to +110, 3 frames) is included inside S . E2, while O I on days +73/+76 and single-frame Pa-alpha 1.875 um (~1.5-1.7x on day +196) are scoped to B . E1; grain composition and late temperature trend (+350 to +434 d) are not measured. Audited by Claude Opus 5.6 (xhigh) R1-R2 -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (25/25 isolated tamper PASS, 12/12 bit-exact cold replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: nova-infrared-dust-formation
uat:
  - "Classical novae"
  - "Circumstellar dust"
  - "Large Magellanic Cloud"
  - "Infrared photometry"
  - "Time domain astronomy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/at-2025xvc-lmc-nova-spherex-dust-formation"
coords:
  ra_deg: 85.526933
  dec_deg: -67.018517
identifiers:
  - "AT 2025xvc"
  - "LMCN 2025-09a"
  - "GOTO25hfy"
images:
  figure: findings/assets/at-2025xvc-lmc-nova-spherex-dust-formation/fig1_at2025xvc_multiband_lightcurve_and_dust_onset.webp
  crosshair: false
  scale_label: "AT 2025xvc (LMCN 2025-09a): Multi-Epoch NASA SPHEREx Dust Formation Record in the LMC"
  cutout_label: "Multi-Band Light Curve & Dust Onset, Dust SED & Hotter Post-Gap Colour, Date-Matched Lines & 2D Stamps, and PSF/Flag Controls"
  cutouts:
    - src: findings/assets/at-2025xvc-lmc-nova-spherex-dust-formation/fig1_at2025xvc_multiband_lightcurve_and_dust_onset.webp
      label: "Fig 1: Multi-epoch SPHEREx light curve (449 measured frames), dust onset near day +65 (95% CI +57.4..+66.9 d), ~209 mJy peak, and delayed ~2-3.5x drop at 1.23 um (points <80 uJy clipped in panel A, Erratum #9)"
    - src: findings/assets/at-2025xvc-lmc-nova-spherex-dust-formation/fig2_at2025xvc_dust_sed_colour_evolution_and_radius.webp
      label: "Fig 2: Time-evolving dust SEDs (853 -> 974 K hotter colour after the +131..+165 d gap) and D5-internal slope shift (2.13 -> 0.76 over 7 frames; grain composition unconstrained below 5.05 um)"
    - src: findings/assets/at-2025xvc-lmc-nova-spherex-dust-formation/fig3_at2025xvc_date_matched_lines_and_2d_stamps.webp
      label: "Fig 3: Date-matched Br-alpha, O I, Pa-beta and 2D D5 localization (0.19 arcsec; see Erratum #1-#4: Pa-alpha on day +196 is a B . E1 ~1.5-1.7x single-frame candidate, not 2.63x)"
    - src: findings/assets/at-2025xvc-lmc-nova-spherex-dust-formation/fig4_at2025xvc_psf_cog_flags_and_forensic_controls.webp
      label: "Fig 4: Embedded-EPSF PSF photometry self-tests (0.81% masked-core recovery), core flag audit (5/41 bright frames flagged, peak clean), and 10 AllWISE static control stars"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (Dust Record)"
    dim: "Claude Opus 5.6 (xhigh) R1-R2 OPUS_CERTIFIED_P2_EUREKA; O I +73/+76 & Pa-alpha +196 scoped B . E1"
  - label: dust onset & peak
    value: "Onset ~+65 d -> ~209 mJy (day +111)"
    dim: "95% CI +57.4..+66.9 d; +208.8 +/- 7.1 mJy empirical scatter (209.9 mJy Opus); 0 pre-eruption 4 um light"
  - label: delayed NIR dip & colour
    value: "~2-3.5x 1.23 um drop; 853 -> 974 K"
    dim: "Dip starts ~2 wk after dust onset; D5-internal slope shifts 2.13 -> 0.76 +/- 0.07 (7 frames) after gap"
  - label: optical anchor & custody
    value: "TESS Lock #65; 25/25 Tamper PASS"
    dim: "Anchored to MJD 60933.79823 (doi:10.5281/zenodo.25846183); 12/12 bit-exact replay; dated ERRATUM_2027-01-01.md"
---

## Executive Summary

- **For astronomers:** Anchored to our Priority Lock `#65` TESS 200-second optical pre-breakout timestamp (`MJD 60933.79823`, [doi:10.5281/zenodo.25846183](https://doi.org/10.5281/zenodo.25846183)), we analyze `449` measured multi-epoch NASA SPHEREx (`DR1+QR3`) frames (`469` frozen cutouts out of `9,120` archival exposures spanning `MJD 60789.8-61366.9` with disclosed coverage gaps; `20` cutouts excluded for core `HALO` flag or edge proximity) of classical `Fe II` Large Magellanic Cloud nova **`AT 2025xvc` (`LMCN 2025-09a`)** (`d = 49.59 +/- 0.54 kpc`), using native-pixel PSF fitting with each cutout's embedded NASA `EPSF (ov=5)` HDU:
  1. **Zero Pre-Eruption `4 um` Light to `~209 mJy` Peak (`S . E2 . [PHYS]`):** From a quiescent `D5` null (`-15.0 uJy` bundle / `-24.6 uJy` Opus R2), mid-infrared dust emission turns on near **`t_cond = +65.5 d`** (`+65.21 d` Opus; 95% bootstrap range **`+57.4` to `+66.9 d`**) and rises to **`+208.82 +/- 7.1 mJy`** (empirical `3.38%` plateau scatter; `+/- 0.85 mJy` / `244.5 sigma` photon noise only; `209.9 mJy` Opus R2) at `4.339 um` on day `+110.76` (clean peak frame with zero saturation flags; 2D localization `0.19"` / `0.14"` Opus; masked-brightest-pixel PSF test recovers flux within `0.81%`, and `-1.20%` median / `-3.05%` worst across `30` clean `D5` frames in Opus R2). Peak blackbody model integral reaches `7,750 L_sun` (`1.5-5.0 um`; `13,846 L_sun` extrapolated `0.4-60 um`), effective blackbody radius `R_bb = 25.1 AU` (`18.2%` of Shafter `893 km/s` ejecta area).
  2. **Delayed `~2` to `3.5` Times Near-IR Drop (`1.23 um`):** Fitting strictly on pre-dip `D2 (1.23 um)` frames up to day `+57` (per `ERRATUM_2027-01-01.md` #7), `1.23 um` light stays on the normal nova fade through days `+76` to `+77` (`0.92-1.03x` of power-law expectation) while `4 um` dust climbs to `~82 mJy`, before dropping by an extra **about `2` to `3.5` times** (`3.1-3.5x` vs power-law fade; `1.8-2.2x` vs exponential) starting roughly two weeks after dust onset.
  3. **Hotter Colour Shift After the Post-Peak Gap & Open Mineralogy:** Across the `+130.9` to `+165.3 d` gap (`D1/D4` archive gap `+96.9..+369.9 d`; `D3/D6` gap `-62.6..+179.5 d`, per Erratum #5), both multi-band blackbody colour temperature (**`853 +/- 6 K` -> `974 +/- 5 K`**; Opus R2 `858 -> 974 K`) and single-detector `D5` spectral slope (**`2.13 +/- 0.20` -> `0.80 +/- 0.11`**, Opus R2 `2.36 -> 0.76 +/- 0.07` over `7` frames) shift to a hotter colour. Grain composition (silicate vs amorphous carbon, noting SPHEREx ends at `5.05 um`) and late dust temperature trend (`+350..+434 d`, `1,016 +/- 62 K`) are not measured.
  4. **Emission Lines (`ERRATUM_2027-01-01.md` #1-#4):** Certified presence inside `S . E2`: `Br-alpha 4.052 um` on days `+45` (`3.9-4.2x`) and `+73` (`~1.75x`; not detected at day `+110` peak), `O I 1.129 um` on days `+98` and `+115` (`4.0-4.7x`, `4` on-line frames), and `Pa-beta 1.282 um` on days `+92..+110` (`1.8-2.2x`, `n=3`). Scoped to **`B . E1`**: `O I` on days `+73/+76` and single-frame `Pa-alpha 1.875 um` candidate on day `+196` (`~1.5-1.7x`, replacing sealed `2.63x`; single line-free control frames span `0.65x` to `1.35x`).
- **Plain-language summary:** NASA's SPHEREx space telescope watched dust form around a nova (`AT 2025xvc` / `LMCN 2025-09a`) in the Large Magellanic Cloud, anchored to the exact start of the eruption we measured in TESS 200-second data. At `4.3 um`, the nova went from nothing visible before the eruption to about `209 mJy` on day `111` after dust switched on around day `65`. Near-infrared `1.23 um` light faded by about `2` to `3.5` times roughly two weeks after the dust began to glow, and after a month-long observing gap the dust glow shifted to a hotter colour (`853 -> 974 K`).

## Certified Metrics (`bundle_p2_v2` + `ERRATUM_2027-01-01.md`)

| Measurement | Sealed `bundle_p2_v2` | Opus R2 Independent Check | Certified Scope |
|---|---|---|---|
| **Pre-eruption `D5` (`4 um`)** | `-15.0 uJy` (median) | `-24.6 uJy` (mean `-10.2 +/- 18.4`) | **`S . E2 . [PHYS]`** |
| **Dust Onset `t_cond`** | `+65.47 d` (`95%` CI `+57.4..+66.9 d`) | `+65.21 d` | **`S . E2 . [PHYS]`** |
| **Infrared Dust Peak (`4.339 um`, day `+111`)** | `+208.82 +/- 7.1 mJy` (emp.; `+/-0.85` photon only) | `209.9 mJy` (`0.14"` offset) | **`S . E2 . [PHYS]`** |
| **Delayed `1.23 um` Drop (~2 wk post-onset)** | `3.23x` PL / `2.64x` exp | **`~2` to `3.5` times** (`3.1-3.5x` PL / `1.8-2.2x` exp, Erratum #7) | **`S . E2 . [PHYS]`** |
| **Post-Gap Hotter Colour (`+131..+165 d`)** | `853 -> 974 K`; `D5` `beta = 2.13 -> 0.80` | `858 -> 974 K`; `D5` `2.36 -> 0.76 +/- 0.07` (`7` frames) | **`S . E2 . [PHYS]`** |
| **Emission Lines & Open Quantities** | `Br-alpha`, `O I`, `Pa-beta` | `O I` `+73/+76` & `Pa-alpha` `+196` (`~1.5-1.7x`, Erratum #1) -> `B . E1` | Grain type & late T not measured |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Art:** NASA SPHEREx (`DR1+QR3`, IRSA); Banerjee et al. (`ATel #18127`, 29 Oct 2026: SPHEREx dust detection in Galactic nova `V572 Vel`); `ATel #17601`; O'Neill et al. / GOTO (`ATel #17400`); SAAO (`2025TNSCR4516`); Shafter (2026, `arXiv:2607.23849`); `arXiv:2602.07129`; `arXiv:2603.12991`; `arXiv:2508.13851`; `arXiv:1903.09232`; and our optical pre-breakout Priority Lock `#65` ([doi:10.5281/zenodo.25846183](https://doi.org/10.5281/zenodo.25846183)).
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all 9 Opus R2 Section 5 clarifications.
- **Permanent Zenodo Archive (`v1.0.0`, 6 ZIP parts = `1.76 GB`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-01.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25862234](https://doi.org/10.5281/zenodo.25862234)
- **Reproducible GitHub Release (`v1.0.0`, all 6 ZIP parts attached, `MANIFEST_SHA256.json` `9cc889c93d891d918fb23bd2060c9cc12df3b575553f5b725d1ced099b3feed1`):** [https://github.com/Belzedar94/at-2025xvc-lmc-nova-spherex-dust-formation/releases/tag/v1.0.0](https://github.com/Belzedar94/at-2025xvc-lmc-nova-spherex-dust-formation/releases/tag/v1.0.0)
