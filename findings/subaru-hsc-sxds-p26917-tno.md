---
id: subaru-hsc-sxds-p26917-tno
name: "HSC-SXDS-26917 (Uncatalogued 2-Opposition TNO)"
short_description: "Uncatalogued 2-opposition Subaru HSC SXDS TNO (30 obs, 2014-2015, a = 47.07 AU, q = 37.86 AU, RMS = 0.041″)"
reproduce:
  repo: "https://github.com/Belzedar94/subaru-hsc-sxds-p26917-tno"
subtitle: "Uncatalogued Trans-Neptunian Object · a = 47.07 AU · q = 37.86 AU · i = 17.45° · 30 Subaru HSC T09 obs (2014-2015)"
claim: "Discovery and two-opposition orbital linkage of a previously uncatalogued faint Trans-Neptunian Object (HSC-SXDS-26917, r ~ 24.3 mag) across 30 calibrated Subaru 8.2m Hyper Suprime-Cam (MPC T09, HSC-SSP PDR3 SXDS) exposures spanning 6 nights and 480.88 days (2014-09-18 to 2016-01-12). A 16,384-clone barycentric N-body orbit fit (ESS = 14,709) achieves global RMS = 0.0412 arcsec (max residual 0.118 arcsec, chi2 = 16.10) with a = 47.071 +/- 0.047 AU, q = 37.861 +/- 0.065 AU, e = 0.1957, i = 17.4471 deg, and r = 39.022 AU. Leave-one-night-out blind prediction achieves 0.010-0.039 arcsec on 5 nights and 0.1304 arcsec worst-case, and full-season blind cross-prediction recovers 2014 from 2015 within 6.87 arcsec and 2015 from 2014 within 12.30 arcsec. Live MPC MPChecker (at both 2014 and 2015 epochs, r = 5 arcmin, V <= 27) and IMCCE SkyBoT (r = 9 arcmin) return 0 matching objects."
claim_type: discovery
status: candidate
kind: trans-neptunian-object
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: solar-orbit
coords:
  ra_deg: 35.898651
  dec_deg: -4.080381
  epoch_mjd: 57305.454158
identifiers:
  - "HSC-SXDS-26917"
images:
  crosshair: false
  fov_arcsec: 10.8
  scale_label: "Calibrated Subaru HSC-SSP PDR3 single-exposure cutouts (0.168 arcsec/px)"
  cutout_label: "Multi-epoch Subaru HSC detections of HSC-SXDS-26917 and barycentric orbit residual / LOO verification"
  cutouts:
    - src: findings/assets/subaru-hsc-sxds-p26917-tno/p26917_hsc_cutouts_2014_2015.webp
      label: "Six calibrated Subaru HSC single-exposure cutouts across g, i, y bands (S/N 5.5-23.7, m = 23.7-25.0)"
    - src: findings/assets/subaru-hsc-sxds-p26917-tno/p26917_orbit_residuals_loo.webp
      label: "30-observation barycentric fit (RMS = 0.0412″) and leave-one-night-out blind forecast (10.4-130.4 mas)"
summary_rows:
  - label: orbit
    value: "a 47.07 AU · q 37.86 AU · e 0.196 · i 17.45°"
    dim: "Hot classical / outer-belt TNO (r = 39.02 AU at MJD 57307.46, 16,384 clones, ESS = 14,709)"
  - label: astrometry
    value: "30 Subaru HSC (T09) obs · 6 nights · 480.9 d"
    dim: "2 oppositions (2014-09-18 to 2016-01-12), global RMS = 0.0412″, max residual = 0.118″"
  - label: blind loo
    value: "Worst night 0.130″ · full-season 6.87″ / 12.30″"
    dim: "5 of 6 held-out nights blindly forecast to 0.010″–0.039″; 2015 blindly predicts 2014 within 6.87″"
  - label: live novelty
    value: "0 matches in MPC MPChecker (2014 & 2015) & SkyBoT"
    dim: "Checked live 2026-12-14 (r = 5′ V<=27 MPChecker, r = 9′ SkyBoT); dry-run T09 ADES PSV ready"
viewer_data:
  export_pill: "HSC-SXDS-26917 · Uncatalogued 2-Opp TNO · a = 47.07 AU · q = 37.86 AU · RMS 0.041″"
  obs_jd: 2457307.9577
  el:
    a: 47.070424
    e: 0.195655
    i: 17.447086
    node: 136.436864
    peri: 291.081205
    M0: 336.365444
    n: 0.00305403
---

## Summary

`HSC-SXDS-26917` is a previously uncatalogued faint Trans-Neptunian Object (`r ≈ 24.3 mag`) discovered and linked across **two oppositions (`2014-09-18` to `2016-01-12`, `480.88`-day arc)** in **`30` calibrated Subaru 8.2m Hyper Suprime-Cam (`MPC T09`, HSC-SSP PDR3 SXDS)** exposures spanning `6` nights.

## Barycentric Orbit & Blind Cross-Validation

- **Barycentric elements (`16,384` importance-sampled clones, `ESS = 14,709`):** `a = 47.071 ± 0.047 AU`, `q = 37.861 ± 0.065 AU`, `e = 0.1957`, `i = 17.4471°`, `r = 39.0221 AU` at MJD `57307.4577`.
- **Global residual:** **`RMS = 0.0412"`**, `max = 0.1176"`, `χ² = 16.10`.
- **Leave-One-Night-Out blind forecasts:** MJD `56918`: `0.0104"`; `56922`: `0.0365"`; `56931`: `0.0391"`; `57305`: `0.0303"`; `57309`: `0.0323"`; `57399`: `0.1304"`.
- **Full-season blind cross-predictions:** fitting `2015` alone predicts `2014` within **`6.87"`**; fitting `2014` alone predicts `2015` within **`12.30"`**.

## Live Known-Object Checks (`2026-12-14`)

- **Live MPC `MPChecker` (`T09`, `r = 5'`, `V <= 27.0`):** `0` matches at `2014-09-18.44` (`02h 18m 45.62s, -04° 17' 59.5"`) and `0` matches at `2015-10-10.45` (`02h 23m 35.68s, -04° 04' 49.4"`).
- **IMCCE SkyBoT (`T09`/`568`, `r = 9'`):** `0` matches (nearest object is outer main-belt asteroid `2023 FW46` at `60.1"` moving `-27.9"/hr`).
- **MPC ADES status:** Dry-run `T09` ADES 2022 PSV included in the release repository (`reported_to: not yet`, pending SARC archival pre-approval).

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, 30 detections + dry-run ADES PSV):** https://github.com/Belzedar94/subaru-hsc-sxds-p26917-tno
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25183803
