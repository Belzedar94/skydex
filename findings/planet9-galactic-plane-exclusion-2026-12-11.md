---
id: planet9-galactic-plane-exclusion-2026-12-11
name: "Multi-Wavelength Galactic-Plane Planet Nine Completeness & Exclusion Map (446.1 deg² Optical + 401.3 deg² Mid-IR)"
short_description: "446.1 deg² PS1 + 41.0 deg² DECam + 401.3 deg² WISE Galactic-plane P9 null (88-100% recall, 0 movers)"
claim: "A four-channel multi-wavelength Planet Nine search across the crowded Galactic-plane aphelion blind spot (|b| <= 12°, RA 60°–116°, Dec +4°–+28°) finds zero surviving outer-Solar-System candidates across 446.1 deg² of Pan-STARRS1 DR2 (2,061 tiles; 184/208 = 88.5% synthetic linking recall at 300–700 AU), 41.0 deg² of unified PS1 + DECam NSC DR2 + MPC ITF (132 tiles; 27/27 = 100.0% cross-survey recall at 320–720 AU), 401.3 deg² of CatWISE2020 + calibrated unWISE W2 FITS optical dropouts (1,254 FITS-vetted), and 1983 IRAS -> 2006 AKARI far-IR cross-matches (27,939 pairs). One serendipitous Class I protostar outburst (WISEA J063409.55+082319.0) was recovered in the mid-IR channel and published separately."
claim_type: null-result
kind: planet-nine-exclusion-map
moving: false
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: "findings/assets/planet9-galactic-plane-exclusion-2026-12-11/sky_coverage.webp"
  cutout_label: "Multi-wavelength Galactic-plane exclusion footprint (N up, E left)"
  crosshair: false
  scale_label: "RA 59°–112°, Dec +1°–+32° (|b| <= 12° Galactic plane)"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "PS1 DR2 Galactic Plane (C1 Core + South + North)"
  - "NOIRLab DECam NSC DR2 + PS1 DR2 + MPC ITF (C2 Unified)"
  - "CatWISE2020 + unWISE W2 FITS (C3 Mid-IR)"
  - "IRAS PSC + AKARI FIS (C4 Far-IR)"
summary_rows:
  - label: PS1 GP optical (C1)
    value: "446.1 deg² (2,061 tiles)"
    dim: "3,020,069 orphan detections · |b| <= 12° · 0/12 raw links survived"
  - label: C1 linking recall
    value: "184/208 (88.5%)"
    dim: "300–700 AU (95.2% at 300–500 AU; 68.3% at 700 AU) given >=5 PS1 epochs"
  - label: Unified DECam+PS1 (C2)
    value: "41.0 deg² (132 tiles)"
    dim: "523,968 detections (209,302 DECam r~24 + 314,639 PS1) · 0/5 survived"
  - label: C2 cross-survey recall
    value: "27/27 (100.0%)"
    dim: "320–720 AU split 2 F51 + 2 W84 + 1 G96 (no single survey >=4 nights)"
  - label: Mid-IR FITS (C3)
    value: "401.3 deg² (406 boxes)"
    dim: "1,254 dropouts FITS-vetted · 0 P9/T-Y dwarfs (1 YSO outburst)"
  - label: Far-IR (C4)
    value: "23-yr IRAS→AKARI"
    dim: "7,820 IRAS × 10,598 AKARI · 18 pairs vetted · 0 P9"
viewer_data:
  export_pill: "Galactic-Plane Planet Nine Null · 446.1 deg² PS1 (88.5% recall) · 41.0 deg² DECam+PS1 (100% recall) · 401.3 deg² WISE FITS"
  plot:
    mode: scatter
    x_label: "Injected Planet Nine heliocentric distance r (AU)"
    y_label: "End-to-end orbit-linking recall (given >=5 catalog detections)"
    y_min: 0
    y_max: 1.05
    legend_pos: bottom-left
    series:
      - label: "C1 PS1 DR2 Galactic Plane (|b|<=12°, 2,061 tiles, 184/208 = 88.5%, binomial 1σ)"
        color: "#0ea5e9"
        style: line+points
        points: [[300.0, 0.9535, 0.0321], [400.0, 0.9762, 0.0235], [500.0, 0.9268, 0.0407], [600.0, 0.878, 0.0511], [700.0, 0.6829, 0.0727]]
      - label: "C2 Unified PS1+DECam+ITF (132 tiles, 27/27 = 100.0% cross-survey)"
        color: "#f59e0b"
        style: line+points
        points: [[320.0, 1.0], [420.0, 1.0], [520.0, 1.0], [620.0, 1.0], [720.0, 1.0]]
reproduce:
  command: "python3 findings/code/planet9-galactic-plane-exclusion-2026-12-11/analyze_exclusion.py"
  files:
    - path: "findings/code/planet9-galactic-plane-exclusion-2026-12-11/analyze_exclusion.py"
      label: "Recomputes all campaign totals, distance-binned completeness, and vetting tallies"
    - path: "findings/code/planet9-galactic-plane-exclusion-2026-12-11/tile_completeness.csv"
      label: "Machine-readable catalog of all 2,061 C1 tiles, 132 C2 tiles, and 406 C3 boxes"
    - path: "findings/code/planet9-galactic-plane-exclusion-2026-12-11/vetted_candidates.json"
      label: "Full vetting ledger for all 17 optical hits, 12 C3 FITS triggers, and 18 C4 far-IR pairs"
  data_inputs: "Public Pan-STARRS1 DR2 MeanObject & Detection catalogs (MAST), NOIRLab Source Catalog DR2 (DECam), MPC Isolated Tracklet File, CatWISE2020 (IRSA), unWISE AllWISE/NEOWISE-R W2 FITS coadds, IRAS PSC v2.1, and AKARI FIS BSC v2"
credit:
  observed_by: "Pan-STARRS1, CTIO/DECam (NOIRLab NSC DR2), WISE/NEOWISE, IRAS, and AKARI (public archives)"
  measured_by: "Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl)"
data:
  survey: "PS1 DR2 + DECam NSC DR2 + MPC ITF + CatWISE2020/unWISE + IRAS/AKARI"
  release: "Public archival releases (2010–2026)"
  usage_rules: "Public archival catalog and FITS coadd data; all derived per-tile completeness and vetting tables are published here."
known_check:
  date: "2026-12-11"
  sources:
    - "Pan-STARRS1 DR2 Detection API (raw per-epoch span and intra-night motion vetting)"
    - "Calibrated 2010 Cryo (allwise) vs 2015–2020 (neo7 - neo1) unWISE W2 FITS pixel differencing"
    - "Gaia DR3, SIMBAD (Harvard TAP), VizieR, and Skydex findings archive (checked 2026-12-11)"
  result: "Bounded null result: 0 surviving Planet Nine or cold brown dwarf candidates across all four channels. One serendipitous mid-IR Class I protostar outburst (WISEA J063409.55+082319.0) recovered by C3 was independently vetted and published at skydex.org/wisea-j063409-class1-outburst."
reported_to: "Skydex null-result completeness archive (2026-12-11); no Solar System discovery to submit to MPC"
---

## Evidence

The strongest remaining unexplored parameter space for a distant super-Earth ("Planet Nine"; Brown & Batygin 2021, 2024) lies where its predicted aphelion path crosses the crowded Galactic plane in Orion, Taurus, Gemini, and Monoceros (`RA ~ 60°–116°`, `Dec ~ 0°–+34°`, `|b| <= 12°`), where high stellar density and extinction degrade single-survey optical searches. We executed four complementary, calibrated archival channels targeting this exact region:

1. **Channel C1 — Pan-STARRS1 DR2 Galactic Plane Optical Linker (`446.1 deg²`, `2,061` tiles):**
   - Queried PS1 DR2 `MeanObject` sparse single-band orphan detections (`2 <= nDetections <= 6`, `nStackDetections = 0`, `qualityFlag & 36 != 0`) across `0.28°`-radius tiles (`0.48°` grid step) covering `C1 Core` (`741/741` tiles, `160.5 deg²`), `C1 South` (`812/812` tiles, `176.2 deg²`), and `C1 North` (`508` completed tiles, `112.0 deg²`), totaling **`3,020,069`** catalog detections inside `|b| <= 12°`.
   - Linked 5-night, `>=3`-opposition outer-Solar-System orbits (`150–900 AU`, JPL DE440 barycentric ephemeris, `RMS <= 0.35"`–`0.60"`).
   - **Matched epoch-shifted control:** Shuffling detection nights produced **`35`** false multi-opposition links across `2,061` tiles, compared with **`12`** raw links in the real data — immediately demonstrating that the raw real yield is consistent with background coincidence noise.
   - **Raw exposure vetting:** Checking every constituent PS1 `objID` against the raw per-exposure `PS1 DR2 detection.csv` table killed **`12/12`** real links (`0` survivors): every link contained either multi-year stationary stars (`28.9–1,420.2` day spans masquerading as sparse `MeanObject` rows) and/or fast intra-night main-belt asteroids (`0.71"–0.98"` shift over `~17 min`, `>20×` faster than a `>150 AU` body).
   - **Blind synthetic Planet Nine injection-recovery:** On every 10th tile (`n = 208` tiles), we injected a bound synthetic Planet Nine (`r = 300, 400, 500, 600, 700 AU`, `5` epochs spanning `2010–2014`, `0.08"` Gaussian astrometric noise, `v_mag = 21.5 ± 0.12`) directly into the real crowded Galactic-plane catalog. Overall recovery is **`184/208 = 88.5%`**, peaking at **`95.2%`** (`120/126`) across `300–500 AU` and tapering smoothly to **`68.3%`** at `700 AU`.

2. **Channel C2 — Unified Cross-Survey `PS1 DR2 + NOIRLab DECam NSC DR2 + MPC ITF` (`41.0 deg²`, `132` tiles):**
   - Fused `314,639` PS1 DR2 (`F51`), `209,302` DECam NSC DR2 (`W84`, `class_star >= 0.5`, single-epoch depth `r ~ 23.5–24.0`), and `27` MPC ITF slow tracklets (`<= 5"/hr`) across `132` overlapping `0.35°`-radius tiles (`RA 68.5°–84.5°, Dec +5.5°–+12.5°`; `33` additional requested tiles failed with transient NOIRLab TAP JDBC errors and are excluded from all totals).
   - **True cross-hemisphere synthetic recovery:** Every 5th tile (`n = 27` tiles) received a synthetic Planet Nine (`r = 320–720 AU`) split across **`2` PS1 (`F51`) + `2` DECam (`W84`) + `1` ITF (`G96`)** nights so **no single survey had `>= 4` detections alone**. Recovery was **`27/27 = 100.0%`** (95% one-sided binomial lower bound `> 89.5%`).
   - **Real vs. control:** `5` raw real links vs. `12` matched epoch-shifted control links; **`5/5`** real links were rejected by raw PS1 `detection.csv` vetting (`0` survivors).

3. **Channel C3 — CatWISE2020 + Calibrated `2010` vs `2015–2020` unWISE `W2` FITS (`401.3 deg²`, `406` boxes):**
   - Scanned `406` `1°×1°` boxes (`6` TAP timeout boxes excluded) for cold moving thermal-IR sources (`W2 SNR >= 6.0`, `W1 - W2 >= 1.5`, `PM >= 0.08"/yr`, `PM SNR >= 5.5`), finding `2,135` raw cold movers and `1,633` uncatalogued optical dropouts absent from PS1 DR2 (`2.5"`) and Gaia DR3 (`4.0"`).
   - Every optical dropout (`1,254` sources) was directly vetted on calibrated `2010` Cryo (`allwise`) vs. `2015–2020` (`neo7 - neo1`) unWISE `W2` FITS cutouts: `863` `STATIONARY_STAR`, `362` `GHOST_OR_NO_SOURCE`, `17` `MISALIGNED_SHIFT`, and **`12` `VERIFIED_MOVER`** triggers.
   - All `12` FITS-triggered sources were visually inspected on 2010, 2015–2020, and difference FITS images: `11` were crowded-field centroid jumps, bright-star spikes, or mild stationary variables, and `1` (`0980p090_b0-012258`) was a genuine **`2.15-mag` (`35.3σ`) Class I protostar outburst (`WISEA J063409.55+082319.0`)** published separately at `https://skydex.org/wisea-j063409-class1-outburst`. **Zero** cold brown dwarfs or moving thermal-IR Planet Nine counterparts survived.

4. **Channel C4 — 23-Year Far-IR Cross-Match (`1983 IRAS PSC` → `2006 AKARI FIS`):**
   - Cross-matched `7,820` IRAS (`60/100 µm`) and `10,598` AKARI FIS sources across `RA 60°–116°, Dec 0°–+34°` (`27,939` motion-compatible pairs). Multi-wavelength and visual vetting of the top `18` candidates cleared `100%` as obscured AGN/blazars (`6`), Galactic stars/YSOs (`4`), active stars (`3`), Zone-of-Avoidance galaxy `Z 116-4`, cold `~18 K` Taurus molecular cirrus, or IRAS `60 µm` upper-limit artifacts (`0` Planet Nine candidates).

---

## Measured

### 1. Channel-by-Channel Coverage & Null Yield

| Channel | Footprint (exact spherical union) | Tiles / Boxes | Detections / Sources | Synthetic Linking Recall | Matched Control | Raw Real Hits | Verified Survivors |
|---|---|---:|---:|---:|---:|---:|---:|
| **C1 Core** (PS1 DR2, `Dec +12.2°..+23.8°`, `|b|<=10°`) | `160.5 deg²` | 741 | 1,186,709 | 64/75 (85.3%) | 6 | 3 | **0** |
| **C1 South** (PS1 DR2, `Dec +4.2°..+11.9°`, `|b|<=12°`) | `176.2 deg²` | 812 | 1,041,718 | 74/82 (90.2%) | 9 | 4 | **0** |
| **C1 North** (PS1 DR2, `Dec +24.2°..+28.1°`, `|b|<=12°`) | `112.0 deg²` | 508 | 791,642 | 46/51 (90.2%) | 20 | 5 | **0** |
| **C1 Combined (unique union)** | **`446.1 deg²`** | **2,061** | **3,020,069** | **184/208 (88.5%)** | **35** | **12** | **0** |
| **C2 Unified** (`PS1 + DECam NSC DR2 + ITF`) | **`41.0 deg²`** | **132** | **523,968** | **27/27 (100.0%)** | **12** | **5** | **0** |
| **C3 Mid-IR** (`CatWISE2020 + unWISE W2 FITS`) | **`401.3 deg²`** | **406** | **2,135 cold / 1,254 FITS** | pixel-verified | — | 12 FITS triggers | **0** *(1 YSO outburst)* |
| **C4 Far-IR** (`1983 IRAS → 2006 AKARI`) | `RA 60°–116°, Dec 0°–+34°` | full box | 7,820 × 10,598 | multi-λ vetted | — | 18 vetted | **0** |

### 2. Distance-Binned Synthetic Linking Completeness (`C1` & `C2`)

**C1 PS1 DR2 Galactic Plane (`|b| <= 12°`):**

| Heliocentric Distance `r` | Recovered / Injected | Recall (± 1σ binomial) |
|---|---:|---:|
| `300 AU` | 41 / 43 | **95.3% ± 3.2%** |
| `400 AU` | 41 / 42 | **97.6% ± 2.4%** |
| `500 AU` | 38 / 41 | **92.7% ± 4.1%** |
| `600 AU` | 36 / 41 | **87.8% ± 5.1%** |
| `700 AU` | 28 / 41 | **68.3% ± 7.3%** |

**C2 Unified Cross-Survey (`PS1 + DECam + ITF`):**

| Heliocentric Distance `r` | Recovered / Injected | Recall |
|---|---:|---:|
| `320 AU` | 6 / 6 | **100.0%** |
| `420 AU` | 6 / 6 | **100.0%** |
| `520 AU` | 6 / 6 | **100.0%** |
| `620 AU` | 5 / 5 | **100.0%** |
| `720 AU` | 4 / 4 | **100.0%** |

### 3. Disposition of All 17 Optical Raw Multi-Opposition Hits (`C1` + `C2`)

| Campaign | Tile ID | First-Obs `(RA, Dec)` | Fitted `r` | Orbit RMS | Max Single-`objID` Span | Max Intra-Night Shift | PS1 `detection.csv` Verdict |
|---|---|---|---:|---:|---:|---:|---|
| C1_Core | `84.1512_+13.6800` | 84.4350°, +13.7077° | 222.4 AU | 0.2596" | 1420.21 d | 0.958" | Rejected (`ok=False`) |
| C1_Core | `94.5255_+13.6800` | 94.7399°, +13.6295° | 174.7 AU | 0.2972" | 300.19 d | 0.748" | Rejected (`ok=False`) |
| C1_Core | `92.4016_+22.8000` | 92.2640°, +22.8381° | 177.7 AU | 0.3227" | 591.39 d | 0.97" | Rejected (`ok=False`) |
| C1_South | `88.0545_+6.6400` | 87.9645°, +6.5850° | 212.1 AU | 0.3134" | 307.23 d | 0.897" | Rejected (`ok=False`) |
| C1_South | `88.5585_+7.1200` | 88.7329°, +7.2073° | 381.3 AU | 0.3118" | 367.98 d | 0.81" | Rejected (`ok=False`) |
| C1_South | `88.5808_+7.6000` | 88.8760°, +7.5972° | 468.3 AU | 0.3347" | 1094.06 d | 0.969" | Rejected (`ok=False`) |
| C1_South | `89.0650_+7.6000` | 88.8760°, +7.5972° | 468.3 AU | 0.3347" | 1094.06 d | 0.969" | Rejected (`ok=False`) |
| C1_North | `73.0489_+25.6800` | 72.6888°, +25.6831° | 153.9 AU | 0.3498" | 777.07 d | 0.976" | Rejected (`ok=False`) |
| C1_North | `72.0827_+26.6400` | 72.0919°, +26.3806° | 284.0 AU | 0.2247" | 1410.23 d | 0.707" | Rejected (`ok=False`) |
| C1_North | `72.6197_+26.6400` | 72.7508°, +26.3725° | 150.9 AU | 0.3381" | 28.87 d | 0.834" | Rejected (`ok=False`) |
| C1_North | `71.6452_+27.6000` | 71.7457°, +27.8455° | 250.1 AU | 0.318" | 1411.19 d | 0.933" | Rejected (`ok=False`) |
| C1_North | `71.6968_+28.0800` | 71.6098°, +27.8375° | 343.4 AU | 0.346" | 1428.04 d | 0.919" | Rejected (`ok=False`) |
| C2_Unified | `76.000_+7.480` | 75.9157°, +7.5277° | 349.1 AU | 0.1448" | 592.35 d | 0.254" | Rejected (`ok=False`) |
| C2_Unified | `74.524_+6.480` | 74.7105°, +6.4387° | 153.6 AU | 0.2839" | 0.01 d | 0.97" | Rejected (`ok=False`) |
| C2_Unified | `82.523_+6.000` | 82.7899°, +6.1132° | 232.0 AU | 0.3335" | 708.07 d | 1.434" | Rejected (`ok=False`) |
| C2_Unified | `83.470_+11.520` | 83.3927°, +11.5957° | 308.4 AU | 0.3285" | 0.01 d | 0.846" | Rejected (`ok=False`) |
| C2_Unified | `77.000_+7.520` | 77.1406°, +7.5924° | 486.2 AU | 0.2341" | 354.01 d | 1.049" | Rejected (`ok=False`) |

---

## Inferred

- **What this null excludes (bounded):**
  - Inside the **`446.1 deg²`** Galactic-plane PS1 footprint (`tile_completeness.csv`), any bound Planet Nine at `r = 300–700 AU` bright enough to yield `>= 5` single-epoch PS1 DR2 sparse detections (`r_PS1 <= ~21.5–21.8`) across `>= 3` oppositions is excluded at **`88.5%`** linking completeness (**`95.2%`** across `300–500 AU`).
  - Inside the **`41.0 deg²`** Orion/Taurus DECam + PS1 overlap (`C2`), any bound Planet Nine at `r = 320–720 AU` producing `>= 5` combined single-epoch detections across PS1 (`r <= ~21.8`), DECam NSC DR2 (`r <= ~23.5–24.0`), and/or MPC ITF across `>= 3` oppositions is excluded at **`100.0%` (`27/27`, 95% lower bound `> 89.5%`)** cross-survey linking completeness.
  - Across the **`401.3 deg²`** CatWISE2020 + unWISE FITS footprint (`C3`), uncatalogued warm self-luminous super-Jupiters or cold T/Y brown dwarfs with `W2 <= ~16.5`, `W1 - W2 >= 1.5`, `PM >= 0.08"/yr`, and no PS1/Gaia optical counterpart are excluded down to the FITS `2010 -> 2015–2020` pixel-motion threshold (while demonstrating live sensitivity to high-amplitude mid-IR transients via the serendipitous recovery of `WISEA J063409.55+082319.0`).
- **What this null does NOT exclude:**
  - Because `C1`/`C2` synthetic injections measure **catalog-level orbit-linking completeness conditional on `>= 5` single-epoch catalog detections**, they do **not** exclude a fainter Planet Nine below single-epoch catalog limits (e.g., `V ~ 22.0–24.0` outside the `41.0 deg²` DECam overlap, or `V > 23.5–24.0` inside it — corresponding to a `~5–6 M_Earth`, `R ~ 2–3 R_Earth`, low-albedo ice giant beyond `~500–650 AU`).
  - A cold `T_eff ~ 40–50 K` ice giant is far fainter than CatWISE2020's `W2 ~ 16.5` limit at `4.6 µm`, so `C3` constrains warm planetary-mass/brown-dwarf interlopers (`T_eff >= ~350–400 K`) rather than a `45 K` Planet Nine.

---

## Confidence

- **High (computed) for the bounded exclusion claim:** Every area (`446.1`, `41.0`, `401.3 deg²`) is computed directly from the spherical union of completed tiles/boxes in `tile_completeness.csv`; every completeness point (`184/208` C1, `27/27` C2) is measured by blind injection into the live crowded Galactic-plane catalogs; every raw optical link (`17/17`) has an explicit raw PS1 `detection.csv` rejection receipt in `vetted_candidates.json`; and all `12/12` `C3` FITS triggers were visually inspected on raw `2010` vs `2015–2020` unWISE FITS stamps.

---

## Left out

- **Incomplete / errored tiles explicitly excluded from totals:**
  - `33` of `165` requested `C2 Unified` tiles failed with transient NOIRLab DataLab TAP JDBC errors (`CannotGetJdbc`) and are excluded from the `41.0 deg²` total.
  - `6` CatWISE TAP timeout boxes are excluded from the `401.3 deg²` total.
  - The northernmost `C1 North` strip (`Dec +28.1°–+34.0°`, remaining `~592` tiles) and the remaining `C3` boxes (`~746` boxes) are still actively processing and are **not** claimed as excluded in this snapshot.
- **Single-epoch catalog completeness:** Pixel-level detection efficiency in PS1 DR2 and DECam NSC DR2 near bright Galactic-plane stars (`|b| < 3°`) was not independently re-measured via image-level PSF injection; our quoted `88.3%` and `100.0%` curves strictly represent **orbit-linking recall given `>= 5` catalog detections**.

---

## Open questions

1. **Deeper optical coverage across the Galactic plane (`r ~ 23.5–25.0`):** Pushing full-plane Galactic-latitude coverage (`|b| <= 12°`) to `r ~ 24.5` via Vera C. Rubin Observatory LSST and multi-epoch DECam/HSC shift-and-stack will close the `V = 21.8–24.5` gap left by single-epoch PS1 DR2.
2. **Completion of `C1 North` (`Dec +28°–+34°`) and `C3` (`1,152 deg²`):** Ongoing scans will extend this exact exclusion ledger across the remaining northern Galactic-plane strip and will be logged as a follow-up or update once complete.

---

## Reproduce

Run the standalone verification script against the committed per-tile completeness table and vetting ledger:

```bash
python3 findings/code/planet9-galactic-plane-exclusion-2026-12-11/analyze_exclusion.py
```

All `2,061` `C1` tiles, `132` `C2` tiles, and `406` `C3` boxes are archived in `findings/code/planet9-galactic-plane-exclusion-2026-12-11/tile_completeness.csv`, enabling any researcher to test whether a candidate Planet Nine ephemeris falls inside our excluded Galactic-plane footprint. Live progress of the ongoing northern extension is mirrored at `https://astro.dziban.net/`.

---

## Corrections

- `2026-12-11`: Initial publication of the four-channel Galactic-plane Planet Nine completeness and bounded exclusion map.
