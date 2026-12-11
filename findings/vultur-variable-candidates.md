---
id: vultur-variable-candidates
name: 17 Uncatalogued Periodic Variable Candidates (Project VULTUR)
batch_count: 17
short_description: "17 centroid-clean periodic variables from TESS with no identity in VSX, SIMBAD, Gaia DR4, IJspeert or Kostov records"
claim: "17 periodic variable stars (periods 0.62-5.51 d, sector-median fold depths 3,800-152,000 ppm) detected in TESS light curves are absent from the VSX, SIMBAD, Gaia DR4 variability, IJspeert et al. EB-candidate and Kostov records checked on 2026-12-11, and their dip centroids are consistent with the target stars (offsets 0.4-9.2 arcsec; bootstrap errors 0.6-13.7 arcsec, weakest for TIC 403405488). They are variable-star candidates, most plausibly eclipsing binaries. ASAS-SN variable catalogue checked 2026-12-11: absent (0/17); ZTF and ATLAS variable catalogues do not extend to these declinations (dec -83.5 to -55.2)."
claim_type: new discovery
status: candidate
kind: periodic variable star candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-variable-candidates/cutout-304945355.webp"
      label: "DSS2 Red - TIC 304945355, strongest member (N up, E left)"
    - src: "findings/assets/vultur-variable-candidates/cutout-384818632.webp"
      label: "DSS2 Red - TIC 384818632 (N up, E left)"
    - src: "findings/assets/vultur-variable-candidates/cutout-318256100.webp"
      label: "DSS2 Red - TIC 318256100 (N up, E left)"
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
  - "TIC 304945355"
  - "TIC 384818632"
  - "TIC 318256100"
  - "TIC 2054492348"
  - "TIC 260504147"
  - "TIC 378722908"
  - "TIC 392118872"
  - "TIC 174290965"
  - "TIC 403405488"
  - "TIC 447733375"
  - "TIC 1815870369"
  - "TIC 418659523"
  - "TIC 460300694"
  - "TIC 467024232"
  - "TIC 31743416"
  - "TIC 370374411"
  - "TIC 394444220"
summary_rows:
  - label: source sample
    value: "Project VULTUR scan of 1,879,371 bright TESS stars (Tmag <= 13.0); 47,045 periodic signals in the merged candidate table"
  - label: this batch
    value: "17 centroid-clean periodic variables with no catalogue identity in any layer checked (from a 480-object uncatalogued pool; full ledger attached)"
  - label: periods / depths
    value: "0.62-5.51 d; QLP sector-median fold depths 3,800-152,000 ppm"
  - label: status
    value: "candidates - eclipsing-binary nature not spectroscopically confirmed; ASAS-SN absent, ZTF/ATLAS no coverage at these declinations"
viewer_data:
  plot:
    mode: phase
    x_label: "Phase (P = 2.96547 d)"
    y_label: "Relative flux (ppm)"
    series:
      - label: "TIC 304945355 - QLP sector 10, 120 phase bins (median)"
        points: [[0.0042, -7849.3, 513.3], [0.0125, -7312.2, 611.3], [0.0208, -7815.8, 351.1], [0.0292, -5945.5, 309.1], [0.0375, -3881.6, 566.4], [0.0458, -546.1, 470.6], [0.0542, -384.4, 790.4], [0.0625, -585.6, 899.4], [0.0708, -1263.6, 452.9], [0.0792, -468.3, 467.9], [0.0875, -722.7, 475.9], [0.0958, -342.1, 898.2], [0.1042, 302.0, 546.9], [0.1125, 3.1, 1533.1], [0.1208, 146.1, 363.6], [0.1292, 419.6, 659.4], [0.1375, 778.0, 423.2], [0.1458, 1124.7, 655.5], [0.1542, 13.9, 577.8], [0.1625, 1501.7, 538.4], [0.1708, -7.2, 832.6], [0.1792, 794.9, 875.0], [0.1875, 507.4, 1062.0], [0.1958, 818.1, 710.0], [0.2042, 428.7, 622.0], [0.2125, -204.9, 1210.9], [0.2208, 1630.4, 669.7], [0.2292, 1616.2, 963.5], [0.2375, 1857.6, 349.3], [0.2458, 1390.1, 710.8], [0.2542, 1797.5, 905.0], [0.2625, 1865.4, 919.4], [0.2708, 2146.8, 946.4], [0.2792, 1258.1, 425.1], [0.2875, 615.8, 638.9], [0.2958, 658.4, 602.7], [0.3042, 413.4, 281.8], [0.3125, 1849.9, 757.1], [0.3208, 1232.7, 708.0], [0.3292, 852.7, 467.9], [0.3375, 993.7, 438.0], [0.3458, 2498.0, 514.5], [0.3542, 948.4, 700.9], [0.3625, 1256.5, 368.7], [0.3708, 821.8, 246.5], [0.3792, 570.5, 778.6], [0.3875, -1303.2, 593.8], [0.3958, -943.7, 620.3], [0.4042, 685.7, 348.9], [0.4125, -464.9, 837.3], [0.4208, -766.5, 441.9], [0.4292, -764.8, 715.7], [0.4375, -695.5, 383.4], [0.4458, -1032.4, 515.1], [0.4542, -2427.9, 456.5], [0.4625, -9636.5, 927.6], [0.4708, -19925.8, 1278.1], [0.4792, -28046.4, 594.7], [0.4875, -30041.0, 248.7], [0.4958, -31078.2, 420.0], [0.5042, -31384.2, 396.7], [0.5125, -31409.8, 388.2], [0.5208, -30231.6, 294.1], [0.5292, -27814.9, 1300.5], [0.5375, -19356.4, 1488.2], [0.5458, -7991.3, 1342.7], [0.5542, -2946.1, 555.3], [0.5625, -706.6, 524.3], [0.5708, -1183.0, 917.6], [0.5792, -988.8, 116.2], [0.5875, -822.8, 355.8], [0.5958, -689.5, 610.1], [0.6042, 219.0, 543.8], [0.6125, 49.0, 303.2], [0.6208, 1025.8, 551.0], [0.6292, 185.6, 466.1], [0.6375, 550.9, 258.0], [0.6458, 785.8, 344.9], [0.6542, 1295.2, 756.4], [0.6625, 1422.2, 277.7], [0.6708, 1714.0, 330.8], [0.6792, 751.6, 1045.1], [0.6875, 611.2, 982.5], [0.6958, 1766.4, 367.1], [0.7042, 1693.8, 480.0], [0.7125, 1395.8, 304.2], [0.7208, 2101.6, 365.7], [0.7292, 782.0, 541.4], [0.7375, 1531.0, 568.6], [0.7458, 912.2, 371.1], [0.7542, 774.4, 322.2], [0.7625, 1893.0, 377.4], [0.7708, 851.7, 896.7], [0.7792, 1917.1, 469.7], [0.7875, 1226.4, 773.4], [0.7958, 1825.8, 403.6], [0.8042, 1212.7, 338.6], [0.8125, 2178.1, 529.2], [0.8208, 907.5, 587.2], [0.8292, 1648.3, 579.1], [0.8375, 129.4, 565.0], [0.8458, 88.7, 445.3], [0.8542, 1932.8, 454.3], [0.8625, 1451.3, 278.6], [0.8708, 811.5, 372.3], [0.8792, 86.1, 255.3], [0.8875, 657.0, 400.3], [0.8958, 1356.2, 418.0], [0.9042, 447.6, 568.9], [0.9125, -284.5, 458.1], [0.9208, 467.0, 324.0], [0.9292, -483.2, 267.1], [0.9375, -263.6, 397.9], [0.9458, -1221.9, 752.0], [0.9542, -3316.2, 692.2], [0.9625, -6300.7, 222.2], [0.9708, -7963.4, 575.5], [0.9792, -7057.3, 351.0], [0.9875, -7726.0, 985.7], [0.9958, -8152.5, 624.7]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-variable-candidates/strengthen_table.csv
      label: "Multi-sector strengthening: per-object depths, centroid offsets with errors, refined periods, verdicts"
    - path: findings/code/vultur-variable-candidates/ledger_480.csv
      label: "Full 480-object uncatalogued pool: measurements plus every catalogue-layer, centroid and fold flag (<= 500 KB)"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "NASA TESS QLP/SPOC light curves via MAST; bright-star sample from TIC v8.2 (Tmag <= 13.0)"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "QLP + SPOC FFI light curves"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX full bulk catalogue via VizieR B/vsx/vsx (10,305,140 rows, incl. Gaia DR3 variables)"
    - "NASA Exoplanet Archive TOI + confirmed planets (fresh TAP pull, 2026-12-11)"
    - "Kostov et al. 2025 vetted EB table and ~900k unvetted eclipse-like list"
    - "SIMBAD via the Harvard mirror TAP (otype + neighbours)"
    - "IJspeert et al. 2024 EB-candidate catalog, J/A+A/691/A242/obaf-eb1 (bulk, exact-TIC)"
    - "Gaia DR4 variability classification, NSS orbits, RUWE (bulk TAP, 480/480 matched)"
  result: "None of the 17 has a VSX entry, a non-plain SIMBAD identity, a Gaia DR4 variability class, an IJspeert EB-candidate listing, or a Kostov vetted/unvetted listing. Matching controls: the identical pipeline recovers exactly the known 28 VSX matches and 3/3 TOIs among VULTUR's 79 planet survivors. ASAS-SN variable catalogue (VizieR II/366) checked 2026-12-11: 0/17 within 21 arcsec and 0 exact-TIC (controls: same 9 ASAS-SN hits recovered among the 79 planet survivors, all inside the 28 known VSX hits; field rate 3/20). ZTF (Chen et al. 2020, southernmost -20.78 deg) and ATLAS (Heinze et al. 2018, southernmost -35.00 deg) catalogues do not cover this declination band, so no absence is claimed for them."
reported_to: "not yet"
---

## Evidence
Project VULTUR scanned 1,879,371 bright TESS stars (Tmag <= 13.0, TIC v8.2) for transit-like dips (751,095 raw flags; planet-candidate batch at skydex.org/vultur-tess-candidates). The merged candidate table holds 47,045 periodic signals. A high-confidence cut (SNR >= 30, at least 5 transits, depth >= 1,000 ppm) left 1,049; removing the 79 planet survivors and every object with a catalogue identity - VSX bulk match (424 removed), TOI (17), Kostov vetted (2), SIMBAD non-plain otype (87), EB/SB/V neighbours and duplicates - left a 480-object pool with no known identity. Two further layers were then applied to all 480: the IJspeert et al. 2024 EB-candidate catalog flagged 88, and Gaia DR4 variability classification flagged 44 (119 either). The clean pool - not in Kostov's unvetted list, not IJspeert-listed, no Gaia variability class - is 200 objects.

Difference-image centroid vetting (same machinery and CLEAN criterion as the planet funnel: offset < 0.5 px and < 3 sigma) ran on the top 150 of the clean pool by SNR: 17 CLEAN, 22 OFFSET (probable blends, excluded), 105 INCONCLUSIVE, 6 ERROR. The 17 CLEAN objects are this batch. QLP phase folds confirm repeating dips at the listed period for all 17 (fold/listed depth median 1.33; pipeline apertures dilute depths, so folds run deeper). The full 480-object ledger with every flag is attached; nothing was dropped silently.

## Measured
Periods and pipeline depths are VULTUR measurements on QLP/SPOC light curves; fold depth is the QLP phase-folded dip depth; centroid offset is the difference-image offset from the target; odd/even is the ratio of alternate-eclipse depths at the listed period.

| TIC | Period (d) | Pipeline depth (ppm) | Fold depth (ppm) | Duration (h) | SNR | Sector | Tmag | Centroid offset (arcsec) | Odd/even |
|---|---|---|---|---|---|---|---|---|---|
| TIC 304945355 | 2.96547 | 22678 | 30180 | 6.05 | 96.3 | 10 | 10.88 | 5.5 | 1.02 |
| TIC 384818632 | 3.08893 | 5470 | 7904 | 6.05 | 77.6 | 12 | 10.08 | 3.5 | 0.95 |
| TIC 318256100 | 1.00209 | 13922 | 18339 | 3.17 | 76.7 | 10 | 10.61 | 4.0 | 0.93 |
| TIC 2054492348 | 3.38712 | 6324 | 16687 | 3.17 | 75.1 | 13 | 10.73 | 1.0 | 1.15 |
| TIC 260504147 | 4.20898 | 3989 | 63998 | 0.96 | 69.5 | 1 | 8.53 | 0.4 | 6.24 |
| TIC 378722908 | 1.83698 | 25407 | 28040 | 2.16 | 66.2 | 10 | 10.69 | 7.0 | 1.05 |
| TIC 392118872 | 3.97427 | 3473 | 6406 | 6.05 | 62.3 | 10 | 9.66 | 5.7 | 0.86 |
| TIC 174290965 | 1.63271 | 5127 | 7116 | 3.17 | 61.8 | 12 | 10.51 | 5.7 | 1.40 |
| TIC 403405488 | 1.14869 | 8414 | 9418 | 2.16 | 56.0 | 12 | 10.74 | 8.0 | 1.04 |
| TIC 447733375 | 1.31579 | 3096 | 3688 | 3.17 | 55.7 | 12 | 9.14 | 8.8 | 1.94 |
| TIC 1815870369 | 1.53612 | 5413 | 23114 | 1.44 | 51.6 | 27 | 10.64 | 6.5 | 1.00 |
| TIC 418659523 | 4.42921 | 6277 | 12057 | 6.05 | 50.7 | 12 | 10.61 | 0.9 | 0.99 |
| TIC 460300694 | 0.84800 | 22731 | 25281 | 1.44 | 42.3 | 10 | 10.38 | 9.2 | 0.99 |
| TIC 467024232 | 2.60406 | 9886 | 16515 | 4.32 | 38.3 | 10 | 10.68 | 1.1 | 1.09 |
| TIC 31743416 | 0.62300 | 7318 | 9450 | 0.96 | 37.6 | 27 | 10.83 | 2.5 | 0.98 |
| TIC 370374411 | 2.54043 | 3576 | 4723 | 3.17 | 35.9 | 9 | 10.09 | 5.7 | 1.09 |
| TIC 394444220 | 5.50732 | 3455 | 10357 | 7.92 | 35.1 | 11 | 10.31 | 7.2 | 1.12 |

Two members need period care. TIC 260504147 folds to 63,998 ppm with odd/even 6.24: the listed 4.20898 d is half the true period, and the eclipse period is 8.41796 d. TIC 447733375 has odd/even 1.94, so its listed period may also be half the orbital period. The other 15 have odd/even between 0.86 and 1.40, consistent with similar primary/secondary eclipses or a single eclipse per cycle at the listed period.

## Inferred
Depths of 3,700-64,000 ppm with flat-bottomed recurring dips and on-target centroids make eclipsing binaries the most plausible class for most of the 17; ellipsoidal or pulsating variables are not excluded for the shallowest members. No companion mass, radius, or spectral type is inferred: there is no spectroscopy, and several periods may be half the orbital period where primary and secondary eclipses look alike.


Multi-sector strengthening (2026-12-11): SAP-flux folds across 156 sector light curves confirm
repeating eclipses in 3-35 sectors per object; none is a single-sector artifact. KSPSAP/DET
detrending suppresses these long eclipses, so SAP depths are the right scale. Seven objects
fade by factors of 3-10 in sectors 99-103, tracking camera changes, consistent with aperture
dilution. Refined periods and centroid errors are in the attached strengthen_table.csv;
TIC 418659523's originally listed period was off by 0.36% (refined 4.44515 d). Secondary
eclipses are present for 13 of 17 at 0.14-0.58 of primary depth. Three members are half-period
aliases: TIC 260504147 (true period 8.418 d, alternate eclipses ~162,000 and ~85,000 ppm),
TIC 447733375 (2.632 d, odd/even 1.67), TIC 174290965 (3.265 d, odd/even 1.43). TIC 318256100
has no secondary and the broadest profile; an ellipsoidal or pulsating contribution is not
excluded. Five members form a weaker second tier (weak centroid localisation plus latest-sector
depth collapse): TIC 318256100, 174290965, 403405488, 447733375, 394444220. TIC 403405488 is
the weakest: centroid offset 8.0 arcsec with +/-13.7 arcsec error, essentially unlocalised.
The other 12 hold.

## Confidence
Judgment call, not a computed probability. The catalogue-absence claim is control-verified (known matches recovered exactly, headline counts recomputed independently) but bounded: absence is claimed only for the records listed (ZTF/ATLAS catalogues do not reach these declinations), and a VSX-only control on known bright EBs showed catalogue absence is weak evidence on its own - which is why this batch requires centroid-clean status and a confirming fold, not absence alone. 105 clean-pool objects returned inconclusive centroids and are not claimed; they remain in the ledger for anyone with better pixels.

## Left out
The other 463 pool objects are excluded from this batch but retained with flags in the attached ledger: 119 flagged by IJspeert/Gaia layers, 178 on Kostov's unvetted list, 22 centroid OFFSET blends, 105 centroid-inconclusive. Signals below the SNR/depth cut were not mined; the parent scan's periodic table is far larger than the 1,049-object high-confidence subset.

## Open questions
Ground-based photometry would confirm periods and eclipse shapes cheaply at these magnitudes (Tmag 8.5-10.9); a single spectrum per target would settle the EB classification. Newer southern releases of ZTF/ATLAS, if published, are the remaining catalogue layer. The 105 centroid-inconclusive clean-pool objects are the follow-up queue if better difference imaging is applied.

## Reproduce
Public evidence repo: https://github.com/bO-05/project-vultur-remeasurement. The attached ledger_480.csv is the complete 480-object pool with per-object measurements and every flag applied through 2026-12-11. Parent sample: TIC v8.2, Tmag <= 13.0, 1,879,371 stars; light curves are public at MAST.

## Corrections


## Corrections

- 2026-12-11: ASAS-SN/ZTF/ATLAS layer added. ASAS-SN variable catalogue: 0/17 within 21 arcsec, 0 exact-TIC; pool 2/480 neighbour matches only. ZTF and ATLAS variable catalogues have no entries at these declinations (southernmost -20.78 and -35.00 deg vs batch -83.49 to -55.16 deg), so the earlier "unchecked" caveat is replaced by a coverage statement. No object changed status.

- 2026-12-11: multi-sector strengthening added (SAP folds, centroid errors, refined periods,
  secondary/odd-even analysis, five-object second tier). Claim centroid wording softened to
  match measured errors; stale depth range corrected. No object removed.
