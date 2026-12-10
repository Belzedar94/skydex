---
id: bps-cs-22956-0094-clock
name: The 0.388-day modulation at BPS CS 22956−0094 localizes to its Gaia source
short_description: Space and ground photometry trace a known sub-day signal to the hot-subdwarf system
claim: The known 0.388-day modulation in the TESS aperture of BPS CS 22956−0094 localizes to the target Gaia source over the
  resolved neighbors. Independent ASAS-SN photometry recovers the same clock, including agreement in phase near the earlier
  TESS observations.
claim_type: source attribution
status: candidate
kind: variable-hot-subdwarf-system
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 334.2338742261799
  dec_deg: -64.53077581138713
  epoch_mjd: 57936.375
identifiers:
- BPS CS 22956−0094
- TIC 234281664
- EC 22133−6446
- 2MASS J22165602−6431501
- Gaia DR3 6404530097924835968
- Gaia DR4 6404530097924835968
summary_rows:
- label: Photometric modulation
  value: about 0.38845 d
- label: Nearest resolved rival
  value: 8.0 arcsec
reproduce:
  files:
  - path: findings/code/bps-cs-22956-0094-clock/bps-clock-results.json
    label: Bps clock results
  - path: findings/code/bps-cs-22956-0094-clock/bps-clock-validation.json
    label: Bps clock validation
  - path: findings/code/bps-cs-22956-0094-clock/new-event-replay-results.json
    label: New event replay results
  - path: findings/code/bps-cs-22956-0094-clock/new-event-timing.json
    label: New event timing
  data_inputs: Retrieve TIC 234281664 TESS target pixels and light curves for Sectors 1, 27, 28 and 68. Fit the signed harmonic
    map with the camera point response at the Gaia scene positions. Query ASAS-SN Sky Patrol V3 by Gaia source or position
    and reproduce the frequency and half-series checks in g and V. S95 target pixels at 20 and 120 seconds supply the separate
    flare test.
credit:
  observed_by: TESS, ASAS-SN
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, ASAS-SN
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Snowdon et al. 2025 and Snowdon thesis
  - Xing et al. 2024 flare sample
  - SALT 2025 annual report
  - SIMBAD aliases and literature
  - Indexed SkyDex and exact sector and event-date searches
  result: Earlier work measured the blended TESS modulation and considered aperture contamination. The reviewed records did
    not report quantitative pixel assignment against the actual 8 and 12 arcsec rivals or the independent same-phase ASAS-SN
    signal.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**TIC 234281664 · Gaia DR4 6404530097924835968 · EC 22133−6446 · 2MASS J22165602−6431501**
ICRS J2000 22h16m56.007s, −64°31′50.16″. Evidence Rank 1 for the localized and independently measured optical clock. The unresolved stellar component producing it remains unknown. [SIMBAD identification](https://simbad.idia.ac.za/simbad/sim-id?Ident=%403351473&Name=BPS+CS+22956-0094&submit=submit)

Four TESS sectors assign the previously reported 0.388-day modulation to the target Gaia source. The nearest resolved red stars lie 8.0″ and 12.2″ away. Independently acquired ASAS-SN data recover the same period and an agreeing phase near the earlier TESS observations. The ASAS-SN aperture blends the scene. The direct spatial assignment comes from TESS.

## The recurring signal

Point-response fits to signed 0.388-day harmonic signal in individual TESS pixels localize it within 1.21–3.22″ of the target in Sectors 1, 27, 28 and 68. Fits at the best resolved rival each cost 4,160–19,025 conditional χ² units. These model differences describe the adopted pixel weighting and detector response. They are sensitive to interpixel covariance if interpreted as formal significance. The measured periods span 0.388367–0.388427 days. The fundamental semiamplitude drops from 2.274% in the first sector to 1.132% in Sector 68, with little change in the catalog aperture crowding fraction.

ASAS-SN V and g independently peak at 0.38845115 and 0.38845092 days, above their best ±1 and ±2 cycle/day aliases. Across the complete series, their semiamplitudes are 1.839 ± 0.155% and 0.626 ± 0.049%, respectively. Frequencies trained on each band’s first half recover 1.424 ± 0.228% in V and 0.452 ± 0.075% in g in the held-out halves. None of 4,096 night-phase shuffles per band matched its observed statistic. Near the early TESS windows, the independent g phase agrees within 0.11–0.36 radians. In overlapping V and g epochs the amplitudes are compatible. The full-series difference combines different passbands and time ranges. [ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/docs/api.html)

## A later brightening

An apparently unreported brightening in TESS Sector 95 peaked at BTJD 3883.738268, corresponding to 27 July 2025 at 05:41:57 on the barycentric UTC representation. The detector acquisition was at about 05:36:24 UTC. Native 20-second pixels show 31.9% peak excess and locate it 1.14″ from the target. The two-minute data place it 1.33″ away. This event was the only trigger in a five-sector screen and originally failed the aperture-level background veto. In a separate pixel replay, restoring the archived background leaves the fitted 20-second source excess at 78.25 e−/s, compared with 78.22 e−/s in the calibrated product. The spatially centered background change is under 0.07% of the excess-image norm. Twenty off-event injections recovered the distinction between the target and nearest neighbor at the measured amplitude. The two cadences share a spacecraft and the nearest good ground exposure was 16.96 hours later. The event remains a TESS-only result.

Six earlier TESS brightenings from the published flare sample also localize to this Gaia source after removing the 0.388-day component trained outside their event windows. Their best-fit positions are 0.57–3.46″ from the target. The flare-emitting stellar component and physical origin of the short modulation remain unresolved. Gaia’s separate cataloged photocentre orbit has a 1,017.5-day period. Its parameters alone do not identify the carrier of the optical modulation in this spectroscopically composite source. [Xing et al. 2024](https://arxiv.org/abs/2402.16018)

## Prior work

Snowdon and colleagues already reported the TESS period and tested alternative apertures. Their spectra have a K-like component and do not show short phase-locked radial velocities. Searches by exact identifiers and the new event date on 10 December 2026 found no report of the subpixel source comparison, matching ASAS-SN clock or Sector 95 event. [Snowdon et al. 2025](https://academic.oup.com/mnras/article/537/2/2079/7984511) · [Snowdon thesis](https://pure.qub.ac.uk/files/553658442/Analyses_of_single_and_binary_hydrogen-deficient_stars_with_the_Southern_African_Large_Telescope.pdf#page=62)

## Confidence and open questions

ASAS-SN verifies the clock in blended light. The independent location comes from TESS. The new S95 flare is TESS-only.

## Reproduce

Retrieve TIC 234281664 TESS target pixels and light curves for Sectors 1, 27, 28 and 68. Fit the signed harmonic map with the camera point response at the Gaia scene positions. Query ASAS-SN Sky Patrol V3 by Gaia source or position and reproduce the frequency and half-series checks in g and V. S95 target pixels at 20 and 120 seconds supply the separate flare test.

The attached tables record the derived measurements and comparisons.
