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
viewer: sky-map
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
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
  sky_map:
    points: [[126.864841, -55.011185], [100.36868, -74.674063], [244.678515, -57.925838], [24.417758, -58.998987], [353.391657, -64.229806], [222.835988, -68.949645], [135.530923, -74.431208], [134.952084, -74.364158], [217.798658, -58.148658], [242.290866, -63.202374], [127.825268, -67.061774], [184.098855, -67.432379], [329.803623, -67.297827], [191.883234, -70.707931], [121.233208, -57.779963], [140.236722, -62.404634], [251.329601, -71.051105], [195.176421, -61.765742], [142.476048, -56.02898], [252.507267, -64.885181], [170.391399, -59.331043], [282.351744, -59.420591], [151.160928, -59.512807], [163.385412, -64.372591]]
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
