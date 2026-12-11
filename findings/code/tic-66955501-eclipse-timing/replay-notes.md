# Reproduce the eclipse timing figure

Run these commands in the directory containing `replay.py`. Supplying a figure path is optional. With no argument the script just prints the fitted TESS coefficients, RMS timing residuals and χ² scores.

```sh
python -m pip install numpy astropy matplotlib pillow
python replay.py eclipse-clock.webp
```

## Inputs

- `orbit.json` records the catalogued periods, both comparison orbits, the three TESS timing measurements, and the signed amplitude fitted to each orbit. The target star's Gaia source ID is 194303667638420992. The control used the independently assigned Gaia source 5642134370230112768. Query `gaiadr4.nss_two_body_orbit` in the [Gaia Archive](https://gea.esac.esa.int/archive/) for either ID. Orbital periods and periastron offsets are in days, the argument of periastron is in degrees, and the radial velocity semiamplitude is in km/s. The periastron offset is relative to JD 2457936.875 TCB. TESS campaign times are BJD TDB minus 2457000.
- `archive_products` in the JSON contains URLs and SHA-256 digests for the three QLP FITS files (sectors 59, 73 and 86), ASAS-SN Sky Patrol V3 source 1874576 (difference and direct photometry), and the original IRSA ZTF cone search. The two ZTF g-band objects are 703109300007834 and 1743102400005114. [MAST QLP](https://archive.stsci.edu/hlsp/qlp) · [ASAS-SN data acknowledgements](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) · [IRSA ZTF light curves](https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html)
- `season-timings.csv` contains the usable ASAS-SN difference-image and ZTF seasonal timing measurements. Each row gives the survey, calendar year, eclipse selection (`both`, `1` or `2`), slope-weighted effective BJD TDB, fitted eclipse-template shift in minutes, central 68% timing half-width from resampling entire nights, and counts of usable frames and nights. The original measurement uses a sector-59 template folded on the catalogued 0.65428038-day period, with phase zero BJD TDB 2458500. Rows for the two individual eclipses and the joint fit reuse observations.
- `orbit_min` and `control_min` are the signed delay predictions integrated at the actual exposure dates, weighted by each observation's sensitivity to a timing shift. An instantaneous delay evaluated at the mean date can differ from the predicted seasonal average. The smooth figure curve shows the instantaneous prediction.

## Timing test

The replay independently solves Kepler's equation for each TESS campaign and recovers both signed delay coefficients by fitting an epoch, linear trend and orbital scale. Three campaigns constrain these three parameters exactly. Only the two archived ground surveys test how well the models predict other observations.

In each ground survey, the linear, Gaia and control models each fit their own epoch and linear trend using the same dates, shifts and timing errors. The orbit phases and amplitudes stay fixed at their Gaia and TESS values. Rows on the figure show observed shifts after subtracting the Gaia model's fitted linear terms. RMS is the unweighted root mean squared seasonal residual in minutes. χ² weights each squared residual by the inverse timing variance. The two surveys have independent ephemeris zero points.

The 12-target ASAS-SN test required five usable seasons and improvements of at least nine in χ² relative to both alternatives. For TIC 66955501, χ² for linear/Gaia/control is 52.82/7.73/581.35 across 13 seasons. The targeted ZTF follow-up gives 17.61/2.58/35.92 across six seasons. The available ZTF single-eclipse series are too short to score separately. These comparisons provide no survey-wide false-alarm rate.
