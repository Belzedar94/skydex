---
id: vultur-eclipse-periods
name: Eclipse periods and source checks for Project VULTUR
short_description: A known binary contributes a recurring signal to the TIC 314001570 aperture. The original dip remains unexplained.
claim: Eight of 24 Project VULTUR target IDs match the IJspeert et al. eclipsing-binary candidate catalog. TESS data establish a repeat interval for HD 144343 and link the dip in the TIC 462454008 aperture to neighboring TIC 462454007. For TIC 363933313, the TESS period matches the spectroscopic orbit cataloged on the brighter Gaia DR4 source. In the TIC 314001570 aperture, TESS detects eclipses of the known neighbor TIC 314001495. The source of VULTUR’s larger event is still unknown.
claim_type: link
status: candidate
kind: eclipse timing and source attribution
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-09"
moving: false
viewer: figure
images:
  figure: findings/assets/vultur-eclipse-periods/tic-314001570.webp
  figure_caption: Six sector stacks locate the recurring light loss near TIC 314001495. The larger single dip in the TIC 314001570 light curve remains unexplained.
identifiers: ["HD 144343", "TIC 297958526", "TIC 462454008", "TIC 462454007", "TIC 363933313", "Gaia DR4 5807703710225879680", "Gaia DR4 5807703710225879552", "TIC 314001570", "TIC 314001495", "Gaia DR3 5859634022396113152"]
summary_rows:
  - {label: "Earlier catalog", value: "8 of 24 exact TIC matches"}
  - {label: "Periodic subset", value: "5 IJspeert matches, sixth flagged by Chakraborty et al."}
  - {label: "TIC 297958526", value: "7 eclipses, 23.112 d"}
  - {label: "TIC 462454008 aperture", value: "14 eclipses, 12.1977 d"}
  - {label: "TIC 363933313", value: "4.686578 d spectroscopic orbit on brighter Gaia source"}
  - {label: "TIC 314001570 aperture", value: "96–326 ppm from a known eclipsing neighbor"}
reproduce:
  command: python findings/code/vultur-eclipse-periods/verify.py
  files:
    - {label: "Catalog query, timing fits, phase controls, and image localization", path: findings/code/vultur-eclipse-periods/replay.py}
    - {label: "Offline checks against the submitted measurements", path: findings/code/vultur-eclipse-periods/verify.py}
    - {label: "Plot from measured curves and positions", path: findings/code/vultur-eclipse-periods/figure.py}
    - {label: "All 24 original targets and their catalog matches", path: findings/code/vultur-eclipse-periods/catalog-crossmatch.csv}
    - {label: "Individual eclipse timings and depths", path: findings/code/vultur-eclipse-periods/timings.csv}
    - {label: "Per-sector fitted sky coordinates", path: findings/code/vultur-eclipse-periods/positions.csv}
    - {label: "TIC 363933313 Gaia crossmatch and orbit query", path: findings/code/vultur-eclipse-periods/tic-363933313/gaia.py}
    - {label: "Both Gaia sources and the cataloged orbit", path: findings/code/vultur-eclipse-periods/tic-363933313/gaia-pair.csv}
    - {label: "TIC 363933313 TESS pixel download", path: findings/code/vultur-eclipse-periods/tic-363933313/fetch.py}
    - {label: "TIC 363933313 photometry and difference images", path: findings/code/vultur-eclipse-periods/tic-363933313/measure.py}
    - {label: "TIC 363933313 measured eclipses and controls", path: findings/code/vultur-eclipse-periods/tic-363933313/events.csv}
    - {label: "TIC 363933313 figure generation", path: findings/code/vultur-eclipse-periods/tic-363933313/plot.py}
    - {label: "TIC 314001570 archive queries, pixel stacks and QLP windows", path: findings/code/vultur-eclipse-periods/tic314_aperture.py}
    - {label: "TIC 314001570 sector positions and aperture flux loss", path: findings/code/vultur-eclipse-periods/tic-314001570/positions.csv}
    - {label: "TIC 314001570 windows at the original dip phase", path: findings/code/vultur-eclipse-periods/tic-314001570/windows.csv}
    - {label: "TIC 314001570 figure from the measured data", path: findings/code/vultur-eclipse-periods/tic314_figure.py}
  data_inputs: "Project VULTUR's 24-row Skydex sample, CDS J/A+A/691/A242/obaf-eb1, MIT QLP light curves, MAST TESScut pixels, TESS SPOC sector 12 TCE, CDS J/MNRAS/499/4011 and Gaia DR4 resolved-pair, photometry, eclipsing-binary and orbit tables"
credit:
  found_by: "Gilang Adam and Project VULTUR reported the original events. IJspeert et al. published the earlier eclipsing-binary candidate catalog. Chakraborty, Wheeler and Kipping flagged TIC 363933313 as an eclipsing binary candidate in 2020. Gaia DPAC published the spectroscopic orbit. TIC 314001495 and its period were already cataloged by Gaia DR3 and AAVSO VSX."
  measured_by: "Rob Sneiderman performed the crossmatch, multi-year eclipse timing and TESS pixel follow-up, and linked the 4.6866-day eclipse to the published Gaia orbit on the brighter source. He measured the recurring contribution of TIC 314001495 to the TIC 314001570 aperture."
  observed_by: "NASA TESS, the MIT Quick-Look Pipeline team and ESA Gaia/DPAC"
known_check:
  date: "2026-12-09"
  sources: ["Project VULTUR Skydex entry and evidence repository", "IJspeert et al. EB catalog and per-cycle fits", "AAVSO VSX", "SIMBAD", "Kostov et al. TESS EB catalog", "NASA Exoplanet Archive", "TIC v8.2", "Chakraborty et al. (2020) Table A1", "Gaia DR4 NSS and photometry", "Gaia DR3 and DR4 eclipsing-binary catalogs", "Villanova TESS EB catalog"]
  result: "HD 144343 already has an EB-candidate entry. Its published SPOC and QLP year-three period fields are −1. TIC 462454007 already has two published periods near 12.2 days. Chakraborty et al. already flagged TIC 363933313 at 4.6865 d. Gaia DR4 published the matching orbit on the brighter source. Gaia DR3 and VSX list TIC 314001495 as an eclipsing binary at 0.42008 days. Credit here is for the VULTUR associations, the multi-year timing and the source check."
reported_to: "Skydex community follow-up on the Project VULTUR entry."
---

## Which prior catalog entries apply?

Gilang Adam reported 24 TESS signals, including 18 seen as single dips, and invited observers to look for repeats. I compared those 24 targets with the **eclipsing-binary candidate table** published by IJspeert et al. in 2024. Eight have the same TIC identifier. Five of the six periodic VULTUR signals also agree within 0.017% with a published period or half-period. Half-period agreement can arise when both stars eclipse during an orbit. Both studies used TESS, and a catalog match alone leaves the physical source open. [Original Skydex entry](https://github.com/macrogrants/skydex/blob/63bc37d405daf20d8ed59b459b0d356f860cace4/findings/vultur-tess-candidates.md) · [IJspeert et al.](https://arxiv.org/abs/2409.20540) · [All 24 rows](code/vultur-eclipse-periods/catalog-crossmatch.csv)

The periods agree directly for TIC 142148228 (0.78058 days), TIC 451027736 (5.55297 days) and TIC 465453262 (1.32069 days). For TIC 438467637 and TIC 456609929, the earlier periods of 2.322566 and 4.567222 days are twice the VULTUR values to within the same tolerance.

The three other exact matches were reported as single dips. For TIC 259117607, the published 28.843878-day QLP clock places an eclipse within three minutes of VULTUR’s event. TIC 307717272 also appears in the earlier catalog, but its tabulated year-three eclipse epochs do not reproduce the reported event at the listed periods. HD 144343 had a positive eclipse classification with no positive period recorded. [Catalog query for the three stars](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F691%2FA242%2Fobaf-eb1&TIC=259117607%2C307717272%2C297958526&-out=TIC%2Ct0QLPy3%2CPerQLPy3%2Cscore)

## The known eclipsing binary in the TIC 314001570 aperture

**TIC 314001495 was already a cataloged eclipsing binary.** Gaia DR3 lists it as source `5859634022396113152`. Both Gaia DR3 and AAVSO VSX give a period of 0.42008 days. It lies 46.06″ from the VULTUR target TIC 314001570. We measured how much light from that neighbor disappears during eclipse inside a 2.2-pixel-radius TESS aperture centered on the VULTUR target. [Gaia DR3 catalog row](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/358/veb&Source=5859634022396113152) · [VSX entry](https://www.aavso.org/vsx/index.php?view=detail.top&oid=10354180)

We used Gaia DR4’s published period and eclipse phase to predict primary eclipses before measuring the TESS pixels. Across sectors 37, 38, 64, 65, 99 and 100, 350 predicted windows had enough exposures inside and on both sides of eclipse. Combining them separately in each sector placed the center of the missing light **1.7–5.5″ from the binary** and **42.4–48.2″ from the VULTUR target**. The aperture lost **96–326 parts per million (ppm)** across those six stacks. The centroids are measured relative to the steady light in the field. TESS blends stars within a few arcseconds of the binary. [Gaia inputs](code/vultur-eclipse-periods/tic-314001570/gaia.csv) · [Sector measurements and quarter-cycle controls](code/vultur-eclipse-periods/tic-314001570/positions.csv)

**The original dip remains unexplained.** VULTUR reported a 1,940 ppm event at BTJD 2327.6248. Using the same window estimator on every covered cycle of the MIT Quick-Look Pipeline light curve, we measured 7,337 ppm at that epoch and a median of **−8 ppm over the other 297 windows**. This tests whether the large event repeats at the binary’s period while keeping its phase fixed to VULTUR’s reported time. [VULTUR report](https://github.com/macrogrants/skydex/blob/63bc37d405daf20d8ed59b459b0d356f860cace4/findings/vultur-tess-candidates.md) · [All 298 QLP windows](code/vultur-eclipse-periods/tic-314001570/windows.csv)

![Sector 37 difference image, six sector centroids, and the separate test of the original VULTUR event](assets/vultur-eclipse-periods/tic-314001570.webp "Localization of the recurring eclipse and test of the VULTUR event")

## TIC 363933313 and the brighter Gaia star

Chakraborty, Wheeler and Kipping (2020) listed **TIC 363933313** at **4.6865 days**, with an **11.931%** dip and the classification `eb` (likely eclipsing binary). This was the sixth periodic VULTUR target, the one outside the five IJspeert catalog matches. VULTUR recovered the period and flagged its adopted Gaia source for elevated RUWE. [2020 catalog row](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/MNRAS/499/4011/tablea1&TIC=363933313) · [VULTUR crossmatch, row 51](https://github.com/bO-05/project-vultur-remeasurement/blob/ffd0b9bc06e8d86eeb9c296f6af76fb7ffbe2ade/data/gaia_dr4_crossmatch.csv#L51)

**The source association is the contribution here.** Gaia DR4 resolves a 0.245″ pair at the TIC position. VULTUR matched the fainter source (G = 12.44, `5807703710225879552`). Gaia catalogs a single-lined spectroscopic orbit on the **brighter source** (G = 11.14, `5807703710225879680`). Its period of **4.686578 ± 0.000144 days** agrees with the TESS sector 12 period of **4.68663 days**. Gaia measured a velocity semi-amplitude of **33.75 ± 0.87 km/s** from 51 accepted primary velocities. The catalog fit includes scan-angle terms and flags some double-lined observations. This independent orbital clock points to the brighter source as the likely host of the eclipsing binary. [Both Gaia components](code/vultur-eclipse-periods/tic-363933313/gaia-pair.csv) · [ESA spectroscopic-orbit row](https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+source_id%2Cperiod%2Cperiod_error%2Csemi_amplitude_primary%2Csemi_amplitude_primary_error+FROM+gaiadr4.nss_two_body_orbit+WHERE+source_id%3D5807703710225879680)

Holding the sector 12 period, epoch and secondary-eclipse offset fixed, we measured **33 primary eclipses** (median core depth **11.16%**) and **40 secondary eclipses** (**0.82%**, near phase 0.48). Both repeat in every usable sector (12, 39, 66, 93, 101, 102 and 103). The 37 quarter-phase controls have a median depth of −0.005%. In sector 100 the target fell on detector row 2072, outside the illuminated area. The primary difference-image centers lie within 0.65″ of the blended photocenter. The sector 12 SPOC offset from the catalog position is 0.12″ ± 2.50″. TESS localizes the eclipses to the pair but cannot distinguish its two members. [Event depths and controls](code/vultur-eclipse-periods/tic-363933313/events.csv) · [Per-sector positions](code/vultur-eclipse-periods/tic-363933313/locations.csv) · [Sector 12 SPOC catalog](https://stdatu.stsci.edu/missions/tess/catalogs/tce/tess2019141104532-s0012-s0012_dvr-tcestats.csv)

![Primary and secondary TESS eclipses of TIC 363933313 and the sector 66 image of the missing light](assets/vultur-eclipse-periods/tic-363933313.webp)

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

For TIC 363933313, `plot.py` redraws the figure from the submitted measurements. To repeat the association and photometry, run the following from `findings/code/vultur-eclipse-periods` in the same environment. The Gaia query starts with VULTUR’s pinned source match and checks both members of its resolved pair. The pixel analysis uses a 2.2-pixel aperture, estimates the local baseline 0.15–0.30 days on each side, and measures the median loss within 0.035 days of each predicted center.

```sh
cd tic-363933313
python gaia.py
python fetch.py
python measure.py
python plot.py
python ../verify.py
```

For TIC 314001570, run the following from `findings/code/vultur-eclipse-periods`. The first command draws the figure from the submitted tables. The archive replay queries Gaia DR4, downloads a TESScut image series and a QLP light curve for each of the six sectors, and writes fresh tables to the output directory.

```sh
python tic314_figure.py
python tic314_aperture.py --cache replay-cache --out replay-results/tic-314001570
python tic314_figure.py --data replay-results/tic-314001570 --out replay-results/tic-314001570.webp
```

## Corrections

- 2026-12-09 — Added TIC 363933313, the 2020 binary-candidate classification, the seven-sector TESS check and the link to the spectroscopic orbit on the brighter Gaia source.
- 2026-12-09 — Added the six-sector detection of eclipses from the known neighbor TIC 314001495 in the TIC 314001570 aperture and tested for a repeat of the original dip.
