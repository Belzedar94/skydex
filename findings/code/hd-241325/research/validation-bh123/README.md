# Validation: the HD 241325 code recovers Gaia BH1, BH2 and BH3

Date: 9 December 2026, run 18:22–18:53 UTC.

**Result: all three known black holes PASS the criteria fixed before the data arrived.** The code is the same code that refitted HD 241325 (Gaia DR4 180549365585406848), not modified. It was given only Gaia DR4 epoch astrometry, with no orbit or RVs as input to the search. From that it found each true period. Its companion masses agree with the published masses within 0.8σ.

The epoch-RV part of the code is weaker. For BH1 it fails, because the code does not drop epochs that Gaia flags as invalid. That part is not one of the pass criteria. See [Limitations](#limitations).

## What was run

The code under test was not modified:

| File | Last commit | SHA-256 |
| --- | --- | --- |
| `../rebuild/code/eafit.py` | `1e33e9252bef92298706ff1e854d93ef8f5bbf55` | `ea9e0d36c137dd906bdcc58d699021ec28a2170042a4c7193b4ac031dacae908` |
| `../hd241325/reproduce.py` | `cc6839277a00913430577606327bb29f7b549b2e` | `a61dac8bbc29622e8fc345fd816a59a04f0937b4909021e226a78945e536c183` |

The wrapper [code/run_bh123.py](code/run_bh123.py) was committed in `0902b95` and run unchanged. It imports both files by path. For each star it does three things:

1. **Blind search.** It runs the rebuild's own sequence: `eafit.read_rows`, then `transits`, then the blind period search `fit_source`, then `bootstrap` with 200 resamples. These are the same steps as `run_one.py`.
2. **`reproduce.main()` as is**, with `--no-sed --no-figures`. This gives three results:
   - masses from Gaia's catalogue orbit;
   - the free epoch-RV fit;
   - the astrometric refit started from Gaia's elements, including the test of Gaia's orbit with ω and ω+180°.
3. **Mass of a dark companion from our blind fit.**
   - It solves M2³/(M1+M2)² = fMa with `reproduce.solve_m2`.
   - fMa = (a0/ϖcorr)³/P², where ϖcorr is the fitted parallax minus `tentative_parallax_bias`.
   - The Monte Carlo draws P, a0 and ϖ from the bootstrap covariance, adds 7 µas to the parallax error, and draws M1 from the published value and error.
   - It also computes an "RV + i" mass, from K1 in `reproduce`'s free RV fit and our inclination.

To run `main()` on another star, the wrapper changes five settings at module level. None changes the algorithm. They are listed in `results.json` → `code.adaptations`:

1. `SID`.
2. `M1_NAMED`.
3. `DAY_J2017p5_FROM_2010`, set to 2739.375.
4. The `nss_two_body_orbit` query, pointed at `bh_two_body_orbit`. `main()` asserts exactly one orbit row, which must have a K1. BH2 has two rows, and BH1's only row is astrometry-only.
5. The neighbour-cone coordinates.

### Commands

```bash
SP=/path/to/scratch
RTYPES="EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PHOTOMETRY" \
  docs/projects/searches/gaia-dr4-dormant-v1/sprint/validation-bh123/code/fetch.sh $SP/bh123-raw
python -I docs/projects/searches/gaia-dr4-dormant-v1/sprint/validation-bh123/code/run_bh123.py \
  --raw $SP/bh123-raw --work $SP/bh123-work                      # 31 min on the cloud box
python -I docs/projects/searches/gaia-dr4-dormant-v1/sprint/validation-bh123/code/diagnostics.py \
  --raw $SP/bh123-raw --hd241325-rv $SP/hd241325/cache/EPOCH_PARAMETERS_RVS_SINGLE_180549365585406848.zip
```

### Data

The data are Gaia DR4 epoch products. They came from `POST https://gea.esac.esa.int/data-server/data`, with `RELEASE=Gaia DR4`, `DATAMODEL_GAIA`, `FORMAT=csv`, `USE_ZIP_ALWAYS=true` and `VALID_DATA=false`. They were downloaded at 18:19–18:22 UTC and are kept outside Git, in `$SP/bh123-raw/`.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| EPOCH_ASTROMETRY_4373465352415301632.zip (BH1) | 47804 | `57305f32c0d2bf3e5cb62526864097b115233f3cad5384d7a20e4b4bbc213eea` |
| EPOCH_ASTROMETRY_5870569352746779008.zip (BH2) | 118185 | `d51c70012d40f6795b2f75a9ebc12c8e7d311c3257b036079e8bc2c8382c75ac` |
| EPOCH_ASTROMETRY_4318465066420528000.zip (BH3) | 57726 | `bf1939580aa55c1c1de57e2ed8d2a32def82f94a331252b758e5ea2c28025e6f` |
| EPOCH_PARAMETERS_RVS_SINGLE_4373465352415301632.zip | 4330 | `a9af68711e2791a1fe84d7716076ace35bfbd9364c7fe8973c7510c847ed028f` |
| EPOCH_PARAMETERS_RVS_SINGLE_5870569352746779008.zip | 3321 | `ecf1187ffc60bef51cd496da1bceb759ce904f22a1e01bdba466bef94e6e0dae` |
| EPOCH_PARAMETERS_RVS_SINGLE_4318465066420528000.zip | 2697 | `7558a46893d9d3fd2ff3ed1ef3cfdc6f8bba8a5477d420dec95b9224c8016912` |
| EPOCH_PHOTOMETRY_4373465352415301632.zip | 7021 | `a4da56fd00ae8c4885c89092cddf25fe56b28a049db89107352ed62eb24c4191` |
| EPOCH_PHOTOMETRY_5870569352746779008.zip | 14003 | `eed9015a35a10ea380b7b9445f99e711cd64cc2200f056b8f2cdb70c83e21e02` |
| EPOCH_PHOTOMETRY_4318465066420528000.zip | 7324 | `640dae0366a8205b16c3e0381d9acb65036f7bb931451c4d25f463010804758e` |

Each zip holds one CSV, and every row in it has the requested `source_id`.

Two things happened during the download:

- **Rejected replies.** Before the good downloads, the server sent 20 HTTP-200 replies, each exactly 1,567,333 bytes, that were not valid zips. The loop's zip test rejected them and they were not kept.
- **Earlier BH1 and BH3 files.** The CSVs inside today's BH1 and BH3 epoch-astrometry zips are byte-identical to the 4 December rebuild downloads.

The 503 outage earlier on 9 December is in [fetch-log-2026-12-09.txt](fetch-log-2026-12-09.txt).

## Pass criteria (fixed before any data; committed in `9bd296b` at 09:18 UTC)

An object PASSES if all three conditions hold:

1. The blind-search best period is within 3σ of the published period.
2. The astrometric dark-companion M2, using the published M1, is within 3σ of the published M2.
3. The 3σ lower bound on M2 (0.135th percentile) is above 5 M☉.

The uncertainty in each σ comparison is the two errors added in quadrature. Our errors are bootstrap standard deviations among resamples within 5% of the best period. For M2, our error is half the 16–84% range.

## Results

For each quantity, the first figure is our blind fit. The bracket gives its agreement in σ with the published value, then with Gaia DR4 (`bh_two_body_orbit`).

| | **Gaia BH1** 4373465352415301632 | **Gaia BH2** 5870569352746779008 | **Gaia BH3** 4318465066420528000 |
| --- | --- | --- | --- |
| Published (paper) | El-Badry+2023a, MNRAS 518, 1057, Table 1 | El-Badry+2023b, MNRAS 521, 4323, Table 2 | Gaia Collab., Panuzzo+2024, A&A 686, L2, Table 2 |
| **P (d)**, ours | **185.29 ± 0.26** | **1277.69 ± 0.74** | **4201 ± 98** |
| published / Gaia DR4 | 185.59 ± 0.05 / 185.42 | 1276.7 ± 0.6 / 1276.85 | 4253 ± 99 / 4400 ± 29 |
| σ (pub / DR4) | −1.2 / −0.5 | +1.0 / +1.1 | −0.4 / −1.9 |
| e | 0.518 ± 0.081 (+0.8 / +1.1) | 0.5181 ± 0.0021 (+0.2 / +0.3) | 0.7290 ± 0.0049 (0.0 / −2.0) |
| a0 (mas) | 2.73 ± 0.19 (+0.3 / +0.4) | 3.681 ± 0.007 (**−2.4** / −0.3) | 27.20 ± 0.49 (−0.3 / −1.8) |
| i (°) | 128.9 ± 4.3 (+0.5 / +1.0) | 34.53 ± 0.24 (−0.8 / −0.3) | 110.53 ± 0.10 (−0.4 / +1.5) |
| ϖ corrected (mas) | 2.101 ± 0.022 (+0.4 / −0.5) | 0.845 ± 0.010 (−0.7 / −0.3) | 1.709 ± 0.014 (+0.7 / −0.3) |
| K1 (km/s), reproduce's free RV fit | 50.8 ± 41.1, unusable (see limitations) | 25.36 ± 1.66 (+0.1 / +0.1) | 57.6 ± 1.4 (no published K1 / +1.2) |
| fMa (M☉) | 8.55 [6.89, 10.45] | 6.77 [6.54, 7.01] | 30.52 [29.69, 31.37] |
| M1 used (published) | 0.93 ± 0.05 | 1.07 ± 0.19 | 0.76 ± 0.05 |
| **M2 (M☉), ours** | **10.18 [8.48, 12.12]** | **8.57 [8.20, 8.93]** | **31.99 [31.15, 32.85]** |
| published M2 | 9.62 ± 0.18 | 8.94 ± 0.34 | 32.70 ± 0.82 |
| Gaia DR4 m2 | 8.69 [8.49, 8.89] | 8.89 [8.74, 9.05] | 31.11 [30.50, 31.73] |
| σ (pub / DR4) | **+0.3** / +0.8 | **−0.7** / −0.8 | **−0.6** / +0.8 |
| M2 3σ lower bound | **5.73** | **7.44** | **29.58** |
| M2 from RV + i | 5.7 (meaningless) | 8.76 [7.36, 10.35] | 32.0 [25.4, 39.6] |
| ΔBIC, orbit vs single star | 327 | 1141 | 607 |
| χ²/dof, astrometry (fitted jitter; formal errors only) | 1.22; 3.17 (dof 52; jitter 0.055 mas) | 1.11; 1.59 (dof 132; 0.018 mas) | 1.21; 3.07 (dof 51; 0.032 mas) |
| χ²/dof, free RV fit | 19.0 (31 epochs, 7 flagged invalid) | 1.35 (22) | 1.27 (17) |
| Bootstrap: P within 5% | 100% | 100% | 78.5% (P 16–84%: 4077–4394 d) |
| Transits used / rows (dropped) | 64 / 67 (3) | 144 / 151 (7) | 63 / 77 (14) |
| CCD obs. used / total (dropped) | 566 / 670 (104) | 1272 / 1510 (238) | 558 / 770 (212) |
| ω flip versus RVs | not testable (invalid RVs) | astrometric ω = 310.8° needs **ω + 180°** = 130.8° to match the RVs, and Gaia gives 130.5° | ω + 0 (78.2° against Gaia 78.1°) |
| **Verdict** | **PASS** | **PASS** | **PASS** |

Notes:

- **BH1.** The astrometry alone gives a0 with a ±0.19 mas bootstrap error. That makes M2 uncertain by about ±1.8 M☉, and the 3σ lower bound of 5.7 M☉ only just clears 5. Our value, 10.2 M☉, falls between DR4's 8.69 and the published 9.62.
  - The refit started from Gaia's orbit lands on the same solution.
  - With Gaia's DR4 orbit held fixed on our transits, −2 ln L is worse by only 10.4 than our best fit, with ω as published.
- **BH2.** a0 sits 2.4σ below El-Badry's value but only 0.3σ from Gaia DR4's. That points to a difference between DR3 and DR4 astrometry, not to a fault in the code.
- **BH3 is the stress test,** because P is 2.3 times the 1861-day transit baseline.
  - The blind search's coarse grid peaks at 2939 d. Refinement then moves the solution to 4201 ± 98 d, which agrees with the 2024 paper (4253 ± 99) to 0.4σ.
  - It lies 1.9σ below DR4's 4400 ± 29. The full bootstrap range runs from 4077 to 4394 d.
  - 21.5% of the resamples land outside ±5% of the best period, so the period is less firm than for BH1 or BH2.
  - M2 still agrees with the published value to 0.6σ, because P and a0 move together.
- **Masses from Gaia's catalogue orbit,** computed by `reproduce.main()` with the published M1:
  - BH1: 9.27, with a 3σ lower bound of 8.49.
  - BH2: 8.50 (7.38).
  - BH3: 31.98 (29.09).

  The mass-inversion code therefore reproduces Gaia's own m2 to within 3–7%. The differences come from the M1 used and from our correction for the parallax bias.

## How the stale 2738.5 d in reproduce.py affects this

In this run the wrapper set the offset to the correct 2739.375 d. [code/diagnostics.py](code/diagnostics.py) evaluated Gaia's catalogue orbit at the RV epochs with both values ([diagnostics.json](diagnostics.json)):

- **RV residuals.** The offset changes the RV rms by at most 0.4 km/s (BH1: 15.64 vs 16.08 km/s on valid epochs) and by 0.01 km/s for BH2 and BH3.
- **K1 with Gaia's orbit shape fixed.** K1 changes by 3.4 km/s for BH1 (65.8 vs 69.2 ± 11), and by 0.04 and 0.02 km/s for BH2 and BH3.
- **What it does not touch.** The astrometric fits, fMa and M2 are unaffected. eafit already uses 2739.375 d, and Gaia's `t_periastron` enters `refine` directly in eafit's own time frame.

**The 2738.5 value does not change any verdict or any mass here.**

## Limitations

- **reproduce.py does not filter `rv_validity_flag`.** With `VALID_DATA=false`, the data server also returns epochs that Gaia flagged as invalid, and `reproduce.py` uses every row. BH1 (G = 13.8) has 7 invalid epochs out of 31, one of them at −176 km/s. With them in, the free 6-parameter RV fit goes wrong: K1 = 51 ± 41 km/s, χ²/dof = 19, leave-one-out K1 from 38 to 1427, and the solver evaluates e > 1, hence the `sqrt` warnings. The "RV + i" mass for BH1 is therefore meaningless.
  - **Valid epochs only (diagnostic).** On the 24 valid epochs with Gaia's shape fixed, K1 = 65.8 ± 11.0 km/s, against 66.7 published.
  - **HD 241325 is unaffected.** All 20 of its RV epochs are valid (checked on its 5 December cache).
  - **This is a real gap in the code.** It should be fixed in `reproduce.py`, not in this wrapper.
- **The free RV fit is unstable when the RVs are sparse.** BH2's leave-one-out K1 runs from 14 to 174 km/s, although the full-data K1 is 25.4 ± 1.7. The free 6-parameter fit can drift in P when an epoch is removed. Fitting K1 with the astrometric shape fixed is the robust number: 24.7 ± 0.8 km/s for BH2 and 56.6 ± 0.5 km/s for BH3.
- **The fit is astrometry-only.** Our M2 errors are larger than the published ones, which combine astrometry and RVs, and much larger for BH1. The pass test checks agreement, not precision.
- **Data handling.**
  - Each transit is averaged; CCDs are not fitted individually.
  - The fitted jitter makes χ²/dof come out near 1 by construction. The formal-error χ²/dof (1.6–3.2) is reported alongside for honesty.
  - There is no colour-term (6-parameter) model.
- **BH3's period is constrained mainly through the eccentric periastron passage inside the baseline.** About a fifth of the bootstrap resamples drift beyond ±5%.
- **These three are bright, high-significance systems.** Passing here shows that the pipeline recovers large astrometric orbits. It says nothing directly about systems with smaller a0/σ, such as HD 241325, where a0/σ ≈ 104 against 115 (BH1, Gaia), 510 (BH2) and 177 (BH3).

## Files

- [results.json](results.json): all numbers, including code hashes, raw-file hashes, criteria, comparisons, bootstrap, RV fits and the `reproduce.main()` outputs.
- [diagnostics.json](diagnostics.json): RV validity and the effect of the 2738.5 offset (added after the run; not part of the criteria).
- `BH{1,2,3}-epoch-astrometry.csv`: per-transit time, scan angle, parallax factor, observed abscissa, errors, 5-parameter model, orbit model, residual and phase.
- `BH{1,2,3}-epoch-rv.csv`: epoch RVs with three models: reproduce's free fit, Gaia `bh_two_body_orbit`, and our astrometric shape with the RV-chosen ω.
- `BH{1,2,3}-model-curves.csv`: smooth RV curves and the sky-plane photocentre orbit (Δα*, Δδ) for plotting.
- [code/](code/): `run_bh123.py` (the wrapper), `diagnostics.py` and `fetch.sh`.
- Kept outside Git, in the scratchpad: the raw zips (`bh123-raw/`), the per-object `key-numbers.json`, the periodograms and the bootstrap samples (`bh123-work/`).
