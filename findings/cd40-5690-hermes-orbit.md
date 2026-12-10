---
id: cd40-5690-hermes-orbit
name: HERMES independently checks the 341-day Gaia orbit of the giant CD−40 5690
short_description: HERMES measures the giant near the radial-velocity maximum predicted by its 341-day Gaia orbit
claim: Independent HERMES spectroscopy observes CD−40 5690 at +47.33 km/s, close to the high-velocity extremum predicted by
  its 341-day Gaia orbit and far from −8.28 km/s for the opposite orientation. Gaia epoch velocities excluded from the astrometric
  solution give an orbit for the dominant stellar lines about 10% larger than the optical photocentre orbit.
claim_type: independent orbital test
status: candidate
kind: spectroscopic-binary
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 150.13635536073335
  dec_deg: -41.25587823600251
  epoch_mjd: 57936.375
identifiers:
- CD−40 5690
- Gaia DR4 5418887776975602432
- 2MASS J10003277−4115214
- TIC 286757160
- GALAH 171230006301088
summary_rows:
- label: Gaia period
  value: 341.0525 d
- label: Measured HERMES velocity
  value: +47.33 km/s
- label: Gaia prediction
  value: +46.10 km/s
reproduce:
  files:
  - path: findings/code/cd40-5690-hermes-orbit/cd40-control-offsets.json
    label: Cd40 control offsets
  - path: findings/code/cd40-5690-hermes-orbit/cd40-physical.json
    label: Cd40 physical
  - path: findings/code/cd40-5690-hermes-orbit/independent-cd40-replay.json
    label: Independent cd40 replay
  data_inputs: Retrieve the final Gaia DR4 Orbital solution and RVS epoch velocities for 5418887776975602432. Fit the 30 unblended
    valid velocities at the astrometric phase and predict at the GALAH DR4 HERMES exposure 171230006301088. Fit absorption
    lines independently in the blue, red and infrared arms and compare offsets with the listed same-frame controls.
credit:
  observed_by: Gaia DR4, GALAH DR4
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, GALAH DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR3 SB1 record and Gaia DR4 final astrometric orbit
  - Gaia DR4 line-integral analysis and public epoch fits
  - GALAH DR4 HERMES spectra and archive standards
  - SIMBAD aliases, SkyDex and exact coordinate and catalogue queries
  result: Gaia previously reported the binary and a faint massive companion interpretation. The checked sources did not report
    the independent HERMES phase test and the clean-transit replay at the final astrometric ephemeris.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**CD−40 5690 · 2MASS J10003277−4115214 · Gaia DR4 5418887776975602432 · TIC 286757160**
Evidence Rank 1 from Gaia astrometry and ground-based HERMES spectroscopy. Gaia previously reported the binary.

## The ground spectrum catches the giant near its velocity maximum

The final Gaia DR4 astrometric orbit has a **341.0525 ± 0.1188 day** period and a **2.6901 ± 0.0087 mas** photocentre semimajor axis. The catalogue transit flags record zero RVS transits used in that astrometric orbit. A separate fit of 30 unblended Gaia RVS transits at the fixed astrometric phase gives **25.54 km/s** semiamplitude and **0.276 km/s** RMS. Holding out every third observing group gives **0.274 km/s** RMS for the orbital waveform and **15.76 km/s** for a constant.

The HERMES spectrum with GALAH observation ID `171230006301088` gives **+47.328 ± 0.194 km/s** on 2017 December 30. Separate blue, red and infrared line fits give +47.30, +47.33 and +46.99 km/s from the same exposure. The Gaia fit predicts **+46.10 km/s** at that epoch, or **−8.28 km/s** for the opposite node orientation at the same systemic velocity. The measured value differs from the favored prediction by 1.23 km/s and lies above the formal model interval of +45.29 to +46.88 km/s. Seven same-frame calibration stars show a median cross-instrument offset of +0.30 km/s. HERMES selects the high-velocity phase despite the residual. [GALAH spectra](https://www.galah-survey.org/dr4/the_spectra/)

## The two-body interpretation favors a faint companion

If the dominant absorption lines track the giant's center of mass, the velocity semiamplitude implies that the Gaia photocentre orbit is **0.908 times** the giant's inferred orbit, with a formal 95% interval of 0.893–0.925. With a 1.30-solar-mass primary, a two-body model on the branch where the giant dominates the light gives a companion of **1.79 solar masses** and a secondary-to-primary Gaia-band flux ratio of **0.056**. The corresponding conditional intervals are 1.54–2.02 solar masses and 0.045–0.068. The intervals include statistical uncertainties from the orbit and transit sampling. Secondary-line injections show limited sensitivity at that contrast in the HERMES spectrum. Unresolved multiplicity, a faint photosphere and systematic velocity effects remain possible.

## Prior work

Gaia DR3 already reported a 340.8859-day spectroscopic orbit and a 25.5159 km/s semiamplitude. The published Gaia DR4 line-integral analysis fits 25.480 ± 0.210 km/s, with an inferred companion near 1.786 solar masses and already suggests a small optical flux contribution. Both Gaia RV reductions draw on the RVS observations. The new comparison is the independent HERMES phase check and the fit to clean transits at the final Gaia astrometric ephemeris. Exact-ID and coordinate searches through 10 December 2026 found no previous report of that independent comparison. [Gaia DR4 line-integral study](https://arxiv.org/abs/2612.02782)

## Confidence and open questions

The HERMES point distinguishes the two node predictions with a residual above the formal phase-model interval. Companion mass and flux are conditional on the adopted primary mass and two-body fit. The companion's nature remains open.

## Reproduce

Retrieve the final Gaia DR4 Orbital solution and RVS epoch velocities for 5418887776975602432. Fit the 30 unblended valid velocities at the astrometric phase and predict at the GALAH DR4 HERMES exposure 171230006301088. Fit absorption lines independently in the blue, red and infrared arms and compare offsets with the listed same-frame controls.

The attached tables record the derived measurements and comparisons.
