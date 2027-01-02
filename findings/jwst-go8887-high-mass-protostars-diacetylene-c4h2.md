---
id: jwst-go8887-high-mass-protostars-diacetylene-c4h2
name: "JWST GO 8887: Diacetylene (C4H2, 15.925 um) in At Least Three High-Mass Protostars & G11.92 MM1/MM3 CO2 Geometry"
short_description: "JWST GO 8887 MIRI MRS detects diacetylene (C4H2 15.925 um) in at least 3 high-mass protostars plus MM1/MM3 CO2 lobes."
subtitle: "S . E2 . [PHYS] | 101899 (ext. em.), G19.01-0.03 (core abs.), G11.92_mm (compact em. near MM1) | P(J) ladder"
claim: "Analyzing 17 public JWST Cycle 4 GO 8887 MIRI MRS IFU pointings (PI Yuan Chen; 13 high-mass protoclusters; we found no earlier astrophysics report of C4H2 in high-mass protostars, filling the gap noted in van Gelder+2024 Fig. 11; SkyDex no-industrial-gas-in-webb-spectra uf6.csv previously listed C4H2 in an automated screening fit for 101899 and G19.01-0.03 while disclaiming gas identification), we confirm diacetylene (C4H2, 15.925 um) in at least three high-mass protostar fields: (1) 101899 (G23.01-0.41, extended emission brightest to the southwest, Ring/Inner 1.47 +/- 0.22, referee full-sky search 16.4 sd, 0/111 blind); (2) G19.01-0.03 (compact core absorption, Ring/Inner 0.15 +/- 0.06, referee sky search -9.1 sd, 0/111); and (3) G11.92-0.61_mm (compact emission ~0.7 to 1.0 arcsec SSW of MM1, r<=0.45 arcsec +16.5 to +18.2 sd, referee sky search 19.7 sd, 0/111; neutral whole-field shape caveat disclosed). All three pass 4/4 L2b dithers, raw N ln(RSS) cool-gas (50-150 K) shape tests, v_LSR alignment, 16.18 um hot-band lower limits (>2.57x to >8.78x vs <=0.82 LTE), and the temperature-independent 12CO2 P(J=42..62) ladder test ruling out pumped CO2 P(52). As a certified supporting result, in G11.92-0.61 the 14.98 um CO2 absorption belongs to MM3 (0/109 blind) and the CO2 emission belongs to two bipolar lobes NE and SW of MM1 (79%-90% in NE+SW along PA=44 deg, matching the 45-52 deg SMA 12CO(3-2) outflow of Ilee+2016). Certified at S . E2 . [PHYS] by Claude Opus 5.6 (xhigh) R1-R3 -> VERDICT: OPUS_CERTIFIED_P2_EUREKA with mandatory ERRATUM_2027-01-02.md (6 items) beside unmodified bundle_p2_v3 (26/26 tamper PASS, 12/12 bit-exact cold replay)."
claim_type: detection
status: confirmed
known_host: true
kind: protostar
uat:
  - "Massive stars"
  - "Protostars"
  - "Astrochemistry"
  - "Infrared spectroscopy"
  - "Interstellar molecules"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2027-01-02"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/jwst-go8887-high-mass-protostars-diacetylene-c4h2"
coords:
  ra_deg: 278.667875
  dec_deg: -9.010678
identifiers:
  - "G23.01-0.41"
  - "101899"
  - "G19.01-0.03"
  - "G11.92-0.61 MM1"
  - "JWST GO 8887"
images:
  figure: findings/assets/jwst-go8887-high-mass-protostars-diacetylene-c4h2/fig3_hitran2024_three_c4h2_detections_and_pj_ladder.webp
  crosshair: false
  scale_label: "JWST GO 8887: Diacetylene (C4H2, 15.925 um) Confirmed in At Least Three High-Mass Protostars + Temperature-Independent CO2 P(J) Ladder"
  cutout_label: "Multi-Core CO2 Geometry (G11.92 MM1/MM3 & G35.03), C4H2 Extent & Ice Gradients, Three Confirmed C4H2 Detections & P(J) Ladder, and COM/CO2 Ices"
  cutouts:
    - src: findings/assets/jwst-go8887-high-mass-protostars-diacetylene-c4h2/fig1_multicore_co2_geometry_and_mm1_outflow.webp
      label: "Fig 1: G11.92-0.61 MM3 CO2 absorption + MM1 NE-SW bipolar CO2 lobes (Erratum 4/6: PA 52 deg is SMA 12CO(3-2) from Ilee+2016, not ALMA; NE+SW 79%-90%) and G35.03+0.35 (Erratum 1: CM1 absorption + two eastern lobes, origin not established)"
    - src: findings/assets/jwst-go8887-high-mass-protostars-diacetylene-c4h2/fig2_c4h2_extent_and_population_tomography.webp
      label: "Fig 2: 101899 extended C4H2 (Ring/Inner 1.47 +/- 0.22 vs compact G19.01 0.15 +/- 0.06), core vs outer CO2, 15.2 um CO2 ice gradient (Erratum 2: 11/13 p=0.0012 excl. IRAS16071_mm; 12/13 p=0.0004 in bundle; MM1-excl. triangle), and CO2-H2 S(1)"
    - src: findings/assets/jwst-go8887-high-mass-protostars-diacetylene-c4h2/fig3_hitran2024_three_c4h2_detections_and_pj_ladder.webp
      label: "Fig 3: Raw N ln(RSS) shape tests for all 3 confirmed C4H2 sources (101899, G19.01-0.03, G11.92-0.61_mm spot ~0.7-1.0 arcsec SSW of MM1), temp.-independent CO2 P(J=42..62) ladder, 0/94 blind nulls + 4/4 L2b dithers (Erratum 6: +15.2 mJy is full-field), and 14.165 um H13CN"
    - src: findings/assets/jwst-go8887-high-mass-protostars-diacetylene-c4h2/fig4_com_ices_and_co2_annealing.webp
      label: "Fig 4: 6.5-7.6 um COM ice sequence, 7.24 vs 7.40 um scatter with 5,000-draw shared-anchor shuffle null (p_shuf = 0.038), and 15.2 um CO2 thermal-annealing double peak"
summary_rows:
  - label: certified grade
    value: "S . E2 . [PHYS]"
    dim: "Claude Opus 5.6 R1-R3 OPUS_CERTIFIED_P2_EUREKA on 21 MAST cubes + 6-item ERRATUM_2027-01-02.md"
  - label: 3 confirmed c4h2 sources
    value: "101899 (16.4sd) | G19.01 (-9.1sd) | G11.92_mm (19.7sd)"
    dim: "0/111 full-sky blind windows; 4/4 L2b dithers; temp.-independent CO2 P(J=42..62) ladder excludes pumped CO2"
  - label: g11.92 mm1/mm3 co2 geometry
    value: "MM3 core abs. + MM1 NE-SW bipolar lobes"
    dim: "97.6% of MM3 ring faces MM1; 79%-90% NE+SW along PA=44 deg matching SMA 45-52 deg (Ilee+2016)"
  - label: custody & replay
    value: "26/26 tamper PASS | 12/12 bit-exact"
    dim: "43.97 MiB unmodified bundle_p2_v3, 0 B stderr, 285 MB peak RAM; SkyDex uf6.csv screening note disclosed"
---

## Executive Summary & Upfront Disclosures

- **Upfront Credits & Disclosures:** Data come from public **JWST Cycle 4 GO 8887** (PI Yuan Chen;
  17 public MIRI MRS pointings across 13 high-mass protoclusters). **van Gelder et al. (2024,
  `arXiv:2410.01636`, Fig. 11)** explicitly noted the lack of `C4H2` detections in high-mass
  protostars; we found no earlier astrophysics report of `C4H2` (`15.925 um`) in high-mass
  protostars across arXiv, Crossref, DataCite, EuropePMC, and 5 full-text JWST papers. We also
  explicitly disclose that SkyDex's `no-industrial-gas-in-webb-spectra` (`uf6.csv`) previously
  listed `"C4H2 100 K +50"` (diacetylene) in an automated screening fit for both `101899` and
  `G19.01-0.03`, while disclaiming gas identification and performing no 3D/dither/rival analysis.
- **Plain-language summary:** Diacetylene (`C4H2`), a carbon-chain hydrocarbon molecule seen in
  low-mass protostars and Saturn's moon Titan, had no published astrophysics detections in massive
  baby stars. Analyzing 17 public JWST MIRI 3D spectral cubes from GO 8887, we confirm cool
  `C4H2` (`15.925 um`) in **at least three** massive star-forming regions: extended emission
  brightest to the southwest in `101899` (`G23.01-0.41`), compact core absorption in `G19.01-0.03`,
  and compact emission `~0.7` to `1.0 arcsec` SSW of the deeply embedded massive protostar
  `G11.92-0.61 MM1` (which also launches bipolar `14.98 um CO2` emission lobes aligned with its
  known SMA molecular outflow, next to the absorbing neighbour `MM3`).

## Certified Measurements (`bundle_p2_v3` + Mandatory `ERRATUM_2027-01-02.md`)

| Confirmed `C4H2` Source | Morphology & Position | Blind Sky Search (`0/111`) & L2b Dithers | Temp.-Independent `12CO2 P(J=42..62)` Ladder |
|---|---|---|---|
| **`101899` (`G23.01-0.41`)** | Extended emission, brightest SW (`Ring/Inner = 1.47 +/- 0.22` bundle, `1.60 +/- 0.23` referee) | **`16.4 sd` (`0/111`)**; `4/4` dithers (`+13.9` to `+20.4 mJy`); raw shape `+6.4`; `16.18 um` LL `> 2.57x` | **`P(52) = +22.6`** vs neighbours **`-0.5 +/- 1.0 mJy`** (rules out pumped `CO2`) |
| **`G19.01-0.03`** | Compact core absorption (`Ring/Inner = 0.15 +/- 0.06`) | **`-9.1 sd` (`0/111`)**; `4/4` dithers (`-20.5` to `-22.6 mJy`); raw shape `+18.0`; `16.18 um` LL `> 2.78x` | **`P(52) = -22.7`** vs neighbours **`-0.4 +/- 0.9 mJy`** (rules out pumped `CO2`) |
| **`G11.92-0.61_mm`** | Compact emission `~0.7-1.0"` SSW of `MM1` (`~0.5"` abs. astrometry unc.; neutral whole-field shape `-1.7` disclosed) | **`19.7 sd` (`0/111`)**; `r<=0.45"` `+16.5/+18.2 sd`; whole-field `4/4` dithers (`+13.3` to `+16.1 mJy`); spot shape `+5.7/+7.1`; LL `> 7.87x` | **`P(52) = +9.6` to `+10.0`** vs neighbours **`-0.1 +/- 0.1 mJy`** (rules out pumped `CO2`) |

- **Certified Supporting Result (`G11.92-0.61` `MM1`/`MM3` `CO2` Geometry):** `MM3` shows `14.98 um`
  `CO2` absorption (`0/109` blind), while `97.6%` of `MM3`'s `1-3"` ring emission faces `MM1` (`3.9"`
  south), and `83%` of `G11.92_mm` `CO2` lies within `2.5"` of `MM1` (`79%-90%` in NE+SW lobes
  along `PA = 44 deg`, matching the `45-52 deg` SMA `12CO(3-2)` outflow of **Ilee et al. 2016,
  `arXiv:1608.05561`**).
- **Mandatory Erratum (`ERRATUM_2027-01-02.md`):** Published alongside untouched `bundle_p2_v3/` and
  verbatim `OPUS56_AUDIT_R1.md`, `OPUS56_AUDIT_R2.md`, & `OPUS56_AUDIT_R3.md`, recording all six
  Opus R3 Section 5 corrections (`G35.03+0.35` two eastern lobes with origin not established;
  `IRAS16071_mm` center giving `11/13 p = 0.0012` vs `12/13 p = 0.0004` `CO2` ice trend;
  `Boonman+2003 A&A 399, 1047 & 1063`; SMA `Ilee+2016` axis; `7` `E1` leads with `IRAS16272_IR`
  `-4.0 sd` strongest in bundle; `G11.92_mm` full-field dither scope, `0.7-1.0"` offset, `79%-90%`).
- **Permanent Zenodo Archive (`v1.0.0`, unmodified `bundle_p2_v3/` + `ERRATUM_2027-01-02.md` + R1-R3 Audits):** [10.5281/zenodo.25891265](https://doi.org/10.5281/zenodo.25891265)
- **Public GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/jwst-go8887-high-mass-protostars-diacetylene-c4h2/releases/tag/v1.0.0](https://github.com/Belzedar94/jwst-go8887-high-mass-protostars-diacetylene-c4h2/releases/tag/v1.0.0)
