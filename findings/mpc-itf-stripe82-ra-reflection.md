---
id: mpc-itf-stripe82-ra-reflection
name: "MPC ITF Stripe 82 (MPC 705) Systematic RA Reflection"
short_description: "71.3% (161,268) of SDSS Stripe 82 (MPC 705) tracklets in live MPC itf.txt.gz are RA-reflected across RA = 0h"
subtitle: "Live MPC ITF calibration audit · 161,268 / 226,195 MPC 705 tracklets mirrored (360° - α) · 0 conflicts vs asTrans & VizieR"
claim: "Audit of 226,195 archival SDSS Stripe 82 (MPC 705, Apache Point) short tracklets in the official Minor Planet Center Isolated Tracklet File (itf.txt.gz, verified live on 2026-12-14 with 8,936,384 lines and 452,946 MPC 705 observations) reveals that 161,268 tracklets (71.3%, ~3.6% of the entire global ITF) are stored with their Right Ascension mirror-reflected across RA = 0h (alpha -> 360 deg - alpha). Cross-checks yield 0 disagreements across 214,245 asTrans detector transforms and 0 disagreements across 95,919 VizieR records (152,523 asTrans + 2,806 VizieR + 5,939 local sidereal phase reflected vs 64,824 original sign, 103 unsolved). Direct forced photometry on raw SDSS DAS fpC frames recovers 10/10 reflected and 4/4 original targets (0.032 px median radial residual on 23 held-out frames; 435/444 12-sigma injections vs 2/1,776 blanks) and flips proper-motion sign on 0d0c11 from published -0.100 deg/day to measured +0.097 +/- 0.011 deg/day (chi2 = 0.41 vs 96.99 stationary and 387.02 published sign). Correcting this parity bug eliminates 55 of 56 spurious >5-sigma hyperbolic historical linkages (min residual jump >= 6,889.89 arcsec, min refit RMS = 54.31 arcsec)."
claim_type: catalog-audit
status: candidate
kind: astrometric-calibration-audit
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
identifiers:
  - "MPC 705 ITF Stripe 82"
  - "ITF 0658c1"
  - "ITF 0d0c11"
  - "ITF 0d9291"
reproduce:
  repo: "https://github.com/Belzedar94/mpc-itf-stripe82-ra-reflection"
images:
  figure: findings/assets/mpc-itf-stripe82-ra-reflection/stripe82_ra_reflection_summary.webp
  crosshair: false
  scale_label: "MPC 705 Stripe 82 ITF audit and direct SDSS fpC pixel verification"
  cutout_label: "Mirror-reflection census across 226,195 MPC 705 tracklets and direct SDSS fpC pixel parity check"
  cutouts:
    - src: findings/assets/mpc-itf-stripe82-ra-reflection/stripe82_ra_reflection_summary.webp
      label: "161,268 / 226,195 (71.3%) MPC 705 tracklets reflected across RA = 0h; eliminates 55/56 false >5-sigma hyperbolas"
    - src: findings/assets/mpc-itf-stripe82-ra-reflection/stripe82_pixel_mirror_verification.webp
      label: "Direct SDSS fpC pixel verification (14/14 recovered; 0d0c11 chi2 = 0.41 reflected vs 387.02 published sign)"
summary_rows:
  - label: affected records
    value: "161,268 / 226,195 tracklets (71.3%)"
    dim: "~322,000+ observations (~3.6% of the entire 8.94M-line official live MPC itf.txt.gz)"
  - label: parity validation
    value: "0 conflicts across 214,245 asTrans & 95,919 VizieR"
    dim: "152,523 asTrans + 2,806 VizieR + 5,939 sidereal phase reflected vs 64,824 original (103 unsolved)"
  - label: pixel proof
    value: "14 / 14 SDSS fpC frames recovered (0.032 px)"
    dim: "Tracklet 0d0c11: published -0.100°/d -> measured +0.097 ± 0.011°/d (chi2 0.41 vs 387.02)"
  - label: linkage impact
    value: "55 / 56 false >5σ hyperbolic links invalidated"
    dim: "Minimum residual jump >= 6,889.89″, minimum refit RMS = 54.31″"
  - label: live status
    value: "Confirmed live in MPC itf.txt.gz (2026-12-14)"
    dim: "Verified directly on 0658c1, 0d0c11, and 0d9291 in official 2026-12-14 08:28 UTC release"
---

## Summary

A full astrometric parity audit of **`226,195`** archival SDSS Stripe 82 (`MPC 705`, Apache Point Observatory) short tracklets in the official **Minor Planet Center Isolated Tracklet File (`itf.txt.gz`)** reveals a systematic Right-Ascension reflection (`α -> 360° - α`) affecting **`161,268` tracklets (`71.3%`)**. We verified directly against the live official MPC download (`https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz`, modified `2026-12-14 08:28:29 UTC`, `8,936,384` lines, `452,946` `705` observations across `226,482` tracklets) that affected entries such as `0658c1`, `0d0c11`, and `0d9291` remain stored with reflected Right Ascensions today.

## Quantitative Audit Breakdown

| Independent Reference | Reflected RA (`360° - α`) | Original Sign (`α`) | Conflicts vs Sidereal Phase |
|---|---:|---:|---:|
| SDSS `asTrans` detector transforms | `152,523` | `61,739` | **`0 / 214,245`** |
| Independent VizieR catalog (remaining) | `2,806` | `284` | **`0 / 95,919`** |
| Local sidereal sweep phase (`>=12` neighbors, `>=5:1`) | `5,939` | `2,801` | — |
| **Total (`103` unsolved ambiguous)** | **`161,268` (`71.3%`)** | **`64,824` (`28.7%`)** | **`0` conflicts** |

## Direct SDSS DAS `fpC` Pixel Proof & Scientific Impact

- Direct forced photometry on raw SDSS DAS `fpC` frames recovers **`10/10`** reflected targets and **`4/4`** original-sign targets (`0.032 px` median / `0.110 px` max radial residual across `23` held-out frames; `435/444` synthetic `12σ` injections recovered vs `2/1,776` blank-sky controls).
- For tracklet `0d0c11` (stored in live MPC ITF at `00h 10m 25.13s, -00° 38' 16.9"` with East velocity `-0.100°/day`), four-filter SDSS `fpC` centroids at the reflected position (`23h 49m 35s`) measure **`+0.097 ± 0.011°/day`** (`χ² = 0.41` vs `96.99` stationary and `387.02` published ITF sign).
- Accounting for this reflection eliminates **`55 of 56`** spurious `>5σ` hyperbolic multi-station linkages in historical ITF linking (minimum residual jump `>= 6,889.89"`, minimum refit `RMS = 54.31"`) and explains why `161,268` real Stripe 82 asteroid/TNO tracklets fail to link in global pipelines.

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, includes `--live` MPC ITF checker):** https://github.com/Belzedar94/mpc-itf-stripe82-ra-reflection
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25183747
