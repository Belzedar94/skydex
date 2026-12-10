---
id: xmm-j180858-hard-xray-recurrence
name: Hard X-ray emission from 5XMM J180858.1−194822 returned after a faint state
short_description: Two X-ray telescopes verify that a known source returned to a bright hard state
claim: Unstacked XMM-Newton images verify a bright, faint and then bright sequence at 5XMM J180858.1−194822. Swift independently
  localizes later bright detections and finds their 3–10 keV rates at least 5.5 times its conservative June 2010 upper bound
  when comparing separate one-sided 95% limits.
claim_type: recovery
status: candidate
kind: recurrent-hard-xray-source
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 272.242475433317
  dec_deg: -19.8062358099341
identifiers:
- 5XMM J180858.1−194822
- 4XMM J180858.2−194822
- 3XMM J180858.2−194822
- LSXPS J180858.1−194823
- 5XMM 3015283300100016
summary_rows:
- label: Bright XMM epochs
  value: 2005, 2017, 2019, 2022
- label: Swift hard-band contrast
  value: ≥ 5.5×
reproduce:
  files:
  - path: findings/code/xmm-j180858-hard-xray-recurrence/compare-j180858.json
    label: Compare j180858
  - path: findings/code/xmm-j180858-hard-xray-recurrence/swift-count-contrast.json
    label: Swift count contrast
  - path: findings/code/xmm-j180858-hard-xray-recurrence/xmm-image-check.json
    label: Xmm image check
  data_inputs: Retrieve the listed HEASARC XMM PPS images for the X-ray source and public Swift XRT images and LSXPS observation
    table. Compare unstacked hard-band source apertures to the local annulus and magnetar control. Convert Swift accumulated
    counts and effective exposures to one-sided Poisson bounds within 3–10 keV.
credit:
  observed_by: XMM-Newton, Neil Gehrels Swift Observatory
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: XMM-Newton, Neil Gehrels Swift Observatory
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - 4XMM-DR12 aggregate variability record
  - Earlier Swift Fermi-field report
  - STONKS 2026 transient source table
  - SIMBAD, coordinate and exact alias searches
  result: Earlier records identify the source and flag its aggregate variability. The reviewed records did not document the
    dated bright–faint–bright sequence, the independent Swift hard-band comparison or the controlled distinction from the
    nearby magnetar.
reported_to: not yet
viewer_data:
  plot:
    mode: timeseries
    title: XMM-Newton flux across bright and faint epochs
    x_label: Observation MJD
    y_label: 0.2–12 keV flux (10⁻¹³ erg cm⁻² s⁻¹)
    series:
    - label: XMM epoch flux ± 1σ
      style: points
      points:
      - - 53447.9773611111
        - 3.9485200000000003
        - 0.422962
      - - 55444.6573263889
        - 0.136692
        - 0.183888
      - - 58002.0141666667
        - 10.280899999999999
        - 0.9754929999999999
      - - 58748.6142939815
        - 7.06166
        - 0.461061
      - - 59839.5864814815
        - 8.03356
        - 0.5909099999999999
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**5XMM J180858.1−194822 · 4XMM J180858.2−194822 · LSXPS J180858.1−194823 · 5XMM source 3015283300100016**
ICRS J2000 position 272.242475°, −19.806236°. Evidence Rank 1 from independent XMM-Newton and Swift X-ray observations. The physical class of the source remains open.

## Main result

XMM-Newton resolves a point source in a bright state in March 2005, a faint state in September 2010 and renewed bright emission in September 2017, 2019 and 2022. Swift independently localizes the bright source in three later observing groups and measures 3–10 keV rates at least 5.5 times its June 2010 upper bound when comparing separate one-sided 95% limits. These observations establish a return to a bright hard X-ray state. The duration and number of high-state episodes remain open.

## XMM-Newton measurements

| Epoch UTC | Observation | 0.2–12 keV flux in units of 10⁻¹³ erg cm⁻² s⁻¹ | Unstacked position check |
| --- | --- | ---: | --- |
| 18 March 2005 | 0301270501 | 3.949 ± 0.423 | Point source 2.64″ from target |
| 5 September 2010 | 0605990601 | 0.137 ± 0.184 | Forced measurement, no point source within 60″ |
| 6 September 2017 | 0804590201 | 10.281 ± 0.975 | Point source 1.18″ from target |
| 22 September 2019 | 0784303201 | 7.062 ± 0.461 | Point source 0.88″ from target |
| 17 September 2022 | 0913991301 | 8.034 ± 0.591 | Point source 0.87″ from target |

The 2010 statistical upper bound of `4.97 × 10⁻¹⁴ erg cm⁻² s⁻¹` is 6.28 times below the earlier 2005 lower bound and 16.84 times below the 2017 lower bound, using measured flux ±1.96 standard errors. Separate unstacked MOS1 and MOS2 images confirm the contrast. In 2010 both cameras had about 11 ks of usable exposure and negligible hard counts above the local background. Both recorded strong 4.5–12 keV detections in 2017, 2019 and 2022. A 2009 catalog minimum is excluded from the amplitude comparison because its two MOS cameras disagree.

The observations targeted the magnetar XTE J1810−197, 13.2′ from the candidate. The target's off-axis radius is nearly the same in the faint 2010 and bright 2017 pointings. The magnetar's unstacked total-band flux was `8.95 × 10⁻¹³` and `8.91 × 10⁻¹³ erg cm⁻² s⁻¹` in those observations. That control, the pointlike localization and the two-camera hard detections disfavor scattered light from the magnetar as the origin of the observed recurrence. [Magnetar monitoring](https://academic.oup.com/mnras/article/483/3/3832/5238741)

## Swift measurements

The LSXPS source lies within 1.02″ of the XMM position. Bright Swift images in 2019, 2020 and 2021 give source centroids within 1.8–2.6″ of that position after subtracting the local background. The independent bright 2019 Swift observation is 3.25 days after XMM measured the same position in a bright state. The Swift 13 June 2010 image has zero full-band counts in a 25″ target aperture despite 4,829 s of median live coverage.

The three 13–15 June 2010 Swift exposures total two 3–10 keV photons over 7,433 s of effective exposure. Assigning both photons to the source gives a one-sided 95% upper count rate of `8.47 × 10⁻⁴ counts/s`. Later independent groups on 25 September 2019, 11/25 August 2020 and 9 October 2021 give hard-band lower bounds above that limit by factors of 5.74, 5.50 and 6.05, respectively, after subtracting twice the estimated background. These compare separate one-sided 95% limits. Using a one-sided 97.5% bound on each component gives a conservative pairwise lower ratio of at least 4.32 for each bright group against the faint 2010 reference. The ratios compare count rates within Swift in one passband.

## Prior work and source identity

The 4XMM-DR12 catalog reports aggregate variability and flux extrema for this known source. The earlier Swift Fermi-field report lists the XMM positions and a stacked excess. Checks on 10 December 2026 found no report of the controlled dated recurrence, independent Swift localized high states or the Swift 2010 hard-band comparison. The field is crowded and lacks a secure optical counterpart, so the source class and any gamma-ray association remain unresolved. [4XMM-DR12 source table](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=IX%2F68) · [Earlier Swift field analysis](https://e1-swiftweb24.swift.psu.edu/unassociated/source.php?source=1FGLJ1808.5-1954c)

An exposure-aware search of bright XMM-Newton observations found no repeatable 18–1,200-second period. The strongest feature was near 56.36 seconds in the September 2019 visit. It fell short of the trial-adjusted threshold and failed a targeted test in six separate MOS visits. The observations still allow weaker or intermittent modulation.

UKIDSS and VVVX resolve multiple infrared sources in this crowded field. The Ks 17.20 source nearest the Swift center is 2.28″ from the XMM position, with a descriptive local chance-alignment estimate of 24% for an equally bright field source. Twelve VVVX cutouts give no convincing signal at either catalog center to a typical single-image sensitivity of Ks 16.9–17.0. The near-infrared visits lack contemporaneous X-ray coverage. The emitter has no secure counterpart in the checked archives.

## Confidence and open questions

The dated measurements establish a return to a bright state. Sparse cadence and unresolved source identity leave the physical class and episode durations open.

## Reproduce

Retrieve the listed HEASARC XMM PPS images for the X-ray source and public Swift XRT images and LSXPS observation table. Compare unstacked hard-band source apertures to the local annulus and magnetar control. Convert Swift accumulated counts and effective exposures to one-sided Poisson bounds within 3–10 keV.

The attached tables record the derived measurements and comparisons.
