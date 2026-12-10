---
id: vultur-tess-candidates
name: 24 TESS Transit Candidates (Project VULTUR)
batch_count: 24
short_description: "24 uncatalogued TESS transit candidates that survived every catalogue check"
claim: "24 transit signals (18 single-transit and 6 periodic) around bright TESS stars have no entry in any major exoplanet catalogue and no flag in any vetting layer applied through 2026-12-08; they are planet candidates, not confirmed planets."
claim_type: new discovery
status: candidate
kind: exoplanet transit candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-01"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-tess-candidates/cutout-465453262.webp"
      label: "DSS2 Red - TIC 465453262, flagship periodic (N up, E left)"
    - src: "findings/assets/vultur-tess-candidates/cutout-262708210.webp"
      label: "DSS2 Red - TIC 262708210, cleanest-core single (N up, E left)"
    - src: "findings/assets/vultur-tess-candidates/cutout-208411530.webp"
      label: "DSS2 Red - TIC 208411530, cleanest-core single (N up, E left)"
  cutout_label: null
  fov_arcsec: 216
  survey: auto
  blink_surveys: []
  scale_label: "216 arcsec field"
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "TIC 89408968"
  - "TIC 142148228"
  - "TIC 208411530"
  - "TIC 230981701"
  - "TIC 235013992"
  - "TIC 259117607"
  - "TIC 262708210"
  - "TIC 282090844"
  - "TIC 291436895"
  - "TIC 297958526"
  - "TIC 307717272"
  - "TIC 314001570"
  - "TIC 327669298"
  - "TIC 329538966"
  - "TIC 341731802"
  - "TIC 359278618"
  - "TIC 363933313"
  - "TIC 438342844"
  - "TIC 438467637"
  - "TIC 447447071"
  - "TIC 451027736"
  - "TIC 456609929"
  - "TIC 462454008"
  - "TIC 465453262"
summary_rows:
  - label: sample scanned
    value: "1,852,721 of 1,879,371 bright TESS stars (Tmag <= 13.0), 98.58% as of 2026-12-09"
  - label: vetting survivors
    value: "79 centroid-clean survivors carried through every layer (40 periodic + 39 single-transit); 76 had no archive/TOI entry on 2026-12-01"
  - label: this batch
    value: "24 survivors with no flag in any catalogue layer (18 single-transit + 6 periodic)"
  - label: cleanest core
    value: "15 of the 24 also have no SPOC TCE and a clean ephemeris match"
  - label: status
    value: "candidates - no false-positive probability computed yet, not confirmed planets"
viewer_data:
  plot:
    mode: phase
    x_label: "Phase (P = 1.32069 d)"
    y_label: "Relative flux (ppm)"
    series:
      - label: "TIC 465453262 - QLP sectors 37+38, 120 phase bins (median)"
        points: [[0.0, 727.8, 451.8], [0.0083, 1312.0, 449.2], [0.0167, 1116.6, 470.9], [0.025, 2124.4, 471.4], [0.0333, 230.9, 491.1], [0.0417, 540.9, 455.4], [0.05, 1172.1, 502.7], [0.0583, 1009.7, 485.7], [0.0667, 1757.9, 511.1], [0.075, 1881.5, 491.5], [0.0833, 1458.2, 432.1], [0.0917, 2119.5, 526.2], [0.1, 1524.7, 530.6], [0.1083, 1311.9, 541.0], [0.1167, 595.6, 537.7], [0.125, 1549.7, 474.9], [0.1333, 1737.4, 499.1], [0.1417, 110.9, 556.6], [0.15, 1899.5, 453.4], [0.1583, 1040.7, 526.6], [0.1667, 1718.4, 478.4], [0.175, 917.0, 452.5], [0.1833, 1530.3, 544.0], [0.1917, 491.3, 435.3], [0.2, 1284.4, 445.2], [0.2083, 714.8, 482.0], [0.2167, 968.6, 438.9], [0.225, 1231.4, 487.8], [0.2333, 1361.1, 473.5], [0.2417, 614.0, 439.7], [0.25, 41.7, 549.9], [0.2583, 1719.1, 401.2], [0.2667, 215.5, 450.4], [0.275, 1038.6, 517.2], [0.2833, 1283.5, 527.3], [0.2917, 477.9, 515.1], [0.3, 2211.8, 567.0], [0.3083, 1020.7, 497.0], [0.3167, 953.8, 508.8], [0.325, 747.1, 549.0], [0.3333, 1005.3, 483.8], [0.3417, 1545.9, 588.9], [0.35, 1511.3, 530.5], [0.3583, 871.2, 520.9], [0.3667, 1056.1, 581.6], [0.375, -192.8, 525.5], [0.3833, 2381.4, 551.6], [0.3917, 851.4, 514.4], [0.4, 953.0, 546.3], [0.4083, 260.1, 556.5], [0.4167, 181.7, 502.5], [0.425, -866.7, 489.4], [0.4333, -1294.9, 525.2], [0.4417, -3951.8, 543.1], [0.45, -5529.6, 467.5], [0.4583, -7373.1, 477.2], [0.4667, -8022.4, 513.2], [0.475, -12026.3, 498.5], [0.4833, -11561.9, 545.4], [0.4917, -13746.4, 520.5], [0.5, -15096.4, 521.7], [0.5083, -14518.6, 520.4], [0.5167, -13741.6, 507.3], [0.525, -13164.3, 513.9], [0.5333, -12373.7, 481.0], [0.5417, -11935.9, 474.1], [0.55, -9260.7, 543.5], [0.5583, -7205.4, 528.5], [0.5667, -5984.7, 537.0], [0.575, -4261.6, 526.9], [0.5833, -3338.3, 480.1], [0.5917, -1560.9, 539.2], [0.6, -1212.8, 485.6], [0.6083, 1176.5, 512.5], [0.6167, 850.9, 495.7], [0.625, 494.2, 444.9], [0.6333, 74.0, 553.6], [0.6417, 820.9, 506.7], [0.65, 1146.4, 501.6], [0.6583, 1194.2, 481.9], [0.6667, 1151.2, 467.2], [0.675, 397.1, 464.2], [0.6833, 612.4, 510.5], [0.6917, 580.4, 499.1], [0.7, 608.0, 544.7], [0.7083, 1323.9, 484.0], [0.7167, 1357.9, 444.0], [0.725, 1039.3, 486.7], [0.7333, 1069.4, 473.6], [0.7417, 1791.1, 475.8], [0.75, 1287.9, 511.2], [0.7583, 390.8, 531.9], [0.7667, 874.8, 457.6], [0.775, 528.0, 556.5], [0.7833, 1686.0, 480.2], [0.7917, 1049.6, 454.9], [0.8, 1709.0, 486.2], [0.8083, 971.1, 447.5], [0.8167, 761.7, 495.0], [0.825, 1501.4, 526.2], [0.8333, 1690.7, 469.7], [0.8417, 774.3, 481.1], [0.85, -202.7, 482.9], [0.8583, 743.0, 402.3], [0.8667, 1523.0, 510.5], [0.875, 1092.4, 441.2], [0.8833, 776.1, 493.2], [0.8917, 369.8, 505.5], [0.9, 2005.8, 445.1], [0.9083, 1453.3, 539.6], [0.9167, 701.8, 514.6], [0.925, 1231.7, 495.3], [0.9333, 796.6, 488.6], [0.9417, 970.0, 469.8], [0.95, 974.9, 498.4], [0.9583, 912.3, 490.7], [0.9667, 1319.9, 485.4], [0.975, 657.9, 563.1], [0.9833, 126.4, 468.7], [0.9917, 1267.4, 514.6]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-tess-candidates/catalog.csv
      label: "Full 79-survivor ledger: measurements plus every catalogue-layer, TCE, ephemeris and Gaia DR4 flag (<= 500 KB)"
  repo: "https://github.com/bO-05/project-vultur-remeasurement/commit/ffd0b9bc06e8d86eeb9c296f6af76fb7ffbe2ade"
  data_inputs: "NASA TESS SPOC and QLP light curves and target pixel files via MAST; bright-star sample from TIC v8.2 (Tmag <= 13.0)"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "SPOC + QLP FFI light curves, sectors 1-96 and later"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-08"
  sources:
    - "NASA Exoplanet Archive / TOI list (fresh TAP pull, 2026-12-01)"
    - "ExoFOP TOI + CTOI tables (fresh pull, 2026-12-07)"
    - "SPOC TCE bulk DV statistics, all single-sector and multi-sector runs (2026-12-07)"
    - "Ephemeris matching vs the full multi-sector SPOC TCE corpus (2026-12-07)"
    - "VSX (2026-12-07)"
    - "Kostov et al. 2025 vetted EB catalogue and ~900k unvetted FFI eclipse-like list (2026-12-07)"
    - "ASAS-SN (2026-12-07)"
    - "Gaia DR4: NSS two-body orbits, variability classification, GSP-Phot host parameters (2026-12-04)"
    - "SIMBAD via the Harvard mirror TAP (2026-12-08)"
  result: "None of the 24 appears in the NASA Exoplanet Archive or the TOI/CTOI lists, and none carries an eclipsing-binary, spectroscopic-binary, or variable-star identity in VSX, SIMBAD, ASAS-SN, the Kostov lists, or Gaia DR4. Per-object exceptions are disclosed in Measured: 8 of the 24 have a SPOC TCE entry, 1 is an ephemeris-match suspect, and 3 have Gaia DR4 RUWE > 1.4."
reported_to: "not yet"
---

## Evidence
Project VULTUR scanned 1,879,371 bright TESS stars (Tmag <= 13.0, TIC v8.2) for transit-like dips; the scan stood at 98.58% (1,852,721 stars, 197 of 200 shards) on 2026-12-09, with the final 3 shards still running. Detections passed a fixed vetting funnel whose rules were written before the runs: depth/duration/SNR cuts, odd-vs-even transit comparison, secondary-eclipse and epoch-clustering screens (which removed large spacecraft-systematic clusters), and difference-image centroid vetting (the signal must sit on the target star, not a neighbour). 79 signals survived as centroid-clean: 40 periodic and 39 single-transit detections. A fresh NASA Exoplanet Archive cross-match on 2026-12-01 showed 76 of the 79 had no archive or TOI entry; the other 3 are known planets/candidates and are kept in the ledger.

Blind known-object recovery: the sample was never catalogue-filtered, and the pipeline re-detected 12 of 12 confirmed planets present in it, with periods matching the archive to <= 0.12% - an inadvertent end-to-end recovery test. SIMBAD independently lists planets for the three catalogued singles in the wider survivor set (TOI-4406 b, TOI-3362 b, TOI-1985.01).

Every survivor was then cross-matched against nine further layers (ExoFOP CTOI, VSX, Kostov vetted + unvetted lists, ASAS-SN, SIMBAD, Gaia DR4 NSS/variability, SPOC TCE, and ephemeris matching against 20,207 TCEs). 55 of the 79 were flagged by at least one layer - including five earlier finalists killed by TRICERATOPS false-positive probabilities of 1.0000 - and every flag, kill, and refutation is kept in the attached ledger (catalog.csv) rather than dropped. The 24 in this batch are the survivors no catalogue layer flagged.

## Measured
Depths, durations and SNR are pipeline measurements on SPOC/QLP light curves; periods are measured for the 6 periodic signals, and single-transit rows give the event epoch (BTJD) instead. SPOC TCE, ephemeris and Gaia DR4 RUWE columns are disclosed per object - they are part of the measurement record, not hidden.

| TIC | Kind | Period / epoch | Depth (ppm) | Duration (h) | SNR | Sector(s) | Tmag | SPOC TCE | Ephemeris | Gaia DR4 RUWE |
|---|---|---|---|---|---|---|---|---|---|---|
| TIC 89408968 | single | single event at BTJD 2259.582 | 417.0 | 6.0 | 48.9 | 35 | 6.54 | yes | CLEAN |  |
| TIC 142148228 | periodic | P = 0.78058 d, 36.0 transits | 3348.0 | 0.96 | 74.6 | 1 | 8.4 | yes | CLEAN |  |
| TIC 208411530 | single | single event at BTJD 2368.1889 | 20593.0 | 6.0 | 32.3 | 39 | 10.5 | no | CLEAN | 1.04 |
| TIC 230981701 | single | single event at BTJD 2105.3093 | 1789.0 | 2.5 | 15.3 | 29 | 10.33 | no | CLEAN | 0.97 |
| TIC 235013992 | single | single event at BTJD 1339.6853 | 3604.0 | 1.5 | 15.8 | 1 | 9.96 | no | CLEAN | 3.98 |
| TIC 259117607 | single | single event at BTJD 2343.667 | 828.0 | 6.0 | 22.2 | 38 | 9.74 | yes | CLEAN | 0.99 |
| TIC 262708210 | single | single event at BTJD 1475.6556 | 2733.0 | 6.0 | 49.2 | 6 | 9.72 | no | CLEAN | 1.07 |
| TIC 282090844 | single | single event at BTJD 1478.114 | 11528.0 | 1.5 | 21.4 | 6 | 10.88 | no | CLEAN |  |
| TIC 291436895 | single | single event at BTJD 4087.076 | 1034.0 | 4.0 | 16.7 | 100 | 9.89 | no | CLEAN | 1.0 |
| TIC 297958526 | single | single event at BTJD 2369.2719 | 3886.0 | 1.5 | 15.9 | 39 | 10.12 | no | CLEAN |  |
| TIC 307717272 | single | single event at BTJD 2194.578 | 1315.0 | 6.0 | 16.6 | 32 | 10.85 | yes | CLEAN |  |
| TIC 314001570 | single | single event at BTJD 2327.6248 | 1940.0 | 4.0 | 15.8 | 37 | 10.7 | no | CLEAN | 0.98 |
| TIC 327669298 | single | single event at BTJD 3162.168 | 475.0 | 6.0 | 15.3 | 68 | 9.09 | no | CLEAN | 1.03 |
| TIC 329538966 | single | single event at BTJD 2350.8259 | 1221.0 | 4.0 | 62.2 | 38 | 8.04 | yes | CLEAN |  |
| TIC 341731802 | single | single event at BTJD 1504.8038 | 2418.0 | 4.0 | 24.0 | 7 | 8.25 | no | CLEAN |  |
| TIC 359278618 | single | single event at BTJD 1562.6574 | 432.0 | 6.0 | 17.3 | 9 | 3.95 | no | CLEAN | 0.97 |
| TIC 363933313 | periodic | P = 4.6866 d, 5.0 transits | 4337.0 | 2.21 | 25.2 | 12 | 10.43 | yes | CLEAN | 3.02 |
| TIC 438342844 | single | single event at BTJD 2337.1463 | 1592.0 | 4.0 | 23.0 | 38 | 10.58 | no | CLEAN | 1.01 |
| TIC 438467637 | periodic | P = 1.16132 d, 21.0 transits | 8764.0 | 2.16 | 85.5 | 9 | 9.98 | no | SUSPECT |  |
| TIC 447447071 | single | single event at BTJD 3115.8576 | 3281.0 | 2.5 | 32.9 | 66 | 9.81 | no | CLEAN |  |
| TIC 451027736 | periodic | P = 5.55297 d, 4.0 transits | 1157.0 | 2.21 | 24.6 | 37 | 9.29 | yes | CLEAN |  |
| TIC 456609929 | periodic | P = 2.28372 d, 12.0 transits | 8029.0 | 3.17 | 62.0 | 13 | 8.72 | yes | CLEAN | 8.18 |
| TIC 462454008 | single | single event at BTJD 1566.8885 | 4259.0 | 2.5 | 15.4 | 9 | 10.87 | no | CLEAN | 0.96 |
| TIC 465453262 | periodic | P = 1.32069 d, 20.0 transits | 9208.0 | 3.17 | 43.2 | 10 | 9.52 | no | CLEAN |  |

One cross-check worth recording: for the flagship periodic TIC 465453262, the public MAST QLP light curves (sectors 10 and 37+38 independently) fold to a dip of about 15,000 ppm, deeper than the pipeline's fitted 9,208 ppm in the table - the pipeline's own apertures dilute depths, so table depths should be read as conservative lower-end estimates, consistent with the control-test caveat in Inferred.

Disclosed exceptions inside this batch: TIC 438467637 is an ephemeris-match SUSPECT (its odd transits are ~2.9x deeper than its even transits, consistent with an eclipsing binary at twice the measured period) and is the weakest member of the batch. TIC 235013992 (RUWE 3.98), TIC 363933313 (RUWE 3.02) and TIC 456609929 (RUWE 8.18, also a 2x-only TCE period match) have Gaia DR4 RUWE > 1.4 and are astrometric binary suspects. The 15-object cleanest core - no catalogue flag, no SPOC TCE, clean ephemeris - is: TIC 208411530, 230981701, 235013992, 262708210, 282090844, 291436895, 297958526, 314001570, 327669298, 341731802, 359278618, 438342844, 447447071, 462454008, 465453262 (TIC 235013992 keeps its RUWE caveat).

## Inferred
Implied companion radii rest on Gaia DR4 GSP-Phot host radii and the measured depths, assuming a dark companion crossing the target star: the batch spans roughly Neptune-scale to above-Jupiter-scale implied radii, and the largest (e.g. the 20,593 ppm single event on TIC 208411530) are more plausibly stellar than planetary. No radius is claimed per object here because recovered depths in our control tests ran below catalogue depths, so implied radii are approximate. For the 18 single-transit signals any period - and therefore any radius-via-duration or occurrence statement - is alias-conditional; no period is inferred for them.

## Confidence
Judgment call, not a computed probability: these are candidates. No false-positive probability (TRICERATOPS or equivalent) has been computed for these 24 yet; the five earlier finalists that did get FPP runs were all killed (FPP 1.0000), which is the base rate to keep in mind. Confidence is highest in the 15-object cleanest core and lowest in TIC 438467637. Injection-recovery testing so far is a small pilot (n = 6, mixed), so no completeness or false-positive rate is quoted for the parent scan.

## Left out
55 of the 79 survivors were flagged by at least one layer and are excluded from this batch but retained, with their flags and kill reasons, in the attached ledger (catalog.csv). Flags from the final 3 scan shards (26,650 stars) are not yet vetted and are not in the ledger. QLP-only failed TCEs are not available in bulk (they live only in the TESS Exoplanet Vetter interface), so the TCE layer covers SPOC runs only. Raw flags from the scan (740,775) were reduced by the vetting funnel; intermediate rejection lists are in the public evidence repo, not attached here.

## Open questions
A second transit for any of the 18 singles (in later TESS sectors or archival data) would fix its period and is the single most valuable follow-up. TRICERATOPS false-positive probabilities for the 15-object core, full SPOC data-validation mining (weak secondary, ghost diagnostic, bootstrap false-alarm), and high-resolution imaging contrast curves would each kill or strengthen members of this batch. Any independent re-detection of these signals in a second reduction (e.g. TGLC) would raise confidence materially.

## Reproduce
Public evidence repo (scan log, vetting tables, catalogue cross-matches, pipeline-gap register): https://github.com/bO-05/project-vultur-remeasurement - pinned commit in the reproduce block above. The attached catalog.csv is the complete 79-survivor ledger with per-object measurements and every flag applied through 2026-12-08. Parent sample: TIC v8.2, Tmag <= 13.0, 1,879,371 stars in 200 contiguous shards; light curves are public at MAST.

## Corrections
2026-12-10 - Visual upgrade only: added DSS2 Red cutouts for three cleanest-core members and replaced the sky-map with the flagship periodic's phase-folded QLP light curve (TIC 465453262, sectors 37+38) as the data plot; added the QLP depth cross-check note in Measured. No measurements, membership, or claims changed.
