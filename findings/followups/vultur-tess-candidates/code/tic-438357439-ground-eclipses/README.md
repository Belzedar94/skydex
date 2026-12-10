# Ground-based eclipses at TIC 438357439

The neighbor of VULTUR target TIC 438342844 faded in ten optical eclipses predicted from TESS. A resolved infrared source at the neighbor's position also faded in two exposures six minutes apart on 2010-08-10. This adds independent ground-based evidence for the light source identified in Tim Lantin's merged Skydex follow-up. The type of eclipsing companion remains open. [Skydex PR #48](https://github.com/macrogrants/skydex/pull/48)

## What the archives show

ASAS-SN recorded 29 matched exposures in ten eclipses from 2018 to 2026. At the median event, TIC 438357439 lost 12.02% of its flux and the original target was 2.03% brighter than its baseline. The neighbor faded more in all ten events.

On 2010-08-10, VISTA measured losses of 15.79% and 12.64% against ten comparison stars in each of two exposures. Seeing was 0.77 and 0.74 arcseconds. The original target lies 34.2 arcseconds away. SkyMapper DR4 had no exposures within two hours of a predicted center.

The TESS-only fit to sectors 38, 64, 65, 99 and 101 gives mid-eclipse BJD(TDB) = 2459337.1419584 + 28.81389147 × cycle. Each four-hour window is centered on this prediction. The archive times did not enter the fit. Omitting any one TESS sector puts both VISTA exposures between 0.83 and 1.42 hours after the predicted center. This measures sensitivity to the choice of sectors. It does not give a formal timing uncertainty.

## How the measurements were compared

ASAS-SN sources were matched by Gaia DR3 ID and joined on the same image, including the nearby 1.33-day binary as a third field control. The primary analysis uses quality-zero subtraction-plus-reference flux on images marked good. Each star's reference flux is the median of nightly medians in a ±45-day window, on the same camera, field, filter and reference image. The reference needs five other nights and excludes points within six hours of eclipse. First take the median within each eclipse, then across eclipses. This counts each eclipse once. The median of the paired per-exposure neighbor-minus-target contrasts, aggregated by eclipse, is 13.64 percentage points. The second reduction, using the same survey exposures, gives 13.19% and −0.24% depths at the neighbor and original target. The ranking persists with 25- and 80-day baselines. The maximum median paired contrast in 171 four-hour off-phase windows is 7.05 percentage points. Those windows have unequal coverage. This comparison is descriptive.

VIRAC2 source 16028231002302 matches the neighbor within 0.013 arcseconds. The two catalog detections are 5.70 minutes apart, on detectors 5 and 8, at +1.21 h and +1.31 h. Both have zero photometric flags and unique source assignments. The baseline is specific to the star and detector and excludes all points within six hours of a prediction. The median of comparison-star residuals on each exposure removes a common frame offset. The central 95% of off-eclipse losses ranges from −2.49% to +3.65%. The catalog also has isolated low points away from eclipse, including a 48% loss. The two adjacent exposures sample one event. VIRAC2 supplies the resolved measurement of the neighbor, and ASAS-SN supplies the contemporaneous comparison with the original target. Blending in ASAS-SN limits interpretation of the absolute depths. VISTA cannot distinguish an unresolved companion at the same position.

## Prior work and attribution

Kostov et al. had already flagged TIC 438357439 as eclipse-like. Tim Lantin used TESS difference images to identify this neighbor and reported a 28.8136-day recurrence. The archival follow-up here tests that prediction using independent telescopes. In the OGLE Galactic disk eclipsing and ellipsoidal catalog, the nearest entry is OGLE-GD-ECL-256547 at 40.0 arcseconds. The catalog comparison alone cannot establish historical priority. [Kostov et al., Table 2](https://content.cld.iop.org/journals/0067-0049/279/2/50/revision1/apjsade2d8t2_mrt.txt) · [Lantin's Skydex follow-up](https://github.com/macrogrants/skydex/pull/48) · [OGLE catalog paper](https://arxiv.org/abs/2611.25024)

## Reproduce

From this directory, use Python 3.13. The five TESS sector timings are in tess-maxima.csv. The committed measurements in results/ are sufficient to render the figure offline. To repeat the archive analysis from the beginning, run the following commands.

```sh
python -m pip install -r requirements.txt
python fetch.py
python analyze.py
python -m unittest -v
python plot.py
```

fetch.py queries public survey archives and caches the responses in raw/. The two ASAS-SN release IDs and three Sky Patrol source IDs are pinned in the script. analyze.py writes per-image, per-event and control tables to results/. plot.py regenerates the published PNG under the finding's assets directory. To refresh the optional OGLE catalog cross-match, run python ogle.py after fetch.py.

ASAS-SN Sky Patrol V3 release identifiers are 323dcb2d955c0a18 (subtraction plus reference flux) and db0f41e10a70de2f (second reduction). Credit to ASAS-SN Sky Patrol V3 (Shappee et al., in preparation), Shappee et al. (2014) and Kochanek et al. (2017). Sky Patrol V3 is operated by the University of Hawaiʻi Institute for Astronomy and The Ohio State University. Funding includes State of Hawaiʻi salary support through the University of Hawaiʻi, Moore Foundation grants GBMF5490 and GBMF10501, Sloan Foundation grants G-2021-14192 and G-2026-79678, and NSF grant AST-2407205. [ASAS-SN citation policy](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) · [SkyMapper DR4](https://skymapper.anu.edu.au/data-release/dr4/)

Based on data obtained from the ESO Science Archive Facility with DOI: https://doi.org/10.18727/archive/68. The near-infrared measurements are from VIRAC2, Smith et al. (2025). [ESO time-series catalog](https://www.eso.org/qi/catalog/show/429) · [VIRAC2 paper](https://academic.oup.com/mnras/article/536/4/3707/7929876)
