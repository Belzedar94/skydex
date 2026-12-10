---
id: 2m0508-gaia-dark-orbit-phase
name: The Gaia dark-companion model for 2M0508−21 disagrees with its resolved stellar orbit
short_description: The resolved M-dwarf binary has a velocity scale and phase inconsistent with the nominal Gaia dark model
claim: The 778-day Gaia dark-companion interpretation for 2M0508−21 predicts a radial-velocity semiamplitude of 0.415 km/s
  if the visible star traces the photocenter. The known 801-day M-dwarf pair shows a blended 7.71 km/s spectroscopic semiamplitude,
  and its nearest measured periastron differs from the Gaia epoch by 260.5 days. The source requires a model that includes
  the luminous pair.
claim_type: model test
status: candidate
kind: stellar-binary
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 77.113911
  dec_deg: -21.029055
  epoch_mjd: 57936.375
identifiers:
- 2MASS J05082729−2101444
- Gaia DR4 2962794236080240128
- Gaia-ASOI-06710
- Karmn J05084−210
- TIC 146539195
- WDS J05085−2102 / YMG 9
summary_rows:
- label: Nominal Gaia period
  value: 778 d
- label: Resolved stellar period
  value: 801 d
- label: Nearest periastron offset
  value: 260.5 d
reproduce:
  files:
  - path: findings/code/2m0508-gaia-dark-orbit-phase/2m0508-carmenes-differential-rvs.csv
    label: 2m0508 carmenes differential rvs
  - path: findings/code/2m0508-gaia-dark-orbit-phase/coordinator-replay.json
    label: Coordinator replay
  data_inputs: Compare Gaia DR4 OrbitalAlternative source 2962794236080240128 and Gaia-ASOI-06710 with the published relative
    orbit and blended velocities in the VLBA/Keck study. Convert both periastron epochs to a common Julian-date scale and
    compare the closest cycle. Use the Calar Alto CARMENES archive under Karmn J05084−210 to check the dominant velocity scale;
    public visit filenames appear in the attached series.
credit:
  observed_by: Gaia DR4, Curiel et al. resolved VLBA observations, CARMENES
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, Curiel et al. resolved VLBA observations, CARMENES
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 candidate catalogue and nominal orbital solution
  - Curiel et al. VLBA, Keck and CARMENES orbital study
  - CARMENES DR1 calibrated spectra
  - WDS, SIMBAD, AAVSO VSX, SkyDex and NASA Exoplanet Archive exact-source checks
  result: The resolved stellar binary, optical variability and Gaia candidate were already reported. The checked sources did
    not report this Gaia DR4 to stellar-orbit phase and amplitude comparison.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**2MASS J05082729−2101444 · Gaia-ASOI-06710 · Gaia DR4 2962794236080240128 · TIC 146539195 · WDS J05085−2102 / YMG 9**
Evidence Rank 1 from Gaia astrometry, resolved radio and near-infrared astrometry and ground-based velocity spectroscopy.

## The nearly matching periods imply different phases

The Gaia DR4 exoplanet catalogue describes an unresolved source with a candidate companion of roughly five Jupiter masses and a period around 780 days. Its `OrbitalAlternative` solution has a **778.291 ± 14.748 day** period and a **0.6314 ± 0.1054 mas** photocenter semimajor axis. With its parallax, inclination and eccentricity, this gives a **0.415 km/s** stellar velocity semiamplitude if the companion supplies negligible light. [Gaia candidate paper, Section 6.5.3](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf)

Curiel et al. resolved the known M-dwarf pair in three VLBA epochs and one earlier Keck image. The combined astrometry and 119 CARMENES velocities give a **26.964 ± 0.087 mas** relative orbit with **801.40 ± 0.30 day** period. The CARMENES semiamplitude from the blended spectrum is **7.712 ± 0.074 km/s**. The ground relative positions and spectra were acquired independently of Gaia. The published dynamical total mass uses the Gaia DR3 parallax. [Curiel et al., Tables 1 and 2](https://arxiv.org/html/2605.04173v2)

The periods differ by 1.57 times Gaia's quoted period error. The nearest published periastron epochs differ by **260.49 days**, about seven times Gaia's reported marginal epoch error. A sign reversal of the photocenter or either ascending-node convention cannot change that periastron difference. The formal offset compares the two published models and their local errors. Its significance is conditional on those errors and both models.

## The spectrum has stellar-scale velocity changes

An independent extraction of the **25 public CARMENES DR1 VIS spectra** gives peak-to-peak blue-order shifts of 9.72 and 10.85 km/s with two reference spectra. At those dates the nominal Gaia dark model spans 0.383 km/s. The extracted shifts depend on the choice of template. The archive subset covers three sparse seasonal groups and cannot recover either phase robustly or constrain a planet-scale residual. A same-instrument control recovered released velocities to 0.52 km/s RMS after a fitted offset. These public spectra can overlap the published 119-velocity set. [CARMENES DR1 archive](http://carmenes.cab.inta-csic.es/gto/jsp/dr1Public.jsp)

## Interpretation and prior work

The known luminous pair must enter the interpretation of Gaia's unresolved astrometry. The nominal photocenter semimajor axis is 2.34% of the resolved relative semimajor axis. Near cancellation between the light and mass fractions can produce that scale. A constant fraction preserves the physical periastron time. The observed several-percent optical modulation could move the photocenter under plausible stellar light splits, but the Gaia-band flux split and individual Gaia epochs were unavailable here. Astrometric bias, variable light and an additional companion remain open. The resolved binary and its activity are prior results. Exact-source searches through 10 December 2026 found no previous comparison of the Gaia DR4 phase and velocity scale with the resolved orbit. [Prior TESS variability study](https://doi.org/10.3847/1538-3881/ad0c4c)

## Confidence and open questions

The Gaia measurements are of a photocentre. The Gaia-band component fluxes and individual astrometric epochs would help distinguish light-ratio variability, orbital bias and an additional companion.

## Reproduce

Compare Gaia DR4 OrbitalAlternative source 2962794236080240128 and Gaia-ASOI-06710 with the published relative orbit and blended velocities in the VLBA/Keck study. Convert both periastron epochs to a common Julian-date scale and compare the closest cycle. Use the Calar Alto CARMENES archive under Karmn J05084−210 to check the dominant velocity scale; public visit filenames appear in the attached series.

The attached tables record the derived measurements and comparisons.
