---
id: tic-1565264364-10yr-pulsation-mode-return
name: "10-Year Pulsation Mode Switch and Return in Gaia DR4 BLAP Candidate TIC 1565264364 (2016 to 2026)"
short_description: "Gaia DR4 + TESS capture a 10-year pulsation mode switch and return in BLAP candidate TIC 1565264364 (8.92 min)."
subtitle: "S . E2 . [OBJ] | 8.92-min f1 ON 2016-17 -> OFF Jun 2023 (f3+f4 ON) -> ON Apr 2025-Jun 2026"
claim: "ESA Gaia DR4 first listed TIC 1565264364 (Gaia DR4 4042567121931530368, G = 15.86, ~2.1 kpc) as a variable BLAP candidate (score 0.9984). Combining frozen ESA Gaia DR4 epoch photometry (2016-2019, 82 transits) with five NASA TESS 200-s FFI sectors (S66, S91, S92, S93, S104) and same-CCD control OGLE BLG688.16.858, we establish a 10-year pulsation mode switch and return: the 8.921-min mode f1 (~161.42 d^-1) was strong from late 2016 to early 2017 (65-85 mmag in joint Gaia transit-average + within-transit fits; 0/2,000 fixed-TESS shuffles; 0/300 blind shuffles across 145-180 d^-1, with wider-band rivals excluded < 2.9 sigma by TESS) and remained present at 33-36 mmag in Aug-Nov 2017 (Erratum #1), unresolved high-scatter (72-84 mmag) in 2018-2019, nearly absent in June 2023 (TESS S66, 6-7 mmag) while nearby modes f3 (8.782 min, 28.7-32.8 mmag) and f4 (8.762 min, 23.6-26.9 mmag) dominated, and dominant again at 70.5-80.5 mmag semi-amplitude (141-161 mmag peak-to-peak on unblended target T = 15.81-15.96) from April 2025 to June 2026 (S91-S93, S104). Stellar class remains E1 (candidate High-Gravity BLAP or radial-mode sdB star pending spectroscopy). Certified at S . E2 . [OBJ] by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with binding ERRATUM_2027-01-02.md beside unmodified bundle_p2_v3 (24/24 tamper PASS, 12/12 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: pulsating-variable-star
uat:
  - "Pulsating variable stars"
  - "Subdwarf B stars"
  - "Asteroseismology"
  - "Time series analysis"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/tic-1565264364-10yr-pulsation-mode-return"
coords:
  ra_deg: 274.205456
  dec_deg: -34.252855
identifiers:
  - "TIC 1565264364"
  - "Gaia DR4 4042567121931530368"
  - "OGLE BLG688.16.858"
images:
  figure: findings/assets/tic-1565264364-10yr-pulsation-mode-return/fig3_blap_population_context_and_controls.webp
  crosshair: false
  scale_label: "10-Year Mode Return (2016-2026) and Population Context for Gaia DR4 BLAP Candidate TIC 1565264364"
  cutout_label: "5-Sector TESS Mode Switching vs OGLE Control, WCS Pixel Localization & 10-Orbit Evolution, and 10-Year Gaia+TESS Mode Return"
  cutouts:
    - src: findings/assets/tic-1565264364-10yr-pulsation-mode-return/fig1_tic1565264364_mode_switching_spectra.webp
      label: "Fig 1: 5-sector TESS 200-s FFI periodograms of TIC 1565264364 vs same-CCD control OGLE BLG688.16.858 (Erratum #2: S91 is 9 Apr-7 May 2025, S92 7 May-3 Jun, S93 3-28 Jun, S104 18 May-13 Jun 2026)"
    - src: findings/assets/tic-1565264364-10yr-pulsation-mode-return/fig2_pixel_localization_and_orbit_evolution.webp
      label: "Fig 2: 9x9 TESS pixel amplitude localization locked to Gaia DR4 WCS, 10-orbit evolution across S66 to S104 (Erratum #2: S91-S93 span Apr-Jun 2025), and phase-folded waveforms"
    - src: findings/assets/tic-1565264364-10yr-pulsation-mode-return/fig3_blap_population_context_and_controls.webp
      label: "Fig 3: Verified BLAP/sdBV_r context, 2016-2026 Gaia+TESS mode return (read 31-tr 65 mmag alongside plotted 29-tr 85 mmag; Erratum #1: late-2017 f1 is detected at 33-36 mmag at Gaia's frequency), f1 shift, and multi-aperture/sky controls"
summary_rows:
  - label: certified grade
    value: "S . E2 . [OBJ]"
    dim: "Claude Opus 5.6 R1-R3 OPUS_CERTIFIED_P2_EUREKA + binding ERRATUM_2027-01-02.md"
  - label: 10-year mode return
    value: "f1 (8.92m): 65-85 -> 6-7 -> 70-80 mmag"
    dim: "Gaia 2016-17 (33-36 late 2017) -> TESS S66 Jun 2023 (f3+f4 ON) -> S91-S104 Apr 2025-Jun 2026"
  - label: attribution & class
    value: "E1: HG-BLAP or radial sdB cand."
    dim: "Gaia DR4 first BLAP listing (0.998) & proves f1 (1.45 in neighbor 1.9+/-1.9 mmag); 2.5% light in 25 in"
  - label: custody & controls
    value: "24/24 tamper PASS | 12/12 bit-exact"
    dim: "0/2,000 fixed-TESS & 0/300 blind Gaia shuffles; 16-30x brighter in red/I than OGLE-BLAP-142/148"
---

## Executive Summary

- **For astronomers:** **ESA Gaia DR4** first listed **TIC 1565264364** (`Gaia DR4 4042567121931530368`,
  `G = 15.86`, `~2.1 kpc`) as a variable `BLAP` candidate (`score = 0.9984`). Combining frozen ESA
  Gaia DR4 epoch photometry (`2016-2019`, `82` transits, including per-CCD fluxes and the `1.45"`
  neighbor) with five NASA TESS 200-s FFI sectors (`S66`, `S91`, `S92`, `S93`, `S104`) and the
  same-CCD control `OGLE BLG688.16.858` (`TIC 65594888`), we establish a **10-year pulsation mode
  switch and return** certified at **`S . E2 . [OBJ]`** by Claude Opus 5.6 across R1-R3 (with
  binding `ERRATUM_2027-01-02.md` beside untouched `bundle_p2_v3/`).
- **Plain-language summary:** A faint pulsating star about `2,100` parsecs away changed its main
  rhythm, and then changed back. Gaia caught its `8.92`-minute beat beating strongly in `2016` and
  `2017` (`65-85 mmag`, tapering to `~35 mmag` in late `2017`). By June `2023`, NASA's TESS saw
  that main beat almost gone, replaced by two slightly faster beats (`8.78` and `8.76` minutes).
  By April `2025`, the original `8.92`-minute beat had returned at full strength (`70-80 mmag`),
  and it was still dominant in June `2026`.

## 10-Year Timeline & Certified Measurements (Incorporating Binding Erratum #1-#5)

| Epoch / Instrument | Primary Mode `f1` (`8.921 min`) | Companion Modes (`f2 = 9.353m`, `f3 = 8.782m`, `f4 = 8.762m`) | Statistical Verification & Notes |
|---|---|---|---|
| **2016.25-2017.35 (Gaia DR4)** | **`64.9 +/- 6.8`** (`31 tr`) / **`85.2 +/- 6.2 mmag`** (`29 tr`) | `f3`/`f4` not excluded (`~25-40 mmag` residual limit) | Joint transit-mean + within-transit fit: `f1` #1 in `145-180 d^-1`, **`0/2,000`** fixed-TESS shuffles, **`0/300`** blind shuffles; wide-band (`24-480 d^-1`) rivals `< 2.9s` in TESS (Erratum #3). Within-transit-only search ranks `f1` 4th (`4/1,000` on `31 tr`). |
| **Aug-Nov 2017 (Gaia DR4, 18 tr)** | **`32.5-36.4 mmag`** (`~half` strength) | Unconstrained | **Binding Erratum #1:** `1/2,000` at Gaia's `161.428 d^-1`, `0/2,000` within `+/- 0.015 d^-1` of TESS `f1`. Late-2017 non-detection label in `bundle_p2_v3/` is withdrawn (94-day phase cancellation when forced to exact 2025 TESS frequency). |
| **2018-2019 (Gaia DR4, 17 tr)** | Unresolved (`72-84 mmag` scatter) | Mode unassigned | Strongly variable transit-mean scatter; cannot assign to a specific mode. |
| **Jun 2023 (TESS S66)** | **`6-7 mmag`** (`0.21-0.27 e-/s`, nearly absent) | **`f3 = 28.7-32.8`**, **`f4 = 23.6-26.9`**, `f2 = 26.8-30.7 mmag` | `f3` (`9.3-11.4s`) and `f4` (`7.6-9.0s`) dominate; S66 `f1` absence invariant to `+/- 0.06 d^-1` frequency shift. |
| **Apr 2025-Jun 2026 (TESS `S91-S93`, `S104`)** | **`70.5-80.5 mmag`** semi (**`141-161 mmag`** p2p) | `f3`/`f4` fade (`f3` overlaps in `S91` then fades); `f2` steady | **Binding Erratum #2:** `S91` 9 Apr-7 May 2025, `S92` 7 May-3 Jun, `S93` 3-28 Jun, `S104` 18 May-13 Jun 2026. Amplitudes use unblended target `T = 15.81-15.96` (catalog-`T` ref `60.1 +/- 6.3 mmag`). `f1/f2` jumps `+9.7s`, `f3/f2` & `f4/f2` drop `-4.3s`. |

## Attribution, Class (`E1`) & Controls

- **Crowding & `1.45"` Neighbor Settled for `f1`:** Gaia DR4 directly proves `f1` arises on TIC
  1565264364; the `1.45"` neighbor (`G = 16.40-16.52`, `81` transits) shows `1.94 +/- 1.87 mmag` at
  `f1` and no `720-mmag` VSX eclipse. Because Gaia DR4 ends in 2019 (Gaia DR5 may cover 2023),
  `f2, f3, f4` are tied to the target indirectly by TESS PSF localization, `< 2%` frequency
  proximity to `f1`, and anti-correlated amplitude evolution (TIC 1565264364 supplies `2.5%` of the
  light within `25"`).
- **Population Context & `E1` Class:** Pending spectroscopy, TIC 1565264364 stays honestly `E1`
  (candidate High-Gravity BLAP or radial-mode sdB star). On unblended `T = 15.81-15.96`, it is
  `16.0-18.3x` brighter than `OGLE-BLAP-142` and `26.1-29.9x` brighter than `OGLE-BLAP-148`
  (Ma et al. 2026) in matching red/I-band flux, making it an ideal spectroscopic target.
- **Binding Erratum #4 & #5:** Sub-`0.1"` coordinate positive controls were verified for the 11
  coordinate-table arXiv papers and OGLE `blap.dat` (`184` stars); SkyDex, Zenodo, and Crossref used
  text controls, and VSX used the `1.47"` neighbor. Live Harvard SIMBAD (`simbad.harvard.edu`)
  confirms `0` entries for TIC 1565264364 (VizieR remained unreachable).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-02.md` + R1-R3 Audits):** [10.5281/zenodo.25889206](https://doi.org/10.5281/zenodo.25889206)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/tic-1565264364-10yr-pulsation-mode-return/releases/tag/v1.0.0](https://github.com/Belzedar94/tic-1565264364-10yr-pulsation-mode-return/releases/tag/v1.0.0)
