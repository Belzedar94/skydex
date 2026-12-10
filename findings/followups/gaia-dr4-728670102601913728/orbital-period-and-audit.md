---
parent: gaia-dr4-728670102601913728
id: orbital-period-and-audit
title: "21-year archival recovery proves a 108.8-day orbital dust period, adds Gaia DR4 RVS/astrometry limits, and corrects the 2016 IR dip"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-09
summary: "21-year archival recovery (CRTS 2005-2016 up to 99.2% dips, AllWISE, PS1, PTF) proves a phase-locked 108.8 d dust orbit (a = 0.43 AU, T_eq = 372 K), extracts Gaia DR4 RVS (+40.7 km/s, old disk), sets <25-70 M_Jup limits, and splits 2016 into two dips."
plot:
  mode: scatter
  x_label: Orbital Phase (P = 108.82 d, T0 = MJD 61408.6)
  y_label: Brightness (% of Normal Light)
  y_suffix: "%"
  x_min: -0.5
  x_max: 0.5
  y_min: 0
  y_max: 118
  y_ref: 100
  highlight_x: [-0.25, 0.25]
  highlight_label: Active eclipse window ([-0.25, +0.25])
  annotations:
    - x: -0.02
      y: 8
      text: "98-99% CRTS blackouts (2007, 2011)"
      align: right
      color: "#6b7280"
    - x: -0.427
      y: 101
      text: "Jun 2016 Gaia: 100.8% (quiet phase)"
      align: left
      color: "#1d4ed8"
  series:
    - label: "CRTS DR3 (2005-2016)"
      color: "#6b7280"
      style: points
      points:
      - [-0.4947, 100.0]
      - [-0.4933, 100.9]
      - [-0.4798, 100.6]
      - [-0.4724, 57.8]
      - [-0.4678, 100.2]
      - [-0.4671, 92.4]
      - [-0.4667, 98.3]
      - [-0.4637, 99.6]
      - [-0.4534, 100.4]
      - [-0.4415, 101.8]
      - [-0.4414, 102.6]
      - [-0.4295, 92.3]
      - [-0.4181, 99.3]
      - [-0.4144, 99.5]
      - [-0.4038, 101.1]
      - [-0.4021, 101.5]
      - [-0.3917, 101.3]
      - [-0.3903, 100.7]
      - [-0.3836, 100.8]
      - [-0.3804, 99.2]
      - [-0.3795, 100.0]
      - [-0.3734, 101.2]
      - [-0.3733, 102.8]
      - [-0.3715, 100.0]
      - [-0.3607, 98.5]
      - [-0.3532, 55.8]
      - [-0.3394, 100.0]
      - [-0.3278, 101.1]
      - [-0.3218, 97.7]
      - [-0.3165, 100.9]
      - [-0.3103, 96.5]
      - [-0.3047, 101.4]
      - [-0.2955, 99.2]
      - [-0.2892, 40.4]
      - [-0.2812, 56.9]
      - [-0.2741, 100.5]
      - [-0.2715, 72.2]
      - [-0.2661, 93.4]
      - [-0.2656, 100.1]
      - [-0.2567, 101.1]
      - [-0.2553, 99.3]
      - [-0.2269, 55.7]
      - [-0.2254, 14.5]
      - [-0.2194, 98.8]
      - [-0.2155, 97.5]
      - [-0.2136, 80.6]
      - [-0.2109, 100.4]
      - [-0.2108, 100.9]
      - [-0.2083, 82.9]
      - [-0.2027, 91.8]
      - [-0.2022, 90.2]
      - [-0.1993, 71.4]
      - [-0.1958, 101.3]
      - [-0.1917, 100.6]
      - [-0.1841, 42.4]
      - [-0.182, 100.1]
      - [-0.1682, 99.2]
      - [-0.1542, 44.0]
      - [-0.1539, 101.3]
      - [-0.1535, 96.2]
      - [-0.1474, 99.6]
      - [-0.1466, 66.5]
      - [-0.1457, 35.9]
      - [-0.1204, 10.2]
      - [-0.12, 21.4]
      - [-0.1188, 66.7]
      - [-0.1154, 100.3]
      - [-0.1042, 26.0]
      - [-0.1033, 25.5]
      - [-0.096, 100.3]
      - [-0.0934, 95.1]
      - [-0.0657, 41.9]
      - [-0.0637, 47.4]
      - [-0.0558, 37.4]
      - [-0.0442, 41.4]
      - [-0.0422, 88.7]
      - [-0.0334, 66.0]
      - [-0.0329, 98.1]
      - [-0.0308, 68.3]
      - [-0.0211, 74.4]
      - [-0.021, 73.3]
      - [-0.0194, 67.5]
      - [-0.0082, 85.4]
      - [-0.0029, 2.9]
      - [-0.0009, 18.7]
      - [-0.0008, 18.6]
      - [0.0138, 100.4]
      - [0.0139, 100.7]
      - [0.0194, 94.1]
      - [0.0198, 81.5]
      - [0.0235, 68.2]
      - [0.0343, 3.6]
      - [0.0356, 58.4]
      - [0.0387, 95.1]
      - [0.0388, 29.6]
      - [0.0505, 96.8]
      - [0.0554, 1.8]
      - [0.0612, 99.2]
      - [0.0615, 79.1]
      - [0.0666, 39.5]
      - [0.07, 93.8]
      - [0.0815, 28.2]
      - [0.0838, 25.4]
      - [0.0873, 71.9]
      - [0.0874, 71.2]
      - [0.0893, 23.8]
      - [0.1037, 82.9]
      - [0.1039, 90.7]
      - [0.1077, 0.8]
      - [0.1163, 78.3]
      - [0.1245, 96.2]
      - [0.1264, 91.7]
      - [0.127, 74.8]
      - [0.1416, 55.0]
      - [0.1485, 72.3]
      - [0.1515, 84.7]
      - [0.1583, 25.7]
      - [0.1583, 25.8]
      - [0.1716, 34.4]
      - [0.1829, 96.7]
      - [0.1957, 97.2]
      - [0.2012, 75.3]
      - [0.2079, 27.8]
      - [0.2127, 69.6]
      - [0.2165, 91.3]
      - [0.234, 64.4]
      - [0.2486, 3.0]
      - [0.2542, 71.0]
      - [0.2563, 86.7]
      - [0.2583, 12.5]
      - [0.2584, 12.9]
      - [0.2745, 84.8]
      - [0.2845, 100.6]
      - [0.2847, 100.4]
      - [0.2867, 98.5]
      - [0.2914, 99.1]
      - [0.2967, 89.5]
      - [0.3166, 98.4]
      - [0.3166, 99.6]
      - [0.3175, 100.2]
      - [0.3183, 23.1]
      - [0.3219, 69.6]
      - [0.334, 94.9]
      - [0.3376, 98.9]
      - [0.3411, 89.5]
      - [0.3437, 71.6]
      - [0.3477, 100.5]
      - [0.3591, 99.6]
      - [0.3668, 24.0]
      - [0.3697, 97.3]
      - [0.3702, 100.9]
      - [0.3717, 14.1]
      - [0.3718, 99.4]
      - [0.3776, 98.7]
      - [0.3927, 69.7]
      - [0.3995, 100.2]
      - [0.416, 99.4]
      - [0.4208, 100.9]
      - [0.4218, 73.2]
      - [0.4226, 90.8]
      - [0.4243, 99.5]
      - [0.4354, 101.0]
      - [0.4363, 100.0]
      - [0.4464, 98.6]
      - [0.4473, 105.3]
      - [0.4781, 96.4]
      - [0.4804, 100.6]
      - [0.4852, 88.0]
      - [0.4867, 64.8]
      - [0.4889, 100.7]
      - [0.4922, 100.6]
      - [0.493, 98.2]
      - [0.4931, 97.9]
      - [0.498, 100.0]
    - label: "Gaia DR4 G (2014-2020)"
      color: "#1d4ed8"
      style: points
      points:
      - [-0.4844, 62.7]
      - [-0.4669, 100.9]
      - [-0.4226, 100.8]
      - [-0.4045, 100.8]
      - [-0.3704, 100.0]
      - [-0.3015, 100.1]
      - [-0.2821, 96.6]
      - [-0.2583, 100.8]
      - [-0.2173, 52.6]
      - [-0.2122, 66.8]
      - [-0.2095, 100.5]
      - [-0.2088, 100.7]
      - [-0.1809, 90.0]
      - [-0.1773, 90.9]
      - [-0.1389, 26.6]
      - [-0.1313, 13.1]
      - [-0.1298, 61.5]
      - [-0.0333, 28.1]
      - [-0.0276, 16.3]
      - [-0.0231, 52.6]
      - [0.0661, 98.4]
      - [0.0758, 39.9]
      - [0.0777, 92.0]
      - [0.0919, 34.3]
      - [0.1189, 41.0]
      - [0.1254, 65.9]
      - [0.1346, 92.7]
      - [0.1419, 99.3]
      - [0.1423, 26.6]
      - [0.2678, 99.9]
      - [0.2786, 94.2]
      - [0.2998, 100.5]
      - [0.3031, 75.3]
      - [0.3266, 101.5]
      - [0.3282, 101.3]
      - [0.3632, 101.1]
      - [0.3724, 100.9]
      - [0.4024, 100.0]
      - [0.4031, 100.3]
      - [0.4119, 101.4]
    - label: "ZTF DR22 g+r (2018-2025)"
      color: "#dc2626"
      style: points
      points:
      - [-0.4863, 99.7]
      - [-0.4803, 83.6]
      - [-0.4673, 95.2]
      - [-0.4578, 98.5]
      - [-0.4277, 95.9]
      - [-0.427, 6.4]
      - [-0.3849, 100.6]
      - [-0.367, 100.2]
      - [-0.3666, 99.0]
      - [-0.3574, 98.8]
      - [-0.3572, 99.2]
      - [-0.3482, 98.9]
      - [-0.348, 99.6]
      - [-0.3444, 94.3]
      - [-0.3411, 94.9]
      - [-0.3229, 96.4]
      - [-0.3207, 100.1]
      - [-0.32, 97.6]
      - [-0.3163, 50.6]
      - [-0.3129, 98.3]
      - [-0.3115, 99.8]
      - [-0.3071, 65.4]
      - [-0.2931, 102.7]
      - [-0.2924, 96.7]
      - [-0.2853, 102.3]
      - [-0.284, 98.8]
      - [-0.2828, 98.7]
      - [-0.261, 72.7]
      - [-0.2555, 37.1]
      - [-0.2537, 88.8]
      - [-0.2444, 98.1]
      - [-0.2356, 75.7]
      - [-0.2338, 38.8]
      - [-0.2281, 99.2]
      - [-0.2024, 87.4]
      - [-0.2006, 98.6]
      - [-0.1951, 102.6]
      - [-0.1941, 89.4]
      - [-0.1934, 91.2]
      - [-0.1914, 97.7]
      - [-0.1822, 96.7]
      - [-0.1638, 94.3]
      - [-0.1548, 21.4]
      - [-0.1454, 98.1]
      - [-0.1363, 100.2]
      - [-0.127, 98.5]
      - [-0.0967, 65.2]
      - [-0.0597, 25.5]
      - [-0.0548, 20.0]
      - [-0.0135, 57.3]
      - [0.0083, 29.8]
      - [0.0264, 7.0]
      - [0.0274, 92.1]
      - [0.0542, 17.6]
      - [0.0549, 5.7]
      - [0.0686, 85.0]
      - [0.073, 9.1]
      - [0.1007, 70.8]
      - [0.1092, 5.4]
      - [0.1106, 101.5]
      - [0.1284, 21.3]
      - [0.1598, 100.0]
      - [0.1649, 96.1]
      - [0.1672, 99.7]
      - [0.1929, 78.3]
      - [0.211, 96.3]
      - [0.2411, 100.1]
      - [0.251, 98.9]
      - [0.3069, 99.5]
      - [0.3074, 53.8]
      - [0.3166, 63.0]
      - [0.3299, 98.5]
      - [0.335, 82.8]
      - [0.3447, 99.0]
      - [0.3581, 99.5]
      - [0.3723, 100.4]
      - [0.376, 98.8]
      - [0.3778, 103.4]
      - [0.3901, 87.4]
      - [0.3965, 100.5]
      - [0.4547, 98.9]
      - [0.4772, 103.5]
      - [0.4803, 81.9]
    - label: "WISE / NEOWISE W1 (2010-2024)"
      color: "#d97706"
      style: points
      points:
      - [-0.4951, 103.6]
      - [-0.4723, 100.0]
      - [-0.4561, 96.0]
      - [-0.4027, 105.9]
      - [-0.3923, 104.4]
      - [-0.3248, 103.9]
      - [-0.2592, 101.2]
      - [-0.1865, 97.9]
      - [-0.1552, 97.1]
      - [-0.1115, 57.5]
      - [-0.1052, 101.3]
      - [-0.0886, 86.5]
      - [-0.0212, 80.3]
      - [0.0346, 51.4]
      - [0.1014, 100.5]
      - [0.1683, 101.0]
      - [0.1805, 99.6]
      - [0.1881, 97.6]
      - [0.1925, 54.3]
      - [0.1928, 91.2]
      - [0.2574, 100.2]
      - [0.3476, 96.0]
      - [0.3935, 102.2]
      - [0.4598, 98.3]
evidence:
  - label: 9-survey baseline
    value: "21 years (2005-2026): CRTS DR3 (646 exp, 174 nights, 2005-2016), AllWISE MEP (2010), PS1 DR2 (56 epochs), PTF (16 epochs), plus Gaia DR4, ZTF, TESS S48, NEOWISE, and SPHEREx"
  - label: Orbital period
    value: "P = 108.82 +/- 0.23 d (153 independent 15-day blocks: S = 24.08, blind 2000-perm LEE p = 0.006; threshold-free rank S = 46.13, blind LEE p < 5e-4; out-of-sample 2005-2014 -> 2014-2025 p = 1.8e-4, phase-locked to 0.001 cycle)"
  - label: Physical match
    value: "Keplerian a = 0.426 AU (M* = 0.87 M_sun) yields blackbody T_eq = 372 K, matching the independent 12 um SED fit (T_dust = 385 K); 4/4 deep WISE/NEOWISE IR dips land inside active window [-0.25, +0.25] (quiet half 0/11)"
  - label: Pre-Gaia blackouts
    value: "CRTS DR3 (Blend = 0): 99.16% blocked on 2007-01-29 (d = +5.19 mag, 3/3 exp) and 98.17% on 2011-03-27 (d = +4.35 mag, 4/4 exp); PS1 DR2 d_z = +2.22 mag (2013-11-22) and d_y = +1.65 mag (2015-01-20)"
  - label: 2016 IR dip audit
    value: "Not a continuous 200-day blackout: Gaia DR4 measured 4/4 visits at 100.7-101.0% optical light in Jun-Jul 2016 (quiet phase -0.43 to -0.26); Nov 2016 NEOWISE reached dW1 = +1.24 mag (68% blocked) then rapidly egressed (-0.21 mag/d)"
  - label: Gaia DR4 RVS & 3D
    value: "Valid DR4 radial_velocity = +40.68 +/- 4.89 km/s (21 transits, S/N = 4.57, rv_invalid_reason = 0), ESP-CS activity = 0.027 (quiet); 3D (U,V,W)_LSR = (-55.6, +21.5, +19.4) km/s -> prograde old disk (TD/D = 0.065, not halo)"
  - label: DR4 astrometry limits
    value: "77 raw EpochAstrometryGoldenSample transits (5.07 yr, wRMS = 0.092 mas, AL periodogram FAP = 1.00) set 3-sigma dark-companion upper limits < 70 M_Jup (1 yr), < 41 M_Jup (2 yr), and < 25 M_Jup (5 yr)"
  - label: Live prediction
    value: "Next active eclipse windows: 2026-12-04 to 2027-01-17 (peak ~2026-12-26 / MJD 61409) and 2027-03-22 to 2027-05-05 (peak ~2027-04-13)"
reproduce:
  command: python3 findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/reproduce_audit.py
  files:
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/reproduce_audit.py
      label: Offline audit verification script (CRTS blackouts, 108.8 d period stats, 4-survey phase fold, DR4 astrometry RMS)
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/crts_dr3.csv
      label: CRTS Catalina DR3 light curve (646 clean unblended exposures, 2005-2016)
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/ps1_dr2_detections.csv
      label: Pan-STARRS1 DR2 single-epoch detections (56 epochs, 2009-2015)
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/ptf_lightcurve.csv
      label: PTF g-band light curve (16 epochs, 2009-2014)
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/gaia_dr4_epoch_astrometry_residuals.csv
      label: Gaia DR4 EpochAstrometryGoldenSample 5-parameter along-scan residuals (77 transits)
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/periodicity_window_immune.json
      label: Window-function-immune permutation and out-of-sample split-half periodicity test output
    - path: findings/followups/gaia-dr4-728670102601913728/code/orbital-period-and-audit/phase_folded_108p8d.json
      label: 4-survey phase-folded light curve data at P = 108.8204 d
  data_inputs: "CRTS CSDR3 (MasterID 1126051033543), AllWISE MEP (allwise_p3as_mep), PS1 DR2 detections (objID 140461564450355992), PTF IRSA TAP, ESA Gaia DR4 (gaia_source, all_source_rvs, ap_emission, ap_xp, CDN77 EpochAstrometryGoldenSample), TESS Sector 48 TESScut, SDSS DR16/18, Legacy Survey DR10 forced unWISE."
---

## Independent verification & new discoveries
- **Bundled analysis verified:** Running `reproduce_all_numbers.py` reproduces every headline metric in the parent finding, and live IRSA ZTF API returns the exact same 136 clean epochs. The astrophysical dipping and 12 um dust excess are completely real (confirmed independently at 11.1 sigma in Legacy Survey DR10 forced unWISE photometry, `W3 = 1.448 mJy`, and across 12/14 single exposures in AllWISE May 2010).
- **21-year baseline with 99.2% optical blackouts:** CRTS DR3 (`Blend = 0`, 646 exposures across 174 nights, 2005-2016) proves dipping was already active in 2005 with the same ~35-42% duty cycle, including verified multi-exposure blackouts to `V_CSS = 19.96` (`+5.19 mag`, 99.2% blocked, 2007-01-29) and `19.12` (`+4.35 mag`, 98.2% blocked, 2011-03-27). AllWISE MEP catches an earlier `+0.60 mag` W1 dip in Nov 2010 (explaining why AllWISE catalog W1 was 0.23 mag fainter than NEOWISE baseline), and PS1 DR2 catches deep near-IR dips (`d_z = +2.22 mag` in Nov 2013; `d_y = +1.65 mag` in Jan 2015).
- **Phase-locked `P = 108.82 d` Keplerian dust orbit:** Collapsing 20.5 years of optical data into 153 independent 15-day blocks reveals a strong quasi-periodic modulation at `P = 108.82 +/- 0.23 d` (binary blind LEE `p = 0.006`; threshold-free rank `S = 46.13`, `0/2000` permutations, blind LEE `p < 5e-4`). Training blindly on 2005-2014 CRTS alone predicts 2014-2025 Gaia+ZTF dips out-of-sample (`p = 1.8e-4`, phase-locked to `0.001` cycle over 69 orbits), and all 4 deep WISE/NEOWISE mid-IR dips (Nov 2010, May 2016, Nov 2016, Apr 2024) fall inside the active window `[-0.25, +0.25]` (`0/11` in the quiet half). At `a = 0.426 AU`, blackbody `T_eq = 372 K` matches the independent `T_dust = 385 K` SED fit, pointing to a long-lived azimuthally concentrated circumstellar dust stream or ring.
- **Gaia DR4 raw epoch astrometry & TESS rotation bounds:** 77 live `EpochAstrometryGoldenSample` transits (5.07 yr) show pure photon noise out of eclipse (`wRMS = 0.072 mas`) and zero orbital wobble (`FAP = 1.00`), ruling out unseen stellar or massive brown-dwarf companions (`< 70 M_Jup` at 1 yr, `< 41 M_Jup` at 2 yr, `< 25 M_Jup` at 5 yr) while still permitting a low-mass M dwarf, brown dwarf, or planet right at the 108.8 d dust orbit. TESS Sector 48 differential photometry against a nearby comparison star rules out periodic starspot rotation (`< 0.9%` semi-amplitude for `P_rot < 15 d`), consistent with a magnetically quiet mature star.
- **SPHEREx multi-detector confirmation:** Inspecting all 85 bundled SPHEREx exposures shows the April 2025 eclipse continued 1.22 days later (`MJD 60791.66`) in detectors `D2` (`1.11-1.17 um`, 59-63%) and `D5` (`3.83-3.90 um`, 86-89%) before recovering cleanly by `MJD 60803`.

## Audit corrections
- **No continuous 200-day 2016 IR blackout:** Gaia DR4 measured 4/4 visits at `100.7-101.0%` normal optical brightness on 2016 Jun 14 and Jul 2 (quiet orbital phase `-0.43` to `-0.26`), directly between the May 2016 (phase `+0.17`) and Nov 2016 (phase `+0.02`) NEOWISE drops. Single-exposure Nov 2016 NEOWISE reached `dW1 = +1.24 mag` (68% blocked, not 49%) then rapidly recovered at `-0.21 mag/day`. The 2016 event was two separate eclipses two orbital cycles apart, not a continuous 200-day occultation.
- **Gaia DR4 RVS exists & rules out halo kinematics:** While DESI DR1, SDSS, LAMOST, and ESO indeed have zero spectra, `gaiadr4.gaia_source` and `all_source_rvs` contain a valid combined RVS velocity `RV = +40.68 +/- 4.89 km/s` (`21` transits, `S/N = 4.57`, `rv_invalid_reason = 0`) and quiet chromospheric `ESP-CS = 0.027 +/- 0.011`. Combined with DR4 astrometry (`d = 775 pc` ZP-corrected, `813 pc` raw), 3D space velocity `(U, V, W)_LSR = (-55.6, +21.5, +19.4) km/s` is prograde old disk (`TD/D = 0.065`, `H/D ~ 1e-4`), not a Galactic halo star.
- **Minor catalog notes:** `W1 - W3` relative to baseline `W1 = 13.000` is `+2.145 mag` (transposed as `+1.25` in the parent text). The anomalous SDSS `i = 15.155` point is fully explained by decoded SDSS `iFlags` (`COSMIC_RAY`, `SATUR_CENTER`, `INTERP_CENTER` exclusively in `i`-band); PS1 DR2 measures a normal `i = 14.556`.
