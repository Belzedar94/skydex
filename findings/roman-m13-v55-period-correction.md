---
id: roman-m13-v55-period-correction
name: "M13 V55 (V1580 Her) — Period Correction from 58.3272 to 56.05759 min"
short_description: "Correcting the catalog period of M13 pulsator V55 (V1580 Her) from 58.33 to 56.06 min using Roman and ZTF"
claim: "The cataloged 58.3272-minute (0.0405050 d) period of the M13 SX Phoenicis pulsator V55 (V1580 Her, AAVSO VSX OID 2217114, Gaia DR3 1328057081095055488) is a +1 cycle/day sampling alias; joint analysis of 1,193 native ZTF difference images (714 nights, 2,873-day baseline) and 1,438 space-based Roman WFI F146 exposures (Program 1055) establishes the true period at 56.05755–56.05759 min (0.03892885–0.03892888 d)."
claim_type: refinement
status: candidate
kind: variable-star-period-correction
known_host: true
moving: false
discoverer: "Valentin Horner (@ValXp)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutout: null
  cutout_label: "Pan-STARRS1 live cutout · M13 V55 / V1580 Her (N up, E left)"
  fov_arcsec: 24
  survey: ps1
  blink_surveys: ["ps1", "legacy", "dss2"]
coords:
  ra_deg: 250.452012
  dec_deg: 36.437174
  epoch_mjd: 61315.5
identifiers:
  - "V1580 Her"
  - "Cl* NGC 6205 SAW V55"
  - "Gaia DR3 1328057081095055488"
  - "VSX OID 2217114"
summary_rows:
  - label: revised period
    value: "56.05755–56.05759 min (0.03892885–0.03892888 d)"
    dim: "local 95% bootstrap 56.05752–56.05758 min (f = 25.687888 c/d); removes +1.00270 c/d daily alias from VSX 0.0405050 d (58.3272 min)"
  - label: Roman alias break
    value: "0.1 ± 0.5 min Oct–Nov phase alignment"
    dim: "1,438 Roman WFI F146 exposures (703 Oct + 735 Nov, PID 1055) vs 14.4 / 15.3 / 20.6 min mismatches for published / solar / sidereal aliases"
  - label: ZTF baseline
    value: "1,193 native difference images across 714 nights"
    dim: "2,873.1-day baseline (895+17 zg, 256 zr, 25 zi); 0/161 displaced spatial controls match power; beats published family on 569 unseen nights"
  - label: crowding check
    value: "Attributed cleanly to V55 (36.0 vs 2.2 & 1.0)"
    dim: "simultaneous Gaia-neighbor PSF fits across 1,183 ZTF images vs neighbors at 1.67″ & 1.90″; Roman position 0.010″–0.021″ from Gaia DR3"
  - label: catalog status
    value: "AAVSO VSX OID 2217114 still lists 0.0405050 d"
    dim: "verified 2026-12-10 UTC; original period from Deras et al. (2019, MNRAS 486, 2791 Table 2); absent from Ngeow et al. (2023) Table 1"
  - label: AI disclosure
    value: "Fully AI-researched & AI-authored"
    dim: "Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
viewer_data:
  export_pill: "M13 V55 (V1580 Her) · 809 unseen ZTF zg epochs folded at 56.05759 min vs 58.3272 min"
  plot:
    mode: phase
    x_label: "Phase (T0 = 2459269.98218 BJD_TDB)"
    y_label: "ZTF zg difference flux (zp=25, median-subtracted)"
    y_ref: 0.0
    legend_pos: bottom-right
    series:
    - label: "Corrected period P = 56.05759 min (809 unseen ZTF zg epochs, 20 median bins ±1σ)"
      color: "#2563eb"
      style: points
      points:
      - [0.025, 22.58, 6.2]
      - [0.075, 15.06, 4.92]
      - [0.125, -5.46, 4.72]
      - [0.175, 3.81, 4.88]
      - [0.225, -13.09, 4.65]
      - [0.275, -29.02, 4.81]
      - [0.325, -34.98, 6.06]
      - [0.375, -47.01, 4.21]
      - [0.425, -46.58, 5.73]
      - [0.475, -39.77, 5.58]
      - [0.525, -51.33, 6.8]
      - [0.575, -42.9, 5.11]
      - [0.625, -46.42, 5.72]
      - [0.675, -33.42, 4.28]
      - [0.725, -32.21, 4.26]
      - [0.775, -7.6, 3.38]
      - [0.825, 4.64, 3.66]
      - [0.875, 7.66, 4.71]
      - [0.925, 11.0, 6.06]
      - [0.975, 31.95, 5.19]
    - label: "Published alias P = 58.3272 min (same 809 ZTF zg epochs, 20 median bins ±1σ)"
      color: "#dc2626"
      style: points
      points:
      - [0.025, -4.07, 4.79]
      - [0.075, -20.39, 6.98]
      - [0.125, -23.22, 5.55]
      - [0.175, -22.88, 6.16]
      - [0.225, -28.12, 5.57]
      - [0.275, -32.96, 7.62]
      - [0.325, -26.25, 6.21]
      - [0.375, -20.76, 5.54]
      - [0.425, -18.12, 4.47]
      - [0.475, -14.23, 5.61]
      - [0.525, -24.04, 8.66]
      - [0.575, -18.38, 7.4]
      - [0.625, -9.26, 6.66]
      - [0.675, -10.61, 7.02]
      - [0.725, -13.76, 8.51]
      - [0.775, -11.19, 6.4]
      - [0.825, -23.63, 5.32]
      - [0.875, -30.41, 8.28]
      - [0.925, -10.94, 10.32]
      - [0.975, -15.8, 7.53]
reproduce:
  command: null
  files:
    - path: findings/code/roman-m13-v55-period-correction/ztf-frozen-validation.csv
      label: "All 809 unseen-night ZTF zg validation measurements comparing corrected vs published period families"
    - path: findings/code/roman-m13-v55-period-correction/V55-daily-alias.csv
      label: "Roman PID 1055 (703 Oct + 735 Nov F146 exposures) alternating-hour alias validation across PSF and aperture photometry"
    - path: findings/code/roman-m13-v55-period-correction/ztf-period.json
      label: "Full 1,193-image / 714-night ZTF period search and alias comparison summary"
  repo: null
  data_inputs: "Public NASA/STScI Roman WFI commissioning Program 1055 F146 (2026 Oct 2 & Nov 4–5, https://stpubdata.s3.amazonaws.com/roman/public/1055/) and public IRSA ZTF science-minus-reference difference images (fields 680 & 1721, zg/zr/zi)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI commissioning Program 1055, STScI/MAST public archive) and Zwicky Transient Facility (IRSA public archive)"
  measured_by: "Fully AI-researched and AI-analyzed by Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
  found_by: "Fully AI-discovered and AI-authored by Butler AI (OpenAI GPT-6.2 Astra & Google Gemini agents); human sponsor/submitter: Valentin Horner (@ValXp)"
data:
  survey: "NASA Roman Space Telescope WFI Commissioning + Zwicky Transient Facility (ZTF)"
  release: "Roman Public Commissioning Program 1055 (Dec 2026) + IRSA ZTF Difference Imaging Archive"
  usage_rules: "Public STScI/MAST Roman commissioning data and public IRSA ZTF data; derived photometry and timing tables are permitted for public sharing."
known_check:
  date: "2026-12-10"
  sources:
    - "AAVSO VSX (OID 2217114 / V1580 Her — verified still listing 0.0405050 d)"
    - "SIMBAD (Cl* NGC 6205 SAW V55 / Gaia DR3 1328057081095055488)"
    - "Literature check: Deras et al. (2019, MNRAS 486, 2791 Table 2) and Ngeow et al. (2023, arXiv:2303.07554 Table 1, where V55 is absent)"
  result: "Known SX Phe variable whose published 58.3272-min period remains uncorrected in AAVSO VSX and published literature as of 2026-12-10."
reported_to: "not yet"
---

> **AI Research & Authorship Disclosure:** This catalog period correction, all Roman and ZTF photometric/timing analyses, crowding tests, catalog checks, and this write-up were **fully AI-researched and AI-authored** by Butler AI (using OpenAI GPT-6.2 Astra and Google Gemini agents) operating on public NASA Roman Space Telescope and IRSA ZTF archival data. **Valentin Horner (`@ValXp`)** is the human sponsor and submitter of this entry.

## Evidence

- **Space-based Roman WFI alias break (Program 1055, 1,438 exposures):** Uninterrupted space-based Roman WFI F146 time series in October (`703` clean exposures, 2026 Oct 2) and November (`735` clean exposures, 2026 Nov 4–5) with definitive BCRS barycentric timing decisively break both ground-based daily aliases:
  - The corrected `56.05759 min` (`0.03892888 d`) period aligns October and November Roman maxima to **0.1 ± 0.5 min** (alternating 1-hour held-out median absolute residuals of `9.2` and `5.2 mmag` in the small aperture).
  - By contrast, the published period (`58.3272 min`), the solar-day alias, and the sidereal-day alias produce **14.4 (± 7.8) min**, **15.3 min**, and **20.6 min** phase mismatches between October and November respectively (published held-out residuals `15.5` and `15.2 mmag`).
  - Independent single-epoch Roman fits already recover `55.87 min` (Oct, `a04`) and `55.93 min` (Nov, `a04`) without any ground-based prior.
- **Full 7.9-year ZTF native difference-imaging confirmation (1,193 images / 714 nights):**
  - Across `1,193` usable IRSA ZTF science-minus-reference difference images spanning `714` nights (`2,873.1 d`; `895+17 zg`, `256 zr`, `25 zi`), the blind `20–30 c/d` peak is `56.05759 min` (`power = 0.3937` vs `0.2829` for the published family and `0.0211` for the exact published period).
  - **0/161** displaced spatial control positions in the M13 field match this periodogram power.
  - A frozen 48-night model beats the published family on **569 unseen nights** (`MAD 22.3` vs `24.8` vs `32.0` constant; mean nightly gain `2.2` zp25 units, 95% CI `0.7–3.7`).
  - On a separate 474-night holdout (`646` images), ground-based ZTF alone strongly favors `56.0576 min` over the solar-day alias (`MAD 23.2` vs `26.7`; 95% CI `3.0–6.1`) while leaving a narrow margin against its own sidereal-day alias (`MAD 23.2` vs `24.0`; mean nightly gain `1.33`, 95% CI `−0.04` to `+2.70`, including zero)—illustrating directly why single-site ground data alone suffer daily aliasing and why the joint Roman + ZTF proof is essential.
- **Crowding and astrometric attribution:** Simultaneous pixel-integrated PSF fits including Gaia DR3 neighbors across `1,183` ZTF images attribute the in-phase signal cleanly to V55 (`36.0 [33.0, 39.1]` vs `2.2 [−0.1, 4.5]` and `1.0 [−1.7, 3.5]` for neighbors at `1.67″` and `1.90″`). Roman source centroids match Gaia DR3 `1328057081095055488` propagated to 2026 within `0.010″–0.021″`.
- **2016 epoch back-projection:** Back-projecting `44,065` cycles from the ZTF `zg` maximum (`2459269.98218 BJD_TDB`) to Deras et al. (2019)'s 2016 maximum (`2457554.5817 HJD`, converted to `2457554.58248 BJD_TDB`) agrees to **0.04 min** (95% CI `−1.70` to `+1.75 min`).

## Measured

- **Target:** `V1580 Her` / `Cl* NGC 6205 SAW V55` / `Gaia DR3 1328057081095055488` / `AAVSO VSX OID 2217114` (`SXPHE` in globular cluster M13 / NGC 6205).
- **Coordinates (ICRS, J2000 from Gaia DR3 `pmRA = −3.355`, `pmDec = −2.926 mas/yr`):** `RA = 250.452012°`, `Dec = +36.437174°` (`16h 41m 48.48s, +36° 26′ 13.8″`).
- **Published VSX period (Deras et al. 2019, MNRAS 486, 2791, Table 2):** `0.0405050 d` (`58.3272 min`, `f = 24.68831 c/d`).
- **Corrected period:**
  - Wide `0.1–80 c/d` simultaneous ZTF fit: `0.03892885 d` (`56.05755 min`, `f = 25.687888 c/d`; local 95% bootstrap `56.05752–56.05758 min` = `0.03892883–0.03892887 d`).
  - Blind `20–30 c/d` ZTF peak: `0.03892888 d` (`56.05759 min`).
  - Frequency offset from published period: `+1.00270 c/d` (1 sidereal cycle/day alias).
- **Reference maximum light (895 ZTF `zg` field-680 images, 613 nights):** `T0 = 2459269.98218 BJD_TDB` (95% CI `2459269.98173–2459269.98264`).

## Inferred

We infer that the `0.0405050 d` (`58.3272 min`) period in Deras et al. (2019) and AAVSO VSX OID `2217114` is a `−1 c/d` ground-based sampling alias of the true `0.03892885–0.03892888 d` (`56.05755–56.05759 min`) pulsation period. No physical period change (`dP/dt`) is claimed.

## Confidence

Very high confidence (computed from independent space-based Roman Oct+Nov phase alignment of `0.1 ± 0.5 min` vs `14.4–20.6 min` for all competing aliases, `0/161` spatial control matches in ZTF, and `0.04 min` agreement when back-projecting `44,065` cycles to the 2016 discovery epoch).

## Left out

- 23 of 1,229 requested IRSA ZTF archive products were unavailable or failed download; 13 of 1,206 acquired images failed quality/mask checks, leaving `1,193` usable ZTF images across `714` nights.
- The original 2016 IAC80 discovery photometry from Deras et al. (2019) could not be directly refitted because the archived FTP data files are 0 bytes.

## Open questions

- Direct refit of the original 2016 IAC80 light curve (if recovered from the authors) would verify the exact alias structure in the discovery dataset, though back-projection of the corrected ephemeris already matches the published 2016 maximum to `0.04 min`.
- Downstream submission of this verified period revision to AAVSO VSX (OID `2217114`) is pending so VizieR `B/vsx/vsx` updates automatically.

## Reproduce

- Derived validation tables are attached under `findings/code/roman-m13-v55-period-correction/`:
  - `ztf-frozen-validation.csv`: all 809 unseen-night ZTF `zg` validation rows (`bjd_tdb`, `measured`, `constant`, `published_family`, `plus_one_family`, `published_exact`, `plus_one_exact`).
  - `V55-daily-alias.csv`: Roman PID 1055 October (`n=703`) and November (`n=735`) alternating-hour validation across PSF, `a04`, and `a08` apertures.
  - `ztf-period.json`: full 1,193-image / 714-night ZTF period search and alias comparison statistics.
- Public raw Roman Program 1055 exposures are hosted at `https://stpubdata.s3.amazonaws.com/roman/public/1055/` (e.g., `L2/r0105501001001003001_0001_wfi11_f146_cal.asdf`, `L4/r0105501001001004002_0002_wfi02_f146_cat.parquet`, `L4/r0105502001001008001_0004_wfi14_f146_cat.parquet`); ZTF difference images are publicly archived at IRSA (fields `680` and `1721`).

## Corrections

- 2026-12-10: Initial submission to Skydex.
