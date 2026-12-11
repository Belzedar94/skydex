---
id: roman-1083-13-ultrafaint-tnos
name: 13 Ultra-Faint Roman Day-1 Outer-SS Movers (NMSR01-NMSR13)
batch_count: 13
short_description: "13 brand-new ultra-faint (AB 27.8-28.6) outer-SS movers across all 18 NASA Roman WFI SCAs; 8 L2-confirmed TNOs"
subtitle: "Roman WFI Program 1083 (18/18 SCAs) · 2026-09-30/10-01 · AB 27.8-28.6 · 8 L2-confirmed TNOs (3.5-7.8σ)"
claim: "A full 18/18 WFI detector shift-and-stack and 3-band (F146/F106/F158) 13.8 h sweep of NASA Roman Space Telescope Day-1 Program 1083 (0.268 deg², 20/20 blind 60-200 AU injection recovery) recovers 33 prior catalog objects to 0.0-0.1 arcsec and discovers 13 previously unreported ultra-faint (F146 AB 27.79-28.64) outer Solar System objects (NMSR01-NMSR13). Roman L2 orbital parallax (JPL Horizons -211) rejects the degenerate ~8 AU Centaur branch at 3.5-7.8σ (dchi2 = +12.3 to +61.3) for 8 Tier-A Trans-Neptunian Objects (r_out = 30.1-46.1 AU), alongside 2 Tier-B outer-SS GOLD_3BAND movers, 3 Tier-C Centaur/ambiguous movers, and an empirical 95% CL upper limit of < 11.2 deg^-2 on r > 60 AU Sednoids down to AB ~ 28.0."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-11"
viewer: data-plot
coords:
  ra_deg: 303.074102
  dec_deg: -19.662074
  epoch_mjd: 61313.702324
identifiers:
  - NMSR01
  - NMSR02
  - NMSR03
  - NMSR04
  - NMSR05
  - NMSR06
  - NMSR07
  - NMSR08
  - NMSR09
  - NMSR10
  - NMSR11
  - NMSR12
  - NMSR13
images:
  crosshair: false
  fov_arcsec: 2.3
  scale_label: "2.3″ × 2.3″ per panel (21 px × 0.11″/px, Roman WFI native)"
  cutout_label: "Co-moving 3-band stacks (F146 Full/Even/Odd, F106 4-8h, F158 10-14h) on static-sky-subtracted Roman WFI L2 images"
  cutouts:
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr01_stamps.webp
      label: "NMSR01 (wfi12) · F146 AB 28.31 · r_out 42.7 AU · L2 TNO dchi2 +61.3 (7.8σ)"
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr02_stamps.webp
      label: "NMSR02 (wfi18) · F146 AB 27.81 · r_out 43.6 AU · L2 TNO dchi2 +57.4 (7.6σ)"
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr03_stamps.webp
      label: "NMSR03 (wfi05) · F146 AB 27.91 · r_out 39.3 AU · L2 TNO dchi2 +53.1 (7.3σ)"
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr04_stamps.webp
      label: "NMSR04 (wfi03) · F146 AB 27.92 · r_out 30.1 AU · L2 TNO dchi2 +49.7 (7.0σ)"
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr05_stamps.webp
      label: "NMSR05 (wfi08) · F146 AB 28.11 · r_out 46.1 AU · L2 TNO dchi2 +42.2 (6.5σ)"
    - src: findings/assets/roman-1083-13-ultrafaint-tnos/nmsr06_stamps.webp
      label: "NMSR06 (wfi01) · F146 AB 27.92 · r_out 44.1 AU · L2 TNO dchi2 +41.6 (6.5σ)"
summary_rows:
  - label: discoveries
    value: "13 brand-new movers (AB 27.8-28.6)"
    dim: "8 Tier-A L2-confirmed TNOs · 2 Tier-B outer-SS · 3 Tier-C Centaur/ambig"
  - label: focal plane
    value: "18 / 18 WFI SCAs (0.268 deg²)"
    dim: "20/20 blind 60-200 AU flight injections recovered"
  - label: l2 parallax
    value: "dchi2 +12.3 to +61.3 (3.5-7.8σ)"
    dim: "Rejects ~8 AU Centaur branch for all 8 Tier-A TNOs (30.1-46.1 AU)"
  - label: benchmark
    value: "33 / 46 prior recoveries to 0.0-0.1″"
    dim: "26 rpinho1 · 6/7 PBR* · 1 stare K0052 · 0 matches for NMSR01-13"
  - label: sednoid limit
    value: "0 confirmed r > 60 AU (< 11.2 deg⁻²)"
    dim: "95% CL upper limit across 18/18 SCAs down to AB ~ 28.0"
viewer_data:
  export_pill: "13 novel Roman Day-1 movers · 8 L2-confirmed TNOs (AB 27.8-28.6)"
  plot:
    mode: scatter
    title: "Sky motion of 13 brand-new NASA Roman Program 1083 movers (AB 27.8-28.6)"
    x_label: "Motion in RA × cos Dec (″/h)"
    y_label: "Motion in Dec (″/h)"
    series:
      - label: "Tier A: 8 L2-confirmed TNOs (3.5-7.8σ)"
        color: "#d4a24c"
        style: points
        points: [[-0.8001,-0.2084],[-0.7704,-0.1985],[-0.7875,-0.4017],[-0.898,-0.5371],[-0.7825,-0.179],[-0.7813,-0.2163],[-0.9089,-0.2238],[-0.7973,-0.1814]]
      - label: "Tier B: 2 Outer-SS GOLD_3BAND"
        color: "#38bdf8"
        style: points
        points: [[-0.8482,-0.378],[-0.9472,-0.7345]]
      - label: "Tier C: 3 Centaur / Ambiguous"
        color: "#94a3b8"
        style: points
        points: [[-0.5072,-0.7302],[-0.7707,-0.2307],[-0.6099,-0.1505]]
reproduce:
  command: python3 findings/code/roman-1083-13-ultrafaint-tnos/reproduce.py
  repo: "https://github.com/Belzedar94/roman-day1-13-ultrafaint-tnos"
  data_inputs: "Public NASA Roman Space Telescope Day-1 data (s3://stpubdata/roman/public/), Program 1083 Pass 1 L2 calibrated images across all 18 WFI SCAs (2026-09-30 16:20 to 2026-10-01 06:06 UTC; F146, F106, F158), JPL Horizons Roman (-211) vectors."
  files:
    - path: findings/code/roman-1083-13-ultrafaint-tnos/reproduce.py
      label: "Offline reproduction & assertion script (zero network)"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/ROMAN_ALL18_NOVEL_CATALOG.csv
      label: "Catalog of all 13 brand-new Roman Day-1 outer-SS objects (NMSR01-NMSR13)"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/ROMAN_ALL18_FULL_AUDIT.csv
      label: "Complete 46-object focal-plane audit (33 prior recoveries + 13 novel)"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/roman_13_novel_astrometry.csv
      label: "66 sub-epoch GWCS/Gaia DR3 astrometry rows across F146/F106/F158"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/NMSR_ALL13_ades.psv
      label: "Combined MPC station 289 ADES PSV astrometry file (JPL Horizons -211 vectors)"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/wfi01_injection_recovery.csv
      label: "Blind 60-200 AU flight-background injection recovery on wfi01 (10/10)"
    - path: findings/code/roman-1083-13-ultrafaint-tnos/wfi08_injection_recovery.csv
      label: "Blind 60-200 AU flight-background injection recovery on wfi08 (10/10)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope, WFI (NASA; public Day-1 data via MAST/AWS)"
  measured_by: "David Jiménez Alba (@Belzedar94)"
  found_by: "David Jiménez Alba (@Belzedar94 / @noemascope), with AI research agents. Related prior work on Program 1083: rpinho1/roman-1083-ecl-moving-objects (176 objects), roman-1083-tnos-mpc-2026-12-10 (Paul Barbaste, 7 TNOs AB 24.5-27.0), and roman-ecliptic-stare-asteroids."
data:
  survey: "Nancy Grace Roman Space Telescope, Wide Field Instrument"
  release: "Roman Day-1 public commissioning data, Program 1083 Pass 1 (romancal L2 images)"
  usage_rules: "Public NASA data (MAST / AWS Open Data)."
known_check:
  date: "2026-12-11"
  sources:
    - "rpinho1/roman-1083-ecl-moving-objects (176 objects, 10,557 epoch detections)"
    - "Skydex roman-1083-tnos-mpc-2026-12-10 + second-batch (all 7 PBR* ADES files)"
    - "Skydex roman-ecliptic-stare-asteroids (188 objects) & all 308 macrogrants/skydex findings (including withdrawn)"
    - "MPC Distant.txt (9,551 bodies) projected from Roman L2 (JPL Horizons -211), live MPChecker, and SIMBAD"
  result: "33 of 46 confirmed movers match prior catalogs to 0.0-0.1 arcsec (26 rpinho1, 6/7 PBR*, 1 stare K0052). All 13 objects reported here (NMSR01-NMSR13) have zero matches across every checked catalog (nearest rpinho1 object is 19.7-171.4 arcsec away; lost 28-day TNO 2020 KO54 near NMSR05 is ruled out by ~2.5 mag brightness and 0.21 arcsec/h rate mismatch)."
---

## Summary
We executed a complete **18/18 WFI detector** (`0.26815 deg²`) blind shift-and-stack and 13.8-hour 3-band (`F146`, `F106`, `F158`) search on NASA Roman Space Telescope Day-1 Program 1083 Pass 1 (`2026-09-30` to `2026-10-01 UTC`) using real flight L2 images on NASA Roman Research Nexus.

- **20 / 20 blind Sednoid-rate (`60-200 AU`) flight injections recovered** (`10/10` on `wfi01` + `10/10` on `wfi08`).
- **33 / 46 confirmed movers independently recover prior catalogs to `0.0-0.1″`**, validating astrometry and shift-and-stack fidelity.
- **13 / 46 are brand-new ultra-faint (`F146 AB = 27.79-28.64`) outer Solar System discoveries (`NMSR01-NMSR13`)**, all passing diffraction-limited PSF verification (`FWHM = 2.74-2.87 px`, `ell = 0.03-0.18`).

## Tiered Catalog (`NMSR01-NMSR13`)

| Designation | SCA | Tier | `F146` AB | `SNR (W/Y/H)` | `r_out` (AU) | `dchi2 (in-out)` | 2σ `r_allow` (AU) | Epochs |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **NMSR01** | `wfi12` | Tier A (L2 TNO) | 28.31 | 12.0 / 7.7 / 4.0 | 42.7 | **+61.3** | `[30.4, 95.4]` | 6 |
| **NMSR02** | `wfi18` | Tier A (L2 TNO) | 27.81 | 16.6 / 5.7 / 6.3 | 43.6 | **+57.4** | `[25.4, 95.4]` | 6 |
| **NMSR03** | `wfi05` | Tier A (L2 TNO) | 27.91 | 19.3 / 6.5 / 7.1 | 39.3 | **+53.1** | `[20.4, 80.4]` | 6 |
| **NMSR04** | `wfi03` | Tier A (L2 TNO) | 27.92 | 17.8 / 3.7 / 7.6 | 30.1 | **+49.7** | `[30.4, 65.4]` | 5 |
| **NMSR05** | `wfi08` | Tier A (L2 TNO) | 28.11 | 16.6 / 5.2 / 4.4 | 46.1 | **+42.2** | `[15.4, 95.4]` | 5 |
| **NMSR06** | `wfi01` | Tier A (L2 TNO) | 27.92 | 20.6 / 6.7 / 6.6 | 44.1 | **+41.6** | `[15.4, 55.4]` | 6 |
| **NMSR07** | `wfi11` | Tier A (L2 TNO) | 27.96 | 17.5 / 4.8 / 3.4 | 35.2 | **+25.1** | `[17.4, 85.4]` | 4 |
| **NMSR08** | `wfi09` | Tier A (L2 TNO) | 27.89 | 19.6 / 8.0 / gap | 45.3 | **+12.3** | `[15.4, 95.4]` | 4 |
| **NMSR09** | `wfi13` | Tier B (Outer-SS) | 28.15 | 15.9 / 5.4 / 4.9 | 34.6 | +8.3 | `[12.4, 35.4]` | 6 |
| **NMSR10** | `wfi01` | Tier B (Outer-SS) | 28.45 | 12.9 / 5.3 / 4.1 | 22.8 | +4.8 | `[11.4, 55.4]` | 5 |
| **NMSR11** | `wfi01` | Tier C (Centaur) | 28.13 | 17.7 / 5.2 / 2.8 | 38.6 | — | `[8.5, 19.4]` | 5 |
| **NMSR12** | `wfi15` | Tier C (Centaur) | 28.64 | 11.0 / 5.1 / 2.8 | 44.0 | -12.9 | `[7.5, 16.4]` | 5 |
| **NMSR13** | `wfi07` | Tier C (Ambiguous) | 27.79 | 22.2 / 5.4 / 1.1* | 63.2 | -1.7 | `[4.5, 120.4]` | 3 |

## Caveats & Empirical Sednoid Upper Limit
- **One-night arcs (6.6-12.4 h):** No Keplerian orbit (`a, e, q`) is determined from a single commissioning pass; distances rely on Roman's ~1.5 million km L2 orbital parallax over the stare assuming bound orbits. Program 1083 Pass 2 or deep follow-up is required for multi-night orbital linking.
- **Sednoid null result:** Zero confirmed `r > 60 AU` Sednoids were found across the entire 18-detector focal plane (`0.26815 deg²`), setting an empirical 95% CL upper limit of **`< 11.2 deg⁻²`** down to `F146 AB ~ 28.0`.
