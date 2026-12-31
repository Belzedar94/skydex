---
id: tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout
name: "TESS 200s Pre-Breakout Light Curves & Rise Reversals of LMCN 2025-09a and Nova Candidate LMCN 2025-03a"
short_description: "TESS 200s pre-breakout light curves & rise reversals of LMCN 2025-09a and nova candidate LMCN 2025-03a (A.E2)"
subtitle: "A . E2 . [PHYS] (First two catalogued MC novae caught pre-breakout at 200s; slope-change stall proof 12.7x; Be-star PRF cand S.E1) | Certified"
claim: "TESS watched two eruptions toward the Large Magellanic Cloud at 200 s cadence from before breakout, one confirmed Fe II nova (LMCN 2025-09a / AT 2025xvc / GOTO25hfy; RA 85.526933, Dec -67.018517; Fe II per Shafter 2026 Sec 2.1.66 & Table 2, optical Nova in TNS 2025TNSCR4516 SAAO 1.9 m, ATel 17400) and one nova candidate (LMCN 2025-03a / AT 2025ggn / ASASSN-25ax; RA 75.904417, Dec -69.402450; listed as a questionable nova and peculiar transient source by Shafter 2026 Table 1 & Sec 2.1.65 with no TNS classification, nova identity E1), and both rises stalled or reversed on the way up. These are the first two catalogued Magellanic Cloud novae observed by TESS from before eruption at 200 s cadence, to our knowledge (explicitly crediting Izzo et al. 2022 arXiv:2112.11859 for 30-min Sector 13 SMCN 2019-07a / AT 2019kli, and noting unconfirmed SMC candidates AT 2025yid and AT 2026ably plus untested M31 novae in S57/S84). LMCN 2025-03a breaks out at BJD_TDB 2460733.47078 (+/- 4.8 min), about 3.0 to 4.0 d before first ASAS-SN data (2025-03-02) and 31 d before reported discovery (2025-03-30), showing three 1 h rise reversals (-8.4% 11 h, -27.4% 22 h, -3.9% 6 h) and a 200 s peak T = 10.00 +/- 0.03 (11-star Gaia DR4 ZP = 20.542). LMCN 2025-09a breaks out at BJD_TDB 2460934.29823 (+/- 34 min), about 11 h before first ASAS-SN forced detection (2025-09-16 06:07 UTC) and about 45 h before GOTO discovery, showing a rise stall (-2.0% to -2.9%, 7 to 9 h) proven on the 25x25 plane-background cutout by a slope change of 708 vs max control 56 e-/s/d (12.7x across 360 overlapping ap3 controls; 803 vs 75, 10.7x in ap5; no overlapping-aperture p-value claimed), two additional reversals (-2.97%, -1.60%), and rapid intra-day dips (-42.5%, -27.3%). Separate E1 candidates: Gaia-tied official TESS PRF astrometry across all 7 S89 fits places LMCN 2025-03a 0.18 to 2.71 arcsec from Be star Gaia DR4 4655233276010276224 vs 2.93 to 4.63 arcsec from TNS (S . E1, >2 arcsec systematic frame drift noted, S90 inconclusive; S97 GOTO positive control 0.16 to 0.61 arcsec), and a post-hoc ~3.04 +/- 0.43 d 10-flare train (A . E1). Independently audited across 4 rounds by Claude Opus 5.6 (xhigh) R1-R4 -> A . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (16/16 byte-identical dual cold replays)."
claim_type: detection
status: candidate
known_host: true
kind: nova-pre-discovery-lightcurve
uat:
  - "Classical novae"
  - "Large Magellanic Cloud"
  - "Time domain astronomy"
  - "Light curves"
  - "Transient sources"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-31"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout"
coords:
  ra_deg: 85.526933
  dec_deg: -67.018517
identifiers:
  - "LMCN 2025-09a"
  - "AT 2025xvc"
  - "LMCN 2025-03a"
  - "AT 2025ggn"
  - "Gaia DR4 4655233276010276224"
images:
  figure: findings/assets/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/fig2_200s_breakouts_and_reversals.webp
  crosshair: false
  scale_label: "TESS 200s Pre-Breakout Photometry, Rise Reversals, Gaia-Tied PRF Astrometry & Controls for LMCN 2025-03a and LMCN 2025-09a"
  cutout_label: "Multi-Sector TESS Light Curves, 200s Breakouts & Rise Reversals, PRF Astrometry & Slope-Change Controls, and MMRD / Precursor Limits"
  cutouts:
    - src: findings/assets/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/fig1_twin_lmc_novae_overview.webp
      label: "Fig 1: Full multi-sector 200 s TESS light curves of nova candidate LMCN 2025-03a (S89-S90, 10-flare train) and confirmed Fe II nova LMCN 2025-09a (S96-S97, rapid intra-day dips)"
    - src: findings/assets/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/fig2_200s_breakouts_and_reversals.webp
      label: "Fig 2: Pre-breakout 200 s rises and 1 h reversals for both eruptions (LMCN 2025-03a -8.4%, -27.4%, -3.9%; LMCN 2025-09a stall +693 to -15 e-/s/d)"
    - src: findings/assets/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/fig3_prf_astrometry_and_controls.webp
      label: "Fig 3: Official MAST TESS PRF astrometry (all 7 S89 fits 0.18-2.71 arcsec to Be star vs 2.93-4.63 arcsec to TNS; S97 GOTO positive control 0.16-0.61 arcsec), 25x25 slope-change contrast (708 vs 56 e-/s/d), and S97 gap-broken rapid dips"
    - src: findings/assets/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/fig4_mmrd_rednoise_and_limits.webp
      label: "Fig 4: V-band MMRD reference comparison (marking Shafter t2 = 56 d vs TESS >34.9 d), 0.5-48 c/d OU/AR(1) periodograms, and 90% raw-pixel precursor upper limits"
summary_rows:
  - label: certified grade
    value: "A . E2 . [PHYS] (R4 Certified)"
    dim: "Primary 200s light curves at A . E2; LMCN 2025-03a nova identity E1; Be-star PRF cand S . E1; flares A . E1"
  - label: pre-breakout leads
    value: "3-4 d & ~11 h before ASAS-SN"
    dim: "LMCN 2025-03a 31 d before discovery (BJD 2460733.471); LMCN 2025-09a ~45 h before GOTO (2460934.298)"
  - label: rise reversals & stall
    value: "-27.4% (22h) & 12.7x slope drop"
    dim: "3 reversals in each rise; LMCN 2025-09a 25x25 slope change 708 vs max ctrl 56 e-/s/d (ap3, no p-value)"
  - label: be-star & replay
    value: "0.18-2.71 vs 2.93-4.63 arcsec (7/7)"
    dim: "Gaia-tied PRF nearer Be star in 7/7 S89 fits (S.E1, >2 arcsec drift); 22-nova census; 16/16 dual cold replays"
---

## Executive Summary

- **For astronomers:** **TESS watched two eruptions toward the Large Magellanic Cloud at 200 s cadence from before breakout, one confirmed nova and one nova candidate, and both rises stalled or reversed on the way up.** Across our live-verified 22-nova 2018-2026 Magellanic Cloud census (`18` LMC + `4` SMC, `18/22` with position-verified TNS names), **`LMCN 2025-03a` (`AT 2025ggn / ASASSN-25ax`, nova candidate)** and **`LMCN 2025-09a` (`AT 2025xvc / GOTO25hfy`, confirmed Fe II nova)** are the **first two catalogued Magellanic Cloud novae observed by TESS from before eruption at 200 s cadence, to our knowledge** (explicitly crediting Izzo et al. 2022 `arXiv:2112.11859` for 30-min Sector 13 photometry of `SMCN 2019-07a / AT 2019kli`, and noting unconfirmed SMC candidates `AT 2025yid` and `AT 2026ably` plus untested faint M31 novae in 200 s Sectors 57 and 84). Using `>= 10` strictly non-variable Gaia DR4 calibrators per sector (`ZP = 20.542-20.586`) and Horizons `ICRF/SSB` barycentric corrections (`S89 +17.05 s`, `S90 +28.32 s`, `S96 -26.09 s`, `S97 -40.92 s`, `0/0` `SB_Ident` solar-system interlopers):
  1. **`LMCN 2025-03a` (`RA 75.904417, Dec -69.402450`, S89-S90; listed as a `"questionable nova"` / `"peculiar transient source"` by Shafter 2026 Table 1 & Sec 2.1.65, no TNS classification; nova identity stays `E1`):** Breaks out at `BJD_TDB 2460733.47078` (`2025-02-26 23:16:46 UTC`, `+/- 4.8 min`), **about `3.0 to 4.0 d` before first ASAS-SN data (`2025-03-02`), `31 d` before reported discovery (`2025-03-30`)** (crediting ASAS-SN and TNS `2025TNSTR1204`). Its rise exhibits 3 reversals in 1 h `ap5` medians (`-8.4%` `11 h`, **`-27.4%` `22 h`**, `-3.9%` `6 h`), peaking at `T = 10.00 +/- 0.03` (`200 s`; `10.01` `1 h`, `10.09` `6 h`, `10.39` `1 d`; `M_T = -8.63`), with `t_2 = 12.6-15.6 d` and `t_3 = 20.4-28.1 d` stitch brackets.
  2. **`LMCN 2025-09a` (`RA 85.526933, Dec -67.018517`, S96-S97; confirmed Fe II nova per Shafter 2026 Sec 2.1.66 & Table 2, optical `"Nova"` in TNS `2025TNSCR4516` SAAO 1.9 m, `ATel 17400`):** Breaks out at `BJD_TDB 2460934.29823` (`2025-09-15 19:08:17 UTC`, `+/- 34 min`), **about `11 h` before first ASAS-SN forced detection (`2025-09-16 06:07 UTC`), about `45 h` before GOTO discovery**. Its rise stalls (`-2.0% to -2.9%`, `7 to 9 h`, plus `-2.97%` and `-1.60%` reversals); on the `25x25` plane-background cutout, the **slope changes from `+693` to `-15 e-/s/d` (`708` vs max control `56 e-/s/d`, `12.7x` in `ap3`; `803` vs `75`, `10.7x` in `ap5`; no overlapping-aperture p-value claimed)**, alongside a missed first peak (`+4.2 d`, `T = 11.53`), rapid intra-day dips (`-42.5%` adjacent to the S97 gap and `-27.3%`), and primary peak (`T = 11.34`, `M_T = -7.30`).
  3. **Separate `E1` Candidates:** Gaia-tied official MAST TESS PRF astrometry across all 7 S89 fits lands `0.18-2.71"` from catalogued Be star `Gaia DR4 4655233276010276224` vs `2.93-4.63"` from TNS (`S . E1`, `7/7` nearer Be star, `>2"` time drift away from TNS, S90 inconclusive; S97 GOTO positive control `0.16-0.61"`), and `10` flares (`8` post-peak spaced `3.04 +/- 0.43 d`) form a post-hoc `A . E1` flare train. Audited across 4 rounds by `Claude Opus 5.6 (xhigh)` R1-R4 -> **`A . E2 . [PHYS]`**, **`VERDICT: OPUS_CERTIFIED_P2_EUREKA`** (`bundle_p2_v4/`, `16/16` byte-identical dual cold replays).
- **Plain-language summary:** Most exploding stars in neighboring galaxies are only spotted from the ground days after they flare up. Digging through NASA TESS's continuous 200-second space-camera archive (part of the pre-discovery fossil-record hunt), we caught two dramatic eruptions toward the Large Magellanic Cloud from before their very first flash: confirmed classical nova **`LMCN 2025-09a`** (caught ~11 hours before the first ground detection and ~45 hours before discovery) and nova candidate **`LMCN 2025-03a`** (caught 3 to 4 days before the first ground data and 31 days before its discovery report). Instead of climbing smoothly, both eruptions paused and dipped repeatedly on the way up, and precision star-position fitting flags `LMCN 2025-03a` as a strong candidate for a rare nova erupting inside a massive Be-star binary pending a spectrum.

## Certified Pre-Breakout & Rise-Reversal Summary (`bundle_p2_v4`)

| Target | Classification & Scope | Breakout (`BJD_TDB`) & Ground Lead | Rise Reversals / Stall Proof | Separate `E1` Notes |
|---|---|---|---|---|
| **`LMCN 2025-09a` (`AT 2025xvc`)** | Confirmed Fe II nova (Shafter 2026; TNS `2025TNSCR4516`) -> **`A . E2 . [PHYS]`** | `2460934.29823` (`+/- 34 min`); `~11 h` pre-ASAS-SN, `~45 h` pre-GOTO | Stall `-2.0% to -2.9%` (`7-9 h`), slope change **`708 vs 56 e-/s/d` (`12.7x` `ap3`)**; 2 more reversals + rapid dips (`-42.5%`, `-27.3%`) | Positive-control PRF `0.16-0.61"` from GOTO (`6/6` epochs) |
| **`LMCN 2025-03a` (`AT 2025ggn`)** | Nova candidate (Shafter 2026 `"questionable nova"`, no spectrum) -> light curve **`A . E2`**, nova identity **`E1`** | `2460733.47078` (`+/- 4.8 min`); `3-4 d` pre-ASAS-SN (`2025-03-02`), `31 d` pre-report | 3 reversals: `-8.4%` (`11 h`), **`-27.4%` (`22 h`)**, `-3.9%` (`6 h`); peak `T = 10.00` (`200 s`) | Be-star PRF cand `0.18-2.71"` vs `2.93-4.63"` TNS (`S . E1`, `7/7`, `>2"` drift); ~3.04 d flare train (`A . E1`) |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** NASA TESS SPOC; ASAS-SN (`2025TNSTR1204`); GOTO / O'Neill et al. (`ATel 17400`); SAAO (`2025TNSCR4516`); ATLAS / BHTOM; Shafter (2026 `ApJS 286, 31`, `arXiv:2607.23849`, `arXiv:2611.11664`); Izzo et al. (2022 `arXiv:2112.11859`); Sokolovsky+2023/2026; Eyres+2017; Schaefer+2025.
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v4/` + verbatim R1-R4 audits):** [10.5281/zenodo.25846183](https://doi.org/10.5281/zenodo.25846183)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `44c8945b4997b7918127c4602c31154145fd5a0c09f47cf0bd03ea3759dea798`):** [https://github.com/Belzedar94/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/releases/tag/v1.0.0](https://github.com/Belzedar94/tess-200s-lmc-novae-2025-03a-2025-09a-prebreakout/releases/tag/v1.0.0)
