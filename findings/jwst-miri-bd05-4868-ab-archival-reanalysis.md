---
id: jwst-miri-bd05-4868-ab-archival-reanalysis
name: "BD+05 4868 Ab: Open Reproducible Quantitative Archival Reanalysis of Two JWST MIRI/LRS Transits (GO 8739)"
short_description: "Independent open offline-reproducible spectral contrast (C=4,386 ppm, r=0.9542) and chromatic timing (+24.7/+19.3 min) benchmark for disintegrating exoplanet BD+05 4868 Ab"
subtitle: "JWST GO 8739 (PI Hon; co-PI Tusay) · Quantitative Archival Reanalysis (no first-discovery claim) · Cross-model certified S · E2 · [PHYS]"
claim: "Reports an independent, open, 100%-offline-reproducible quantitative archival reanalysis and two-transit spectral/chromatic-timing benchmark of public JWST GO 8739 (PI Marc Teng Yen Hon; co-PI Nick Tusay) MIRI/LRS P750L slitless time-series spectroscopy of the disintegrating exoplanet BD+05 4868 Ab (Gaia DR3 2700378125204437760, TIC 466376085, ICRS RA = 326.860513 deg, Dec = +6.604861 deg; 36.75-hour visit spanning two adjacent transits). No first-discovery priority is claimed: Marc Hon (Exoplanets 6, Porto, 1 July 2026, p. 119) and Nick Tusay (Cool Stars 23, Tokyo, 18 June 2026, C408, pp. 32-33; AASTCS 11) previously presented the MIRI spectroscopy and grain evolution (see also Hon et al. 2025, arXiv:2501.05431; Oberg et al., arXiv:2612.17542). Primary certified benchmark (S · E2 · [PHYS]): (1) after correcting the one-based FITS EXTRYSTR=8..395 slice to 0-based rows [7:395] (+0.0268 px median residual vs CRDS trace), the 11.125-11.375 um vs 9.125 um silicate contrast repeats across both transits at T1 = 4407.66 ppm and T2 = 4365.15 ppm (joint C = 4386.41 ppm, internal scatter 105.97 ppm, four-segment block-refit SD 251.71 ppm) with 29-channel Pearson correlation r = 0.95416 (0.95411 from an independent batched trace solver); (2) absorption in 10.75-11.75 um shows a repeatable later depth-weighted centroid than 5.00-6.50 um on shared phase support (+24.66 +- 4.07 min and +19.27 +- 2.97 min on wide X1D support -0.0989 to +0.0448; +17.73 +- 2.67 min and +13.01 +- 2.21 min on narrow support -0.0840 to +0.0298; consistent sign across all 9 RATE reductions); (3) zero-leakage held-out controls yield 0/190 overlapping and 0/5 disjoint windows reaching target contrast (max control C = +294 and +453 ppm; companion B, left, and right sky controls measure -788, -309, and -77 ppm), and reserved secondary-eclipse windows yield -154 and -104 ppm with no positive detection; (4) resolution-convolved mineral library comparisons favor crystalline olivine pairs over single non-olivine rivals (San Carlos 551 K fmax=0.8 chi2 = 163.1/25 vs SiC 634.2 and flexible non-crystalline-olivine mixture 309.4), while explicitly separating exact Fo89 composition, mantle provenance, lattice temperature, unique grain-size sequence, and radiation-pressure causality as Conditional Hypotheses (S · E1 · [PHYS]). Independently certified byte-exact offline by GPT-6.3 Astra max Round 2 + Round 3 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA; 124/124 input manifest, 132/132 full manifest, 0 network imports across 10 Python files, minimal input-only cold replay exit 0, 0-byte stderr, 4/4 byte-exact JSON + PNGs)."
claim_type: reanalysis
status: confirmed
kind: exoplanet-spectroscopy-reanalysis
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-16"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-miri-bd05-4868-ab-archival-reanalysis"
coords:
  ra_deg: 326.860513
  dec_deg: 6.604861
identifiers:
  - "BD+05 4868 Ab"
  - "BD+05 4868"
  - "TIC 466376085"
  - "Gaia DR3 2700378125204437760"
  - "JWST GO 8739"
images:
  figure: findings/assets/jwst-miri-bd05-4868-ab-archival-reanalysis/fig1_spectrum_family_ranking.webp
  crosshair: false
  scale_label: "JWST GO 8739 MIRI/LRS P750L two-transit transmission spectra, chromatic centroid lags, and detector/null controls for BD+05 4868 Ab"
  cutout_label: "Two-Transit Silicate Spectrum & Library Ranking, Chromatic Timing & Disjoint Zones, and Held-Out Detector/Null Controls"
  cutouts:
    - src: findings/assets/jwst-miri-bd05-4868-ab-archival-reanalysis/fig1_spectrum_family_ranking.webp
      label: "Corrected 29-channel MIRI/LRS two-transit spectra (r = 0.95416, joint contrast C = 4,386.41 ppm), resolution-convolved mineral family ranking, and unwhitened residuals"
    - src: findings/assets/jwst-miri-bd05-4868-ab-archival-reanalysis/fig2_chromatic_timing_trend.webp
      label: "Repeatable red-minus-blue chromatic centroid lag (+24.66/+19.27 min on wide X1D common support; +17.73/+13.01 min narrow) and four disjoint-zone red/blue flux ratios (0.88 -> 4.31)"
    - src: findings/assets/jwst-miri-bd05-4868-ab-archival-reanalysis/fig3_detector_controls_nulls.webp
      label: "Zero-leakage held-out detector controls (Star B, both sky strips), 0/190 overlapping & 0/5 disjoint control windows reaching target contrast, and reserved secondary-eclipse checks"
summary_rows:
  - label: prior credit & scope
    value: "Archival Reanalysis (GO 8739: PI Hon, co-PI Tusay)"
    dim: "No first-discovery claim; credits Hon (Exoplanets 6, Jul 2026) & Tusay (Cool Stars 23, Jun 2026)"
  - label: 2-transit spectrum
    value: "C = 4,386.41 ppm · r = 0.95416"
    dim: "T1 = 4,407.66 ppm, T2 = 4,365.15 ppm (0-based [7:395] trace +0.0268 px; 4-seg block SD 251.7 ppm)"
  - label: chromatic timing lag
    value: "+24.66 / +19.27 min (wide X1D)"
    dim: "+17.73 / +13.01 min narrow support; consistent red-later sign across 9 RATE reductions; 0/190 nulls"
  - label: certification & doi
    value: "Primary S · E2 · [PHYS] | Conditional S · E1 · [PHYS]"
    dim: "GPT-6.3 Astra max R2+R3 CERTIFIED; 132/132 manifest; 0 net imports; Zenodo 10.5281/zenodo.25259550"
---

## Scope & Prior Credit

This entry is an **independent, open, 100%-offline-reproducible quantitative archival reanalysis** of public **JWST GO 8739** MIRI/LRS P750L slitless time-series observations of the disintegrating exoplanet **BD+05 4868 Ab** (`Gaia DR3 2700378125204437760`, `TIC 466376085`, `RA = 326.860513 deg`, `Dec = +6.604861 deg`).

**No first-discovery priority is claimed.** The observing team previously presented the MIRI spectroscopy and dust-grain evolution prior to public MAST release (`11 October 2026`):
- **Marc Hon, Nick Tusay, and Saul Rappaport** — Exoplanets 6 (Porto, 1 July 2026, Talk Abstract Book p. 119).
- **Nick Tusay et al.** — Cool Stars 23 (Tokyo, 18 June 2026, C408, PDF pp. 32–33) and AASTCS 11 (Denver, March 2026).
- System discovery and optical/RV context: **Hon et al. (2025, `arXiv:2501.05431`)** and **Öberg et al. (`arXiv:2612.17542`)**.

The contribution of this bundle is a fully specified, zero-leakage, byte-exact offline numerical benchmark across competing reductions, mineral optical-constant libraries, and chromatic timing windows.

## Summary of Certified Benchmark (`Primary: S · E2 · [PHYS]`)

1. **Trace Calibration & Two-Transit Spectral Repeatability:** Assigning the one-based FITS `EXTRYSTR=8..395` endpoints to Python rows `[7:395]` eliminates a `-1 px` shift (median residual against CRDS trace moves from `-0.9732` to `+0.0268 px`). The `11.125–11.375 um` minus `9.125 um` contrast repeats across both adjacent transits (`T1 = 4407.66 ppm`, `T2 = 4365.15 ppm`, joint **`C = 4386.41 ppm`**, internal scatter `105.97 ppm`, 4-segment block-bootstrap with trend refit SD `251.71 ppm`), with 29-channel Pearson correlation **`r = 0.95416`** (`0.95411` from an independent batched trace solver).
2. **Repeatable Chromatic Centroid Lag:** On shared phase support, absorption in `10.75–11.75 um` lags `5.00–6.50 um` in both transits:
   - Wide common support (`-0.0989` to `+0.0448`): X1D **`+24.66 +- 4.07 min` (T1)** and **`+19.27 +- 2.97 min` (T2)** (`RATE`: `+26.44 +- 5.86` and `+17.03 +- 2.73 min`).
   - Narrow common support (`-0.0840` to `+0.0298`): X1D **`+17.73 +- 2.67 min` (T1)** and **`+13.01 +- 2.21 min` (T2)**.
   - Four disjoint phase zones show monotonic red-to-blue ratio growth (`0.88 -> 1.59 -> 2.64 -> 4.31`), with consistent red-later sign across all 9 RATE reductions.
3. **Adversarial & Zero-Leakage Controls:** Direct perturbation testing confirms zero training-to-held-out leakage. Out-of-transit held-out controls reach a maximum contrast of `+294 ppm` (`0/190` overlapping) and `+453 ppm` (`0/5` disjoint), far below the `4,386 ppm` target; companion Star B (`-788 +- 409 ppm`), left sky (`-309 +- 81 ppm`), and right sky (`-77 +- 91 ppm`) controls all classify gray. Reserved secondary-eclipse segments (`20–22`) yield `-154 ppm` (`5–8 um`) and `-104 ppm` (`8–12 um`), showing no positive eclipse detection.
4. **Resolution-Convolved Mineral Library Benchmark & Conditional Hypotheses (`S · E1 · [PHYS]`):** Convolving laboratory optical constants to MIRI/LRS spectral resolution (`R = 40–160`) favors crystalline olivine pairs over single non-olivine materials (`San Carlos 551 K, fmax=0.8`: `chi2 = 163.1/25` vs `SiC`: `634.2`, two-component non-olivine: `473.6`, flexible non-crystalline-olivine mixture: `309.4`). However, exact `Fo89` composition, mantle provenance, lattice temperature, unique radial grain-size sequence, and radiation-pressure causality remain explicitly separated as **Conditional Hypotheses (`S · E1 · [PHYS]`)** because different laboratory templates, opacity profiling, and quadratic detrending shift the preferred sub-model.

## Cross-Model Offline Certification & Permanent Archives

- **Independent Audit (`GPT-6.3 Astra max` Round 2 + Round 3):** `VERDICT: ASTRA_CERTIFIED_P2_EUREKA` (`124/124` input manifest, `132/132` full distribution manifest, `0` network imports across all 10 Python files, minimal input-only cold replay in `140.72 s` with `exit 0`, `0`-byte `stderr`, and `4/4` byte-exact JSON + PNGs; `0` clipping/overlap across `271` text elements and `10` legends).
- **Zenodo Complete 132/132 Offline Archive (Permanent DOI):** [10.5281/zenodo.25259550](https://doi.org/10.5281/zenodo.25259550)
- **GitHub Repository (`v1.0.0`):** [https://github.com/Belzedar94/jwst-miri-bd05-4868-ab-archival-reanalysis](https://github.com/Belzedar94/jwst-miri-bd05-4868-ab-archival-reanalysis) · [Release v1.0.0](https://github.com/Belzedar94/jwst-miri-bd05-4868-ab-archival-reanalysis/releases/tag/v1.0.0)
