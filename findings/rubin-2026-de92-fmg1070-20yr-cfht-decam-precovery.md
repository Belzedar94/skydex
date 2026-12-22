---
id: rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery
name: "Linking Rubin 2026 DE92 to Giorgi's FMG1070 (HSC0254) and Extending the Observed Arc to 20.19 Years with CFHT and DECam"
short_description: "Rubin 2026 DE92 linked to Giorgi FMG1070 (HSC0254), arc extended 2.94x to 20.19 yr (a=762.6 AU, q=50.85 AU)"
subtitle: "A·E2 [OBJ] & B·E1 [PHYS]: 78 CFHT/DECam/Rubin Positions (a = 762.64 +/- 0.46 AU, q = 50.8531 +/- 0.0004 AU) · 0.0559 arcsec RMS on 15 Held-Out Subaru Positions"
claim: "We establish the first explicit cross-identification between the Vera C. Rubin Observatory extreme trans-Neptunian object 2026 DE92 (discovered by Rubin X05; 10 positions over 126 days) and FMG1070 = HSC0254, whose prior 6.87-yr multi-year orbit (a = 763.3 +/- 1.5 AU, q = 50.8549 +/- 0.0017 AU) was published by Federico M. Giorgi on 13 December 2026 (doi:10.5281/zenodo.25157200) without an MPC designation, and we extend the observed arc 2.94x (+13.32 yr) to 20.19 yr (7,372.72 d) via Gaia-DR3-tied archival pixel-level precoveries in CFHT MegaCam (2006, 2016; 35 positions) and DECam (2013-2023; 33 positions). The resulting 78-position barycentric orbit (epoch JD 2461200.5 TDB, J2000 ecliptic: a = 762.64 +/- 0.46 AU, or 762.97 +/- 0.60 AU with a 50 mas common site-night floor; q = 50.8531 +/- 0.0004 AU; e = 0.93332; i = 24.0313 deg; chi2 = 146.7 / 150; radial RMS 0.1405 arcsec) predicts all 15 held-out Subaru/HSC positions in Giorgi's Table S4 (unused in the fit) to 0.0559 arcsec radial RMS (chi2 = 9.2 / 30), while Giorgi's 18 positions predict the 10 Rubin observations (chi2 = 9.5 / 20) and the 32 CFHT 2006 detections (chi2 = 49.6 / 64). Joint track S/N is 64.8 across 117/126 usable frames vs max 16.7 across 2,572 shifted control tracks, and 47/48 on-time forced photometry frames exceed the maximum (2.58 sigma) of 216 off-time static-sky measurements (A · E2 · [OBJ]). In 300-Myr 4-giant-planet integrations (80 clones), the central 68% semimajor-axis span widens to 130.9 AU compared to 1.1 AU with a massless Neptune, confirming active Neptune-driven diffusion rather than a detached Sednoid orbit (B · E1 · [PHYS]). Across three independent GPT-6.3 Astra (max) referee rounds (archived verbatim), Astra independently reproduced the full 78-position orbit to 23 nano-arcseconds, verified 0.055879 arcsec Subaru holdout RMS, 174/174 Cold 1T == 4T byte-exact replay, 254/254 evaluator tests, 225/225 shipped tamper rejections, and confirmed both scientific grades, while noting two non-scientific parser/verifier fuzzing edge cases (mixed-case rmsCorr key and malformed 10^310 integer / Unicode-string .npz verifier inputs) transparently disclosed in ASTRA_AUDIT_R3.md."
claim_type: characterization
status: candidate
known_host: true
kind: extreme-tno-precovery-and-cross-identification
uat:
  - "Trans-Neptunian objects"
  - "Astrometry"
  - "Orbit determination"
  - "Outer solar system"
  - "Solar system astronomy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-22"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery"
coords:
  ra_deg: 174.0985264
  dec_deg: 2.4176314
  epoch_mjd: 61220.9716
identifiers:
  - "2026 DE92"
  - "FMG1070"
  - "HSC0254"
  - "X05-Rubin-2026-DE92"
images:
  figure: findings/assets/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/fig2_orbit.webp
  crosshair: false
  scale_label: "20.19-yr (78-position) barycentric orbit residuals across CFHT (2006, 2016), DECam (2013-2023), and Rubin (2026), pre-CFHT 2006 holdout check, and 15 held-out Subaru/HSC positions (Giorgi 2026, 0.0559 arcsec RMS)"
  cutout_label: "Archival CFHT & DECam Stamps (68 Positions), 20.19-Yr Orbit Residuals & Subaru Holdout, 2,572 Shifted-Track & Off-Time Controls, and 300-Myr Neptune Diffusion"
  cutouts:
    - src: findings/assets/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/fig1_stamps.webp
      label: "All 68 archival CFHT (2006, 2016) and DECam (2013-2023) matched-filter S/N stamps (18 arcsec, north up, east left) along the single orbit of 2026 DE92 = FMG1070 (credit: Rubin Observatory & F. M. Giorgi doi:10.5281/zenodo.25157200)"
    - src: findings/assets/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/fig2_orbit.webp
      label: "Residuals of all 78 positions (chi2 = 146.7 / 150, 0.1405 arcsec RMS), 2006 CFHT blind holdout ellipses and 11 night means, plus 15 held-out Subaru/HSC positions from Giorgi (2026) predicted to 0.0559 arcsec RMS"
    - src: findings/assets/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/fig3_controls.webp
      label: "Shifted-track control test (target S/N 64.8 vs max 16.7 across 2,572 tracks) and off-time static-sky forced photometry (47/48 on-time frames exceed max 2.58 sigma of 216 off-time checks)"
    - src: findings/assets/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/fig4_dynamics.webp
      label: "Barycentric (a, q) context among known a > 240 AU TNOs and 300-Myr clone evolution showing 130.9 AU central 68% spread under Neptune vs 1.1 AU with a massless Neptune"
summary_rows:
  - label: cross-id & arc
    value: "A · E2 · [OBJ] (20.19 yr, 78 pos)"
    dim: "Links Rubin 2026 DE92 to Giorgi FMG1070 = HSC0254 (+13.32 yr / 2.94x over 6.87-yr prior orbit; 0.0559 arcsec RMS on 15 held-out Subaru pos)"
  - label: barycentric orbit
    value: "a = 762.64 +/- 0.46 AU · q = 50.8531 AU"
    dim: "e = 0.93332, i = 24.0313 deg, chi2 = 146.7 / 150; 35 CFHT + 33 DECam + 10 Rubin; 762.97 +/- 0.60 AU with 50 mas night floor"
  - label: 300-myr dynamics
    value: "B · E1 · [PHYS] (130.9 AU spread)"
    dim: "Neptune-driven diffusion (130.9 AU central 68% vs 1.1 AU massless Neptune); active diffuser, not a detached Sednoid"
  - label: astra r3 audit
    value: "Grades Confirmed · 23 nas Parity"
    dim: "174/174 Cold 1T==4T byte-exact, 254/254 eval + 225/225 tamper PASS; 2 non-scientific parser fuzzing notes disclosed in ASTRA_AUDIT_R3.md"
---

## Summary & Credit

- **Discovery and designation (`2026 DE92`):** Vera C. Rubin Observatory (`X05`, 2026; 10 detections over `126 d`).
- **Prior multi-year orbit (`FMG1070 = HSC0254`):** Federico M. Giorgi (13 December 2026, [doi:10.5281/zenodo.25157200](https://doi.org/10.5281/zenodo.25157200); `18` Subaru/HSC + DECam positions over `6.87 yr`, `a = 763.3 +/- 1.5 AU`, `q = 50.8549 +/- 0.0017 AU`, without an MPC designation).
- **This work:** First explicit cross-identification linking `2026 DE92` to `FMG1070 = HSC0254`, plus Gaia-DR3-tied archival pixel-level precovery in **CFHT MegaCam (`2006, 2016`; `35` positions)** and **DECam (`2013-2023`; `33` positions)** extending the observed arc `2.94x` to **`20.19 yr` (`78` unique positions)**.
- **Permanent Zenodo Archive (`v1.0.0`, 173 sealed files + Astra R1-R3 audits):** [10.5281/zenodo.25542628](https://doi.org/10.5281/zenodo.25542628)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/releases/tag/v1.0.0](https://github.com/Belzedar94/rubin-2026-de92-fmg1070-20yr-cfht-decam-precovery/releases/tag/v1.0.0)

## Key Measurements & Independent Verification (`GPT-6.3 Astra max` R1-R3)

| Orbit / Test | Positions / Metric | Result | Scale v1.0 Grade |
|---|---|---|---|
| **20.19-Yr Combined Barycentric Orbit** | `35` CFHT + `33` DECam + `10` Rubin (`7,372.72 d`) | **`a = 762.64 +/- 0.46 AU`**, **`q = 50.8531 +/- 0.0004 AU`**, `chi2 = 146.7 / 150` (`0.1405"` radial RMS; `762.97 +/- 0.60 AU` with 50 mas night floor) | **`A · E2 · [OBJ]`** |
| **Held-Out Subaru/HSC Cross-Check** | `15` Subaru positions (Giorgi Table S4, unused in fit) | Predicted to **`0.0559"` radial RMS** (`chi2 = 9.2 / 30`; Astra R3 independent fit: `0.055879"`, `23 nano-arcsec` max diff) | Independent Validation |
| **Shifted-Track & Off-Time Controls** | `2,572` shifted tracks / `216` off-time checks | Track `S/N = 64.8` vs max control `16.7`; `47/48` on-time frames exceed max off-time `2.58 sigma` | Null Controls |
| **300-Myr Neptune Diffusion** | `80` nominal clones vs `30` massless-Neptune clones | Central `68%` span **`130.9 AU`** vs **`1.1 AU`** (massless Neptune); confirms active Neptune-driven diffusion | **`B · E1 · [PHYS]`** |

**Transparent Software Disclosure (`ASTRA_AUDIT_R3.md`):** Across three independent `GPT-6.3 Astra (max)` rounds (all archived verbatim), Astra confirmed both scientific grades (`A · E2 · [OBJ]` and `B · E1 · [PHYS]`), independently reproduced the `20.19-yr` orbit to `23 nano-arcseconds`, verified `174/174` Cold `1T == 4T` byte-exact files, `254/254` evaluator tests, `225/225` shipped tamper rejections, and `0` competing linkages on live SkyDex, while flagging two non-scientific parser/verifier fuzzing notes (`rmsCorr` mixed-case key in `prospective/evaluate.py`, and malformed `10^310` integer / Unicode-string `.npz` / post-re-pinned verifier tests) plus four short plot error bars obscured by markers. None affect any astrophysical measurement or cold replay.
