---
id: roman-wfi-transients-1042-hendrik
name: "Roman WFI 1042 transient S03 + 2"
batch_count: 3
short_description: "New point source next to a small galaxy plus two more changing sources in Roman data"
claim: "Candidates: three uncatalogued transients in public Roman WFI programme 1042 data (2026-10-24 to 2026-12-06): S03 (lead, RA 268.016941 Dec +64.704163), a new point source ~1 arcsec south of a small galaxy, absent on 8 visit days 2026-10-24 to 11-30 and present on 2026-12-06 at F062 23.3 AB in 3 filters and 4 pointings; S02, a brightening and fading galaxy nucleus; T05, a source fading monotonically by 4.4 µJy in F062. No spectra; types not determined."
claim_type: new discovery
status: candidate
kind: transient-candidates
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutout: findings/assets/roman-wfi-transients-1042-hendrik/S03_f062_diff.webp
  cutouts:
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S03_f062_before.webp
    label: "S03 (lead) · F062 · 2026-11-18 + 12-01 · nothing"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S03_f062_after.webp
    label: "S03 (lead) · F062 · 2026-12-06 · new"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S03_f062_diff.webp
    label: "S03 (lead) · F062 · difference"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S02_f062_before.webp
    label: "S02 · F062 · 2026-10-27 · before"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S02_f062_after.webp
    label: "S02 · F062 · 2026-11-11 · nucleus brighter"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/S02_f062_diff.webp
    label: "S02 · F062 · difference"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/T05_f062_before.webp
    label: "T05 · F062 · 2026-10-27 · bright"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/T05_f062_after.webp
    label: "T05 · F062 · 2026-11-11 · fainter"
  - src: findings/assets/roman-wfi-transients-1042-hendrik/T05_f062_diff.webp
    label: "T05 · F062 · difference (negative = faded)"
  cutout_label: "Roman WFI L2 stamps, F062, North up, East left; red circle = candidate position"
  fov_arcsec: 8.8
  survey: auto
  blink_surveys: []
  scale_label: "8.8\" across"
coords:
  ra_deg: 268.016941
  dec_deg: 64.704163
  epoch_mjd: 61380.6
identifiers:
  - "Roman-1042-S03"
  - "Roman-1042-S02"
  - "Roman-1042-T05"
summary_rows:
  - label: lead S03
    value: "RA 268.016941 · Dec +64.704163"
    dim: "~1″ S of a small galaxy · quiet 10-24 … 11-30 (|S/N| < 1.1) · new 12-06: F062 23.27, F146 23.63, F184 23.89 AB · F062 S/N 27.9"
  - label: S02
    value: "RA 268.073011 · Dec +64.907838"
    dim: "nucleus of a compact galaxy · rise from ~10-31, max ~11-15/18 (F062 +2.94 µJy, 22.73 AB), fading to 12-06"
  - label: T05
    value: "RA 268.760002 · Dec +64.783428"
    dim: "end of an elongated galaxy · F062 fading monotonically 10-24 → 12-06 (−4.4 µJy)"
  - label: search
    value: "648 slots · 2160 cal files · 9 days"
    dim: "14 h null test → 0 candidates · injection 97–99 % to 24.5 mag"
  - label: not new
    value: "1042 S01 = Skydex roman-wfi-transients-hendrik F"
    dim: "independent rediscovery by a second pipeline; not claimed again"
  - label: not done
    value: "no spectra, one epoch for S03"
    dim: "SN vs. TDE vs. AGN flare not separated"
viewer_data:
  export_pill: "Roman WFI 1042 · F062 difference light curves of S03, S02, T05, 2026-10-24 to 2026-12-06"
  plot:
    mode: timeseries
    x_label: "Days since 2026-10-24 00:00 UTC"
    y_label: "F062 difference flux vs. reference epochs (µJy, ± 1σ)"
    x_min: -1
    x_max: 45
    y_min: -5
    y_max: 3.5
    y_ref: 0
    legend_pos: bottom-left
    annotations:
    - x: 43.6
      y: 2.2
      text: "S03 new 12-06"
      align: right
      color: '#dc2626'
    series:
    - label: "S03 (lead)"
      color: '#dc2626'
      style: line+points
      points: [[0.088, 0.082, 0.115],  [3.29, 0.009, 0.078],  [8.004, -0.082, 0.134],  [13.401, -0.049, 0.056],  [18.979, 0.088, 0.076],  [22.458, 0.0, 0.097],  [25.887, 0.018, 0.059],  [37.998, -0.043, 0.068],  [38.001, 0.059, 0.13],  [43.632, 1.791, 0.059]]
    - label: "S02 nucleus"
      color: '#2563eb'
      style: line+points
      points: [[0.088, -0.319, 0.236],  [3.289, 0.0, 0.133],  [8.004, 0.319, 0.242],  [13.4, 1.245, 0.097],  [18.979, 2.241, 0.13],  [22.461, 2.778, 0.209],  [25.887, 2.942, 0.106],  [37.998, 1.988, 0.114],  [38.001, 1.84, 0.203],  [43.632, 1.412, 0.104]]
    - label: "T05 fading"
      color: '#059669'
      style: line+points
      points: [[0.087, 0.374, 0.124],  [3.291, 0.0, 0.105],  [8.002, -0.741, 0.131],  [13.401, -1.893, 0.071],  [18.98, -3.146, 0.095],  [22.459, -3.267, 0.119],  [25.885, -3.378, 0.117],  [38.001, -4.12, 0.114],  [43.634, -4.426, 0.139]]
reproduce:
  command: "python3 findings/code/roman-wfi-transients-1042-hendrik/build_tables.py"
  files:
    - path: findings/code/roman-wfi-transients-1042-hendrik/catalog.csv
      label: "S03, S02, T05: positions, filters, change, confidence"
    - path: findings/code/roman-wfi-transients-1042-hendrik/lightcurves_1042_f062.csv
      label: "Per-day F062 difference flux with errors (the plotted points)"
    - path: findings/code/roman-wfi-transients-1042-hendrik/build_tables.py
      label: "Rebuilds catalogue, light curves and plot points from raw_results/ (stdlib, offline)"
    - path: findings/code/roman-wfi-transients-1042-hendrik/README.md
      label: "Reproduction notes, pipeline order, what is missing"
    - path: findings/code/roman-wfi-transients-1042-hendrik/tools_new_fields/diffpipe.py
      label: "Difference-imaging pipeline incl. fake injection"
    - path: findings/code/roman-wfi-transients-1042-hendrik/tools_new_fields/nf_group.py
      label: "Clustering, 14 h null test, completeness"
    - path: findings/code/roman-wfi-transients-1042-hendrik/raw_results/new_fields_result.json
      label: "Candidates and rejected clusters (German notes)"
    - path: findings/code/roman-wfi-transients-1042-hendrik/known_checks/tns_new_fields.json
      label: "TNS 1′ cones for the candidates incl. SN 2011fe canary"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L2 *_cal.asdf images of programme 1042, 2026-10-24 to 2026-12-06."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programme 1042)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-2 calibrated exposures, as of 2026-12-10"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-11"
  sources:
    - "TNS 1′ cones for S02, S03, T05 (2026-12-11 00:36 UTC; canary SN 2011fe returned)"
    - "Skydex findings/*.md within 1′ (repo state 2026-12-10)"
    - "scripts/check_finding.py on 2026-12-11 (SIMBAD, NED, Gaia, VSX, ALeRCE/ZTF, NASA Exoplanet Archive) for the lead S03"
  result: "S02, S03, T05: 0 TNS objects within 1′, no Skydex entry within 1′. S01 of the same search coincides (0.09″) with candidate F of Skydex roman-wfi-transients-hendrik and is not claimed here. SIMBAD/NED/VSX/ZTF were not checked one by one for S02 and T05."
reported_to: "not yet"
---

## Evidence
All three come from one difference-imaging search over Roman programme 1042 (all 648 slots = pointing × filter × detector, 2160 cal files, 9 visit days 2026-10-24 to 12-06, filters F062, F146, F184). Each candidate was seen at the same sky position on 4 different detector positions, in all exposures covering it, without DQ pixels nearby, away from bright stars, and point-like in all three filters.
- **Lead S03:** 8 reference epochs 10-24 to 11-30 give |S/N| < 1.1 in F062; on 12-06 the source is at S/N 27.9 in F062 and present in F146 and F184 too, in all 4 pointings.
- **Null test:** 2026-11-06 02 h vs. 16 h (14 h apart) through the same chain and the same vetting: **0 candidates**.
- **Injection:** artificial point sources (empirical PSF, 20.5–26.5 mag) inserted into the raw images before alignment on 6 of 18 detectors: recovered **97–99 % to 24.5 mag**, 91 % at 24.5–25.0, 64 % at 25.0–25.5, 15 % at 25.5–26.0 (≥ 2 exposures).
- **Independent rediscovery:** the same search found S01 (268.437716 +64.894932), 0.09″ from candidate F of Skydex `roman-wfi-transients-hendrik`, with consistent fluxes (F062 +4.19 µJy, 22.35 AB, on 12-06). It was found blind by a different code and is **not claimed again** here; it shows that the pipeline works.

## Measured
Difference flux relative to each slot's reference epochs, r = 3 px aperture, 4 exposures unless noted. The graph shows the F062 values averaged per visit day (`lightcurves_1042_f062.csv`); the zero level is set by the reference epochs of each slot, so for S02 and T05 the values before 11-06 scatter around 0 by ± 0.3–0.7 µJy.

| ID | RA, Dec (deg) | Change | Key numbers |
|---|---|---|---|
| **S03 (lead)** | 268.016941, +64.704163 | new point source ~1″ south of a small galaxy | nothing 10-24 to 11-30; 12-06: F062 +1.79 ± 0.11 µJy (23.27 AB), F146 +1.28 ± 0.11 (23.63), F184 +1.01 ± 0.36 (23.89); F062 S/N 27.9 |
| **S02** | 268.073011, +64.907838 | nucleus of a compact galaxy brightened | rise from ~10-31, maximum ~11-15/18, fading to 12-06; F062 +2.94 ± 0.20 µJy (22.73 AB) on 11-18; F146 +2.96 ± 0.25 (22.72), F184 +2.20 ± 0.48 (23.04) on 11-11; F062 S/N 8.8 → 19.8 → 9.6 (11-06 … 12-06) |
| **T05** | 268.760002, +64.783428 | point source at the end of an elongated galaxy, fading | F062 falls monotonically 10-24 → 12-06; −3.15 ± 0.34 µJy (change ≙ 22.66 AB) between 10-27 and 11-11 (2 exposures each), −4.4 µJy by 12-06 (single exposure); F146/F184 no clear trend |

Limits of the search (median, 1.06 deg² with ≥ 2 epochs): no further change brighter than ≈ 24.2 (F062), 24.7 (F146), 23.2 (F184) mag at S/N 12.

## Inferred
- **S03:** probably a young supernova next to a small galaxy (one epoch only).
- **S02:** a nuclear transient: supernova close to the nucleus, TDE or AGN flare; three filters and 44 days do not separate these.
- **T05:** a supernova past maximum before 10-24, or a variable nucleus.

## Confidence
Judgment calls, not computed probabilities. **S03:** medium-high (one epoch, but 3 filters × 4 pointings on 4 detectors). **S02:** high that the nucleus varied, nature open. **T05:** high that the fade is real (F062), nature open; F146/F184 show no clear trend. No host redshifts are known, so no luminosities are derived.

## Left out
- **S01** = candidate F of `roman-wfi-transients-hendrik` (0.09″): rediscovery only, not claimed.
- **S08** (268.438648 +64.658151), unconfirmed (one filter, one epoch), the other single-filter/single-epoch hits, 21 clusters inconsistent between pointings (detector artefacts) and 17 subtraction residuals: rejected (`raw_results/new_fields_vet_all.txt`).
- Raw clusters below S/N 12 were not vetted individually; halos of bright stars were excluded.
- The nuclear outburst 1043_42467 from a separate search is its own finding, `roman-wfi-blazar-1043-hendrik`.

## Open questions
- Further Roman visits of 1042: is S03 rising like a supernova; do S02 and T05 keep fading?
- Spectra of S03 and S02 (and host redshifts) would settle their types.

## Reproduce
`findings/code/roman-wfi-transients-1042-hendrik/README.md` lists files and pipeline order. `build_tables.py` rebuilds the catalogue, the per-day light curves and the plot points offline from `raw_results/` (original result files, German notes). The pipeline (`tools_new_fields/`) reads the public cal files by HTTPS range request from `stpubdata.s3.amazonaws.com`.

## Corrections
- 2026-12-11: first posting (split off from `roman-wfi-blazar-1043-hendrik`).
