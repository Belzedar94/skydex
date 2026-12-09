# Gaia DR4 Wide-Binary Gravity Test (Newton/GR vs. MOND)

Full calculation pipeline and derived results table for `gaia-mond-wide-binaries`.

## Files

- `step1_fetch_gbms_multiples.py` — Downloads ESA Gaia DR4 `GbmsMultiples.parquet` (102.6 MB).
- `step2_stream_rv_regions.py` — Streams 300 stratified `GaiaSourceWithRv` HEALPix regions (`parallax > 3.5 mas`) via HTTP Range column pruning (`selected_300_regions.json`).
- `step3_fetch_nss_veto.py` — Fetches `source_id` veto sets from all 7 Gaia DR4 multiplicity/NSS tables (`NssTwoBodyOrbit`, `NssAccelerationAstro`, `RvsTwoBodyOrbit`, `NssMultipleOrbits`, `NssNonLinearSpectro`, `NssResolvedPair`, `VariEclipsingBinary`).
- `step4_stream_allg_regions.py` — Streams 24 stratified `GaiaSource` all-G regions (including faint K/M dwarfs without RVs) for the RV-bias cross-check.
- `pair_engine.c` — Compiled C wide-binary pair finder with exact 3D spherical-geometry perspective correction.
- `mond_engine.c` — Compiled C Monte Carlo engine (1,000,000 orbits, `p(a) ~ a^-1.56` apocenter-weighted GR vs. QUMOND Simple/MLS with Galactic EFE + 1,000-draw bootstraps).
- `step5_analyze_gr_vs_mond.py` — Runs the full 7-table triple veto, shifted-sky chance-alignment subtraction, GR vs. QUMOND chi-squared test, and robustness cuts, writing `results.json`.
- `selected_300_regions.json` — Exact list of 300 Gaia DR4 HEALPix regions streamed.
- `results.json` — Complete derived output JSON (all bins, triple-veto breakdowns, robustness cuts, and all-G cross-check).

## Rebuild from scratch

```bash
cd findings/code/gaia-mond-wide-binaries

# 1. Compile the C engines
cc -O3 -shared -fPIC pair_engine.c -lm -o libpair_engine.so
cc -O3 -shared -fPIC mond_engine.c -lm -o libmond_engine.so

# 2. Fetch public Gaia DR4 inputs into ./data (requires numpy, pyarrow)
export MOND_DATA_DIR=./data
python3 step1_fetch_gbms_multiples.py
python3 step2_stream_rv_regions.py
python3 step3_fetch_nss_veto.py
python3 step4_stream_allg_regions.py

# 3. Run the GR vs. QUMOND analysis (writes ./results.json)
python3 step5_analyze_gr_vs_mond.py
```

Raw intermediate Parquet/NPZ caches (~200 MB total) are intentionally omitted from git; `results.json` contains the full binned outputs plotted on `skydex.org/gaia-mond-wide-binaries`.
