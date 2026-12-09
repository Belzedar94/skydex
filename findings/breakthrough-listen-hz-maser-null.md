---
id: breakthrough-listen-hz-maser-null
name: Breakthrough Listen Radio-Maser Null (24 GBT/Parkes Files, 6 HZ Hosts) + Pointing-Offset Errata
batch_count: 6
short_description: 24 Breakthrough Listen GBT/Parkes files set 14–109 mJy maser nulls & expose GJ 1002/Proxima pointing bugs
subtitle: 24 MD5-verified GBT/Parkes files (73 scan-line spectra) · 2.9–46 kHz boxcar search · first-principles maser exclusion
claim: Direct 2.9–46 kHz boxcar reduction of 24 MD5-verified Breakthrough Listen GBT/Parkes files (73 scan-line spectra, filling
  turboSETI's ≥5 kHz thermal-width blind spot) yields zero planetary OH or CH₃OH masers across 6 HZ hosts (5σ = 14–41 mJy
  OH, 24–109 mJy CH₃OH, 850 mJy Proxima MMB), exposes critical archive pointing-offset bugs for GJ 1002 (24.6′) and Proxima
  OH (40.7′–1.36°), and proves planetary biogenic masers are physically excluded (|τ|_max ≤ 4.8 vs ≥24–30 required).
claim_type: null-result
status: candidate
kind: radio-maser-null-result
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-08'
viewer: data-plot
identifiers:
- 'BL GBT/Parkes: TRAPPIST-1'
- 'BL GBT: LHS 1140'
- 'BL GBT: Ross 128'
- 'BL GBT: GJ 273'
- 'BL GBT: Barnard''s Star'
- 'BL GBT: GJ 1002'
- 'Parkes MMB: Proxima Cen'
summary_rows:
- label: radio data
  value: 24 BL files (4.0 GB, 73 spectra)
  dim: 22 GBT + 2 Parkes · 2.86 kHz · MD5-verified
- label: OH 1665–1720
  value: 5σ = 14–41 mJy (11.4 kHz)
  dim: L_iso < 1.1×10¹¹ – 8.6×10¹² W · 0 detections
- label: CH₃OH 6.7 GHz
  value: 5σ = 24–109 mJy (GBT)
  dim: 'Proxima Parkes MMB: < 850 mJy (0 hits in 30′)'
- label: archive bugs
  value: GJ 1002 24.6′ · Proxima 40.7′–1.36°
  dim: beam gain ~10⁻¹³–10⁻¹⁶ (all public OH scans off-target)
- label: physics proof
  value: '|τ|_max ≤ 4.8 vs ≥ 24–30 needed'
  dim: collisional quench P_crit ≈ 10⁻¹⁴–10⁻¹¹ bar (exosphere)
viewer_data:
  export_pill: 24 BL files · 14–109 mJy 5σ nulls · GJ 1002 & Proxima pointing bugs found
  plot:
    mode: scatter
    x_label: Host Star Distance d (pc)
    y_label: log10(5σ Isotropic Maser Luminosity Limit [W])
    x_min: 0.5
    x_max: 16.5
    y_min: 10.6
    y_max: 14.0
    legend_pos: bottom-right
    annotations:
    - x: 1.3
      y: 11.82
      text: Proxima (MMB)
      align: left
      color: '#7c3aed'
    - x: 1.83
      y: 10.82
      text: Barnard's
      align: left
      color: '#475569'
    - x: 3.37
      y: 11.12
      text: Ross 128
      align: center
      color: '#475569'
    - x: 5.92
      y: 11.62
      text: GJ 273
      align: center
      color: '#475569'
    - x: 12.43
      y: 13.72
      text: TRAPPIST-1
      align: center
      color: '#475569'
    - x: 14.99
      y: 13.06
      text: LHS 1140
      align: right
      color: '#475569'
    - x: 8.5
      y: 13.82
      text: All limits require |τ| ≥ 24–30 (physics cap |τ|_max ≤ 4.8)
      align: center
      color: '#dc2626'
    series:
    - label: OH 1665 / 1667 / 1720 MHz (GBT, 11.4 kHz)
      color: '#0f766e'
      style: points
      points:
      - - 1.827
        - 11.056
      - - 1.827
        - 11.078
      - - 1.827
        - 11.084
      - - 3.375
        - 11.325
      - - 3.375
        - 11.325
      - - 3.375
        - 11.326
      - - 5.922
        - 11.829
      - - 5.922
        - 11.834
      - - 5.922
        - 11.851
      - - 12.43
        - 12.822
      - - 12.43
        - 12.827
      - - 12.43
        - 12.934
      - - 14.986
        - 12.767
      - - 14.986
        - 12.768
      - - 14.986
        - 12.775
    - label: OH 1612 MHz (GBT, 11.4 kHz; RFI-elevated)
      color: '#d97706'
      style: points
      points:
      - - 1.827
        - 11.35
      - - 3.375
        - 11.449
      - - 5.922
        - 11.928
      - - 12.43
        - 13.54
      - - 14.986
        - 12.813
    - label: CH₃OH 6668 MHz (GBT + Proxima Parkes MMB)
      color: '#7c3aed'
      style: points
      points:
      - - 1.301
        - 11.625
      - - 12.43
        - 13.361
      - - 14.986
        - 12.867
reproduce:
  command: python3 findings/code/breakthrough-listen-hz-maser-null/lane19_ood_nonthermal.py all
  data_inputs: 24 public Breakthrough Listen Open Data *.gpuspec.0002 files (4.0 GB, MD5-verified), Parkes MMB / Pestalozzi+2005
    / Valdettaro+2001 VizieR maser catalogs, JPL/LAMDA molecular files, Gaia DR3 RVs, and MAST TESS/K2 light curves.
  files:
  - path: findings/code/breakthrough-listen-hz-maser-null/lane19_ood_nonthermal.py
    label: Complete BL radio-maser reduction, JPL/LAMDA maser-quench physics, TESS/K2 nightside glow & flare-tail suite
  - path: findings/code/breakthrough-listen-hz-maser-null/lane19_figures.py
    label: Diagnostic window and sensitivity-gap figure script
  - path: findings/code/breakthrough-listen-hz-maser-null/lane19_ood_nonthermal.json
    label: Complete derived radio limits (30 host-line rows), maser-physics tables, nightside & 264-flare results (208 KB)
credit:
  observed_by: Breakthrough Listen (GBT & Parkes), Parkes MMB Survey, NASA TESS/K2
  measured_by: Rhys Sullivan (with AI coding agents)
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: Breakthrough Listen Open Data Archive + Parkes MMB + TESS/K2
  release: Public BL *.gpuspec.0002 archive (queried 2026-12-08) & Green et al. 2009/2012 MMB
  usage_rules: Public Breakthrough Listen Open Data & VizieR/MAST archival products
known_check:
  date: '2026-12-09'
  sources:
  - Breakthrough Listen Open Data API (24 MD5-verified files)
  - Parkes Methanol Multibeam (MMB) Survey (VizieR CfA mirror; positive controls G9.62+0.20, G309.92+0.48)
  - Pestalozzi et al. 2005 (6.7 GHz CH₃OH catalog) & Valdettaro et al. 2001 (22 GHz H₂O catalog)
  - JPL Molecular Catalog & LAMDA database
  - Enriquez et al. 2017; Price et al. 2020; Smith et al. 2021
  - arXiv / Skydex
  result: Published BL turboSETI hit catalogs search ~Hz-wide signals and are structurally blind to ≥5 kHz thermal-width masers.
    Direct mid-res reduction sets new 14–109 mJy limits and documents two unreported public BL pointing-offset bugs (GJ 1002
    and Proxima OH).
reported_to: not yet
---
## Evidence
Standard Breakthrough Listen (BL) technosignature hit catalogs (Enriquez et al. 2017; Price et al. 2020; Smith et al. 2021) run `turboSETI` on ~Hz-wide channels, leaving a structural blind spot for natural planetary molecular masers (`≥ 5 kHz` thermal linewidth at `300 K`). Direct boxcar matched-filter reduction (`2.9–46 kHz`) of **24 MD5-verified public BL `*.gpuspec.0002` files (`4.0 GB`, `73` scan-line spectra)** across 6 nearby HZ hosts finds **zero planetary OH or CH₃OH masers** (`22` constrained target-line combinations, every empirical look-elsewhere `p ≥ 0.05`):
- **Calibration & empirical look-elsewhere nulls:** Polyphase coarse-channel passbands were removed via median templates across `±6 MHz` context bands, with measured per-channel fractional RMS matching `0.7–1.05×` the two-polarization radiometer equation (`GBT L = 10 Jy`, `C = 12 Jy`, `Parkes UWL = 33 Jy`). Every `> 4.5σ` peak was audited scan-by-scan against ON−OFF pairs and empirical context-window maxima; apparent `13.4σ` (TRAPPIST-1), `32.7σ` (Barnard's Star), and `7.0σ` (Ross 128) excesses at OH `1612 MHz` are transient GLONASS/Iridium RFI (appearing with opposite sign in OFF scans or vanishing 10 min later).
- **Two critical Breakthrough Listen public-archive pointing-offset errata:**
  1. **GJ 1002 L-band (2016, MJD 57550):** Every public BL GBT scan labeled `GJ1002` actually points at `Dec −07°07′49″` — **`24.6′` (~3 beam FWHM) north of GJ 1002** (Gaia DR3: `−07°32′46″`), giving primary-beam gain `~10⁻¹³` (zero sensitivity to GJ 1002 b/c).
  2. **Proxima Cen OH lines (Parkes 2017 & 2019):** Public `ProxCen_S` Parkes UWL files (`1600–1728 MHz`) point **`40.7′` off-target** (beam gain `~10⁻¹⁴–10⁻¹⁶`), and the 2017 `PROXCEN`/`_R`/`_S` 10-cm files point **`0.86°–1.36°` away**. No on-source Proxima OH spectrum is publicly available in the BL archive; Proxima's radio constraint rests on the Parkes Methanol Multibeam (MMB) survey at `6.7 GHz` (`0` catalog masers within `30′`, with positive controls `G9.62+0.20` and `G309.92+0.48` blindly recovered).
- **First-principles physical exclusion of biogenic planetary masers:** Using JPL/LAMDA Einstein `A` values and measured collisional pressure-broadening rates (`k ≈ 4.6–7.6 × 10⁻¹⁰ cm³ s⁻¹`), radiative inversion requires `P < P_crit ≈ 10⁻¹⁴–10⁻¹¹ bar` (`z_crit ≈ 330–840 km`, the exosphere). Even an unphysical `100%` CH₃OH exosphere with perfect inversion reaches `|τ|_max ≤ 4.8` (realistic `~10⁻⁷⁵`), whereas radio detectability requires `|τ| ≥ 24–30`.
- **Companion optical non-thermal nulls (same study):** Flare-masked TESS/K2 phase curves of 9 HZ planets show no nightside optical glow (`95%` limits `1.9×10⁹–2.9×10¹¹` planet-wide milky seas; nominal Proxima b quadratic `p = 0.002` disappears at linear `p = 0.95`, cubic `p = 0.29`, and 5th-order `p = 0.48`), and `264` high-cadence flares (`154` Proxima TESS-20s + `110` TRAPPIST-1 K2-SC) show purely thermal cooling with no dayside-visibility phase dependence (min BH `q = 0.13` across 15 tests; delayed-fluorescence yield `Y_DF < 2.7–8.3 × 10⁵`).

## Measured
5σ radio-maser flux density and isotropic luminosity limits at `11.4 kHz` (`~2 km/s` width; full multi-width tables in `lane19_ood_nonthermal.json`):

| Host (`d`, pc) | Line | Data & ON time | Beam Gain | 5σ Limit (mJy) | `L_iso` 5σ (W) | `T_b` 5σ Planet Disc (K) | Required `|τ|` | Empirical `p` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TRAPPIST-1** (`12.43`) | OH `1665/1667/1720` | GBT ON−OFF, `118–236 s` | `0.92–0.99` | `31 / 32 / 41` | `6.6–8.6 × 10¹²` | `6.7–8.1 × 10¹⁴` | `≥ 29` | `0.16–0.27` |
| **TRAPPIST-1** (`12.43`) | CH₃OH `6668` / OH `1612` | GBT ON−OFF, `118–120 s` | `0.52 / 0.86` | `109 / 164` (RFI) | `2.3 / 3.5 × 10¹³` | `1.4 / 37 × 10¹⁴` | `≥ 27–30` | `0.17 / 0.27` |
| **LHS 1140** (`14.99`) | OH `1612–1720` / CH₃OH `6668` | GBT ON, `292 s` | `0.97–1.00` | `19–21 / 24` | `5.8–7.4 × 10¹²` | `2.0–30 × 10¹³` | `≥ 25–28` | `0.14–0.55` |
| **Ross 128** (`3.37`) | OH `1612–1720` | GBT ON, `586 s` | `1.00` | `14–18` | `2.1–2.8 × 10¹¹` | `2.1–3.1 × 10¹³` | `≥ 25–26` | `0.05–0.38` |
| **GJ 273** (`5.92`) | OH `1612–1720` | GBT ON, `586 s` | `0.95` | `14–18` | `6.7–8.5 × 10¹¹` | `3.5–5.1 × 10¹³` | `≥ 26` | `0.17–0.59` |
| **Barnard's Star** (`1.83`) | OH `1665–1720` / `1612` | GBT ON−OFF, `293 s` | `1.00` | `25–27 / 49` (RFI) | `1.1–2.2 × 10¹¹` | `2.8–5.9 × 10¹³` | `≥ 25–26` | `0.21–0.90` |
| **Proxima Cen** (`1.30`) | CH₃OH `6668` | Parkes MMB catalog | survey | `850` (`2.4 kHz`) | `4.2 × 10¹¹` | `7.6 × 10¹²` | `≥ 24` | `0` hits in `30′` |
| **GJ 1002 & Proxima** | OH `1612–1720` | BL public offset scans | `~10⁻¹⁶–10⁻¹³` | unconstrained | — | — | — | pointing bug |

- **Catalog cone-searches (`30′`):** Zero hits across 10 nearby HZ hosts in Parkes MMB (5 parts), Pestalozzi et al. (2005, `6.7 GHz`), and Valdettaro et al. (2001, `22 GHz` H₂O).
- **Maser quench physics (JPL + LAMDA):** Critical densities `n_crit = 3×10⁵–3.9×10⁸ cm⁻³` (`P_crit = 10⁻¹⁴–2×10⁻¹¹ bar`); maximum limb optical depth for a pure `η = 1` layer is `|τ|_max = 4.8` (CH₃OH `6668`), `0.015` (H₂O `22235`), and `5.2` (superflare-pumped OH `1667`).

## Inferred
- **Physical exclusion:** Collisional thermalization in planetary atmospheres exceeds radiative pumping by `10¹¹–10¹⁴×` everywhere biogenic molecules survive; photochemical/diffusive loss further attenuates even a `10⁻⁵` surface methanol mixing ratio by `≥ 10⁻⁶⁸` before `330 km`. Biogenic planetary molecular masers are physically excluded, not merely below current radio sensitivity.
- **Implication for archive users:** Any prior or future search using public BL GBT `GJ1002` L-band files or Parkes `ProxCen` OH files without header-vs-Gaia pointing verification is observing empty off-source sky (`24.6′–1.36°` away).

## Confidence
**High (4.5/5 — computed radio bounds, header pointing audit & first-principles physics; minor single-epoch/atmosphere caveats).**
- **Computed:** Direct reduction of `4.0 GB` of MD5-verified raw BL spectra, radiometer-checked flux calibration, empirical context-band look-elsewhere p-values, header-vs-Gaia beam-gain audit, VizieR positive-control catalog recoveries, and JPL/LAMDA cross-checked maser rate calculations.
- **Caveats / judgment:** Individual BL scans are short (`1–10 min`) single orbital phases (irrelevant given zero physical maser gain); the `z_crit` mapping uses an extrapolated US-76 thermosphere (hotter M-dwarf thermospheres raise `z_crit` without changing `n_crit` or available column).

## Left out
- **GJ 1002 L-band & Proxima Cen Parkes OH limits:** Explicitly excluded from the constrained upper-limit table after header-coordinate verification revealed `24.6′` and `40.7′–1.36°` pointing offsets (`beam gain ~10⁻¹³–10⁻¹⁶`).
- **TRAPPIST-1 TESS 20-s (Sector 70) flare-tail test:** Zero flares detected above `SNR ≥ 8` at `Tmag = 13.9`.
- **CDS Strasbourg SIMBAD / primary VizieR:** Returned HTTP 404 during the session; ESA Gaia DR3 TAP supplied RVs and the VizieR CfA mirror supplied all maser catalogs (verified via positive controls).

## Open questions
- Will the Breakthrough Listen archive release corrected on-source L-band/UWL spectra for **GJ 1002** and **Proxima Cen** (or annotate the `24.6′` and `40.7′–1.36°` pointing offsets in the Open Data portal metadata)?
- Non-thermal planetary radio searches around nearby M-dwarf HZ hosts are better targeted at **abiotic magnetospheric electron-cyclotron maser (ECM) emission** rather than molecular masers, where magnetic field strength (not collisional quenching) sets detectability.

## Reproduce
Analysis and packaging were prepared with AI coding agents under Rhys Sullivan's direction. The full reduction/physics script (`lane19_ood_nonthermal.py`), figure generator (`lane19_figures.py`), and complete derived JSON (`lane19_ood_nonthermal.json`, `208 KB`) are attached under `findings/code/breakthrough-listen-hz-maser-null/`:
```bash
python3 findings/code/breakthrough-listen-hz-maser-null/lane19_ood_nonthermal.py all
```

## Corrections
- `2026-12-09`: Initial Skydex submission packaging the 24-file Breakthrough Listen radio-maser null, GJ 1002 and Proxima pointing-offset errata, first-principles maser-exclusion proof, and companion TESS/K2 non-thermal optical nulls.
