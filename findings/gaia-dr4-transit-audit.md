---
id: gaia-dr4-transit-audit
name: "TESS Transit Audit of 60 Bright Gaia DR4 Exoplanet Candidates (Project VULTUR)"
batch_count: 60
short_description: "60 bright Gaia DR4 candidates folded in TESS: 4 eclipse, 45 depth-limited, 11 inconclusive"
claim: "Of the 60 brightest Gaia DR4 astrometric exoplanet candidates with periods 1-30 d (G <= 12, Tmag <= 12.5), 4 eclipse at the Gaia period in TESS light curves (2 with stellar-mass Gaia companions, 1 with a brown-dwarf-range mass floor, 1 with planetary-mass Gaia bounds but an on-target eclipse and secondary - see Corrections), 45 show no transit down to a measured 3-sigma depth limit (median 113 ppm) below the shallowest plausible transit for the implied companion, and 11 are inconclusive. Non-transits are geometry, not refutations of the Gaia solutions."
claim_type: audit
status: candidate
kind: transit audit of Gaia DR4 candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/gaia-dr4-transit-audit/cutout-256640207.webp"
      label: "DSS2 Red - TIC 256640207, Gaia-ASOI-07908 (N up, E left)"
    - src: "findings/assets/gaia-dr4-transit-audit/cutout-287887120.webp"
      label: "DSS2 Red - TIC 287887120, Gaia-ASOI-08151 (N up, E left)"
    - src: "findings/assets/gaia-dr4-transit-audit/cutout-446089922.webp"
      label: "DSS2 Red - TIC 446089922, Gaia-ASOI-07751 (N up, E left)"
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
  - "TIC 256640207"
  - "TIC 240671326"
  - "TIC 287887120"
  - "TIC 446089922"
summary_rows:
  - label: sample
    value: "60 brightest Gaia DR4 astrometric exoplanet candidates, period 1-30 d, G <= 12, Tmag <= 12.5 (from 9,595 candidates; 140 period/brightness-eligible)"
  - label: result
    value: "4 eclipse at the Gaia period (3 centroid-clean, 1 inconclusive), 45 no transit to measured depth limits, 11 inconclusive"
  - label: controls
    value: "10 known TOI planets: 8/10 depths recovered within factor 3; 10 field stars: 0/10 false alarms"
  - label: status
    value: "audit - non-transits do not refute Gaia solutions; full 60-row ledger attached"
viewer_data:
  plot:
    mode: phase
    x_label: "Phase (P = 1.183 d)"
    y_label: "Relative flux (ppm)"
    series:
      - label: "TIC 256640207 (Gaia-ASOI-07908) - QLP, 120 phase bins (median)"
        points: [[0.0042, -158552.3, 884.9], [0.0125, -147770.8, 3148.6], [0.0208, -121146.2, 4566.6], [0.0292, -96187.9, 5848.3], [0.0375, -65762.6, 3381.3], [0.0458, -36757.3, 4015.8], [0.0542, -18558.6, 1832.8], [0.0625, -7988.3, 668.3], [0.0708, -5426.8, 420.3], [0.0792, -4508.4, 409.0], [0.0875, -3668.8, 408.2], [0.0958, -3363.9, 432.3], [0.1042, -2400.1, 457.1], [0.1125, -1376.3, 331.1], [0.1208, -955.3, 505.9], [0.1292, 611.4, 570.2], [0.1375, 776.6, 294.9], [0.1458, 2040.2, 474.7], [0.1542, 3145.6, 447.6], [0.1625, 3839.1, 660.4], [0.1708, 4824.6, 330.9], [0.1792, 5827.9, 540.6], [0.1875, 6293.5, 374.4], [0.1958, 6718.6, 787.0], [0.2042, 8067.1, 404.3], [0.2125, 7381.7, 689.9], [0.2208, 8969.9, 359.0], [0.2292, 8981.8, 559.8], [0.2375, 9034.2, 234.7], [0.2458, 9995.1, 361.2], [0.2542, 9466.6, 285.0], [0.2625, 9209.5, 239.4], [0.2708, 8954.7, 256.3], [0.2792, 9187.5, 307.2], [0.2875, 8579.6, 94.0], [0.2958, 8437.7, 186.2], [0.3042, 7319.1, 106.6], [0.3125, 7373.1, 225.0], [0.3208, 6303.5, 267.5], [0.3292, 5833.0, 318.1], [0.3375, 4690.1, 511.4], [0.3458, 3535.5, 339.1], [0.3542, 2529.7, 392.7], [0.3625, 2470.7, 709.7], [0.3708, 895.2, 479.0], [0.3792, -639.4, 540.8], [0.3875, -772.0, 694.9], [0.3958, -1003.4, 724.0], [0.4042, -2495.3, 630.6], [0.4125, -3213.6, 647.1], [0.4208, -4759.6, 775.8], [0.4292, -4547.1, 582.1], [0.4375, -6711.0, 470.8], [0.4458, -18399.8, 3735.2], [0.4542, -53106.7, 7285.8], [0.4625, -94918.2, 8956.9], [0.4708, -145765.0, 6019.8], [0.4792, -194184.6, 8288.3], [0.4875, -229311.9, 4376.6], [0.4958, -254293.5, 2019.1], [0.5042, -257991.8, 354.8], [0.5125, -240981.0, 4438.1], [0.5208, -196823.6, 8072.6], [0.5292, -156282.7, 9428.6], [0.5375, -103980.3, 5310.1], [0.5458, -56640.0, 7730.6], [0.5542, -26983.3, 4444.6], [0.5625, -8649.7, 1047.2], [0.5708, -5393.3, 439.0], [0.5792, -4375.9, 213.7], [0.5875, -3212.0, 123.9], [0.5958, -2616.7, 287.4], [0.6042, -1721.7, 137.6], [0.6125, -1059.9, 252.8], [0.6208, 243.7, 131.8], [0.6292, 355.1, 214.6], [0.6375, 1713.1, 105.1], [0.6458, 2021.8, 365.3], [0.6542, 3203.8, 375.2], [0.6625, 4764.0, 346.8], [0.6708, 4803.1, 482.7], [0.6792, 5593.9, 495.6], [0.6875, 6443.3, 460.3], [0.6958, 7238.9, 368.8], [0.7042, 7231.9, 671.3], [0.7125, 7968.8, 391.6], [0.7208, 6708.9, 626.1], [0.7292, 8155.7, 567.6], [0.7375, 8135.4, 659.7], [0.7458, 7671.2, 800.4], [0.7542, 8203.1, 718.1], [0.7625, 7633.5, 648.5], [0.7708, 7598.6, 595.4], [0.7792, 7480.1, 547.5], [0.7875, 6442.2, 584.6], [0.7958, 6618.3, 355.7], [0.8042, 5431.5, 678.9], [0.8125, 3826.3, 586.0], [0.8208, 4069.3, 535.7], [0.8292, 2329.7, 875.6], [0.8375, 2446.1, 438.1], [0.8458, 1294.8, 540.5], [0.8542, 344.5, 488.8], [0.8625, -451.2, 490.5], [0.8708, -777.2, 384.1], [0.8792, -2626.7, 409.1], [0.8875, -3453.2, 520.9], [0.8958, -3995.9, 466.4], [0.9042, -4427.1, 361.5], [0.9125, -5217.1, 425.4], [0.9208, -6638.8, 524.2], [0.9292, -6512.9, 336.9], [0.9375, -8378.4, 232.9], [0.9458, -14716.8, 1722.8], [0.9542, -36852.4, 3814.9], [0.9625, -60511.9, 5270.5], [0.9708, -91113.1, 3229.2], [0.9792, -120749.9, 4769.2], [0.9875, -141851.8, 2747.5], [0.9958, -156322.2, 661.7]]
reproduce:
  command: null
  files:
    - path: findings/code/gaia-dr4-transit-audit/audit.csv
      label: "Full 60-target ledger: Gaia parameters, fold metrics, depth limits, verdicts"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "Gaia DR4 gaiadr4.gaia_exoplanet_candidates + nss_two_body_orbit; NASA TESS QLP/SPOC light curves via MAST"
credit:
  observed_by: "ESA Gaia + NASA TESS (public archives)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "Gaia DR4 + NASA TESS"
  release: "Gaia DR4 candidate table; QLP + SPOC FFI light curves"
  usage_rules: "Public archive data; no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources:
    - "Gaia DR4 gaiadr4.gaia_exoplanet_candidates joined to nss_two_body_orbit (9,595 candidates)"
    - "NASA Exoplanet Archive confirmed planets and TOI list (0 matches in sample, nearest TOI over 700 arcsec)"
    - "Project VULTUR candidate batches (0 overlap)"
  result: "Named known systems were removed before sampling. None of the 60 has an NEA/TOI entry, including the 4 eclipsing systems. Gaia's candidate classification is the prior claim under audit, not a confirmation."
reported_to: "not yet"
---


Gaia DR4 lists 9,595 exoplanet candidates, most found astrometrically. An astrometric orbit does
not mean the companion transits: for random inclinations, most will not. This audit folded TESS
light curves at the Gaia period for the 60 brightest astrometric candidates with periods of
1-30 days and measured what is actually there.

## Result

- **4 of 60 eclipse at the Gaia period.** Two have stellar-mass Gaia companions and are
  eclipsing-binary confirmations; the other two have substellar Gaia mass bounds (below):
  - Gaia-ASOI-07908 / TIC 256640207, P = 1.183 d, primary 194,861 ppm, secondary 119,515 ppm,
    companion mass about 1.14 solar masses. Fold plotted above.
  - Gaia-ASOI-07766 / TIC 240671326, P = 5.515 d, primary 38,671 ppm, secondary 4,334 ppm,
    companion mass lower bound 0.52 solar masses.
  - Gaia-ASOI-08151 / TIC 287887120, P = 1.629 d, primary 16,442 ppm, secondary 22,533 ppm
    (broad box). Gaia companion mass is a lower bound only: 0.046 solar masses, no upper bound.
  - Gaia-ASOI-07751 / TIC 446089922, P = 1.438 d, primary 7,281 ppm, secondary 2,972 ppm
    (broad box). Gaia companion mass bounds are planetary: 0.0075-0.0114 solar masses
    (7.9-12.0 Jupiter masses), yet the eclipse is on-target with a secondary, and per-sector
    fold depth is unstable (2,526 / 24,040 / 45,723 ppm). Either Gaia's bounds are wrong here
    or the astrometric solution mis-weighs a luminous companion. This is the one system in the
    audit that warrants spectroscopic follow-up.
- **45 of 60 show no transit**, with a measured 3-sigma depth limit (median 113 ppm across the
  59 targets with light curves) below the shallowest plausible transit for the implied companion.
  This is geometry, not refutation: inclination is known for 21 of 60, and the impact parameter
  is below 1 for only 4 of those. A non-transiting companion is the expected outcome.
- **11 of 60 inconclusive**, including one single 43%-deep eclipse with one cycle covered
  (Gaia-ASOI-06933), one grazing case near b = 0.90 (Gaia-ASOI-06699), one target with no
  QLP/SPOC light curve, and several 1,000-3,400 ppm dips that offset-period controls beat amid
  stellar variability.

## Method and controls

All-sector QLP light curves (SPOC fallback; 59 of 60 QLP), per-sector flattening, phase-free
box search at the Gaia period using phase-binned medians, 12 offset-period controls per target,
secondary / odd-even / cycle-repeatability checks, depth limit at the expected duration. An
initial mean-in-box version was discarded after controls exposed single-event artifacts.

Controls: 10 known transiting TOI planets, 8 of 10 depths recovered within a factor of 3
(median ratio about 0.6, QLP dilution), 7 of 10 above controls. Ten random field stars:
depths 65-272 ppm for 9 of 10, all below controls, false-alarm rate 0 of 10 under the
transit-consistent criteria.

## Limits

Box depths run shallower than fitted eclipse depths (QLP dilution, full-duration box,
detrending). The audit covers the brightest 60 of 140 period/brightness-eligible astrometric
candidates, not the full Gaia list. Depth limits assume the Gaia period and a central transit
duration; eccentric or grazing geometries weaken them. The full 60-row ledger with Gaia
parameters, fold metrics, depth limits, and per-target verdict reasons is attached as
audit.csv.

Audit run by Project VULTUR (Gilang Adam), an independent search of NASA's public TESS archive.

## Corrections

- 2026-12-11: the original claim "all 4 are stellar-mass" was wrong against this entry's own
  ledger and is corrected above: TIC 256640207 (1.144 solar masses) and TIC 240671326 (lower
  bound 0.522) are stellar; TIC 287887120 has a 0.046 solar-mass lower bound only; TIC 446089922
  has planetary-mass bounds (7.9-12.0 Jupiter masses). Centroid vetting added the same day
  (TESSCut/SPOC difference imaging, CLEAN = offset < 0.5 px and < 3 sigma): TIC 256640207 CLEAN
  (0.008 px, 0.2 arcsec), TIC 240671326 CLEAN (0.211 px, 4.4 arcsec), TIC 446089922 CLEAN
  (0.056 px, 1.2 arcsec), TIC 287887120 INCONCLUSIVE (0.208 px, 4.4 arcsec, 12.5 sigma formal;
  inside one pixel, not neighbour-EB scale, but not centroid-clean). No eclipse sits on a
  neighbour at pixel scale. Gaia neighbour census within 1 px not checked (Gaia TAP unreachable
  that day).
