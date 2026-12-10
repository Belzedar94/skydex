---
id: gaia19fco-modulation
name: Gaia19fco’s 0.821-day modulation weakened as the star continued to flare
short_description: Two surveys verify an uncertain 0.821-day signal and show that its amplitude weakened
claim: Independent TESS and ZTF data confirm a previously dubious 0.821-day signal in Gaia19fco and track a weaker fundamental
  in 2023–2024. Two later TESS flares localize to the same star.
claim_type: confirmation
status: candidate
kind: flare-variable
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 158.44219137359775
  dec_deg: 16.18133303094777
  epoch_mjd: 57936.375
identifiers:
- Gaia19fco
- AT 2019vat
- Gaia DR3 3889497304944509568
- Gaia DR4 3889497304944509568
- TIC 63309498
- ATO J158.4422+16.1813
summary_rows:
- label: Modulation
  value: about 0.821 d
- label: ZTF r semiamplitude
  value: 0.0552 → 0.0045 mag
reproduce:
  files:
  - path: findings/code/gaia19fco-modulation/gaia19fco-tess-validation-s45.json
    label: Gaia19fco tess validation s45
  - path: findings/code/gaia19fco-modulation/gaia19fco-tess-validation-s72.json
    label: Gaia19fco tess validation s72
  - path: findings/code/gaia19fco-modulation/period-validation.json
    label: Period validation
  data_inputs: Retrieve ZTF DR24 PSF photometry by Gaia position and TESS cutouts for Sectors 22, 45, 46, 48 and 72. Use the
    same ZTF r detection group for both seasonal fits. Compare the ATLAS raw-period row and fit TESS pixel harmonics and event
    difference images at the two dated brightenings.
credit:
  observed_by: TESS, Zwicky Transient Facility
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, Zwicky Transient Facility
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - ATLAS variable catalog original row
  - Gaia and TNS discovery alert
  - AAVSO VSX
  - Gaia DR3/DR4 rotation and flare tables
  - Seli et al. and Wang et al. TESS flare catalogs
  - Exact alias and coordinate searches
  result: ATLAS reported a raw 0.820697-day peak in a dubious row and left the adopted period field blank. The VSX class and
    Gaia flare were already reported. The reviewed records did not document the independent period verification, amplitude
    evolution or the two localized TESS events.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**AT 2019vat · TIC 63309498 · Gaia DR4 3889497304944509568 · ATO J158.4422+16.1813**
ICRS 158.442195°, +16.181334° at the Gaia DR3 coordinate epoch. Evidence Rank 1 from TESS and ZTF.

Independent TESS and ZTF observations confirm a roughly 0.821-day photometric modulation in the known flare variable Gaia19fco. It weakened substantially from 2020–2021 to 2023–2024. TESS also localizes two apparently unreported optical flares to the source during that interval.

## The recurring signal

The main ZTF DR24 r and g detector groups recover periods of 0.8207295 and 0.8207330 days. Ground-based aliases are present. Independent TESS light curves recover a roughly 0.82-day peak in Sectors 22, 45, 46 and 48. Sector 72 has a stronger near-0.4105-day harmonic. Fitting the earlier ATLAS period to TESS difference pixels puts the coherent amplitude within 1.7–5.7″ of the Gaia target and 33.0–37.9″ from the comparably bright neighboring star. The earlier TESS and ZTF phases agree within about 0.04 cycles after accounting for opposite brightness signs in flux and magnitude. The measured period describes the photometric modulation. The changing waveform limits long-term phase extrapolation and leaves the physical rotation period open. [ZTF products](https://irsa.ipac.caltech.edu/Missions/ztf.html) · [TESS cutouts](https://mast.stsci.edu/tesscut/)

Within the same ZTF r detection group, the fitted semiamplitude went from 0.0552 mag in October 2020–July 2021 to 0.0045 mag in October 2023–July 2024. The corresponding 95% night-bootstrap intervals are 0.0497–0.0603 and 0.0016–0.0222 mag, conditional on the adopted frequency and data cuts. TESS independently sees the fundamental weaken from 2.05% in Sector 22 to 0.26% in Sector 72, when the first harmonic dominates. The two instruments have different apertures, filters and seasonal coverage. The amplitude change is measured within each instrument.

## Localized brightenings

TESS recorded peaks at BJD TDB 2459527.34876047 in November 2021 and 2460280.23097651 in December 2023. The peaks are approximately 17.0% and 11.5% above the surrounding blended-aperture flux. Several cadences resolve a rapid rise and decay. The peak difference-light centroids lie 5.5″ and 4.8″ from the Gaia target, about 32″ from the neighboring star. At the two peaks, the pixel residual sum of squares drops about 89% and 69.5% when a target brightening is added to the background and pointing model. The same template at the neighboring star produces only 12% and 5% improvements.

ZTF also caught a separate g-band brightening on 30 April 2018 before the Gaia alert. The original archive records 16.95036 ± 0.01995 mag against a 17.67381 mag baseline, with zero photometric flags, a 19.97 mag limiting magnitude and a position within 0.1″ of the star. The single 30-second exposure leaves the event profile unmeasured. The period evolution and repeating brightenings are consistent with stellar activity.

## Previous reports

The Gaia team reported a brightening on 15 November 2019 and VSX classifies the star as BY+UV with a blank period field. ATLAS reported a raw Lomb–Scargle peak at 0.820697 days in a `dubious` row with a blank adopted period. Exact identifiers and position were checked on 10 December 2026 against prior reports, Gaia rotation and flare tables and available TESS flare catalogs. The checked sources did not report independent verification and localization of the period, its subsequent weakening or the two later TESS events. [Gaia discovery report](https://www.wis-tns.org/object/2019vat/discovery-cert) · [ATLAS catalog](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/AJ/156/241) · [AAVSO VSX](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=B/vsx/vsx)

## Confidence and open questions

The 0.821-day period describes brightness modulation. The true rotation period and unresolved companions remain open. The two dated TESS flares are separate observations.

## Reproduce

Retrieve ZTF DR24 PSF photometry by Gaia position and TESS cutouts for Sectors 22, 45, 46, 48 and 72. Use the same ZTF r detection group for both seasonal fits. Compare the ATLAS raw-period row and fit TESS pixel harmonics and event difference images at the two dated brightenings.

The attached tables record the derived measurements and comparisons.
