---
id: repsolda-wobble-interpretation
name: Repsolda’s 7.7-hour wobble matches half its optical rotation period
short_description: Asteroid Repsolda’s reported wobble is close to half the optical rotation period
claim: The published Gaia short-window periods agree with half the independently observed rotation period of (906) Repsolda.
  Treating the same modulation as the mutual period of the tentative 240 km occultation moonlet would require unusually high
  bulk density under the stated size assumptions.
claim_type: model comparison
status: candidate
kind: asteroid-rotation-and-occultation
moving: true
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: data-plot
coords: null
identifiers:
- (906) Repsolda
- MPC 906
- JPL 2000906
summary_rows:
- label: Optical rotation
  value: 15.368 h
- label: Half-period
  value: 7.684 h
reproduce:
  files:
  - path: findings/code/repsolda-wobble-interpretation/period-and-density-comparison.json
    label: Period and density comparison
  - path: findings/code/repsolda-wobble-interpretation/repsolda-window-fits.csv
    label: Repsolda window fits
  data_inputs: Compare the published Gaia short-window fits for (906) Repsolda with half the independent optical rotation
    period. For the conditional occultation comparison use the reported projected separation of 240 km. Derive the minimum
    mass from Kepler’s law at pericenter and apocenter bounds and evaluate the stated adopted component radii.
credit:
  observed_by: Gaia, Alkema optical light curve, IOTA
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia, Alkema optical light curve, IOTA
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia FPR Liberato et al. binary-candidate supplement and Gaia DR4 Solar System analysis
  - Alkema ground optical rotation measurements and JPL small-body parameters
  - IOTA original occultation report and public binary-association discussions
  - Exact object, period and separation searches in public literature and SkyDex
  - IOTA 2026 discussion explicitly connecting the Gaia period and tentative 240 km occultation feature
  result: The wobble, rotation and tentative occultation are published individually. The reviewed records did not quantify
    the object-specific half-rotation agreement and corresponding 240 km orbital density constraint. The signal mechanisms
    and the reality of the occultation feature remain unresolved.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: Gaia wobble fits and half the optical rotation period
    x_label: Gaia observation window (year)
    y_label: Period (hours)
    series:
    - label: Gaia window fit
      style: points
      points:
      - - 2016
        - 7.70749
      - - 2018
        - 7.65298
    - label: Optical rotation harmonic
      style: line
      points:
      - - 2016
        - 7.684
      - - 2018
        - 7.684
---

## Evidence

**Candidate interpretation.** The Gaia short-window astrometric periods for asteroid (906) Repsolda agree with the 7.684-hour harmonic of its independently measured rotation. A 7.7-hour mutual orbit for the object tentatively proposed in a 2023 stellar occultation would require an unusually high bulk density at the reported projected separation. The origin of the astrometric signal and the reality of the occultation feature remain open.

## Independent periods

The Gaia Focused Product Release candidate supplement gives 7.707 ± 0.35 h for a March 2016 observing window and 7.653 ± 0.31 h for May 2018. Six nights of independent ground optical photometry give a 15.368 ± 0.001 h rotation period, whose half-period is 7.684 h. Both Gaia estimates are within 0.04 h of that value. [Gaia FPR candidate supplement](https://doi.org/10.5281/zenodo.18675577) · [Optical rotation measurement](https://mpbulletin.org/issues/MPB_40-3.pdf#page=16).

Fitting the fixed 7.684-hour harmonic to 26 Gaia DR4 transits in the window beginning 13 May 2018 gives a 0.30 mas along-scan semiamplitude and reduces χ² by 22.05 against a local trend plus field-of-view offset with a 0.2 mas uncertainty floor. At 0.6 mas the improvement is 3.13. Leaving out one day at a time gives a summed improvement of 22.26 at the lower floor. The FPR and DR4 samples draw on the same Gaia observations. The preliminary fit cannot distinguish the rotation harmonic from a separate frequency near 7.7 h. [Gaia DR4 Solar System analysis](https://arxiv.org/abs/2612.04628).

## Conditional occultation test

An independent occultation observation on 25 January 2023 UT reported a tentative secondary dip roughly 240 km in projection from the asteroid. Its interpretation as an approximately 10 km moonlet remains uncertain. If it is the same object and the Gaia period is the mutual orbital period, Kepler’s law gives these lower bounds for spherical diameters of 70 and 10 km. [Original occultation report](https://www.dr-ricknolthenius.com/events/20230124Repsolda/index.html) · [IOTA follow-up](https://iotaoccultations.groups.io/g/main/topic/possible_moonlet_for_asteroid/96579720) · [JPL small-body data](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=906&phys-par=1).

| Geometric assumption at 7.71 h | Minimum semimajor axis | Minimum system mean density |
| --- | ---: | ---: |
| Bound orbit, allowing the parabolic limit | 120 km | 7.37 g/cm³ |
| Orbit keeps both spherical bodies separated | 140 km | 11.70 g/cm³ |
| Circular orbit | 240 km | 58.93 g/cm³ |

The lower bounds are 5.04 and 8.32 g/cm³ for the first two cases if the primary is enlarged to 77.13 km and the period to 8.06 h. At a 200 km projected separation, the nominal nonoverlap bound becomes 7.37 g/cm³. A genuine mutual period twice 7.71 h would reduce each density by four. These sensitivities make the result a conditional test of the same-companion interpretation.

## Prior reports

The 2023 feature and Gaia FPR wobble are previously reported. IOTA discussion already associated the reported 7.71-hour candidate with the tentative approximately 240 km occultation feature. Existing Gaia methods discuss rotation-driven photocenter effects in general. The 10 December 2026 checks identified no earlier explicit, object-specific comparison quantifying both the optical harmonic and the density required by the tentative separation. [Published FPR methods](https://arxiv.org/abs/2605.22702) · [Public discussion of the Repsolda observations](https://iotaoccultations.groups.io/g/main/topic/interesting_rocks/120416026).

## Confidence and open questions

Agreement in period motivates rotational photocentre motion as an alternative. The occultation feature and wobble cause remain unresolved.

## Reproduce

Compare the published Gaia short-window fits for (906) Repsolda with half the independent optical rotation period. For the conditional occultation comparison use the reported projected separation of 240 km. Derive the minimum mass from Kepler’s law at pericenter and apocenter bounds and evaluate the stated adopted component radii.

The attached tables record the derived measurements and comparisons.
