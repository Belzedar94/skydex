---
id: jwst-ember-cosmos-830404
name: "EMBER-COSMOS-830404 (CW-LRD-692866): JWST GO 7076 z = 5.51462 Spectroscopy & Pre-Background Blueshifted H-alpha Absorption"
short_description: "JWST GO 7076 z=5.51462 spectroscopy and blueshifted H-alpha absorption in compact red source EMBER-COSMOS-830404"
subtitle: "JWST PID 7076 G395M + PRISM + PID 1727/5893 NIRCam & MIRI · 0/64 matched Cholesky nulls · Cross-model certified A · E2 · [PHYS]"
claim: "Reports an offline-reproducible JWST Cycle 4 GO PID 7076 (EMBER) NIRSpec G395M/PRISM spectroscopic and 9-band NIRCam+MIRI (PID 1727/5893) characterization of the compact red source EMBER-COSMOS-830404 (ICRS RA = 149.89525791 deg, Dec = +2.32074556 deg), previously photometrically selected and displayed as CW-LRD-692866 / COS-692866 by Akins et al. (2024/2025, arXiv:2406.10341; public ungraded DJA v4 extractions archived offline here). Measures systemic redshift z_sys = 5.51462 +- 0.00027 from [O III] 4959/5007 (5.51471 AR(1) free doublet; 5.51482 in pre-background equal-weight rate 1+2; 5.51472 in DJA) and identifies non-Gaussian broad H-alpha wings with a reproducible blueshifted absorption deficit (v_abs = -195.8 to -136.1 km/s across all 7 full-window reductions) that survives in a genuine pre-background MAST nrs2_rate.fits (00002 - 00001) difference excluding Nod 3 and pipeline nod background subtraction completely. Using a single identical non-target-warm-started scoring function (stat_of) across target, nulls, and injections yields 0/64 Cholesky nulls and 16/16 injections in both L3 (cal T = 115.74 vs max null -11.15) and equal-weight rate 1+2 (cal T = 64.96 vs max null 1.95). Forced 9-band NIRCam+MIRI photometry (0.1768-3.1848 um rest) confirms steep UV-to-optical contrast (F277W/F200W = 8.37 +- 2.89; DJA PRISM ratio 4.57), marginal MIRI F1000W flux (546.3 +- 174.5 nJy orig / +- 182.3 nJy matched sky), and F2100W nondetection (-1,478.7 +- 4,097.8 / 4,715.3 nJy), with 0 Chandra CSC 2.2/Table 5 or VLA-COSMOS 3 GHz detections. Any dense-envelope BH* physical origin remains conditional (A · E1 · [PHYS]) because Lorentzian+absorption (LA, chi2 = 225.57) slightly beats exponential+absorption (EA, 228.96), F1000W/F770W (0.602 +- 0.201, 1.88s/1.79s) does not prove a Rayleigh-Jeans tail, and a stepped attenuated disk (S5b, chi2 = 3.95) ties step x Planck S1 (3.89). Certified byte-exact across dual hostile audits (Gemini 4 Neon Pass 5 + GPT-6.3 Astra max Round 3) as Primary A · E2 · [PHYS] | Conditional A · E1 · [PHYS]."
claim_type: discovery
status: candidate
kind: spectroscopic-characterization
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-15"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-ember-cosmos-830404"
coords:
  ra_deg: 149.89525791
  dec_deg: 2.32074556
identifiers:
  - "EMBER-COSMOS-830404"
  - "CW-LRD-692866"
  - "COS-692866"
  - "[PFF2025] 692866"
  - "jw07076-o005_s000830404"
images:
  figure: findings/assets/jwst-ember-cosmos-830404/figure.webp
  crosshair: false
  scale_label: "JWST NIRCam + MIRI 9-band continuum (0.1768-3.1848 um rest) & NIRSpec GO 7076"
  cutout_label: "9-Band SED & Rivals, G395M Broad H-alpha Absorption & Controls, and 2D Nods / Pre-Background Rate Forensics"
  cutouts:
    - src: findings/assets/jwst-ember-cosmos-830404/figure.webp
      label: "9-band forced JWST NIRCam+MIRI continuum of EMBER-COSMOS-830404 at z = 5.51462 comparing descriptive step x Planck (S1, chi2 = 3.89) and competing stepped attenuated disk (S5b, chi2 = 3.95) alongside MIRI F1000W/F2100W cutouts and frozen prospective F1280W/F1500W/F1800W benchmarks"
    - src: findings/assets/jwst-ember-cosmos-830404/halpha.webp
      label: "JWST NIRSpec G395M broad H-alpha profile and blueshifted absorption deficit (-195.8 to -136.1 km/s across 7 reductions), tied scalar [O III]/H-beta fit, continuous optical-depth profiles, and matched Cholesky null/injection diagnostics (0/64 nulls, 16/16 injections in both L3 and rate 1+2)"
    - src: findings/assets/jwst-ember-cosmos-830404/diagnostics.webp
      label: "2D NIRSpec slit traces, positive-beam pre-background nrs2_rate.fits (00002 - 00001) verification excluding Nod 3 and shared pipeline subtraction, schematic col-799 DQ proxy, and fixed-phase injected PSF width intervals"
summary_rows:
  - label: spectroscopy
    value: "z_sys = 5.51462 +- 0.00027 · v_abs = -195.8 to -136.1 km/s"
    dim: "JWST GO 7076 G395M + pre-background rate 2-1 + DJA; 70 fits (LA 225.57 vs EA 228.96)"
  - label: matched controls
    value: "0/64 nulls · 16/16 injections (L3 & rate 1+2)"
    dim: "Single non-target-warm-started stat_of (cal T = 115.74 / 64.96 vs max null -11.15 / +1.95)"
  - label: continuum & scope
    value: "9-band NIRCam+MIRI · S1 3.89 vs Stepped Disk S5b 3.95"
    dim: "F1000W 546 nJy (+3.00s matched), F2100W -1,479 nJy; BH* origin conditional (A · E1)"
  - label: cross-model audit
    value: "Primary A · E2 · [PHYS] | Conditional A · E1 · [PHYS]"
    dim: "Neon XHigh Pass 5 + GPT-6.3 Astra max R3; 55/55 SHA-256 byte-exact; Zenodo 25252462"
---

## Summary & Observational Scope

In the compact red source **`EMBER-COSMOS-830404`** (`jw07076-o005_s000830404`, ICRS `RA = 149.89525791 deg`, `Dec = +2.32074556 deg`), previously photometrically selected and shown as `CW-LRD-692866` / `COS-692866` by Akins et al. (2024/2025, `arXiv:2406.10341`), public JWST Cycle 4 GO `PID 7076` (`EMBER`) NIRSpec `G395M` & `PRISM` spectra combined with `PID 1727` (`COSMOS-Web`) & `PID 5893` (`COSMOS-3D`) NIRCam/MIRI imaging establish:

- **Systemic Redshift (`[O III] 4959/5007`):** `z_sys = 5.514618 +/- 0.000265` (L3 scalar; `5.514708 +/- 0.000202` AR(1) free doublet; `5.514822` pre-background equal-weight `rate 1+2`; `5.514718` frozen public DJA v4 extraction).
- **Pre-Background Blueshifted Broad H-alpha Absorption:** Broad H-alpha shows non-Gaussian wings and a reproducible blueshifted deficit (`v_abs = -195.8 to -136.1 km/s` across all `7` full-window reductions). Direct differencing of raw MAST pre-background `nrs2_rate.fits` (`00002 - 00001` on subarray `(276, 1398)`) removes Nod 3 (where `row 12` carries `DO_NOT_USE`) and shared pipeline nod background subtraction (`SCI * PATHLOSS_PS` sum `0.00254` vs `120.39 nJy`), recovering the deficit in equal-weight `rate 1+2` (`201` ch) and strict positive-beam `rows 20-22` `JUMP+DNU`-vetoed `rate 2-1` (`136` ch).
- **Single-Evaluator Matched Cholesky Controls & Full `7 x 10 = 70` Model Suite:** Passing target, `64` `GG` nulls, and `16` `LA` injections through one identical non-target-warm-started `stat_of` evaluator yields **`0/64` nulls and `16/16` injections** in both L3 (`cal T = 115.74` vs max null `-11.15`; `10 km/s` prod `115.87`) and equal-weight `rate 1+2` (`cal T = 64.96` vs max null `1.95`; prod `65.02`). Across all `7` reductions, absorbed profiles decisively beat unabsorbed `GG`, `EE`, and `3G`, while Lorentzian+absorption (`LA`, `chi2 = 225.57`) slightly beats exponential+absorption (`EA`, `228.96`) at equal `k = 9`, retiring electron-scattering uniqueness.
- **9-Band NIRCam+MIRI Continuum & Conditional Physical Scope (`A · E1 · [PHYS]`):** Forced photometry (`0.1768-3.1848 um` rest) confirms a steep rest-UV to rest-optical contrast (`F277W/F200W = 8.37 +/- 2.89`; DJA PRISM ratio `4.57`, crossing `3.40`; exact `S_REGION` geometry places `Classic 949534` `+1.536"` off-slit), marginal `MIRI F1000W` (`546.3 +/- 174.5` orig / `+/- 182.3 nJy` matched sky, `F1000W/F770W = 0.602 +/- 0.201`, `1.88s/1.79s` longward of the `6.995 um` `f_nu` peak), `F2100W` nondetection (`-1,478.7 +/- 4,097.8 / 4,715.3 nJy`), and `0` Chandra (`J/ApJ/819/62/table5`, `CSC 2.2`) or VLA-COSMOS 3 GHz (`-4.251 +/- 2.211 uJy/beam`) counterparts. Because a stepped attenuated disk (`S5b`, `chi2 = 3.95`, `k = 5`) ties the descriptive step x Planck model `S1` (`chi2 = 3.89`, `k = 4`) and cool `300-600 K` dust remains unconstrained, a dense-envelope `BH*` origin remains conditional (`A · E1`) pending a new `G395H` visit and deeper `F1280W/F1500W/F1800W` MIRI imaging.

## Permanent Links & Dual Cross-Model Certification

- **Zenodo Permanent DOI (Complete `55/55` Raw Archival Bundle):** https://doi.org/10.5281/zenodo.25252462
- **Public GitHub Repository (`v1.0.0`):** https://github.com/Belzedar94/jwst-ember-cosmos-830404
- **100% Offline Byte-Exact Verification (`55/55` `manifest.sha256`):** `OPENBLAS_NUM_THREADS=1 python -B -W error::RuntimeWarning verify_offline.py` reproduces `verification_summary.json` (`87a2ab00c62e5455c2a1b1cc689cdb816b40f27b60b23b3c3c3a48ded88071de`) and all three PNG plates byte-for-byte with exit code `0` and `0`-byte `stderr`. Independently certified by **Gemini 4 Neon (XHigh)** (Pass 5) and **OpenAI GPT-6.3 Astra (max)** (Round 3 `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`).
