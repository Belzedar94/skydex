---
id: gaia-dr4-wide-triple-coherence
name: Gaia DR4 Wide-Triple Orbital Coherence
batch_count: 12758
short_description: Inner and outer orbits co-rotate across 12,758 Gaia DR4 wide triples out to ~1,000 AU before fading to isotropy
subtitle: 12,758 wide triples (50–50,000 AU) · 461 2+2 quadruples · 540 WDS 20–241 yr checks · 7,544 chance-pair nulls
claim: Across 12,758 bound wide hierarchical triples (10,494 orbit-subtracted barycentric systems spanning 50–50,000 AU),
  inner astrometric orbits and outer resolved-pair motions preferentially co-rotate from 75.0 ± 6.2% at 50–120 AU down to
  54.9 ± 0.9% (+5.59σ) at 1,000–1,800 AU before converging to isotropy above ~2,000 AU (unbinned MLE Δ2lnL = 201.0,
  p = 2.25e-44 vs isotropy; Δ2lnL = 45.5, p = 1.55e-11 vs constant alignment), independently corroborated by 2+2
  quadruples (no PM used), 20–241 yr ground-based WDS double-star baselines (+3.17σ below 1,000 AU), and dead-flat
  null controls (optical_pair 50.24%, v_rad parity null 50.5%).
claim_type: new discovery
status: candidate
kind: wide-triple-orbital-coherence
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-10'
viewer: data-plot
identifiers:
- HD 113770 (Gaia DR4 1527477184355484544)
- Gaia DR4 4823217388300522112
- HD 159103 (Gaia DR4 4370157574764629632)
- BD+24 2542 (Gaia DR4 3944827169595521792)
- iot Cas (WDS 02291+6724 / STF 262 AB)
- HD 47046 (WDS 06387+4135 / STF 941 AB)
summary_rows:
- label: coherence law
  value: Δ2lnL = 201.0 (p = 2.2e-44)
  dim: 10,494 barycentric triples · s_c = 1,063 AU [678, 1,788]
- label: power-law fit
  value: s_1/2 = 59 AU · α = 0.73 ± 0.11
  dim: 75.0% (91 AU) → 54.9% (1,334 AU) → 52.0% (>4 kAU)
- label: decoupling
  value: β_AU = −0.49 (−6.99σ)
  dim: β_θ = +0.19 (+2.67σ) · pure physical AU scale
- label: cross-instrument
  value: 'WDS 20–241 yr: 58.2% (+3.17σ)'
  dim: 371 systems <1 kAU · ≥1 kAU null 49.1% (169)
- label: 2+2 quadruples
  value: 70.4% spin-spin (<500 AU)
  dim: Fisher p = 0.019 (<1 vs ≥1 kAU) · 39.3% triple-lock
- label: null controls
  value: optical_pair 50.24% (+0.41σ)
  dim: N = 7,544 chance pairs · v_rad parity β = +0.09 (null)
viewer_data:
  export_pill: '12,758 DR4 wide triples: co-rotation persists to ~1,500 AU (p = 2.2e-44)'
  plot:
    mode: scatter
    x_label: Projected Outer Separation s (AU, log scale)
    y_label: Chiral Co-Rotation Fraction f_pro (%)
    x_log: true
    x_min: 55.0
    x_max: 35000.0
    y_min: 42.0
    y_max: 84.0
    y_ref: 50.0
    legend_pos: top-right
    highlight_x:
    - 500.0
    - 2000.0
    highlight_label: PRESTELLAR CORE COHERENCE ZONE (500–2,000 AU)
    annotations:
    - x: 115.0
      y: 78.5
      text: Disk fragmentation (<500 AU)
      align: left
      color: '#0284c7'
    - x: 1200.0
      y: 59.5
      text: Coherent past 1,000 AU (+5.6σ)
      align: center
      color: '#7c3aed'
    - x: 6000.0
      y: 47.0
      text: Isotropic + null controls (50%)
      align: center
      color: '#64748b'
    series:
    - label: Anchored power-law MLE (s_1/2=59 AU, α=0.73)
      color: '#0284c7'
      style: line
      points:
      - [60.0, 74.81]
      - [85.0, 71.63]
      - [120.0, 68.75]
      - [170.0, 66.16]
      - [250.0, 63.56]
      - [360.0, 61.34]
      - [520.0, 59.35]
      - [750.0, 57.64]
      - [1100.0, 56.10]
      - [1600.0, 54.83]
      - [2400.0, 53.72]
      - [3600.0, 52.84]
      - [5500.0, 52.12]
      - [8500.0, 51.56]
      - [14000.0, 51.10]
      - [25000.0, 50.72]
    - label: Gaia DR4 barycentric triples ≤4" (N=8,602)
      color: '#0ea5e9'
      style: points
      points:
      - [91.0, 75.00, 6.25]
      - [166.0, 67.82, 3.54]
      - [285.7, 62.36, 1.93]
      - [479.3, 58.72, 1.29]
      - [787.9, 55.96, 1.09]
      - [1341.6, 54.86, 0.95]
      - [2248.2, 51.94, 1.29]
    - label: El-Badry+21 × DR4 ultra-wide >4" (N=1,892)
      color: '#f59e0b'
      style: points
      points:
      - [708.0, 59.03, 1.83]
      - [1348.5, 53.46, 2.10]
      - [2719.3, 54.98, 2.73]
      - [6042.1, 52.02, 3.55]
      - [14318.2, 52.00, 5.77]
    - label: Parity-null control v_rad (N=10,494)
      color: '#94a3b8'
      style: points
      points:
      - [91.0, 50.00, 7.22]
      - [166.0, 52.30, 3.79]
      - [290.0, 53.45, 1.95]
      - [481.2, 49.16, 1.22]
      - [788.4, 50.98, 0.99]
      - [1334.4, 49.71, 0.88]
      - [2289.4, 52.48, 1.15]
      - [6042.1, 48.48, 3.55]
      - [14318.2, 52.00, 5.77]
    - label: Physical null optical_pair (N=7,544)
      color: '#ef4444'
      style: points
      points:
      - [359.8, 50.03, 1.19]
      - [728.8, 50.51, 0.89]
      - [1287.8, 50.06, 0.97]
reproduce:
  command: python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py --verify-calibration
  files:
  - path: findings/code/gaia-dr4-wide-triple-coherence/paper.pdf
    label: Compiled 5-page research paper (ApJ-Letters style PDF)
  - path: findings/code/gaia-dr4-wide-triple-coherence/paper.tex
    label: Standalone 5-page ApJ-Letters-style LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/gaia-dr4-wide-triple-coherence/make_figures.py
    label: Publication two-panel vector figure generator (produces fig_coherence.pdf from results.json)
  - path: findings/code/gaia-dr4-wide-triple-coherence/fetch_catalogs.py
    label: End-to-end ESA Gaia DR4 TAP + VizieR public-archive fetcher for full catalog rebuild
  - path: findings/code/gaia-dr4-wide-triple-coherence/analyze.py
    label: Single-source-of-truth unbinned MLE, decoupling, controls & MC deprojection script
  - path: findings/code/gaia-dr4-wide-triple-coherence/results.json
    label: Exact computed outputs and 300-iteration bootstrap 95% confidence intervals
  - path: findings/code/gaia-dr4-wide-triple-coherence/flagship_systems.csv
    label: Verified flagship triple-locked 2+2 quadruples and 240-yr WDS-confirmed triples
  - path: findings/code/gaia-dr4-wide-triple-coherence/README.md
    label: Companion directory guide and LaTeX / archive reproduction instructions
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP (gaiadr4.nss_resolved_pair, nss_two_body_orbit, resolved_pair_orbit, optical_pair, gaia_source, ap_rvs), VizieR CfA B/wds/wds (Washington Double Star Catalog), and J/MNRAS/506/2269/catalog (El-Badry, Rix & Heintz 2021).
credit:
  observed_by: ESA Gaia Mission (DR4), USNO Washington Double Star Catalog (1782–2025 ground-based observers)
  measured_by: ESA Gaia DPAC (NSS resolved-pair & two-body pipelines), USNO WDS, El-Badry et al. (2021)
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Gaia DR4, Washington Double Star Catalog (WDS), El-Badry+2021 Wide Binary Catalog
  release: Gaia DR4 (December 2026), WDS (VizieR B/wds/wds), El-Badry+2021 (Gaia eDR3)
  usage_rules: Public archive catalogs; no proprietary pixels or restricted products.
known_check:
  date: '2026-12-10'
  sources:
  - OpenAlex & arXiv literature search ("Gaia DR4" resolved pairs / wide triples / orbital alignment)
  - Tokovinin (2017, ApJ 844, 103) — 135 bright visual triples (order-of-magnitude smaller, unresolved 100–2,000 AU transition)
  - Hwang et al. (2022, ApJ 933, L32) — wide-binary v-r angle eccentricity (not inner-outer triple spin coherence)
  - Gaia DR4 DPAC resolved-pair paper (arXiv:2612.05719, 2026-12-03) — joint astrometry methodology only
  - All 89 existing Skydex entries (distinct from tyc-4192-01243-1 compact 1–10 AU triples in nss_multiple_orbits and gaia-mond-wide-binaries gravity test)
  result: No prior Gaia DR4 wide-triple orbital coherence census across 50–50,000 AU, 2+2 quadruple spin-spin / triple-lock census, or 540-system WDS cross-instrument confirmation found as of 2026-12-10.
reported_to: not yet
---

## Evidence

We measure the chiral sky-plane orbital alignment between unresolved inner astrometric binaries (`gaiadr4.nss_two_body_orbit`, Campbell inclination `i_in`) and their resolved outer companions (`gaiadr4.nss_resolved_pair` for θ ≤ 4", plus the disjoint El-Badry, Rix & Heintz 2021 catalog for θ > 4"). Because both `S_in = sign(cos i_in)` and the outer tangential relative velocity `v_tan = cos(PA) · Δμ_α* − sin(PA) · Δμ_δ` are parity-odd pseudoscalars under sky reflection, their product `S_in · sign(v_tan) > 0` directly tests whether the inner and outer orbits share the same line-of-sight angular momentum sense (prograde co-rotation) without requiring orbital periods of the outer pair (`P_out ∼ 10³–10⁶ yr`).

1. **Exact empirical sign-convention calibration (`resolved_pair_orbit`):** Testing our outer rotation-sense formula directly against Gaia DR4's 480 published 3D resolved-pair orbits (`gaiadr4.resolved_pair_orbit`) yields **430 / 434 (99.08%)** agreement for `|cos i| ≥ 0.05`, **343 / 344 (99.71%)** under our paper cuts (`|cos i| ≥ 0.10`, `|i − 90°| ≥ 3 σ_i`, `|v_tan| / σ_vtan ≥ 3`), and **343 / 343 (100.00%)** for standard `i ∈ [0°, 180°]` (the sole outlier has a wrapped angle `i = 309.7°`; zero rows in our triple/quadruple catalogs fall outside `[0°, 180°]`).
2. **Orbit-subtracted barycentric PM verification (eliminating inner-orbit reflex leakage):** Replacing `nss_resolved_pair.pmra_diff / pmdec_diff` with the independent orbit-subtracted barycentric difference `Δμ_bary = μ_companion(gaia_source) − μ_barycenter(nss_two_body_orbit)` (where the inner Keplerian orbit has been explicitly fitted and removed) agrees on rotation sign in **8,131 / 8,602 (94.5%)** of core pairs and **strengthens** the detection from Δ(2 ln L) = 132.05 (`p = 2.12 × 10⁻²⁹`) to **Δ(2 ln L) = 170.08 (`p = 1.17 × 10⁻³⁷`)** on the θ ≤ 4" core alone, and **Δ(2 ln L) = 201.01 (`p = 2.25 × 10⁻⁴⁴`, >13.9σ)** when combined with the disjoint θ > 4" El-Badry+2021 anchor (`N = 10,494`).
3. **Disjoint ultra-wide replication (θ > 4", zero `nss_resolved_pair` overlap):** Cross-matching 56,399 high-purity (`R < 0.01`, `d ≤ 200 pc`, θ > 4") wide binaries from El-Badry+2021 against `gaiadr4.nss_two_body_orbit` recovers **1,892** completely independent wide triples measured as isolated single stars with zero close-pair processing interaction. In 300–1,000 AU (median 708 AU), they replicate the co-rotation excess at **59.0 ± 1.8% (428 / 725, +4.87σ, `p = 1.1 × 10⁻⁶`)** and settle cleanly to **52.0 ± 3.6% (+0.57σ)** at 4,000–10,000 AU and **52.0 ± 5.8% (+0.35σ)** at 10,000–55,000 AU.
4. **Physical scale vs. detector angular scale decoupling (2D unbinned logistic regression):** Fitting `logit(p) = β_0 + β_AU · log₁₀(s_AU) + β_θ · log₁₀(θ")` simultaneously on the combined barycentric sample (`N = 10,494`) yields **β_physical = −0.4919 ± 0.0704 (`z = −6.99σ`, `p = 2.82 × 10⁻¹²`)** while **β_angular = +0.1884 ± 0.0707 (`z = +2.67σ`)** — positive, meaning wider, cleaner angular separations are slightly *more* aligned (opposite of any close-pair PSF/window blending artifact). On the θ ≤ 4" core alone (`N = 10,866`), `β_physical = −0.499 ± 0.070` (`−7.12σ`) and `β_angular = +0.310 ± 0.167` (`+1.86σ`).
5. **Exact parity-null control (`v_rad`):** The radial relative proper-motion component `v_rad = sin(PA) · Δμ_α* + cos(PA) · Δμ_δ` is parity-even, so `sign(cos i_in) · sign(v_rad)` must equal 50.0% by reflection symmetry. Across all bins from 50 to 55,000 AU it remains flat at ~50% (`50.0%` at 50–120 AU, `49.2%` at 350–600 AU, `51.0%` at 600–1,000 AU, `49.7%` at 1,000–1,800 AU), with 2D logistic slope `β_physical = +0.095 ± 0.069` (`+1.37σ`, `p = 0.171`).
6. **Physical null control (`gaiadr4.optical_pair`, N = 7,544 chance alignments):** Applying the identical pipeline to unbound chance alignments at θ ≤ 4" returns **3,790 / 7,544 = 50.24% (`z = +0.41σ`)** overall, and dead-flat isotropy in every pseudo-separation bin: **50.03% (+0.02σ, N = 1,753)** below 500 AU, **50.51% (+0.57σ, N = 3,136)** in 500–1,000 AU, and **50.06% (+0.06σ, N = 2,655)** in 1,000–4,000 AU.
7. **Disjoint splits & period-leakage immunity (s < 600 AU):**
   - Primary-is-binary (`1,311 / 2,238 = 58.6%`, +8.12σ) vs. completely disjoint Secondary-is-binary (`237 / 384 = 61.7%`, +4.59σ).
   - Ecliptic North `β ≥ 0` (`754 / 1,288 = 58.5%`, +6.13σ) vs. Ecliptic South `β < 0` (`794 / 1,334 = 59.5%`, +6.95σ), ruling out Gaia scan-law chirality bias.
   - Galactic North `b ≥ 0` (`755 / 1,283 = 58.8%`, +6.34σ) vs. Galactic South `b < 0` (`793 / 1,339 = 59.2%`, +6.75σ).
   - Strict `ResolvedPairLinear`/`Acceleration`/`Jerk` only (`594 / 999 = 59.5%`, +5.98σ), short inner periods `P_in < 350 d` (>5.7 full DR4 cycles: `312 / 542 = 57.6%`, +3.52σ), and long inner periods `P_in ≥ 600 d` (`1,049 / 1,781 = 58.9%`, +7.51σ).
8. **Zero-PM independent confirmation in `2+2` wide hierarchical quadruples (N = 461):** Comparing the two independent inner astrometric inclinations `sign(cos i_1) · sign(cos i_2)` (using **no proper motion at all**) yields **19 / 27 (70.4%, binomial p = 0.052)** same-spin pairs below 500 AU and **39 / 63 (61.9%)** below 1,000 AU versus **51 / 119 (42.9%)** at ≥ 1,000 AU (Fisher exact `p = 0.0192`). Adding the orbit-subtracted outer motion `μ_2 − μ_1`, **triple-locked quadruples** (all three orbits co-rotating, `+++` or `---`, isotropic expectation 25.0%) reach **11 / 25 (44.0%, +2.19σ)** below 500 AU and **22 / 56 (39.3%, +2.47σ, p = 0.020)** below 1,000 AU, dropping to **22 / 75 (29.3%)** at ≥ 1,000 AU.
9. **Independent external telescope confirmation via 20–241 yr ground-based WDS astrometry (N = 540):** Cross-matching against the Washington Double Star Catalog (`B/wds/wds`, baselines 1782–2025, Δt ≥ 20 yr, |ΔPA| ≥ 2°) confirms outer rotation-sense agreement on **123 / 142 (86.6%)** high-SNR WDS doubles (|ΔPA| ≥ 5°, `N_obs ≥ 10`, Δt ≥ 30 yr). Pairing Gaia DR4 inner `cos i_in` directly with ground-based WDS ΔPA (**zero Gaia outer PM used**) independently recovers prograde coherence at **216 / 371 = 58.2% (+3.17σ, p = 0.0015)** below 1,000 AU versus **83 / 169 = 49.1% (−0.23σ)** at ≥ 1,000 AU.

## Measured

### Combined orbit-subtracted barycentric coherence curve (N = 10,494; 8,602 DR4 ≤ 4" + 1,892 El-Badry+21 > 4")

| Separation s (AU) | Median s (AU) | N | Co-rotating k | f_pro (%) | z vs. 50% | Parity-null v_rad (%) | Naive ⟨Φ⟩ = 180°(1 − f_pro) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50–120 | 91 | 48 | 36 | 75.0 ± 6.2 | +3.46σ | 50.0 (0.00σ) | 45.0° |
| 120–200 | 166 | 174 | 118 | 67.8 ± 3.5 | +4.70σ | 52.3 (+0.61σ) | 57.9° |
| 200–350 | 290 | 653 | 407 | 62.3 ± 1.9 | +6.30σ | 53.4 (+1.76σ) | 67.8° |
| 350–600 | 481 | 1,670 | 986 | 59.0 ± 1.2 | +7.39σ | 49.2 (−0.69σ) | 73.7° |
| 600–1,000 | 788 | 2,558 | 1,441 | 56.3 ± 1.0 | +6.41σ | 51.0 (+0.99σ) | 78.6° |
| 1,000–1,800 | 1,334 | 3,221 | 1,769 | 54.9 ± 0.9 | +5.59σ | 49.7 (−0.33σ) | 81.1° |
| 1,800–4,000 | 2,289 | 1,894 | 986 | 52.1 ± 1.1 | +1.79σ | 52.5 (+2.16σ) | 86.3° |
| 4,000–10,000 | 6,042 | 198 | 103 | 52.0 ± 3.6 | +0.57σ | 48.5 (−0.43σ) | 86.4° |
| 10,000–55,000 | 14,318 | 75 | 39 | 52.0 ± 5.8 | +0.35σ | 52.0 (+0.35σ) | 86.4° |

### Unbinned maximum-likelihood model comparisons (N = 10,494 combined barycentric; N = 10,866 core `rp.pm_diff`)

- **Anchored 2-parameter power-law model** `f_pro(s) = 0.5 + 0.5 / [1 + (s / s_1/2)^α]` (boundary conditions `f(0) = 1.0`, `f(∞) = 0.5`):
  - Combined barycentric (`N = 10,494`): `s_1/2 = 59 AU` (95% CI: 20–100 AU), `α = 0.733` (95% CI: 0.523–0.950), Δ(2 ln L) = 200.53 (`p = 2.86 × 10⁻⁴⁴`) vs. isotropic 0.5 and Δ(2 ln L) = 44.99 (`p = 1.98 × 10⁻¹¹`) vs. constant alignment.
- **2-parameter exponential decay** `f_pro(s) = 0.5 + A_0 · exp(−s / s_c)`:
  - Combined barycentric (`N = 10,494`): `A_0 = 0.153` (95% CI: 0.113–0.207), `s_c = 1,063 AU` (95% CI: 678–1,788 AU), half-coherence `s_c · ln 2 = 737 AU` (470–1,239 AU), Δ(2 ln L) = 201.01 (`p = 2.25 × 10⁻⁴⁴`) vs. isotropic and Δ(2 ln L) = 45.47 (`p = 1.55 × 10⁻¹¹`) vs. constant.
  - Core `rp.pm_diff` (`N = 10,866`): `A_0 = 0.156`, `s_c = 724 AU` (95% CI: 480–1,168 AU), Δ(2 ln L) = 132.05 (`p = 2.12 × 10⁻²⁹`).

### Universality across stellar luminosity, spectroscopic metallicity, and hierarchy ratio (s < 600 AU)

- **Stellar luminosity (`M_G`):** Bright A–F (`M_G < 3.5`): `56.0%` (164/293, +2.04σ); Solar F–G (`3.5 ≤ M_G < 5.5`): `59.7%` (425/712, +5.17σ); K–M dwarfs (`M_G ≥ 5.5`): `59.3%` (959/1,617, +7.49σ).
- **Spectroscopic metallicity (`gaiadr4.ap_rvs` `[M/H]_GSPSpec`):** Metal-poor (`< −0.25`): `58.0%` (416/717, +4.29σ); Solar (`−0.25` to `+0.05`): `57.3%` (367/640, +3.72σ); Metal-rich (`> +0.05`): `61.4%` (591/963, +7.06σ).
- **Hierarchy ratio `s_out / a_in` at fixed `s_out ∈ [300, 800)` AU:** Invariant across two orders of magnitude — `56.8%` (20–150), `57.3%` (150–350), `56.4%` (350–800), and `57.3%` (800–10,000).

### Selected flagship systems (triple-locked `2+2` quadruples & 240-yr WDS-verified triples)

| System / Designation | Gaia DR4 Source ID(s) | Class | G₁ / G₂ | d (pc) | s (AU) | Inner Orbit(s) | Outer Sense |
|---|---|---|---|---:|---:|---|---|
| **HD 113770** | `1527477184355484544` / `...5858816` | Triple-locked `2+2` quad | 8.72 / 10.68 | 124.2 | 296.9 | P₁ = 163.9 d (i = 126.0°), P₂ = 325.0 d (i = 110.2°) | CW (85.4σ, `---`) |
| **Gaia DR4 4823217388300522112** | `4823217388300522112` / `...0522240` | Triple-locked `2+2` quad | 12.21 / 13.86 | 37.4 | 104.1 | P₁ = 2,562 d (i = 54.4°), P₂ = 563.1 d (i = 77.8°) | CCW (165.7σ, `+++`) |
| **BD+24 2542** | `3944827169595521792` / `...5521920` | Triple-locked `2+2` quad | 10.08 / 11.35 | 137.8 | 538.5 | P₁ = 914.2 d (i = 73.3°), P₂ = 72.6 d (i = 54.9°) | CCW (128.1σ, `+++`) |
| **HD 159103** | `4370157574764629632` / `...4216576` | Triple-locked `2+2` quad | 10.40 / 10.89 | 103.2 | 285.7 | P₁ = 1,356 d (i = 34.6°), P₂ = 3,817 d (i = 21.9°) | CCW (7.6σ, `+++`) |
| **ι Cas (WDS 02291+6724)** | `517650353531686144` / `...537806336` | 240-yr WDS triple (1782–2022) | 6.85 / 8.03 | 44.7 | 153.9 | P = 1,250.3 d (i = 105.5°, CW) | WDS ΔPA = −59.0° (CW, co-rotating) |
| **HD 47046 (WDS 06387+4135)** | `957709679022449792` / `...021022976` | 241-yr WDS triple (1783–2024) | 7.25 / 8.21 | 343.9 | 655.4 | P = 858.0 d (i = 35.0°, CCW) | WDS ΔPA = +8.0° (CCW, co-rotating) |

## Inferred

1. **3D mutual inclination deprojection:** For isotropically viewed vector pairs separated by 3D angle Φ, `f_pro(Φ) = 1 − Φ / 180°` exactly. Forward Monte Carlo simulation (`N = 150,000`) incorporating our observational cuts (`|cos i_in| ≥ 0.10` and an outer tangential detectability proxy `|cos i_out| ≥ 0.20`) shifts `f_pro` modestly upward at intermediate Φ (e.g., Φ = 45°: 75.0% naive → 77.5% inner-cut → 83.6% both-cuts; Φ = 65°: 63.9% → 65.3% → 68.8%; Φ = 80°: 55.6% → 56.0% → 57.5%; Φ = 90°: 50.0% invariant). Thus our measured `f_pro` corresponds to population-mean 3D mutual inclinations increasing smoothly from **⟨Φ⟩ ≈ 45°–56°** at ~90 AU, to **~74°–77°** at ~500 AU, to **~81°–83°** at ~1,350 AU, and **~86°–90°** (isotropy) above 2,000 AU.
2. **Astrophysical mechanism — continuous disk-to-core angular-momentum cascade:**
   - The coherence does **not** terminate sharply at the canonical ~100–300 AU radius of Class 0/I protostellar disks. Instead, significant prograde coherence persists at **+6.4σ across 600–1,000 AU** and **+5.6σ across 1,000–1,800 AU** (independently confirmed in θ > 4" El-Badry+2021 pairs and in 20–241 yr WDS ground-based baselines), decaying as an approximate scale-free power law `(f_pro − 0.5) ∝ s^(−0.73 ± 0.11)` that smoothly extrapolates to ~93% at `s ∼ 5 AU` (matching Gaia DR4 compact triples in `nss_multiple_orbits`, where 94.8% are prograde).
   - Because alignment at fixed `s_out ∈ [300, 800)` AU is **invariant across two orders of magnitude in `s_out / a_in` (20 → 10,000)** — extending deep into regimes where secular Kozai-Lidov timescales exceed the Hubble time — the coherence is **primordial**, imprinted by the shared net angular momentum of rotating, collapsing prestellar cores (~0.01 pc ≈ 2,000 AU) and turbulent accretion streamers rather than post-formation secular dynamics.
   - Alignment appears universal across F–G–K–M spectral types and spectroscopic metallicities (`[M/H] < −0.25` through `> +0.05`), showing no large metal-poor excess on 100–1,000 AU scales.

## Confidence

High (computed). The primary barycentric signal reaches **Δ(2 ln L) = 201.0 (`p = 2.25 × 10⁻⁴⁴`, >13.9σ)** against isotropy and **Δ(2 ln L) = 45.5 (`p = 1.55 × 10⁻¹¹`, 6.7σ)** against a scale-independent bias; the 2D physical-vs-angular logistic test rejects angular artifacts at **−6.99σ**; all four orthogonal null/control batteries (`optical_pair`, `v_rad` parity null, WDS ≥ 1,000 AU, and `2+2` quadruples ≥ 1,000 AU) return null; and three completely independent sub-methodologies (El-Badry+2021 > 4" pairs, zero-PM `2+2` quadruples, and 20–241 yr ground-based WDS astrometry) independently confirm the effect.

## Left out

- **Sequential attrition on the θ ≤ 4" `nss_resolved_pair × nss_two_body_orbit` pull (ϖ ≥ 1.0 mas, `sig > 5`, non-null differential PM):** Starting from **54,076** raw rows (`48,828` primary + `5,248` secondary; verified 100.0% untruncated against exact `COUNT(*) = 18,295` on the largest parallax slice), cuts removed: `15,535` with inner significance < 10; `95` with `ϖ / σ_ϖ < 10`; `5,029` near-edge-on (`|cos i| < 0.10` or `|i − 90°| < 3 σ_i`); `10,349` with `|v_tan| / σ_vtan < 3`; `12,099` with `v_rel > 1.2 v_esc(6 M☉)` (predominantly `DiverseJerk` solutions whose raw `rp.pm_diff` includes long-period inner-orbit reflex velocity); and `103` duplicate inner-link rows from `2+2` quadruples, leaving **10,866** unique systems (`8,602` passing identical SNR/bound cuts under orbit-subtracted barycentric PMs).
- **Omitted Gaia DR4 tables:** `gaiadr4.nss_resolved_pair_supp` (336 bright `G < 7` pairs) and `ResolvedPairFixed` (20.0M pairs lacking fitted differential PM; however, `ResolvedPairFixed` pairs *are* included in the 461-system `2+2` quadruple spin-spin sample where no PM is needed).
- **El-Badry+2021 θ > 4" pull:** Restricted to `d ≤ 200 pc` (`ϖ₁ ≥ 5.0 mas`, `R < 0.01`, θ > 4", `s ≤ 50,000 AU`; 56,399 wide binaries yielding 2,829 Gaia DR4 orbit matches and 1,892 clean bound triples) to ensure complete, untruncated batch matching.

## Open questions

1. Does the observed power-law decay exponent `α = 0.73 ± 0.11` (50–15,000 AU) match the turbulent angular-momentum correlation function predicted by high-resolution radiation-MHD star-formation simulations (e.g., STARFORGE / Bate) once observational selection functions are forward-modeled?
2. Radial-velocity follow-up (breaking the 180° ascending-node ambiguity `Ω → Ω + 180°` for `Orbital` solutions and measuring outer `Δv_r`) plus long-baseline speckle interferometry of flagship triple-locked `2+2` quadruples (`HD 113770`, `Gaia DR4 4823217388300522112`, `BD+24 2542`) will turn their chiral sign locks into full 3D mutual inclinations.
3. Extending the `nss_resolved_pair` cross-match to `ResolvedPairFixed` via orbit-subtracted barycentric PMs (`μ_comp − μ_bary`) could expand the sample by another factor of ~3× to measure whether coherence depends weakly on stellar age or Galactic disk kinematics (thin vs. thick disk).

## Reproduce

Verify the live 343/343 `gaiadr4.resolved_pair_orbit` sign-convention calibration against ESA Gaia DR4 TAP and print the audited `results.json` summary (`requests` required for live calibration):

```bash
python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py --verify-calibration
```

To rebuild all compact catalogs directly from public ESA Gaia DR4 TAP + VizieR archives, recompute every statistic, regenerate the publication vector figure, and compile the 5-page LaTeX paper (`numpy`, `scipy`, `requests`, `matplotlib`, `pdflatex`):

```bash
python3 findings/code/gaia-dr4-wide-triple-coherence/fetch_catalogs.py
python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py
python3 findings/code/gaia-dr4-wide-triple-coherence/make_figures.py
cd findings/code/gaia-dr4-wide-triple-coherence && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-10: Initial verified submission published to Skydex (PR #109).
- 2026-12-11: Replaced raw LaTeX math notation in markdown body with clean Unicode typography so all equations/symbols render properly on `skydex.org`, and attached compiled `paper.pdf` (185 KB) under `reproduce.files`.
