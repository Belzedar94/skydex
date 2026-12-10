---
id: eggr-199-orbit-interpretation
name: The Gaia orbit for EGGR 199 compensates for a rejected radial velocity
short_description: Independent white dwarf spectroscopy exposes the velocity input driving a Gaia planet solution
claim: The Gaia-ASOI-02222 fit compensates for a +746 km/s perspective correction that Gaia rejected for template mismatch.
  A CFHT optical velocity near −146 km/s after gravitational redshift, measured during Gaia’s observing window, gives a comparable
  public-epoch astrometric fit without the reported 0.667 mas orbit.
claim_type: model comparison
status: candidate
kind: white-dwarf-orbit-model-test
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 267.4034050500791
  dec_deg: 82.7900210232362
  epoch_mjd: 57936.375
identifiers:
- EGGR 199
- WD 1756+827
- LHS 56
- GJ 9610
- G 259-21
- Gaia DR4 1711005951573009792
- Gaia-ASOI-02222
summary_rows:
- label: Velocity input in orbit fit
  value: +746.304 km/s
- label: CFHT apparent Hα velocity
  value: −121.6 km/s
reproduce:
  files:
  - path: findings/code/eggr-199-orbit-interpretation/balmer-fits.csv
    label: Balmer fits
  - path: findings/code/eggr-199-orbit-interpretation/perspective-fits.json
    label: Perspective fits
  data_inputs: Retrieve Gaia DR4 public along-scan epochs, NSS Supplement 1 and all_source_rvs for the source ID. Compare
    the published orbit plus the fitted perspective correction with the measured-velocity perspective-only model. Retrieve
    CFHT ESPaDOnS PolarBase exposures 206064, 206065, 206068 and same-night comparison 206060 and fit the Balmer cores in
    air wavelengths.
credit:
  observed_by: Gaia DR4, CFHT PolarBase archive
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, CFHT PolarBase archive
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 candidate paper and public archive
  - Planet Hunt Wave 3 narrative and machine-readable receipts
  - AS-047 perspective acceleration analysis
  - SIMBAD aliases and Saffer et al. 1998 and Bagnulo and Landstreet 2021
  - Greenstein and Trimble 1967 primary velocity measurement and McCook–Sion record
  - SkyDex public findings snapshot
  - AS-012 white-dwarf census explicitly credited by AS-047
  result: The candidate and the perspective concern are already reported. Wave 3's raw receipt contains the original velocity
    input. The reviewed reports did not link the spectroscopically rejected input to the orbital amplitude through independently
    measured CFHT line positions and an epoch-level comparison.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Gaia-ASOI-02222 · EGGR 199 / WD 1756+827 / LHS 56 / GJ 9610 / G 259-21 · Gaia DR4 1711005951573009792**
ICRS J2017.5 position 267.403405°, +82.790021°. Distance about 16.36 pc. Evidence Rank 1 for the correction diagnosis using Gaia astrometry and CFHT optical spectroscopy. The planet remains unverified.

## Main result

Gaia's 1,895.64-day orbit fit applied a perspective correction for a receding velocity of **+746.304 km/s**. Gaia’s released RVS product flags that exact velocity as invalid because of template mismatch. Independent CFHT spectra obtained during the Gaia observing window show the white dwarf approaching at an apparent Hα velocity of **about −122 km/s**. Using the optical velocity to set the perspective term produces a fit to Gaia's public epoch positions with residuals close to the published orbit plus its original correction. This substantially weakens the published planet evidence. [Gaia orbit field definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html) · [Gaia RVS validity flags](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_rvs.html)

## Measurements

- The Gaia DR4 `nss_two_body_orbit` row records `rv_used = 3` and `rv_used_in_astrometry = +746.30414 km/s`. The underlying `all_source_rvs` row has `radial_velocity_single = +746.30414 ± 13.25106 km/s`, `radial_velocity_single_is_valid = false` and `rv_invalid_reason = 1048576` (bit 20, template mismatch). The template records 5,500 K and log g 4.5 in cgs units, versus the published white-dwarf estimates of 7,170 K and log g 7.88. The main DR3 and DR4 source records have null radial velocities. [White-dwarf parameters](https://academic.oup.com/view-large/303759539)
- The CFHT ESPaDOnS sequence on 25 June 2018 matches the published polarimetry visit (MJD 58294.325). The combined spectrum (`206065`) gives median apparent core velocities of −121.63, −121.59 and −113.85 km/s for Hα, Hβ and Hγ. Hα ranges from −122.14 to −121.01 km/s across 12 window and profile choices. An independent quadratic fit gives −122.82 to −118.61 km/s across the first and last subexposures. They are part of the same observing sequence. The same-night comparison star HD 164258 has Hα near −31 km/s against its catalog value of −35.3 km/s, which checks the sign and wavelength convention. The comparison star is variable and does not provide an absolute zero-point correction at this precision. [Published CFHT visit](https://academic.oup.com/view-large/303759571) · [Comparison-star reference](https://simbad.idia.ac.za/simbad/sim-id?Ident=HD+164258)
- A gravitational redshift of about +24 km/s follows from the published 0.52 solar masses and log g 7.88. If the measured line velocity traces the system, the corresponding kinematic velocity is about **−146 km/s**. At the Gaia proper motion of 3,612.6 mas/yr, this yields a perspective acceleration of +0.066 mas/yr² along the proper-motion direction. The Gaia input instead predicts −0.337 mas/yr².

## Gaia epoch comparison

.

These weighted fits share the same ordinary astrometric terms and chromatic offset. The first column uses 82 Gaia AGIS-selected transits and a 0.08 mas transit noise floor. The sensitivity fits add Gaia scan-angle harmonics and optionally use all 84 available transits with a 0.15 mas floor. They are public-epoch reconstructions and use different filtering and weighting from the official fit. The numbers are conditional goodness-of-fit values.

| Motion fitted on top of ordinary astrometry | 82-transit χ² | 82-transit χ² with scan terms | 84-transit χ² with scan terms |
| --- | ---: | ---: | ---: |
| Zero radial velocity | 45.82 | 31.51 | 17.62 |
| +746 km/s perspective only | 789.76 | 295.16 | 128.43 |
| +746 km/s perspective and published 0.667 mas orbit | 19.94 | 19.61 | 10.55 |
| −146 km/s perspective only | 22.23 | 21.45 | 12.29 |
| −146 km/s perspective and a rescaled catalog orbit | 21.99 | 20.94 | 11.50 |

For the 82-transit fit, weighted least squares recovers 99.5% of the published orbital amplitude when the original correction is retained. The model fixed at the CFHT velocity without an orbit has 0.052 mas RMS, compared with 0.049 mas for the catalog correction and orbit together. Its held-out RMS is 0.038, 0.060 and 0.075 mas in three interior time groups, against 0.037, 0.056 and 0.071 mas. A residual orbit with the catalog period and shape improves conditional χ² by only 0.24–0.80 across variants and rescales the published amplitude to 2–8%. These fitted scales illustrate compensation within this model family. A companion mass limit would require a separately characterized detection sensitivity. [Gaia preprocessing](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_intro/ssec_cu4nss_intro_preprocessing.html)

## Prior work and limits

The Gaia candidate paper, Planet Hunt Wave 3 and the AS-012 white-dwarf census already describe the astrometric candidate. Wave 3's machine-readable receipts include the +746 km/s input. Its write-up identifies orbital caveats and calls for spectroscopy. AS-047 already recognized the alignment with the proper motion and estimated a 650–900 km/s scale, using the null final Gaia velocity as evidence that the perspective correction was omitted. The public orbit and RVS records show a correction was applied using a velocity Gaia flagged as invalid. The new result is the independent CFHT line measurement and the public-epoch comparison linking that specific rejected input to most of the reported orbital amplitude. Dated checks on 10 December 2026 covered the Gaia release papers, SIMBAD aliases, SkyDex public findings, and both prior analyses. [Gaia candidate paper](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf) · [Wave 3 write-up and receipts](https://github.com/rpinho/planet-hunt/tree/6ff8c51e2d10b5e9b3e31cc878296dcb94fca722/gaia_dr4/wave3_quintuple) · [AS-047](https://slopdealer.com/research/papers/as-047/) · [AS-012](https://slopdealer.com/research/papers/as-012/)

Palomar spectroscopy already measured an apparent velocity of −154 km/s for EGGR 199, published by Greenstein and Trimble in 1967 and preserved in the McCook–Sion catalog. The catalog reference key `2K` resolves to that original measurement. The paper's −145 km/s value uses a solar-motion correction. Our ~−146 km/s estimate instead uses a gravitational-redshift correction on the CFHT spectrum. Applying the same white-dwarf redshift estimate to the historical apparent velocity gives about −178 km/s and yields comparably small Gaia fit residuals. Saffer et al. reported an approximate 300 km/s blueshift for EGGR 199 and another white dwarf in 1998. Those measurements establish the approaching direction independently despite their spread. Multi-epoch calibrated spectroscopy could tighten the systemic velocity and test variability. The Gaia baseline and scan sampling leave smaller or differently shaped orbits open. [Greenstein and Trimble 1967, Table 1 and §V](https://articles.adsabs.harvard.edu/pdf/1967ApJ...149..283G#page=7) · [Saffer et al. 1998, §4](https://arxiv.org/abs/astro-ph/9802356)

## Confidence and open questions

The CFHT velocity depends on gravitational-redshift correction and the historical spectra disagree in magnitude. The public-epoch experiment does not bound every other possible planet orbit.

## Reproduce

Retrieve Gaia DR4 public along-scan epochs, NSS Supplement 1 and all_source_rvs for the source ID. Compare the published orbit plus the fitted perspective correction with the measured-velocity perspective-only model. Retrieve CFHT ESPaDOnS PolarBase exposures 206064, 206065, 206068 and same-night comparison 206060 and fit the Balmer cores in air wavelengths.

The attached tables record the derived measurements and comparisons.

[PolarBase API](https://www.polarbase.ovgso.fr/api/docs) · [Gaia epoch format](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html)
