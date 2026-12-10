---
id: alpha-circini-dark-orbit-rv
name: HARPS velocities challenge the 347-day dark companion proposed for α Circini
short_description: Independent HARPS velocities strongly disfavor the nominal 347-day dark-companion model for Alpha Circini
claim: The published 347-day Gaia dark-companion model predicts a 250 m/s velocity semiamplitude for α Circini A. Independent
  HARPS spectra give 2 ± 17 m/s for the expected phase pattern after modeling the star’s known rotation. The origin of the
  astrometric signal remains open.
claim_type: model test
status: candidate
kind: stellar-astrometric-orbit
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 220.62472315663254
  dec_deg: -64.97617739215704
  epoch_mjd: 57388.0
identifiers:
- α Circini A
- HD 128898
- HIP 71908
- HR 5463
- TIC 402546736
- Gaia DR4 5849837854861497856
- Gaia-ASOI-07197
summary_rows:
- label: Predicted velocity semiamplitude
  value: 250 m/s
- label: Fitted phase coefficient
  value: 2 ± 17 m/s
reproduce:
  files:
  - path: findings/code/alpha-circini-dark-orbit-rv/alpha-rv.json
    label: Alpha rv
  - path: findings/code/alpha-circini-dark-orbit-rv/alpha-sensitivity.json
    label: Alpha sensitivity
  - path: findings/code/alpha-circini-dark-orbit-rv/gaia-supplementary-orbits.csv
    label: Gaia supplementary orbits
  - path: findings/code/alpha-circini-dark-orbit-rv/rv-tests.json
    label: Rv tests
  data_inputs: Retrieve Gaia-ASOI-07197 and the supplementary NSS orbit for Gaia DR4 5849837854861497856. Query safcat.HARPS_RVCAT_V1
    at the ESO archive for main_id_simbad='* alf Cir', drs_bjd>2000000, defined drs_ccf_rvc and positive drs_dvrms. Use the
    G2 velocities and the stable pre-upgrade nights, group by night, model rotation near 4.4790 days and fit the predicted
    orbit at both node orientations. The attachments give the split, control, period sensitivity and injection results.
credit:
  observed_by: Gaia DR4, ESO HARPS archive
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, ESO HARPS archive
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 exoplanet candidate paper and supplementary orbital rows
  - ESO HARPS archive, Lagrange et al. 2009 reconnaissance survey, and published α Cir pulsation studies
  - NASA Exoplanet Archive cone
  - SIMBAD aliases, SBX with Capella control, and SkyDex exact identifiers
  result: The Gaia candidate paper discusses compatibility with unmodeled HARPS scatter. The checked sources did not report
    this phase-constrained velocity test with rotation modeling and recovery at the actual observing cadence.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**α Circini A · HD 128898 · HIP 71908 · TIC 402546736 · Gaia DR4 5849837854861497856 · Gaia-ASOI-07197**
Evidence Rank 1 from Gaia astrometry and ground-based HARPS spectroscopy. The origin of the Gaia astrometric signal remains open.

## The published orbit predicts a measurable velocity

The Gaia DR4 exoplanet candidate paper reports an approximately 347-day orbit around the 16.5-pc rapidly oscillating Ap star α Circini. The dark-companion interpretation gives an estimated mass of about 11.6 Jupiter masses. In this interpretation the photocenter follows the visible star. The published 0.5494 mas semimajor axis, 60.592 mas parallax, inclination of 56.76° and eccentricity of 0.3065 give a predicted **249.6 m/s** radial-velocity semiamplitude. The alternative Gaia processing gives 252.0 m/s from the same observational channel. [Gaia DR4 candidate paper, Section 10.1 and Appendix D](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf)

## Independent velocity test

The 4,970 public HARPS exposures occupy 36 nights from 2004–2011, spanning 2,618 days. The target uses the G2 mask and the pre-upgrade high-accuracy mode. Nightly medians limit the influence of dense observations of the stellar pulsations. The baseline fits a systemic offset, linear trend and the first two harmonics of the independently published **4.4790-day rotation**. In the independent replay, the signed amplitude on the Gaia orbital waveform is **1.88 ± 16.59 m/s**. The wider noise-floor analysis gives **1 ± 12 m/s**, and leaving out each ESO observing program gives fitted amplitudes from −7 to +9 m/s. Holding out every third night in three folds gives a combined prediction RMS of **74.8 m/s** for the rotation-plus-trend model and **212–228 m/s** when either nominal Gaia orbit sign is imposed. [ESO HARPS RV catalogue](https://www.eso.org/qi/catalog/show/416) · [WIRE rotation measurement](https://arxiv.org/abs/0903.3967)

The HARPS dates precede Gaia's observing window. Sampling the full published orbital covariance and both orbit signs at the HARPS times addresses accumulated phase uncertainty. The main test recovers injected Gaia-strength signals in 99.6% and 98.3% of draws for the two Gaia reductions at the calibrated 1% false-alarm threshold. A separate simulation shares noise multipliers within 11 observing campaigns and recovers 99.5% for the adopted orbit. Those recoveries apply to the tested covariance and noise models. The same phase-aware test recovers **30 ± 4 m/s** for the known HD 70642 b control. [HD 70642 b](https://exoplanetarchive.ipac.caltech.edu/overview/HD%2070642%20b)

## Scope and prior work

The Gaia paper already discussed whether the raw HARPS scatter could accommodate the orbit and noted the star's short-period variability. Lagrange et al. included HD 128898 in an earlier HARPS planet search, with 15 observations over about 0.1 day. Their 3-to-100-day mass sensitivities for this star were estimates based on its velocity scatter, with no demonstrated limits tabulated for it at those periods. Prior work also established its rotation and short pulsation. Searches by its HD, HIP, Gaia and Gaia-ASOI identifiers through 10 December 2026 found no earlier phase-constrained rejection with rotation, holdout and sensitivity tests. The result weighs against the published dark-companion model at its expected amplitude. The 347-day period is close to annual parallax and the Gaia model includes substantial astrometric jitter. Raw Gaia epoch delivery was unavailable in the tested interfaces. Astrometric calibration, other orbital signals and companion light remain possible explanations. The known visual companion at about 15.5″ is outside the nominal HARPS aperture centered on A. [Primary Gaia discussion](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf) · [Lagrange et al., Tables 1 and 3](https://arxiv.org/abs/0809.4636) · [SALT pulsation measurements](https://arxiv.org/abs/2008.00880)

## Confidence and open questions

The conclusion applies to the reported ephemeris and expected amplitude. The raw Gaia astrometric epochs were unavailable through the tested access paths, leaving the origin of the astrometric signal open.

## Reproduce

Retrieve Gaia-ASOI-07197 and the supplementary NSS orbit for Gaia DR4 5849837854861497856. Query safcat.HARPS_RVCAT_V1 at the ESO archive for main_id_simbad='* alf Cir', drs_bjd>2000000, defined drs_ccf_rvc and positive drs_dvrms. Use the G2 velocities and the stable pre-upgrade nights, group by night, model rotation near 4.4790 days and fit the predicted orbit at both node orientations. The attachments give the split, control, period sensitivity and injection results.

The attached tables record the derived measurements and comparisons.
