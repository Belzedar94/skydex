# HD 241325: Gaia XP blue-excess test

**Result: not decisive.** Gaia's XP spectrum rules out the hottest hidden pairs, but it cannot rule out the F-type pairs that the TESS giant mass favours. It also shows a **marginal blue excess that is not robust**: about 13% extra light at 400–450 nm compared with matched control giants. That is roughly the size an F0–A7 pair would produce, but ordinary giant-to-giant differences (CN/CH band strength, abundances, extinction law) can produce it too. Do not read it as evidence for a companion. The test also used **Gaia DR3 XP spectra, not DR4**, because the Gaia data server returned HTTP 503 for every request on 9 December 2026 (details below).

| Inner pair (equal masses) | Pair Teff | Predicted pair share of G flux, β_G | XP verdict |
| --- | --- | --- | --- |
| M1 = 1.5 (FLAME RVS): 2 × 1.31 M☉ (F5) | 6340 K | 0.010 | **Allowed.** The target's fitted β is above the prediction |
| M1 = 2.05 (FLAME XP): 2 × 1.50 M☉ (F2) | 6640 K | 0.017 | **Allowed** |
| M1 = 2.5 (TESS ν_max): 2 × 1.55 M☉ (F0) | 6820 K | 0.020 | **Allowed.** It matches the marginal excess |
| 2 × 1.7 M☉ | 7360 K | 0.029 | **Allowed** (empirical p 0.25–0.64) |
| 2 × 1.8 M☉ | 7700 K | 0.036 | **Allowed** or weakly disfavoured: p 0.03–0.36 depending on configuration and control set (≤ 1.9σ robust) |
| M1 = 3.29 (`nss_masses`): 2 × 1.87 M☉ (A5) | 7940 K | 0.042 | **Disfavoured, not excluded.** Robust z 1.2–3.3 (about 2–2.5σ typical); 0–3 of 55 injected controls fall as low as the target |
| 2 × ≥ 2.0 M☉ (≥ A2, ≥ 8400 K), including M1 = 4.5: 2 × 2.18 M☉ | ≥ 8370 K | ≥ 0.052 | **Excluded.** Robust z 3.1–14; no injected control (out of 55) falls as low as the target. This branch was already disfavoured by the astrometric light budget |

**What XP adds.** It confirms the earlier conclusion that only the UV or a blue high-resolution spectrum can test the F-star branch. That branch now holds the most probable giant mass, the TESS value of 2.5 M☉. Spending is the same as before: no money, no API calls, no mail.

![XP test](fig-xp-test.png)

*Left: Gaia DR3 XP spectrum of HD 241325 divided by its best single-giant model, after removing the mean residual of the control giants (blue). The grey bands show 55 control K giants treated the same way, each against the other 54. Dashed lines show the extra light each scenario's pair would add, after the giant's flux scale is refitted. Right: the pair's fitted share of the Gaia G flux (β̂) when a pair of that scenario's temperature is fitted freely. Grey: controls as observed. Colours: the same controls with that pair injected at its predicted strength. Blue diamond: HD 241325. Configuration A (XP 340–1000 nm, GSP-Spec Teff prior).*

## 1. Data

**Gaia DR4 XP was not available.** We sent POST requests to `https://gea.esac.esa.int/data-server/data` with `RELEASE=Gaia DR4`, `DATA_STRUCTURE=DATAMODEL_GAIA`, `FORMAT=csv` and `RETRIEVAL_TYPE=MEAN_SPECTRUM_XP`, and planned an `EPOCH_SPECTRUM_XP` request afterwards. Every attempt from 06:01 to 06:36 UTC on 9 December 2026 returned HTTP 503 "Service Unavailable", including a retry loop every 30 s. So did a DR3 `XP_SAMPLED` request and a request for a product that worked on 5 December (`EPOCH_PHOTOMETRY`). The Gaia TAP stayed up. TAP holds DR4 XP metadata (`gaiadr4.xp_summary`) but not the spectra. The AIP mirror was down for maintenance. **No epoch XP spectra were examined.**

**Fallback: Gaia DR3 `xp_sampled_mean_spectrum`.** We used ESA's externally calibrated sampled spectrum, 336–1020 nm in 2 nm steps, from VizieR `I/355/xpsample` (CfA mirror). The source_id is the same in DR3 and DR4 for the target and every control.
- The DR3 mean spectrum combines about 34 months of data, so a hidden pair would appear in it exactly as in DR4.
- The DR4 summary for the target is clean: 36 BP and 37 RP transits, with no contaminated, blended or deblended transits (`gaiadr4.xp_summary`). The DR3 solution used 1964 BP and 2303 RP measurements.
- The GAVO DR3 table `gdr3spec.spectra` (400–800 nm) was also downloaded. We rejected it: its errors at 400 nm are 10–40%.

**Controls.** We selected 60 Gaia DR4 stars within 12° of the target: G 8.0–9.6, BP−RP 1.65–2.05, GSP-Phot Teff 4100–4650 K, log g 1.3–2.1, A_G 0.6–1.4 and RUWE < 1.25. We kept the 56 that are `NON_VARIABLE`, have no row in any `gaiadr4.nss_*` table, have a Gaia RV amplitude below 3 km/s and have a GSP-Spec Teff. One has no XP spectrum, which leaves **55**. They are reported in three sets:
- **all**: the 55.
- **matched**: 35 within 150 K, 0.25 dex and 0.4 dex of the target's calibrated GSP-Spec Teff, [M/H] and log g.
- **core**: 10 hand-picked closest matches, including HD 35547 = Gaia DR4 3446959577168370176. All ten have RV amplitudes of 0.4–1.7 km/s.

The list is in [data/stars.csv](data/stars.csv); `controls.csv` is written by the fetch script.

**Photometry folded in (configuration C):** Tycho-2 BT and VT, 2MASS J, H and Ks. Gaia G is used to define β.
- Pan-STARRS is saturated at G ≈ 8.6, so it was not used.
- WISE W1 and W2 are saturated. W3 was left out because the earlier SED fit already showed a +0.28 mag model offset there.
- The giant-only versus giant-plus-pair SED test with Tycho, Gaia, 2MASS and W3 is in [../evidence.md](../evidence.md) section 7.

## 2. Method ([code/xp_test.py](code/xp_test.py))

1. **Model.** The data are modelled as a_g · giant(Teff, A_V) + a_p · pair(T_pair, A_V).
   - Giant: CK04 at log g 1.5, interpolated in log flux in Teff and in [M/H] (between 0 and −0.5, using each star's calibrated GSP-Spec [M/H]).
   - Pair: two equal CK04 dwarfs at log g 4.0 and solar metallicity.
   - Both are reddened with CCM89 (R_V = 3.1, as in the earlier SED fit) and convolved with an approximate XP line-spread function: Gaussian, R ≈ 70 → 25 across BP and 60 → 33 across RP.
   - Pair masses, Teff and radii use the same Eker et al. relations as [../reproduce.py](../reproduce.py).
   - An equal-mass split is the faintest way to hide a given M2. Any unequal split is brighter, so equal pairs are the conservative case.
2. **Fit.** The XP spectrum is sampled every 10 nm from 340 to 1000 nm, which is roughly one independent point per resolution element.
   - The error floor is 2% above 400 nm, 4% at 360–400 nm and 8% below 360 nm, combined with the catalogue errors.
   - a_g and a_p are solved linearly on a grid of Teff (3800–4700 K in 10 K steps) and A_V (0.2–2.2 in 0.01 steps).
   - A Gaussian Teff prior from GSP-Spec (σ = 100 K) is applied except in configuration B. GSP-Spec uses the RVS band at 846–870 nm, where an A/F pair adds only about 2–4% of the light.
3. **Calibration and model control.** Each star is first fitted with a single giant.
   - The mean fractional residual of the other controls is the template. It removes both XP calibration structure and CK04 model errors. The template is large below 400 nm, about +600–700% at 340 nm, which shows how unreliable the bluest XP samples are for red stars.
   - The rms of the leave-one-out corrected control residuals is the per-wavelength systematic floor: 6–21% at 400–440 nm, 2–4% at 450–500 nm and about 1% beyond 550 nm.
4. **Pair fit.** Every star is refitted on template-corrected data with a free pair amplitude at the scenario's T_pair. This gives β̂, the pair's share of the observed Gaia G flux.
5. **Injection and recovery.** Each scenario's pair is injected into every control at its predicted β_G, reddened with that control's own fitted A_V, and recovered with the identical pipeline. A scenario is excluded to the extent that the target's β̂ falls below the injected distribution. We report a robust z (median, 1.4826 × MAD) and an empirical one-sided p = (N_inj ≤ target + 1)/(N + 1). Recovery is close to unbiased: the median injected β̂ minus the median null β̂ is 0.8–1.0 × β_G.
6. **Model-light check.** The "blue index" is the single-giant residual averaged over 400–450 nm minus its average over 550–900 nm, compared directly between the target and the controls.

**Four configurations:**

| Config | Fit range | Teff prior | Photometry |
| --- | --- | --- | --- |
| A | XP 340–1000 nm | GSP-Spec, σ = 100 K | none |
| B | XP 340–1000 nm | none | none |
| C | XP 340–1000 nm | GSP-Spec, σ = 100 K | Tycho BT, VT and 2MASS JHKs |
| D | XP 400–1000 nm | GSP-Spec, σ = 100 K | none |

## 3. Results ([results.json](results.json))

**Target single-giant fit (A):** Teff 4200 K and A_V 1.08, against A_V 1.02 at 4300 K in the earlier SED fit. χ² is 8.8 for 67 points after the template correction.

### Is there a blue excess? (controls show what "nothing" looks like)

| Statistic | All 55 | Matched 35 | Core 10 |
| --- | --- | --- | --- |
| Blue index (400–450 nm vs 550–900 nm), target vs controls, robust z (A / C / D) | 2.1 / 3.0 / 2.3 | 3.9 / 3.9 / 4.1 | 4.2 / 3.6 / 4.5 |
| Target percentile in controls (blue index, A) | 96% | 100% (highest of 35) | 100% |
| β̂ excess for a TESS-type pair (6820 K), robust z (A / B / C / D) | 2.4 / 2.1 / 2.6 / 2.1 | 3.9 / 3.3 / 5.4 / 2.4 | 2.7 / 2.5 / 5.6 / 5.5 |
| Target β̂ at 6820 K (A / B / C / D) | 0.023 / 0.025 / 0.027 / 0.021 | | |

**The target is bluer than almost every control giant.** Relative to matched controls, it has 13% more flux at 400–450 nm than at 550–900 nm: target +0.104, controls −0.029 ± 0.034. It ranks in the 93rd–98th percentile among all 55 controls and first among the 35 matched ones.

**The significance depends on which controls are used.** It is about 2–3σ against the full set and 3–5σ against the matched and core sets. Fitted as a pair, the excess corresponds to β ≈ 0.02–0.03. That is close to the astrometric light-budget median (0.022–0.026) and to Gaia's `nss_masses` flux ratio (0.021).

**Why we do not call it a detection:**
- The full control set has heavy tails. One hotter control (Teff 4870 K) and one metal-poor control ([M/H] −0.79) have far larger β̂. The narrower matched sets have only 10–35 stars, so a 3–5σ robust z rests on a small sample and on MAD-based widths.
- At XP resolution, the excess is concentrated at 400–440 nm, where the CN 4216 Å band, the CH G band (4300 Å) and Ca II H and K shape a K giant's blue spectrum. A giant with weaker CN/CH, or one behind a different R_V, would look the same.
- From 450 to 510 nm the target's residual is about −1%. An F-type pair predicts about +2–4% there after renormalisation. The pair shape therefore improves the target's χ² by only about 3 (`target_dchi2_fixed_pair_vs_none` = −2.9 for the TESS pair, config A).
- These are DR3 spectra, with correlated errors that we treat only through floors and controls.

### Which pairs are excluded (injection into the controls)

Empirical p = fraction of injected controls with β̂ at or below the target's (+1 smoothing). The smallest p available is 1/56 = 0.018 for all controls, 0.028 for matched and 0.091 for core.

| Pair | β_G pred | Robust exclusion z, all / matched / core (config A) | Empirical p, all (A / B / C / D) | Verdict |
| --- | --- | --- | --- | --- |
| 2 × 1.31 (M1 1.5) | 0.010 | −1.8 / −3.3 / −2.4 | 0.93 / 0.86 / 0.89 / 0.88 | allowed |
| 2 × 1.50 (M1 2.05) | 0.017 | −1.4 / −2.2 / −1.8 | 0.86 / 0.82 / 0.89 / 0.82 | allowed |
| 2 × 1.55 (M1 2.5, TESS) | 0.020 | −1.1 / −1.9 / −1.6 | 0.80 / 0.80 / 0.89 / 0.75 | allowed |
| 2 × 1.70 | 0.029 | −0.1 / −0.4 / −0.5 | 0.52 / 0.43 / 0.54 / 0.25 | allowed |
| 2 × 1.80 | 0.036 | +1.1 / +1.0 / +0.4 | 0.11 / 0.07 / 0.13 / 0.04 | allowed / weakly disfavoured |
| 2 × 1.87 (M1 3.29) | 0.042 | +2.0 / +2.2 / +1.2 | 0.05 / 0.04 / 0.07 / 0.02 | disfavoured at about 2σ |
| 2 × 1.90 | 0.044 | +2.5 / +2.7 / +1.6 | 0.02 / 0.02 / 0.04 / 0.02 | disfavoured at 2–3σ |
| 2 × 2.00 | 0.053 | +4.7 / +5.3 / +3.1 | 0.02 at the floor | excluded |
| 2 × 2.18 (M1 4.5) | 0.072 | +8.6 / +9.3 / +5.7 | 0.02 at the floor | excluded |

**Confidence.** The robust z values for ≥ 2.0 M☉ components exceed 3 in every configuration and control set. The empirical p values sit at the floor set by 55 controls, so an empirical exclusion is stated only at about 98%. The robust z, which assumes the core of the injected distribution is Gaussian, is the basis for "≥ 3σ".

**The companion fluxes carry a model uncertainty of about 30%** (Eker et al. relations, as in the evidence package). That moves each mass boundary by roughly ±0.05–0.1 M☉.

## 4. Limitations

- **DR3, not DR4, and no epoch XP spectra.** Rerun with `fetch.py --try-dr4` when the data server answers. DR4 mean spectra have about twice the transits; epoch XP spectra cannot show a time-variable pair, since an inner pair's light would be constant, but they would expose single-transit artefacts. We parsed no DR4 file, so the DR4 data-model handling is untested.
- **Model and calibration systematics dominate below about 450 nm.** The template removes the common part. Star-to-star differences in CN/CH strength, [α/Fe], chromospheric Ca II emission and R_V remain, and they are degenerate with a faint warm companion at XP resolution. The controls measure the size of these effects but cannot remove them for the target.
- **Model and LSF approximations.** CK04 is interpolated across 250 K nodes; the XP LSF is a simple Gaussian approximation; XP samples are correlated, and that correlation is handled only through the empirical floors and controls.
- **Configuration C uses Tycho BT,** which has 0.08 mag errors and is the only independent blue point. It neither confirms nor contradicts XP: the target's BT residual is at the 42nd percentile of the controls, with a control scatter of 0.13 in flux.
- **"Matched" uses the target's own GSP-Spec parameters.** A pair contributing 2–4% in the RVS band would hardly shift them, but it could slightly.
- **β depends on the distance (1034 pc) and on A_V.** We used the target's fitted A_V of 1.08, close to the 1.02 of the SED fit.

## 5. Bottom line

- **Not decisive for the question that matters.**
- XP **excludes inner pairs with components of ≥ 2.0 M☉** (≥ A2, ≥ 8400 K), at more than 3σ (robust) in every configuration. It **disfavours the A5 pair (2 × 1.87) implied by M1 = 3.29 at about 2σ**.
- XP **allows every F-type pair** (components ≤ 1.7–1.8 M☉), including the M1 = 2.5 TESS case (2 × 1.55 M☉, F0).
- The target is bluer at 400–450 nm than 96–100% of comparable giants, at a level an F0–A7 pair could explain. **That is a hint, not evidence**, because CN/CH and extinction-law differences between giants produce the same signature at XP resolution.
- The UV (HST F225W/F275W) or a high-S/N blue spectrum searching for an F-star cross-correlation peak remains necessary, and the hint makes the blue spectrum more worthwhile. The NOT/FIES Fast-Track epoch already submitted covers this.

## 6. Reproduce

```
python -I code/fetch.py --cache /path/outside/git [--try-dr4]   # TAP, VizieR, CK04, SVO; about 5 min
python -I code/xp_test.py --cache /path/outside/git             # about 6 min; writes data/full_results.json
python -I code/summarize.py                                      # writes results.json
python -I code/make_figure.py                                    # writes fig-xp-test.png
```

Files:
- [data/xp_dr3_sampled_all_stars.csv](data/xp_dr3_sampled_all_stars.csv): the 56 DR3 XP spectra used, 0.9 MB.
- [data/stars.csv](data/stars.csv): Gaia parameters and photometry.
- [data/full_results.json](data/full_results.json): every fit, every control β̂ and every injection.
- [results.json](results.json): the condensed statistics.

Raw downloads (CK04 models, VizieR and TAP replies) are kept outside Git.
