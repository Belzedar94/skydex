---
id: roman-wfi-g150-4-einstein-rings-2d-tomography
name: "Multi-Roll NASA Roman WFI G150 2D Monochromatic Einstein-Ring Tomography Across Four High-Redshift [O III] Strong Lenses"
short_description: "Multi-roll NASA Roman WFI G150 2D tomography resolving [O III] onto lensed arcs of four z=2.03-2.53 Einstein rings."
subtitle: "S . E2 . [POP] | 4 multi-roll [O III] rings (7/7 rotations) | J173736 z=2.0251 + PID 1088 pointing model"
claim: "Using public NASA Roman WFI G150 slitless grism commissioning exposures (PIDs 1013, 1033, 1084, 1088) calibrated with the official NASA/IPAC GDPS optical model (20261214; Walth & Mehta 2026), we spatially resolve [O III] 4959+5007 emission directly onto the lensed arcs of four strong gravitational lenses across at least two dispersion angles each (dPA = 18.0-58.9 deg, 7/7 sky-rotation tests passed with off-line noise calibration k_noise = 1.72-3.28x): EUCL-DR1-L012053 (z_s = 2.5254 +/- 0.0029, settling ESA Euclid DR1 rank-0 1.4045 vs rank-2 2.5207; theta_E = 0.602 +/- 0.119 arcsec), EUCL-DR1-L025541 (z_s = 2.2857 +/- 0.0030, spatially confirming Euclid DR1 low-reliability 2.28265; theta_E = 0.406 +/- 0.053 arcsec), ROMAN-J173736+7257 (z_s = 2.0251 +/- 0.0031, no earlier redshift found; strong [O III] in four of six F062 ring knots; theta_E = 1.502 +/- 0.005 arcsec; independently blind-confirmed at 37.5 sigma on omitted PID 1088 block 0016-0020 using J173322's pre-fixed pointing shift), and ROMAN-J173322+7305 (z_s = 2.1986 +/- 0.0030 across 3 rolls, confirming @whoynes's Dec 2026 SkyDex tentative z ~ 2.20; theta_E = 0.699 +/- 0.016 arcsec). We also report enclosed Einstein masses M_E(z_l), a shared PID 1088 focal-plane pointing-shift calibration (0.82 nm rms), transparent null ROMAN-J173121+7249, and excluded caveat EUCL-DR1-L000499. Certified at S . E2 . [POP] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with mandatory ERRATUM_2027-01-02.md beside unmodified bundle_p2_v3 (24/24 tamper PASS, 15/15 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: strong-gravitational-lens
uat:
  - "Strong gravitational lensing"
  - "Einstein rings"
  - "Gravitational lensing"
  - "High-redshift galaxies"
  - "Infrared spectroscopy"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/roman-wfi-g150-4-einstein-rings-2d-tomography"
coords:
  ra_deg: 264.403292
  dec_deg: 72.962726
identifiers:
  - "ROMAN-J173736+7257"
  - "ROMAN-J173322+7305"
  - "EUCL-DR1-L012053"
  - "EUCL-DR1-L025541"
  - "ROMAN-J173121+7249"
images:
  figure: findings/assets/roman-wfi-g150-4-einstein-rings-2d-tomography/fig2_multiroll_2d_ring_tomography.webp
  crosshair: false
  scale_label: "NASA Roman WFI G150 Multi-Roll 2D Monochromatic [O III] Einstein-Ring Tomography Across Four High-Redshift Strong Lenses"
  cutout_label: "SIE+Shear Models, Multi-Roll 2D Tomography & PID 1088 Shifts, 1D Calibrated Spectra, and Einstein Masses & Orientation Tests"
  cutouts:
    - src: findings/assets/roman-wfi-g150-4-einstein-rings-2d-tomography/fig1_4lens_multiband_and_sie_models.webp
      label: "Fig 1: Multi-band direct imaging and SIE + external shear lens models across all four confirmed [O III] Einstein rings (J173736 F062 displays six ring knots; four carry the strong [O III])"
    - src: findings/assets/roman-wfi-g150-4-einstein-rings-2d-tomography/fig2_multiroll_2d_ring_tomography.webp
      label: "Fig 2: Forward-dispersed GDPS 2D multi-roll [O III] ring tomography (all 3 J173322 rolls), J173736 4-knot back-projection onto F062, and shared PID 1088 pointing checks (0.82 nm rms)"
    - src: findings/assets/roman-wfi-g150-4-einstein-rings-2d-tomography/fig3_1d_calibrated_spectra_and_lines.webp
      label: "Fig 3: 1D calibrated Roman WFI G150 spectra across all four confirmed [O III] rings and transparent null ROMAN-J173121+7249 (shaded < 1050 nm = G150 blue throughput cutoff)"
    - src: findings/assets/roman-wfi-g150-4-einstein-rings-2d-tomography/fig4_einstein_masses_benchmarks_and_tomography.webp
      label: "Fig 4: Einstein mass sensitivity M_E(z_l) vs ECLIPSE comparison, full 28-object / 75-line GDPS wavelength benchmark audit (1.46 nm MAD), and empirically calibrated 7-rotation orientation test"
summary_rows:
  - label: certified grade
    value: "S . E2 . [POP]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + mandatory ERRATUM_2027-01-02.md"
  - label: 4 confirmed [o iii] rings
    value: "z_s = 2.0251, 2.1986, 2.2857, 2.5254"
    dim: "Each in >=2 dispersion angles; 7/7 sky rotations passed; both 4959 & 5007 detected"
  - label: blind r2 confirmation
    value: "37.5s on omitted J173736 0016-0020"
    dim: "Pre-fixed J173322 shift (-4 nm, -1 px); +17.0s (0003), +10.6s (L025541), +10.3s (J173322)"
  - label: custody & erratum
    value: "24/24 tamper PASS | 15/15 bit-exact"
    dim: "Sealed [O III] fluxes withdrawn in erratum; J173736 has 6 F062 knots (4 strong [O III])"
---

## Executive Summary

- **For astronomers:** Using public **NASA Nancy Grace Roman Space Telescope** `WFI G150` slitless
  grism commissioning exposures (`PIDs 1013, 1033, 1084, 1088`) and the official NASA/IPAC
  `GDPS_optical_model` (`20261214`, Zenodo `10.5281/zenodo.25501276`; Walth & Mehta 2026), we
  present multi-roll 2D monochromatic Einstein-ring tomography across **four confirmed
  high-redshift `[O III] 4959+5007` strong lenses**, plus one transparent null (`ROMAN-J173121+7249`,
  `max 1D S/N = 3.91s`) and one disclosed excluded caveat (`EUCL-DR1-L000499`, single-line `Halpha`
  at `z = 0.929` blended with full VIS galaxy light `r = 0.723`). Forward-dispersing each lens's
  deflector-subtracted arcs matches the 2D grism emission across `2-3` dispersion angles
  (`dPA = 18.0-58.9 deg`), passes all `7/7` sky-rotation tests with off-line noise calibration
  (`k_noise = 1.72-3.28x`), and detects both `[O III] 4959` and `5007` (`4959/5007 = 0.28-0.35`).
- **Plain-language summary:** Distant galaxies bent into glowing arcs by foreground gravity are
  hard to confirm with slitless space spectra because light from the foreground lens smears across
  the ring. By projecting each ring's exact 2D shape through NASA Roman's grism optical model at
  multiple telescope roll angles, we confirm glowing oxygen (`[O III]`) rings in four distant
  lenses (`z = 2.03` to `2.53`), pin down a `z = 2.0251` redshift with no earlier measurement on
  `ROMAN-J173736+7257`, resolve an ambiguous ESA Euclid redshift on `EUCL-DR1-L012053`, and measure
  shared `PID 1088` commissioning pointing shifts (`4-13 nm`) that align independent galaxies across
  the focal plane.

## Certified Four-Lens Sample & Honest Prior-Art Credit

| Lens ID | Certified `z_s` (`[O III]`) | Prior Spectroscopic / Catalog Credit | Rolls / `dPA` (Used) | Cal. 2D Ring `S/N` (`7/7`) | `theta_E` (Uncapped) | `log10(M_E / M_sun)` (`z_l` Basis) |
|---|---|---|---|---|---|---|
| `EUCL-DR1-L012053` | `2.5254 +/- 0.0029` | Settles Euclid DR1 rank-0 (`1.4045`) vs rank-2 (`2.5207`) onto lensed arcs | 2 (`18.0 deg`, 34 exp) | `65.2s` (`+4157`) | `0.602 +/- 0.119"` | `11.24 +/- 0.17` (`z_l=1.00` Euclid PHZ) |
| `EUCL-DR1-L025541` | `2.2857 +/- 0.0030` | Spatially confirms low-reliability (`rel=0.044`) Euclid DR1 `2.28265` | 2 (`18.0 deg`, 20 exp) | `15.4s` (`+160`) | `0.406 +/- 0.053"` | `11.05 +/- 0.12` (`z_l=1.21` Euclid PHZ) |
| `ROMAN-J173736+7257` | `2.0251 +/- 0.0031` | No earlier redshift found (Lines+2026 `6/6`; 5 redshift-free SkyDex rows) | 2 (`58.9 deg`, 18 used) | `21.8s` (`+450`) | `1.502 +/- 0.005"` | `11.53-11.91` (assumed `z_l=0.30-0.70`) |
| `ROMAN-J173322+7305` | `2.1986 +/- 0.0030` | Confirms `@whoynes` SkyDex `z ~ 2.20` (`2026-12-20`); Cao+26 `N` vs Lines+26 `4/6` | 3 (`57.2 deg`, 30 used) | `46.3s` (`+2134`) | `0.699 +/- 0.016"` | `11.16-11.38` (assumed `z_l=0.60-0.95`) |

- **Empirical GDPS Wavelength Scale (`28` objects / `75` lines):** `dlam_sys = 1.46 nm` across all
  `8` detected DESI DR1 & Euclid DR1 lines (disclosing the `-7.00 nm`, `12.8s` `He I 10833` outlier
  in `DESI_39633513275722537` and single-QSO DESI provenance).
- **Shared `PID 1088` Pointing Calibration:** One shared focal-plane shift per simultaneous block
  (`0031-0035: -11 nm, +10 px`; `0036-0040: -8 nm, +3 px`; `0041-0045: -13 nm, +13 px`) aligns
  `J173322` and `J173736` to `0.82 nm` rms, plausibly explaining the `~105 A` discrepancy noted in
  `@whoynes`'s note (block `0021-0025` lies `+19 px` off strip). During R2 review, applying
  `J173322`'s pre-fixed shift `(-4 nm, -1 px)` to the omitted `PID 1088` block `0016-0020` on
  `J173736` independently recovered `z = 2.0230` at **`37.5 sigma`**.

## Mandatory Erratum Disclosures (`ERRATUM_2027-01-02.md`)

`bundle_p2_v3/` is archived completely unmodified alongside `ERRATUM_2027-01-02.md` and verbatim
`OPUS56_AUDIT_R1.md` & `OPUS56_AUDIT_R2.md` recording all five Section 9 disclosures:

1. **149 Listed Exposures (Not Complete):** At least seven public full-spectrum frames (`J173736`
   `PID 1084 0003_wfi12` & `PID 1088 0016-0020_wfi04`; `L025541` `009002_0001_wfi03`) and partial
   frames were omitted; `J173736` block `0016-0020` was `"observed, not used"` (not unobserved).
2. **Withdrawn Sealed `[O III]` Fluxes:** All four `[O III]` doublet fluxes inside `bundle_p2_v3/`
   are withdrawn (`1.56x-2.08x` low from 55-px running-median continuum self-subtraction across
   extended arcs; line-masked referee values are `~69`, `37-39`, `99-102`, and `~75 x 10^-17
   erg/s/cm^2`, agreeing with Euclid DR1).
3. **`J173736` Six `F062` Ring Knots:** Four of the six `F062` knots carry the strong `[O III]`
   (`0.021"-0.152"` GDPS back-projection match); the brightest `F062` knot `(-1.18, +1.39)` and
   `(+0.06, -1.20)` show weak `[O III]` (`0.12-0.17x` per `F062` flux; `F158/F129 = 1.26` vs
   `2.3-3.0`), consistent with a two-part source `~0.28"` apart; broadband `mu_tot` does not apply
   to the `[O III]` source.
4. **`Hbeta` Tension & Masses:** `Hbeta` is withdrawn in `L025541` (`+1.8-2.1s`) and `J173322`
   (single-roll), noting the unresolved tension with Euclid DR1's `8.7s` `Hbeta` in `L025541`. No
   dark-matter fraction `f_DM` is certified (ECLIPSE `Zenodo 19654904` shifts `L012053` `f_DM` from
   `0.67` down to `0.25`).
5. **Peak Memory:** Cold-replay OS peak memory is `460.8 MB` (superseding `148 MB` in
   `bundle_p2_v3/README.md`).

- **Permanent Zenodo Archive (`v1.0.0`):** [10.5281/zenodo.25888852](https://doi.org/10.5281/zenodo.25888852)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/roman-wfi-g150-4-einstein-rings-2d-tomography/releases/tag/v1.0.0](https://github.com/Belzedar94/roman-wfi-g150-4-einstein-rings-2d-tomography/releases/tag/v1.0.0)
