# HD 241325: giant mass from TESS asteroseismology

**Result.** TESS shows a clear excess of stellar power at 1.5–4.5 µHz in every sector and in every reduction we tried. After calibration with synthetic stars, **ν_max = 3.25 ± 0.6 µHz** (2σ range about 2.1–4.4 µHz). That gives a giant mass of **M1 = 2.5 (+0.6/−0.5) M☉**, or 2.5 (+0.7/−0.6) M☉ with a 15% scaling-relation systematic. The implied dark companion is **M2 = 3.1 (2.7–3.5) M☉**. It is above 2.35 M☉ with 98–99% probability, about 2.1–2.3σ, but **not at 3σ**: the 3σ lower bound is 2.0–2.1 M☉. Δν is not detected.

The data favour an intermediate giant mass (about 2–3 M☉). The FLAME RVS value of 1.5 M☉ (ν_max 2.1) sits about 1.9σ low, and the `nss_masses` value of 3.29 M☉ (ν_max 4.6) about 2.2σ high.

Prepared 5 December 2026. Nothing here has been sent or submitted. Raw downloads (MAST light curves, TESScut cubes) are kept outside Git. The [code](code/) re-creates every number from them.

## 1. Data

TIC 367308226, Tmag 7.65. MAST CAOM cone, radius 0.01°, run 5 December 2026 ([code/01_query_mast.py](code/01_query_mast.py)).

| Sector | Camera-CCD | FFI cadence | Products used | Notes |
| --- | --- | --- | --- | --- |
| 19 | 1-4 | 30 min | QLP SAP; own TESScut | |
| 43, 44 | 4-1, 2-2 | 10 min | QLP SAP; own TESScut | Consecutive (about 50 d) |
| 59 | 1-4 | 200 s | QLP SAP; TESS-SPOC PDCSAP/SAP; own TESScut | |
| 71, 73 | 3-1, 1-3 | 200 s | same | 26-d gap between them (no S72) |
| 86 | 1-4 | 200 s | same | Strong scattered light in orbit 1 |
| "1751" | 4-2 | 200 s | TESS-SPOC lc only | BTJD 4055.8–4063.0, about 6 d usable. **Excluded** |

- **No 2-min data.** The cone holds only QLP, TESS-SPOC, TICA (calibrated FFIs) and TEQUILA HLSPs. There are no TESS-Gaia, GSFC-ELEANOR-LITE, TGLC, CDIPS or PATHOS light curves. The TEQUILA product covers S19 only and was not used. The 7 other QLP light curves in the cone belong to the neighbour TIC 367308263.
- **QLP `KSPSAP_FLUX`/`DET_FLUX` were not used.** They are spline-detrended, and their 1-day-binned rms is 10–50 ppm against about 1000 ppm in SAP. The spline removes exactly the 2–6 d signal we are looking for.
- **TESScut now works.** The `/sectors` REST path still returns HTTP 404, but `astroquery.mast.Tesscut` and the `astrocut` endpoint return cubes for all 8 sectors ([code/02_tesscut.py](code/02_tesscut.py)). Our own photometry uses an 11–12 px aperture, a median background from faint outer-ring pixels, and a linear decorrelation against background and centroid only ([code/lcio.py](code/lcio.py)).
- **Processing for all sets.** Quality flag = 0, 1-h bins, 5σ clipping against a 0.5-d running median, and removal of a **linear trend per TESS orbit**. The linear trend suppresses variations longer than about 13 d (≲ 1 µHz) and leaves 2–6 d periods intact. We did no smoothing.

**Contamination** ([code/contamination.py](code/contamination.py), [results/gaia_dr4_cone2arcmin.csv](results/gaia_dr4_cone2arcmin.csv), Gaia DR4 TAP cone of 2′):
- 138 neighbours within 2′. Their summed RP flux is 3.7% of the target's. Inside a 3×3 px box (Gaussian PSF, FWHM 35″) they contribute **0.56%**.
- Brightest neighbour: G = 14.07 at 36″, with an RP flux ratio of 0.54%.
- SPOC `CROWDSAP` = 0.990–0.993.
- A neighbour would need about 20% variability on 2–5 d time scales, in every sector, to make the observed 1–2 ppt signal. The signal is identical in QLP, SPOC and our own photometry, which use different apertures. It belongs to HD 241325.

## 2. Light curves

![light curves](fig_lightcurves.png)

- **Signal.** Every sector shows quasi-periodic variations with 3–5 d time scales and 1–2 ppt amplitude, with no strict period. The light curves change shape from sector to sector. This is the pattern expected for stochastic oscillations plus granulation in a luminous red giant.
- **Agreement between pipelines.** The three reductions agree closely except where scattered light dominates: S73 orbit 1 and S86 orbit 1, where our own photometry deviates.
- **No other features.** No eclipses, transits or flares.

## 3. Power spectra and envelope fits

Power density is a Lomb–Scargle periodogram calibrated with Parseval, single-sided, in ppm²/µHz ([code/psd.py](code/psd.py)).

**Fitting method** ([code/fit.py](code/fit.py), [code/03_analysis.py](code/03_analysis.py)):
- All sectors are fitted jointly with a shared model and a χ²₂ likelihood, at the natural resolution of each sector (about 0.43 µHz), over 0.7–135 µHz.
- Model components: white noise; one or two Harvey profiles (exponent 4); an optional Gaussian envelope (H, ν_max, σ). The prior on σ is 0.4–2.5 times the Mosser et al. (2012) envelope width.
- Posteriors come from emcee (32 walkers × 3000 steps).

![power spectrum](fig_psd.png)

**Uncalibrated fits** ([results/results_fit.json](results/results_fit.json)):

| Light curves | 2 Harvey + Gaussian ν_max (µHz, 16/50/84%) | 1 Harvey + Gaussian ν_max | ΔlnL for adding the envelope (2H / 1H) |
| --- | --- | --- | --- |
| QLP SAP, 7 sectors | 2.36 / 2.70 / 3.72 | 2.43 / 2.60 / 2.76 | 5.6 / 21.6 |
| SPOC PDCSAP, 4 sectors | 2.85 / 3.05 / 3.23 | 3.37 / 3.52 / 3.67 | 60.9 / 13.0 |
| Own TESScut, 7 sectors | bimodal, 2.1–8.5 | 2.24 / 2.37 / 2.52 | 1.4 / 22.6 |

- **The power excess is unambiguous.** Its exact shape is degenerate. At ν_max ≈ 3 µHz the granulation knee (b2 ≈ 0.95 ν_max) and the mode envelope lie on top of each other. The resolution of about 0.43 µHz covers the envelope (FWHM about 2 µHz) with only about 5 independent bins per sector. Per-sector fits scatter between 1.4 and 3.4 µHz.
- **Each pipeline has a weak side.** Our own photometry has extra scattered-light power near 1.6 µHz. PDCSAP suppresses some power below about 2 µHz.
- **Peak of the averaged ν·P spectrum:** 3.0 µHz in both QLP and PDCSAP.
- **Granulation-only alternative.** A pure-granulation model with Harvey frequencies tied to ν_max (Kallinger et al. 2014) gives ν_max ≈ 4–6 µHz. It is disfavoured by ΔBIC = 30–100 against the free models in every pipeline.

These raw estimators are biased by the per-orbit detrending, the gaps, the coarse resolution and the overlap of granulation with the envelope. So we calibrate them.

## 4. Injection-recovery and calibration

### 4a. Synthetic stars on the real sampling

Setup ([code/simstar.py](code/simstar.py), [code/04_simulate.py](code/04_simulate.py), [results/sims.json](results/sims.json)):
- **Grid and sampling.** We synthesised 360 stars with true ν_max on a grid of 1.6–6.0 µHz, using the real QLP 1-h time stamps and gaps of all 7 sectors.
- **Signal model.**
  - Granulation: two Harvey components at b1 = 0.317 ν_max^0.97 and b2 = 0.948 ν_max^0.99.
  - Modes: l = 0, 1, 2 with visibilities 1 / 1.5 / 0.6, Δν = 0.263 ν_max^0.772, linewidth 0.05 µHz.
  - The modes are stochastic, synthesised in the frequency domain, so the variance from sector to sector is realistic.
  - Height-to-background ratio: log-uniform from 1 to 8.
  - Total 1–8 µHz power: scaled to the observed value (7.7 × 10⁵ ppm²). This gives A_max of about 180–220 ppm.
- **Noise.**
  - White noise matched to the data (185 ppm per hour).
  - Real systematics, taken as (own TESScut − QLP SAP)/√2, with the sectors shuffled and random signs.
  - 45 more stars with white noise only.
- **Analysis.** Each synthetic star goes through the same detrending and the same three estimators: the 1-Harvey + Gaussian fit, the 2-Harvey + Gaussian fit, and the peak of the smoothed ν·P spectrum.

![calibration](fig_numax_calibration.png)

**Findings** ([results/numax_posterior.json](results/numax_posterior.json)):

| True ν_max (µHz) | 1H+G recovered (median, 16–84%) | ν·P peak | 2H+G |
| --- | --- | --- | --- |
| 2.2 | 1.90 (1.60–2.15) | 2.11 (1.96–2.21) | 1.88 (1.57–2.21) |
| 2.8 | 2.34 (1.79–2.67) | 3.35 (2.12–3.78) | 3.43 (2.51–4.49) |
| 3.4 | 2.59 (2.18–3.70) | 4.03 (3.00–4.21) | 2.91 (2.43–4.11) |
| 4.6 | 3.26 (1.40–4.51) | 4.33 (4.05–4.49) | 4.30 (3.81–4.69) |
| **HD 241325 (observed)** | **2.50** | **3.04** | **2.61** |

- **The method distinguishes 2.1 µHz from 4.6 µHz.** A star at ν_max ≈ 2.2 gives estimators of about 1.9–2.1, well below what we observe. A star at 4.6 gives a ν·P peak of about 4.3 and a 2H+G value of about 4.3, well above.
- **Bias.** The fitted envelope ν_max is biased low by 10–25%, because the per-orbit detrending plus granulation pull the hump down. This is why the raw QLP fit (2.6–2.7) sits below the calibrated value.

**ABC calibration** ([code/08_abc.py](code/08_abc.py), [results/abc.json](results/abc.json)). This is rejection sampling: we keep the simulated stars whose estimators lie closest to HD 241325's.

| Estimators used | Accepted | Mean ± sd of true ν_max | Fraction below 2.26 µHz |
| --- | --- | --- | --- |
| 1H+G, ν·P | 43 / 360 | 3.30 ± 0.50 | 0 |
| 1H+G, ν·P, 2H+G | 27 / 180 | 3.24 ± 0.61 | 0.07 |
| 1H+G alone | 54 / 360 | 3.16 ± 0.47 | 0.04 |
| 2H+G alone | 27 / 180 | 3.25 ± 0.70 | 0.15 |

**Adopted: ν_max = 3.25 ± 0.6 µHz (Gaussian).** This is the three-estimator ABC result, and it is the most conservative of the combined rows. A kernel-likelihood version ([code/07_calibrate.py](code/07_calibrate.py)) gives a median of 3.6 (16–84%: 2.8–3.9). With only 30 realisations per grid point it is noisy, so we did not adopt it.

### 4b. Injection into the real light curves

We added stochastic modes with the expected amplitude to the real QLP light curves, 15 realisations each. The amplitude follows A_max,TESS = 0.85 × 2.5 ppm × L^0.84/M^1.32 (Huber et al. 2011), with L = 900 L☉.

| Injected | A_max (ppm) | 1H+G | 2H+G | ν·P peak |
| --- | --- | --- | --- | --- |
| none (observed) | – | 2.50 | 2.61 | 3.04 |
| ν_max 2.1 (M 1.5) | 372 | 2.29 (2.11–2.45) | 2.38 (2.12–2.50) | 2.72 (2.55–2.94) |
| ν_max 3.0 (M 2.1) | 239 | 2.72 (2.56–2.88) | 2.76 (2.69–2.81) | 2.86 (2.76–3.06) |
| ν_max 4.6 (M 3.3) | 131 | 2.84 (2.77–3.69) | 2.90 (2.78–2.98) | 3.56 (3.20–4.03) |

- **What this test shows.** Expected-amplitude modes at 2.1 µHz visibly drag every estimator down, so oscillations of that size at that frequency would be seen. Weak modes at 4.6 µHz, on top of the star's own hump, mainly move the ν·P peak.
- **What it cannot show.** The real star's signal is always present, so this test can only show sensitivity. It cannot replace the forward model in 4a.

## 5. Large separation Δν

We computed the autocorrelation of the sector-averaged, envelope-flattened spectrum over 1.7–4.8 µHz, for QLP, PDCSAP, our own photometry and the joined S43+44 light curve (50 d, resolution 0.23 µHz) ([code/05_deltanu.py](code/05_deltanu.py), [results/deltanu.json](results/deltanu.json)).

![dnu](fig_deltanu_acf.png)

- **Observed peaks.** The highest ACF peaks in 0.4–1.0 µHz are at 1.0 (QLP), 0.60 (PDCSAP) and 0.55 µHz (own photometry). None is significant: 21% of null simulations without a comb give a higher peak.
- **Sensitivity test.** In simulations with a true comb at Δν = 0.58 µHz, the method recovers it within 0.05 µHz only 9% of the time.
- **Conclusion.** Δν is not measurable with these data, so we give no Δν-based mass. The 0.55–0.60 µHz peaks would match ν_max ≈ 2.7–3.0, but they carry no weight.

## 6. Mass of the giant

The scaling relations use ν_max,☉ = 3090 µHz and T_eff,☉ = 5772 K. M = (ν_max/ν_max,☉)(L/L☉)(T_eff/T_eff,☉)^−3.5. This is identical to M = ν_max R² T_eff^0.5 with R taken from L and T_eff.

Inputs, drawn as a 400,000-sample Monte Carlo ([code/06_mass.py](code/06_mass.py), [results/mass.json](results/mass.json)):
- **ν_max:** 3.25 ± 0.6 µHz.
- **T_eff:** 4330 ± 100 K. This spans GSP-Spec 4258 K and GSP-Phot 4397 K.
- **L:** 870 L☉ × (T_eff/4300)^3.0, with σ_ln = 0.10. The SED fit makes L rise with T_eff (764/792/848 L☉ at 4250/4300/4400 K), and the BC route gives 930–990 L☉. The correlation largely cancels the T_eff^−3.5 dependence.
- **Derived radius:** R = 53 ± 3 R☉.

| | 16% | 50% | 84% | 2.3% | 0.135% |
| --- | --- | --- | --- | --- | --- |
| M1, statistical | 2.03 | **2.55** | 3.10 | 1.55 | 1.10 |
| M1, with 15% scaling systematic | 1.94 | **2.53** | 3.26 | 1.43 | 1.00 |

- **P(M1 > 1.7) = 0.95** (0.93 with the systematic).
- **Threshold.** M1 = 1.7 corresponds to ν_max ≈ 2.15 µHz at these L and T_eff.
- **Scaling-relation systematics.** The ν_max relation is poorly tested at log g ≈ 1.4 and L ≈ 900 L☉. Kepler studies of luminous giants suggest 10–20% systematics, which the second row covers.
- **Two other sources of error:**
  - the T_eff scale (a 140 K shift moves M by only about 2% here, because of the L–T_eff correlation);
  - the luminosity, where the SED and BC routes differ by about 15%.

## 7. Implied companion mass

We solve M2³/(M1 + M2)² = fMa, with fMa = 0.935 M☉ drawn lognormal with σ = 0.061. That reproduces 0.880–0.995 at 16–84% and 0.778 at the 0.135% point. As a check, M1 = 1.5 gives M2 = 2.44 M☉ and M1 = 3.29 gives 3.51 M☉, matching the [evidence table](../evidence.md#4-mass-of-a-dark-companion).

| | 16% | 50% | 84% | 2σ low (2.3%) | **3σ low (0.135%)** | P(M2 > 2.35) |
| --- | --- | --- | --- | --- | --- | --- |
| M2, statistical | 2.78 | **3.10** | 3.43 | 2.45 | **2.11** | 0.990 |
| M2, with 15% scaling systematic | 2.72 | **3.09** | 3.51 | 2.37 | **2.03** | 0.980 |

**Plainly: the companion is above 2.35 M☉ at about 2.1–2.3σ (98–99%), not at 3σ.** The 3σ lower bound of 2.0–2.1 M☉ does not exclude a massive neutron star.

If the giant were known to be at least 1.7 M☉, the 3σ bound would rise to 2.33 M☉ (M1 fixed at 1.7). The seismic mass is not yet precise enough to give that.

## 8. Ellipsoidal and other variability

- **Ellipsoidal variation** (P/2 = 471 d, expected 0.3–1.1 mmag): **not measurable.** Each sector covers 27 d, about 6% of a cycle. The per-orbit detrending, and the sector-to-sector changes in camera, aperture and scattered light, remove any signal on that time scale. The Gaia epoch-photometry limit (0.84 ± 1.11 mmag) remains the only constraint.
- **Coherent high-frequency signals** ([code/09_highfreq.py](code/09_highfreq.py), [results/highfreq.json](results/highfreq.json)): none at 50–2400 µHz (200-s SPOC) or 50–800 µHz (10-min QLP, S43/44). The largest local S/N is 3.3–4.7, at different frequencies in each sector. The amplitude limit is about 20–30 ppm per sector. The red-giant power excess at 1.5–4.5 µHz and its granulation tail are the only variability.
  - This limit is relevant to a hidden A-star pair. δ Scuti pulsation of a few mmag, diluted by β ≈ 0.04, would be at about this level. So it is only a weak constraint.

## 9. Caveats and next steps

- **The calibration depends on the synthetic-star model:**
  - the Kallinger granulation timescales, which are extrapolated below ν_max ≈ 5 µHz;
  - the 1–8 range of height-to-background ratio;
  - the mode linewidth;
  - the systematics template.
  
  A different granulation-to-envelope relation could move ν_max by a few tenths of a µHz. With 30 realisations per grid point, the ABC percentiles carry about ±0.15–0.2 µHz of Monte Carlo noise.
- **Next steps:**
  - More sectors, in particular any contiguous pair, would sharpen the envelope and might make Δν reachable. More synthetic stars would tighten the calibration.
  - An independent mass from high-resolution spectroscopy (¹²C/¹³C, [C/N], log g) remains the best cross-check.

## Reproduce

Raw data go in a scratch directory, never Git. Run Python with `-I`.

```
python -I code/01_query_mast.py DATA --download
python -I code/02_tesscut.py DATA/cut
# Gaia DR4 2' cone -> DATA/gaia/cone2arcmin.csv (CSV from https://gea.esac.esa.int/tap-server/tap/sync):
#   SELECT source_id, ra, dec, phot_g_mean_mag, phot_rp_mean_mag, phot_bp_mean_mag,
#     DISTANCE(POINT(ra,dec), POINT(77.9225486,31.6452033))*3600 AS sep FROM gaiadr4.gaia_source
#   WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE(77.9225486,31.6452033,0.0334)) ORDER BY phot_g_mean_mag
python -I code/contamination.py DATA/gaia/cone2arcmin.csv
python -I code/03_analysis.py DATA OUT        # fits, fig_lightcurves.png, fig_psd.png
python -I code/04_simulate.py DATA OUT 30     # synthetic stars + injections (about 70 min on 4 cores)
python -I code/07_calibrate.py OUT            # calibration figure
python -I code/08_abc.py OUT                  # adopted ν_max
python -I code/05_deltanu.py DATA OUT 100
python -I code/09_highfreq.py DATA OUT
python -I code/06_mass.py OUT/numax_adopted.json OUT   # {"numax": [2.65, 3.25, 3.85]}
```
