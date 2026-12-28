---
id: hdap-heidelberg-catalogue-timing-audit
hunt: misdated-historical-images
name: "HDAP Heidelberg Catalogue Timing Audit: 338 Disjoint Single-Interval Proposals Outside Bruce E, Two Group E Mechanisms & ObsCore Noon Truncation"
batch_count: 338
short_description: "GAVO HDAP timing audit (A·E2 [INFRA]): 338 proposals outside Bruce E, 231/231 Horizons orbits & ObsCore noon defect"
subtitle: "A·E2 [INFRA] (130 non-Bruce E [E1 rollover + E2 underflow], 144 Wolf N, 64 slips; 231/231 Horizons; 19,603 ObsCore noon) · Astra R11 Certified"
claim: "A reproducible catalogue timing audit of the Heidelberg Digitized Astronomical Plates archive (GAVO TAP lsw.plates and ivoa.obscore: 19,591 unique plate IDs / 19,603 rows rejoined against GAVO SVN plattenkatalog.csv r9476 and r9489) compiles 338 strict disjoint non-quarantined single-interval timing proposals outside Donal Hill's 419 Bruce Group E plates (10.5281/zenodo.24090376, credited and excluded; Gautam Sharda 10.5281/zenodo.25699371 also credited with 0 shared corrections). The 338 comprise 130 non-Bruce Group E plates split into 54 E1 ordinary midnight crossings (29 Walz, 25 Calar Alto) and 76 E2 negative min/sec underflows (75 Walz, 1 Wolf G8376; 124 confirmed, 6 provisional), 144 single-interval Max Wolf 1892-1893 Group N plates (G498 to G746; 122 confirmed, 22 provisional; excluding 2 two-night composites G701/G702 and quarantined G722), and 64 corroborated single-plate slips (54 direct MPC 024 + 9 indirect reciprocal-partner transfers + 1 lunar eclipse half-day D2050; excluding 101 likely candidates, G1214 and G965). Prior-JD sensitivity counts leave 287 excluding all 51 r9489 JD matches within 61 s and 284 excluding all 54 either-revision matches. Independent JPL Horizons DE441 ephemerides (6-decimal JD TLIST / 5-decimal MPC epochs) confirm 231/231 selected numbered-asteroid comparisons (153 MPC lines, 130 asteroids, plus 1P/Halley on B9745b) beat the recorded midpoint and both +/-1 d adjacent days (113/113 of the 338 batch inside archived WCS footprints). Separately, all 19,603 HDAP rows in ivoa.obscore truncate t_min and t_max to civil noon UT (.5 MJD; 15,121 zero-length, 76 inverted, 4,406 full E/N containments). Honest scope and disclosures: bounded to catalogue diagnosis and historical astrometric corroboration (no pixel-level image dating, scrambled-sky tests, filter curation, or handwritten Wolf logbook readings claimed); direct MPC evidence reaches 118/338 (220 rely on catalogue, geometric, or indirect evidence); Walz control D fails frozen holdout test P3 (P3_control_D_pass=false, 186/421 broad / 50/102 matched years); Group N holdout contains 1 distinct observation (I93F00C); and 6 plates carry separate field_conflict flags. Audited across 11 rounds and certified by GPT-6.3 Astra (max) R11 (A · E2 · [INFRA], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: correction
kind: correction
status: candidate
uat:
  - "Astronomy databases"
  - "Photographic astrometry"
  - "Sky surveys"
  - "Astrometry"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/hdap-heidelberg-catalogue-timing-audit"
identifiers:
  - "GAVO HDAP lsw.plates"
  - "GAVO HDAP ivoa.obscore"
  - "MPC 024"
  - "HDAP G498-G746"
  - "HDAP D2050"
images:
  figure: findings/assets/hdap-heidelberg-catalogue-timing-audit/fig1_hdap_solar_altitude_and_e_n_groups.webp
  crosshair: false
  scale_label: "GAVO HDAP Catalogue Timing Audit: Solar Altitudes Across 549 Group E (E1 Midnight Rollover + E2 Negative Underflow) and 147 Wolf Group N Plates"
  cutout_label: "Group E/N Solar Altitudes & Mechanisms, 231/231 JPL Horizons Orbit Residuals, and Wolf 1892-1893 Transition & ObsCore Noon Truncation"
  cutouts:
    - src: findings/assets/hdap-heidelberg-catalogue-timing-audit/fig1_hdap_solar_altitude_and_e_n_groups.webp
      label: "Fig 1: Recorded daylight vs repaired night solar altitudes across 549 Group E (473 E1 midnight rollover + 76 E2 negative min/sec underflows) and 147 Wolf Group N plates"
    - src: findings/assets/hdap-heidelberg-catalogue-timing-audit/fig2_mpc_horizons_orbit_residuals.webp
      label: "Fig 2: Independent JPL Horizons DE441 ephemeris residuals (231/231 selected numbered asteroids beating recorded and +/-1 d; 113/113 of 338 batch inside WCS footprints)"
    - src: findings/assets/hdap-heidelberg-catalogue-timing-audit/fig3_wolf_1892_1893_transition_and_obscore.webp
      label: "Fig 3: Sharp Wolf 1892-1893 G498-G746 +12 h step (148/150 inside vs 0/114 outside) and separate ivoa.obscore civil-noon UT truncation across all 19,603 HDAP rows"
summary_rows:
  - label: certified grade
    value: "A · E2 · [INFRA] (Astra R11)"
    dim: "Bounded catalogue timing audit + MPC/Horizons corroboration (no pixel dating claimed; Walz D P3 failed)"
  - label: disjoint proposals
    value: "338 outside Bruce E (284 net)"
    dim: "130 non-Bruce E (54 E1 + 76 E2) + 144 Wolf N + 64 slips (284 excl. all 54 prior SVN JDs; 118/338 direct MPC)"
  - label: horizons & obscore
    value: "231/231 orbits · 19,603 noon"
    dim: "All 231 beat rec & +/-1 d (113/113 batch in WCS); separate ivoa.obscore .5 MJD truncation (15,121 zero-len)"
  - label: astra r11 seal
    value: "CERTIFIED (53/53 · 92/92 C)"
    dim: "11-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (372.8/371.9 MiB), 22/22 floats, 224 MPC, 1,177 Horizons"
---

## Executive Summary

- **For astronomers:** Rejoining the full **Heidelberg Digitized Astronomical Plates** archive (`GAVO TAP lsw.plates` & `ivoa.obscore`: `19,591` unique plate IDs / `19,603` rows, raw starts `1837-07-08` to `2000-08-28`) against GAVO SVN `plattenkatalog.csv` (`r9476` & `r9489`), historical **MPC station `024`** optical observations (`18,636` lines), and live **JPL Horizons DE441** ephemerides (`6-decimal JD TLIST / 5-decimal MPC epochs`) delivers a 100% offline-reproducible catalogue timing audit for SkyDex `/hunt: misdated-historical-images`. **Explicit prior-work attribution:** **Donal Hill** (`10.5281/zenodo.24090376`) is credited for all `427` inverted Bruce plates (`419` Group E + `8` open), and all `419` Bruce E plates are excluded from our count; **Gautam Sharda** (`10.5281/zenodo.25699371`) is credited for `7` Bruce rollover pairs (`14` Bruce E plates, `0` shared corrections with our batch). Outside Bruce E, we compile **`338` strictly disjoint, non-quarantined single-interval timing proposals** (**`287`** excluding all `51` `r9489` prior-JD matches within `61 s`; **`284`** excluding all `54` either-revision matches): **`130` non-Bruce Group E** plates proving **two distinct `r9476` mechanisms** (`54` E1 ordinary midnight crossings on Walz/Calar Alto + `76` E2 negative min/sec underflows such as `00:-22:00` on `75` Walz + `1` Wolf `G8376`; `124` confirmed, `6` provisional), **`144` retained single-interval Max Wolf `1892-1893` Group N** plates (`G498..G746`, `148/150` passing `Sun <= -6 deg` & `target >= 5 deg` ONLY at `+12 h` vs `0/114` outside; `122` confirmed, `22` provisional, excluding `2` two-night composites `G701/G702` and `1` quarantined `G722`), and **`64` corroborated single-plate slips** (`54` direct MPC `024` + `9` indirect reciprocal-partner transfers + `1` lunar eclipse half-day `D2050`, Horizons `179.3345 deg` vs `173.7551 deg` recorded; `101` likely candidates, `G1214`, and `G965` excluded). Independent JPL Horizons comparisons confirm **`231/231`** selected numbered asteroids (`153` MPC lines, `130` asteroids, plus `1P/Halley` on `B9745b`) beat both the recorded midpoint and `+/-1 d` (`113/113` of the `338` batch inside archived WCS footprints). Separately, all **`19,603/19,603`** HDAP rows in `ivoa.obscore` truncate `t_min` and `t_max` to civil noon UT (`.5` MJD: `15,121` zero-length, `76` inverted, `4,406` full E/N containments). **Honest boundaries & failures:** this release is strictly a catalogue timing audit with historical astrometric corroboration (no pixel-level image dating, scrambled-sky tests, filter curation, or handwritten Wolf logbooks claimed); direct MPC evidence reaches `118/338` while `220` rely on catalogue/geometric/indirect evidence; **Walz `control D` fails frozen holdout test P3 (`P3_control_D_pass = false`, `186/421` broad / `50/102` matched years)**; Group N holdout contains `1` distinct line (`I93F00C`); and `6` plates carry separate `field_conflict` flags. Audited across 11 rounds and certified by **`GPT-6.3 Astra (max)` R11 (`A · E2 · [INFRA]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Heidelberg Observatory's digital archive holds nearly 20,000 glass photographic plates spanning more than a century of sky photography. Cross-checking the archive's public database against its older underlying catalogue files and historical asteroid positions reported to the Minor Planet Center uncovers `338` distinct single-interval timestamp errors beyond the `419` Bruce telescope rollover plates already diagnosed by Donal Hill: `76` plates where negative minute/second entries underflowed to the previous day, `54` midnight crossings on other Heidelberg/Calar Alto telescopes, `144` plates from Max Wolf's `1892-1893` sequence shifted by 12 hours into daytime, and `64` individual date slips confirmed by asteroid orbits or a lunar eclipse. In every single one of `231` JPL Horizons asteroid orbit checks, the repaired time beats both the archive time and neighboring days by hundreds of arcseconds. Separately, the archive's ObsCore time-search table rounds every single plate start and end to noon UT, hiding three-quarters of exposures inside zero-length intervals. Because this work audits catalogue tables and published asteroid records rather than measuring plate pixels directly, we publish all `338` repair proposals alongside strict sensitivity counts (`284` excluding older stored Julian Dates) and open control limitations (including a failing Walz telescope control) so archive maintainers and astronomers can verify and apply them cleanly.

## Summary of Certified HDAP Faults & Controls (`GPT-6.3 Astra max` R11)

| Population / Test | Count (`Batch`) | Breakdown & Root Cause | Astrometric / Control Verification |
|---|---:|---|---|
| **Non-Bruce Group E** | **`130`** (`124` conf, `6` prov) | `54` E1 midnight crossings (`29` Walz, `25` Calar Alto) + `76` E2 negative min/sec underflows (`75` Walz, `1` Wolf) | `549/549` daylight recorded (`>= +14.3 deg`) -> night repaired (`<= -15.9 deg`); `28/28` Walz Horizons |
| **Wolf `1892-1893` Group N** | **`144`** (`122` conf, `22` prov) | `G498..G746` `+12 h` step (`148/150` inside vs `0/114` outside); excludes `G701/G702` composites & `G722` | `32/32` Horizons (`8.81"` vs `391.05"`); holdout P2 `2/2` (`1` line `I93F00C`); logbooks unread |
| **Corroborated Slips (`S`)** | **`64`** (excl. `101` likely) | `54` direct MPC `024` + `9` indirect reciprocal-partner transfers + `1` lunar eclipse `D2050` (`179.33 deg`) | `53/53` numbered Horizons (`3.14"` vs `846.79"`) + `1P/Halley`; shifted-clock control `54` vs `2` across 6 trials |
| **Strict Disjoint Total** | **`338`** (`287` / `284` net) | Zero overlap with `419` Bruce E (Donal Hill); `287` excl. `51` `r9489` JDs; `284` excl. `54` either-rev JDs | `118/338` direct MPC (`113/113` batch inside WCS); **Walz `control D` fails P3 (`false`)**; `6` `field_conflict` |
| **Separate `ivoa.obscore`** | **`19,603`** (separate) | `to_char(..., J) - 2400000.5` rounds `t_min/t_max` to `.5` MJD civil noon UT | `15,121` zero-length (`3` collapsed overlaps), `76` inverted, `4,406` full E/N containments |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Landessternwarte Heidelberg-Koenigstuhl (grant `00.071.2005` Klaus-Tschira-Foundation; H. Mandel, K. Birkle, M. Demleitner, GAVO Data Center), Max Wolf, Karl Reinmuth, **Donal Hill** (`10.5281/zenodo.24090376`), **Gautam Sharda** (`10.5281/zenodo.25699371`), Minor Planet Center (station `024`), NASA JPL Horizons, and Joshua Bloom (`profjsb/blinddate`).
- **Permanent Zenodo Archive (`v1.0.0`, `52`-payload sealed `bundle_p2_v11/` + verbatim `ASTRA_AUDIT_R1-R11.md`):** [10.5281/zenodo.25728686](https://doi.org/10.5281/zenodo.25728686)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `1ab93262d9f6e79f91212bba95618fe05169314b8552ddb78d9d57ee232f1522`):** [https://github.com/Belzedar94/hdap-heidelberg-catalogue-timing-audit/releases/tag/v1.0.0](https://github.com/Belzedar94/hdap-heidelberg-catalogue-timing-audit/releases/tag/v1.0.0)
