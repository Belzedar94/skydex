---
id: tess-galah-ucac4-301-056063-roap
name: "UCAC4 301-056063 (TIC 19015141): Recurrent Two-Epoch 22.16-Min TESS Pulsation Overlapping a GALAH Lanthanide-Rich Star"
short_description: "Recurrent 22.16-min (64.97 d^-1) TESS oscillation across 2021 S35 and 2026 S99 overlapping GALAH lanthanide-rich star UCAC4 301-056063"
subtitle: "TESS S35 (600 s) + S99 (200 s, alias resolved 8.8x) + GALAH HERMES + Gaia DR4 · Primary A · E2 · [PHYS] · Hunt ID B · E1 · [OBJ]"
claim: "Detects and verifies a recurrent 22.16-minute (64.97 d^-1, 752.0 uHz) photometric oscillation inside the unresolved TESS aperture of TIC 19015141 (UCAC4 301-056063, Gaia DR4 5634934214030815232, GALAH 150429001101153; ICRS RA = 138.342000 deg, Dec = -29.914888 deg) across two independent epochs separated by five years: Sector 35 (2021, 600 s; PDCSAP 64.96700 d^-1, 251.0 ppm, A/noise = 7.23; FFI 3x3 64.96180 d^-1, 292.2 ppm) and Sector 99 (2026, 200 s, Nyquist 216 d^-1; FFI 3x3 64.97060 d^-1, 484.3 ppm, A/noise = 9.40; QLP SAP 64.96380 d^-1, 426.9 ppm). Fast-cadence S99 resolves the S35 79.03 d^-1 Nyquist alias (484.1 vs 54.7 ppm, 8.84x), beats correlated-noise OU GP and 1/3/6-dip rivals in both epochs (Delta BIC = +45.1 S35, +124.9 S99), yields 0/400 block sign-flip exceedances across 0.25/0.5/1.0 d blocks, and disfavors the nearest resolved Gaia neighbor at 20.59 arcsec (0/60 WCS-vector injections within 4 arcsec; target centroid offset 1.45 arcsec S99, 1.87 arcsec S35). Spatially overlaps a previously cataloged lanthanide-rich star (crediting Buder et al. 2021 GALAH DR3 flag_sp = 0: [Fe/H] = -0.551, [Eu/Fe] = +1.893, [Sm/Fe] = +1.701, [La/Fe] = +1.583, [Nd/Fe] = +1.382, [Ce/Fe] = +1.286, [O/Fe] = -0.525; Buder et al. 2025 GALAH DR4 flag_sp = 80, flag_sp_fit = 0, [Nd/Fe] = +1.037), with direct 52-arm unnormalized HERMES count analysis confirming strong rare-earth absorption (NdIII4_sum = 192.79 mA vs 12 matched twins median 10.08 mA; 0/300 symmetric shifted-wavelength exceedances). Primary photometric detection calibrated at A · E2 · [PHYS]; physical host attribution remains conditional at B · E1 · [OBJ] (and conditional roAp reference hypothesis for HD 101065 at S · E1 · [OBJ]) because an unresolved <0.5 arcsec blend survives pixel localization and Gaia DR4 records RUWE = 2.1647 and ipd_gof_harmonic_amplitude = 1.1897."
claim_type: discovery
status: candidate
kind: rapidly-oscillating-ap-star
hunt: atypical-chemical-abundances
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-16"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/tess-galah-ucac4-301-056063-roap"
coords:
  ra_deg: 138.342
  dec_deg: -29.914888
identifiers:
  - "UCAC4 301-056063"
  - "TIC 19015141"
  - "Gaia DR4 5634934214030815232"
  - "GALAH 150429001101153"
  - "2MASS J09132207-2954535"
images:
  figure: findings/assets/tess-galah-ucac4-301-056063-roap/fig1_tess_pulsation_alias_gp.webp
  crosshair: false
  scale_label: "Two-epoch TESS pulsation (S35 600 s + S99 200 s), S99 Nyquist alias resolution (64.97 vs 79.03 d^-1), GP rivals, and direct injection completeness"
  cutout_label: "TESS Pulsation & Alias Resolution, 4-Arm GALAH HERMES Rare-Earth Comparison vs HD 101065, and FFI Localization + Gaia DR4 Host Forensics"
  cutouts:
    - src: findings/assets/tess-galah-ucac4-301-056063-roap/fig1_tess_pulsation_alias_gp.webp
      label: "TESS S35 (2021, 600 s) and S99 (2026, 200 s): recurrent 64.97 d^-1 (22.16 min) peak, 8.8x Nyquist alias resolution in S99, OU GP / multi-dip model comparison, and direct pre-detrending injection completeness"
    - src: findings/assets/tess-galah-ucac4-301-056063-roap/fig2_galah_4ccd_ree_spectra.webp
      label: "Unnormalized 4-arm GALAH HERMES count spectra of UCAC4 301-056063 vs 12 matched twin stars and broadened ESO UVES HD 101065 (Przybylski's Star) across Nd III, Ce II, Eu II, Pr III, Fe, and O I windows"
    - src: findings/assets/tess-galah-ucac4-301-056063-roap/fig3_tess_localization_gaia_host.webp
      label: "Time-median TESS FFI maps and signed-quadrature localization (1.45\" S99, 1.87\" S35; 0/60 neighbor contamination), Gaia DR4 epoch astrometry/RVS (68 epochs), and Casagrande+2010 reddening sensitivity"
summary_rows:
  - label: pulsation
    value: "22.16 min (64.97 d^-1, 752 uHz)"
    dim: "Recurrent across TESS S35 (2021, 251-292 ppm) & S99 (2026, 427-484 ppm); S99 resolves 79.03 d^-1 alias 8.8x"
  - label: chemistry (credit)
    value: "GALAH DR3 [Eu/Fe]=+1.89, [Nd/Fe]=+1.38"
    dim: "Prior Buder+2021/2025 chemistry credited; 4-arm HERMES Nd III sum 192.8 mA vs 10.1 mA twins (0/300 null)"
  - label: localization & host
    value: "d_WCS = 1.45\" (S99) · RUWE = 2.16"
    dim: "0/60 20.6\" neighbor leakage; <0.5\" blend open (Gaia DR4 RUWE=2.16, IPD=1.19, 68 RVS epochs, 0 SB2)"
  - label: calibration
    value: "Primary A · E2 · [PHYS] (Hunt B · E1)"
    dim: "Conditional S · E1 roAp reference hypothesis pending 60-90 s spectroscopy on Nd III/Pr III vs Fe lines"
---

## Executive Summary

**For Astronomers:** We report a recurrent 22.16-minute (`64.97 d^-1`, `752.0 uHz`) photometric oscillation across two TESS epochs separated by five years (2021 Sector 35 and 2026 Sector 99) coinciding with the previously cataloged GALAH lanthanide-rich star `UCAC4 301-056063` (`TIC 19015141`, `d = 883 pc`). Fast 200 s Sector 99 photometry resolves the Sector 35 Nyquist alias by a factor of `8.8`, while elevated Gaia DR4 `RUWE = 2.16` and `ipd_gof_harmonic_amplitude = 1.19` keep an unresolved `<0.5"` companion open pending minute-cadence spectroscopy.

**Plain-Language Summary:** Przybylski's Star (`HD 101065`) is famous for combining extreme rare-earth chemistry with rapid, minute-scale pulsations, and virtually no true twins are known. By searching archival TESS data for fast pulsations among lanthanide-rich stars from the GALAH survey, we found a 22.16-minute heartbeat repeating five years apart right at `UCAC4 301-056063`. Because Gaia hints that a very close companion star could be hiding inside the same TESS pixel, fast ground-based spectroscopy is now needed to verify whether the rare-earth star itself is the one pulsating.

## Introduction

Rapidly oscillating Ap (roAp) stars with extreme lanthanide overabundances like Przybylski's Star (`HD 101065`) remain exceptionally rare, motivating Tharindu Jayasinghe's official SkyDex hunt (`atypical-chemical-abundances`). Screening 72 lanthanide-rich candidates from GALAH against fast-cadence TESS light curves singled out `UCAC4 301-056063` (`TIC 19015141`, `Gaia DR4 5634934214030815232`), whose extreme rare-earth chemistry was previously cataloged in GALAH DR3 (`Buder et al. 2021`, `flag_sp = 0`: `[Fe/H] = -0.551`, `[Eu/Fe] = +1.893`, `[Sm/Fe] = +1.701`, `[La/Fe] = +1.583`, `[Nd/Fe] = +1.382`, `[Ce/Fe] = +1.286`, `[O/Fe] = -0.525`) and GALAH DR4 (`Buder et al. 2025`, `flag_sp = 80`, `flag_sp_fit = 0`, `[Nd/Fe] = +1.037`).

## Methods

We analyzed raw TESS Sector 35 (`600 s`, PDCSAP and `11x11` FFI cutout) and Sector 99 (`200 s`, QLP SAP and `11x11` FFI cutout) light curves using floating-intercept least-squares periodograms, Ornstein-Uhlenbeck Gaussian-process (GP) and greedy multi-dip rival models on unfiltered fluxes, identical-estimator block sign-flip nulls (`0.25/0.5/1.0 d`, 400 realizations), signed-quadrature FFI pixel localization with true WCS-vector neighbor injections, and pre-detrending completeness injections. To audit the optical spectrum independently of pipeline normalization, we measured equivalent widths directly on 52 unnormalized DataCentral `IDX=1` GALAH/HERMES count arms for the target and 12 matched twin stars alongside broadened ESO UVES `HD 101065`, enforcing a single symmetric wavelength-mask rule across both observed windows and a 300-shift wavelength null. Host multiplicity and temperature sensitivity were tested using Gaia DR4 epoch astrometry (158 transits), epoch photometry (170 transits), 68 RVS epochs, and Casagrande et al. (2010) color-temperature relations.

## Results

- **Two-Epoch Pulsation & Alias Resolution (`Primary: A · E2 · [PHYS]`):** The `64.97 d^-1` (`22.1639 min`) oscillation recurs five years apart in Sector 35 (`64.96700 d^-1`, `251.0 ppm`, `A/noise = 7.23` PDCSAP; `64.96180 d^-1`, `292.2 ppm` FFI) and Sector 99 (`64.97060 d^-1`, `484.3 ppm`, `A/noise = 9.40` FFI; `64.96380 d^-1`, `426.9 ppm` QLP SAP), with all cross-product frequency offsets `<= 0.0088 d^-1`. Sector 99 (`Nyquist = 216 d^-1`) resolves the Sector 35 `79.03 d^-1` Nyquist alias (`484.1` vs `54.7 ppm`, `8.84x`). Unfiltered sinusoidal fits beat correlated-noise OU GP and 1/3/6-dip rivals in both epochs (`Delta BIC = +45.1` in S35, `+124.9` in S99), and block sign-flip nulls yield `0/400` exceedances across all six block tests.
- **Direct 4-Arm Rare-Earth Confirmation:** Unnormalized HERMES counts confirm deep absorption across four clean `Nd III` windows (`192.79 mA` vs `10.08 mA` twin median; `REE7_sum = 381.61 mA` vs `27.04 mA`) and weaker clean `Fe` (`92.77` vs `157.69 mA`) and `O I` (`138.23` vs `364.32 mA`) windows, with `0/300` shifted-wavelength exceedances under the symmetric either-grid mask rule.
- **Localization & Unresolved Companion Caveat (`Hunt ID: B · E1 · [OBJ]`):** Signed-quadrature FFI centroids lie `1.45"` (S99) and `1.87"` (S35) from the target WCS position, and WCS-vector injections rule out the nearest resolved Gaia neighbor (`20.59"`, `G = 18.87`) in `0/60` trials in both sectors. However, `0.5"` blends still land within `4"` in `60/60` (S99) and `47/60` (S35) trials, and Gaia DR4 shows `RUWE = 2.1647`, `ipd_gof_harmonic_amplitude = 1.1897` (phase `87.5 deg`), and `astrometric_excess_noise = 0.226 mas` (with 68 RVS epochs giving mean `26.42 +/- 0.50 km/s`, linear slope `+0.47 +/- 0.35 km/s/yr`, `0` SB2). No archival HST, ESO/VLT, CFHT, GALEX, or WDS/INT4 high-resolution observations exist at this position.

## Discussion & Falsifiable Test

Within the checked public corpus (SkyDex main and 202 open PRs, 7 Zenodo concepts / 138 nested archive members, arXiv, Crossref, DataCite, SIMBAD, VizieR, and ESO archives), no prior publication reports this rapid oscillation. While ordinary DAV white dwarfs cannot supply the observed TESS amplitude (`0.008%-0.020%` flux fraction), a hot subdwarf or unresolved A-star delta Scuti companion within `<0.5"` remains physically viable; accordingly, the comparative roAp reference hypothesis for `HD 101065` is kept conditional (`S · E1 · [OBJ]`).

**Decisive observation:** Obtain simultaneous fast photometry and minute-cadence high-resolution optical spectroscopy (`R >= 50,000`, `SNR >= 30` per `60-90 s` exposure across multiple 22.16-min cycles at two epochs) to test whether `Nd III` / `Pr III` lines oscillate in radial velocity and profile at `64.97 d^-1` relative to `Fe` and telluric controls, paired with `<0.5"` AO/speckle imaging and spectropolarimetry. Localizing the oscillation on a separate companion would overturn the Przybylski-analog host identification while leaving the two-epoch aperture oscillation intact.

## Reproducibility & Archival Links

All raw archival inputs, offline verification scripts (`verify_offline.py` reproducing all 8 outputs byte-exact with zero network calls), and independent audit records are archived permanently:

- **Zenodo Permanent Archive (DOI):** [https://doi.org/10.5281/zenodo.25305508](https://doi.org/10.5281/zenodo.25305508)
- **GitHub Repository (`v1.0.0`):** [https://github.com/Belzedar94/tess-galah-ucac4-301-056063-roap](https://github.com/Belzedar94/tess-galah-ucac4-301-056063-roap)
