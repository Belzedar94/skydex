---
id: tic-66955501-eclipse-timing
name: The eclipses of TIC 66955501 follow Gaia’s 1,044-day orbit
short_description: Two ground surveys see a known binary’s eclipses arrive early and late.
claim: The timing shifts of the 0.65428-day eclipses in TIC 66955501 follow a prediction based on Gaia’s 1,044-day orbit and three TESS sectors.
claim_type: link
kind: eclipsing binary timing
moving: false
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-10"
viewer: figure
coords: {ra_deg: 82.82008728, dec_deg: 41.06278577}
identifiers: ["TIC 66955501", "Gaia DR4 194303667638420992", "Gaia DR3 194303667638420992"]
images:
  fov_arcsec: 90
  survey: auto
  figure: findings/assets/tic-66955501-eclipse-timing/eclipse-timing.webp
  figure_caption: "Each point is a seasonal timing measurement. The curve shows the Gaia-based prediction scaled using TESS. The bars show the timing error in each ground survey."
summary_rows:
  - {label: "ASAS-SN timing error", value: "7.8 → 2.6 min", dim: "13 seasons, RMS"}
  - {label: "ZTF timing error", value: "13.3 → 4.4 min", dim: "6 seasons, RMS"}
  - {label: "Dec 11 observing test", value: "19 min apart", dim: "10:29 vs 10:49 p.m. in Winnipeg"}
reproduce:
  command: python3 findings/code/tic-66955501-eclipse-timing/replay.py
  files:
    - {label: "Timing comparisons and figure", path: findings/code/tic-66955501-eclipse-timing/replay.py}
    - {label: "Measured seasonal eclipse timings", path: findings/code/tic-66955501-eclipse-timing/season-timings.csv}
    - {label: "Gaia orbits, TESS epochs and public data sources", path: findings/code/tic-66955501-eclipse-timing/orbit.json}
    - {label: "December 11 forecast", path: findings/code/tic-66955501-eclipse-timing/forecast.py}
    - {label: "Template for observers", path: findings/code/tic-66955501-eclipse-timing/eclipse-template.csv}
    - {label: "All twelve screening results", path: findings/code/tic-66955501-eclipse-timing/sample-results.csv}
    - {label: "Replay from public light curves", path: findings/code/tic-66955501-eclipse-timing/reduction/README.md}
  data_inputs: "Gaia DR4 NSS two-body solutions, TESS QLP sectors 59, 73 and 86 at MAST, ASAS-SN Sky Patrol V3 star 1874576, ZTF g-band PSF photometry at IRSA."
credit:
  observed_by: "ESA Gaia and DPAC, NASA TESS and MIT QLP, ASAS-SN and ZTF"
  measured_by: "Rob Sneiderman (@Robby955)"
  found_by: "Gaia published the eclipses and both periods. Rob Sneiderman measured the connection between the eclipse timings and the long orbit."
data:
  survey: "Gaia, TESS, ASAS-SN, ZTF"
  release: "Gaia DR4, MAST QLP, ASAS-SN Sky Patrol V3 and public ZTF light curves at IRSA"
  usage_rules: "Original analysis of public data. Survey credits and input links are included below."
known_check:
  date: "2026-12-10"
  sources: ["Gaia DR4 NSS", "VSX", "SIMBAD", "TESS EB Catalog", "Czavalinga et al. (2023)", "published eclipse-timing candidate lists"]
  result: "The binary and both periods were known. We found no prior object-specific measurement linking the eclipse times to the long orbit in the sources checked."
reported_to: "not yet"
---

## Evidence

Gaia DR4 has two solutions for this source, an eclipsing binary with a 0.65428038-day period and an astrometric and spectroscopic orbit of 1,044.25 ± 4.68 days. We measured when the eclipses arrived. Both eclipses shift together in ASAS-SN as predicted by the long orbit. The combined eclipse timings from an independent survey, ZTF, favor the same prediction. [Gaia DR4 solutions for this source](https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+source_id%2Csolution_type%2Cperiod%2Cperiod_error+FROM+gaiadr4.nss_two_body_orbit+WHERE+source_id%3D194303667638420992) · [Earlier Gaia eclipsing-binary record](https://www.aavso.org/vsx/index.php?view=detail.top&oid=4291120)

![Seasonal eclipse times in ASAS-SN and ZTF, with the Gaia and TESS timing prediction](assets/tic-66955501-eclipse-timing/eclipse-timing.webp)

## Measured

We took the shape and phase of the long orbit from Gaia. TESS sectors 59, 73 and 86 fixed the sign and amplitude of the predicted delay before we examined the ground timings. For each ground survey, each model fits the same two quantities, the eclipse epoch and mean inner period. The outer orbit stays fixed. The comparison orbit was assigned in advance from a different star.

- **ASAS-SN.** Across 13 seasons, including the Gaia orbit reduces the RMS timing error from 7.8 to 2.6 minutes. The constant-period, Gaia and comparison models give χ² values of 52.82, 7.73 and 581.35, respectively.
- **ZTF.** Across six seasons in the targeted follow-up, the same prediction reduces the RMS error from 13.3 to 4.4 minutes. The three χ² values are 17.61, 2.58 and 35.92 in the same order.

## Confidence

We selected 12 targets in advance. Ten had sufficient TESS coverage. Two passed the ASAS-SN test, including one previously published triple, and none passed for its assigned comparison orbit. The test required at least five seasons and a χ² improvement of at least nine over each alternative. For TIC 66955501 the result survives timing each eclipse separately, changing the ASAS-SN reduction, and dropping any one year. The three TESS epochs alone can be fit exactly by either orbit. The ground timings provide the discriminating evidence. [All twelve outcomes](code/tic-66955501-eclipse-timing/sample-results.csv) · [Czavalinga et al.](https://doi.org/10.1051/0004-6361/202245300)

TESS difference images in sectors 59 and 86 place the missing light from both eclipses between 1.8 and 4.0 arcseconds from the catalogue position of TIC 66955501 using a 2.5-pixel aperture. The nearest catalogued neighbor, TIC 701023967, is 6.66 arcseconds away and supplies only about 0.065% as much TESS-band light as the target. Even a total eclipse there would be too shallow to produce the roughly 2% dips. [Difference-image centroids and cutouts](code/tic-66955501-eclipse-timing/tess-difference-images.csv)

## Inferred

The common timing shift supports a physical association between the eclipsing pair and the orbit Gaia measured. It is consistent with light taking longer to reach us when the pair is farther away along its orbit. The timing data leave the individual masses, the source of Gaia’s measured radial velocities and any dynamical contribution to the delay open.

## December 11 observing window

**TIC 66955501** is at **05h31m16.82s, +41°03′46.03″** (ICRS). Observe the deeper eclipse from **Friday, December 11, 2026 at 8:50 p.m. to Saturday at 12:50 a.m. Winnipeg time**, or **December 12, 01:50–05:50 UTC**. The target stays above 40° from Winnipeg during that interval. [Manitoba time](https://www.gov.mb.ca/timechange/index.html)

- **Constant inner period.** Predicted template center at 10:29 p.m. Winnipeg time (03:29 UTC, BJD TDB 2461386.65151).
- **Including the Gaia orbit.** Predicted template center at 10:49 p.m. Winnipeg time (03:49 UTC, BJD TDB 2461386.66487).

The two predictions are **19.24 minutes apart** before rounding. Changing the ASAS-SN reduction moves the orbital prediction about four minutes earlier. The forecast uses phase 0.955 of the TESS template. Interpolating the template bottom moves both centers about three minutes later. Record both sides of the eclipse at roughly two-minute cadence or faster, use exposure-midpoint times, and fit a shift of the supplied template. A time with a few minutes’ uncertainty would test the prediction at this orbital phase. Report the fitted BJD TDB, uncertainty, filter and observatory location. [Observer template](code/tic-66955501-eclipse-timing/eclipse-template.csv) · [Forecast code](code/tic-66955501-eclipse-timing/forecast.py)

## Left out and open questions

ZTF was checked after this target stood out in ASAS-SN. It has too few seasons to test each eclipse separately, and removing either 2024 or 2025 weakens its result below the screening threshold. Ten scorable targets give little precision on the survey-wide false-alarm rate. Our searches of the catalogues and available object lists found no earlier measurement of this timing connection. Some large candidate samples lack complete public object lists, so priority remains open. [TESS EB Catalog](https://tessebs.villanova.edu/66955501) · [Gaia DR3 eclipsing-binary catalogue](https://doi.org/10.1051/0004-6361/202245330)

## Reproduce

Run the timing and forecast scripts from the repository root. The first refits the seasonal measurements and optionally writes the plot. The second prints both forecasts and the sensitivity to the photometric reduction. The raw-data replay includes public input URLs and verification steps. [Code and data](code/tic-66955501-eclipse-timing/) · [Raw-data replay](code/tic-66955501-eclipse-timing/reduction/README.md)

```sh
python3 findings/code/tic-66955501-eclipse-timing/replay.py eclipse-clock.webp
python3 findings/code/tic-66955501-eclipse-timing/forecast.py
```

The analysis uses ESA Gaia mission data processed by DPAC, public NASA TESS photometry from the MIT Quick-Look Pipeline at MAST, ASAS-SN Sky Patrol V3 (Shappee et al., in preparation, Kochanek et al. 2017, Shappee et al. 2014), and public Zwicky Transient Facility photometry served by NASA/IPAC IRSA. ASAS-SN release ID `85548276addd484b7350baf89097b074d920afab0ecdef6fb997ef7de4e4af9b`. [Gaia archive](https://gea.esac.esa.int/archive/) · [QLP at MAST](https://archive.stsci.edu/hlsp/qlp) · [ASAS-SN citations](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) · [ZTF at IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html)

## Corrections

Initial timing measurement and observing forecast, December 10, 2026.
