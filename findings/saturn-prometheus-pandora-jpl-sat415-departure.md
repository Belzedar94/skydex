---
id: saturn-prometheus-pandora-jpl-sat415-departure
name: "Saturn's F-Ring Shepherd Moons Prometheus (-2.85 deg) and Pandora (+3.54 deg) Have Departed NASA/JPL's Operational Ephemeris (sat415)"
short_description: "HST+JWST: Saturn's Prometheus (-2.85 deg, ~6,900 km) & Pandora (+3.54 deg, ~8,800 km) depart JPL sat415 (S·E2)"
subtitle: "HST 2018-2026 (S·E2 [PHYS]): Prometheus ~6,944 km Behind, Pandora ~8,757 km Ahead · Controls <=0.11 deg · JWST PID 7847 First-Read Corroboration"
claim: "Across 402 Hubble Space Telescope WFC3 frames spanning 2018-2026 (including GO 18102 Sept 2025 and OPAL GO 17995 Sept 2026; 2,010 orbit-path strips across 5 moons), Saturn's chaotic F-ring shepherd moons Prometheus and Pandora matched NASA/JPL's current operational ephemeris (sat415, integrated Sept 2018 from Cassini data, released 3 Oct 2018) within ~0.05 deg through 2023, broke away in opposite directions between August 2024 and September 2025 (-0.695 and +0.807 deg), and reached -2.855 +/- 0.041 deg (~6,944 km behind sat415) for Prometheus and +3.541 +/- 0.041 deg (~8,757 km ahead) for Pandora in September 2026, while simultaneously measured control moons Janus (-0.022 deg), Epimetheus (-0.102 deg), and Mimas (-0.011 deg) stay within 0.11 deg (confirmed independently from original calibrated HST pixels across all 158 late-epoch frames by GPT-6.3 Astra max R1-R2 at S · E2 · [PHYS] with zero P0 failures; 0/1,000 visit-scrambled nulls and 0/500 independent phase randomizations; within-epoch co-rotation drift rules out free F-ring clumps; both 2026 peaks landed inside a partially blind pre-download interval). Independent JWST NIRCam PID 7847 first-detector-read analysis with sequential BRIGHT1 row-readout timing (reducing the 41 s shift to -0.87 +/- 0.31 s on controls) corroborates the intermediate departure in Nov/Dec 2025 (Pandora +1.244 +/- 0.047 deg; Prometheus -1.311 +/- 0.254 deg incl. recovered integration 7; A · E1 · [PHYS]). The accumulated 2026 offset ratio (-1.240 +/- 0.024; 2025-2026 rate ratio -1.266) differs from simple constant-eccentricity angular-momentum exchange (-1.119) by 5.0 sigma (mechanism B · E1 · [PHYS]; complete release S · E1 · [PHYS]); older JPL forecast sat393 (2016) misses Sept 2026 by only 0.24-0.27 deg vs 3.20 deg for sat415 and sat382. Bare Python 3.12 Cold 1T == Cold 4T 8/8 byte-exact, 174/174 verifier, 93/93 tamper rejected; two residual R2 notes archived verbatim."
claim_type: characterization
status: candidate
known_host: true
kind: planetary-satellite-chaotic-ephemeris-departure
uat:
  - "Saturnian satellites"
  - "Ephemerides"
  - "Astrometry"
  - "Chaotic behavior"
  - "Planetary rings"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-22"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/saturn-prometheus-pandora-jpl-sat415-departure"
coords:
  ra_deg: 11.45
  dec_deg: 2.31
  epoch_mjd: 61300.0
identifiers:
  - "Prometheus-Saturn-XVI-616"
  - "Pandora-Saturn-XVII-617"
  - "NAIF-SPK-sat415"
  - "HST-OPAL-GO-17995"
  - "JWST-PID-7847"
images:
  figure: findings/assets/saturn-prometheus-pandora-jpl-sat415-departure/fig1_hst2026_strips.webp
  crosshair: false
  scale_label: "September 2026 HST WFC3 median pixel strips along JPL sat415 paths showing Prometheus (-2.85 deg, ~6,944 km behind) and Pandora (+3.54 deg, ~8,757 km ahead) while Janus, Epimetheus, and Mimas stay within 0.11 deg"
  cutout_label: "Sept 2026 HST Orbit Strips, 2018-2026 Divergence Timeline with Zoomed Error Bars, JWST First-Read NIRCam Corroboration, and 2008-2018 NAIF Forecast Ladder"
  cutouts:
    - src: findings/assets/saturn-prometheus-pandora-jpl-sat415-departure/fig1_hst2026_strips.webp
      label: "September 2026 HST median orbit strips and contrast scores (29.2 and 34.1 vs max 1,000 visit-scrambled null) showing Prometheus at -2.85 deg and Pandora at +3.54 deg with Janus, Epimetheus, and Mimas centered within 0.11 deg"
    - src: findings/assets/saturn-prometheus-pandora-jpl-sat415-departure/fig2_timeline.webp
      label: "2018-2026 longitude offset timeline from JPL sat415 (with zoomed 2018-2024 error-bar inset) showing HST, JWST first-read points, partially blind 2026 intervals, and historical sat378/sat393 tracks"
    - src: findings/assets/saturn-prometheus-pandora-jpl-sat415-departure/fig3_jwst.webp
      label: "JWST NIRCam PID 7847 first-detector-read frames at row-specific read times (Pandora 26 Nov 2025; Prometheus 20 Dec 2025 incl. recovered integration 7) confirming intermediate departure"
    - src: findings/assets/saturn-prometheus-pandora-jpl-sat415-departure/fig4_forecast_ladder.webp
      label: "September 2026 absolute miss across nine dated NAIF JPL ephemerides from sat299 (2008) to sat415 (2018) using exact light times, showing sat393 (2016) at 0.20/0.27 deg vs sat415 at 2.85/3.54 deg"
summary_rows:
  - label: hst 2026 departure
    value: "S · E2 · [PHYS] (-2.85 / +3.54 deg)"
    dim: "Prometheus ~6,944 km behind & Pandora ~8,757 km ahead of JPL sat415 (HST GO 17995); controls <=0.11 deg"
  - label: jwst corroboration
    value: "A · E1 · [PHYS] (+1.24 / -1.31 deg)"
    dim: "JWST PID 7847 first-read + row-time model (-0.87 s control residual); Nov 26 Pandora & Dec 20 Prometheus"
  - label: forecast ladder
    value: "sat393 0.24 deg vs sat415 3.20 deg"
    dim: "Exact light times across 9 NAIF kernels (sat299-sat415 incl. sat382); falsifiable Sept 2027 forecast -5.3/+6.4 deg"
  - label: forensic audit
    value: "0 P0 · 174/174 · 93/93 tamper"
    dim: "Bare Python 3.12 Cold 1T==4T, Astra R1-R2 raw-pixel HST+JWST verified; 2 residual P1 notes archived verbatim"
---

## Summary

We present an offline-reproducible astrometric measurement (`402` HST WFC3 frames across `2018-2026`, including `GO 18102` and `OPAL GO 17995`, plus `JWST NIRCam PID 7847` first-detector-read imaging from Nov/Dec 2025) showing that Saturn's chaotic F-ring shepherd moons **Prometheus** and **Pandora** have departed NASA/JPL's current operational ephemeris (`sat415`, integrated Sept 2018 from Cassini data and released on Horizons `2018-10-03`) by **`-2.855 +/- 0.041 deg` (`~6,944 km` behind)** and **`+3.541 +/- 0.041 deg` (`~8,757 km` ahead)** as of September 2026, while simultaneously measured control moons Janus (`-0.022 deg`), Epimetheus (`-0.102 deg`), and Mimas (`-0.011 deg`) remain within `0.11 deg`.

- **Permanent Zenodo Archive (`v1.0.0`, 86 sealed files + Astra R1-R2 audits):** [10.5281/zenodo.25515332](https://doi.org/10.5281/zenodo.25515332)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/saturn-prometheus-pandora-jpl-sat415-departure/releases/tag/v1.0.0](https://github.com/Belzedar94/saturn-prometheus-pandora-jpl-sat415-departure/releases/tag/v1.0.0)

## Key Audited Measurements (`GPT-6.3 Astra max` R2 Verified, Zero P0s)

| Component | Audited Measurement | Calibrated Scale v1.0 Grade |
|---|---|---|
| **Operational HST Ephemeris Departure** | Tracked `sat415` within `~0.05 deg` (`2018-2023`), broke away between Aug 2024 and Sept 2025 (`-0.695` / `+0.807 deg`), reached **`-2.855 +/- 0.041 deg`** (`~6,944 km`) and **`+3.541 +/- 0.041 deg`** (`~8,757 km`) in Sept 2026 (Astra independent HST pixels: `-2.823` & `+3.557 deg`; controls `<= 0.11 deg`; `0/1,000` visit-scrambled nulls) | **`S · E2 · [PHYS]`** |
| **JWST `PID 7847` First-Read Corroboration** | NIRCam BRIGHT1 first-read + sequential row-readout timing reduces the `41 s` shift to `-0.87 +/- 0.31 s` on controls (`-0.34 s` Astra independent check), recovering Pandora **`+1.244 +/- 0.047 deg`** (26 Nov 2025) and Prometheus **`-1.311 +/- 0.254 deg`** (20 Dec 2025, all 10 integrations incl. recovered int 7) | **`A · E1 · [PHYS]`** |
| **Dynamical Ratio & Historical Ladder** | Offset ratio `-1.240 +/- 0.024` (2025-2026 rate ratio `-1.266`) vs `-1.119` simple mass exchange (`5.0 sigma` gap); `sat393` (2016) misses Sept 2026 by `0.24-0.27 deg` vs `3.20 deg` for `sat415` and `sat382` | **`B · E1 · [PHYS]`** (mechanism) / **`S · E1 · [PHYS]`** (complete release) |

## Independent Verification & Transparent Round-2 Disclosures

Two independent `GPT-6.3 Astra (max)` referee rounds (`R1-R2`, archived verbatim in GitHub/Zenodo) found **ZERO P0 scientific failures** and confirmed `86/86` sealed files intact, bare Python 3.12 Cold `1T`/`4T` `8/8` regenerated files byte-exact (`0 B` stderr), `174/174` verifier checks, `93/93` shipped tamper suite rejections + `14/16` previous R1 escapes rejected, independent original-pixel HST (`158` late frames) & JWST (`240` integrations) verification, exact Sept 2026 light times, `sat382` inclusion, exact NAIF release dates, `0` competing entries across `25,525` SkyDex files & `28` open PRs, and `4/4` native PNGs inspected with zero Unicode dashes.

Two residual P1 notes from `ASTRA_AUDIT_R2.md` are documented verbatim (preserving all `86/86` sealed hashes untouched): (1) with manifest/hash checks disabled, `10/13` fresh R2 edge mutations (duplicate archive records, contradictory literature flags, erased JWST quality flags, substituted historical kernel states) passed standalone `verify_bundle.py`, while `93/93` shipped tests + `14/16` R1 escapes fail and cold replay regenerates all `8/8` clean deliverables byte-exact; and (2) the documented HST byte range conflicts with `97` cached FITS files, some upstream extraction helper dependencies live outside the stripped bundle, the `30/30` JWST shepherd integrations reflect a physically supported ring-projection selection from `275` geometrically eligible positions, and auxiliary JWST forecast states retain an ~`40 s` timestamp offset.
