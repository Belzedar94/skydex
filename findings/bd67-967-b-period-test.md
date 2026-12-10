---
id: bd67-967-b-period-test
name: Later observations disfavor the 478-day orbit of BD+67 967 B
short_description: Later velocities favor a multi-year orbit for the fainter member of this known quadruple
claim: Unblended Gaia velocities acquired after the DR3 window reject the 478-day orbit used by the Multiple Star Catalog
  for BD+67 967 B. A calibrated resolved LAMOST epoch also favors the published DR4 multi-year orbit at one phase.
claim_type: model comparison
status: candidate
kind: spectroscopic-binary-orbit
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 251.20597614607652
  dec_deg: 66.77848649900683
  epoch_mjd: 57936.375
identifiers:
- BD+67 967 B
- WDS 16448+6647
- AG 206
- Gaia DR4 1636366188837668480
- TYC 4196-1371-2
- 2MASS J16444941+6646412
summary_rows:
- label: Older orbit
  value: 478.486 d
- label: Gaia DR4 alternative
  value: 1,666.48 d
reproduce:
  files:
  - path: findings/code/bd67-967-b-period-test/external-predictions.json
    label: External predictions
  - path: findings/code/bd67-967-b-period-test/historical-period-checks.json
    label: Historical period checks
  - path: findings/code/bd67-967-b-period-test/independent-astrometry-fits.csv
    label: Independent astrometry fits
  data_inputs: Retrieve Gaia DR3 and DR4 orbit rows and public DR4 epoch astrometry and radial velocities for the stated source.
    Refit the two period hypotheses after excluding blended visits and score the later RVS subset. Retrieve the cited LAMOST
    medium-resolution visit and use the simultaneous plate-star ensemble to correct each arm.
credit:
  observed_by: Gaia DR4
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - June 2026 Multiple Star Catalog and the two Gaia releases
  - SIMBAD aliases and bibliography
  - Exact component and period searches by Gaia, WDS, Tycho and 2MASS identifiers
  - Resolved public LAMOST MRS catalogue and observation metadata
  result: Both published orbit alternatives are prior art. The completed checks found no earlier account of the temporal holdout
    falsification or calibrated LAMOST comparison. SBX queries returned archive errors, which limit checked coverage.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Comparative orbit test.** Gaia velocities acquired after the DR3 observing window strongly disfavor the 478.486-day solution that the June 2026 Multiple Star Catalog lists for BD+67 967 B (Gaia DR4 `1636366188837668480`). A resolved LAMOST velocity in 2022 also favors the Gaia DR4 multi-year trajectory at one phase. Gaia DR4 already publishes the 1,666.209-day combined orbit. The apparent new result is the direct comparison on later spectra and the calibrated ground-based check. [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/) · [Gaia DR4 orbit catalogue](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html).

## Distinguishing the two orbits

Sixteen valid unblended Gaia RVS observations after the DR3 cutoff give χ² of 273.5 for the published 478-day shape and 9.16 for the 1,666.48-day DR4 astrometric-only shape, each with a fitted signed amplitude and constant offset. A denser search over phase, eccentricity and orientation at a fixed 478.486 days gives χ² about 111.5. The old period remains disfavored even with these additional degrees of freedom. Blind along-scan CCD fits based on separate positional observations favor a multi-year orbit of roughly 1,668–1,849 days across masks. The spread calls for caution about the nominal precision of the catalogued combined period. [Gaia DR3 observing window](https://www.cosmos.esa.int/web/gaia/data-release-3).

The maximum direct astrometric wavelength correction scale is approximately 2.75 km/s, below the fitted 7.43 km/s Gaia velocity semiamplitude. The comparison uses the Gaia spectrograph in both releases, so the time split is a holdout for the old fit. [Gaia RVS calibration](https://arxiv.org/abs/2612.05093).

## Resolved ground observation

LAMOST identified component B in a centered medium-resolution coadd on 16 May 2022. The 3.3″ fiber is smaller than the 6.16″ separation from A. Five same-night exposures sample a single orbit phase. The individual spectra carry the high-flux bit and the coadd lacks an equivalent mask, though the combined radial velocity has a good quality flag. The measured combined-arm velocity is −17.02 ± 0.93 km/s. The plate offset from 26 clean same-spectrograph comparison stars is −0.73 km/s (LAMOST minus Gaia), with a robust scatter of 1.45 km/s. [LAMOST public data](https://www.lamost.org/dr12/v2.0/).

| Orbit | Predicted velocity | Calibrated measured minus predicted | Residual with measurement, model and plate scatter |
| --- | ---: | ---: | ---: |
| Gaia DR3, 478.486 d | −23.81 ± 2.56 km/s | +7.52 km/s | +2.44σ |
| Gaia DR4, 1,666.209 d | −15.48 ± 0.18 km/s | −0.82 km/s | −0.47σ |

This ground-based observation adds a phase-specific preference. Independent resolved velocities spanning more phases would provide a direct test of the full period. The revalidated ~526-day orbit of the other component A is distinct and agrees with four independent APOGEE observations.

## Prior reports

Both periods are already reported by Gaia. The known wide system is WDS `16448+6647` / `AG 206`. The checked SIMBAD bibliography, Multiple Star Catalog and exact identifier and period searches uncovered no earlier instance of the held-out comparison or the same calibrated LAMOST test as of 10 December 2026. SBX services returned errors during this check. [Published wide astrometry](https://doi.org/10.3847/1538-3881/aae484).

## Confidence and open questions

The direct period comparison is strongest within Gaia. One resolved LAMOST date probes one orbital phase.

## Reproduce

Retrieve Gaia DR3 and DR4 orbit rows and public DR4 epoch astrometry and radial velocities for the stated source. Refit the two period hypotheses after excluding blended visits and score the later RVS subset. Retrieve the cited LAMOST medium-resolution visit and use the simultaneous plate-star ensemble to correct each arm.

The attached tables record the derived measurements and comparisons.
