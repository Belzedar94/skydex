---
id: spherex-ghat-k3-galaxies
name: 93 G-HAT Kardashev III Galaxies (SPHEREx DR1)
batch_count: 93
short_description: 'NASA SPHEREx DR1 resolves all 93 G-HAT Kardashev III galaxy candidates: 0 alien civilizations found'
subtitle: 100% 3.3 μm PAH & AGN resolution · 19/19 SPHEREx spectra · 95% CL < 3.0 × 10⁻⁵
claim: Complete 2026 multi-wavelength and NASA SPHEREx DR1 3.3 um PAH spectroscopic null-result resolution of all 93 Grade
  A+B Griffith et al. (2015) G-HAT Kardashev Type III galaxy candidates (13 foreground, 61 radio starbursts, 18 SPHEREx PAH
  starbursts, 1 obscured AGN; 0 K-III survivors, <3.0e-5 at 95% CL).
claim_type: null-result
status: candidate
kind: technosignature-null-result
moving: false
discoverer: David Jiménez Alba (@Belzedar94)
discovered_date: '2026-12-09'
viewer: data-plot
identifiers:
- WISE J224436.12+372533.6
- WISE J073504.83-594612.4
- IRAS 16329+8252
- WISE J162721.02+824538.7
images:
  cutouts:
  - src: findings/assets/spherex-ghat-k3-galaxies/gradeA3_iras16329.webp
    label: 'Grade A #3: IRAS 16329+8252 · Legacy DR10 (10.8σ PAH starburst)'
  - src: findings/assets/spherex-ghat-k3-galaxies/gradeA1_w2244.webp
    label: 'Grade A #1: W2244+3725 · Pan-STARRS1 (Obscured AGN torus)'
  - src: findings/assets/spherex-ghat-k3-galaxies/gradeA2_w0735.webp
    label: 'Grade A #2: W0735-5946 · DSS2 Color (12.1σ PAH starburst)'
  fov_arcsec: 67.0
  scale_label: 20" (~16 kpc @ z=0.039)
summary_rows:
- label: sample
  value: 93 / 93 G-HAT Grade A+B
  dim: 13 foreground · 61 radio B · 19 SPHEREx
- label: spherex 19
  value: 18/18 PAH + 1 AGN (100%)
  dim: 4.9σ–18.8σ PAH · ΔBIC = 38–620 vs smooth K-III
- label: grade A (3)
  value: W2244 AGN · W0735 & IRAS16329 PAH
  dim: 12.1σ & 10.8σ PAH (blind z=0.0389 vs 0.0392)
- label: redshift fit
  value: Pearson r = 0.9464 (18/18)
  dim: blind Gaussian peak vs 3.29(1+z) μm
- label: null bound
  value: < 3.00 × 10⁻⁵ (95% CL)
  dim: 0 K-III survivors across ~100,000 WISE galaxies
viewer_data:
  export_pill: 18/18 non-AGN show 3.3 μm PAH · 0/93 K-III survivors
  plot:
    mode: spectrum
    x_label: Rest-Frame Wavelength (μm)
    y_label: Normalized Flux (F_ν / F_3.0μm)
    x_min: 2.22
    x_max: 4.46
    y_min: 0.6
    y_max: 2.55
    y_ref: 1.0
    legend_pos: top-left
    highlight_x:
    - 3.22
    - 3.37
    annotations:
    - x: 3.29
      y: 1.88
      text: 3.29 μm PAH starburst peak (18/18)
      align: center
    - x: 4.05
      y: 0.96
      text: 4.05 μm Br-α
      align: center
    - x: 4.35
      y: 2.38
      text: 'Grade A #1: AGN hot-dust torus'
      align: right
    series:
    - label: 18-Galaxy Rest-Frame Median (SPHEREx)
      color: '#10b981'
      style: line+points
      points:
      - - 2.25
        - 1.479
      - - 2.2793
        - 1.415
      - - 2.3086
        - 1.362
      - - 2.338
        - 1.266
      - - 2.3673
        - 1.218
      - - 2.3966
        - 1.194
      - - 2.4259
        - 1.163
      - - 2.4553
        - 1.139
      - - 2.4846
        - 1.11
      - - 2.5139
        - 1.091
      - - 2.5432
        - 1.096
      - - 2.5726
        - 1.112
      - - 2.6019
        - 1.114
      - - 2.6312
        - 1.119
      - - 2.6605
        - 1.106
      - - 2.6899
        - 1.082
      - - 2.7192
        - 1.075
      - - 2.7485
        - 1.07
      - - 2.7778
        - 1.066
      - - 2.8072
        - 1.056
      - - 2.8365
        - 1.044
      - - 2.8658
        - 1.026
      - - 2.8951
        - 1.01
      - - 2.9245
        - 1.007
      - - 2.9538
        - 1.003
      - - 2.9831
        - 0.996
      - - 3.0124
        - 0.986
      - - 3.0418
        - 0.975
      - - 3.0711
        - 0.97
      - - 3.1004
        - 0.972
      - - 3.1297
        - 0.99
      - - 3.1591
        - 1.012
      - - 3.1884
        - 1.085
      - - 3.2177
        - 1.249
      - - 3.247
        - 1.358
      - - 3.2764
        - 1.437
      - - 3.3057
        - 1.44
      - - 3.335
        - 1.303
      - - 3.3643
        - 1.205
      - - 3.3936
        - 1.178
      - - 3.423
        - 1.152
      - - 3.4523
        - 1.12
      - - 3.4816
        - 1.089
      - - 3.5109
        - 1.056
      - - 3.5403
        - 1.019
      - - 3.5696
        - 0.978
      - - 3.5989
        - 0.965
      - - 3.6282
        - 0.937
      - - 3.6576
        - 0.912
      - - 3.6869
        - 0.903
      - - 3.7162
        - 0.898
      - - 3.7455
        - 0.907
      - - 3.7749
        - 0.896
      - - 3.8042
        - 0.887
      - - 3.8335
        - 0.881
      - - 3.8628
        - 0.88
      - - 3.8922
        - 0.868
      - - 3.9215
        - 0.876
      - - 3.9508
        - 0.877
      - - 3.9801
        - 0.892
      - - 4.0095
        - 0.893
      - - 4.0388
        - 0.889
      - - 4.0681
        - 0.864
      - - 4.0974
        - 0.845
      - - 4.1268
        - 0.838
      - - 4.1561
        - 0.839
      - - 4.1854
        - 0.811
      - - 4.2147
        - 0.803
      - - 4.2441
        - 0.792
      - - 4.2734
        - 0.767
      - - 4.3027
        - 0.749
      - - 4.332
        - 0.746
      - - 4.3614
        - 0.724
      - - 4.3907
        - 0.713
      - - 4.42
        - 0.699
    - label: 'Grade A #2 W0735-5946 (12.1σ PAH)'
      color: '#38bdf8'
      style: points
      points:
      - - 2.3032
        - 1.276
      - - 2.3415
        - 1.225
      - - 2.4219
        - 1.199
      - - 2.4313
        - 1.073
      - - 2.4934
        - 1.092
      - - 2.5681
        - 1.129
      - - 2.6385
        - 1.109
      - - 2.6985
        - 0.972
      - - 2.747
        - 1.061
      - - 2.7985
        - 1.055
      - - 2.8483
        - 0.821
      - - 2.9414
        - 1.012
      - - 3.0084
        - 0.99
      - - 3.0639
        - 0.96
      - - 3.1329
        - 1.01
      - - 3.1903
        - 1.125
      - - 3.2786
        - 1.827
      - - 3.3502
        - 1.352
      - - 3.4098
        - 1.183
      - - 3.4872
        - 1.136
      - - 3.5808
        - 0.945
      - - 3.682
        - 0.891
      - - 3.7391
        - 0.933
      - - 3.8303
        - 0.901
      - - 3.9247
        - 0.878
      - - 4.0004
        - 0.8
      - - 4.1313
        - 0.845
      - - 4.2028
        - 0.843
      - - 4.2938
        - 0.854
      - - 4.3621
        - 0.78
    - label: 'Grade A #1 W2244+3725 (Obscured AGN)'
      color: '#ef4444'
      style: line+points
      points:
      - - 2.2575
        - 1.193
      - - 2.3034
        - 1.18
      - - 2.4721
        - 1.011
      - - 2.5001
        - 1.018
      - - 2.6077
        - 1.018
      - - 2.6804
        - 1.053
      - - 2.7117
        - 1.019
      - - 2.8635
        - 1.082
      - - 2.9242
        - 1.0
      - - 3.0697
        - 0.95
      - - 3.1905
        - 0.948
      - - 3.2785
        - 1.054
      - - 3.3274
        - 1.207
      - - 3.5386
        - 1.298
      - - 3.5513
        - 1.295
      - - 3.7602
        - 1.529
      - - 3.8008
        - 1.545
      - - 3.9361
        - 1.694
      - - 4.0492
        - 1.855
      - - 4.1095
        - 1.901
      - - 4.1726
        - 2.034
      - - 4.3083
        - 2.089
      - - 4.3433
        - 2.075
reproduce:
  command: python3 findings/code/spherex-ghat-k3-galaxies/reproduce_all_numbers.py
  files:
  - path: findings/code/spherex-ghat-k3-galaxies/reproduce_all_numbers.py
    label: 100% offline verification script (partition, Delta-BIC, blind r=0.9464, nulls, 95% CL limit)
  - path: findings/code/spherex-ghat-k3-galaxies/ghat_93_gradeAB_2026_complete_census.csv
    label: Complete 93/93 Grade A+B G-HAT catalog with exact mutually exclusive final triage
  - path: findings/code/spherex-ghat-k3-galaxies/spherex_19_galaxies_results.csv
    label: All 19 NASA SPHEREx DR1 measurements, aperture modes, PAH SNR, and Delta-BIC
  - path: findings/code/spherex-ghat-k3-galaxies/adversarial_referee_ghat_results.json
    label: 7-test independent adversarial refereeing suite JSON (B1-B7)
  repo: https://github.com/Belzedar94/spherex-dr1-ghat-k3-galaxies
  data_inputs: Official G-HAT catalog (Final_KIII_Published_Catalog_V4.fits, Griffith et al. 2015), NASA SPHEREx DR1 Level-2
    spectral cutouts via IRSA TAP/IBE, Gaia DR3, eROSITA eRASS1, NVSS, SUMSS, NED, HECATE/GLADE+.
credit:
  observed_by: NASA SPHEREx, NASA WISE/AllWISE, ESA Gaia, SRG/eROSITA, VLA/NVSS, MOST/SUMSS, Legacy Surveys DR10, Pan-STARRS1,
    DSS2
  measured_by: 'David Jiménez Alba (with AI assistance: Google Antigravity / Gemini, independently verified offline)'
  found_by: David Jiménez Alba (@Belzedar94)
data:
  survey: NASA SPHEREx DR1 + AllWISE + Gaia DR3 + eROSITA eRASS1 + NVSS/SUMSS
  release: SPHEREx DR1 (2025-2026) / Gaia DR3 / eRASS1 / G-HAT V4
  usage_rules: Public archival survey data (IRSA, ESA Gaia, MPE eROSITA, STScI PS1, Legacy Surveys); release bundle MIT licensed.
known_check:
  date: '2026-12-09'
  sources:
  - Griffith et al. (2015, ApJS 217, 25)
  - Garrett (2015, A&A 581, L5)
  - Chen et al. (2011, MNRAS 412, 2433)
  - SIMBAD
  - NED
  - arXiv
  - Zenodo
  - Skydex
  - claudestronomy.rhys.dev
  result: Griffith+2015 cataloged the 93 Grade A+B candidates and Garrett+2015 analyzed the radio-detected subset; zero prior
    NASA SPHEREx DR1 spectroscopic resolutions of the 3 Grade A and 16 radio-quiet Grade B G-HAT galaxies exist on arXiv,
    Zenodo, Skydex, X, or Discord as of 2026-12-09.
reported_to: RNAAS manuscript prepared; GitHub & Zenodo v1.0.0 release package (2026-12-09)
---

## Evidence
Combining 2026 multi-wavelength archives with **2025–2026 NASA SPHEREx DR1 (0.75–5.05 μm)** space spectrophotometry resolves **100% (93/93)** of the Grade A+B Kardashev Type III galaxy candidates from Penn State's G-HAT survey (Griffith et al. 2015), verified by a 7-test independent adversarial refereeing suite (`adversarial_referee_ghat_results.json`):
- **Exact 93/93 mutually exclusive partition (Test B1):** **13** Galactic/Magellanic foreground contaminants (11 radio-quiet + 2 radio-detected, including `WISE J155812.25-141806.2`, `γ = 0.988`, proved to be reflection-nebula cirrus `1.3'` south of 48 Lib), **61** radio-detected extragalactic Grade B galaxies (NVSS/SUMSS), and **19** SPHEREx-resolved targets comprising 100% of all Grade A galaxies (3, including radio-detected `W2244+3725`) plus 100% of all radio-quiet extragalactic Grade B galaxies (16).
- **Anti-hallucination null controls & blind redshift tracking (Test B2):** Across all 18 PAH-confirmed galaxies (`z = 0.0047–0.0992`), a blind free-wavelength Gaussian centroid fit tracks `3.29(1+z) μm` with **Pearson `r = 0.9464`** (median `|resid| = 0.0139 μm`, < 1/5 of a SPHEREx channel). Running the exact same estimator at 8 line-free rest-frame off-PAH bands across all 19 galaxies yields median **`-2.01σ`**, and 5 real smooth SPHEREx stars (physically zero PAH) yield median **`-0.52σ`** (`0/5 > 5σ`), ruling out Band D4 detector ripples.
- **Deep SPHEREx upgrade & blind redshift validation on Grade A #3 (Test B3):** Expanding `IRAS 16329+8252` (`J162721.02+824538.7`, near NEP) to 87 clean exposures (40 in D4, 22 in D5) boosts 3.3 μm PAH to **`10.81σ`** (`EW = 0.0568 μm`, tentative `2.13σ` Br-α) at `3.4178 ± 0.0288 μm` (**blind `z = 0.0389 ± 0.0088`**), matching the archival redshift `z = 0.0392 ± 0.0004` measured in the NGC 6251 field by Chen et al. (2011, MNRAS 412, 2433) to **`Δz = -0.0003`**.
- **Gaia DR3 aperture deblending resolves the last 2 weak-PAH galaxies (Test B4):** `HIPASS J1403-50` (`2.24σ`) and `2MASX J20293311-4418140` (`2.83σ`) had bright Milky Way stars sitting right inside the `15.4"` aperture (`Gaia DR3 6090626434511986688`, `G = 15.94, plx/err = 35.4` at `14.77"`; `Gaia DR3 6675963234939428864`, `G = 16.35, plx/err = 23.3` at `13.17"`). Re-extracting inside star-free **`9.2"` cores** (`r = 1.5 pix`) boosts PAH to **`8.09σ` (`ΔBIC = 52.9`)** and **`10.87σ` (`ΔBIC = 135.1`)**, while completely eliminating `J202933`'s spurious `2.88 μm` star-edge artifact (`9.54 -> 4.18 mJy`).
- **Formal model selection against smooth K-III waste heat (Test B5):** Comparing a smooth 3-parameter continuum (`H0`, featureless K-III thermal waste heat) against continuum + redshifted `3.29 μm` PAH (`H1`) yields decisive **`ΔBIC >= 10` in all 18/18 non-AGN galaxies** (`ΔBIC = 37.9–619.5`, median `132.9`), while Grade A #1 `W2244+3725` (`ΔBIC = -3.2`, `W1-W2 = +1.485`, `α_NIR = +1.085`, `S_1.4 = 8.3 mJy`) lies deep in the Stern (2012) obscured-AGN wedge.

## Measured
- **All 3 Grade A galaxies resolved by NASA SPHEREx DR1:**
  - `W2244+3725` (`J224436.12+372533.6`, `γ = 0.351`, `z = 0.04138`, `S_1.4 = 8.3 mJy`): `α_NIR = +1.085`, `W1-W2 = +1.485`, `EW_3.3 = -0.0081 μm` (`-1.24σ`, `ΔBIC = -3.2`) -> obscured AGN torus.
  - `W0735-5946` (`J073504.83-594612.4`, `γ = 0.296`, `z = 0.03920`, radio/X-ray quiet): `EW_3.3 = 0.0811 μm` (`12.11σ`, `ΔBIC = 339.6`, 105 exposures) -> dusty starburst.
  - `IRAS 16329+8252` (`J162721.02+824538.7`, `γ = 0.268`, `z = 0.0392`, radio/X-ray quiet): `EW_3.3 = 0.0568 μm` (`10.81σ`, `ΔBIC = 125.2`, 87 deep exposures) -> dusty starburst.
- **All 16 radio-quiet extragalactic Grade B galaxies:** 100% (16/16) exhibit `4.92σ–18.76σ` `3.3 μm` PAH emission (`ΔBIC = 37.9–619.5`), led by `NGC 1739` (`18.76σ`), `2MASX J11323098+7422421` (`15.18σ`), `6dFGS gJ044016.1-444526` (`13.88σ`), `2MASX J11193186-4710218` (`12.07σ`), and `ESO 256-16` (`11.44σ`). `2MASX J13481892-5058391` additionally exhibits `14.21σ` Br-α `4.051 μm`, and X-ray-detected `IRAS F21384-4556` (`W1-W2 = +1.025`, `eROSITA 8.4e-14 erg/s/cm^2`) shows `4.92σ` PAH (`ΔBIC = 130.6`) characteristic of an AGN–starburst ULIRG composite.
- **Zero multi-exposure extragalactic IR lasers** survive across all 19 galaxies once `J202933`'s `2.88 μm` aperture-edge star artifact is removed.

## Inferred
- **Zero surviving Kardashev Type III megastructures** across all 93 Grade A+B candidates from Griffith et al. (2015)'s `~100,000` resolved WISE galaxy parent sample.
- Assuming Poisson statistics (`0` detections in `~10^5` galaxies), the exact Garwood upper limit on the occurrence rate of `γ >= 0.25` galaxy-spanning waste-heat civilizations is **`< 3.00 × 10^-5` (95% CL, < 1 in 33,300 galaxies)** and **`< 4.61 × 10^-5` (99% CL)**.
- This bound applies specifically to high-reprocessing (`γ >= 0.25`) mid-IR waste-heat civilizations detectable by G-HAT; partial/low-`γ` (`< 0.10`) or ultra-cold (`T < 80 K`) megastructures remain unconstrained by WISE `W1–W4`.

## Confidence
- **Astrophysical classification of all 19 SPHEREx galaxies:** Very high (computed: `18/18` non-AGN galaxies have `>= 4.9σ` PAH and `ΔBIC >= 37.9`, blind `r = 0.9464` redshift tracking, `0/5` smooth-star false positives, and `W2244+3725` is a textbook Stern-wedge radio-detected obscured AGN).
- **Completeness of the 93-galaxy null bound:** High (verified exact `13 + 61 + 19 = 93` mutually exclusive partition; 125-injection PAH recovery reaches `96%` at `EW >= 0.12 μm`).

## Left out
- **Preliminary "first spectroscopic redshift" claim on `IRAS 16329+8252`:** Explicitly withdrawn after adversarial NED lookup uncovered `z = 0.0392 ± 0.0004` from Chen et al. (2011, MNRAS 412, 2433) in the NGC 6251 field (absent from HECATE/GLADE+/2MPZ).
- **Intra-bin `3.5σ` MAD clipping at extreme EW (`0.25 μm`):** Test B6 exposed that aggressive intra-bin MAD clipping trimmed steep emission wings in the `0.25 μm` injection tier (`100% -> 88%`); line-preserving binning restores monotonic `96%` completeness.
- **Wide `15.4"` apertures on `J1403-50` and `J202933`:** Replaced as primary measurements by star-free `9.2"` core spectra (both wide and core CSVs are retained side-by-side in `spectra/` for full auditability).

## Open questions
- Extending uniform SPHEREx `3.3 μm` PAH screening down to **lower waste-heat fractions (`0.05 <= γ < 0.25`)** and **untargeted all-sky WISE/JWST/Roman galaxies** will push extragalactic technosignature bounds orders of magnitude deeper.
- Optical/NIR spectroscopy of the few radio-detected Grade B galaxies lacking literature spectra could test for rare heavily obscured AGN/starburst sub-populations, though Garrett (2015) already showed they track the FIR–radio relation.

## Reproduce
- **Bundled 100% offline verification (zero network calls):**
  ```bash
  python3 findings/code/spherex-ghat-k3-galaxies/reproduce_all_numbers.py
  ```
- **GitHub Release (`v1.0.0`):** https://github.com/Belzedar94/spherex-dr1-ghat-k3-galaxies

## Corrections
- `2026-12-09`: Initial Skydex submission incorporating 3 pre-release adversarial self-corrections (withdrawing "first redshift" claim on `IRAS 16329+8252` in favor of blind validation vs Chen et al. 2011; `9.2"` core aperture deblending of `J1403-50` & `J202933` raising PAH resolution from `16/19` to `18/18` non-AGN + `1` AGN; and documenting high-EW MAD clipping in Test B6).
