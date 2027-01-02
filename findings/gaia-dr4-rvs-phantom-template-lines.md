---
id: gaia-dr4-rvs-phantom-template-lines
name: "ESA Gaia DR4 RvsMeanSpectrum combination_method=1 Hallucinates Unflagged Phantom Ca II & C III Template Lines"
short_description: "Gaia DR4 combination_method=1 imprints false Ca II/C III template lines in ~21,000 unflagged hot stars"
subtitle: "S . E2 . [INFRA] | Direct epoch re-stack proof (Ca II & 12.8s C III) | 30,414 unflagged at risk (~21k affected)"
claim: "In ESA Gaia DR4, RvsMeanSpectrum products built with combination_method = 1 (G_RVS^ext <= 12.0) from noise-dominated transit velocities contain sharp false absorption lines copied from the radial-velocity template (template alignment bias / Einstein from noise): Ca II infrared triplet lines with 4,000 to 14,500 K templates and C III 850.264 nm (+12.8 sigma, +0.231 depth) with a 35,000 K template (WD 0310-688). Re-stacking frozen ESA EPOCH_SPECTRUM_RVS transits with own velocities reproduces the archive spectra (r = 0.960-0.980), while changing ONLY the velocities to a constant value or random shuffles completely eliminates the lines in 6/6 white dwarfs and 7/7 LAMOST-verified B stars (and applying combination_method = 1 to 6/6 clean faint comb=2 white dwarfs creates +0.11 to +0.21 false Ca II lines). While Gaia DPAC (arXiv:2612.05093 Sec 5.4 & Appendix G) warned of misaligned blur and stated that invalid_radial_velocity flags affected spectra, in hot stars these phantom-line spectra are published with invalid_radial_velocity = false and rv_invalid_reason = 0 (7/7 LAMOST B stars, 20/20 template-matched comb=1 cliff stars, MWU p = 7.87e-9). Live all-sky counts identify 30,414 unflagged hot stars (Teff_ESPHS >= 10,000 K, G_RVS^ext <= 12.0, N_tr >= 10, rv_std_dev >= 100 km/s) as the population at risk; an independent random draw of 48 stars during certification finds 33/48 (69%, 95% CI 55-80%; 33/35 for template vsini <= 15 km/s) carry > 5 sigma false Ca II lines that drop below half depth at constant velocity, implying ~21,000 (17,000-24,000) unflagged hot stars with narrow false Ca II lines. Certified at S . E2 . [INFRA] by Claude Opus 5.6 (xhigh) R1-R2 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA (23/23 tamper PASS, 14/14 bit-exact cold replay; LAMOST rv_std_dev cutoff table explicitly outside certified scope; mandatory ERRATUM_2027-01-02.md published beside unmodified bundle_p2_v2)."
claim_type: detection
status: confirmed
known_host: true
kind: spectroscopic-artifact
uat:
  - "Astronomical instrumentation"
  - "Spectroscopy"
  - "Catalogs"
  - "Hot stars"
  - "White dwarf stars"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gaia-dr4-rvs-phantom-template-lines"
coords:
  ra_deg: 55.176798
  dec_deg: 12.948115
identifiers:
  - "Gaia DR4 RvsMeanSpectrum"
  - "Gaia DR4 37694252195132544"
  - "Gaia DR4 4646535078125821568"
  - "WD 0310-688"
  - "van Maanen 2"
images:
  figure: findings/assets/gaia-dr4-rvs-phantom-template-lines/fig1_epoch_restack_and_species_switch.webp
  crosshair: false
  scale_label: "ESA Gaia DR4 RvsMeanSpectrum: Direct Epoch Re-Stacking Proof of Phantom Ca II & C III Template Lines"
  cutout_label: "Epoch Re-Stacking & C III Species Switch, Unflagged B-Star & Template-Matched Cliff, and All-Sky Unflagged Hot-Star Risk Census"
  cutouts:
    - src: findings/assets/gaia-dr4-rvs-phantom-template-lines/fig1_epoch_restack_and_species_switch.webp
      label: "Fig 1: Direct causal proof from frozen ESA EPOCH_SPECTRUM_RVS (vanishes at constant/shuffled v; 35,000 K WD 0310-688 C III 850.264 nm +12.8s; comb=1 creates phantoms on 6/6 faint WDs)"
    - src: findings/assets/gaia-dr4-rvs-phantom-template-lines/fig2_lamost_unflagged_bstars_and_matched_cliff.webp
      label: "Fig 2: Unflagged hot B-star hazard (invalid_radial_velocity=false): 7/7 LAMOST DR9 + constant-v de-hallucination (Paschen-14 null p=0.47) & 53-star template-matched OB cliff (p=7.87e-9)"
    - src: findings/assets/gaia-dr4-rvs-phantom-template-lines/fig3_unflagged_population_census_and_mc_sensitivity.webp
      label: "Fig 3: Panel A: 30,414 unflagged hot stars at risk (~21,000 narrow false Ca II lines from 33/48 random sample); Panel B: LAMOST rv_std_dev cutoff table (explicitly outside certified scope per ERRATUM_2027-01-02.md)"
summary_rows:
  - label: certified grade
    value: "S . E2 . [INFRA]"
    dim: "Claude Opus 5.6 R1-R2 OPUS_CERTIFIED_P2_EUREKA + ERRATUM_2027-01-02.md (max [INFRA] tier)"
  - label: direct causal proof
    value: "6/6 WDs & 7/7 B stars vanish at const v"
    dim: "Own RVs r=0.96-0.98; 35,000 K WD 0310-688 C III +12.8s; comb=1 creates phantoms in 6/6 faint WDs"
  - label: unflagged hot-star risk
    value: "30,414 at risk (~21,000 false Ca II)"
    dim: "invalid_radial_velocity=false; independent 48-star random sample: 33/48 (69%, 33/35 vsini<=15)"
  - label: template-matched cliff
    value: "MWU p = 7.87e-9 (7,750-13,500 K)"
    dim: "comb=1 +0.133 vs comb=2 +0.019 (strict Teff>=14kK p=7.8e-5); 23/23 tamper PASS"
---

## Executive Summary

- **For astronomers:** Auditing **ESA Gaia DR4** `RvsMeanSpectrum` (`gaiadr4.rvs_mean_spectrum`) and `EPOCH_SPECTRUM_RVS` products, we prove directly from frozen and live ESA transit spectra (`bundle_p2_v2/` unmodified + mandatory `ERRATUM_2027-01-02.md`) that **`combination_method = 1`** (`G_RVS^ext <= 12.0`, per-transit epoch-RV alignment prior to co-addition) suffers from classic **template alignment bias ("Einstein from noise")** whenever transit radial velocities are noise-dominated:
  1. **Direct Epoch-Spectrum Causal Proof (`Ca II` & `C III` Species Switch):** Re-stacking frozen ESA `EPOCH_SPECTRUM_RVS` transits with their own archive epoch velocities reproduces the published `RvsMeanSpectrum` (`r = 0.961-0.973` on 5 cool-template white dwarfs including `van Maanen 2` `+0.174` / `15.3 sigma`; `r = 0.967` on `35,000 K` `WD 0310-688`; `r = 0.960-0.980` on 7 LAMOST B stars). Changing **only** the velocities to a constant value or `N = 200` random shuffles completely removes the lines in **`6/6` white dwarfs (`-0.004` to `+0.016`)** and **`7/7` B stars (`-0.023` to `+0.023`)**. In `WD 0310-688` (`4646535078125821568`, `35,000 K` template lacking `Ca II`), the same mechanism imprints a **`+12.8 sigma` (`+0.2305`) phantom `C III 850.264 nm` line** that vanishes at constant velocity (`+0.0071`). Applying the `comb = 1` recipe to `6/6` clean faint `comb = 2` white dwarfs immediately generates `+0.110` to `+0.209` phantom `Ca II` lines.
  2. **Failure of `invalid_radial_velocity` in Hot Stars (`30,414` Population at Risk; `~21,000` Affected):** Gaia DPAC (`arXiv:2612.05093` Sec 5.4 & Appendix G) warned that noisy epoch velocities can misalign combinations and blur resolution, stating that `invalid_radial_velocity` identifies affected cases. We show that (a) the artifact is **sharp false absorption lines copied from the template**, not merely blur, and (b) while ESA flags `12/12` white dwarfs (`invalid_radial_velocity = true`), **all `7/7` LAMOST phantom B stars and all `20/20` `comb = 1` OB cliff stars are published unflagged (`invalid_radial_velocity = false`, `rv_invalid_reason = 0`)**. Across the template-matched (`7,750-13,500 K`) 53-star OB cliff, `comb = 1` (`med +0.1334`) separates from `comb = 2` (`med +0.0191`) at `MWU p = 7.87e-9` (`p = 7.8e-5` under strict `Teff_ESPHS >= 14,000 K` matching). Live untruncated all-sky counts identify **`30,414` unflagged (`80.8%`) hot stars** (`Teff_ESPHS >= 10,000 K`, `G_RVS^ext <= 12.0`, `N_tr >= 10`, `rv_std_dev >= 100 km/s`) as the population at risk. An independent live random draw of `48` stars from those exact `30,414` (`OPUS56_AUDIT_R2.md` Sec 4.3 & Appendix) finds **`33/48` (`69%`, 95% CI `55-80%`; `33/35` for template `vsini <= 15 km/s` vs `0/13` for `vsini >= 80 km/s`)** carry `> 5 sigma` false `Ca II` lines that drop below half depth at constant velocity (median `+0.13 -> +0.014`), implying **~21,000 (`17,000-24,000`) unflagged hot stars** carry narrow false `Ca II` lines in Gaia DR4.
  3. **Independent Ground-Based Verification & User Remedy:** Ground-based `LAMOST DR9` FITS confirm the `Ca II` excess in `7/7` unflagged B stars (`Wilcoxon p = 0.0078`) while `Paschen-14` (`p = 0.47`) and a `0.33 nm` blueward control (`p = 0.23`) are null. Following Gaia DPAC's epoch-recombination remedy (`2612.05093` Appendix G), users analyzing `RvsMeanSpectrum` lines in bright (`G_RVS^ext <= 12`) hot/line-poor stars with large `rv_std_dev` should re-stack `EPOCH_SPECTRUM_RVS` at constant velocity to test whether narrow lines survive.
- **Plain-language summary:** When ESA's Gaia DR4 pipeline combines dozens of noisy infrared spectra of bright hot stars or white dwarfs (`combination_method = 1`), shifting each noisy snapshot to align with a reference star template causes random noise peaks to line up right where the template has absorption lines - creating fake calcium (`Ca II`) or carbon (`C III`, `12.8 sigma`) lines out of pure noise ("Einstein from noise"). Re-stacking Gaia's own raw transit spectra without those noisy shifts makes the fake lines completely disappear. Crucially, while Gaia flags white dwarfs as invalid, roughly `21,000` hot stars (out of `30,414` unflagged stars at risk) carry these fake calcium lines with no warning flag in the published archive.

## Summary of Certified Evidence (`bundle_p2_v2` + `ERRATUM_2027-01-02.md`)

| Test / Sample | Archive `RvsMeanSpectrum` | Constant-Velocity Epoch Re-Stack | Result |
|---|---|---|---|
| 5 cool-tpl `comb=1` WDs (`Ca II`, incl. van Maanen 2) | `+0.061` to `+0.174` (`15.3s`) | `-0.004` to `+0.016` (vanishes `5/5`) | Rebuilt `r = 0.961-0.973` |
| `WD 0310-688` (`35,000 K`, `C III 850.264 nm`) | **`+0.2305` (`+12.8s`)**; `Ca II -0.003` | **`+0.0071`** (shuffles `+0.005 +/- 0.023`) | Template species switch |
| 6 faint `comb=2` WDs (clean -> `comb=1` applied) | Mean `0.000` (clean) | `+0.110` to `+0.209` created (`6/6`) | Direct synthetic reproduction |
| 7 unflagged B stars (`inv_rv=false`, LAMOST DR9) | `+0.088` to `+0.192` | `-0.023` to `+0.023` (vanishes `7/7`) | LAMOST `7/7` (`p=0.0078`), Pa14 null |
| 48 random unflagged hot stars (Opus R2 live draw) | **`33/48` (`69%`) `> 5s` `Ca II`** | **`33/33` drop below half (`+0.13 -> +0.014`)** | `~21,000` (`17k-24k`) affected |

## Scope Boundaries, DPAC Credits & Offline Reproducibility

- **Certified Scope Boundary:** Per `OPUS56_AUDIT_R2.md` Line 1 and `ERRATUM_2027-01-02.md` Sec 6.3, the LAMOST `rv_std_dev` cutoff table (`t6_lamost_ob_rv_mitigation_tradeoff.csv` / Fig 3B) is explicitly **outside the certified scope** pending full source-query provenance. The earlier `GSP-Spec` `G_RVS = 12.0` discontinuity hypothesis was dropped after R1 showed ESA `flags_gspspec` (`vbroadTGM = 9`) and true RV variables dominate that step.
- **Prior Work & DPAC Credits:** Gaia Collaboration / DPAC CU6 (`arXiv:2612.05093` Sec 5.3, 5.4, 6.1.2 & Appendix G; `2612.04042`; `2612.06191`; `2612.03724`); template alignment bias / "Einstein from noise" (Shatsky et al. 2009; Henderson 2013); LAMOST DR9; white dwarf literature (`van Maanen 2` `arXiv:2607.06357`, `BPM 6502` `arXiv:0711.1526`).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v2/` + `ERRATUM_2027-01-02.md` + verbatim R1-R2 audits):** [10.5281/zenodo.25887726](https://doi.org/10.5281/zenodo.25887726)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` `6fe101f212fa548200e0dd1d829e0d715ac82790dcbf81a11cc72dbb660d3fa7`):** [https://github.com/Belzedar94/gaia-dr4-rvs-phantom-template-lines/releases/tag/v1.0.0](https://github.com/Belzedar94/gaia-dr4-rvs-phantom-template-lines/releases/tag/v1.0.0)
