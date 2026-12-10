---
id: sdss-j013855-gaia-21day-alias
name: ZTF observations disfavor the 21.913-day Gaia eclipse model for SDSS J013855.86+242939.2
short_description: Ground photometry challenges a geometric eclipse model for an already-known magnetic variable
claim: The published Gaia 21.91284-day geometric model fails to track the known magnetic CV candidate's faint states in ZTF.
  Independent bright detections in two predicted secondary eclipse windows favor a state-change interpretation of the Gaia
  fades.
claim_type: model comparison
status: candidate
kind: magnetic-cataclysmic-variable-candidate
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 24.73278603802739
  dec_deg: 24.494199930350362
  epoch_mjd: 57936.375
identifiers:
- SDSS J013855.86+242939.2
- Gaia DR3 291779226024624640
- Gaia DR4 291779226024624640
summary_rows:
- label: Tested Gaia period
  value: 21.91284 d
- label: Bright compatible secondary-window cycles
  value: '2'
reproduce:
  files:
  - path: findings/code/sdss-j013855-gaia-21day-alias/cv-ephemeris-sensitivity.json
    label: Cv ephemeris sensitivity
  - path: findings/code/sdss-j013855-gaia-21day-alias/eclipse-replay.json
    label: Eclipse replay
  data_inputs: Retrieve the Gaia DR4 eclipsing fit for the stated source and the three listed ZTF DR24 groups. Transfer the
    Gaia model to ZTF observation times, test the nominal and widened secondary windows, and compare the predicted depth with
    the observed bright points and extended faint intervals.
credit:
  observed_by: Gaia DR4, Zwicky Transient Facility
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, Zwicky Transient Facility
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Borisov et al. BTA observing report
  - TMTS magnetic CV candidate catalogue
  - Gaia DR4 eclipsing binary model
  - Exact alias and period searches
  result: The brightness states and CV candidate classification were previously reported. The reviewed records did not test
    the Gaia DR4 21.91284-day model against contemporaneous independent ZTF observations.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**SDSS J013855.86+242939.2 · Gaia DR3/DR4 291779226024624640**
ICRS target position approximately 24.73275°, +24.49425°. Evidence Rank 1 for the specific model comparison using Gaia epoch photometry and independent ZTF observations.

## Main result

Gaia DR4 assigned a 21.91284-day geometric eclipse model to this known magnetic cataclysmic-variable candidate. Independent ZTF observations corroborate the broad low state that contains Gaia's faint visits. The ZTF low-state observations occur throughout the proposed orbit, and the source is bright near Gaia's predicted eclipse centers in separate cycles. These observations favor long-lived brightness states over the published deep geometric-eclipse model. [Previously published magnetic CV candidate](https://www.mdpi.com/2218-1997/10/9/337)

## Measurements

- During the Gaia low-state window from approximately MJD 58654 to 58708, accepted ZTF medians are g = 17.265 and r = 17.016 mag. Out-of-window medians are g = 15.554 and r = 15.471 mag. All 17 g and 15 r points in that window are more than 0.65 mag fainter than the bright baseline. Gaia BP and RP become about 2.27 and 2.05 mag fainter in the independently identified low state. Those estimates use three BP and two RP faint-state visits.
- The 21.91284-day model has Gaussian eclipse centers at phases 0.14028 and 0.70672, with Gaia G-band fitted depths of 6.21 and 2.40 mag. Only 8 of 84 g deep nights and 9 of 103 r deep nights fall within two Gaussian widths of either nominal eclipse, with one-sided conditional night-test p-values of 0.74 and 0.89. The sample contains bright g = 15.611 at the nominal primary center to within 0.02 Gaussian widths and bright r = 15.492 at 0.33 widths from the nominal secondary center during the Gaia observing era.
- The secondary comparison survives conservative timing sensitivity. Taking the two-standard-error extremes of published period frequency, secondary phase and eclipse width, and allowing ±0.002 day for timing convention, leaves two r-band observations within two Gaussian widths in separate cycles. Both lie at the ordinary bright level. The primary detection is a nominal-ephemeris check and fails that stricter timing criterion. Gaia's reported reduced χ² of 1,781.5 already indicated a poor fit.

## Prior work and interpretation limits

The low and high states, magnetic CV interpretation and a 179.0 ± 2.3 minute photometric signal were previously reported. Archive and literature checks completed on 10 December 2026 found no prior direct ZTF phase test of the recent 21.913-day Gaia model. Bandpass-dependent depths and the underlying binary orbit remain uncertain. The empirical result concerns the large, recurring geometric eclipses represented by the Gaia model. [BTA observing report](https://www.sao.ru/Doc-k8/Telescopes/bta/reports/rep2023_2.pdf#page=11) · [TMTS CV catalogue](https://www.mdpi.com/2218-1997/10/9/337)

## Confidence and open questions

The bright points challenge the nominal secondary geometry. They do not measure an alternative orbital period or a new variable class.

## Reproduce

Retrieve the Gaia DR4 eclipsing fit for the stated source and the three listed ZTF DR24 groups. Transfer the Gaia model to ZTF observation times, test the nominal and widened secondary windows, and compare the predicted depth with the observed bright points and extended faint intervals.

The attached tables record the derived measurements and comparisons.
