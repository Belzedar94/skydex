# Rebuild the seasonal eclipse timings of TIC 66955501

From this directory, the following commands download the six archived light curves (about 3 MB total), rebuild the TESS eclipse template and both signed delay predictions, and measure usable annual timing offsets from the ground. The orbit elements and the assignment of the control orbit are inputs from the original experiment. The input URLs and SHA-256 digests are in [sources.json](sources.json).

```sh
python -m pip install numpy==2.4.4 scipy==1.17.1 pandas==3.0.3 astropy==8.0.0
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python reduce_timings.py
```

Tested with CPython 3.13. Raw files are cached in `cache/` and derived files are written to `reduced/`. Use `--cache` and `--output` to select other directories. A returned file that differs from the recorded SHA-256 raises an error identifying the file. Use `--compare PATH` with the submitted season-timings.csv to verify every survey, year, conjunction, exposure count and night count, the shifts and uncertainty within 0.00001 minute, and the sensitivity-weighted date within 0.000002 day.

- `template.csv` contains the 100-bin sector 59 TESS template (phase and relative flux). With BJD TDB 2458500.0 as phase zero, the sector 59 eclipse centers fall at phases 0.455 and 0.955.
- `scales.json` gives the signed multipliers fitted on the three TESS campaigns (sectors 59, 73, 86). The fit includes a free linear ephemeris. With three dates, this calibration alone leaves zero residual degrees of freedom.
- `season-timings.csv` contains the 48 usable measurements for the ASAS-SN difference photometry and ZTF g-band photometry. Each row measures the combined eclipses (`both`) or a single eclipse (`1` or `2`). The plot uses 13 ASAS-SN and six ZTF combined rows. The three eclipse selections overlap in exposures and must be assessed separately.
- `direct-timings.csv` contains the 39 measurements from the ASAS-SN direct photometry. This reduction reuses the same sky images as the difference photometry.

Fluxes are normalized within instrument groups. The timing fit allows a separate depth and baseline per group and bootstraps complete nights 399 times for each year. The orbit prediction is averaged over the times at which the exposure fluxes were sensitive to a time shift. ZTF times are exposure-midpoint BJD TDB at Palomar. ASAS-SN supplies the barycentric times directly.

TESS QLP supplies the sector light curves through MAST. ASAS-SN Sky Patrol v3 supplies the difference and direct photometry of star 1874576 (Shappee et al., in preparation). The difference release is 545c5a6c6a4598b7 with serve ID 323dcb2d955c0a18. The direct release is 85548276addd484b with serve ID db0f41e10a70de2f. ZTF PSF light curves were retrieved through NASA/IPAC IRSA. [TESS QLP at MAST](https://archive.stsci.edu/hlsp/qlp) · [ASAS-SN acknowledgments](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) · [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48) · [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9) · [ZTF API](https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html)
