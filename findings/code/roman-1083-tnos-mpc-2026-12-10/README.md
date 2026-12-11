# Roman Day-1 Program 1083: 4 TNO candidates submitted to the MPC

- `PBR166_ades.psv` … `PBR500_ades.psv`: the ADES 2022 PSV files exactly as submitted to the Minor Planet Center on
  2026-12-10 (station 289, Nancy Grace Roman Space Telescope; geocentric spacecraft positions from JPL Horizons target
  -211; positions re-registered to Gaia DR3 per detector and exposure, ~8 mas rms; mid-exposure UTC). AB magnitudes
  in F106/F146 are in the remarks only (no MPC band code exists for Roman filters).
- `summary.csv` / `summary.json`: one row per object (MPC submission ID, arc, rate, PA, magnitudes, fit rms, stacked
  pixel S/N, independent shift-and-stack S/N).
- `reproduce.py`: recomputes rate, PA, arc, fit rms and median magnitudes from the ADES files (standard library only):
  `python3 findings/code/roman-1083-tnos-mpc-2026-12-10/reproduce.py`.

Raw inputs are public: per-exposure L4 catalogues (`*_cat.parquet`) and L2 calibrated images of Program 1083 pass 1
in `s3://stpubdata/roman/public/` (2026-09-30 16:20 to 2026-10-01 06:06 UTC, 120 exposures x 18 detectors).
