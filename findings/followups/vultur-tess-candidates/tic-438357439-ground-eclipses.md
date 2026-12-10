---
parent: vultur-tess-candidates
id: tic-438357439-ground-eclipses
title: "Two ground surveys catch the predicted eclipses of TIC 438357439"
kind: follow-up
author: "Rob Sneiderman (@Robby955)"
date: 2026-12-10
summary: "ASAS-SN caught TIC 438357439 fading at ten eclipse times predicted from TESS. VISTA resolved the same source 34.2 arcseconds from the VULTUR target and saw it fade in two exposures during one predicted eclipse in 2010."
evidence:
  - label: Optical recurrence
    value: "29 simultaneous measurements of both stars in 10 predicted eclipses. Median event flux loss was 12.0% at TIC 438357439 and −2.0% at TIC 438342844. The neighbor faded more in all ten events."
  - label: Resolved infrared measurement
    value: "VISTA VIRAC2 source 16028231002302 lost 15.8% and 12.6% in Ks on 2010-08-10, 5.7 minutes apart on two detectors, relative to ten stars measured on each exposure."
  - label: Prediction
    value: "Five TESS sector timings give BJD(TDB) = 2459337.1419584 + 28.81389147 × cycle. Ground observations were selected within two hours of each predicted center."
  - label: Scope
    value: "Independent ground-based evidence for the source identified in Skydex PR #48. The eclipsing companion remains unclassified."
reported_to: "not yet"
reproduce:
  command: "cd findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses && python -m pip install -r requirements.txt && python fetch.py && python analyze.py && python -m unittest -v && python plot.py"
  data_inputs: "ASAS-SN Sky Patrol V3 release-pinned light curves, ESO VIRAC2 time series, SkyMapper DR4, five TESS sector timings"
  files:
    - {label: "Methods, survey credits and replay instructions", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/README.md}
    - {label: "Public archive queries and source IDs", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/fetch.py}
    - {label: "Timing, flux baselines and same-exposure comparisons", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/analyze.py}
    - {label: "The ten ASAS-SN events", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/results/events-sub_ref.csv}
    - {label: "VISTA measurements in and out of eclipse", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/results/vista-differential.csv}
    - {label: "Rebuild the comparison figure", path: findings/followups/vultur-tess-candidates/code/tic-438357439-ground-eclipses/plot.py}
    - {label: "Optical recurrence and resolved infrared photometry", path: findings/followups/vultur-tess-candidates/assets/tic-438357439-ground-eclipses/ground-eclipses.png}
---

Gilang Adam reported a dip in the TESS aperture of TIC 438342844. Kostov et al. had flagged its neighbor TIC 438357439 as eclipse-like. Tim Lantin then traced five TESS eclipses, recurring every 28.8136 days, to that neighbor. This follow-up asks whether independent telescopes saw the neighbor dim at the predicted times. [VULTUR finding](https://skydex.org/vultur-tess-candidates) · [Kostov et al., Table 2](https://content.cld.iop.org/journals/0067-0049/279/2/50/revision1/apjsade2d8t2_mrt.txt) · [Lantin's TESS analysis](https://github.com/macrogrants/skydex/pull/48)

![Left, the neighbor dims more than the original target at all ten ASAS-SN events. Right, two VISTA measurements of the neighbor are fainter than their comparison stars.](assets/tic-438357439-ground-eclipses/ground-eclipses.png)

**ASAS-SN measured both stars on the same images.** The neighbor dimmed by 5.4% to 17.9% across ten eclipses from July 2018 to March 2026. Each eclipse counts once. The median paired flux-loss difference was 13.64 percentage points. Shifting the same four-hour window through the rest of the orbit gave a maximum of 7.05 points across 171 windows. Coverage varies by phase, so this comparison gives no calibrated false-alarm probability. A second reduction of the same images also recovers the dip. [ASAS-SN Sky Patrol](https://asassn-v3.ifa.hawaii.edu/docs/data-stars.html)

**VISTA separates the neighbor from the original target.** On 2010-08-10, under 0.74–0.77 arcsecond seeing, two Ks measurements landed 1.21 and 1.31 hours after the predicted center. Omitting any one TESS sector keeps both points inside the fixed window. The two exposures sample one eclipse, and VISTA also recorded isolated faint points outside eclipse. Together with the optical recurrence, the resolved measurements support an eclipse at the neighbor's position. The measurements leave the nature of the eclipsing companion open. [VIRAC2 catalog](https://www.eso.org/qi/catalog/show/429) · [Measurement tables and methods](code/tic-438357439-ground-eclipses/README.md)

Based on data obtained from the ESO Science Archive Facility with DOI: https://doi.org/10.18727/archive/68. ASAS-SN survey and Sky Patrol acknowledgments are included with the code.
