---
id: lofar-dr3-j0902-4534-orc
name: "J0902+4534 (368 x 277 kpc Hollow Odd Radio Circle in LoTSS DR3)"
short_description: "Novel 368x277 kpc thin-shell hollow Odd Radio Circle in z=0.3952 group WH24 J090207.4+453344 (LoTSS DR3 + DR2)"
subtitle: "4 independent LOFAR nights · 12/12 sectors >=+2.86σ · beats 12p FR-II by ΔBIC=+16.98 · 0/30 extended-double/blank nulls · α<-0.99"
claim: "Discovery of J0902+4534 (RA 135.52388 deg, Dec +45.56835 deg), a previously unrecognized 69.0 x 51.9 arcsec (368 x 277 kpc at z_spec = 0.3952) thin-shell hollow elliptical Odd Radio Circle in LOFAR LoTSS DR3 (144 MHz, S_144 = 19.02 mJy) and independent LoTSS DR2 (19.34 mJy), anchored in low-mass galaxy group WH24 J090207.4+453344 (M500 = 0.80e14 Msun, Ngal = 8, radio-quiet BCG, plus central r=22.06 galaxy 4.5 arcsec from center). PyBDSF shattered the ultra-diffuse rim into 3 DR3 / 7 DR2 detached fragments with zero optical ID or ring recognition; zero hits in De Gasperin+2026, Mostert+2024, Norris/Koribalski/Gupta, PSZ2, 2RXS, eRASS1, SIMBAD radio, or skydex. Thin hollow shell (sigma/R = 0.27, interior +0.38 sigma, 4/4 narrow +/-20 deg cardinal wedges edge-brightened W/N/E/S to +3.37/+3.05/+2.45/+4.81 sigma, 300/360 deg >=1.5 sigma at 6 arcsec, 12/12 30-deg sectors >=+2.86 sigma at 20 arcsec) decisively beats fair 8p symmetric elliptical double (dBIC=+27.38 DR3 / +17.31 DR2), uncrippled 12p elliptical double (+16.98 DR3 / +11.51 DR2), 3-Gaussian asterism (+70.49), and Gaussian halo (+239.57), and survives masking the 3 faint non-AGN CatWISE coincidences (+16.00 vs FR2_SYM8p / +7.01 vs FR2_12p; 6/9 >=5 sigma knots IR-empty). Independently verified across 4 separate observing nights (Aug 2018-Feb 2019; pairwise annulus Pearson r = 0.60-0.92), undetected in FIRST/NVSS/VLASS (alpha < -0.99), with 0/30 matched-model false positives across 15 real extended diffuse LoTSS doubles (max dBIC=-76.75) and 15 blank-sky patches (max=-7.84). Complementary group-merger shock / revived fossil-bubble kinematics alongside canonical ORC physics are explicitly noted."
claim_type: discovery
status: candidate
kind: odd-radio-circle
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/lofar-dr3-j0902-4534-orc"
coords:
  ra_deg: 135.52388
  dec_deg: 45.56835
identifiers:
  - "J0902+4534"
  - "ILTJ090205.30+453439.3"
  - "ILTJ090207.99+453422.4"
  - "ILTJ090204.56+453343.1"
  - "WH24 J090207.4+453344"
images:
  figure: findings/assets/lofar-dr3-j0902-4534-orc/J0902_4534_orc_hero.webp
  crosshair: false
  scale_label: "LOFAR LoTSS DR3 6″ & DR2 6″ intensity, Legacy DR10 + 6″ contours, single-night P134+44, 4-cardinal edge-brightening, and 0/30 matched nulls"
  cutout_label: "J0902+4534 Odd Radio Circle (368 x 277 kpc at z_spec=0.3952) P2 Verification"
  cutouts:
    - src: findings/assets/lofar-dr3-j0902-4534-orc/J0902_4534_orc_hero.webp
      label: "J0902+4534: LoTSS DR3 & DR2 6″ maps, Legacy DR10 overlay, single-night P134+44, 4-cardinal radial profile, and 0/30 extended-double + blank nulls"
summary_rows:
  - label: geometry & scale
    value: "69.0″ × 51.9″ (368 × 277 kpc)"
    dim: "z_spec = 0.3952 group WH24 J090207.4+453344 (M500 = 0.80e14 Msun); thin shell σ/R = 0.27, interior +0.38σ"
  - label: 2d model win
    value: "ΔBIC = +27.38 (8p) · +16.98 (12p FR2)"
    dim: "Independent DR2 +17.31 / +11.52; 12/12 sectors >=+2.86σ (20″); survives masking 3 CatWISE coincidences"
  - label: nights & spectrum
    value: "4 LOFAR nights (r up to 0.915) · α < -0.99"
    dim: "S_144 = 19.02 mJy (DR3) / 19.34 mJy (DR2); undetected in FIRST/NVSS (3σ < 1.98 mJy) & VLASS"
  - label: null calibration
    value: "0 / 30 Matched FP (extended FR2s + blank)"
    dim: "15 real diffuse LoTSS doubles (max ΔBIC = -76.75) + 15 blank patches (max = -7.84); 28 SHA-256 files"
---

## Summary

We report the discovery of **`J0902+4534`** (`RA = 135.52388°`, `Dec = +45.56835°`), a previously unrecognized, ultra-diffuse, thin-shell hollow elliptical **Odd Radio Circle (ORC)** measuring `69.0″ × 51.9″` (**`368 × 277 kpc`** at the spectroscopic redshift `z_spec = 0.3952` of galaxy group `WH24 J090207.4+453344`, `M500 = 0.80 × 10^14 Msun`).

Because its interior is genuinely empty (`+0.38σ` at `6″`) and its thin shell has ultra-low surface brightness (`0.25–0.50 mJy/beam`), standard PyBDSF source-finding shattered the ring into **3 detached DR3 rim arcs** (`ILTJ090205.30+453439.3`, `ILTJ090207.99+453422.4`, `ILTJ090204.56+453343.1`) and **7 detached DR2 fragments** (`Shimwell et al. 2022`) with zero optical ID (`Hardcastle et al. 2023`) and zero prior ORC/cluster/literature matches across `De Gasperin et al. 2026`, `Mostert et al. 2024`, `Norris`, `Koribalski`, `Gupta`, `PSZ2`, `2RXS`, `eRASS1`, `SIMBAD`, `arXiv`, or `OpenAlex`.

## Independent Hostile P2 Verification (`5/5 Offline Gates`)

1. **Thin Hollow Shell Beats Competing Physical Models (`r = 0″–65″`, Zero Core Masking):** `sigma/R = 0.27` with all four narrow `±20°` cardinal wedges rising sharply from an empty center (`W: -0.78->+3.37σ`, `N: -1.05->+3.05σ`, `E: +0.48->+2.45σ`, `S: +0.90->+4.81σ`), `300°/360° >= 1.5σ` (`6″`), and `12/12` `30°` sectors `>= +2.86σ` (`20″`). Outperforms a fair 8-param symmetric double (`ΔBIC = +27.38` DR3 / `+17.31` DR2), an uncrippled 12-param elliptical two-lobe model (`+16.98` DR3 / `+11.51` DR2), a 3-Gaussian asterism (`+70.49`), and a Gaussian halo (`+239.57`).
2. **CatWISE2020 Rim-Asterism Kill-Test:** `6/9` `>=5σ` `6″` rim knots have zero optical/mid-IR counterparts; masking `7″` around the 3 faint non-AGN CatWISE coincidences still leaves thin ring favored by `ΔBIC = +16.00` (vs 8p double) and `+7.01` (vs 12p double).
3. **4 Independent Observing Nights (`Aug 2018 – Feb 2019`):** Confirmed across separate LOFAR pointings `P137+47`, `P134+44` (`+4.97σ`), `P138+45` (`+3.41σ`), and `P133+47` (`r = 0.60–0.92`).
4. **Ultra-Steep Spectrum:** `S_144 = 19.02 mJy` (`P_144 ~ 1.1 × 10^25 W/Hz`), undetected in FIRST, NVSS (`3σ UL = 1.98 mJy`), and VLASS → **`α(144->1400 MHz) < -0.99`**.
5. **Matched-Model Nulls (`0/30` FP):** `0/15` real extended diffuse LoTSS doubles (`max ΔBIC = -76.75`, `median = -3,246.85`) and `0/15` same-tile blank-sky patches (`max = -7.84`). Note: complementary group-merger shock / revived fossil-bubble kinematics are transparently discussed alongside canonical ORC physics.

## Reproducibility & Archive

- **GitHub (`v1.0.0`, 28 SHA-256 raw files, `verify_offline.py` 5/5 PASS):** https://github.com/Belzedar94/lofar-dr3-j0902-4534-orc
- **Zenodo DOI:** https://doi.org/10.5281/zenodo.25198113
