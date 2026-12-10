---
id: tic-381603265-dynamical-timing
name: TIC 381603265 eclipse timing follows the 58-day Gaia orbit
short_description: Eclipse timing follows a separate Gaia orbit and favors a dynamical association
claim: The eclipse timings of the 1.588-day binary in TIC 381603265 follow the independently measured 58-day Gaia orbital
  phase, supporting a dynamical association. Independent ASAS-SN photometry also favors that fixed timing prediction. The
  component count and geometry remain unresolved.
claim_type: dynamical link
status: candidate
kind: hierarchical-stellar-system-candidate
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 270.0082423083297
  dec_deg: -49.064307554244834
  epoch_mjd: 57936.375
identifiers:
- TIC 381603265
- Gaia DR4 6707074809812258304
- TYC 8365-1396-1
- 2MASS J18000198-4903509
- ASASSN-V J180001.98−490351.0
summary_rows:
- label: Eclipsing binary period
  value: 1.588 d
- label: Gaia orbit
  value: 58.083 d
reproduce:
  files:
  - path: findings/code/tic-381603265-dynamical-timing/asas-sn-timing-fits.json
    label: Asas sn timing fits
  - path: findings/code/tic-381603265-dynamical-timing/independent-timing.csv
    label: Independent timing
  - path: findings/code/tic-381603265-dynamical-timing/rv-refit.json
    label: Rv refit
  data_inputs: Retrieve native TESS light curves and epoch Gaia RVS for the Gaia and TIC entries. Fit individual minima at
    the short period and compare a fixed phase-dependent timing term derived from the Gaia orbit with the constant-period
    and light-travel alternatives. Retain the withheld-sector and independent ASAS-SN archive tests.
credit:
  observed_by: Gaia DR4, TESS, ASAS-SN Sky Patrol V3
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, TESS, ASAS-SN Sky Patrol V3
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 spectroscopic, astrometric and eclipsing solutions
  - SIMBAD aliases and bibliography, SBX position and Tycho aliases with known control
  - MAST TESS EB table with known positive control
  - June 2026 Multiple Star Catalog with nearby known hierarchy comparison
  - Literature and SkyDex exact identifiers and period-pair searches
  - ASAS-SN Sky Patrol V3 source association and exact variable-alias searches
  result: Gaia already publishes the individual periodic signals. The checked records do not report the phase-specific dynamical
    association between them. The dynamical timing fit is exploratory and the inferred exact component architecture remains
    open.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Candidate dynamical link.** TESS eclipse timings of the 1.587965-day binary in TIC `381603265` (TYC `8365-1396-1`, Gaia DR4 `6707074809812258304`) strongly favor a timing pattern at the independently measured Gaia 58-day orbital phase. This supports a physical link between the two known signals. The data leave the component count, mutual inclination and spectroscopic tracer open.

## The two signals

- **Gaia orbit.** Twenty valid unblended Gaia RVS visits span 1,836 days. An independent Keplerian fit gives 58.0919 d and a 50.51 km/s semiamplitude. Raw Gaia photocenter fits across three selections give 57.965–57.982 d. The Gaia catalog gives 58.08313 d, eccentricity 0.2833 and semiamplitude 50.80 km/s. One independent GALAH/HERMES velocity differs from the Gaia phase prediction by 0.48 km/s and is consistent with it at a single phase.
- **TESS eclipses.** Two sectors give primary depths of 20–21% and secondary depths of 13–14%. Pixel differences favor the bright Gaia source. The nearest visually resolved neighbor, roughly 8″ away, supplies about 7.6% of the two-source TESS-band flux under equal throughput. Even a total eclipse of that neighbor would fall short of either observed depth.

## Timing link and limits

Five sectors provide 133 eclipse times per symmetric profile, with finite exposure integration. A model proportional to `ν − l + e sin ν` uses the independently fixed Gaia period, eccentricity and periastron. With one fitted timing coefficient and sector intercepts, χ² decreases from 1,481 to 57. Quarter-period phase shifts give χ² of 1,463–1,480, and a half-period shift gives 264. Primary and secondary measurements independently favor the same sign and scale. The simple timing fit represents about 450 seconds peak to peak. [Dynamical timing framework](https://doi.org/10.1093/mnras/stz592).

The nominal phase improves held-out predictions in sectors 13, 66, 93 and 104. Sector 39 contains little variation and slightly favors the constant ephemeris. Allowing free timing slopes per sector and doubling the error floor retain the phase preference. These are robustness checks on the same TESS observations. The dynamical form was tested after the initial light-travel-time fit failed its phase controls. The reported χ² values characterize the fit with the adopted timing-error model.

## Independent ground photometry

ASAS-SN Sky Patrol V3 provides 4,428 usable g and V observations from 1,369 nights. Holding the TESS timing amplitude and Gaia phase fixed improves a ground-light-curve fit from χ² 1,861.95 to 1,837.68 with a 0.015 mag noise floor and per-night weighting. Quarter- and half-cycle phase shifts perform worse. Allowing a free timing amplitude gives 0.87 times the TESS prediction, and separate g and V fits favor 0.93 and 0.86. At fixed TESS amplitude the weighted fit gains are 23.33 in g and 3.88 in V, so most of the independent ground preference comes from g. Holding out annual seasons reduces the aggregate weighted loss from 1,889.23 to 1,866.99, with 8 of 14 seasons favoring the fixed model. A doubled noise floor and ±15% changes to the eclipse widths retain the preference. The independently acquired ground observations strengthen the phase association.

## System architecture

The simple circular-inner, coplanar model in which Gaia RVS traces the eclipsing pair's barycenter predicts a light-travel scale near 130 seconds. Its fixed contribution substantially degrades the fit, and the joint fit allows a much smaller contribution. Options include a different velocity tracer, more complex geometry or blended stellar lines. The timing coefficient is not a robust mass or inclination estimate. Independent 2MASS and SkyMapper positions support comotion of the 8″ visual pair, but its relative velocity and line-of-sight separation leave wide binding unresolved.

## Prior reports

Gaia DR4 publishes both a 58.0831-day orbital solution and a 1.5879646-day eclipsing solution. The Sky Patrol alias ASASSN-V J180001.98−490351.0 identifies the previously known variable. Checks on 10 December 2026 found no report of the phase-specific dynamical link in SIMBAD's bibliography, the TESS EB table, the June 2026 Multiple Star Catalog, checked SBX queries or the exact-identifier literature and SkyDex searches. Prior checks included successful control records. [Gaia Archive](https://gea.esac.esa.int/archive/) · [TESS EBs](https://archive.stsci.edu/hlsp/tess-ebs) · [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/) · [SBX](https://cdsarc.cds.unistra.fr/viz-bin/cat/B/sbx).

## Confidence and open questions

The evidence links the two clocks while allowing multiple architectures. A simple coplanar-tracer and Rømer-only model fails.

## Reproduce

Retrieve native TESS light curves and epoch Gaia RVS for the Gaia and TIC entries. Fit individual minima at the short period and compare a fixed phase-dependent timing term derived from the Gaia orbit with the constant-period and light-travel alternatives. Retain the withheld-sector and independent ASAS-SN archive tests.

The attached tables record the derived measurements and comparisons.
