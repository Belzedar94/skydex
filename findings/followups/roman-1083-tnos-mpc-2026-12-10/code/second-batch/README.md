# Second MPC batch, 2026-12-10 09:22 UTC

The six ADES 2022 PSV files exactly as submitted to the Minor Planet Center (station 289, Nancy Grace Roman Space Telescope):

- `PBR281_additional_ades.psv`, `PBR352_additional_ades.psv`, `PBR500_additional_ades.psv`: additional observations of three candidates first submitted at 08:53 UTC (same trkSub).
- `PBR603_ades.psv`, `PBR327_ades.psv`, `PBR312_ades.psv`: three new faint candidates.

Rows marked `notes=K` are positions measured on sub-stacks of 6 to 10 consecutive exposures shifted along the motion; `exp` is the summed exposure time and `obsTime` the mean epoch. Each sub-stack was measured on images with a static-sky template subtracted (median of same-filter exposures more than 0.7 h away), fitted with a Gaussian, and placed on Gaia DR3 with a per-detector, per-exposure recalibration. Spacecraft positions are from JPL Horizons (target -211) at the mean epoch. No exposure already submitted was reused.

`summary.csv` lists the submission IDs, positions, filters, arcs, sky-plane rates and the rms of the residuals to one linear fit per object.
