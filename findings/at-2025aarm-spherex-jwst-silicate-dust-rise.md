---
id: at-2025aarm-spherex-jwst-silicate-dust-rise
name: "AT 2025aarm (TDE 2025aarm): NASA SPHEREx 5.21x 4.0 um Infrared Rise & Feb 2026 JWST PID 12470 271 K Optically-Thin Amorphous Silicate Emission"
short_description: "AT 2025aarm: 5.21x SPHEREx 4 um rise (Feb-Oct 2026) & JWST PID 12470 271 K optically-thin silicate (S . E2)"
subtitle: "S . E2 . [PHYS] (5.21x SPHEREx 4 um rise to 3.02e42 erg/s; Feb JWST 271 K Draine silicate Delta BIC=+578) | 3-Round Certified"
claim: "Delimited measurement in tidal disruption event AT 2025aarm (LEDA 3681212, z = 0.01368, d = 59.0 +/- 4.2 Mpc): across 407 frozen native NASA SPHEREx DR1+QR3 L2 cutouts (405 measured, 402 entering 12-bin 0.75-5.05 um spectra), host-subtracted 4.0 um flux rises 5.21x from +2,070.4 +/- 108.3 uJy in Epoch 1 (Feb 2026, +142.0 d) to +10,793.7 +/- 135.0 uJy in Epoch 2 (Aug-Oct 2026, +329.7 d; reaching +11,391.9 +/- 292.9 uJy, +38.9 sigma in D6b) and is still actively brightening inside Epoch 2 (+0.67 +/- 0.14 %/day in D6, 4.8 sigma, resting primarily on the two frames of the final MJD 61317.5 visit at +13.94 mJy: 4.2 sigma in bundle table / ~5 sigma referee photometry, shuffle p ~ 0.0003). Strictly integrated over observed 1.6-5.0 um, hot ~1,052 K blackbody luminosity rises 4.80x from 6.28e41 to 3.02e42 erg/s (extrapolated 0.4-60 um total BB 9.44e41 to 4.73e42 erg/s), exceeding Feb 2026 combined observed SPHEREx+JWST 1.6-20.5 um dust luminosity (1.16e42 erg/s) by >= 2.59x with 0.65 mJy starlight removed (2.48x without), exceeding soft X-rays by 6.0x (9.5x extrapolated), and consistent with an optical/UV echo (6.6-9.7% cross-epoch peak luminosity ratio; not claiming a proven echo). Independently, public Feb 12, 2026 (+134.6 d) JWST DDT PID 12470 MIRI MRS spectra (PI Jean Somalwar, co-PI Erica Hammerstein; 60 line-masked bins) resolve a distinct cool optically-thin Draine (2003) amorphous silicate component at T_sil = 271.0 +/- 4.5 K (grain-size range 271.0-281.9 K), decisively beating globally grid-converged two featureless blackbodies (chi2 = 256.11 vs 2,900.05; Delta BIC = +578.1 scaled / +2,643.9 raw; +582.1 with ch3-long/ch4-short step), three blackbodies (2,531.98), and Draine graphite (2,763.78); no > 5 um Epoch 2 spectrum exists, so Epoch 2 silicate content is unmeasured. Nearly simultaneous SPHEREx E1 and JWST MIRI fluxes lie 7x-11x below the tentative 560 K Keck/NIRES component in arXiv:2612.02412 (exact 14.6 / 25.75 / 47.8 mJy at 4.0 / 4.88 / 10.0 um). Audited across R1-R3 by Claude Opus 5.6 (xhigh) -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (22/22 tamper PASS, 15/15 bit-exact replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v3; no claim to be first)."
claim_type: detection
status: confirmed
known_host: true
kind: tde-midir-dust-spectroscopy
uat:
  - "Tidal disruption"
  - "Infrared spectroscopy"
  - "Silicate dust"
  - "James Webb Space Telescope"
  - "Time domain astronomy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/at-2025aarm-spherex-jwst-silicate-dust-rise"
coords:
  ra_deg: 68.051625
  dec_deg: -5.377661
identifiers:
  - "AT 2025aarm"
  - "TDE 2025aarm"
  - "LEDA 3681212"
  - "WISEA J043212.40-052239.7"
  - "JWST PID 12470"
images:
  figure: findings/assets/at-2025aarm-spherex-jwst-silicate-dust-rise/fig1_at2025aarm_multi_epoch_0p75_21um_sed.webp
  crosshair: false
  scale_label: "AT 2025aarm: Multi-Epoch NASA SPHEREx DR1+QR3 5.21x Rise & Feb 2026 JWST PID 12470 Optically-Thin 271 K Silicate Emission"
  cutout_label: "Multi-Epoch 0.75-21 um SED, JWST Silicate vs Rivals, 2D SPHEREx Localization, and Controls / E2 Rise / Energy Budget"
  cutouts:
    - src: findings/assets/at-2025aarm-spherex-jwst-silicate-dust-rise/fig1_at2025aarm_multi_epoch_0p75_21um_sed.webp
      label: "Fig 1: Multi-epoch host-subtracted 0.75-21 um SED showing the 5.21x SPHEREx 4 um rise (E1 -> E2), Feb 2026 JWST MIRI silicate emission, and 7-11x offset below the tentative 560 K Keck/NIRES component (arXiv:2612.02412)"
    - src: findings/assets/at-2025aarm-spherex-jwst-silicate-dust-rise/fig2_jwst_miri_silicate_vs_rivals_and_lines.webp
      label: "Fig 2: Feb 2026 JWST PID 12470 MIRI MRS 271.0 +/- 4.5 K Draine (2003) silicate fit vs globally converged 2-BB (chi2=2,900.1, Delta BIC=+578.1 scaled) and Draine graphite, plus host-caveated narrow MIRI features"
    - src: findings/assets/at-2025aarm-spherex-jwst-silicate-dust-rise/fig3_2d_difference_stamps_and_localization.webp
      label: "Fig 3: 2D SPHEREx E2-E1 difference localization (+16.5 sigma in D6, 0.62 arcsec offset, -0.4 sigma null in D1/D2)"
    - src: findings/assets/at-2025aarm-spherex-jwst-silicate-dust-rise/fig4_forensic_controls_e2_brightening_and_energy.webp
      label: "Fig 4: 10 static field stars, Epoch 2 D6 brightening (+0.67 %/day resting primarily on MJD 61317.5), and strictly observed 1.6-5.0 um luminosity budget (consistent with optical/UV echo)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (3-Round Certified)"
    dim: "Claude Opus 5.6 (xhigh) R1-R3 OPUS_CERTIFIED_P2_EUREKA; delimited SPHEREx+JWST measurement"
  - label: SPHEREx 4 um rise
    value: "5.21x (E1 -> E2, still rising)"
    dim: "1.6-5.0 um L_BB 6.28e41 -> 3.02e42 erg/s (4.80x; >=2.59x Feb 1.6-20.5 um, 2.48x w/o starlight cut)"
  - label: Feb JWST silicate
    value: "T_sil = 271.0 +/- 4.5 K (Draine)"
    dim: "PID 12470 MIRI MRS beats global 2-BB (chi2 256.1 vs 2,900.1, Delta BIC +578.1 scaled); E2 >5 um unmeasured"
  - label: custody & replay
    value: "22/22 tamper & 15/15 exact replay"
    dim: "Unmodified bundle_p2_v3 (1.61 GB complete 6-part archive on Zenodo+GH) + ERRATUM_2027-01-01.md"
---

## Executive Summary

- **For astronomers:** Combining `407` native NASA SPHEREx `DR1+QR3` Level-2 cutouts (`405` measured; `402` entering `12`-bin `0.75-5.05 um` spectra) with public Feb 12, 2026 JWST DDT **`PID 12470`** (**PI: Jean Somalwar; co-PI: Erica Hammerstein**, and full `PID 12470` team) NIRSpec + MIRI MRS spectra of nearby tidal disruption event **`AT 2025aarm`** (`LEDA 3681212`, `z = 0.01368`, `d = 59.0 +/- 4.2 Mpc`), we deliver a three-round Opus-certified delimited measurement (`S . E2 . [PHYS]`):
  1. **`5.21x` Host-Subtracted `4.0 um` Infrared Rise Still Brightening in Epoch 2:** SPHEREx `4.0 um` excess rises `5.21x` from `+2,070.4 +/- 108.3 uJy` (`E1`, Feb 2026, `+142.0 d`) to `+10,793.7 +/- 135.0 uJy` (`E2`, Aug-Oct 2026, `+329.7 d`; `+11,391.9 +/- 292.9 uJy`, `+38.9 sigma` in `D6b`), localized to `0.62"` (`+16.5 sigma` in `D6`, `-0.4 sigma` null in `D1/D2`) and vetted against `10` static AllWISE stars. Inside Epoch 2, `D6` brightens at `+0.67 +/- 0.14 %/day` (`+4.8 sigma`), resting primarily on the two frames of the final `MJD 61317.5` visit (`+13.94 mJy`, `4.2 sigma` in bundle table / `~5 sigma` referee photometry; date-shuffle slope `p ~ 0.0003`, random-pair `p = 0.0022`), while the `19.8"` NW neighbor star stays flat (`-1.8 sigma`).
  2. **Feb 2026 Optically-Thin `271 K` Amorphous Silicate Emission:** On `60` line-masked Feb 2026 JWST MIRI MRS bins, frozen **Draine (2003) astronomical silicate (`a = 0.1 um`)** plus hot featureless continuum (`1,107 K`) isolates cool optically-thin silicate at **`T_sil = 271.0 +/- 4.5 K`** (`271.0-281.9 K` across `a = 0.01-1.0 um`, `chi2 = 256.11`), decisively beating globally grid-converged two blackbodies (`chi2 = 2,900.05` at `628.1 K + 74.4 K`, **`Delta BIC = +578.1` scaled / `+2,643.9` raw**; `+582.1` scaled with the `+12.4%` `ch3-long/ch4-short` stitching step), three blackbodies (`2,531.98`), and Draine graphite (`2,763.78`). Because no Epoch 2 `> 5 um` spectrum exists, Epoch 2 silicate content is unmeasured.
  3. **Band-Limited Energy Budget & Simultaneous Keck/NIRES Comparison:** Strictly observed `1.6-5.0 um` blackbody luminosity rises **`4.80x`** from `6.28e41` to **`3.02e42 erg/s`** (`9.44e41 -> 4.73e42 erg/s` extrapolated `0.4-60 um`), exceeding Feb 2026 observed SPHEREx+JWST `1.6-20.5 um` luminosity (`1.16e42 erg/s`) by **`>= 2.59x`** with `0.65 mJy` starlight subtracted (`2.48x` without), exceeding soft X-rays (`arXiv:2607.09850`) by `6.0x` (`9.5x` extrapolated), and matching `6.6-9.7%` (`10.3-15.2%` extrapolated) of the early optical/UV peak (consistent with an optical/UV echo, without claiming proof). Nearly simultaneous SPHEREx E1 and JWST MIRI lie `7x-11x` below the tentative `560 K` Keck/NIRES component in `arXiv:2612.02412` (`2026-03-06`, `21 d` after JWST, `5 d` after last E1 exposure / `14 d` after E1 median; exact `14.6`, `25.75`, `47.8 mJy` at `4.0`, `4.88`, `10.0 um`).
  4. **Scope & Custody:** Host `LEDA 3681212` carries an AGN-candidate label (`AstroNote 2026-122`), so narrow MIRI features (`[Ne III]`, `[Ne II]`, `[S III]`, `H2`, `11.27 um`; `Pf-alpha` downgraded to `HINT`) are not uniquely attributed to the TDE. Audited across R1-R3 by Claude Opus 5.6 (`xhigh`) -> **`S . E2 . [PHYS]`**, **`VERDICT: OPUS_CERTIFIED_P2_EUREKA`** (`22/22` tamper PASS, `15/15` bit-exact replay; dated `ERRATUM_2027-01-01.md` published beside unmodified `bundle_p2_v3`; no claim to be first).
- **Plain-language summary:** When a star wanders too close to a supermassive black hole, tidal forces tear it apart in a bright flash that warms surrounding dust years later. In nearby tidal disruption event **AT 2025aarm** (`59 Mpc` away), NASA's new all-sky infrared space telescope **SPHEREx** watched the `4`-micron glow brighten **more than fivefold** from February to October 2026 (and it was still climbing in the final visits), while a February 2026 **James Webb Space Telescope** (`PID 12470`) spectrum revealed a separate cool `271 K` (`-2 C`) cloud of glowing glassy silicate dust (`10` and `18` micron bumps) alongside the hot `1,050 K` dust continuum. SPHEREx's next scans in Feb-Mar 2027 will show whether this infrared surge has peaked or kept climbing.

## Certified Delimited Metrics (`bundle_p2_v3` + `ERRATUM_2027-01-01.md`)

| Measurement | Epoch 1 (Feb 2026) | Epoch 2 (Aug-Oct 2026) | Verification & Scope |
|---|---|---|---|
| **SPHEREx `4.0 um` Excess Flux** | `+2,070.4 +/- 108.3 uJy` | **`+10,793.7 +/- 135.0 uJy`** (`5.21x`) | `405` measured / `402` spectral cutouts; `0.62"` localization; `10` static stars |
| **Observed `1.6-5.0 um` `L_BB`** | `6.28e41 erg/s` | **`3.02e42 erg/s`** (`4.80x`) | `>= 2.59x` Feb `1.6-20.5 um` (`2.48x` w/o starlight cut); `6.0x` soft X-rays |
| **Epoch-2 `D6` Active Slope** | `+142.0 d` median | `+0.67 +/- 0.14 %/day` (`+4.8s`) | Rests primarily on 2 final-visit frames (`MJD 61317.5`, `4.2s` bundle / `~5s` ref) |
| **Feb 2026 JWST `PID 12470` Silicate** | **`271.0 +/- 4.5 K`** (`chi2=256.1`) | *Unmeasured (no E2 `>5 um`)* | Beats global 2-BB (`chi2=2,900.1`, `Delta BIC=+578.1` scaled; `+582.1` w/ ch4 step) |
| **Custody & Replay** | `22/22` isolated tamper PASS | `15/15` bit-exact replay (`264 MB`) | Unmodified `bundle_p2_v3` (`1.61 GB` 6-part archive) + `ERRATUM_2027-01-01.md` |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Precedent:** JWST DDT `PID 12470` (PI Jean Somalwar, co-PI Erica Hammerstein, and team); `Masterson et al. 2025` (`arXiv:2503.08647`); `arXiv:2612.02412`; `arXiv:2607.09850`; `HST GO 18049` (PI Erica Hammerstein); `AstroNote 2026-122`; `Draine 2003`; prior SkyDex SPHEREx dust-echo precedent `AT 2024qor` (`2026-12-27`); NASA/JPL-Caltech/IPAC SPHEREx & MAST/STScI.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v3/` in both Zenodo and GitHub `v1.0.0`, recording all 4 Opus R3 Section 6 clarifications and Section 4.3 scope notes.
- **Permanent Zenodo Archive (`v1.0.0`, complete `1.61 GB` 6-part unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-01.md` + verbatim R1-R3 audits):** [10.5281/zenodo.25858141](https://doi.org/10.5281/zenodo.25858141)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `b49da035d5c832bc06bf87037187d834f8bdec27cdb268d9e6b17e8638d25b82` + all `6` complete ZIP assets):** [https://github.com/Belzedar94/at-2025aarm-spherex-jwst-silicate-dust-rise/releases/tag/v1.0.0](https://github.com/Belzedar94/at-2025aarm-spherex-jwst-silicate-dust-rise/releases/tag/v1.0.0)
