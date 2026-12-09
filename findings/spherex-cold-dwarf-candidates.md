---
id: spherex-cold-dwarf-candidates
name: 12 Cold Brown Dwarf Candidates in SPHEREx
batch_count: 12
short_description: "12 cold methane brown dwarf candidates spotted in NASA SPHEREx images"
subtitle: "Methane dip in stacked SPHEREx photometry · T7–T8 by template · Blinking Sky, NASA Space Apps 2026"
claim: "Twelve CatWISE2020 moving sources show a methane absorption dip in stacked SPHEREx DR1/QR3 photometry consistent with T7–T8 brown dwarf templates; none had a publication found in the catalogs and lists searched on 2026-11-14."
claim_type: new discovery
status: candidate
kind: brown-dwarf-candidates
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-14"
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/spherex-cold-dwarf-candidates/J235953.52-280957.6.webp
    label: "CWISE J235953.52-280957.6 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J043050.49-072453.9.webp
    label: "CWISE J043050.49-072453.9 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J111646.88-233305.8.webp
    label: "CWISE J111646.88-233305.8 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J121122.23-160045.9.webp
    label: "CWISE J121122.23-160045.9 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J143401.92-065526.3.webp
    label: "CWISE J143401.92-065526.3 · T8 (likely dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J020114.67-325005.1.webp
    label: "CWISE J020114.67-325005.1 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J114142.55p592837.2.webp
    label: "CWISE J114142.55+592837.2 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J101027.39p152220.6.webp
    label: "CWISE J101027.39+152220.6 · T7 (likely dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J000415.20-213707.8.webp
    label: "CWISE J000415.20-213707.8 · T7 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J140138.51-200050.1.webp
    label: "CWISE J140138.51-200050.1 · T8 (firm dip) · Legacy Surveys DR10"
  - src: findings/assets/spherex-cold-dwarf-candidates/J013425.70p333752.4.webp
    label: "CWISE J013425.70+333752.4 · T7 (likely dip) · unWISE W1/W2 (no Legacy Surveys coverage here)"
  - src: findings/assets/spherex-cold-dwarf-candidates/J234020.49-084813.3.webp
    label: "CWISE J234020.49-084813.3 · T7 (likely dip) · Legacy Surveys DR10"
  cutout_label: "Legacy Surveys DR10 colour · 67\" (N up, E left)"
  fov_arcsec: 67
  scale_label: "67\" across"
coords:
  ra_deg: 359.97301
  dec_deg: -28.166817
  epoch_mjd: null
identifiers:
- "CWISE J235953.52-280957.6"
- "CWISE J043050.49-072453.9"
- "CWISE J111646.88-233305.8"
- "CWISE J121122.23-160045.9"
- "CWISE J143401.92-065526.3"
- "CWISE J020114.67-325005.1"
- "CWISE J114142.55+592837.2"
- "CWISE J101027.39+152220.6"
- "CWISE J000415.20-213707.8"
- "CWISE J140138.51-200050.1"
- "CWISE J013425.70+333752.4"
- "CWISE J234020.49-084813.3"
summary_rows:
- label: candidates
  value: "12 with no publication found"
  dim: "8 firm dip · 4 likely dip"
- label: fitted type
  value: "T7 (10) · T8 (2), ±1 subtype"
  dim: "from stacked SPHEREx photometry, not a spectrum"
- label: methane index
  value: "R = F(3.15–3.50 µm) / F(3.83–4.20 µm) < 0.3"
  dim: "S/N ≥ 5"
- label: validation
  value: "19 of 21 known T/Y dwarfs recovered (W2 < 15.25)"
  dim: "0 of 256 stars, red sources and empty positions"
- label: brightness
  value: "W2 15.0–15.8"
  dim: "method reliable to W2 ≈ 15.2"
viewer_data:
  export_pill: "12 cold brown dwarf candidates · SPHEREx × CatWISE2020"
  plot:
    mode: scatter
    title: "Methane index against W2 brightness"
    x_label: "CatWISE2020 W2 (mag)"
    y_label: "Methane index R = F(3.15–3.50 µm) / F(3.83–4.20 µm)"
    y_ref: 0.3
    series:
    - label: "12 candidates (no publication found)"
      color: "#d4a24c"
      style: points
      points: [[15.045,0.033,0.054],[15.521,0.091,0.068],[15.338,0.048,0.071],[15.295,0.033,0.088],[15.775,0.088,0.134],[15.637,0.11,0.083],[15.529,0.055,0.12],[15.512,0.03,0.143],[15.527,-0.034,0.104],[15.798,-0.026,0.122],[15.571,0.013,0.172],[15.646,0.015,0.156]]
    - label: "Already published or typed (same pipeline)"
      color: "#6b7280"
      style: points
      points: [[14.57,0.177,0.047],[14.809,0.212,0.04],[14.867,0.147,0.054],[15.087,-0.005,0.07],[15.672,0.039,0.114],[15.529,0.084,0.08],[15.482,0.012,0.115],[15.749,-0.1,0.162],[15.043,0.219,0.074],[15.497,0.13,0.09],[15.343,0.172,0.096],[15.292,0.126,0.09],[15.406,0.163,0.108],[15.459,0.018,0.148],[15.558,-0.019,0.165],[15.626,0.017,0.15],[15.379,0.086,0.054],[15.552,-0.008,0.137],[15.542,0.037,0.066],[15.156,0.008,0.039],[15.762,0.049,0.079],[15.319,0.116,0.069],[15.28,0.033,0.089],[15.828,-0.039,0.097],[15.597,-0.148,0.117],[15.708,-0.099,0.115],[15.585,-0.204,0.18],[15.603,-0.001,0.127],[15.317,0.187,0.063],[15.624,0.191,0.06],[15.578,0.103,0.102],[15.683,0.125,0.116],[15.483,0.073,0.114],[15.614,0.116,0.141],[15.625,0.119,0.146],[15.835,-0.055,0.26]]
    - label: "Reference dwarfs (WISE 0855, 2MASS 0415)"
      color: "#1d4ed8"
      style: points
      points: [[13.82,0.38,0.122],[12.305,0.033,0.007]]
reproduce:
  command: null
  files:
  - path: findings/code/spherex-cold-dwarf-candidates/candidates.csv
    label: "The 12 candidates: CatWISE2020 position, motion, W1/W2, SPHEREx methane index, fitted type, publication status"
  - path: findings/code/spherex-cold-dwarf-candidates/candidates_photometry.json
    label: "Method, validation counts, selection funnel and per-candidate band data, as published in the Blinking Sky / Project Atlas data file"
  repo: "https://github.com/Paulhb7/blinking-sky"
  data_inputs: "SPHEREx level-2 images (DR1, QR3) read by byte range from the public NASA/IPAC IRSA bucket; CatWISE2020 positions and proper motions; Gagné et al. 2026 SPHEREx templates (Zenodo 10.5281/zenodo.19051216)."
credit:
  observed_by: "NASA/JPL-Caltech/SPHEREx (via NASA/IPAC IRSA); WISE/NEOWISE (CatWISE2020)"
  measured_by: "Paul Barbaste (H Company)"
  found_by: "Paul Barbaste (H Company), Blinking Sky — NASA Space Apps Challenge 2026 (Global Nominee)"
data:
  survey: "SPHEREx DR1 and QR3 level-2 images; CatWISE2020; Legacy Surveys DR10 (cutouts)"
  release: "SPHEREx DR1/QR3; CatWISE2020"
  usage_rules: "Public archive data. Credit NASA/JPL-Caltech/SPHEREx and NASA/IPAC IRSA."
known_check:
  date: "2026-11-14"
  sources:
  - "SIMBAD"
  - "Published brown dwarf candidate lists and spectral typings found for the other sources of the same run: Kirkpatrick et al. 2024, Meisner et al. 2020a, Karpov et al. 2025, Brooks et al. 2024, Schneider et al. 2026, Griffith et al. 2012, Carnero Rosell et al. 2019, Burgasser et al. 2025"
  result: "No publication found for these 12 in the catalogs and lists searched. Full-text literature search was not possible, so 'no publication found' does not mean unknown. One candidate (CWISE J013425.70+333752.4) has an SDSS source 1.4″ away whose nature was not checked."
reported_to: "not yet"
---

## Evidence
These are candidates. None has been confirmed by spectroscopy.

**Method.** For CatWISE2020 sources, forced photometry was measured in every SPHEREx level-2 exposure at the position propagated with the CatWISE proper motion, then stacked into bands. A cold brown dwarf is bright at 3.83–4.20 µm and nearly vanishes in the methane band at 3.15–3.50 µm. A source is selected when the index R = F(3.15–3.50) / F(3.83–4.20) is below 0.30 at S/N ≥ 5, and typed by fitting the Gagné et al. 2026 SPHEREx templates.

**Validation on known objects and controls (same pipeline).** Confirmed T/Y dwarfs with W2 < 15.25: 19 of 21 show the dip; W2 15.25–16.0: 2 of 4; W2 16.0–16.2: 0 of 4. No dip in 65 field stars, 51 fixed red sources, 24 fixed very red sources or 116 empty positions.

**Blind recovery.** Three sources of the same run were already typed from spectra (Burgasser et al. 2025 and SIMBAD) and were recovered with T5–T7 fits.

**Rejections in the same run.** The selection funnel records 35 dips, 3 of them false (a protostar whose ice absorption mimics methane, a dense core in Ophiuchus, a diffraction spike). A published candidate was also rejected because its fitted spectrum is not compatible with a type T4 or later.

## Measured
- CatWISE2020 positions (epoch 2025.9 propagation), total proper motion 0.24–0.40″/yr, W1 17.1–18.4 and W2 15.0–15.8 (values in `candidates.csv`).
- SPHEREx methane index R with uncertainty, detection S/N 5.0–12.4, number of SPHEREx exposures used (267–459).
- Cutouts: Legacy Surveys DR10 colour, 67″ (0.262″ per pixel), north up, east left.

## Inferred
- Spectral type T7 (10 candidates) or T8 (2), ±1 subtype, from template fits to stacked low-resolution SPHEREx photometry. This is not a classical spectrum.

## Confidence
Judgment call. The dip level is "firm" for 8 and "likely" for 4; the "likely" level was added after seeing the data. The method is reliable to W2 ≈ 15.2, about one in two to 16.0; several candidates are near that limit.

## Left out
- 970 extracted sources undetected and 555 blended in SPHEREx (1,681 extracted in total); the method is not usable in the Galactic plane, where most sources are blended.
- 33 sources already published as candidates without a spectrum and 3 already typed from spectra, measured with the same pipeline (grey on the plot).
- CWISE J140138.51-200050.1 is kept, but a neighbour inside the SPHEREx pixel needs watching.

## Open questions
- A near-infrared spectrum of each candidate would confirm or refute the type.
- A full-text literature search could find some of them already reported.

## Reproduce
`findings/code/spherex-cold-dwarf-candidates/candidates.csv` and `candidates_photometry.json` hold the values as published in the Blinking Sky / Project Atlas data file (`cold-dwarfs.json`, generated 2026-11-14). The browser tool that reads and stacks the SPHEREx images is at https://github.com/Paulhb7/blinking-sky (live demo: https://blinking-sky.vercel.app).

## Corrections
- 2026-12-10: the cutout of CWISE J013425.70+333752.4 was blank (Legacy Surveys DR9/DR10 have no imaging at this position). Replaced with an unWISE W1/W2 cutout (CDS hips2fits, same 67″ field, contrast-stretched); label updated.
