# Pre-registered predictions for never-used TESS data (written 2026-10-09 19:43:01 UTC)

The QLP light curves listed below were NOT used by the survey (the AWS mirror it used stops at sector 98) and
have not been downloaded or inspected by this project at the time of writing. They will be fetched from MAST
only after this file is saved and its SHA-256 hash recorded.

## Fixed analysis (decided now, applied unchanged)
1. Load each QLP file with ph.data.load_product (DET_FLUX or KSPSAP_FLUX, QUALITY == 0, median-normalised).
2. Bin to 10 min (ph.lc.bin_lc), detrend with the 0.75-day biweight (ph.lc.biweight_trend), noise = robust std.
3. In-transit = within T14/2 of a predicted mid-time below (T14 from the transit fit); a transit counts as covered
   if >= 50% of its expected points exist. Depth = 1 - weighted mean in-transit flux; error from the robust std.
4. Null: the same measurement at 2000 random phase offsets (uniform in [T14, P - T14]) at the same period;
   p = (number of null S/N >= observed S/N + 1) / 2001.
5. Verdict per star (all sectors combined):
   PASS  if S/N >= 3 and p < 0.01;
   FAIL  if S/N < 1 and the depth is below the expected depth by more than 3 sigma;
   INCONCLUSIVE otherwise, or if fewer than 2 predicted transits are covered.
   (QLP fluxes are not corrected for contaminating light, so 'expected depth' uses QLP depths from earlier sectors.)

## TIC 451641911 (tier 1 candidate)
Ephemeris: P = 3.9097264 ± 0.0000120 d, T0 = 2684.75253 ± 0.00261 BTJD, T14 = 1.692 h; expected QLP depth ≈ 700 ppm.
| sector | predicted mid-transit (BTJD) | ±1σ (min) | UTC |
|---|---|---|---|
| S99 | 4049.2470 | 7 | 2026-01-08 17:54 |
| S99 | 4053.1568 | 7 | 2026-01-12 15:44 |
| S99 | 4057.0665 | 7 | 2026-01-16 13:34 |
| S99 | 4060.9762 | 7 | 2026-01-20 11:24 |
| S99 | 4064.8859 | 7 | 2026-01-24 09:14 |
| S99 | 4068.7957 | 7 | 2026-01-28 07:04 |
| S99 | 4072.7054 | 7 | 2026-02-01 04:54 |
| S100 | 4076.6151 | 7 | 2026-02-05 02:44 |
| S100 | 4080.5248 | 7 | 2026-02-09 00:34 |
| S100 | 4084.4346 | 7 | 2026-02-12 22:24 |
| S100 | 4088.3443 | 7 | 2026-02-16 20:14 |
| S100 | 4092.2540 | 7 | 2026-02-20 18:04 |
| S100 | 4096.1637 | 7 | 2026-02-24 15:54 |
| S100 | 4100.0735 | 7 | 2026-02-28 13:44 |

## TIC 71096594 (real periodic signal, likely blend (test checks periodicity only))
Ephemeris: P = 5.6299341 ± 0.0000245 d, T0 = 3084.44120 ± 0.00301 BTJD, T14 = 2.844 h; expected QLP depth ≈ 580 ppm.
| sector | predicted mid-transit (BTJD) | ±1σ (min) | UTC |
|---|---|---|---|
| S99 | 4047.1599 | 7 | 2026-01-06 15:49 |
| S99 | 4052.7899 | 7 | 2026-01-12 06:56 |
| S99 | 4058.4198 | 7 | 2026-01-17 22:03 |
| S99 | 4064.0497 | 8 | 2026-01-23 13:10 |
| S99 | 4069.6797 | 8 | 2026-01-29 04:17 |
| S100 | 4075.3096 | 8 | 2026-02-03 19:24 |
| S100 | 4080.9395 | 8 | 2026-02-09 10:31 |
| S100 | 4086.5695 | 8 | 2026-02-15 01:38 |
| S100 | 4092.1994 | 8 | 2026-02-20 16:45 |
| S100 | 4097.8293 | 8 | 2026-02-26 07:53 |

## TIC 184111668 (tier 2 weak candidate)
Ephemeris: P = 4.8928053 ± 0.0000095 d, T0 = 2680.68445 ± 0.00205 BTJD, T14 = 0.761 h; expected QLP depth ≈ 520 ppm.
| sector | predicted mid-transit (BTJD) | ±1σ (min) | UTC |
|---|---|---|---|
| S103 | 4153.4189 | 5 | 2026-04-22 22:01 |
| S103 | 4158.3117 | 5 | 2026-04-27 19:27 |
| S103 | 4163.2045 | 5 | 2026-05-02 16:53 |
| S103 | 4168.0973 | 5 | 2026-05-07 14:18 |
| S103 | 4172.9901 | 5 | 2026-05-12 11:44 |
| S103 | 4177.8829 | 5 | 2026-05-17 09:10 |

