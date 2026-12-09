---
id: hz-hosts-300k-hephaistos-f
name: Hephaistos F & TOI-2257 Refutations + 212 HZ Hosts
batch_count: 212
short_description: Legacy DR10 deblending refutes Dyson candidate Hephaistos F and TOI-2257; 0 of 212 HZ hosts show
  300 K excess
subtitle: Legacy DR10 Tractor forced photometry · 212 <100 pc HZ hosts · median γ_300 < 3.0 × 10⁻⁴ (3σ)
claim: 'Legacy Surveys DR10 Tractor forced photometry refutes the last open original Project Hephaistos Dyson-sphere
  candidate F (z(Ks−W3): 4.4 → 0.5; 3.82× AllWISE W3 flux on an 8.1″ SER galaxy) and clean-looking HZ excess TOI-2257
  (1.85× W4 flux on a 7.3″ SER galaxy), delivering homogeneous 3σ 300 K covering-factor limits across 212 nearby
  (<100 pc) habitable-zone planet hosts (median γ_300 < 3.0 × 10⁻⁴; 0 unexplained survivors).'
claim_type: null-result
status: candidate
kind: technosignature-null-result
known_host: true
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-09'
viewer: data-plot
coords:
  ra_deg: 78.4438
  dec_deg: -25.18653
identifiers:
- Gaia DR3 2956570141274256512
- Hephaistos F
- Gaia DR3 2644370304260053376
- TOI-2257
- TIC 198485881
- Gaia DR3 1716345832872291968
images:
  cutout: null
  fov_arcsec: 36
  survey: legacy
  blink_surveys:
  - legacy
  - dss2
  - unwise
summary_rows:
- label: Hephaistos F
  value: 'z(Ks−W3): 4.37 → 0.54 (killed)'
  dim: SER galaxy 8.1″ away holds 3.82× AllWISE W3
- label: TOI-2257
  value: 'z(Ks−W3): 4.01 → 2.73 (killed)'
  dim: SER galaxy 7.3″ away holds 1.85× AllWISE W4
- label: 212 HZ hosts
  value: 0 unexplained 300 K excesses
  dim: median z(Ks−W3) = −0.66 · σ_rob = 0.78
- label: 300 K limit
  value: median γ_300 < 3.0 × 10⁻⁴ (3σ)
  dim: '151 / 212 hosts < 10⁻³ (10–90%: 1.8e-4–2.0e-3)'
- label: locus / ctrl
  value: 127,187-star 100 pc MS locus
  dim: recovers 9/10 Hephaistos & 2 known debris disks
viewer_data:
  export_pill: 'Hephaistos F: z 4.4 → 0.5 · 212 HZ hosts: median γ_300 < 3.0 × 10⁻⁴'
  plot:
    mode: scatter
    title: '212 Nearby HZ Hosts & Refuted 300 K Excesses: Raw AllWISE vs Legacy DR10 Deblended'
    x_label: Gaia DR3 Colour BP − RP (mag)
    y_label: Ks − W3 Mid-IR Excess Significance z(Ks − W3)
    x_min: 0.4
    x_max: 5.1
    y_min: -4.2
    y_max: 6.4
    y_ref: 0
    legend_pos: top-left
    annotations:
    - x: 2.95
      y: 5.65
      text: Hephaistos G (5.4 → −0.7)
      align: left
      color: '#dc2626'
    - x: 3.08
      y: 4.6
      text: Hephaistos F (4.4 → 0.5)
      align: left
      color: '#dc2626'
    - x: 2.38
      y: 4.25
      text: TOI-2257 (4.0 → 2.7)
      align: right
      color: '#dc2626'
    - x: 4.95
      y: 3.22
      text: 3σ excess cut
      align: right
      color: '#64748b'
    series:
    - label: 3σ excess threshold
      color: '#64748b'
      style: line
      dashed: true
      points:
      - - 0.45
        - 3.0
      - - 5.05
        - 3.0
    - label: Nearby (<100 pc) HZ hosts (z < 3, null)
      color: '#3b82f6'
      style: points
      points:
      - - 4.529
        - 1.71
      - - 0.813
        - -1.1
      - - 0.892
        - -1.54
      - - 0.869
        - -1.7
      - - 0.859
        - -0.26
      - - 0.762
        - -0.86
      - - 1.655
        - 0.31
      - - 1.971
        - 0.44
      - - 1.074
        - -0.94
      - - 0.745
        - -1.04
      - - 0.776
        - -1.01
      - - 0.621
        - -2.19
      - - 0.875
        - 0.99
      - - 0.777
        - -1.07
      - - 1.07
        - -0.43
      - - 1.981
        - -1.1
      - - 1.061
        - -1.16
      - - 0.688
        - -0.83
      - - 0.849
        - -0.49
      - - 1.138
        - -1.7
      - - 0.814
        - -1.44
      - - 2.985
        - -1.11
      - - 0.75
        - -0.58
      - - 2.778
        - -1.72
      - - 0.646
        - -0.28
      - - 1.69
        - -1.04
      - - 2.561
        - -0.84
      - - 0.885
        - -0.88
      - - 2.791
        - -0.96
      - - 1.482
        - -1.06
      - - 1.164
        - -2.41
      - - 1.167
        - -0.18
      - - 3.068
        - -0.11
      - - 0.735
        - -0.99
      - - 2.646
        - 0.3
      - - 0.9
        - -1.08
      - - 0.915
        - -0.35
      - - 0.819
        - -0.57
      - - 0.893
        - 0.44
      - - 2.518
        - -0.95
      - - 1.833
        - -2.12
      - - 2.454
        - 0.52
      - - 2.197
        - 0.28
      - - 1.547
        - -1.4
      - - 3.033
        - 0.69
      - - 0.69
        - -0.9
      - - 1.172
        - -0.29
      - - 0.881
        - -0.46
      - - 0.899
        - -0.92
      - - 0.848
        - -0.96
      - - 0.974
        - -0.1
      - - 0.904
        - -1.38
      - - 2.811
        - 2.5
      - - 0.676
        - -1.97
      - - 0.777
        - -0.76
      - - 1.881
        - 0.52
      - - 2.794
        - 0.12
      - - 1.667
        - 0.66
      - - 3.341
        - -0.38
      - - 0.987
        - -0.35
      - - 0.914
        - -0.69
      - - 2.032
        - 0.83
      - - 3.662
        - 0.78
      - - 1.042
        - -0.51
      - - 1.48
        - 0.02
      - - 0.843
        - -0.42
      - - 3.031
        - 1.09
      - - 0.811
        - -0.02
      - - 3.675
        - 0.11
      - - 0.981
        - -1.97
      - - 0.734
        - -0.88
      - - 2.809
        - -1.79
      - - 2.377
        - 0.35
      - - 0.909
        - -1.59
      - - 4.902
        - 2.88
      - - 1.195
        - -1.77
      - - 0.747
        - -0.65
      - - 2.603
        - -0.01
      - - 0.891
        - -0.48
      - - 1.13
        - 1.62
      - - 0.906
        - -0.51
      - - 0.935
        - -0.55
      - - 0.765
        - 0.02
      - - 2.285
        - 0.46
      - - 0.819
        - -1.7
      - - 1.018
        - -1.05
      - - 1.699
        - -1.48
      - - 0.797
        - 0.01
      - - 2.693
        - 0.05
      - - 2.834
        - 0.27
      - - 0.865
        - -0.84
      - - 0.803
        - -1.09
      - - 0.729
        - -1.24
      - - 0.857
        - -1.84
      - - 2.208
        - -0.59
      - - 1.211
        - -0.76
      - - 0.899
        - -0.4
      - - 0.727
        - -0.76
      - - 0.943
        - 0.0
      - - 2.114
        - -0.87
      - - 0.626
        - -0.6
      - - 1.066
        - -1.83
      - - 2.088
        - -0.59
      - - 1.27
        - -0.81
      - - 0.898
        - -0.84
      - - 2.333
        - -1.04
      - - 3.033
        - -1.15
      - - 1.842
        - 0.57
      - - 1.003
        - -0.89
      - - 0.842
        - -1.93
      - - 0.855
        - -0.85
      - - 2.442
        - -0.49
      - - 0.89
        - -1.05
      - - 1.173
        - -1.62
      - - 0.67
        - 1.46
      - - 0.947
        - -1.77
      - - 1.563
        - -2.68
      - - 0.885
        - -1.27
      - - 0.792
        - -0.28
      - - 2.379
        - -1.28
      - - 0.782
        - -1.03
      - - 2.732
        - -1.21
      - - 0.69
        - -1.66
      - - 0.821
        - -0.24
      - - 2.12
        - -0.25
      - - 1.433
        - -1.96
      - - 2.575
        - -0.68
      - - 2.018
        - 0.26
      - - 0.691
        - 0.53
      - - 0.827
        - 0.32
      - - 0.97
        - -0.37
      - - 0.781
        - -0.56
      - - 0.745
        - 2.4
      - - 1.166
        - -1.44
      - - 2.561
        - -0.66
      - - 0.889
        - 0.87
      - - 3.665
        - 0.59
      - - 3.713
        - 0.55
      - - 2.43
        - -0.32
      - - 0.785
        - -0.38
      - - 0.759
        - 0.13
      - - 0.667
        - -0.38
      - - 0.707
        - -1.04
      - - 0.858
        - -0.34
      - - 0.892
        - 0.7
      - - 1.157
        - -0.48
      - - 0.89
        - -0.56
      - - 1.233
        - 0.42
      - - 0.809
        - -0.14
      - - 1.786
        - -0.95
      - - 0.732
        - -0.71
      - - 0.803
        - 1.99
      - - 2.989
        - 0.17
      - - 2.504
        - -0.04
      - - 1.337
        - 0.48
      - - 2.389
        - -0.33
      - - 0.848
        - -0.54
      - - 2.501
        - -0.5
      - - 2.27
        - -0.56
      - - 0.889
        - -2.34
      - - 1.027
        - -1.32
      - - 1.103
        - -1.62
      - - 0.915
        - -1.05
      - - 0.858
        - -0.65
      - - 0.737
        - -0.75
      - - 1.789
        - -1.59
      - - 1.752
        - -1.69
      - - 2.396
        - 0.17
      - - 0.647
        - -0.62
      - - 1.024
        - -0.33
      - - 0.882
        - -1.75
      - - 0.773
        - -0.69
      - - 0.774
        - -1.23
      - - 1.653
        - -0.93
      - - 0.844
        - -0.98
      - - 0.703
        - -0.77
      - - 0.782
        - -3.93
      - - 2.905
        - -1.95
      - - 0.89
        - -0.36
      - - 0.731
        - -0.86
      - - 2.294
        - -0.18
      - - 0.919
        - -0.59
      - - 2.631
        - -0.28
      - - 2.319
        - -1.35
      - - 1.192
        - -1.25
      - - 0.786
        - -0.76
      - - 1.165
        - -1.51
      - - 2.518
        - -2.28
      - - 0.786
        - -1.19
      - - 0.793
        - -0.3
      - - 2.923
        - -1.61
      - - 1.091
        - -1.04
      - - 0.9
        - -0.92
      - - 0.796
        - -0.07
      - - 0.715
        - -0.06
      - - 0.663
        - 0.09
      - - 1.114
        - -1.21
      - - 0.772
        - -0.71
      - - 0.768
        - -1.32
      - - 0.809
        - -0.87
      - - 1.746
        - 0.88
      - - 0.719
        - -0.54
      - - 0.882
        - -0.08
      - - 0.786
        - -0.21
      - - 0.848
        - -1.08
      - - 0.584
        - -0.86
    - label: Hephaistos F, G & TOI-2257 (raw AllWISE)
      color: '#dc2626'
      style: points
      points:
      - - 2.339
        - 4.37
      - - 2.309
        - 5.42
      - - 2.475
        - 4.01
    - label: Hephaistos F, G & TOI-2257 (Legacy DR10 deblended)
      color: '#10b981'
      style: points
      points:
      - - 2.339
        - 0.54
      - - 2.309
        - -0.67
      - - 2.475
        - 2.73
reproduce:
  command: python3 findings/code/hz-hosts-300k-hephaistos-f/verify_lane15.py
  files:
  - path: findings/code/hz-hosts-300k-hephaistos-f/verify_lane15.py
    label: Offline verification script for Hephaistos deblending, TOI-2257, and 212-host limits
  - path: findings/code/hz-hosts-300k-hephaistos-f/lane15_cosmic_anomalies.py
    label: Full Gaia DR3 / 2MASS / AllWISE / Legacy DR10 TAP sweep & locus pipeline
  - path: findings/code/hz-hosts-300k-hephaistos-f/hz_hosts_231_catalog.csv
    label: Complete 231-host nearby HZ catalog with Ks−W3 z-scores and 3σ γ_300 upper limits
  - path: findings/code/hz-hosts-300k-hephaistos-f/hephaistos_and_deblending_summary.json
    label: Hephaistos A–J scorecard, Legacy DR10 deblending results, and background budget JSON
  repo: null
  data_inputs: 'Live public archive TAP queries (2026-12-09 UTC): NASA Exoplanet Archive `pscomppars` (<100 pc HZ
    hosts), ESA Gaia DR3 (`218,333` stars within 100 pc -> `127,187` clean main-sequence reference locus), IRSA
    AllWISE / WISE single-exposure (`allsky_4band_p1bs_psd`) / 2MASS `fp_psc`, and NOIRLab Legacy Surveys DR10 Tractor.'
credit:
  observed_by: NOIRLab Legacy Surveys DR10 (DECam), ESA Gaia DR3, NASA WISE/AllWISE, 2MASS
  measured_by: Rhys Sullivan (@RhysSullivan) with AI coding agents
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: Legacy Surveys DR10 + Gaia DR3 + AllWISE + 2MASS
  release: Legacy DR10 / Gaia DR3 / AllWISE / 2MASS PSC
  usage_rules: Public archival survey catalogs via NOIRLab, ESA Gaia, and NASA/IPAC IRSA TAP.
known_check:
  date: '2026-12-09'
  sources:
  - Suazo et al. 2024 (MNRAS 531, 695)
  - Ren et al. 2024, 2025, 2026 (arXiv:2607.03619v7)
  - Zackrisson et al. 2026 (Hephaistos IV, arXiv:2607.09460)
  - Korn et al. 2026 (Hephaistos III, arXiv:2607.25701)
  - SIMBAD
  - Gaia DR3
  - NED
  result: Ren+2026 (v7, 2026-11-30) rated Hephaistos F as 'Weak' (no contaminant identified) and Korn+2026 found
    a normal MS M dwarf outside JWST GO 7199; our Legacy DR10 Tractor forced-photometry refutation of Hephaistos
    F (3.82× W3 flux on an 8.1″ SER galaxy) and TOI-2257, plus the 212-host <100 pc γ_300 catalog, are new.
reported_to: not yet
---

## Evidence
- **Legacy DR10 Tractor forced photometry refutes Hephaistos F (last open original Suazo+2024 Dyson candidate):** Using an empirical **127,187-star** 100 pc Gaia DR3 + 2MASS + AllWISE main-sequence colour locus, Hephaistos F (`Gaia DR3 2956570141274256512`) initially shows `z(Ks−W3) = 4.37` (`W3 = 11.73`, S/N `5.7`). Joint optical-morphology Tractor deblending in Legacy DR10 drops the star's excess to **`z(Ks−W3) = 0.54`** (`W3 = 12.45`, S/N `3.5`) and places **`3.82×`** the AllWISE W3 flux onto an optically resolved **SER galaxy (`r_AB = 20.3`) `8.1″` away**.
- **Independent validation on Hephaistos G & C:** The same Tractor deblending collapses VLBI-refuted Hephaistos G (`z: 5.42 → −0.67`, placing `2.32×` W3 flux on a REX galaxy `6.2″` away matching AGN J2335−0004) and assigns zero W3 flux (`S/N = 0`) to Hephaistos C.
- **Unbiased `<100 pc` HZ-host sweep repeats the exact failure mode on TOI-2257:** Across **212** nearby (`<100 pc`) habitable-zone planet hosts with usable `Ks − W3`, TOI-2257 (`d = 57.9 pc`, M3V) initially passed every Gaia and AllWISE quality flag (`cc = 0000`, `ext = 0`, `nb = 1`, `0.006″` offset, `0` Gaia neighbours `< 12″`, `z(Ks−W3) = 4.01`, `z(W3−W4) = 4.92`, persistent across all `31/31` WISE single exposures). Legacy DR10 then resolves a **SER galaxy `7.3″` away** (`r_AB = 19.2`) carrying **`1.85×`** the star's entire AllWISE W4 flux (forced `W3 = 11.05`, S/N `16.6`; `W4 = 7.93`, S/N `8.7`), dropping the star's deblended `z(Ks−W3)` to **`2.73`** (below `3σ`).
- **Positive controls pass:** The pipeline recovers `9/10` Hephaistos targets (only J lacks W3 S/N `≥ 3`), reproduces hot `W1−W2` / `Ks−W2` excess in `31/53` and `41/53` Contardo & Hogg (2024) stars, recovers two known HZ debris-disk hosts (`HD 69830` `W3−W4 z = 4.6`, `HD 10647 / q¹ Eri` `z = 3.5`), and reproduces Torlakcik (2026) (`Gaia DR3 2981818948336660224`, `z = 28.5 → 32` deblended, 91% of W3 flux remaining on the star).
- **Chance-alignment budget matches observations:** Empirical `12″` IRSA cones measure a lower-bound `W3 (S/N ≥ 3)` background density of `1.28 × 10⁻⁴ arcsec⁻²` (`~1,660 deg⁻²`), predicting `~0.76` chance blends within `3″` across 212 hosts (matching the 1 observed blend, TOI-2257) and `~1.8 × 10⁴` across the `~5 × 10⁶`-star Hephaistos parent sample.

## Measured
- **Hephaistos F (`Gaia DR3 2956570141274256512`, `RA = 78.44380°`, `Dec = −25.18653°`):** `Ks = 12.98`, AllWISE `W3 = 11.73` (S/N `5.7`), `W4 = 8.50` (S/N `4.5`), raw `z(Ks−W3) = 4.37`, `z(W3−W4) = 9.9`, `z(W1−W2) = −1.0`; Legacy DR10 forced star `W3 = 12.45` (S/N `3.5`), **deblended `z(Ks−W3) = 0.54`**, neighbour SER galaxy at `8.1″` carries `3.82×` AllWISE W3 flux.
- **TOI-2257 (`Gaia DR3 1716345832872291968`, `d = 57.9 pc`):** Raw `Ks − W3 = 0.70` vs locus `0.39 ± 0.06` (`z = 4.01`), `W3 − W4 = 1.37` (`z = 4.92`); Legacy DR10 **deblended `z(Ks−W3) = 2.73`**, SER galaxy at `7.3″` carries `1.85×` AllWISE W4 flux.
- **Other `z(Ks−W3) ≥ 3` HZ hosts (all contaminated):** `TOI-1452` (`z = 7.57`, known `3.2″` binary, `W1−W3 z = −1.1`), `GJ 2126` (`z = 9.11`, Galactic plane `b = +2.8°`, `cc_flags = ddd0`, `5` Gaia neighbours `< 12″`), `HD 133131 A` (`z = 22.14`, `7.4″` binary, `52%` W3 on companion B).
- **212 scored `<100 pc` HZ hosts:** Median `z(Ks−W3) = −0.66`, robust `σ = 0.78`; `0` uncontaminated `300 K` excesses. Representative null hosts: LHS 1140 (`z = 1.09`, `γ_300 < 2.5 × 10⁻³`), K2-18 (`z = −0.49`, `< 1.6 × 10⁻³`), TOI-700 (`z = −0.33`, `< 1.7 × 10⁻³`), LP 890-9 (`z = 0.55`, `< 5.5 × 10⁻³`), TRAPPIST-1 (`z = 2.88` at red edge of locus, `< 9.1 × 10⁻³`).

## Inferred
- **3σ 300 K re-emitter covering-factor upper limits (`γ_300`, Dyson 1960 / Suazo+2022 blackbody model at `11.56 μm`, `f = [γ/(1−γ)] · [B_ν(300 K)/300⁴]/[B_ν(T_eff)/T_eff⁴]`):**
  - Across all **212** scored `<100 pc` HZ hosts: **median `γ_300 < 3.0 × 10⁻⁴`** (10th–90th percentile `1.8 × 10⁻⁴` to `2.0 × 10⁻³`; **`151 / 212` below `10⁻³`**; clean subset median `2.73 × 10⁻⁴`).
  - Limits are tighter for FGK hosts (`~1.5–3 × 10⁻⁴`) than M dwarfs (`~1.5–9 × 10⁻³`) due to stronger 12 μm contrast against hotter photospheres.
- **Physical scope:** WISE photometry constrains macroscopic 300 K megastructures / orbital swarms to `< 0.03–0.2%` of intercepted starlight; an Earth-scale planetary biosphere (`~10⁻⁷` at 12 μm) lies ~6 orders of magnitude below WISE's sensitivity floor.

## Confidence
- **High (4.5/5 — direct NOIRLab Legacy DR10 Tractor forced photometry + 127,187-star empirical main-sequence locus + positive-control recovery of Hephaistos G, debris disks, and Torlakcik 2026).**
- **Computed:** All empirical locus medians/MADs, colour z-scores, Tractor forced-photometry flux ratios, 3σ `γ_300` upper limits, and empirical background blend rates.
- **Judgment call / caveats:** Tractor forced photometry at `~1.3` W3 FWHM (`~8″`) is model-dependent; as proved by JWST MIRI resolving `< 1″` Hot DOGs on Hephaistos D and E (where Tractor kept `z ≈ 22–24` on the star), archival deblending cannot exclude optically invisible sub-`2″` background galaxies.

## Left out
- **17 saturated bright HZ hosts** (e.g., `τ Cet`, `Proxima Cen`, `HD 20794`, `55 Cnc`, `β Pic`, `GJ 887`, `ups And`, `47 UMa`): Untestable due to 2MASS quality `D/E` and WISE W1 saturation.
- **3 HZ hosts lacking `gaia_dr3_id` in NEA (`GJ 273`, `Gl 725 B`, `K2-288 B`):** Excluded from the Gaia-anchored 231-host query.
- **3 known binary/plane blends (`TOI-1452` `z=7.6`, `GJ 2126` `z=9.1`, `HD 133131 A` `z=22.1`):** Omitted from the zoomed `y ∈ [−4.2, 6.4]` scatter plot panel for legibility, but retained in full inside `hz_hosts_231_catalog.csv` and documented under `## Measured`.

## Open questions
- JWST/MIRI F1280W/F2100W imaging of **Hephaistos F** (outside GO 7199) and **Hephaistos I** will directly verify whether zero residual mid-IR flux sits at the stellar positions or if an optically dark sub-arcsecond Hot DOG contributes.
- Sub-arcsecond mid-IR imaging (VLT/VISIR or JWST) of Torlakcik 2026 (`Gaia DR3 2981818948336660224`) is needed to distinguish a genuine extreme warm debris disk from a `< 1″` Hot DOG.

## Reproduce
- Run the offline verification script directly against the attached catalog and deblending summary:
  ```bash
  python3 findings/code/hz-hosts-300k-hephaistos-f/verify_lane15.py
  ```
- Full archive query & analysis pipeline: `lane15_cosmic_anomalies.py` (`fetch`, `tmass`, `analyze`, `legacy`, `analyze`).
- *Disclosure:* Archive queries, statistical analysis, and Skydex packaging were prepared with AI coding agents under Rhys Sullivan's direction.

## Corrections
- `2026-12-09`: Initial Skydex submission (Legacy DR10 Tractor refutations of Hephaistos F, G, C & TOI-2257 plus 212-host 300 K covering-factor null catalog).
