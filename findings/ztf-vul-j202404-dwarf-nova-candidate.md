---
id: "ztf-vul-j202404-dwarf-nova-candidate"
name: "ZTF20aacdugl (Gaia DR4 1829299998132187008)"
short_description: "Uncatalogued Vulpecula dwarf nova candidate with 9 ZTF outbursts (4.29 mag) and 2012 PS1 eruption."
subtitle: "Recurrent 4.29-mag blue dwarf nova outbursts across ZTF DR24 (2018–2025) and Pan-STARRS1 DR2 (2009–2013)"
claim: "Candidate uncatalogued Galactic recurrent dwarf nova at ICRS 306.018005, +22.511382 exhibiting 9 distinct ZTF DR24 outbursts spanning Δg = 4.289 and Δr = 4.115 mag (r_gr = 0.8822, p = 0.001), including a 18.07-day June 2025 eruption reaching g = 17.783, r = 17.906 mag, corroborated by an independent October 2012 Pan-STARRS1 DR2 outburst (z = 18.187 mag) and an isolated ultra-blue unclassified Gaia counterpart (BP − RP = −0.143 in DR4, −0.232 in DR3)."
claim_type: "new discovery"
kind: "dwarf-nova-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-vul-j202404-dwarf-nova-candidate/ps1_irg.webp"
      label: "Pan-STARRS1 i/r/g color (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-vul-j202404-dwarf-nova-candidate/dss2_color.webp"
      label: "DSS2 optical color (90\"×90\", N up, E left)"
    - src: "findings/assets/ztf-vul-j202404-dwarf-nova-candidate/unwise_neo7.webp"
      label: "unWISE neo7 W1/W2 (90\"×90\", N up, E left)"
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
    - ps1
    - dss2
    - unwise
  scale_label: '60"×60" PS1 / 90"×90" DSS2 & unWISE (N up, E left)'
coords:
  ra_deg: 306.018005
  dec_deg: 22.511382
  epoch_mjd: 60845.375
identifiers:
  - "ZTF20aacdugl"
  - "Gaia DR3 1829299998132187008"
  - "Gaia DR4 1829299998132187008"
  - "PSO J306.0180+22.5114"
summary_rows:
  - label: "ZTF DR24 total range"
    value: "Δg = 4.289, Δr = 4.115 mag"
    dim: "g: 17.783–22.072, r: 17.906–22.021 (114 r / 60 g nights, r_gr = 0.8822)"
  - label: "June 2025 eruption"
    value: "g = 17.783, r = 17.906 mag"
    dim: "18.07-d event (MJD 60841.3–60859.4, 10 r / 7 g nights, Δg = 3.617 from quiescence)"
  - label: "Independent PS1 DR2 (2009–2013)"
    value: "Oct 2012 eruption to z = 18.187 mag"
    dim: "objID 135013060180324162 (17 epochs; quiescent g=21.31–22.60, r=21.61–22.26)"
  - label: "Gaia DR3/DR4 counterpart"
    value: "G = 19.917, BP − RP = −0.143 (DR4)"
    dim: "DR3 G = 19.964, BP − RP = −0.232 (NOT_AVAILABLE); isolated (6.01\" to nearest star); DR4 unclassified"
  - label: "Local CCD neighbor control"
    value: "max |Δmed| = 0.0260 mag"
    dim: "8 outburst-matched field 641 stars (r = 18.14–18.95)"
viewer_data:
  export_pill: "ZTF20aacdugl · Uncatalogued 4.29-mag Vulpecula dwarf nova · BP−RP = −0.14 · 2012 PS1 + 9 ZTF outbursts"
  plot:
    mode: timeseries
    x_label: "Modified Julian Date (MJD)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF DR24 zr nightly median (N=114)"
        color: "#dc2626"
        style: "points"
        points:
          - [58343.201, 21.373]
          - [58344.219, 21.442]
          - [58346.316, 22.008]
          - [58676.357, 20.998]
          - [58703.308, 21.572]
          - [58715.342, 21.394]
          - [58785.09, 21.34]
          - [58852.084, 18.594]
          - [58860.087, 18.534]
          - [59022.448, 22.021]
          - [59097.258, 20.657]
          - [59264.553, 20.703]
          - [59311.493, 18.938]
          - [59338.472, 21.257]
          - [59340.422, 19.768]
          - [59349.448, 21.226]
          - [59362.455, 20.968]
          - [59386.42, 20.574]
          - [59390.37, 20.354]
          - [59396.398, 21.053]
          - [59412.386, 21.687]
          - [59485.218, 18.475]
          - [59487.244, 19.426]
          - [59489.191, 20.352]
          - [59490.155, 18.969]
          - [59491.173, 18.211]
          - [59497.207, 18.706]
          - [59512.143, 21.48]
          - [59527.12, 21.221]
          - [59670.469, 21.507]
          - [59737.449, 22.018]
          - [59779.384, 21.351]
          - [59817.238, 21.37]
          - [59819.251, 21.59]
          - [59849.158, 21.194]
          - [59853.208, 21.731]
          - [59855.281, 21.748]
          - [59861.246, 20.52]
          - [59863.25, 20.318]
          - [59867.175, 21.002]
          - [59870.176, 21.266]
          - [59872.132, 21.17]
          - [59874.146, 21.588]
          - [60016.506, 18.42]
          - [60029.475, 19.966]
          - [60051.451, 21.499]
          - [60056.478, 21.472]
          - [60083.464, 21.378]
          - [60085.459, 21.689]
          - [60087.407, 21.699]
          - [60092.395, 21.78]
          - [60110.355, 21.7]
          - [60112.392, 21.634]
          - [60174.261, 19.156]
          - [60178.257, 21.074]
          - [60193.272, 21.477]
          - [60201.191, 21.566]
          - [60205.21, 21.557]
          - [60255.144, 20.619]
          - [60404.004, 20.06]
          - [60421.424, 20.546]
          - [60422.407, 19.351]
          - [60423.451, 20.045]
          - [60430.456, 21.014]
          - [60460.393, 21.259]
          - [60463.41, 21.63]
          - [60471.373, 21.569]
          - [60479.364, 19.592]
          - [60482.362, 18.337]
          - [60483.36, 18.028]
          - [60484.349, 17.98]
          - [60485.371, 18.071]
          - [60487.412, 18.333]
          - [60488.372, 18.338]
          - [60489.366, 18.337]
          - [60490.396, 18.707]
          - [60491.418, 18.598]
          - [60494.362, 19.471]
          - [60500.384, 19.997]
          - [60502.362, 20.925]
          - [60505.384, 21.463]
          - [60516.398, 19.344]
          - [60520.365, 21.476]
          - [60539.308, 19.581]
          - [60553.371, 21.05]
          - [60555.196, 21.413]
          - [60558.303, 20.897]
          - [60559.221, 20.161]
          - [60572.194, 20.868]
          - [60578.198, 21.111]
          - [60596.133, 19.723]
          - [60607.154, 21.119]
          - [60625.125, 19.102]
          - [60636.123, 21.132]
          - [60821.374, 21.517]
          - [60832.446, 21.41]
          - [60841.369, 18.381]
          - [60843.414, 17.906]
          - [60845.329, 17.96]
          - [60847.33, 18.229]
          - [60849.296, 18.375]
          - [60851.384, 18.558]
          - [60853.36, 18.823]
          - [60855.347, 19.8]
          - [60857.403, 20.467]
          - [60859.322, 19.94]
          - [60861.356, 20.782]
          - [60863.329, 21.497]
          - [60867.324, 20.667]
          - [60877.323, 21.334]
          - [60908.238, 19.953]
          - [60910.295, 20.839]
          - [60911.314, 21.452]
          - [60935.206, 21.499]
      - label: "ZTF DR24 zg nightly median (N=60)"
        color: "#16a34a"
        style: "points"
        points:
          - [58367.276, 21.74]
          - [58376.235, 21.891]
          - [59056.421, 21.836]
          - [59077.357, 21.741]
          - [59090.294, 19.558]
          - [59098.212, 21.35]
          - [59143.184, 21.654]
          - [59311.455, 18.809]
          - [59340.443, 19.811]
          - [59348.45, 21.929]
          - [59369.407, 21.444]
          - [59387.361, 18.451]
          - [59428.258, 21.688]
          - [59458.281, 21.538]
          - [59485.259, 18.345]
          - [59487.207, 19.351]
          - [59489.226, 21.199]
          - [59491.258, 17.924]
          - [59497.167, 18.591]
          - [59502.228, 20.468]
          - [59525.123, 21.745]
          - [59853.282, 21.352]
          - [59865.191, 19.088]
          - [60016.498, 18.343]
          - [60054.452, 21.04]
          - [60083.437, 21.755]
          - [60089.438, 21.767]
          - [60174.318, 19.133]
          - [60223.152, 21.263]
          - [60235.179, 21.364]
          - [60255.124, 21.354]
          - [60258.151, 20.704]
          - [60422.477, 19.634]
          - [60479.431, 19.451]
          - [60482.423, 18.258]
          - [60484.399, 17.79]
          - [60485.416, 18.019]
          - [60489.443, 18.31]
          - [60490.354, 18.525]
          - [60491.461, 18.652]
          - [60494.415, 19.565]
          - [60500.389, 20.081]
          - [60516.318, 19.627]
          - [60559.279, 20.009]
          - [60596.172, 19.901]
          - [60625.182, 19.011]
          - [60841.288, 18.457]
          - [60843.288, 17.963]
          - [60845.375, 17.783]
          - [60849.338, 18.407]
          - [60853.312, 18.78]
          - [60855.396, 19.793]
          - [60857.329, 20.957]
          - [60859.359, 20.106]
          - [60861.426, 21.393]
          - [60877.286, 21.421]
          - [60883.333, 22.072]
          - [60908.296, 19.952]
          - [60909.306, 19.464]
          - [60911.26, 21.662]
reproduce:
  command: "python3 findings/code/ztf-vul-j202404-dwarf-nova-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-vul-j202404-dwarf-nova-candidate/reproduce.py"
      label: "Deterministic script recomputing every quoted statistic from bundled CSVs"
    - path: "findings/code/ztf-vul-j202404-dwarf-nova-candidate/lightcurve.csv"
      label: "ZTF DR24 photometry (fields 592, 641; 219 rows)"
    - path: "findings/code/ztf-vul-j202404-dwarf-nova-candidate/ps1_epochs.csv"
      label: "MAST Pan-STARRS1 DR2 individual detections (objID 135013060180324162; 17 rows)"
    - path: "findings/code/ztf-vul-j202404-dwarf-nova-candidate/neighbors.csv"
      label: "Outburst-matched field 641 local reference stars (8 stars)"
  repo: null
  data_inputs: "ZTF DR24 light curves (OIDs 592113200066178, 592213200077939, 641104400050278, 641204400087518 via NASA/IPAC IRSA nph_light_curves and SNAD DR24); MAST Pan-STARRS1 DR2 detection catalog (objID 135013060180324162); Gaia DR3 & DR4 TAP; ALeRCE ZTF alert broker; accessed 2026-12-11."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Oschin Schmidt), ESA Gaia, Pan-STARRS1"
  measured_by: "IPAC ZTF Science Data System (DR24), STScI MAST PS1 DR2, ESA DPAC (Gaia DR3/DR4), green-notes analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF DR24, Pan-STARRS1 DR2, Gaia DR3/DR4, DSS2, unWISE"
  release: "ZTF DR24, Pan-STARRS1 DR2, Gaia DR3, Gaia DR4, unWISE neo7"
  usage_rules: "All data retrieved from public open-access archives (NASA/IPAC IRSA, SNAD ZTF DR24, STScI MAST, ESA Gaia Archive, ALeRCE, CDS Aladin, Legacy Survey viewer); no proprietary data."
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX (VizieR B/vsx/vsx via vizier.idia.ac.za, 20\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "SIMBAD TAP (simbad.cfa.harvard.edu, 30\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "NED TAP (NEDTAP.objdir, 15\" cone; pos ctrl NGC 4151 -> 10 hits): 0 matches at source (unrelated WISEA/2MASS stars at 13.2\"–14.0\")"
    - "Gaia DR3 TAP & VizieR I/358/varisum (20\" cone; pos ctrl -> 1 hit): static entry Gaia DR3 1829299998132187008 (G = 19.964, BP-RP = -0.232, phot_variable_flag = NOT_AVAILABLE), 0 hits in Gaia DR3 variability summary"
    - "Gaia DR4 TAP (gaiadr4.gaia_source & vari_classifier_result, 15\" cone): isolated source Gaia DR4 1829299998132187008 at 0.096\" (G = 19.917, BP-RP = -0.143) carries generic flag phot_variable_flag = VARIABLE with phot_variable_best_class = null (vari_classifier_result row has classifier_best_class_name = null, prob = null)"
    - "Chen+2020 ZTF periodic (J/ApJS/249/18/table2, 20\", pos ctrl -> 1 hit), ASAS-SN Variables (II/366/catv2021, 20\", pos ctrl -> 1 hit), ATLAS Variables (J/AJ/156/241/table4, 20\", pos ctrl -> 1 hit), Ritter-Kolb CV (B/cb/cbdata, 20\", pos ctrl -> 1 hit), Downes CV (V/123A/cv, 20\"), Szkody SDSS CV (J/AJ/142/181/table1, 20\"), Szkody ZTF Yr1 (J/AJ/159/198/table1, 20\"), Szkody ZTF Yr2 (J/AJ/162/94/table1, 20\"), Inight+2023 CV (J/MNRAS/524/4867/table1, 20\"): 0 matches"
    - "Milliquas v8 (VII/294/catalog, 15\"), Quaia (J/ApJ/964/69/quaia, 15\"), CatWISE2020 (II/365/catwise, 5\"), NVSS (VIII/65/nvss, 20\"), GALEX AIS (II/312/ais, 10\"), eRASS1 (J/A+A/682/A34/erass1-m, 20\"): 0 matches"
    - "Lasair ZTF TNS crossmatch (pos ctrl ZTF25abpkzta -> AT 2025xdz) & CBAT TOCP: 0 transient reports"
    - "NASA/IPAC IRSA SPLICES (pos ctrl WISEA J063308.50+043003.3 -> hit): 0 matches"
    - "arXiv API, OpenAlex, web search on ZTF20aacdugl, Gaia DR3/DR4 1829299998132187008, PSO J306.0180+22.5114, and coordinates: 0 publications"
    - "Skydex repository + live open PRs + 29,128 batch CSV coordinates (github_preflight.py): CLEAR (exit 0)"
  result: "No prior variable-star classification, cataclysmic-variable catalog entry, TNS transient report, or publication exists as of 2026-12-11. Gaia DR3 records only a static entry (phot_variable_flag = NOT_AVAILABLE), Gaia DR4 flags source 1829299998132187008 only as an unclassified generic VARIABLE (phot_variable_best_class = null, vari_classifier_result = null), and the automated alert broker ALeRCE assigns the raw stream ID ZTF20aacdugl (103 positive difference-image detections spanning MJD 59090.274–60909.302) with no prior human vetting or VSX/TNS/SIMBAD registration."
reported_to: "not yet"
---

## Evidence

- **Pre-registered selection & blind benchmark:** Identified using the pre-registered ZTF DR24 dual-band variability detector (`catflags == 0`, `0 < magerr < 0.25`, nightly medians, multi-night `zg`+`zr` excursion with `r_gr >= 0.70` within 3 days), previously benchmarked blindly on 14 known dwarf novae and dippers (13/14 recovered, 0/10 quiet Gaia DR3 controls, 0/40 uncorrelated artifact controls).
- **Recurrent 4-mag dual-band outbursts & June 2025 superoutburst:** Across `114` clean `zr` nights (`143` epochs) and `60` clean `zg` nights (`75` epochs) spanning MJD `58343.201`–`60935.206` across overlapping fields `592, 641`, `ZTF20aacdugl` exhibits `9` distinct eruptions brighter than `r = 19.6` mag from a faint quiescent baseline (`r_p75 = 21.449`, `g_p75 = 21.400` mag; faintest detections `r = 22.021`, `g = 22.072`), peaking at `g = 17.783` and `r = 17.906` mag (`Δg = 4.289`, `Δr = 4.115` mag). The flagship June 2025 eruption (MJD `60841.288`–`60859.359`, `18.07` d) is tracked across `10` clean `zr` and `7` clean `zg` nights, rising by `Δg = 3.617` and `Δr = 3.543` mag above quiescence. Across `62` dual-band pairs within 3 days, `zg` and `zr` correlate at `Pearson r = 0.8822` (`0/1000` shuffled permutations exceeded this value; `p = 0.001`).
- **Independent 16-year multi-survey corroboration (Pan-STARRS1 DR2 + Gaia DR3/DR4 + ALeRCE):**
  - **Pan-STARRS1 DR2 (2009–2013):** The exact `0.03"` optical counterpart `PSO J306.0180+22.5114` (`objID 135013060180324162`, `17` detections spanning MJD `55032.54`–`56486.53`) shows quiescent detections in `g` (`21.313`–`22.600`, `N=6`), `r` (`21.612`–`22.261`, `N=6`), and `i` (`21.488`–`21.735`, `N=2`), **and independently captured bright archival outburst detections**: `z = 18.187` (MJD `56228.263`), `z = 18.384` (MJD `56228.274`), `y = 19.640` (MJD `56408.615`) — proving recurrent eruptions extending back at least 13 years prior to the June 2025 ZTF outburst.
  - **Gaia DR3 & DR4:** ESA Gaia independently detects the exact optical counterpart (`Gaia DR3/DR4 1829299998132187008`, `0.096"` offset) with an extreme blue color (`BP − RP = −0.232` in DR3, `−0.143` in DR4; `G = 19.964` / `19.917`) and flags it in DR4 as an unclassified `VARIABLE`, confirming both a hot compact accretion-disk SED and real pre-2020 variability.
  - **ALeRCE ZTF alerts:** `103/103` positive difference-image detections (`ZTF20aacdugl`) between MJD `59090.274` and `60909.302`.
- **Split-half & outburst-matched local neighbor controls:** Odd/even chronological split halves of clean `zr` exposures recover peak-to-peak swings of `4.054` mag (odd) and `4.189` mag (even), and during the June 2025 eruption odd/even exposures independently reach `3.592` and `3.495` mag above quiescence. All `8` outburst-matched reference stars (`r = 18.136`–`18.950`) in field `641` stayed flat throughout the June 2025 outburst (`max |Δmed| = 0.0260` mag, median `0.0044` mag).
- **Visual cutout & crowding inspection:** The `60"×60"` Pan-STARRS1 `i/r/g`, `90"×90"` DSS2, and `90"×90"` unWISE `neo7` cutouts show completely uncrowded, dark sky centered on the `~21.5`-mag quiescent target with zero diffraction spikes, galaxies, bright blends, or mid-IR dust emission. The nearest Gaia DR4 star is `6.01"` S (`Gaia DR4 1829300002433506432`, `G = 20.724`, `NON_VARIABLE`).

## Measured

- **ICRS Position (`Gaia DR4 1829299998132187008`):** `RA = 306.018005°`, `Dec = +22.511382°` (`20h 24m 04.32s, +22° 30′ 41.0″`; Galactic `l = 63.7°, b = -8.7°`), matching `PSO J306.0180+22.5114` to `0.03"` and the ZTF alert centroid to `0.096"`.
- **Gaia DR3/DR4 Counterpart:** DR3 `G = 19.9640 mag`, `BP − RP = −0.2319 mag` (`phot_variable_flag = NOT_AVAILABLE`); DR4 `G = 19.9166 mag`, `BP − RP = −0.1427 mag` (`phot_variable_flag = VARIABLE`, `phot_variable_best_class = null`, 2-parameter astrometry).
- **ZTF DR24 Photometry (`catflags == 0`, `0 < magerr < 0.25`; `218` clean of `219` rows across fields `592, 641`):**
  - `zr` (`114` nights, `143` exposures): min `17.906` mag (MJD `60843.414`), 75th-percentile quiescence `21.449` mag, max `22.021` mag (`Δr_ptp = 4.115`, `Δr_p75 = 3.543` mag).
  - `zg` (`60` nights, `75` exposures): min `17.783` mag (MJD `60845.375`), 75th-percentile quiescence `21.400` mag, max `22.072` mag (`Δg_ptp = 4.289`, `Δg_p75 = 3.617` mag).
  - Color evolution (`38` same-night pairs): outburst median `g - r = -0.063` mag (`r < 19.5`) vs quiescent `g - r = +0.149` mag (`r > 21.0`); slope `dg/dr = 1.115`.
  - Lomb-Scargle (`0.5`–`1000` d): aperiodic (max power `0.4819` at `0.965` d in `zr`; `0.5057` at `0.962` d in `zg`).
- **Pan-STARRS1 DR2 Individual Epochs (`objID 135013060180324162`, MJD `55032.54`–`56486.53`, `N = 17`):**
  - `g` (`N=6`): `21.313`–`22.600` mag (`Δ = 1.287`)
  - `r` (`N=6`): `21.612`–`22.261` mag (`Δ = 0.649`)
  - `i` (`N=2`): `21.488`–`21.735` mag (`Δ = 0.248`)
  - `z` (`N=2`): `18.187`–`18.384` mag (October 2012 outburst)
  - `y` (`N=1`): `19.640` mag (April 2013 bright detection)
- **Distinct ZTF DR24 Outbursts (`r < 19.6`, separated by >= 30 d; N = `9`):**

| MJD Window | Peak `zr` (mag) | Peak `zg` (mag) | Outburst Nights (`r` / `g`) |
|---|---:|---:|---:|
| `58852.084` – `58860.087` | `18.534` | — | `2` / `0` |
| `59311.493` – `59311.493` | `18.938` | `18.809` | `1` / `1` |
| `59485.218` – `59497.207` | `18.211` | `17.924` | `5` / `4` |
| `60016.506` – `60016.506` | `18.420` | `18.343` | `1` / `1` |
| `60174.261` – `60174.261` | `19.156` | `19.133` | `1` / `1` |
| `60422.407` – `60422.407` | `19.351` | `19.634` | `1` / `1` |
| `60479.364` – `60539.308` | `17.980` | `17.790` | `13` / `9` |
| `60625.125` – `60625.125` | `19.102` | `19.011` | `1` / `1` |
| `60841.369` – `60853.360` | `17.906` | `17.783` | `7` / `6` |

## Inferred

- **Primary physical interpretation (Recurrent Dwarf Nova — SU UMa / SS Cyg candidate):** Recurrent `3.5`–`4.3` mag eruptions from a `~21.5`-mag quiescence up to `g = 17.783` mag (`18.07`-day duration in June 2025, extending back to an independent October 2012 `z = 18.187` mag Pan-STARRS1 eruption), combined with an extreme blue `Gaia BP − RP = −0.143` (DR4) / `−0.232` (DR3) mag color and blue outburst `g - r = -0.063` mag at Galactic latitude `b = -8.7°`, strongly diagnose a Galactic dwarf nova (likely SU UMa or SS Cyg subtype) powered by thermal-viscous accretion-disk instabilities.
- **Alternative hypotheses considered:**
  - *Supernova / TDE:* Ruled out by `9` recurrent ZTF eruptions across 2020–2025 plus an independent 2012 Pan-STARRS1 outburst and zero host galaxy.
  - *Blazar / quasar:* Disfavored by the discrete 2–3 week `~4`-mag dwarf-nova outburst pulses, ultra-blue `BP − RP = −0.143 / −0.232` color (much bluer than reddened low-latitude blazars at `b = -8.7°`), and zero CatWISE2020/AllWISE mid-IR, NVSS radio, Milliquas, or Quaia detections.
  - *Eruptive YSO / UXor:* Ruled out by the blue optical SED and complete absence of AllWISE/NEOWISE/CatWISE mid-IR excess.

## Confidence

- **Astrophysical reality — High (computed + multi-instrument):** Supported by `9` recurrent ZTF DR24 outbursts spanning `Δg = 4.289` and `Δr = 4.115` mag (`r_gr = 0.8822`, `0/1000` permutations, `p = 0.001`), split-half confirmation (`3.592` / `3.495` mag during June 2025), `0.0260` mag neighbor stability, `103/103` positive ALeRCE alerts, independent October 2012 Pan-STARRS1 DR2 outburst (`z = 18.187` mag), and independent Gaia DR4 `VARIABLE` detection.
- **Physical classification as a dwarf nova — High (judgment call):** Recurrent `4`-mag eruptions lasting ~2–3 weeks across 13+ years from an isolated `BP − RP = −0.143 / −0.232` star are uniquely diagnostic of a dwarf nova, though outburst spectroscopy and time-series photometry are needed for formal confirmation and orbital/superhump period determination.
- **Novelty — High (computed catalog verification on 2026-12-11):** Confirmed `0` prior classifications or catalog entries in VSX, SIMBAD, NED (at source), TNS, CBAT TOCP, Gaia DR3 vari, Chen+2020, ASAS-SN, ATLAS, Ritter-Kolb, Downes, Szkody (SDSS & ZTF Yr1/Yr2), Inight+2023, eRASS1, Milliquas, Quaia, IRSA SPLICES, arXiv, and Skydex; Gaia DR4 carries only an unclassified generic `VARIABLE` flag (`vari_classifier_result = null`).

## Left out

- `0` ZTF DR24 epochs with `catflags != 0` and `1` epoch with `magerr >= 0.25` were excluded from summary statistics (`lightcurve.csv` retains all `219` rows across fields `592` and `641`). Three OIDs (`592213200077939`, `641104400050278`, `641204400087518`) were retrieved from the SNAD ZTF DR24 mirror (which pre-filters `catflags == 0` and reports heliocentric `HMJD`) while field `592` `zg` (`592113200066178`) was fetched directly from NASA/IPAC IRSA (`MJD`); the `<= 0.005 d` (`~7 min`) `HMJD`–`MJD` offset has zero effect on nightly medians or any quoted variability statistic.
- Legacy Survey DR10 does not cover this low-Galactic-latitude Vulpecula field (`b = -8.7°`), so Pan-STARRS1 `i/r/g`, DSS2 color, and unWISE `neo7` cutouts are supplied.

## Open questions

1. **Outburst spectroscopy & superhump timing:** During the next `~17.8`-mag eruption (observable with 0.4–1 m telescopes), optical spectroscopy and continuous high-cadence photometry can confirm Balmer/He I emission lines and search for superhumps to distinguish SU UMa vs SS Cyg subtypes.
2. **SPHEREx DR1 spectrophotometry:** Live NASA/IPAC IRSA SPHEREx DR1 covers this coordinate in spectral cube `hips5_cube-hips_20261026/3249` (`0.746–5.01 µm`, `341` spectral images), which can probe the quiescent/outburst near-IR continuum and search for a cool secondary star.

## Reproduce

Run from repository root (Python 3.10+, `numpy`, `pandas`, `astropy`; no network calls required):

```bash
python3 findings/code/ztf-vul-j202404-dwarf-nova-candidate/reproduce.py
```

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
- 2026-12-11: Added the exact `0.03"` MAST Pan-STARRS1 DR2 counterpart `objID 135013060180324162` (`PSO J306.0180+22.5114`, `17` detections including the independent October 2012 outburst to `z = 18.187` mag) and `ps1_epochs.csv`, replacing an earlier 1-detection neighboring PS1 entry; harmonized `Δg` rounding (`4.289` / `4.29` mag) and June 2025 peak (`g = 17.783` mag) directly to `reproduce.py`.
