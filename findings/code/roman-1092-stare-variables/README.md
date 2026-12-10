# Roman program 1092 stare: 10 eclipsing-binary candidates

Supporting files for `findings/roman-1092-stare-variables.md`. Everything here is derived from public data.

## Files

| File | Content |
|---|---|
| `catalog.csv` | The 10 candidates, one row each: designation, position, F184 magnitude, type, period, epoch, amplitude or depth, evidence tier, search statistics, aperture/PSF agreement, pixel-test numbers, catalogue matches. |
| `lead_lightcurve.csv` | Lead object (Gaia DR4 5222578389675365888): 104 exposures. |
| `members_lightcurves.csv` | The other nine candidates, same quantities (no image-level column). |
| `recompute_lead.py` | Recomputes the lead object's period, epoch, amplitude, split-half check and the aperture / PSF / image-level comparison. Standard library and numpy only. |
| `known_check_log.csv` | Every catalogue lookup made on 2026-12-10 (UTC): object, source, endpoint, radius, status (`reached` or `failed`), result, detail. Canary rows show that each query path returns a known variable. |

Run from the repository root:

```
python3 findings/code/roman-1092-stare-variables/recompute_lead.py
python3 findings/code/roman-1092-stare-variables/recompute_lead.py --points
```

## Data access

Public NASA Roman Space Telescope commissioning data, program 1092 ("CAR-218: Parallels to CGI Limited HOWFSC Test"), one visit, filter F184, 104 exposures of 306.76 s on 18 detectors, 2026-11-12 09:16 to 2026-11-13 00:59 UT. Anonymous HTTPS, no account:

```
https://stpubdata.s3.amazonaws.com/roman/public/1092/L4/r0109202001001001001_<EEEE>_wfi<NN>_f184_cat.parquet   per-exposure source catalogue
https://stpubdata.s3.amazonaws.com/roman/public/1092/L2/r0109202001001001001_<EEEE>_wfi<NN>_f184_cal.asdf      calibrated image
```

`<EEEE>` is the four-digit exposure number (the `exposure` column of the light-curve files; 104 values between 0001 and 0442) and `<NN>` the detector, 01 to 18.

Catalogue columns used: `x_psf`, `y_psf` (matching and centroid tests), `psf_flux`, `aper04_flux` (the two light curves), `warning_flags`, `psf_flags`, and from one reference exposure `ra`, `dec`, `psf_flux_err`, `aper04_flux_err`, `sharpness`, `is_extended`, `fwhm`, `image_flags` (hot and warm pixel bits 2048 and 4096), `psf_gof`. Exposure mid-times come from the catalogue metadata. The Parquet files store columns uncompressed, so single columns can be read with HTTP range requests; nothing needs to be downloaded whole. From the images only 15 x 15 pixel windows around each star and its comparison stars were read.

## Method

1. **Light curves.** Sources are matched between exposures by PSF position. Each flux is divided by the star's median and by a per-exposure zero point from about 540 non-variable stars per detector; on detectors where it helps, a small intra-pixel term is removed. 77,120 sources were tracked and 68,631 searched.
2. **Errors.** The catalogue errors are too small for bright stars. The error bars in the CSV files are empirical: the median scatter of the non-variable stars within 0.25 mag on the same detector, multiplied by a per-exposure factor that follows how noisy each exposure was for stars of that brightness.
3. **Search.** Lomb-Scargle periodogram (0.18 to 12 h), box search for single dips (3 to 30 consecutive exposures), box least squares for periodic eclipses, flares and linear trends, each on both fluxes with agreement required.
4. **Controls.** The same searches on time-shuffled and sign-inverted light curves of the 67,420 quiet stars (reduced chi-square below 2 in both fluxes) set the thresholds. Blind recovery of the Gaia eclipsing binaries in the field and injection of box-shaped dips into calibrated light curves measure what the search finds. The injections do not pass through source extraction, calibration or the vetoes.
5. **Vetoes.** Single-pixel profile, extended source, detector edge, saturation, neighbour within 5 pixels, flux tied to centroid, aperture/PSF depth ratio outside 0.6 to 1.67, signal shared by comparison stars or neighbours, centroid shift above 4 sigma.
6. **Pixel test.** Aperture photometry on the calibrated images with flagged pixels removed, with the brightest pixel removed, in two disjoint halves of the pixels, and pixel by pixel against a smooth template; three comparison stars from the same image block.
7. **Periods.** Contact-binary shapes: weighted two-harmonic Fourier fit for the wave period, doubled for the orbital period; four-harmonic fit for the range and the time of minimum; errors from 300 residual-bootstrap refits. Eclipses: one trapezoid per eclipse (mid-time, depth, total duration, flat part); period from the spacing of eclipses where more than one was seen.
8. **Second telescope.** DECam i-band single-epoch measurements of 2015-03-01 from the NOIRLab Source Catalog DR2, differential against up to 12 stars within 100 arcsec.

## Columns

`lead_lightcurve.csv`: `exposure`; `mjd_utc_mid` (exposure mid-time, MJD, assumed UTC); `bjd_tdb` (barycentric, for an observer at the centre of the Earth; Roman is up to 5 light-seconds away); `hours` since the first exposure; `flux_psf`, `err_psf` (PSF-fit flux relative to the star's median, and its 1-sigma error); `flux_ap`, `err_ap` (0.4 arcsec aperture); `flux_pix` (independent aperture photometry on the calibrated image, same normalisation); `flag` (bit 0 saturated, bits 1 and 2 PSF-fit flags).

`catalog.csv`: `ra_deg`, `dec_deg` are from the Roman catalogue (ICRS, epoch 2026.87); `ra_j2000`, `dec_j2000` are the positions quoted in the entry, with their source in `j2000_position_source`. `amp_or_depth_pct` is peak to peak in percent of mean flux for type EW and eclipse depth in percent for type EA. `aperture_over_psf` is the ratio of the amplitude or depth measured in the two fluxes. `pixel_over_catalogue` is the amplitude from image photometry divided by the catalogue amplitude. `ls_power_*` and `dip_snr_*` are the search statistics in each flux. Evidence tiers: A = variability also seen in DECam data of 2015; B = repeats within the Roman night, Roman pixels only; C = single eclipse, Roman pixels only.

F184 magnitudes are AB, from the mean catalogue flux; no colour term to any standard band was applied.
