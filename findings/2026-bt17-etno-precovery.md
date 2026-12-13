---
id: 2026-bt17-etno-precovery
name: "2026 BT17 (Extreme TNO Precovery)"
short_description: "11.17-yr, 6-opp, 3-telescope DECam + CFHT precovery of Rubin ETNO 2026 BT17 (a = 236.36 AU, q = 42.24 AU)"
subtitle: "Extreme TNO upgrade · a = 236.36 AU · q = 42.24 AU · i = 24.35° · 12 DECam W84 + 3 CFHT T14 + 21 Rubin X05 obs"
claim: "Archival precovery of the 1-opposition Vera C. Rubin (X05) Extreme Trans-Neptunian Object 2026 BT17 across 12 CTIO 4m DECam (W84) exposures (2015 Feb g+r, 2018 Feb g+z, 2020 Feb i, 2021 Mar i) and 3 consecutive CFHT 3.6m MegaPrime (T14) r-band exposures (2018 Dec 9) extends its 94-day arc (condition_code = 6) to 6 oppositions and 3 independent observatories over 11.17 years (36 observations, 8-planet N-body global RMS = 0.105 arcsec). The locked barycentric orbit collapses semi-major axis uncertainty by 81x to a = 236.360 +/- 0.076 AU and perihelion uncertainty by 274x to q = 42.2403 +/- 0.0004 AU (e = 0.82129 +/- 0.00006, i = 24.3522 deg, Omega = 204.0257 deg, omega = 288.3974 deg, varpi = 132.4231 deg, Q = 430.5 AU, P = 3,634 yr). All 15 archival single-exposure detections pass DQ = 0, PSF roundness, and same-filter OFF-epoch blank-sky controls (-1.9 to +0.9 sigma), and all 5 archival oppositions pass Leave-One-Opposition-Out (LOOO) blind prediction within 0.13-0.40 arcsec median."
claim_type: link
status: candidate
kind: detached-tno-precovery
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-13"
viewer: solar-orbit
coords:
  ra_deg: 156.736291
  dec_deg: -8.451025
  epoch_mjd: 61151.097743
identifiers:
  - "2026 BT17"
images:
  crosshair: false
  fov_arcsec: 12.4
  scale_label: "Archival ON-epoch (left) vs same-filter OFF-epoch blank sky (right), native detector WCS"
  cutout_label: "Single-exposure DECam (W84) and CFHT MegaPrime (T14) ON-epoch detections vs same-filter OFF-epoch blank sky across all 5 precovery oppositions"
  cutouts:
    - src: findings/assets/2026-bt17-etno-precovery/epoch_2015_r.webp
      label: "DECam r (86 s, W84) · 2015-02-18 · apSNR +7.9 · r = 23.48 · OFF 2018 r = 0.0 sigma"
    - src: findings/assets/2026-bt17-etno-precovery/epoch_2018a_z.webp
      label: "DECam z (97 s, W84) · 2018-02-25 · apSNR +5.7 · OFF 2015 z = 0.0 sigma (0/200 decoys)"
    - src: findings/assets/2026-bt17-etno-precovery/epoch_2018b_cfht.webp
      label: "CFHT MegaPrime r (90 s, T14) · 2018-12-09 · 3 obs · apSNR +8.4 · r = 23.63 · OFF DECam r = 0.0 sigma"
    - src: findings/assets/2026-bt17-etno-precovery/epoch_2020_i.webp
      label: "DECam i (90 s, W84) · 2020-02-06 · apSNR +5.1 · i = 23.16 · OFF 2021 i = +0.2 sigma"
    - src: findings/assets/2026-bt17-etno-precovery/epoch_2021_i.webp
      label: "DECam i (222 s, W84) · 2021-03-01 · 2 nights · apSNR +4.7 · i = 23.43 · OFF 2019 i = -0.3 sigma"
summary_rows:
  - label: orbit
    value: "a 236.36 AU · q 42.24 AU · e 0.821 · i 24.35°"
    dim: "Detached ETNO (Q = 430.5 AU, P = 3,634 yr, varpi = 132.42°, near 22:1 Neptune MMR)"
  - label: arc upgrade
    value: "94 days -> 11.17 yr (6 oppositions, 3 telescopes)"
    dim: "12 DECam W84 (2015/2018a/2020/2021) + 3 CFHT T14 (2018b) + 21 Rubin X05 (2026)"
  - label: precision gain
    value: "81x in a (±0.076 AU) · 274x in q (±0.0004 AU)"
    dim: "Global 8-planet N-body RMS = 0.105″ across 36 observations (vs condition_code 6)"
  - label: blind looo
    value: "5 / 5 archival oppositions pass (0.13-0.40″)"
    dim: "Drop 2015: 0.20″ · 2018a: 0.16″ · 2018b CFHT: 0.13″ · 2020: 0.40″ · 2021: 0.28″"
  - label: pixels & photometry
    value: "15 / 15 clean ON vs OFF across g, r, i, z"
    dim: "r = 23.48-23.97, g = 23.67-24.14, i = 23.16-23.76 (moderately red g-r ~ +0.4)"
viewer_data:
  export_pill: "2026 BT17 · Extreme TNO · a = 236.36 AU · q = 42.24 AU · 11.17 yr · 6 opp"
  obs_jd: 2461151.60
  el:
    a: 236.359752
    e: 0.821288
    i: 24.352170
    node: 204.025720
    peri: 288.397422
    M0: 1.605607
    n: 0.0002712338
---

## Summary

`2026 BT17` was discovered by the Vera C. Rubin Observatory (`X05`) in early 2026 and currently has only a single-opposition 94-day arc (`21` `X05` observations from `2026-01-17` to `2026-04-21`, MPC `condition_code = 6`, `0` archival observations). By recovering **15 single-exposure archival detections** across **two independent observatories** — **12 CTIO 4m DECam (`W84`)** exposures spanning `2015`, `2018 Feb`, `2020`, and `2021`, plus **3 consecutive CFHT 3.6m MegaPrime (`T14`)** exposures on `2018-12-09` (2018/2019 opposition) — we upgrade `2026 BT17` to a **6-opposition, 3-telescope, 11.17-year orbit** (`36` total observations, `8`-planet N-body global **RMS = `0.105"`**).

Only 21 multi-opposition Trans-Neptunian Objects with `a >= 200 AU` and `q >= 42 AU` currently appear in the MPC Distant catalog. Locking `2026 BT17` makes it roughly the **22nd confirmed multi-opposition detached Extreme TNO** in this regime (`a_bary = 236.360 +/- 0.076 AU`, `q_bary = 42.2403 +/- 0.0004 AU`, `Q = 430.5 AU`, `P = 3,634 yr`, `i = 24.352°`, `varpi = 132.42°`, adjacent to Neptune's `22:1` resonance at `236.08 AU`).

## Archival Detections & ON/OFF Controls (15 Single Exposures, 4 Bands `g, r, i, z`)

| Opp | Telescope (MPC) | Expnum (CCD) | UTC Midpoint | Band (Exp) | apSNR | Mag (AB) | OFF-Epoch Control | O-C (dRA, dDec) |
|---|---|---|---|---|---:|---:|---|---|
| 2015 | DECam (`W84`) | `411228` (`N27`) | `2015-02-18 00:48:41` | `g` (86s) | `+4.73` | `23.84` | `2018 g 130s`: `-0.1 / +0.4` | `+0.12", +0.11"` |
| 2015 | DECam (`W84`) | `411229` (`N27`) | `2015-02-18 00:50:36` | `r` (86s) | `+7.90` | `23.48` | `2018 r 100s`: `-0.0 / +0.6` | `+0.16", +0.03"` |
| 2015 | DECam (`W84`) | `411230` (`N27`) | `2015-02-18 00:52:30` | `g` (86s) | `+3.95` | `24.14` | `2018 g 130s`: `-0.1 / +0.4` | `-0.06", +0.13"` |
| 2015 | DECam (`W84`) | `411280` (`N27`) | `2015-02-18 02:30:13` | `g` (86s) | `+6.93` | `23.67` | `2018 g 130s`: `+0.8 / -0.6` | `-0.05", -0.15"` |
| 2015 | DECam (`W84`) | `411630` (`N27`) | `2015-02-19 00:43:43` | `r` (86s) | `+4.75` | `23.55` | `2018 r 100s`: `-0.2 / +0.2` | `+0.14", +0.06"` |
| 2015 | DECam (`W84`) | `411631` (`N27`) | `2015-02-19 00:45:38` | `g` (86s) | `+4.74` | `23.88` | `2018 g 130s`: `-0.5 / +0.6` | `-0.13", -0.01"` |
| 2015 | DECam (`W84`) | `412033` (`N27`) | `2015-02-20 00:40:25` | `r` (86s) | `+4.20` | `23.88` | `2018 r 100s`: `+0.3 / +0.4` | `-0.16", +0.05"` |
| 2018a | DECam (`W84`) | `720825` (`S8`) | `2018-02-13 05:40:10` | `g` (74s) | `+3.84` | — | `2018 g 139s`: `+0.9` | `+0.02", -0.06"` |
| 2018a | DECam (`W84`) | `725094` (`S18`) | `2018-02-25 01:42:24` | `z` (97s) | `+5.73` | — | `2015/16 z`: `+0.0 / -0.0` | `-0.06", -0.21"` |
| 2018b | CFHT (`T14`) | `2360418` (`ccd22`) | `2018-12-09 15:13:40` | `r` (90s) | `+8.38` | `23.63` | `2016/18 r`: `-1.9 / -0.0` | `+0.07", +0.25"` |
| 2018b | CFHT (`T14`) | `2360419` (`ccd22`) | `2018-12-09 15:15:52` | `r` (90s) | `+6.91` | `23.97` | `2016/18 r`: `-1.7 / -0.0` | `-0.03", +0.11"` |
| 2018b | CFHT (`T14`) | `2360420` (`ccd22`) | `2018-12-09 15:18:04` | `r` (90s) | `+7.62` | `23.68` | `2016/18 r`: `-1.7 / -0.0` | `-0.01", +0.01"` |
| 2020 | DECam (`W84`) | `930685` (`N28`) | `2020-02-06 07:08:44` | `i` (90s) | `+5.13` | `23.16` | `2021 i 111s`: `+0.2` | `+0.22", -0.30"` |
| 2021 | DECam (`W84`) | `970164` (`N12`) | `2021-03-01 07:04:22` | `i` (222s) | `+4.66` | `23.43` | `2019 i 90s`: `-0.3` | `-0.09", -0.21"` |
| 2021 | DECam (`W84`) | `975258` (`N7`) | `2021-03-21 03:08:27` | `i` (111s) | `+4.11` | `23.76` | `2021 i 222s`: `-0.2` | `-0.18", +0.02"` |

## 5-Fold Leave-One-Opposition-Out (LOOO) Blind Validation

Holding out each archival opposition completely and fitting the remaining 5 oppositions with the 8-planet N-body integrator blindly predicts the held-out detections to sub-arcsecond accuracy across the entire 11.17-year span:

- **Hold out `2015` (7 DECam obs):** train RMS `0.102"` -> blind median error **`0.199"`** (max `0.269"`)
- **Hold out `2018a` (2 DECam obs):** train RMS `0.104"` -> blind median error **`0.158"`** (max `0.237"`)
- **Hold out `2018b` (3 CFHT obs):** train RMS `0.103"` -> blind median error **`0.132"`** (max `0.272"`)
- **Hold out `2020` (1 DECam obs):** train RMS `0.096"` -> blind error **`0.403"`**
- **Hold out `2021` (2 DECam obs):** train RMS `0.100"` -> blind median error **`0.284"`** (max `0.285"`)

## Reproducibility, MPC ADES Status & Permanent Priority Receipts

- **GitHub Verification Repo (`v1.0.0`, 100% offline reproducible via `scripts/reproduce_all_numbers.py`):** https://github.com/Belzedar94/etno-2026-bt17-decam-cfht-precovery
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25167264
- **MPC ADES 2022 Submission Status:** Separate `W84` (12 obs) and `T14` (3 obs) ADES 2022 PSV files have been dry-run validated (`HTTP 200`) against `https://minorplanetcenter.net/submit_psv_test` and are ready for SARC archival pre-approval prior to production MPC submission.
