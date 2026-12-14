---
id: euclid-vis-58931-l2-mover
name: "EUC-VIS-58931 (Uncatalogued Euclid-L2 Moving Object)"
short_description: "Uncatalogued mag 25.0 moving object recovered across 33 ESA Euclid VIS L2 exposures (6 dates, a ~ 5.68 AU)"
subtitle: "Uncatalogued Euclid VIS L2 mover · 33 obs across 6 UTC dates · a ~ 5.68 AU · 20/22 long trails vs 0/176 null controls"
claim: "Discovery and blind long-exposure pixel confirmation of a previously uncatalogued faint moving Solar System object (EUC-VIS-58931, VIS mag ~ 24.9-25.3) in ESA Euclid Q1/DR1 VIS imaging from Sun-Earth L2. Across 33 astrometric measurements spanning 6 UTC dates (2024-11-22 to 2024-11-26, 4.731-day arc), the L2 orbit fits with global RMS = 0.04075 arcsec (max residual 0.107 arcsec), heliocentric 1/a = +0.1761 AU^-1 (a ~ 5.68 AU, e = 0.174, Delta ~ 4.80 AU), and worst leave-one-date-out error 0.097 arcsec (1/a across all 6 LOO subsets +0.1669 to +0.1893 AU^-1). Independent pre-registered 560.5s VIS long-exposure forced trail photometry (1.85 arcsec trails) recovers 20/22 on-trail detections >= 5 sigma (median S/N = 8.09) vs 0/132 cross-track shifted controls, 0/22 inverted-velocity controls, and 0/22 stationary controls (248/260 blind synthetic injections recovered vs 0/260 blanks), while 89.5s short exposures recover 23/23 direct vs 0/138 shifted controls. Full MPCORB propagation to Euclid L2 (nearest 82.3 arcsec) and JPL Horizons Euclid-L2 (500@-680) propagation of all 12 nearest SkyBoT bodies (nearest 359.5 arcsec) return 0 matches."
claim_type: discovery
status: candidate
kind: solar-system-moving-object
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
coords:
  ra_deg: 149.955850
  dec_deg: 3.085514
  epoch_mjd: 60636.998117
identifiers:
  - "EUC-VIS-58931"
reproduce:
  repo: "https://github.com/Belzedar94/euclid-vis-58931-l2-mover"
images:
  figure: findings/assets/euclid-vis-58931-l2-mover/euclid_58931_vis_long_cutouts.webp
  crosshair: false
  fov_arcsec: 5.3
  scale_label: "ESA Euclid VIS 560.5s long-exposure cutouts (0.10 arcsec/px, 1.85 arcsec motion trail)"
  cutout_label: "Direct 560.5s Euclid VIS trail cutouts of EUC-VIS-58931 and blind control / injection calibration"
  cutouts:
    - src: findings/assets/euclid-vis-58931-l2-mover/euclid_58931_vis_long_cutouts.webp
      label: "Six independent 560.5s Euclid VIS cutouts showing the 1.85″ moving trail dead-center (S/N 8.6-11.8)"
    - src: findings/assets/euclid-vis-58931-l2-mover/euclid_58931_controls_calibration.webp
      label: "Long-exposure controls: 20/22 on-trail >=5σ vs 0/176 static/reverse/cross-track nulls; 511/531 blind injections vs 0/531 blanks"
summary_rows:
  - label: l2 orbit
    value: "a ~ 5.68 AU · e 0.174 · Δ ~ 4.80 AU · RMS 0.041″"
    dim: "33 detections across 6 UTC dates (4.731 d); LOO 1/a = +0.167..+0.189 AU^-1, worst LOO 0.097″"
  - label: long vis trails
    value: "20 / 22 on-trail >= 5σ (median S/N = 8.09)"
    dim: "560.5s exposures (1.85″ trail) vs 0/132 cross-track, 0/22 reversed, 0/22 stationary controls"
  - label: short & blind cal
    value: "23 / 23 short direct · 511 / 531 blind injections"
    dim: "0/138 short cross-track controls; 0/531 matched blank-sky false positives"
  - label: l2 novelty
    value: "0 matches in MPCORB & Horizons Euclid-L2"
    dim: "Nearest MPCORB at L2: 82.3″; nearest Horizons 500@-680 SkyBoT body: 359.5″ (2014 RO91)"
---

## Summary

`EUC-VIS-58931` is a previously uncatalogued faint moving Solar System body (`VIS mag ≈ 24.9–25.3`) recovered across **`33` ESA Euclid VIS observations spanning `6` UTC dates (`2024-11-22` to `2024-11-26`, `4.731`-day arc)** from the Sun-Earth L2 point.

## Independent Long-Exposure (`560.5 s`) Trail Proof

Because the object moves across **`1.85"`** (`~18.5` VIS pixels) during each `560.5 s` long exposure, pre-registered matched-filter photometry cleanly separates genuine motion from any stationary background source:

| Test (`S/N >= 5.0`) | Long (`560.5 s`) | Short (`89.5 s`) |
|---|---:|---:|
| **Direct on-trail prediction** | **`20 / 22`** (median `S/N = 8.09`) | **`23 / 23`** (median `S/N = 6.49`) |
| **6 Cross-track shifted controls (`±21..54 px`)** | **`0 / 132`** (`0.0%`) | **`0 / 138`** (`0.0%`) |
| **Inverted velocity control (`reverse`)** | **`0 / 22`** (`0.0%`) | — |
| **Stationary sky position (`static`)** | **`0 / 22`** (`0.0%`) | `22 / 23` *(0.30" short trail)* |
| **Blind synthetic trail injections** | **`248 / 260`** (`95.4%`) | **`263 / 271`** (`97.0%`) |
| **Matched blank-sky controls** | **`0 / 260`** (`0.0%`) | **`0 / 271`** (`0.0%`) |

## Live Euclid-L2 Novelty Verification (`2026-12-14`)

- Full MPCORB propagation to Euclid's L2 state vector yields **`0` matches** (nearest known body `82.3"` away).
- JPL Horizons topocentric Euclid-L2 (`500@-680`) propagation of all 12 nearest IMCCE SkyBoT bodies within `0.5°` confirms **`0` matches** (closest is Hilda asteroid `2014 RO91` at `359.5"`).

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, full orbit fit + 382-row control table):** https://github.com/Belzedar94/euclid-vis-58931-l2-mover
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25184018
