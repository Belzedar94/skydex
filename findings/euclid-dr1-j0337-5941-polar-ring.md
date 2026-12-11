---
id: "euclid-dr1-j0337-5941-polar-ring"
name: "EUCL J033713.77-594145.0"
short_description: "Warped polar-ring galaxy crossing its host at 88 degrees with a central dust lane in Euclid DR1"
subtitle: "Polar-ring candidate · Delta PA = 88.0 deg (VIS) across all 8 Euclid+DES bands · ~66 kpc warped ring · photo-z 0.31"
claim: "Candidate warped polar-ring galaxy EUCL J033713.77-594145.0 in Euclid DR1: an outer polar ring/disk (~14.4\" / ~67.7 kpc at photometric z = 0.31) crosses a compact inner host at Delta PA = 88.0 deg in Euclid VIS (confirmed across all 8 Euclid and DES bands, 76.6-87.9 deg) with a dark dust lane bisecting the host; absent from polar-ring, warp, lens, and literature catalogues checked on 2026-12-11."
claim_type: "new discovery"
kind: "polar-ring-galaxy-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-dr1-j0337-5941-polar-ring/euclid_color.webp"
      label: "Euclid DR1 MER H/Y/VIS color · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0337-5941-polar-ring/euclid_vis.webp"
      label: "Euclid DR1 MER VIS (0.1\"/px) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0337-5941-polar-ring/euclid_h.webp"
      label: "Euclid DR1 MER NIR-H (1.6 um) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0337-5941-polar-ring/legacy_dr10.webp"
      label: "Legacy Survey DR10 grz · 30\" (N up, E left)"
  cutout_label: "Euclid DR1 MER H/Y/VIS, VIS, NIR-H & Legacy DR10 · 30\" (N up, E left) · Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["legacy"]
  scale_label: '30"x30" (N up, E left)'
coords:
  ra_deg: 54.307388
  dec_deg: -59.6958364
  epoch_mjd: null
identifiers:
  - "EUCL J033713.77-594145.0"
  - "Euclid DR1 MER OBJECT_ID -543073880596958363 (tile 102011624)"
  - "WISEA J033713.77-594144.8"
  - "GZ DESI dr8_id 45154_3246"
summary_rows:
  - label: "crossing angle"
    value: "Delta PA = 88.0 deg (VIS) · 87.9 deg (DES r)"
    dim: "inner host PA 108.0 deg -> outer ring PA 20.1 deg"
  - label: "outer ring"
    value: "~14.4\" (~67.7 kpc at z = 0.31)"
    dim: "warped S-shape with central dust lane in VIS"
  - label: "multi-band"
    value: "76.6-87.9 deg across all 8 Euclid + DES bands"
    dim: "VIS/Y/J/H + DES g/r/i/z + Legacy DR10"
  - label: "controls"
    value: "0/16 matched Euclid controls"
    dim: "control median Delta PA = 29.8 deg"
  - label: "known check"
    value: "0 hits in COUGS-DESI, SPRC, Q1, Wang&Kang, JHMW"
    dim: "checked 2026-12-11 with positive controls"
viewer_data:
  export_pill: "Polar-ring candidate · Euclid DR1 · Delta PA = 88.0 deg across 8 bands"
  plot:
    mode: scatter
    title: "Major-axis position angle PA(r) across concentric annuli"
    x_label: "Annulus radius (arcsec)"
    y_label: "Major-axis position angle (deg E of N)"
    series:
      - label: "Euclid DR1 VIS (0.1 arcsec/px)"
        color: "#2563eb"
        style: "line+points"
        points:
          - [0.4, 110.12, 0.3]
          - [1.1, 107.67, 0.3]
          - [1.7, 109.4, 0.38]
          - [2.4, 10.96, 0.77]
          - [3.3, 14.32, 0.3]
          - [4.5, 16.88, 0.3]
          - [6.2, 24.9, 0.3]
      - label: "Euclid DR1 NIR-H (1.6 um)"
        color: "#dc2626"
        style: "line+points"
        points:
          - [0.4, 107.16, 0.3]
          - [1.1, 106.71, 0.3]
          - [1.7, 106.18, 0.3]
          - [2.4, 126.23, 1.46]
          - [3.3, 13.65, 0.3]
          - [4.5, 23.59, 0.3]
          - [6.2, 30.46, 0.3]
      - label: "DES r (MER grid)"
        color: "#d97706"
        style: "line+points"
        points:
          - [0.4, 113.66, 0.4]
          - [1.1, 109.23, 0.3]
          - [1.7, 112.79, 0.41]
          - [2.4, 7.06, 0.77]
          - [3.3, 12.73, 0.3]
          - [4.5, 18.06, 0.3]
          - [6.2, 26.13, 0.3]
      - label: "DES i (MER grid)"
        color: "#059669"
        style: "line+points"
        points:
          - [0.4, 97.38, 0.4]
          - [1.1, 105.7, 0.3]
          - [1.7, 108.21, 0.42]
          - [2.4, 2.96, 1.94]
          - [3.3, 12.68, 0.35]
          - [4.5, 18.28, 0.3]
          - [6.2, 23.99, 0.3]
reproduce:
  command: "python3 findings/code/euclid-dr1-j0337-5941-polar-ring/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-j0337-5941-polar-ring/reproduce.py"
      label: "Deterministic zero-dependency reproduction script emitting all quoted numbers and plot points"
    - path: "findings/code/euclid-dr1-j0337-5941-polar-ring/measurements.csv"
      label: "Measured concentric-annulus PA(r) and b/a profiles across all 8 Euclid + DES bands"
    - path: "findings/code/euclid-dr1-j0337-5941-polar-ring/controls.csv"
      label: "Quantitative Delta PA and axis-ratio metrics for 16 matched Euclid DR1 control galaxies"
    - path: "findings/code/euclid-dr1-j0337-5941-polar-ring/catalogue_rows.json"
      label: "Exact Euclid DR1 MER/Morph/PHZ, DES DR2, AllWISE, GZ DESI, Wang&Kang, Gaia DR4, and SPHEREx rows"
    - path: "findings/code/euclid-dr1-j0337-5941-polar-ring/known_check.json"
      label: "Complete novelty verification receipts and positive controls (2026-12-11)"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mer_morphology_wide_survey, dr1.phz_photo_z_wide); IRSA S3 nasa-irsa-euclid-dr1 (dr1/MER/102011624/ BGSUB mosaics); DES DR2 (VizieR II/371/des_dr2); AllWISE (II/328/allwise); Legacy Surveys DR10 viewer."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1) & Dark Energy Survey (DES DR2 / Legacy Surveys DR10)"
  measured_by: "ESA Euclid MER/PHZ pipelines + green-notes flux-weighted moment analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "Euclid DR1 (MER mosaics, morphology, PHZ); DES DR2; Legacy Survey DR10"
  release: "Euclid DR1-Foundation (public 2026-11-12); DES DR2; Legacy Survey DR10"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. DES DR2 and Legacy Surveys DR10 are public archival datasets."
known_check:
  date: "2026-12-11"
  sources:
    - "SIMBAD CfA TAP (60 arcsec; positive control Cartwheel = 8 hits)"
    - "NED TAP objdir (60 arcsec; positive control Cartwheel = 15 hits)"
    - "Wang & Kang 2026 warped edge-on catalogue (Zenodo 21304175; warp & nonwarp p>=0.9)"
    - "Euclid Q1 Polar-Structure BEST Catalogue (Zenodo 23850832) & JHMW 2026 Ring Atlas (Zenodo 22284666)"
    - "ECLIPSE Euclid DR1 Strong Lens Catalogue (Zenodo 19654904, 26,662 systems)"
    - "VizieR CfA/IDIA targeted 25 arcsec cones: COUGS-DESI (J/A+A/710/A145), SPRC (J/MNRAS/418/244), Zhang+2025, Madore+2009, CSRG, Arp-Madore, Huang+2020/2021, Storfer+2024; plus 15 arcsec all-catalogue cone"
    - "6dFGS (VII/259/spectra), IRSA SPLICES, arXiv, Zenodo, Crossref, Skydex live preflight"
  result: "No prior identification as a polar-ring, polar-disk, warped edge-on, or lens galaxy. Appears only as WISEA J033713.77-594144.8 and an unclassified Galaxy Zoo DESI source (dr8Id 45154_3246, smooth=0.42, featured=0.43); absent from Wang & Kang 2026, COUGS-DESI, SPRC, Euclid Q1 polar, JHMW 2026, ECLIPSE, literature, and Skydex."
reported_to: "not yet"
---

## Evidence

- **Physics-motivated blind selection & known-object recovery:** Discovered in an ESA Euclid DR1 Wide Survey morphological sweep exploiting the single-component 2D Sersic signature of orthogonal crossing disks: galaxies classified as edge-on by Euclid Zoobot (`disk_edge_on_yes >= 65%`) that nevertheless exhibit a **round global 2D Sersic axis ratio** (`sersic_sersic_vis_axis_ratio >= 0.52`, `sersic_sersic_nir_axis_ratio >= 0.50`) due to substantial light perpendicular to the disk, plus disturbance (`merging_major_disturbance >= 22%`) and a compact central host (`concentration >= 2.6`). In the initial 16-object strict pass, this exact rule **blindly recovered** the published Euclid DR1 polar-ring candidate `EUCL J034025.45-551006.0` (`euclid-dr1-j0340-5510-polar-ring`).
- **Matched random control test (`0/16` false positives):** Running the identical automated inner (`r <= 1.2"`) vs outer (`2.2" <= r <= 7.2"`) flux-weighted second-moment measurement on `16` brightness- and size-matched random Euclid DR1 Wide Survey galaxies (`CT01`-`CT16` in `controls.csv`) produces **`0/16`** systems with `Delta PA >= 70 deg` and elongated outer disk `b/a < 0.70` (control median `Delta PA = 29.8 deg`).
- **Orthogonal crossing verified across all 8 Euclid + DES bands + Legacy DR10:** Both the compact inner host (`PA ~ 108 deg`) and the warped NNE-SSW outer polar ring (`PA ~ 20 deg`) are clearly detected in Euclid `VIS`, `NIR-Y`, `NIR-J`, and `NIR-H` as well as independent ground-based `DES g, r, i, z` and `Legacy Survey DR10 grz`. Furthermore, Euclid VIS (`0.1"/px`) resolves a crisp **dark dust absorption lane** where the near side of the polar ring crosses in front of the bright inner host—a key physical signature of an actual foreground-crossing polar ring rather than a background projection, though spectroscopy is still required to confirm common redshift.

| Band | Inner Host PA (r<=1.2") | Inner b/a | Outer Ring PA (2.2-7.2") | Outer b/a | Delta PA (deg) |
|---|---:|---:|---:|---:|---:|
| VIS | 108.04 +/- 0.30 | 0.807 | 20.09 +/- 0.30 | 0.572 | 87.95 |
| NIR-Y | 107.70 +/- 0.30 | 0.825 | 24.23 +/- 0.30 | 0.607 | 83.47 |
| NIR-J | 106.35 +/- 0.30 | 0.820 | 29.41 +/- 0.30 | 0.599 | 76.94 |
| NIR-H | 106.16 +/- 0.30 | 0.830 | 29.55 +/- 0.30 | 0.631 | 76.61 |
| DES-G | 98.53 +/- 1.17 | 0.974 | 19.36 +/- 0.30 | 0.511 | 79.17 |
| DES-R | 109.50 +/- 0.30 | 0.939 | 21.60 +/- 0.30 | 0.561 | 87.90 |
| DES-I | 101.63 +/- 0.30 | 0.936 | 20.16 +/- 0.30 | 0.607 | 81.47 |
| DES-Z | 106.58 +/- 0.30 | 0.924 | 25.84 +/- 0.30 | 0.627 | 80.74 |

## Measured

- **Position (Euclid DR1 MER, ICRS):** `RA = 54.3073880 deg`, `Dec = -59.6958364 deg` (`OBJECT_ID -543073880596958363`, tile `102011624`).
- **Euclid DR1 MER photometry (AB):** `VIS_total = 18.41 mag`; 2-FWHM aperture magnitudes `VIS = 19.46`, `Y_E = 18.57`, `J_E = 18.26`, `H_E = 17.95`.
- **Euclid DR1 Morphology (VIS):** `disk_edge_on_yes = 65.6887%`, `sersic_sersic_vis_axis_ratio = 0.7489`, `sersic_sersic_nir_axis_ratio = 0.7546`, `sersic_n_VIS = 4.9503`, `concentration = 4.8906`, `asymmetry = 0.2697`, `flux_radius = 12.0475 px` (`1.2"`), `merging_major_disturbance = 25.3183%`.
- **Photometric redshift (Euclid DR1 PHZ):** `phz_median = 0.31` (`70%` interval `0.25-0.43`).
- **DES DR2 & AllWISE photometry:** DES DR2 `g = 19.8706 +/- 0.0077`, `r = 18.7137 +/- 0.0037`, `i = 18.2508 +/- 0.0042`, `z = 17.9478 +/- 0.0064`; AllWISE `J033713.77-594144.8` `W1 = 15.251 +/- 0.030`, `W2 = 14.845 +/- 0.044`.
- **Galaxy Zoo DESI (`dr8Id 45154_3246`):** `smooth = 0.42`, `featured_or_disk = 0.43`, `artifact = 0.15` (ground-based DESI imaging blurs the polar structure; edge-on question unpopulated).
- **Environment & spectroscopy:** `0` NED galaxy clusters/groups within `15'`. No public spectrum in 6dFGS, NED, or reliable Euclid DR1 SIR (`spe_z_rel = 0.032`). Faint Gaia DR4 detection (`G = 21.49`, `parallax/err = -0.11`) corresponds to the compact galaxy nucleus. SPHEREx DR1 covers the field (`hips5_cube-hips_20261026/8400`, `256` spectral images; `SPLICES: CLEAR`).

## Inferred

- **Physical scale (Planck18 flat LCDM at `z = 0.31`, lookback time ~`3.62` Gyr):** The outer warped polar ring traced to `~14.4"` total extent spans **`~67.7 kpc`** (`58.1-83.3 kpc` across the `70%` photo-z interval), crossing a central host of `~11.3 kpc` core diameter—comparable to classic large polar-ring galaxies such as NGC 4650A and UGC 7576.
- **Physical interpretation:** Two luminous, nearly orthogonal stellar components (`Delta PA = 88.0 deg` in VIS, `76.6-87.9 deg` across all 8 Euclid and DES bands) with an outer S-shaped warp and a sharp dust absorption lane crossing the host center strongly indicate a **polar-ring (or polar-disk) galaxy** formed via cold-gas accretion or a nearly perpendicular minor merger.
- **Alternative hypotheses:** A chance superposition of a foreground edge-on spiral galaxy directly in front of a background compact elliptical/S0 galaxy along the exact line of sight could also produce a crossing dust lane and orthogonal position angles; spectroscopy of both axes is required to rule out a chance overlap.

## Confidence

- **Astrophysical reality of the orthogonal two-axis geometry:** High (computed: `Delta PA = 76.6-87.9 deg` across all 8 independent Euclid and DES bands; `0/16` matched Euclid DR1 controls pass).
- **Polar-ring physical classification:** Candidate (judgment call; awaits spectroscopic redshift and kinematic confirmation along both position angles).
- **Novelty:** High as of `2026-12-11` across SIMBAD, NED, Wang & Kang 2026 (both warp and non-warp tables), Euclid Q1 Polar BEST, COUGS-DESI, SPRC, JHMW 2026, ECLIPSE DR1, VizieR all-catalogue cone, arXiv, Zenodo, Crossref, and live Skydex preflight.

## Left out

- The blind recovery of published polar-ring candidate `EUCL J034025.45-551006.0` (`euclid-dr1-j0340-5510-polar-ring`) was excluded from candidate packaging.
- Edge-on lenticular/S0 galaxies with bright round bulges that showed small `Delta PA` (e.g., `EP11`, `Delta PA = 5.1 deg`) were dropped during quantitative moment triage.
- Low-reliability automated Euclid DR1 SIR redshift output (`spe_z_rel = 0.032`) was excluded.

## Open questions

- **Decisive follow-up:** Long-slit spectroscopy along both position angles (`PA = 108 deg` inner host and `PA = 20 deg` outer ring; 4-m class, ~1-2 h) to test whether both components share a single redshift (`|Delta v| < 300 km/s`) with orthogonal rotation curves, cleanly distinguishing a true polar-ring galaxy from a chance foreground-background projection.
- **Dust-lane & stellar-population mapping:** Deeper blue-optical / UV imaging or HST/JWST follow-up to separate the stellar age and metallicity of the warped polar ring from the red central host.

## Reproduce

Run `python3 findings/code/euclid-dr1-j0337-5941-polar-ring/reproduce.py` (standard library only; `--json` emits machine-readable output matching `reproduce_output.json`) to deterministically recompute every quoted summary quantity, control statistic, and `viewer_data.plot` point from the attached derived tables (`measurements.csv`, `controls.csv`, `catalogue_rows.json`, `known_check.json`). Raw FITS mosaics can be re-fetched directly from `s3://nasa-irsa-euclid-dr1/dr1/MER/102011624/` and ESA Euclid DR1 TAP.

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
