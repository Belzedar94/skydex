---
id: j0231-polar-phase-ephemeris
name: TESS and Gaia place the optical clock of J0231−58 on a common phase
short_description: TESS and Gaia agree on the bright phase of a seven-year, 203-minute optical clock in a known magnetic polar
claim: Five TESS sectors over 2018–2025 give a 203.24796-minute optical phase ephemeris for the known low-accretion-rate polar
  J0231−58. Independent Gaia DR4 epoch photometry recovers the predicted bright phase. TESS limits a persistent sinusoid at
  the older Gaia DR3 and VSX 27.693-minute period to 2.1–3.6% of the longer modulation in four sectors.
claim_type: independent phase ephemeris
status: candidate
kind: magnetic-cataclysmic-variable
moving: false
discoverer: 'Aurel Prosz (@Paureel)'
discovered_date: '2026-12-11'
viewer: sky-cutout
coords:
  ra_deg: 37.75814931909
  dec_deg: -58.9787307404
identifiers:
- 3eRASS J023101.9−585844
- Gaia DR4 4737982074387367040
- Gaia DR3 4737982074387367040
- TIC 201859844
- 2MASS J02310196−5858430
- SkyMapper DR4 499790506
summary_rows:
- label: Optical repeat time
  value: 203.24796 min
- label: Gaia–TESS bright-phase offset
  value: 0.012 cycles
- label: Earlier listed period
  value: 27.693 min
reproduce:
  files:
  - path: findings/code/j0231-polar-phase-ephemeris/J0231-58-tess-ephemeris.csv
    label: J0231 58 tess ephemeris
  - path: findings/code/j0231-polar-phase-ephemeris/j0231-coordinator-replay.json
    label: J0231 coordinator replay
  - path: findings/code/j0231-polar-phase-ephemeris/j0231-prf-localization.json
    label: J0231 prf localization
  - path: findings/code/j0231-polar-phase-ephemeris/j0231-prior-frequency.json
    label: J0231 prior frequency
  data_inputs: Retrieve MAST TESSCut native target pixels for sectors 3, 30, 69, 96 and 97 and Gaia DR4 epoch photometry for
    4737982074387367040. Fit the TESS flux maximum ephemeris in BJD TDB. Check Gaia magnitudes at that fixed phase with a
    0.5-day visit grouping and with the strict nine-CCD cut. Fit the TESS fundamental difference images with the official
    detector pixel response and the resolved Legacy DR10 scene. The attached diagnostics include the older Gaia/VSX frequency
    tests.
credit:
  observed_by: TESS, Gaia DR4
  measured_by: AI-assisted archival analysis
  found_by: 'Aurel Prosz (@Paureel)'
data:
  survey: TESS, Gaia DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-11'
  sources:
  - Brink et al. eROSITA and SDSS-V source profile
  - Exact Gaia DR3 and DR4 short-timescale records
  - AAVSO VSX and SIMBAD exact source searches
  - Dağ et al. full published text, source files and exact-identifier searches
  - SkyDex and exact episode and identifier searches
  result: Gaia DR4 already gives a period of 203.24446 minutes and Gaia DR3 and VSX list 27.693 minutes. The consulted material
    did not report this independent multi-year TESS timing and localization, the Gaia fixed-phase comparison or the TESS limit
    on the older frequency. The full machine-readable Dağ et al. table was inaccessible.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**3eRASS J023101.9−585844 · Gaia DR4 4737982074387367040 · TIC 201859844**
Evidence Rank 1 from separate TESS and Gaia observations. Gaia J2016 coordinates are 37.75814932°, −58.97873074°. The source is a previously identified low-accretion-rate polar with a published 41.3 ± 0.5 MG magnetic field. [eROSITA and SDSS-V discovery paper](https://www.sdss.org/wp-content/uploads/2026/07/SDSS_eROSITA_DR_CVs.pdf#page=17)

## The same phase tracks the star from 2018 to 2025

Five TESS sectors give a broad modulation with a **203.24796-minute** repeat time. TESS alone gives `BJD_TDB,max = 2460961.087991066 + 0.141144414949 E`. Sector maxima differ from that fit by −4.87 to +3.36 minutes. A separate extraction of the native pixels with different aperture and baseline methods gives **203.24795 minutes**. Gaia DR4 had already cataloged the closely matching **203.24446-minute** period. The multi-year TESS timing gives an independent phase reference for the optical signal. [TESSCut archive](https://mast.stsci.edu/tesscut/) · [Gaia DR4 short-timescale table](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_short_timescale.html)

The Gaia DR4 epoch series agrees with the TESS-predicted bright phase to **0.012 cycles**. In 84 Gaia G transits across 55 groups, the predicted phase gives a semiamplitude of **0.0620 mag**, with a 95% block-bootstrap interval of 0.0416–0.0878 mag. Zero of 100,000 group-preserving phase surrogates match that amplitude. A strict nine-CCD filter yields 0.0735 mag with a bright phase −0.013 cycles from the prediction. The Gaia period lookup and Gaia epoch reanalysis share observations. The TESS phase was learned independently of Gaia. [Gaia epoch photometry data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html)

## TESS localizes the signal and limits the earlier listed period

Detector pixel-response fits place the combined TESS modulation within 1.97″ of Gaia without image registration and 0.48–0.88″ after the tested wide-field registrations. Several-arcsecond offsets in individual sectors limit absolute localization. All 39 resolved alternatives within 45″ fit worse. The closest tested alternative is a faint extended Legacy source 3.14″ away. The exact Gaia/VSX **27.693-minute** period gives no comparable signal. Allowing for finite exposure, four compatible TESS sectors limit a coherent sinusoid at that frequency to **2.1–3.6%** of the long modulation at 95%. A weaker, intermittent or wavelength-dependent short clock remains possible. [TESS detector response](https://outerspace.stsci.edu/spaces/TESS/pages/14563420/2.0%2B-%2BData%2BProduct%2BOverview) · [Gaia DR3 short-timescale catalogue](https://gaia.aip.de/metadata/gaiadr3/vari_short_timescale/)

## Interpretation and priority

The checked catalogues and literature establish the polar and the Gaia DR4 frequency. Searches through 11 December 2026 located no earlier identical TESS localization, phase ephemeris or test of the older Gaia frequency. The full machine-readable Dağ et al. table was unavailable through the tested interfaces. The known magnetic spectrum makes an orbital or rotational origin plausible, with synchronism and the accretion geometry unresolved. [Dağ et al. TESS CV period study](https://arxiv.org/abs/2603.03539)

## Confidence and open questions

Gaia DR4 already lists the approximately 203-minute period. The new result is the TESS phase ephemeris, source localization and exact comparison with Gaia epochs. The older 27.693-minute clock could be weaker, intermittent or passband dependent. Synchronism and accretion geometry remain open.

## Reproduce

Retrieve MAST TESSCut native target pixels for sectors 3, 30, 69, 96 and 97 and Gaia DR4 epoch photometry for 4737982074387367040. Fit the TESS flux maximum ephemeris in BJD TDB. Check Gaia magnitudes at that fixed phase with a 0.5-day visit grouping and with the strict nine-CCD cut. Fit the TESS fundamental difference images with the official detector pixel response and the resolved Legacy DR10 scene. The attached diagnostics include the older Gaia/VSX frequency tests.

The attached tables record the derived measurements and comparisons.
