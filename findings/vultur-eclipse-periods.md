---
id: vultur-eclipse-periods
name: Eclipse periods and source checks for Project VULTUR
short_description: Seven eclipses repeat every 23.112 days near HD 144343. A second signal traces to a known neighbor.
claim: Eight of 24 Project VULTUR target IDs match the IJspeert et al. eclipsing-binary candidate catalog. TESS data establish a repeat interval for HD 144343 and link the dip in the TIC 462454008 aperture to neighboring TIC 462454007.
claim_type: link
status: candidate
kind: eclipse timing and source attribution
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-09"
moving: false
viewer: figure
images:
  figure: findings/assets/vultur-eclipse-periods/followup.webp
  figure_caption: Seven TESS eclipse profiles of HD 144343 and the fitted sky positions of the repeating dip near TIC 462454008.
identifiers: ["HD 144343", "TIC 297958526", "TIC 462454008", "TIC 462454007"]
summary_rows:
  - {label: "Earlier catalog", value: "8 of 24 exact TIC matches"}
  - {label: "Periodic subset", value: "5 of 6 agree in period or half-period"}
  - {label: "TIC 297958526", value: "7 eclipses, 23.112 d"}
  - {label: "TIC 462454008 aperture", value: "14 eclipses, 12.1977 d"}
reproduce:
  command: python findings/code/vultur-eclipse-periods/verify.py
  files:
    - {label: "Catalog query, timing fits, phase controls, and image localization", path: findings/code/vultur-eclipse-periods/replay.py}
    - {label: "Offline checks against the submitted measurements", path: findings/code/vultur-eclipse-periods/verify.py}
    - {label: "Plot from measured curves and positions", path: findings/code/vultur-eclipse-periods/figure.py}
    - {label: "All 24 original targets and their catalog matches", path: findings/code/vultur-eclipse-periods/catalog-crossmatch.csv}
    - {label: "Individual eclipse timings and depths", path: findings/code/vultur-eclipse-periods/timings.csv}
    - {label: "Per-sector fitted sky coordinates", path: findings/code/vultur-eclipse-periods/positions.csv}
  data_inputs: "Project VULTUR's 24-row Skydex sample, CDS J/A+A/691/A242/obaf-eb1, MIT QLP light curves and MAST TESScut pixels"
credit:
  found_by: "Gilang Adam and Project VULTUR reported the original events. IJspeert et al. published the earlier eclipsing-binary candidate catalog."
  measured_by: "Rob Sneiderman performed the crossmatch, multi-year eclipse timing and TESS pixel follow-up."
  observed_by: "NASA TESS and the MIT Quick-Look Pipeline team"
known_check:
  date: "2026-12-09"
  sources: ["Project VULTUR Skydex entry and evidence repository", "IJspeert et al. EB catalog and per-cycle fits", "AAVSO VSX", "SIMBAD", "Kostov et al. TESS EB catalog", "NASA Exoplanet Archive", "TIC v8.2", "Gaia"]
  result: "HD 144343 already has an EB-candidate entry. Its published SPOC and QLP year-three period fields are −1. TIC 462454007 already has two published periods near 12.2 days. Credit here is for the VULTUR associations, the multi-year timing and the source check."
reported_to: "Skydex community follow-up on the Project VULTUR entry."
---

## Which prior catalog entries apply?

Gilang Adam reported 24 TESS signals, including 18 seen as single dips, and invited observers to look for repeats. I compared those 24 targets with the **eclipsing-binary candidate table** published by IJspeert et al. in 2024. Eight have the same TIC identifier. Five of the six periodic VULTUR signals also agree within 0.017% with a published period or half-period. Half-period agreement can arise when both stars eclipse during an orbit. Both studies used TESS, and a catalog match alone leaves the physical source open. [Original Skydex entry](https://github.com/macrogrants/skydex/blob/63bc37d405daf20d8ed59b459b0d356f860cace4/findings/vultur-tess-candidates.md) · [IJspeert et al.](https://arxiv.org/abs/2409.20540) · [All 24 rows](code/vultur-eclipse-periods/catalog-crossmatch.csv)

The periods agree directly for TIC 142148228 (0.78058 days), TIC 451027736 (5.55297 days) and TIC 465453262 (1.32069 days). For TIC 438467637 and TIC 456609929, the earlier periods of 2.322566 and 4.567222 days are twice the VULTUR values to within the same tolerance.

The three other exact matches were reported as single dips. For TIC 259117607, the published 28.843878-day QLP clock places an eclipse within three minutes of VULTUR’s event. TIC 307717272 also appears in the earlier catalog, but its tabulated year-three eclipse epochs do not reproduce the reported event at the listed periods. HD 144343 had a positive eclipse classification with no positive period recorded. [Catalog query for the three stars](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F691%2FA242%2Fobaf-eb1&TIC=259117607%2C307717272%2C297958526&-out=TIC%2Ct0QLPy3%2CPerQLPy3%2Cscore)

## Two fields with repeat eclipses

**HD 144343 (TIC 297958526).** The VULTUR event in sector 39 recurs in sectors 65, 66, 93, 100, 101 and 102. Seven eclipse centers spanning 1,780 days give a mean interval of **23.112 days**. The fitted aperture depth ranges from about 1.3% to 1.7%. In all seven sectors, the center of the missing light falls within 2.5 arcseconds of HD 144343 on the TESS sky solution. This supports an eclipse on or very near the star. A closer unresolved companion remains possible. [Event timings](code/vultur-eclipse-periods/timings.csv)

**TIC 462454008.** Fourteen timed dips in seven sectors give a **12.1977-day** recurrence. The signal is displaced from the reported target in every sector. The fitted centers lie 18.7–21.7 arcseconds from that target and 0.6–3.7 arcseconds from **TIC 462454007**, the cataloged neighbor 18.5 arcseconds west. IJspeert et al. reported 12.192884 and 12.203290 days for that neighbor in separate observing years. The agreement in both sky position and timing identifies the likely source of the blended dip. [Measured positions](code/vultur-eclipse-periods/positions.csv) · [Earlier measurements for the neighbor](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F691%2FA242%2Fobaf-eb1&TIC=462454007&-out=TIC%2Ct0QLPy1%2CPerQLPy1%2Ct0QLPy3%2CPerQLPy3%2Cscore)

![TESS eclipse profiles and the sky position of the missing light](assets/vultur-eclipse-periods/followup.webp)

## Measurements and controls

The exploratory screen used the published durations in 159 available QLP light curves covering the 18 single-event fields. I selected the two fields above after finding repeated strong dips. For these two, I fitted a trapezoid and local baseline at covered predicted epochs in the quality-filtered QLP flux. Times are BJD TDB minus 2457000. Event centers, depths and durations are fitted quantities. A fit to the first three HD 144343 timings predicted the four later measured centers within 61 minutes. For the other field, the first seven predicted the next seven within 18 minutes. These are retrospective splits, and neither is a pre-registered forecast.

I measured the median depth again in fixed windows and at 63 evenly spaced nonzero phase shifts. HD 144343 yielded 13,178 ppm at the eclipse phase against a maximum of 226 ppm across the shifts. The TIC 462454008 aperture yielded 12,378 ppm against a maximum of 1,281 ppm. These are descriptive controls with different numbers of covered windows. The complete table includes those counts. In the independent pixel reduction, each sector's difference image subtracts the eclipse from the interpolated local baseline. A Gaussian with a tilted background locates the core of the lost light. The QLP curves and TESS images come from the same underlying observations. [Phase and coverage checks](code/vultur-eclipse-periods/phase-controls.csv) · [Input checksums](code/vultur-eclipse-periods/receipts.csv)

## Limits and credit

The eight matches document prior eclipse classifications. Blending, aliases and coexistence with other signals limit what a host-ID match establishes. The off-target source in the second field is an additional association outside those eight exact matches. A recurrence interval may be half an orbital period if similar primary and secondary eclipses alternate. Neither interval determines a companion mass. The HD 144343 timing fit excludes sector 12, for which the QLP product was unavailable and the extracted pixels contained no useful target flux, and sector 103, which missed the eclipse core. Independent resolved eclipse photometry or spectroscopy would further constrain the sources. Priority for the 23.112-day value outside the records reviewed is open.

## Replay

Use Python 3.13 in a virtual environment. The first check uses the bundled tables. The archive replay retrieves the public inputs and writes new measurements and a plot to a separate directory. The two follow-up targets and approximate trial intervals are fixed in the replay.

```sh
cd findings/code/vultur-eclipse-periods
python -m pip install -r requirements.txt
python verify.py
python replay.py --cache replay-cache --out replay-results
python figure.py --data replay-results --out followup.png
```

[Project VULTUR's earlier checks](https://github.com/bO-05/project-vultur-remeasurement) · [MIT QLP data description](https://archive.stsci.edu/hlsp/qlp) · [MAST TESScut](https://mast.stsci.edu/tesscut/)
