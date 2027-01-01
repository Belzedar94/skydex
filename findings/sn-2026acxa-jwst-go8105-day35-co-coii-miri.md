---
id: sn-2026acxa-jwst-go8105-day35-co-coii-miri
name: "SN 2026acxa (JWST Cycle 4 GO 8105, Day +34.7): Broad 4.3-5.4 um CO Candidate, 10.55 um [Co II] Candidate & 5-Band MIRI Photometry"
short_description: "SN 2026acxa (JWST GO 8105, day +34.7): broad 4.3-5.4 um CO candidate, 10.55 um [Co II] & 5-band MIRI fluxes (A . E2)"
subtitle: "A . E2 . [PHYS] (single epoch 26 Oct 2026; G395M+LRS 4.3-5.4 um & 10.55 um + 5 CRDS MIRI bands) | Certified"
claim: "Using public single-epoch JWST Cycle 4 GO 8105 Phase 1 observations (PI Dr. Melissa Shahbandeh, STScI, and 21 Co-Is; observed 26 October 2026, day +34.7 +/- 1.0 d post-explosion) of the broad-lined Type Ic supernova SN 2026acxa (ZTF26abxkuhv, host ESO 598-017, z = 0.008089, d = 34.9 Mpc), we report three measurements certified at A . E2 . [PHYS]: (1) a broad, compact 4.3-5.4 um emission band (F = 2.297e-14 erg/s/cm^2) reproduced across 3/3 NIRSpec G395M and 2/2 MIRI LRS repeat exposures (<= 3.35% overlap difference) that is most likely fundamental carbon monoxide - if so, it is to our knowledge the earliest fundamental CO candidate in a Type Ic-BL supernova, 19.3 days earlier than SN 2024abup (+54 d, Shrestha et al. 2026, arXiv:2606.28561), although physically bounded overlapping-line single-zone two-temperature Sobolev models (ExoMol Li2015, velocity-cell-invariant <= 0.167%, blackbody-capped <= 0.405, R_CO > R_phot) do not beat the equal-freedom sign-free multi-start two-Gaussian rival M6 (chi2 1472.9 vs 738.3 on 4.08-5.95 um); (2) a broad, compact 10.555 um emission feature (FWHM = 17,470 km/s, rchi2 = 7.67, F = 2.162e-15 erg/s/cm^2) in 2/2 LRS exposures that is most likely [Co II] 10.521 um (thin lower limit >= 0.0160-0.0197 M_sun; finite optical depth in a 12,350 km/s sphere with 0.0396 M_sun ceiling plus partial Co ionization can account for the Arnett 56Ni scale); and (3) five official CRDS-calibrated (jwst_miri_apcorr_0014.fits) MIRI BRIGHTSKY fluxes from 12.8 to 25.5 um (F1280W = 0.2057, F1500W = 0.1256, F1800W = 0.1069, F2100W = 0.0843, F2550W = 0.0606 +/- 0.0339 mJy). Physical CO mass (~3e-6 to 5e-6 M_sun if thin and thermal), temperature, speed, P-Cygni absorption, candidate [Ni II]/[Ar II]/[Ni III] assignments in the compact 6.4-7.7 um complex (rchi2 = 46.52), SiO 8.15 um non-detection (<= 0.0436 mJy), and the origin of the 15-25.5 um cool excess (where 2-BB BIC_sc = 23.09 and Warm BB + Free-Free BIC_sc = 24.04 are not separated) remain E1 and are not certified. Audited across R1-R3 by Claude Opus 5.6 (xhigh) -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (21/21 tamper PASS, 14/14 bit-exact cold replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v3)."
claim_type: detection
status: candidate
known_host: true
kind: supernova-midir-spectroscopy
uat:
  - "Type Ic supernovae"
  - "Core-collapse supernovae"
  - "Infrared spectroscopy"
  - "James Webb Space Telescope"
  - "Carbon monoxide"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/sn-2026acxa-jwst-go8105-day35-co-coii-miri"
coords:
  ra_deg: 315.626096
  dec_deg: -19.461642
identifiers:
  - "SN 2026acxa"
  - "ZTF26abxkuhv"
  - "ESO 598-017"
  - "JWST GO 8105"
images:
  figure: findings/assets/sn-2026acxa-jwst-go8105-day35-co-coii-miri/fig1_sn2026acxa_full_sed_and_continuum.webp
  crosshair: false
  scale_label: "SN 2026acxa (JWST Cycle 4 GO 8105, Day +34.7): 1.7-25.5 um SED, 4.3-5.4 um CO Candidate & 10.55 um [Co II] Candidate"
  cutout_label: "Full 1.7-25.5 um SED & Continuum Rivals, 4.3-5.4 um CO vs Sign-Free M6, Mid-IR Lines & SiO Limit, and 2D s2d + 5-Band MIRI Imaging"
  cutouts:
    - src: findings/assets/sn-2026acxa-jwst-go8105-day35-co-coii-miri/fig1_sn2026acxa_full_sed_and_continuum.webp
      label: "Fig 1: Complete 1.7-25.5 um JWST GO 8105 Phase 1 SED (2-BB BIC_sc=23.09 and Warm BB + Free-Free BIC_sc=24.04 are not separated)"
    - src: findings/assets/sn-2026acxa-jwst-go8105-day35-co-coii-miri/fig2_sn2026acxa_co_fundamental_and_rivals.webp
      label: "Fig 2: Broad compact 4.3-5.4 um band (most likely CO; G395M+LRS <=3.35% diff) showing sign-free M6 (chi2=738.3) beating overlapping Sobolev M7 (1472.9) and G235M 2.3 um limit"
    - src: findings/assets/sn-2026acxa-jwst-go8105-day35-co-coii-miri/fig3_sn2026acxa_midir_iron_group_and_sio.webp
      label: "Fig 3: Broad 10.555 um feature (most likely [Co II], 12,350 km/s sphere 0.040 M_sun ceiling), compact 6.4-7.7 um complex (candidates only, rchi2=46.5), and SiO 8.15 um limit (<=0.044 mJy)"
    - src: findings/assets/sn-2026acxa-jwst-go8105-day35-co-coii-miri/fig4_sn2026acxa_2d_s2d_and_miri_imaging.webp
      label: "Fig 4: 2D s2d spatial compactness checks and official CRDS-calibrated 5-band MIRI BRIGHTSKY imaging (F1280W-F2550W)"
summary_rows:
  - label: certified grade
    value: "A . E2 . [PHYS] (Single Epoch +34.7 d)"
    dim: "Claude Opus 5.6 R1-R3 OPUS_CERTIFIED_P2_EUREKA; E2 covers 4.3-5.4 um, 10.55 um & 5 MIRI fluxes"
  - label: 4.3-5.4 um band
    value: "Most likely CO (G395M+LRS <=3.35%)"
    dim: "If CO, earliest Ic-BL candidate to our knowledge (+34.7 vs +54 d SN 2024abup); M6 beats single-zone M7"
  - label: 10.55 um & MIRI
    value: "FWHM 17,470 km/s | 5 CRDS MIRI bands"
    dim: "Most likely [Co II] (>=0.0177 M_sun thin); F1280W-F2550W = 0.2057..0.0606 mJy; 2-BB vs Free-Free tied"
  - label: custody & erratum
    value: "21/21 tamper PASS | 14/14 bit-exact"
    dim: "166 MB cold replay, 0 B stderr; dated ERRATUM_2027-01-01.md beside unmodified bundle_p2_v3"
---

## Executive Summary

- **For astronomers:** Analyzing public single-epoch JWST Cycle 4 **`GO 8105`** Phase 1 spectroscopy and imaging (**PI: Dr. Melissa Shahbandeh**, STScI, and 21 Co-Is; observed `26 October 2026`, `MJD 61339.65`, day `+34.7 +/- 1.0 d` post-explosion) of the broad-lined Type Ic supernova **`SN 2026acxa`** (`ZTF26abxkuhv`, host `ESO 598-017`, `z = 0.008089`, `d = 34.9 Mpc`), we report three measurements certified at **`A . E2 . [PHYS]`** (`VERDICT: OPUS_CERTIFIED_P2_EUREKA` after Claude Opus 5.6 `xhigh` R1-R3):
  1. **Broad, Compact `4.3-5.4 um` Emission Band (`E2`, Most Likely Fundamental CO):** Seen independently in `3/3` NIRSpec `G395M` and `2/2` MIRI `LRS` repeat exposures (`<= 3.35%` maximum overlap difference, compact in 2D `s2d`, `F = 2.297e-14 erg/s/cm^2`, `L = 3.347e+39 erg/s`). It is most likely fundamental carbon monoxide; if so, it is to our knowledge the earliest fundamental CO candidate in a Type Ic-BL supernova, `19.3` days earlier than in `SN 2024abup` (`+54 d`, Shrestha et al. 2026, `arXiv:2606.28561`) and `23.3` days earlier than `SN 2026gzf` (`+58 d`, Sears et al. 2026, `arXiv:2612.23225`). Complete `ExoMol Li2015` (`v <= 41`) overlapping-line two-temperature Sobolev modeling (velocity-cell-size invariant `<= 0.167%`, thermal blackbody capped `<= 0.405`, exterior geometry `R_CO > R_phot`) does **not** beat the equal-freedom sign-free multi-start two-Gaussian rival `M6` (`chi2 = 1472.9` vs `738.3` on `4.08-5.95 um`; unphysical `M3`/`M5` in the widest CSV violate CO temperature/blackbody limits per Erratum #5). Identification therefore rests on rest wavelength, red wing, dual-instrument compactness, `He I 2.0587 um` absence (`-0.0363 mJy`), compatibility with the `G235M 2.3 um` non-detection (`-0.0183 +/- 0.0360 mJy`), and analogy to `SN 2024abup`. If optically thin and thermal, the band implies `~3e-6 to 5e-6 M_sun` (`E1`); CO mass, temperature, speed, and absorption remain `E1`.
  2. **Broad, Compact `10.55 um` Emission Feature (`E2`, Most Likely `[Co II] 10.521 um`):** Centered at `10.5550 um` (`FWHM = 17,470 km/s`, `rchi2 = 7.67`, `F = 2.162e-15 erg/s/cm^2`, `2/2` LRS exposures, compact `4.4%` far wing). Optically thin LTE gives `M(Co II) >= 0.0160-0.0197 M_sun` (`0.0177 M_sun` at `4,000 K`); in a `12,350 km/s` sphere (`0.0396 M_sun` Sobolev ceiling), finite optical depth (`tau = 1.26` at `0.05 M_sun`) plus partial Co ionization (`15-34%` Co II, unmeasured) can account for the offset from the total Arnett `56Ni` scale (`~0.09-0.20 M_sun`), with `[S IV] 10.511 um` remaining a formal blend caveat.
  3. **Five Official CRDS-Calibrated MIRI Fluxes (`E2`, `jwst_miri_apcorr_0014.fits`, `ee70`):** `F1280W = 0.2057 +/- 0.0072 mJy` (line-bearing bandpass with likely host mixing near `12.5 um`), `F1500W = 0.1256 +/- 0.0049 mJy`, `F1800W = 0.1069 +/- 0.0042 mJy`, `F2100W = 0.0843 +/- 0.0045 mJy`, `F2550W = 0.0606 +/- 0.0339 mJy` (`1.8 sigma` forced WCS).
  4. **Unverified `E1` Diagnostics:** Compact `6.4-7.7 um` emission complex (`rchi2 = 46.52` for fixed 3-line `[Ni II]/[Ar II]/[Ni III]` candidates; free 2-Gaussian peaks `6.783` and `7.398 um` give `16.78`; day-35 `56Ni/56Co = 0.0248` implies any substantial Ni would be mostly stable `58Ni`); `SiO 8.15 um` upper limit `<= 0.0436 mJy`; and across `16` quasi-continuum anchors (`2.0-25.5 um`, excl. `F1280W`), `2-BB` (`2037 K + 243 K`, `R_cool = 2.97e+16 cm`, `BIC_sc = 23.09`) and `Warm BB + Free-Free` (`BIC_sc = 24.04`) are **not separated by these data** (`R_cool / R_shock = 4.97x` at `20,000 km/s` to `1.10x` at `0.3c`, leaving CSM light echo vs free-free vs host knot open for `GO 8105` Phase 2-5).
- **Plain-language summary:** Just `34.7` days after the energetic stripped-envelope supernova `SN 2026acxa` exploded in galaxy `ESO 598-017` (`34.9 Mpc` away), the James Webb Space Telescope (`GO 8105`) recorded its infrared light across `1.7` to `25.5` microns with both NIRSpec and MIRI. Both instruments independently see a broad, compact glow at `4.3` to `5.4` microns that is most likely carbon monoxide gas - if so, it would be to our knowledge the earliest fundamental CO candidate seen in this class of supernova, `19` days earlier than `SN 2024abup` - alongside a broad `10.55`-micron feature (most likely singly ionized cobalt) and calibrated mid-infrared brightness measurements out to `25.5` microns. Because simple one-zone CO models do not yet beat a two-Gaussian empirical fit and all data come from one date, physical CO mass, nickel/argon identifications, and the origin of the cool mid-infrared light remain open for later JWST epochs.

## Certified Measurements & Model Transparency (`bundle_p2_v3` + `ERRATUM_2027-01-01.md`)

| Component | Scope Grade | Key Measurement | Verification & Honest Caveats |
|---|---|---|---|
| **Broad `4.3-5.4 um` Band** | **`A . E2`** | `F = 2.297e-14 erg/s/cm^2`; `G395M` vs `LRS` `<= 3.35%` | Most likely CO (if so, earliest Ic-BL candidate to our knowledge, `+34.7` vs `+54 d`); sign-free `M6` (`738.3`) beats `M7` (`1472.9`) |
| **Broad `10.55 um` Feature** | **`A . E2`** | `lc = 10.555 um`, `FWHM = 17,470 km/s`, `rchi2 = 7.67` | Most likely `[Co II]`; thin `>= 0.0177 M_sun` (`4,000 K`); `12,350 km/s` sphere (`0.040 M_sun` ceiling) can account for Arnett scale |
| **5-Band MIRI Photometry** | **`A . E2`** | `0.2057, 0.1256, 0.1069, 0.0843, 0.0606 mJy` | Official CRDS `jwst_miri_apcorr_0014.fits` (`ee70`); `F1280W` includes likely host mix; `F2550W` `1.8s` |
| **Compact `6.4-7.7 um` & `SiO`** | `E1` | Fixed 3-line `rchi2 = 46.52`; `SiO <= 0.0436 mJy` | `[Ni II]`/`[Ar II]`/`[Ni III]` are candidates only; `56Ni/56Co = 0.0248` favors stable `58Ni` if Ni contributes |
| **`2-25.5 um` Quasi-Continuum** | `E1` | `2-BB BIC_sc = 23.09` vs `BB+Free-Free 24.04` | **Not separated by these data**; `R_cool/R_shock = 4.97x` (`20k km/s`) to `1.10x` (`0.3c`); Phase 2-5 decisive |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Literature:** JWST Cycle 4 `GO 8105` (PI Dr. Melissa Shahbandeh, STScI, and 21 Co-Is); ZTF (`2026TNSTR3877`); O'Dwyer & Corsi (`AstroNotes 2026-279/280`); Uno et al. (`AstroNote 2026-314`); Chenhao Tang (`AstroNote 2026-318`); Shrestha et al. (2026, `arXiv:2606.28561`, `SN 2024abup`); Sears et al. (2026, `arXiv:2612.23225`, `SN 2026gzf`); Gerardy et al. (2002, `PASJ 54, 905`, `SN 2000ew`); Hunter et al. (2009, `SN 2007gr`); Banerjee et al. (2018, `SN 2016adj`); Rho et al. (2021, `SN 2020oi`/`2020bvc`); Ravi et al. (2023, `SN 2021krf`); `SN 2024aecx` (`arXiv:2602.02691`, `arXiv:2610.32323`); Liljegren et al. (2020, 2023, `arXiv:2203.07021`); Barmentloo & Jerkstrand (2026); ExoMol `Li2015`; Laor & Draine (1993); MAST / STScI.
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v3/` in both Zenodo and GitHub `v1.0.0`, recording all five Opus R3 Section 5 wording notes.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-01.md` + verbatim R2-R3 audits):** [10.5281/zenodo.25868397](https://doi.org/10.5281/zenodo.25868397)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `d073d76c6801a297458c960e0897d542ff0f266bc6bb0e7471dbeb94eef2fd65`):** [https://github.com/Belzedar94/sn-2026acxa-jwst-go8105-day35-co-coii-miri/releases/tag/v1.0.0](https://github.com/Belzedar94/sn-2026acxa-jwst-go8105-day35-co-coii-miri/releases/tag/v1.0.0)
