---
id: "euclid-dr1-j0209-4959-collisional-ring"
name: "EUCL J020908.90-495917.0"
short_description: "Hollow collisional ring galaxy beside a tailed rim companion ~4.3 billion light-years away in Euclid DR1"
subtitle: "Collisional-ring candidate · 85.7% VIS central cavity drop · companion at 3.1\" with matching photo-z 0.38-0.39"
claim: "Candidate collisional ring galaxy EUCL J020908.90-495917.0 in Euclid DR1: a closed hollow ring (~3.0\" ridge-to-ridge diameter, ~16.4 kpc at photometric z = 0.39, central VIS surface-brightness drop 85.7%) beside a compact rim companion with an eastward tidal plume at 3.11\" (~17.0 kpc) with matching photometric redshift (z = 0.38); absent from ring, lens, and literature catalogues checked on 2026-12-11."
claim_type: "new discovery"
kind: "collisional-ring-galaxy-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-dr1-j0209-4959-collisional-ring/euclid_color.webp"
      label: "Euclid DR1 MER H/Y/VIS color · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0209-4959-collisional-ring/euclid_vis.webp"
      label: "Euclid DR1 MER VIS (0.1\"/px) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0209-4959-collisional-ring/euclid_h.webp"
      label: "Euclid DR1 MER NIR-H (1.6 um) · 30\" (N up, E left)"
    - src: "findings/assets/euclid-dr1-j0209-4959-collisional-ring/legacy_dr10.webp"
      label: "Legacy Survey DR10 grz · 30\" (N up, E left)"
  cutout_label: "Euclid DR1 MER H/Y/VIS, VIS, NIR-H & Legacy DR10 · 30\" (N up, E left) · Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["legacy"]
  scale_label: '30"x30" (N up, E left)'
coords:
  ra_deg: 32.2870924
  dec_deg: -49.9880471
  epoch_mjd: null
identifiers:
  - "EUCL J020908.90-495917.0"
  - "Euclid DR1 MER OBJECT_ID -322870923499880471 (tile 102019555)"
  - "WISEA J020908.99-495916.2"
summary_rows:
  - label: "ring cavity"
    value: "85.7% VIS drop (hole/ring 0.143)"
    dim: "r_peak = 1.5\" · 8/8 sectors >= 98.2 sigma"
  - label: "companion"
    value: "3.11\" (~17.0 kpc) · phz 0.38"
    dim: "matches ring phz 0.39 (70%: 0.34-0.47)"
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
  export_pill: "Collisional-ring candidate · Euclid DR1 · VIS cavity drop 85.7% · z ~ 0.39"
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
          - [0.1, 0.126, 0.0147]
          - [0.3, 0.1431, 0.0073]
          - [0.5, 0.1747, 0.0071]
          - [0.7, 0.2052, 0.0086]
          - [0.9, 0.2648, 0.0128]
          - [1.1, 0.3275, 0.019]
          - [1.3, 0.4999, 0.0377]
          - [1.5, 1.0, 0.0772]
          - [1.7, 0.9648, 0.0604]
          - [1.9, 0.7887, 0.0452]
          - [2.1, 0.8149, 0.0462]
          - [2.3, 0.8233, 0.0457]
          - [2.5, 0.7096, 0.043]
          - [2.7, 0.6918, 0.0463]
          - [2.9, 0.5973, 0.0426]
          - [3.1, 0.4257, 0.0284]
          - [3.3, 0.268, 0.0165]
          - [3.5, 0.1705, 0.0095]
          - [3.7, 0.1193, 0.0056]
          - [3.9, 0.0873, 0.0046]
          - [4.1, 0.0619, 0.0035]
          - [4.3, 0.044, 0.0025]
          - [4.5, 0.0267, 0.0023]
          - [4.7, 0.0238, 0.0021]
          - [4.9, 0.0214, 0.002]
      - label: "Euclid DR1 NIR-H (1.6 um)"
        color: "#dc2626"
        style: "line+points"
        points:
          - [0.1, 0.1829, 0.0072]
          - [0.3, 0.205, 0.0053]
          - [0.5, 0.2388, 0.0052]
          - [0.7, 0.2816, 0.0082]
          - [0.9, 0.3599, 0.0164]
          - [1.1, 0.5236, 0.0348]
          - [1.3, 0.7552, 0.0501]
          - [1.5, 1.0, 0.0578]
          - [1.7, 0.9515, 0.0399]
          - [1.9, 0.8855, 0.0356]
          - [2.1, 0.8913, 0.0435]
          - [2.3, 0.7791, 0.0474]
          - [2.5, 0.6523, 0.0438]
          - [2.7, 0.5909, 0.0421]
          - [2.9, 0.5191, 0.0371]
          - [3.1, 0.364, 0.0253]
          - [3.3, 0.2511, 0.0161]
          - [3.5, 0.1704, 0.0096]
          - [3.7, 0.1181, 0.0057]
          - [3.9, 0.0766, 0.0036]
          - [4.1, 0.0499, 0.0027]
          - [4.3, 0.0411, 0.0022]
          - [4.5, 0.0345, 0.002]
          - [4.7, 0.0243, 0.0016]
          - [4.9, 0.0171, 0.0011]
      - label: "DES r (MER grid)"
        color: "#d97706"
        style: "line+points"
        points:
          - [0.1, 0.334, 0.0126]
          - [0.3, 0.3493, 0.0063]
          - [0.5, 0.3879, 0.0082]
          - [0.7, 0.4389, 0.0142]
          - [0.9, 0.5348, 0.0188]
          - [1.1, 0.676, 0.0248]
          - [1.3, 0.8582, 0.0311]
          - [1.5, 0.953, 0.0318]
          - [1.7, 0.9738, 0.0264]
          - [1.9, 0.958, 0.021]
          - [2.1, 0.9693, 0.0307]
          - [2.3, 1.0, 0.0415]
          - [2.5, 0.9615, 0.0436]
          - [2.7, 0.8698, 0.0478]
          - [2.9, 0.7269, 0.0447]
          - [3.1, 0.5741, 0.0355]
          - [3.3, 0.461, 0.0275]
          - [3.5, 0.3769, 0.0212]
          - [3.7, 0.2788, 0.0145]
          - [3.9, 0.1892, 0.0098]
          - [4.1, 0.134, 0.0072]
          - [4.3, 0.1001, 0.005]
          - [4.5, 0.0745, 0.0039]
          - [4.7, 0.0515, 0.0029]
          - [4.9, 0.029, 0.0022]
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
  command: "python3 findings/code/euclid-dr1-j0209-4959-collisional-ring/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-j0209-4959-collisional-ring/reproduce.py"
      label: "Deterministic zero-dependency reproduction script emitting all quoted numbers and plot points"
    - path: "findings/code/euclid-dr1-j0209-4959-collisional-ring/measurements.csv"
      label: "Measured 8-band radial surface-brightness profiles and 16-control VIS median profile"
    - path: "findings/code/euclid-dr1-j0209-4959-collisional-ring/controls.csv"
      label: "Quantitative ring and moment metrics for 16 matched Euclid DR1 control galaxies"
    - path: "findings/code/euclid-dr1-j0209-4959-collisional-ring/catalogue_rows.json"
      label: "Exact Euclid DR1 MER/Morph/PHZ, DES DR2, AllWISE, Gaia DR4, and SPHEREx coverage rows"
    - path: "findings/code/euclid-dr1-j0209-4959-collisional-ring/known_check.json"
      label: "Complete novelty verification receipts and positive controls (2026-12-11)"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mer_morphology_wide_survey, dr1.phz_photo_z_wide); IRSA S3 nasa-irsa-euclid-dr1 (dr1/MER/102019555/ BGSUB mosaics); DES DR2 (VizieR II/371/des_dr2); AllWISE (II/328/allwise); Legacy Surveys DR10 viewer."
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
| VIS | 1.50 | 0.143 | 28.5 | 98.2 | 8/8 |
| NIR-Y | 1.50 | 0.147 | 36.5 | 161.9 | 8/8 |
| NIR-J | 1.50 | 0.155 | 54.5 | 248.0 | 8/8 |
| NIR-H | 1.50 | 0.202 | 62.1 | 287.0 | 8/8 |
| DES-G | 2.70 | 0.333 | 16.0 | 82.5 | 8/8 |
| DES-R | 2.30 | 0.346 | 33.2 | 189.1 | 8/8 |
| DES-I | 1.50 | 0.376 | 18.4 | 139.9 | 8/8 |
| DES-Z | 2.10 | 0.455 | 11.8 | 99.9 | 8/8 |

- **Matching companion photometric redshift:** Euclid DR1 PHZ independently assigns the main ring `z_phot = 0.39` (`70%` interval `0.34-0.47`) and the adjacent companion at `3.11"` (`OBJECT_ID -322883749499877872`) `z_phot = 0.38` (`70%` interval `0.34-0.41`), consistent with a physically associated post-collision pair.

## Measured

- **Position (Euclid DR1 MER, ICRS):** `RA = 32.2870924 deg`, `Dec = -49.9880471 deg` (`OBJECT_ID -322870923499880471`, tile `102019555`).
- **Euclid DR1 MER photometry (AB):** `VIS_total = 18.78 mag`; 2-FWHM aperture magnitudes `VIS = 21.16`, `Y_E = 20.41`, `J_E = 20.09`, `H_E = 19.78`.
- **Euclid DR1 Morphology (VIS):** `concentration = 1.6088`, `asymmetry = 1.2833`, `sersic_n_VIS = 0.3`, `axis_ratio_VIS = 0.7872`, `flux_radius = 22.54 px` (`2.25"`), `merging_merger = 35.9473%`, `merging_major_disturbance = 62.9909%`, `has_spiral_arms_yes = 26.5589%`.
- **DES DR2 & AllWISE photometry:** DES DR2 `g = 20.5478 +/- 0.0094`, `r = 19.4832 +/- 0.0047`, `i = 19.1502 +/- 0.0066`, `z = 18.7849 +/- 0.0104`; AllWISE `J020908.99-495916.2` `W1 = 15.218 +/- 0.034`, `W2 = 14.823 +/- 0.055`.
- **Companion (`OBJECT_ID -322883749499877872`):** separation `3.11"`, `VIS_total = 19.88 mag`, `H_2FWHM = 19.16 mag`, Euclid `phz_median = 0.38` (`70%`: `0.34-0.41`).
- **Environment & spectroscopy:** 0 NED galaxy clusters/groups within 15'. No public spectrum in 6dFGS, NED, or high-reliability Euclid DR1 SIR (`spe_z_rel < 0.35`). `0` Gaia DR4 sources within `10"`. SPHEREx DR1 covers the field (`hips5_cube-hips_20261026/8771`, `307` spectral images; `SPLICES: CLEAR`).

## Inferred

- **Physical scale (Planck18 flat LCDM at `z = 0.39`, lookback time ~`4.33` Gyr):** The ridge-to-ridge ring diameter of `3.0"` corresponds to **`~16.4 kpc`** (`15.0-18.3 kpc` across the `70%` photo-z interval), and the projected companion separation of `3.11"` corresponds to **`~17.0 kpc`** (`15.6-18.9 kpc`).
- **Physical interpretation:** A sharp, nearly complete empty-core ring with a `85.7%` VIS central depression (also deep in NIR-H, `79.8%`, confirming a true stellar-density cavity rather than dust attenuation alone) located immediately beside a companion galaxy at a consistent photometric redshift strongly favors a **head-on or slightly off-center collisional ring galaxy** (Cartwheel / AM 0644-741 analogue).
- **Alternative hypotheses:** (1) A resonance outer ring around an undetected barred S0/Sa disk (disfavored by the deep hollow core and disturbed companion proximity); (2) a galaxy-galaxy strong gravitational Einstein ring (disfavored by the absence of a central red massive elliptical lensing galaxy inside the ring cavity and `0` matches in ECLIPSE DR1).

## Confidence

- **Astrophysical reality of the hollow ring structure:** High (computed: `8/8` azimuthal sectors `>= 98.2 sigma` in Euclid VIS and `>= 189.1 sigma` in DES r; `0/16` matched Euclid controls pass).
- **Collisional-ring physical classification:** Candidate (judgment call; depends on photometric redshifts rather than spectroscopic redshifts and kinematics).
- **Novelty:** High as of `2026-12-11` across SIMBAD, NED, JHMW 2026 (`1,735` rings), ECLIPSE DR1 (`26,662` lenses), Euclid Q1 catalogs, 9 targeted VizieR ring/lens tables, all-catalog VizieR cone, arXiv, Zenodo, Crossref, and live Skydex preflight.

## Left out

- Known collisional rings recovered by the same pipeline (`JHMW0318` at `0.5"`, `JHMW0074` at `1.4"`, and `EUCL J035102.28-604009.7`) were excluded and logged in the workspace rejected ledger.
- VIS-only optical ghosts (which appeared as blue rings in VIS with zero NISP/DES counterpart) were rejected during multi-band visual inspection.
- Low-reliability automated Euclid DR1 SIR redshift fits (`spe_z_rel < 0.35`, inconsistent with broadband optical-NIR SED) were not used as spectroscopic redshifts.

## Open questions

- **Decisive follow-up:** Long-slit or IFU optical spectroscopy across the ring and companion (4-m class, ~1 h) to confirm matching spectroscopic redshifts within `|Delta v| < 500 km/s` and measure outward radial expansion velocities and young star-forming knot emission lines (`H-alpha`, `[O III]`, `[O II]`) along the ring.
- Extraction of the existing SPHEREx DR1 `0.75-5.0 um` spectrum (`hips5_cube-hips_20261026/8771`) to check for `3.3 um` PAH / dust emission associated with collision-triggered starburst activity.

## Reproduce

Run `python3 findings/code/euclid-dr1-j0209-4959-collisional-ring/reproduce.py` (standard library only; `--json` emits machine-readable output matching `reproduce_output.json`) to deterministically recompute every quoted summary quantity, control statistic, and `viewer_data.plot` point from the attached derived tables (`measurements.csv`, `controls.csv`, `catalogue_rows.json`, `known_check.json`). Raw FITS mosaics can be re-fetched directly from `s3://nasa-irsa-euclid-dr1/dr1/MER/102019555/` and ESA Euclid DR1 TAP.

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
