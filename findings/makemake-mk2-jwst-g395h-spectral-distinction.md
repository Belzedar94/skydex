---
id: makemake-mk2-jwst-g395h-spectral-distinction
name: "Two-Epoch JWST NIRSpec IFU G395H Recovery and Matched-Weight Methane-Band Spectral Distinction of (136472) Makemake's Moon MK2"
short_description: "Two-epoch JWST NIRSpec G395H recovery & 3.81x methane-band contrast jump of Makemake moon MK2 (A·E2 [PHYS])"
subtitle: "A·E2 [PHYS] (8/8 NRS1 exps across 126.5 d & 204.7 deg roll: 142.6 nJy BB, +114.1 nJy CH4-band excess, 3.81x jump) · Astra R4 Certified"
claim: "Native detector-plane empirical P330E spline PSF deblending (43,631,887 pre-clip native IFU samples, zero spatial drizzling) of public JWST Cycle 4 DD Program 9453 NIRSpec IFU G395H/F290LP observations (PI: Silvia Protopapa, Co-PI: Ian Wong, Co-Is: Emmanuel Lellouch, Aurelie Guilbert-Lepoutre) recovers (136472) Makemake's faint satellite S/2015 (136472) 1 (MK2) across two independent visits separated by 126.4985 days and 204.727 deg aperture roll (Feb 2026 obs 003, sep 339-351 mas; Jun 2026 obs 013, sep 300-313 mas), anchored to JPL#130 UT Horizons ephemerides and Wentao Li's SkyDex HST PID 18006 orbit (commit e5c06c4). MK2 is positive in all 8/8 confirming NRS1 exposures, yielding 2.90-4.00 um broadband flux 142.61 +/- 14.67 nJy (sensitivity envelope; Feb 112.43 +/- 17.65, Jun 174.42 +/- 30.90 nJy) vs +3.06 +/- 13.83 nJy across 11 rotated controls (max +26.88 nJy), with 55-bin 2D peak at (0, +10) mas combined. Applying identical inverse-variance weights to MK2 and Makemake eliminates constant-contrast bias (<2e-14 nJy null) and reveals a 3.809x contrast jump inside Makemake's 3.18-3.58 um methane absorption band (2.1633% vs 0.5679% outside; angular SD 0.477, jackknife SD 0.610): measured 154.66 +/- 20.58 nJy exceeds the 40.60 nJy scaled-primary prediction by +114.06 +/- 19.14 nJy (Feb +106.84, Jun +122.35; 11-ctrl -3.06 +/- 18.31, max +26.25 nJy). The excess persists when excluding 3.24-3.40 um (+120.03 +/- 20.67 nJy), reversing native shared-sky subtraction (+124.70 +/- 14.60 nJy, A/B=1.000000 on 8/8 rates), fitting diagonal WLS (+129.38 nJy), testing 5 alternative masks (+99.83 to +143.96 nJy), and removing June exposures 3+4 (+101.14 nJy). Strict fold-separated LOPO P330E calibration gives 0.99829 +/- 0.01085 (NRS1), 156 stellar nulls max at 0.06290%, and 264 row-level injections confirm throughput 0.98111 and +1.04 +/- 2.52 nJy differential bias. Honest bounds: no MK2 methane-gas emission is claimed, NRS2 (4.22-5.20 um) remains inconclusive (164.49 +/- 162.30 nJy, 11-ctrl SD only), no Gaussian tail probability or outer-companion completeness/size limit is claimed, detector-quadrant visit offsets are disclosed, and unique surface composition, albedo, variability, and publication priority stay provisional. Audited across 4 rounds and certified by GPT-6.3 Astra (max) R4 (A · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: trans-neptunian-binary-spectroscopy
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Binary asteroids"
  - "Outer solar system"
  - "Infrared spectroscopy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/makemake-mk2-jwst-g395h-spectral-distinction"
coords:
  ra_deg: 202.352455
  dec_deg: 20.421735
  epoch_mjd: 61075.0020309
identifiers:
  - "(136472) Makemake"
  - "S/2015 (136472) 1"
  - "MK2"
  - "JWST PID 9453"
images:
  figure: findings/assets/makemake-mk2-jwst-g395h-spectral-distinction/fig1_makemake_mk2_two_epoch_detection_and_orbit.webp
  crosshair: false
  scale_label: "Two-Epoch JWST NIRSpec G395H Native-Detector Recovery of (136472) Makemake Moon MK2 (Feb & Jun 2026, 204.7 deg Roll)"
  cutout_label: "Two-Epoch Native Detection & Orbit Lock, MK2 vs Makemake G395H Spectrum & Contrast Jump, and LOPO PSF / Injection / Robustness Controls"
  cutouts:
    - src: findings/assets/makemake-mk2-jwst-g395h-spectral-distinction/fig1_makemake_mk2_two_epoch_detection_and_orbit.webp
      label: "Fig 1: Two-epoch JWST PID 9453 NRS1 residual maps (Feb 003 & Jun 013, 126.5 d & 204.7 deg roll) with HST orbital prior, combined (0, +10) mas peak, and 11 rotated controls"
    - src: findings/assets/makemake-mk2-jwst-g395h-spectral-distinction/fig2_mk2_vs_makemake_g395h_spectrum_and_contrast.webp
      label: "Fig 2: Resolved 11-bin MK2 vs scaled Makemake G395H spectrum showing the 3.809x contrast jump and +114.06 +/- 19.14 nJy excess inside 3.18-3.58 um (persisting excl. 3.24-3.40 um)"
    - src: findings/assets/makemake-mk2-jwst-g395h-spectral-distinction/fig3_psf_calibration_injections_and_robustness.webp
      label: "Fig 3: Strict fold-separated LOPO P330E calibration (0.9983/1.0063), 156 stellar nulls (<=0.0629%), 264 row-level injections, shared-sky reversal, and exposure LOO (105.4..123.8 nJy)"
summary_rows:
  - label: certified grade
    value: "A · E2 · [PHYS] (Astra R4)"
    dim: "Two-epoch NRS1 MK2 recovery & CH4-band spectral distinction (8/8 gates; NRS2 inconclusive; no gas/outer limits)"
  - label: two-epoch flux
    value: "142.6 +/- 14.7 nJy (8/8 pos)"
    dim: "Feb 112.4 +/- 17.7 & Jun 174.4 +/- 30.9 nJy vs 11-ctrl +3.1 +/- 13.8 (max +26.9); 2D peak (0, +10) mas"
  - label: ch4-band excess
    value: "+114.1 +/- 19.1 nJy (3.81x)"
    dim: "2.16% vs 0.57% out (154.7 vs 40.6 nJy pred); +120.0 excl 3.24-3.40 um; +124.7 sky-reversed (no gas claimed)"
  - label: astra r4 seal
    value: "CERTIFIED (25/25 · 522 cells)"
    dim: "4-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (313.9/315.0 MiB), 33 cf + 6 compute + 18 CLI probes"
---

## Executive Summary

- **For astronomers:** Native detector-plane empirical `P330E` spline PSF deblending (`43,631,887` pre-clip native IFU samples compressed into `1,506,234` spatial-spectral groups on `0.02 um` bins, zero spatial drizzling) of public **JWST Cycle 4 DD Program 9453** NIRSpec IFU `G395H/F290LP` observations (**PI: Silvia Protopapa**, Co-PI: Ian Wong, Co-Is: Emmanuel Lellouch, Aurelie Guilbert-Lepoutre) recovers `(136472) Makemake`'s faint moon **`S/2015 (136472) 1 (MK2)`** across two independent epochs separated by **`126.4985 days`** and rotated by **`204.727 deg`** in aperture position angle (`obs 003` Feb 2026, `sep = 339-351 mas`; `obs 013` Jun 2026, `sep = 300-313 mas`), anchored to live JPL Horizons `JPL#130` UT ephemerides and **Wentao Li**'s SkyDex HST PID 18006 orbital covariance (`commit e5c06c4`). Prior analyses of drizzled cubes left MK2 inconclusive (`makemake-mk2-orbit`), and `makemake-sky-test` showed that a bright June `3.313 um` patch was largely driven by negative flagged pixels in the shared sky exposure. Working directly in native detector coordinates, MK2 is positive in **`8/8` confirming NRS1 exposures**, giving `2.90-4.00 um` broadband flux **`142.61 +/- 14.67 nJy`** (empirical sensitivity envelope; Feb `112.43 +/- 17.65`, Jun `174.42 +/- 30.90 nJy`) against **`+3.06 +/- 13.83 nJy`** across `11` rotated controls (`max +26.88 nJy`), with full `55`-bin 2D peak at **`(0, +10) mas`** combined (`3-sigma` orbit ellipse `138.89-142.61 nJy`). Applying identical inverse-variance weights to BOTH MK2 and Makemake (`< 2e-14 nJy` residual on a scaled-primary copy) reveals a **`3.809x` contrast jump** inside Makemake's deep `3.18-3.58 um` methane absorption trough (`2.1633%` vs `0.5679%` outside; angular SD `0.477`, jackknife SD `0.610`): measured **`154.66 +/- 20.58 nJy`** beats the **`40.60 nJy`** scaled-primary prediction by **`+114.06 +/- 19.14 nJy`** (Feb `+106.84 +/- 17.21`, Jun `+122.35 +/- 26.76`; `11`-ctrl `-3.06 +/- 18.31`, max `+26.25 nJy`). The excess persists excluding `3.24-3.40 um` (**`+120.03 +/- 20.67 nJy`**), reversing native shared-sky subtraction (`sci_cal + bck_cal`, `A/B = 1.000000` on `8/8` rates -> **`+124.70 +/- 14.60 nJy`**), fitting diagonal WLS (`+129.38 nJy`), testing 5 alternative masks (`+99.83 to +143.96 nJy`), and dropping June exposures `3+4` (`+101.14 nJy`). Strictly fold-separated LOPO `P330E` calibration yields `0.99829 +/- 0.01085` (NRS1), `156` held-out stellar nulls max at `0.06290%` (`34x` below MK2), and `264` native row-level injections confirm throughput `0.98111` and `+1.04 +/- 2.52 nJy` differential bias. **Explicit bounds:** **no MK2 methane-gas emission is claimed** (a flatter continuum naturally raises contrast inside the primary's deep band); **NRS2 (`4.22-5.20 um`) remains inconclusive** (`164.49 +/- 162.30 nJy`, 11-ctrl SD only; Makemake two-visit arithmetic mean `49.090 uJy`); **no Gaussian tail probability** (`1/12` min one-sided rank from `11` controls) or **outer-companion completeness/size limit** is claimed; visit offsets point into a similar detector quadrant (disclosed as a possible shared systematic); and unique composition, grain size, albedo, variability, and priority stay provisional. Audited across 4 rounds and certified by **`GPT-6.3 Astra (max)` R4 (`A · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Makemake, one of the largest dwarf planets in the Kuiper Belt, is orbited by a tiny, faint moon called MK2 sitting only a third of an arcsecond away in Makemake's infrared glare. Instead of blending pixels into standard drizzled image cubes, we modeled the James Webb Space Telescope's infrared star profile directly on `43.6 million` native detector samples across two Webb visits taken four months apart with the telescope rotated by `205 degrees`. MK2 shows up cleanly in all eight confirming exposures right where its Hubble orbit predicts, and its brightness relative to Makemake jumps nearly fourfold inside Makemake's deep `3.2-3.6` micron methane-ice absorption band, even when we mask out the `3.31` micron sky-artifact region and undo the background subtraction directly on the detector. This points to substantially weaker methane-ice absorption on MK2's surface than on Makemake itself, while leaving MK2's exact composition, albedo, and possible gas open for future observations.

## Key Certified Two-Epoch Measurements (`GPT-6.3 Astra max` R4)

| Observable / Check | Feb 2026 (`obs 003`) | Jun 2026 (`obs 013`) | Combined / Cross-Check |
|---|---:|---:|---|
| **NRS1 Broadband (`2.90-4.00 um`)** | `112.43 +/- 17.65 nJy` | `174.42 +/- 30.90 nJy` | **`142.61 +/- 14.67 nJy`** (`8/8` pos.; `11-ctrl +3.06 +/- 13.83`, max `+26.88`) |
| **Methane Band (`3.18-3.58 um`)** | `135.22 +/- 17.53 nJy` | `175.96 +/- 32.46 nJy` | **`154.66 +/- 20.58 nJy`** (`2.1633%` vs `0.5679%` out; **`J = 3.809x`**) |
| **Matched-Weight Excess** | `+106.84 +/- 17.21 nJy` | `+122.35 +/- 26.76 nJy` | **`+114.06 +/- 19.14 nJy`** (vs `40.60 nJy` pred.; `11-ctrl -3.06 +/- 18.31`) |
| **Excl. `3.24-3.40 um` / Sky Rev.** | `+142.41` / `A/B = 1.000` | `+188.68` / `A/B = 1.000` | **`+120.03 +/- 20.67 nJy`** (excl.) / **`+124.70 +/- 14.60 nJy`** (sky rev.) |
| **Calib, Nulls & Injections** | LOPO `0.99829` NRS1 | `156` nulls `<= 0.0629%` | `264` injections: `eta = 0.98111`, diff. bias `+1.04 +/- 2.52 nJy` |
| **NRS2 & S3D Moffat Corrob.** | `56.65` / `CH4 147.63` | `335.94` / `CH4 179.04` | NRS2 `164.49 +/- 162.30 nJy` (INCONCLUSIVE); S3D `CH4 163.33` / `BB 215.40` |

## Prior Work, Provenance & Offline Reproducibility

- **Observational & Literature Credits:** Public **JWST Cycle 4 DD Program 9453** (PI: Silvia Protopapa, Co-PI: Ian Wong, Co-Is: Emmanuel Lellouch, Aurelie Guilbert-Lepoutre), JWST Calibration Programs `4498`/`6606`/`7615` + STScI CALSPEC `008`, NASA JPL Horizons `JPL#130` (UT), **HST Program 18006** (Proudfoot, `10.17909/j49g-w384`), Parker+2016, Protopapa+2025 (`arXiv:2509.06772`), Bamberger (2025/2026), Brown & Butler (2018), Emery+2024, **Haden Wasserbaech** (`makemake-moon-mass`), **Gary Aryg** (`10.5281/zenodo.25647333`), and **Wentao Li** (`makemake-mk2-orbit`, `makemake-methane-recurrence`, `makemake-sky-test`).
- **Permanent Zenodo Archive (`v1.0.0`, `24`-payload sealed `bundle_p2_makemake_mk2_v4/` + verbatim `ASTRA_AUDIT_R1-R4.md`):** [10.5281/zenodo.25726824](https://doi.org/10.5281/zenodo.25726824)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `7916e98a61651fd1f366e1599a29d5557f3d56435b4e8c8c68105cb3ad80076c`):** [https://github.com/Belzedar94/makemake-mk2-jwst-g395h-spectral-distinction/releases/tag/v1.0.0](https://github.com/Belzedar94/makemake-mk2-jwst-g395h-spectral-distinction/releases/tag/v1.0.0)
