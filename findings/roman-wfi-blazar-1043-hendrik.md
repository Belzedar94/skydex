---
id: roman-wfi-blazar-1043-hendrik
name: "Roman WFI nuclear outburst 1043_42467 (blazar/AGN candidate)"
short_description: "Galaxy nucleus that flared in all eight Roman filters within one day"
claim: "Candidate: an uncatalogued, probably radio-loud active nucleus (blazar/AGN candidate) at RA 294.79814 Dec +46.38084 that brightened by 0.78 mag (F062) to 0.29 mag (F213) on 2026-10-27 in all 8 Roman WFI filters, bluer when brighter, with a second maximum on 2026-11-06. No spectrum; nature (blazar vs. other AGN flare vs. foreground flare) not determined."
claim_type: new discovery
status: candidate
kind: agn-variability-candidate
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutout: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_diff.webp
  cutouts:
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_before.webp
    label: "1043_42467 · F087 · 2026-10-23 · quiescent"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_after.webp
    label: "1043_42467 · F087 · 2026-10-27 · outburst (−0.55 mag)"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_diff.webp
    label: "1043_42467 · F087 · 10-27 minus 10-23 · point source on nucleus"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_before.webp
    label: "1043_42467 · F158 · 2026-10-23"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_after.webp
    label: "1043_42467 · F158 · 2026-10-27 (−0.36 mag)"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_diff.webp
    label: "1043_42467 · F158 · difference"
  cutout_label: "Roman WFI L2 stamps, North up, East left; red circle = candidate position (before | after | difference)"
  fov_arcsec: 9
  survey: auto
  blink_surveys: []
  scale_label: "9\" across"
coords:
  ra_deg: 294.79814
  dec_deg: 46.38084
  epoch_mjd: 61340.22
identifiers:
  - "Roman-1043-42467"
  - "AllWISE J193911.58+462251.7 (0.9\" from lead)"
  - "NVSS J193911+462251 (4.4\" from lead)"
summary_rows:
  - label: position
    value: "RA 294.79814 · Dec +46.38084"
    dim: "nucleus of a compact galaxy · b = +13° · quiescent nuclear F087 20.4 / F158 19.2 AB (r = 0.4″)"
  - label: outburst 2026-10-27
    value: "−0.78 mag F062 … −0.29 mag F213"
    dim: "all 8 filters within 44 min · bluer when brighter · 2nd max 11-06 (−0.24 F062) · then ±0.1–0.2 mag"
  - label: counterparts
    value: "WISE AGN/blazar colours · NVSS radio 4.4″"
    dim: "AllWISE W1−W2 = 0.80 ± 0.06, W2−W3 = 2.97 · SIMBAD lists only the NVSS radio source · not in Milliquas, TNS · no Gaia DR3 star < 2.2″"
  - label: not done
    value: "no spectrum, no redshift"
    dim: "blazar vs. AGN flare vs. TDE vs. foreground flare not separated · radio offset 4.4″"
viewer_data:
  export_pill: "1043_42467 · Roman WFI nuclear light curve in 8 filters, 2026-10-18 to 2026-12-06"
  plot:
    mode: timeseries
    x_label: "Days since 2026-10-18 00:00 UTC"
    y_label: "Nuclear Δmag vs. own median ± 1σ (r = 0.4″; negative = brighter)"
    invert_y: true
    x_min: -1
    x_max: 51
    y_min: -0.85
    y_max: 0.25
    legend_pos: bottom-right
    annotations:
    - x: 9.2
      y: -0.82
      text: "2026-10-27 outburst"
      align: left
      color: '#2563eb'
    - x: 19.3
      y: -0.30
      text: "2nd max 11-06"
      align: center
      color: '#6b7280'
    series:
    - label: "F062"
      color: '#2563eb'
      style: line+points
      points: [[0.387, 0.123, 0.009],  [5.924, 0.178, 0.008],  [9.218, -0.768, 0.007],  [13.849, -0.156, 0.008],  [19.042, -0.233, 0.015],  [19.615, -0.183, 0.016],  [24.885, 0.145, 0.006],  [28.31, -0.119, 0.007],  [31.817, -0.0, 0.008],  [43.912, 0.059, 0.008],  [49.503, 0.186, 0.008]]
    - label: "F087"
      color: '#0891b2'
      style: line+points
      points: [[0.412, 0.087, 0.006],  [5.95, 0.132, 0.006],  [9.244, -0.555, 0.009],  [13.876, -0.108, 0.006],  [19.069, -0.181, 0.005],  [19.642, -0.191, 0.012],  [24.913, 0.091, 0.004],  [28.337, -0.097, 0.007],  [31.843, -0.0, 0.006],  [43.938, 0.003, 0.006],  [49.529, 0.105, 0.006]]
    - label: "F106"
      color: '#059669'
      style: line+points
      points: [[0.392, 0.088, 0.011],  [5.928, 0.135, 0.005],  [9.223, -0.435, 0.009],  [13.855, -0.093, 0.004],  [19.047, -0.155, 0.015],  [19.62, -0.136, 0.006],  [24.89, 0.076, 0.003],  [28.315, -0.07, 0.004],  [31.822, -0.0, 0.004],  [43.917, 0.021, 0.004],  [49.508, 0.12, 0.005]]
    - label: "F129"
      color: '#65a30d'
      style: line+points
      points: [[0.396, 0.077, 0.005],  [5.933, 0.117, 0.006],  [9.227, -0.405, 0.01],  [13.859, -0.091, 0.004],  [19.051, -0.181, 0.003],  [19.624, -0.136, 0.003],  [24.895, 0.058, 0.003],  [28.319, -0.06, 0.003],  [31.826, -0.0, 0.003],  [43.922, 0.017, 0.004],  [49.512, 0.108, 0.008]]
    - label: "F146"
      color: '#ca8a04'
      style: line+points
      points: [[0.408, 0.076, 0.003],  [5.946, 0.119, 0.003],  [9.24, -0.397, 0.005],  [13.872, -0.102, 0.007],  [19.065, -0.168, 0.002],  [19.637, -0.149, 0.002],  [24.908, 0.054, 0.002],  [28.333, -0.061, 0.004],  [31.839, 0.001, 0.005],  [43.934, -0.0, 0.003],  [49.525, 0.11, 0.002]]
    - label: "F158"
      color: '#d97706'
      style: line+points
      points: [[0.4, 0.09, 0.003],  [5.938, 0.12, 0.004],  [9.232, -0.36, 0.004],  [13.863, -0.075, 0.005],  [19.056, -0.156, 0.01],  [19.629, -0.127, 0.003],  [24.899, 0.054, 0.004],  [28.324, -0.056, 0.003],  [31.831, 0.001, 0.006],  [43.926, -0.0, 0.004],  [49.517, 0.113, 0.003]]
    - label: "F184"
      color: '#dc2626'
      style: line+points
      points: [[0.404, 0.081, 0.004],  [5.942, 0.124, 0.004],  [9.236, -0.328, 0.005],  [13.868, -0.082, 0.008],  [19.06, -0.16, 0.003],  [19.633, -0.136, 0.003],  [24.903, 0.037, 0.003],  [28.328, -0.043, 0.008],  [31.835, -0.0, 0.005],  [43.93, 0.003, 0.003],  [49.521, 0.108, 0.004]]
    - label: "F213"
      color: '#9333ea'
      style: line+points
      points: [[0.417, 0.106, 0.004],  [5.955, 0.162, 0.006],  [9.249, -0.29, 0.01],  [9.251, -0.291, 0.004],  [13.881, -0.046, 0.004],  [19.074, -0.133, 0.004],  [19.647, -0.106, 0.003],  [24.92, 0.07, 0.003],  [28.341, -0.023, 0.003],  [31.848, 0.024, 0.003],  [43.943, 0.036, 0.003],  [49.533, 0.141, 0.004]]
reproduce:
  command: "python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py"
  files:
    - path: findings/code/roman-wfi-blazar-1043-hendrik/lightcurve_blazar_1043_42467.csv
      label: "Nuclear light curve of 1043_42467, all 8 filters, every visit"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/lc_1043_42467.csv
      label: "Per-visit nuclear flux (µJy) and Δmag with 1σ errors (source of the plotted points)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/tools_blackholes/README.md
      label: "1043 nuclear-variability search: scripts and order"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py
      label: "Rebuilds light-curve table, plot points and catalogue lookups (stdlib, offline)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/README.md
      label: "Reproduction notes, pipeline order, what is missing"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/raw_results/blackholes_result.json
      label: "1043 nuclear-variability search: candidate, funnel, swapped-epoch control, injection (German notes)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/known_checks/blazar_catalog_lookups.json
      label: "SIMBAD / NED / Milliquas / TNS / Gaia / Skydex results for the lead"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L4 per-exposure source catalogues and L2 *_cal.asdf images of programme 1043 (control rerun also over 1042 and 1084), 2026-10-18 to 2026-12-06."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programme 1043)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-2 calibrated exposures and Level-4 exposure catalogues, as of 2026-12-10"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-11"
  sources:
    - "Lead (2026-12-10): SIMBAD 10″ (Harvard mirror; CDS main server unreachable), NED (NVSS and WISEA counterparts, no redshift), Milliquas VII/294 10″ (VizieR CfA mirror, canary 3C 273), TNS 1′ (canary SN 2011fe), Gaia DR3 (ESA TAP), local Skydex copy"
    - "scripts/check_finding.py on 2026-12-11 (SIMBAD, NED, Gaia DR3/DR4, VSX, ALeRCE/ZTF, NASA Exoplanet Archive) for the lead; Skydex internal dedup over 103 findings: 0 matches"
  result: "Lead: SIMBAD (Harvard mirror, 2026-12-10, 10″) returned nothing; the skydex checker on 2026-12-11 finds in SIMBAD only the radio source NVSS J193911+462251 (5.6″ at SIMBAD position, type Rad, no AGN classification) and an unrelated 2MASS star at 21.8″. No Milliquas entry within 10″, no TNS object within 1′, no Gaia DR3 star within 2.2″ (nearest G = 20.17 at 14.2″); no VSX variable within 20″, no ALeRCE/ZTF object within 15″; NED lists only NVSS J193911+462251 (4.4″) and WISEA J193911.58+462251.7 (0.9″), no redshift."
reported_to: "not yet"
---

## Evidence
**1043_42467 (programme 1043, 294.79814 +46.38084).**
- **Simultaneous change in all 8 filters.** On 2026-10-27 between 05:14 and 05:58 UTC the nuclear flux (r = 0.4″ aperture on the L4 exposure catalogues) was brighter than the object's own median in every filter: F062 −0.78, F087 −0.55, F106 −0.44, F129 −0.41, F146 −0.39, F158 −0.36, F184 −0.33, F213 −0.29 mag. The amplitude falls steadily with wavelength (bluer when brighter). Four days earlier (10-23) and four days later (10-31) the nucleus was near normal.
- **Repeatable within a visit.** Each visit has 4 exposures; their scatter is < 2 %, and the outburst is present in both halves of the exposures and in both filter blocks (F158 at 05:31, F087 at 05:50).
- **Second maximum confirmed twice.** 2026-11-06: −0.24 mag (F062) in a visit at 01:01 and −0.19 mag at 14:46 UTC, 14 h apart, same sign in all filters.
- **Not a detector effect.** On 2026-11-11 two pointings put the object on different detectors (WFI08 and WFI07, PA 191° and 168°) and gave the same brightness; the variability is also seen on WFI07 afterwards. The difference image shows a point source exactly on the nucleus (DQ = 0, or 4 = jump flag, in the core).
- **Control.** The whole search chain was rerun with the epoch labels randomly swapped per object and pointing. Real vs. control candidates at the end: 1043 14 vs. 3, 1084 6 vs. 0, 1042 1 vs. 0. Of the real hits only this object passed image inspection.
- **Counterparts.** AllWISE J193911.58+462251.7 lies 0.9″ away with W1−W2 = 0.80 ± 0.06 and W2−W3 = 2.97, in the AGN/blazar region of the WISE colour plane. NVSS J193911+462251 (1.4 GHz) lies 4.4″ away, within typical NVSS position errors for a faint source.

## Measured
Δmag relative to the median of all visits, nuclear aperture r = 0.4″, AB zero points per catalogue from an ensemble of bright sources. Quiescent nuclear aperture (10-23): F087 20.4, F158 19.2 AB; 10-27: F087 19.7, F158 18.7. The difference-image point source on 10-27 is F087 20.4, F158 19.8 AB. The graph plots the per-visit values with 1σ errors from `lc_1043_42467.csv` (error-weighted over the 4–5 exposures; they differ from the table below by ≤ 0.02 mag). Full table: `lightcurve_blazar_1043_42467.csv` (11 visit days, 2026-10-18 to 12-06; the object is outside the pointings before 10-18).

| Date (UTC) | F062 | F087 | F106 | F129 | F146 | F158 | F184 | F213 |
|---|---|---|---|---|---|---|---|---|
| 10-18 | +0.12 | +0.09 | +0.08 | +0.08 | +0.08 | +0.09 | +0.08 | +0.11 |
| 10-23 | +0.16 | +0.13 | +0.13 | +0.11 | +0.12 | +0.12 | +0.13 | +0.17 |
| **10-27** | **−0.78** | **−0.55** | **−0.44** | **−0.41** | **−0.39** | **−0.36** | **−0.33** | **−0.29** |
| 10-31 | −0.17 | −0.11 | −0.10 | −0.09 | −0.10 | −0.07 | −0.08 | −0.04 |
| 11-06 01 h | −0.24 | −0.18 | −0.16 | −0.18 | −0.17 | −0.16 | −0.16 | −0.13 |
| 11-06 15 h | −0.19 | −0.19 | −0.14 | −0.14 | −0.15 | −0.13 | −0.13 | −0.10 |
| 11-11 | +0.15 | +0.09 | +0.07 | +0.06 | +0.06 | +0.06 | +0.04 | +0.08 |
| 11-15 | −0.12 | −0.09 | −0.07 | −0.06 | −0.06 | −0.06 | −0.05 | −0.03 |
| 11-18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | +0.03 |
| 11-30 | +0.06 | +0.01 | +0.02 | +0.02 | 0.00 | 0.00 | 0.00 | +0.04 |
| 12-06 | +0.18 | +0.11 | +0.12 | +0.11 | +0.11 | +0.11 | +0.10 | +0.14 |

F062 time-lapse difference S/N (per-day median, reference = 10-18/10-23): 271.7 on 10-27, 78.0 on 10-31, 114.8 on 11-06.

## Inferred
- **1043_42467:** most likely a radio-loud AGN, probably a blazar. Arguments: a one-day, strongly chromatic (bluer-when-brighter) outburst followed by weeks of ±0.1–0.2 mag flickering; WISE colours in the AGN/blazar region; a NVSS radio source 4.4″ away. Alternatives we cannot exclude without a spectrum: a flare of a foreground star or cataclysmic variable superposed on the galaxy (b = +13°; against it: extended host, weeks of variability rather than a single flare, WISE/radio counterparts), or a tidal disruption event (against it: the fast return to near-quiescence within 4 days and the later flickering). No redshift is known, so no luminosity is derived.

## Confidence
Judgment calls, not computed probabilities. **1043_42467:** variability real: high; AGN/blazar nature: probable, without spectrum. For the 1043 nuclear search the swapped-epoch control left 3 of 14 hits before image inspection, and fake injection gives 50 % recovery only for one-day nuclear outbursts of a factor of 2 (+30 %: 25 %), so that search is far from complete.

## Left out
- The three programme-1042 transients (S02, S03, T05) found by a separate difference-imaging search are a separate Skydex finding, `roman-wfi-transients-1042-hendrik`.
- Rejected nuclear-search hits in 1043/1042/1084/1087 (hot pixels, pointing-bound steps, stray light) are listed in `raw_results/blackholes_result.json` (`verworfen`).
- The bulge microlensing part of the same result file (programme 1054) is not part of this claim.

## Open questions
- An optical spectrum of 1043_42467 (redshift, broad lines or a featureless blazar continuum) would settle its nature. A VLASS/higher-resolution radio position would test whether the NVSS source really belongs to the nucleus (4.4″ offset).
- Further Roman visits of 1043: does 1043_42467 flare again, and is the flare amplitude always bluer when brighter?
- Optical survey light curves (ZTF/Rubin) of 1043_42467 before 2026-10, if any cover it.

## Reproduce
`findings/code/roman-wfi-blazar-1043-hendrik/README.md` lists files and pipeline order. `build_tables.py` rebuilds the light-curve table, the plotted points (from `lc_1043_42467.csv`) and the catalogue lookups offline from `raw_results/blackholes_result.json` (original result file, German notes). The 1043 nuclear-variability search is in `tools_blackholes/` (see its README); `lc_1043_42467.csv` has the full light curve with per-point errors.

## Corrections
- 2026-12-11: first posting.
- 2026-12-11: split; the three programme-1042 transients moved to `roman-wfi-transients-1042-hendrik`, this page covers only 1043_42467; graph now shows 1σ error bars.
