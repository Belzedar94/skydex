---
id: "euclid-dr1-j0227-3815-collisional-ring"
name: "EUCL J022747.36-381549.3"
short_description: "Circular hollow collisional ring and red bullet companion resolved from a ground-based blur in Euclid DR1"
subtitle: "Collisional-ring candidate · 73.3% VIS central cavity drop · SE red bullet galaxy at 4.0\" · matching photo-z 0.23-0.26"
claim: "Candidate collisional ring galaxy EUCL J022747.36-381549.3 in Euclid DR1: a closed hollow ring (~2.6\" ridge-to-ridge diameter, ~9.9 kpc at photometric z = 0.23, central VIS surface-brightness drop 73.4%) beside a red edge-on bullet companion galaxy at 4.0\" (~15.2 kpc) with matching photometric redshift (z = 0.26); absent from ring, lens, and literature catalogues checked on 2026-12-11."
claim_type: "new discovery"
kind: "collisional-ring-galaxy-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-dr1-j0227-3815-collisional-ring/euclid_color.webp"
      label: "Euclid DR1 MER H/Y/VIS color · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0227-3815-collisional-ring/euclid_vis.webp"
      label: "Euclid DR1 MER VIS (0.1\"/px) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0227-3815-collisional-ring/euclid_h.webp"
      label: "Euclid DR1 MER NIR-H (1.6 um) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0227-3815-collisional-ring/legacy_dr10.webp"
      label: "Legacy Survey DR10 grz · 30\" (N up, E left)"
  cutout_label: "Euclid DR1 MER H/Y/VIS, VIS, NIR-H & Legacy DR10 · 30\" (N up, E left) · Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["legacy"]
  scale_label: '30"x30" (N up, E left)'
coords:
  ra_deg: 36.9473129
  dec_deg: -38.2637055
  epoch_mjd: null
identifiers:
  - "EUCL J022747.36-381549.3"
  - "Euclid DR1 MER OBJECT_ID -369473128382637054 (tile 102031476)"
  - "LCRS B022545.3-382913"
  - "WISEA J022747.45-381550.5"
  - "GZ DESI dr8_id 126022_2850"
summary_rows:
  - label: "ring cavity"
    value: "73.4% VIS drop (hole/ring 0.267)"
    dim: "r_peak = 1.3\" · 8/8 sectors >= 595.7 sigma"
  - label: "companion"
    value: "4.0\" (~15.2 kpc) · phz 0.26"
    dim: "matches ring phz 0.23 (70%: 0.17-0.27)"
  - label: "multi-band"
    value: "confirmed in all 8 Euclid + DES bands"
    dim: "VIS/Y/J/H + DES g/r/i/z + Legacy DR10"
  - label: "controls"
    value: "0/16 matched Euclid controls"
    dim: "control median hole/ring = 0.959"
  - label: "known check"
    value: "0 hits in JHMW, ECLIPSE, VizieR, SIMBAD/lit"
    dim: "checked 2026-12-11 with positive controls"
viewer_data:
  export_pill: "Collisional-ring candidate · Euclid DR1 · VIS cavity drop 73.4% · z ~ 0.23"
  plot:
    mode: scatter
    title: "Normalized radial surface-brightness profile around central cavity"
    x_label: "Radius from central cavity (arcsec)"
    y_label: "Normalized surface brightness I(r) / I_peak"
    y_ref: 1.0
    series:
      - label: "Euclid DR1 VIS (0.1 arcsec/px)"
        color: "#2563eb"
        style: "line+points"
        points:
          - [0.1, 0.2321, 0.005]
          - [0.3, 0.2773, 0.0074]
          - [0.5, 0.3819, 0.0133]
          - [0.7, 0.5116, 0.0222]
          - [0.9, 0.7091, 0.0334]
          - [1.1, 0.9442, 0.0283]
          - [1.3, 1.0, 0.0222]
          - [1.5, 0.9894, 0.035]
          - [1.7, 0.9184, 0.0506]
          - [1.9, 0.6204, 0.0443]
          - [2.1, 0.4823, 0.0376]
          - [2.3, 0.2992, 0.0246]
          - [2.5, 0.1727, 0.0132]
          - [2.7, 0.1058, 0.0079]
          - [2.9, 0.066, 0.005]
          - [3.1, 0.042, 0.003]
          - [3.3, 0.0269, 0.0018]
          - [3.5, 0.0211, 0.0014]
          - [3.7, 0.0163, 0.0012]
          - [3.9, 0.0144, 0.0011]
          - [4.1, 0.0131, 0.001]
          - [4.3, 0.011, 0.0009]
          - [4.5, 0.0102, 0.0009]
          - [4.7, 0.0102, 0.0009]
          - [4.9, 0.0084, 0.0008]
      - label: "Euclid DR1 NIR-H (1.6 um)"
        color: "#dc2626"
        style: "line+points"
        points:
          - [0.1, 0.4184, 0.0043]
          - [0.3, 0.4679, 0.0102]
          - [0.5, 0.6061, 0.0224]
          - [0.7, 0.7674, 0.036]
          - [0.9, 0.9379, 0.0388]
          - [1.1, 0.972, 0.0359]
          - [1.3, 0.9521, 0.025]
          - [1.5, 1.0, 0.0465]
          - [1.7, 0.9641, 0.0593]
          - [1.9, 0.732, 0.0514]
          - [2.1, 0.5193, 0.0378]
          - [2.3, 0.3225, 0.0237]
          - [2.5, 0.2064, 0.0144]
          - [2.7, 0.1387, 0.0097]
          - [2.9, 0.0892, 0.006]
          - [3.1, 0.0554, 0.0036]
          - [3.3, 0.034, 0.0021]
          - [3.5, 0.0275, 0.0017]
          - [3.7, 0.0199, 0.0014]
          - [3.9, 0.0142, 0.001]
          - [4.1, 0.0147, 0.001]
          - [4.3, 0.0123, 0.0007]
          - [4.5, 0.0137, 0.0008]
          - [4.7, 0.0112, 0.0007]
          - [4.9, 0.0084, 0.0008]
      - label: "DES r (MER grid)"
        color: "#d97706"
        style: "line+points"
        points:
          - [0.1, 0.696, 0.0124]
          - [0.3, 0.7274, 0.0134]
          - [0.5, 0.79, 0.0154]
          - [0.7, 0.8666, 0.0141]
          - [0.9, 0.9126, 0.0136]
          - [1.1, 0.9619, 0.0161]
          - [1.3, 1.0, 0.022]
          - [1.5, 0.9946, 0.0317]
          - [1.7, 0.9047, 0.0361]
          - [1.9, 0.7684, 0.036]
          - [2.1, 0.6357, 0.033]
          - [2.3, 0.4884, 0.0277]
          - [2.5, 0.3509, 0.0203]
          - [2.7, 0.244, 0.0142]
          - [2.9, 0.1666, 0.0091]
          - [3.1, 0.1178, 0.006]
          - [3.3, 0.088, 0.0048]
          - [3.5, 0.0611, 0.0035]
          - [3.7, 0.0434, 0.0024]
          - [3.9, 0.0276, 0.0015]
          - [4.1, 0.0203, 0.0013]
          - [4.3, 0.0209, 0.0011]
          - [4.5, 0.0208, 0.0012]
          - [4.7, 0.0152, 0.0011]
          - [4.9, 0.0106, 0.001]
      - label: "16 Matched Euclid Controls (VIS median)"
        color: "#64748b"
        style: "line+points"
        points:
          - [0.1, 0.9261, 0.0498]
          - [0.3, 1.0058, 0.0599]
          - [0.5, 1.0212, 0.0394]
          - [0.7, 1.0, 0.0]
          - [0.9, 0.959, 0.019]
          - [1.1, 0.8723, 0.0347]
          - [1.3, 0.8668, 0.0416]
          - [1.5, 0.7739, 0.0374]
          - [1.7, 0.6606, 0.0766]
          - [1.9, 0.5916, 0.0774]
          - [2.1, 0.5284, 0.0784]
          - [2.3, 0.3967, 0.0677]
          - [2.5, 0.3298, 0.0575]
          - [2.7, 0.2596, 0.0568]
          - [2.9, 0.2037, 0.0398]
          - [3.1, 0.1774, 0.0313]
          - [3.3, 0.1535, 0.03]
          - [3.5, 0.1172, 0.0245]
          - [3.7, 0.0983, 0.0177]
          - [3.9, 0.0743, 0.0186]
          - [4.1, 0.065, 0.0129]
          - [4.3, 0.0605, 0.0122]
          - [4.5, 0.0455, 0.0104]
          - [4.7, 0.0466, 0.0109]
          - [4.9, 0.0378, 0.0094]
reproduce:
  command: "python3 findings/code/euclid-dr1-j0227-3815-collisional-ring/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-j0227-3815-collisional-ring/reproduce.py"
      label: "Deterministic zero-dependency reproduction script emitting all quoted numbers and plot points"
    - path: "findings/code/euclid-dr1-j0227-3815-collisional-ring/measurements.csv"
      label: "Measured 8-band radial surface-brightness profiles and 16-control VIS median profile"
    - path: "findings/code/euclid-dr1-j0227-3815-collisional-ring/controls.csv"
      label: "Quantitative ring and moment metrics for 16 matched Euclid DR1 control galaxies"
    - path: "findings/code/euclid-dr1-j0227-3815-collisional-ring/catalogue_rows.json"
      label: "Exact Euclid DR1 MER/Morph/PHZ, DES DR2, AllWISE, Gaia DR4, and SPHEREx coverage rows"
    - path: "findings/code/euclid-dr1-j0227-3815-collisional-ring/known_check.json"
      label: "Complete novelty verification receipts and positive controls (2026-12-11)"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mer_morphology_wide_survey, dr1.phz_photo_z_wide); IRSA S3 nasa-irsa-euclid-dr1 (dr1/MER/102031476/ BGSUB mosaics); DES DR2 (VizieR II/371/des_dr2); AllWISE (II/328/allwise); Legacy Surveys DR10 viewer."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1) & Dark Energy Survey (DES DR2 / Legacy Surveys DR10)"
  measured_by: "ESA Euclid MER/PHZ pipelines + green-notes pixel-profile analysis"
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
    - "JHMW 2026 Ring Atlas (Zenodo 22284666, 1,735 rings; blindly recovered JHMW0318 & JHMW0074)"
    - "ECLIPSE Euclid DR1 Strong Lens Catalogue (Zenodo 19654904, 26,662 systems) & Euclid Q1 Discovery Engine (Zenodo 15025832)"
    - "VizieR CfA/IDIA targeted 25 arcsec cones: COUGS-DESI, Zhang+2025, Madore+2009 (ctrl Cartwheel=1), CSRG, SPRC, Arp-Madore, Huang+2020/2021, Storfer+2024; plus 15 arcsec all-catalogue cone"
    - "6dFGS (VII/259/spectra), Gaia DR4 (10 arcsec), IRSA SPLICES, arXiv, Zenodo, Crossref, Skydex live preflight"
  result: "No prior report as a collisional ring, gravitational lens, or peculiar galaxy. Only plain survey photometry exists (no spectroscopic redshift); 0 matches in JHMW 2026, ECLIPSE DR1, VizieR ring/lens tables, literature, and Skydex."
reported_to: "not yet"
---

## Evidence

- **Pre-registered selection & blind known-object recovery:** Discovered in a blind ESA Euclid DR1 Wide Survey morphological sweep (`dr1.mer_morphology_wide_survey` joined to `dr1.mer_catalogue_wide_survey`) targeting low-Sersic, low-concentration hollow rings (`0.15 <= sersic_n_VIS <= 0.55`, `1.0 <= concentration <= 2.05`, `flux_radius >= 15 px`, `disk_edge_on_yes <= 20%`, `has_spiral_arms_yes <= 45%`, `asymmetry 0.30-1.60`, `flux_detection_total 25-220 uJy`). Before exclusions, this family of low-concentration hollow-ring cuts blindly recovered known collisional rings `JHMW0318` (`0.5"`) and `JHMW0074` (`1.4"`), as well as `EUCL J035102.28-604009.7`.
- **Matched random control test (`0/16` false positives):** Running the identical automated cavity-finding and 8-sector azimuthal continuity measurement on `16` brightness- and size-matched random Euclid DR1 Wide Survey galaxies (`CT01`-`CT16` in `controls.csv`) yields **`0/16`** systems passing `hole/ring < 0.35` with `min_sector_snr >= 20 sigma` (control median `hole/ring = 0.959`; monotonic centrally peaked VIS profile shown in the right-hand plot).
- **Multi-telescope confirmation across 8 Euclid + DES bands + Legacy DR10:** Both the complete 360-degree hollow ring and the adjacent companion appear cleanly in Euclid `VIS`, `NIR-Y`, `NIR-J`, and `NIR-H` as well as independent ground-based `DES g, r, i, z` mosaics and `Legacy Survey DR10 grz`. This rules out Euclid VIS optical ghosts (which vanish in NISP and DES), cosmic rays, and diffraction spikes.
- **Quantitative central cavity & 360-degree azimuthal continuity:** Locking the geometric cavity center from Euclid VIS and measuring radial median surface brightness across all 8 bands gives:

| Band | r_peak (") | Hole / Ring Ratio | Peak S/N / px | Min 8-Sector S/N | Sectors >= 5 sigma |
|---|---:|---:|---:|---:|---:|
| VIS | 1.30 | 0.267 | 83.3 | 595.7 | 8/8 |
| NIR-Y | 1.50 | 0.375 | 73.1 | 469.2 | 8/8 |
| NIR-J | 1.50 | 0.403 | 98.8 | 624.7 | 8/8 |
| NIR-H | 1.50 | 0.459 | 111.2 | 659.7 | 8/8 |
| DES-G | 1.50 | 0.651 | 57.0 | 462.7 | 8/8 |
| DES-R | 1.30 | 0.718 | 85.8 | 677.7 | 8/8 |
| DES-I | 1.50 | 0.689 | 64.0 | 438.2 | 8/8 |
| DES-Z | 1.50 | 0.645 | 40.4 | 269.3 | 8/8 |

- **Matching companion photometric redshift:** Euclid DR1 PHZ independently assigns the main ring `z_phot = 0.23` (`70%` interval `0.17-0.27`) and the adjacent companion at `4.0"` (`OBJECT_ID -369482337382645473`) `z_phot = 0.26` (`70%` interval `0.18-0.54`), consistent with a physically associated post-collision pair.

## Measured

- **Position (Euclid DR1 MER, ICRS):** `RA = 36.9473129 deg`, `Dec = -38.2637055 deg` (`OBJECT_ID -369473128382637054`, tile `102031476`).
- **Euclid DR1 MER photometry (AB):** `VIS_total = 18.22 mag`; 2-FWHM aperture magnitudes `VIS = 19.7`, `Y_E = 19.03`, `J_E = 18.77`, `H_E = 18.52`.
- **Euclid DR1 Morphology (VIS):** `concentration = 1.7303`, `asymmetry = 0.9525`, `sersic_n_VIS = 0.3`, `axis_ratio_VIS = 1.0`, `flux_radius = 15.6774 px` (`1.57"`), `merging_merger = 87.0953%`, `merging_major_disturbance = 19.7905%`, `has_spiral_arms_yes = 41.1301%`.
- **DES DR2 & AllWISE photometry:** DES DR2 `g = 18.9895 +/- 0.0030`, `r = 18.2224 +/- 0.0020`, `i = 17.9050 +/- 0.0026`, `z = 17.7249 +/- 0.0042`; AllWISE `J022747.45-381550.5` `W1 = 14.797 +/- 0.031`, `W2 = 14.397 +/- 0.045`.
- **Companion (`OBJECT_ID -369482337382645473`):** separation `4.0"`, `VIS_total = 19.24 mag`, `H_2FWHM = 18.66 mag`, Euclid `phz_median = 0.26` (`70%`: `0.18-0.54`).
- **Environment & spectroscopy:** LCRS (VII/203) lists only a photographic position (mag 18.43) with blank redshift (cz=''); NED lists cluster PSZ-SN3 J0228-3823 (z=0.1975) at 10.2' and ABELL 3024 at 8.0' (far outside any lensing core). No public spectrum in 6dFGS, NED, or high-reliability Euclid DR1 SIR (`spe_z_rel < 0.35`). `0` Gaia DR4 sources within `10"`. SPHEREx DR1 covers the field (`hips5_cube-hips_20261026/8820`, `235` spectral images; `SPLICES: CLEAR`).

## Inferred

- **Physical scale (Planck18 flat LCDM at `z = 0.23`, lookback time ~`2.83` Gyr):** The ridge-to-ridge ring diameter of `2.6"` corresponds to **`~9.9 kpc`** (`7.8-11.1 kpc` across the `70%` photo-z interval), and the projected companion separation of `4.0"` corresponds to **`~15.2 kpc`** (`12.0-17.1 kpc`).
- **Physical interpretation:** A sharp, nearly complete empty-core ring with a `73.4%` VIS central depression (also deep in NIR-H, `54.1%`, confirming a true stellar-density cavity rather than dust attenuation alone) located immediately beside a companion galaxy at a consistent photometric redshift strongly favors a **head-on or slightly off-center collisional ring galaxy** (Cartwheel / AM 0644-741 analogue).
- **Alternative hypotheses:** (1) A resonance outer ring around an undetected barred S0/Sa disk (disfavored by the deep hollow core and disturbed companion proximity); (2) a galaxy-galaxy strong gravitational Einstein ring (disfavored by the absence of a central red massive elliptical lensing galaxy inside the ring cavity and `0` matches in ECLIPSE DR1).

## Confidence

- **Astrophysical reality of the hollow ring structure:** High (computed: `8/8` azimuthal sectors `>= 595.7 sigma` in Euclid VIS and `>= 677.7 sigma` in DES r; `0/16` matched Euclid controls pass).
- **Collisional-ring physical classification:** Candidate (judgment call; depends on photometric redshifts rather than spectroscopic redshifts and kinematics).
- **Novelty:** High as of `2026-12-11` across SIMBAD, NED, JHMW 2026 (`1,735` rings), ECLIPSE DR1 (`26,662` lenses), Euclid Q1 catalogs, 9 targeted VizieR ring/lens tables, all-catalog VizieR cone, arXiv, Zenodo, Crossref, and live Skydex preflight.

## Left out

- Known collisional rings recovered by the same pipeline (`JHMW0318` at `0.5"`, `JHMW0074` at `1.4"`, and `EUCL J035102.28-604009.7`) were excluded and logged in the workspace rejected ledger.
- VIS-only optical ghosts (which appeared as blue rings in VIS with zero NISP/DES counterpart) were rejected during multi-band visual inspection.
- Low-reliability automated Euclid DR1 SIR redshift fits (`spe_z_rel < 0.35`, inconsistent with broadband optical-NIR SED) were not used as spectroscopic redshifts.

## Open questions

- **Decisive follow-up:** Long-slit or IFU optical spectroscopy across the ring and companion (4-m class, ~1 h) to confirm matching spectroscopic redshifts within `|Delta v| < 500 km/s` and measure outward radial expansion velocities and young star-forming knot emission lines (`H-alpha`, `[O III]`, `[O II]`) along the ring.
- Extraction of the existing SPHEREx DR1 `0.75-5.0 um` spectrum (`hips5_cube-hips_20261026/8820`) to check for `3.3 um` PAH / dust emission associated with collision-triggered starburst activity.

## Reproduce

Run `python3 findings/code/euclid-dr1-j0227-3815-collisional-ring/reproduce.py` (standard library only; `--json` emits machine-readable output matching `reproduce_output.json`) to deterministically recompute every quoted summary quantity, control statistic, and `viewer_data.plot` point from the attached derived tables (`measurements.csv`, `controls.csv`, `catalogue_rows.json`, `known_check.json`). Raw FITS mosaics can be re-fetched directly from `s3://nasa-irsa-euclid-dr1/dr1/MER/102031476/` and ESA Euclid DR1 TAP.

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
