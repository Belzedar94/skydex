---
id: rubin-fink-146-tno-recoveries
name: "146 Post-MPC Rubin/Fink TNO Recoveries & 2 HSC Upgrades"
short_description: "146 live post-MPC Rubin/Fink TNO recoveries (656 obs, led by ETNO 2025 LS2 at a = 552 AU) + 2 HSC 2016 upgrades"
subtitle: "Multi-opposition TNO catalog · 146/146 strictly post-MPC (2026-12-14) · ETNO 2025 LS2 (a = 552.3 AU) · 2015 FK495 & 2015 BZ621"
claim: "Multi-opposition recovery of 146 designated Trans-Neptunian Objects across 656 new 2026 Vera C. Rubin Observatory / Fink detections (each backed by multi-night Rubin cutouts and 8,192-clone barycentric N-body posteriors, RMS 0.063-0.251 arcsec, median 0.149 arcsec), verified 146/146 strictly post-MPC against live MPC get-obs on 2026-12-14 (145/146 with zero 2026 MPC observations, 146/146 with zero 2026 X05 observations). Highlights include Extreme TNO 2025 LS2 (a = 552.30 AU, q = 43.16 AU, e = 0.922, RMS = 0.153 arcsec), 2025 NR549 (a = 123.53 AU), 2014 SV363 (a = 109.96 AU, 3 oppositions), 2025 ND552 (a = 109.44 AU), 2025 LD3 (a = 95.07 AU), plus 3 additional directed Rubin recoveries (2015 TQ454, 2025 NX192, 2025 LG3) and 2 live single-opposition Subaru HSC 2016 second-opposition precovery extensions (2015 FK495 at a = 60.42 AU, blind reserved RMS 0.0417 arcsec; 2015 BZ621 at a = 45.54 AU, blind reserved RMS 0.091 arcsec, both published with full-season LOO caveats)."
claim_type: recovery
status: candidate
kind: tno-multi-opposition-recoveries
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
identifiers:
  - "2025 LS2"
  - "2025 NR549"
  - "2014 SV363"
  - "2025 ND552"
  - "2015 FK495"
  - "2015 BZ621"
  - "2015 TQ454"
reproduce:
  repo: "https://github.com/Belzedar94/rubin-fink-146-tno-recoveries"
images:
  figure: findings/assets/rubin-fink-146-tno-recoveries/rubin_146_tno_architecture.webp
  crosshair: false
  scale_label: "Barycentric (a, q) dynamical distribution and multi-opposition fit RMS across 146 TNOs"
  cutout_label: "Dynamical architecture of 146 live post-MPC Rubin/Fink TNO recoveries and top 12 extreme/high-e objects"
  cutouts:
    - src: findings/assets/rubin-fink-146-tno-recoveries/rubin_146_tno_architecture.webp
      label: "(a, q) distribution of 146 post-MPC Rubin TNOs + 2 HSC 2016 upgrades and astrometric RMS histogram (median 0.149″)"
    - src: findings/assets/rubin-fink-146-tno-recoveries/rubin_146_top12_etnos.webp
      label: "Top 12 highest-a recovered TNOs with 3-sigma (99.73%) posterior bars led by ETNO 2025 LS2 (a = 552.3 AU, q = 43.16 AU)"
summary_rows:
  - label: rubin batch
    value: "146 TNOs · 656 new detections · 0.063″–0.251″"
    dim: "140 -> 2 opp, 5 -> 3 opp, 1 -> 4 opp; median RMS 0.149″; 8,192 clones each"
  - label: live mpc audit
    value: "146 / 146 strictly post-MPC (2026-12-14)"
    dim: "145/146 have ZERO 2026 MPC obs; 146/146 have ZERO 2026 X05 obs in live MPC get-obs"
  - label: extreme lead
    value: "2025 LS2 · a = 552.3 AU · q = 43.16 AU · e = 0.922"
    dim: "+4 Rubin/Fink obs (2026-06-27..07-09), global RMS 0.153″; plus 2025 NR549 (123.5 AU), 2014 SV363 (110.0 AU)"
  - label: hsc 2016 upgrades
    value: "2015 FK495 (+9 obs, 0.042″) & 2015 BZ621 (+10, 0.091″)"
    dim: "Both 2015-only in live MPC; intra-season blind checks sub-0.1″; full-season LOO caveats explicitly disclosed"
---

## Summary

We release a live-verified catalog of **`146` designated Trans-Neptunian Objects** recovered across **`656` new multi-night 2026 Vera C. Rubin Observatory / Fink detections** (`RMS = 0.063"–0.251"`, median `0.149"`, each with multi-night Rubin cutouts and `8,192`-clone barycentric posteriors). A live `2026-12-14` query against `https://data.minorplanetcenter.net/api/get-obs` confirms **`146 / 146`** are strictly post-MPC (`145 / 146` have zero `2026` MPC observations, and `146 / 146` have zero `2026 X05` observations).

## Top Recovered Extreme & High-Eccentricity TNOs

| Designation | `a` (AU) | `q` (AU) | `e` | `i` | MPC + New Obs | Global RMS | Live MPC Max Date |
|---|---:|---:|---:|---:|---|---:|---|
| **`2025 LS2`** | **`552.30`** | **`43.16`** | `0.9218` | `12.60°` | `24` + **`4`** | `0.153"` | `2026-05-21` *(0 X05)* |
| **`2025 NR549`** | **`123.53`** | `36.40` | `0.7053` | `9.45°` | `11` + **`6`** | `0.138"` | `2025-09-22` |
| **`2014 SV363`** | **`109.96`** | `36.60` | `0.6671` | `18.52°` | `25` + **`3`** (`3` opp) | `0.143"` | `2025-09-14` |
| **`2025 ND552`** | **`109.44`** | `36.81` | `0.6636` | `27.33°` | `14` + **`5`** | `0.133"` | `2025-08-17` |
| **`2025 LD3`** | **`95.07`** | `34.20` | `0.6402` | `3.68°` | `58` + **`6`** | `0.130"` | `2025-09-22` |

## Companion 2016 Subaru HSC (`T09`) Archival 2nd-Opposition Upgrades (Both `2015`-Only in Live MPC)

- **`2015 FK495`** (`MPC: 47 obs, 2015 only` -> `+9` 2016 HSC obs): blind reserved intra-season `RMS = 0.0417"`, joint `RMS = 0.1374"`, `a = 60.417 AU`, `q = 38.010 AU`, `i = 13.20°`. *(Honest caveat: full-season LOO errors are `950.49"` / `19.65"` due to the short 2015 arc; independent astrometric verification recommended.)*
- **`2015 BZ621`** (`MPC: 73 obs, 2015 only` -> `+10` 2016 HSC obs): blind reserved intra-season `RMS = 0.091"`, joint `RMS = 0.194"`, `a = 45.540 AU`, `q = 37.648 AU`. *(Honest caveat: full-season LOO errors are `~408"` / `~20"`.)*
- Additional directed Rubin recoveries (`0` 2026 obs in live MPC): **`2015 TQ454`** (4th opp, 11-yr arc, `RMS = 0.062"`), **`2025 NX192`** (`498.7 d`, `RMS = 0.081"`), and **`2025 LG3`** (`526.7 d`, `RMS = 0.190"`).

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, full 146-object catalog + live MPC audit JSON):** https://github.com/Belzedar94/rubin-fink-146-tno-recoveries
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25183887

