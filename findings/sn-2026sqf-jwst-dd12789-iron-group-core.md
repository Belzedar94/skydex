---
id: sn-2026sqf-jwst-dd12789-iron-group-core
name: "SN 2026sqf (NGC 3310, JWST Cycle 5 DD 12789): Broad Mid-IR Iron-Group Core Emission, Dust Opacity & CSM Tomography at Day +123.9"
short_description: "SN 2026sqf (JWST DD 12789, day +123.9): broad mid-IR [Co III]/[Co II]/[Ni III] iron-group core emission (S . E2)"
subtitle: "S . E2 . [PHYS] (5-line [Co III]/[Co II]/[Ni III] core, M(Co III)=0.065-0.083 M_sun, >=2.45x Epoch-2 decay prediction) | Certified"
claim: "Using public JWST Cycle 5 Director Discretionary DD 12789 (PI: Wynn Vicente Jacobson-Galan) NIRSpec + MIRI MRS Epoch 1 spectra and 3D IFU cubes of nearby Type Ia-CSM supernova SN 2026sqf in NGC 3310 (d = 18.5 Mpc, 2026-11-07, day +123.9), we measure broad mid-infrared iron-group emission consistent with a thermonuclear core across four MIRI sub-bands and two detectors: [Co III] 11.888 um (secure, 3.6-4.0 x 10^-14 erg/s/cm^2 across independent continuum+broad-H I setups; 4.09 +/- 0.20 stat in sealed bundle_p2_v2), [Co II] 10.521 um (secure, 2.2-3.0, [S IV] may contribute), [Ni III] 7.349 um (present, 4.7-5.3 with broad H I; 7.60 in bundle), [Co III] 16.391 um (present, 0.50-0.74 with broad H I; 1.02 in bundle), and tentative [Ni II] 6.636 um (1.8-2.3), with common FWHM 13,000-15,000 km/s when broad H I is modeled (16,394 km/s without). Independent 333-bin rival-model tests show 5 iron-group lines + broad H I (chi2 = 1871) decisively beat continuum only (9333), broad H I alone (6716), and 22 free PAH bands + H I (2690), with only 1/2000 random 5-wavelength sets matching. In 3D ch3-short s3d, the [Co III] 11.75-12.15 um hump is an unresolved supernova point source (FWHM 0.52-0.53 x 0.50 arcsec, spatial SNR 27-28, tracking continuum within 6%; 1D spectrum is spectral-leak corrected while 3D cube is uncorrected with ~0.22 mJy leak). The [Co III] 16.391/11.888 ratio (0.13-0.21 with H I; 0.25 in bundle, ~2470 K thin LTE) lies below the 0.3555 optically thin ceiling and implies thin LTE M(Co III) = 0.065-0.083 M_sun (0.084 M_sun in bundle, 2.6x below 0.214 M_sun total 56Co for 0.6 M_sun initial 56Ni), requiring >= 0.18-0.23 M_sun initial 56Ni from Co III alone (consistent with a thermonuclear core without proving explosion channel alone) and yielding a dated >= 2.45x 56Co decay prediction for approved Epoch 2 (>= 2027-02-15). Accompanying real-opacity Laor & Draine (1993) dust modeling rejects optically thin silicate while leaving opaque silicate (tau_9.7 >= 50-60) vs carbon open, and resolves the -227.7 km/s He I 1.0833 um P-Cygni trough (origin kept open), unresolved O I 1.1290 um Bowen emission (>26:1), and optically thick broad H I ladder (A . E2 . [PHYS]). Audited by Claude Opus 5.6 (xhigh) R1-R2 -> S . E2 . [PHYS], VERDICT: OPUS_CERTIFIED_P2_EUREKA (14/14 tamper PASS, 13/13 bit-exact replay; dated ERRATUM_2027-01-01.md published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: supernova-midir-spectroscopy
uat:
  - "Type Ia supernovae"
  - "Circumstellar dust"
  - "Infrared spectroscopy"
  - "James Webb Space Telescope"
  - "Nucleosynthesis"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-01"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/sn-2026sqf-jwst-dd12789-iron-group-core"
coords:
  ra_deg: 159.69983
  dec_deg: 53.50946
identifiers:
  - "SN 2026sqf"
  - "AT 2026sqf"
  - "NGC 3310"
  - "JWST DD 12789"
images:
  figure: findings/assets/sn-2026sqf-jwst-dd12789-iron-group-core/fig1_sn2026sqf_v2_iron_group_core_and_dust_opacities.webp
  crosshair: false
  scale_label: "SN 2026sqf (JWST Cycle 5 DD 12789, day +123.9): Mid-IR Iron-Group Core Emission, Dust Opacities & CSM Tomography"
  cutout_label: "Iron-Group Core & Dust Opacities, He I P-Cygni & O I Bowen, H I Ladder & Reddening, and 4-Exposure + 3D IFU PSF Checks"
  cutouts:
    - src: findings/assets/sn-2026sqf-jwst-dd12789-iron-group-core/fig1_sn2026sqf_v2_iron_group_core_and_dust_opacities.webp
      label: "Fig 1: Broad mid-IR iron-group emission ([Co III] 11.888 & 16.391, [Co II] 10.521, [Ni III] 7.349, tentative [Ni II] 6.636 um) and Laor & Draine (1993) dust opacity fits (note: tau_9.7>=200 label is grid boundary; opaque silicate fits from ~50-60 upward)"
    - src: findings/assets/sn-2026sqf-jwst-dd12789-iron-group-core/fig2_sn2026sqf_v2_hei_pcygni_and_oi_bowen.webp
      label: "Fig 2: NIRSpec G140H He I 1.0833 um P-Cygni trough (-227.7 km/s, 42.2% depth) and unresolved O I 1.1290 um vs vacuum 1.31685 um (>26:1)"
    - src: findings/assets/sn-2026sqf-jwst-dd12789-iron-group-core/fig3_sn2026sqf_v2_hi_ladder_wings_and_reddening.webp
      label: "Fig 3: 11-transition H I recombination ladder (1.28-16.21 um), same-grating Case B suppression in broad wings vs un-suppressed narrow cores, and E(B-V)<=0.04 check"
    - src: findings/assets/sn-2026sqf-jwst-dd12789-iron-group-core/fig4_sn2026sqf_v2_epoch1_exposures_and_3d_ifu_psfs.webp
      label: "Fig 4: 4-exposure G140H repeatability and 3D ch3-short s3d PSF verification of the unresolved [Co III] 11.888 um supernova point source"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS] (Iron-Group Core)"
    dim: "Claude Opus 5.6 (xhigh) R1-R2 OPUS_CERTIFIED_P2_EUREKA; dust/He I/O I/H I scoped A . E2 . [PHYS]"
  - label: "[Co III] 11.888 & mass"
    value: "M(Co III) = 0.065-0.083 M_sun"
    dim: "3.6-4.0e-14 erg/s/cm^2 (w/ H I; 4.09 stat in bundle); needs >=0.18-0.23 M_sun 56Ni; 1/2000 random match"
  - label: dated Epoch-2 test
    value: ">= 2.45x 56Co decay (>= 2027-02-15)"
    dim: "Approved DD 12789 Obs 3-4 directly tests radioactive decay of [Co III] 11.888/16.391 um"
  - label: dust & CSM (A . E2)
    value: "Thin silicate ruled out; He I -228 km/s"
    dim: "External dust R_bb=4.05e16 cm (opaque sil tau>=50-60 vs carbon open); O I >26:1; 14/14 tamper PASS"
---

## Executive Summary

- **For astronomers:** Using public JWST Cycle 5 Director's Discretionary **`DD 12789`** (**PI: Wynn Vicente Jacobson-Galan**, Caltech; explicitly designed to test iron-group emission, dust, and CSM physics) NIRSpec + MIRI MRS Epoch 1 spectra and 3D IFU cubes of nearby Type Ia-CSM supernova **`SN 2026sqf`** in `NGC 3310` (`d = 18.5 Mpc`, `2026-11-07`, day `+123.9` post-explosion), we measure **broad mid-infrared iron-group emission consistent with a thermonuclear core** (`S . E2 . [PHYS]`) alongside real-opacity external dust and CSM tomography (`A . E2 . [PHYS]`):
  1. **Broad Iron-Group Core Emission (`S . E2 . [PHYS]`):** Across four MIRI sub-bands and two detectors, `[Co III] 11.888 um` (secure, `3.6-4.0 x 10^-14 erg/s/cm^2` across independent continuum + broad `H I` setups; `4.09 +/- 0.20` stat in sealed `bundle_p2_v2`), `[Co II] 10.521 um` (secure, `2.2-3.0`, `[S IV]` may contribute), `[Ni III] 7.349 um` (present, `4.7-5.3` with broad `H I`; `7.60` unblended in bundle), `[Co III] 16.391 um` (present, `0.50-0.74` with broad `H I`; `1.02` in bundle), and tentative `[Ni II] 6.636 um` (`1.8-2.3`) overwhelmingly outperform smooth continuum, broad `H I` alone, and 22 free PAH bands + `H I` (independent Opus R2 333-bin check: `chi2 = 1871` vs `9333` continuum, `6716` broad `H I`, `2690` 22 PAHs + `H I`; only `1/2000` random 5-wavelength sets match; common FWHM `13,000-15,000 km/s` with broad `H I`, `16,394 km/s` without; adding `[Co I] 12.255` and `[Co II] 15.459 um` further improves the red shoulder).
  2. **3D Point-Source Localization, Thin LTE Cobalt Mass & Epoch-2 Decay Prediction:** In 3D `ch3-short s3d`, the `11.75-12.15 um` `[Co III]` hump is an unresolved supernova point source (`FWHM 0.52-0.53" x 0.50"`, spatial `SNR = 27-28`, matching SN continuum within `6%`; note `S_SPLEAK = COMPLETE` applies to the 1D spectrum, while the 3D cube is uncorrected with `~0.22 mJy` leak, ~10% of the hump). The `[Co III] 16.391/11.888` ratio (`0.13-0.21` with broad `H I`; `0.25` in bundle, `~2470 K` thin LTE) stays below the `0.3555` optically thin limit and gives thin LTE **`M(Co III) = 0.065-0.083 M_sun`** (`0.084 M_sun` in bundle, `2.6x` lower than `0.214 M_sun` total `56Co` for `0.6 M_sun` initial `56Ni`), requiring **`>= 0.18-0.23 M_sun`** initial `56Ni` from `Co III` alone. This is consistent with a thermonuclear core (without standalone proof against energetic stripped-envelope channels) and yields a dated **prospective prediction**: `56Co` should drop by **at least `2.45x`** by approved Epoch 2 (`DD 12789 Obs 3-4`, `>= 2027-02-15`).
  3. **External Dust Opacity & CSM Tomography (`A . E2 . [PHYS]`):** Real Laor & Draine (1993) opacities across `25` clean windows decisively reject optically thin `a = 0.1 um` silicate (`< 12%` at 2-sigma scaled), while leaving grain composition undetermined (opaque silicate from `tau_9.7 ~ 50-60` upward, opaque amorphous carbon, and 2T thin carbon all fit). `R_bb = 4.05 x 10^16 cm` exceeds a `10,000 km/s` shock radius (`1.07 x 10^16 cm`), locating the dust (`L_IR = 9.0 x 10^41 erg/s`, thin lower limit `M_dust > 1.52 x 10^-3 M_sun`) in pre-existing external CSM. `He I 1.0833 um` shows a `-227.7 +/- 15.1 (stat) +/- 15.7 (sys) km/s` P-Cygni trough (`42.2%`, 4/4 `G140H` exposures, origin kept open), `O I 1.1290 um` is unresolved with `F(1.1290)/F(1.31685) > 26:1` (3-sigma, `2/4` `S200A2` exposures), and same-grating broad `H I` ratios are optically thick across 6 variants and both `n = 10^4` and `10^10 cm^-3` Case B (`E(B-V) <= 0.04` shifts ratios `<= 0.5%`; `H I 16.209 um` table row holds narrow flux only).
- **Plain-language summary:** Supernova **SN 2026sqf** exploded inside a dense cocoon of hydrogen gas only `18.5 Mpc` away in galaxy `NGC 3310`, hiding its core behind thick glowing dust. Using public James Webb Space Telescope (`DD 12789`) infrared spectra taken four months after explosion, we peer through the dust and measure broad glowing clouds of radioactive cobalt and nickel (`[Co III]`, `[Co II]`, `[Ni III]`) expanding at `13,000-15,000 km/s` directly at the supernova's exact pixel position. The cobalt mass (`~0.07-0.08` Suns of `Co III`, implying at least `~0.18-0.23` Suns of initial radioactive `56Ni`) matches expectations for a thermonuclear white-dwarf explosion and sets up a direct test: when Webb looks again after February 15, 2027, radioactive decay should fade the cobalt glow by at least `2.45x`.

## Certified Metrics (`bundle_p2_v2` + `ERRATUM_2027-01-01.md`)

| Measurement | Sealed Bundle `v2` (Stat Only) | Opus R2 Independent Range (w/ Broad H I) | Scope & Verification |
|---|---|---|---|
| **`[Co III] 11.888 um` Flux** | `4.09 +/- 0.20 x 10^-14` | `3.6-4.0 x 10^-14 erg/s/cm^2` | Secure; unresolved `0.52-0.53" x 0.50"` SN point source (`SNR 27-28`) |
| **`[Co II] 10.521` / `[Ni III] 7.349`** | `2.57` / `7.60` | `2.2-3.0` / `4.7-5.3` | Secure (`[S IV]` may contribute) / present; `[Co III] 16.391`: `0.50-0.74`; `[Ni II] 6.636`: tentative |
| **Thin LTE `M(Co III)` & `56Ni`** | `0.084 M_sun` | `0.065-0.083 M_sun` (`>= 0.18-0.23 M_sun 56Ni`) | Consistent with thermonuclear core (`2.6x` below `0.214 M_sun` total `56Co` for `0.6 M_sun 56Ni`) |
| **Rival-Model & Random-Line Test** | `Delta BIC_scaled = +2028` | `chi2 = 1871` vs `2690` (22 PAHs+H I), `6716` (H I) | Only `1/2000` random 5-wavelength sets match; `>= 2.45x` decay predicted for Epoch 2 (`>= 2027-02-15`) |
| **Dust / `He I` / `O I` / `H I` (`A . E2`)** | Thin sil `< 12%`; `He I -227.7 km/s` | Opaque sil (`tau >= 50-60`) vs carbon open | `R_bb = 4.05e16 cm` external CSM; `O I > 26:1`; `14/14` tamper PASS, `13/13` bit-exact replay |

## Prior Work, Erratum & Offline Reproducibility

- **Credits & Prior Art:** JWST Cycle 5 `DD 12789` (PI: Wynn Vicente Jacobson-Galan, Caltech); `Suresh+2026` (`arXiv:2612.35463`); `Szalai+2026` (`doi:10.1051/0004-6361/202662558`); `arXiv:2612.18947`; TNS AstroNotes (`AN 2026-277` Uno+, `AN 2026-275` Margutti+); `Trundle+2008` (`SN 2005gj`); `Laor & Draine 1993`; MAST / STScI. Abstract searches found JWST mid-IR `[Co III]` analyses for normal/faint Type Ia SNe (`SN 2021aefx`, `SN 2022xkq`) and none for a Type Ia-CSM supernova, and zero prior analyses of `DD 12789` spectra (search-scoped, not an absolute proof of first).
- **Dated Erratum (`ERRATUM_2027-01-01.md`):** Published beside unmodified `bundle_p2_v2/` in both Zenodo and GitHub `v1.0.0`, recording all 7 Opus R2 Section 6 clarifications.
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-01.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25857197](https://doi.org/10.5281/zenodo.25857197)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `d587037a73ff22d39012b4979402fbdf480eb2a14997ff60438c3c851629bbba`):** [https://github.com/Belzedar94/sn-2026sqf-jwst-dd12789-iron-group-core/releases/tag/v1.0.0](https://github.com/Belzedar94/sn-2026sqf-jwst-dd12789-iron-group-core/releases/tag/v1.0.0)
