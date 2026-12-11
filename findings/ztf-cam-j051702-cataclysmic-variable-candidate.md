---
id: "ztf-cam-j051702-cataclysmic-variable-candidate"
name: "ZTF19admgtkl (Gaia DR4 285684014598276352)"
short_description: "Uncatalogued Camelopardalis CV candidate with 2.88-mag ZTF DR24 g/r swings corroborated by Pan-STARRS1 DR2."
subtitle: "Aperiodic 2.88-mag dual-band optical variability across four ZTF DR24 fields (2018–2025) and 2010–2014 Pan-STARRS1 DR2"
claim: "Candidate uncatalogued Galactic cataclysmic variable (dwarf nova / active CV) at ICRS 79.261141, +62.260609 exhibiting 2.877 mag zr and 2.725 mag zg synchronous aperiodic variability across 154 r-band and 110 g-band clean ZTF DR24 nights (r = 0.8024, p = 0.001), independently confirmed on two overlapping ZTF CCDs and in 2010–2014 Pan-STARRS1 DR2."
claim_type: "new discovery"
kind: "cataclysmic-variable-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-cam-j051702-cataclysmic-variable-candidate/ps1_irg.webp"
      label: "Pan-STARRS1 i/r/g color (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-cam-j051702-cataclysmic-variable-candidate/dss2_color.webp"
      label: "DSS2 optical color (90\"×90\", N up, E left)"
    - src: "findings/assets/ztf-cam-j051702-cataclysmic-variable-candidate/unwise_neo7.webp"
      label: "unWISE neo7 W1/W2 (90\"×90\", N up, E left)"
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
    - ps1
    - dss2
    - unwise
  scale_label: '60"×60" PS1 / 90"×90" DSS2 & unWISE (N up, E left)'
coords:
  ra_deg: 79.261141
  dec_deg: 62.260609
  epoch_mjd: 58375.495
identifiers:
  - "ZTF19admgtkl"
  - "ZTF19aakzitx"
  - "Gaia DR4 285684014598276352"
  - "PSO J079.2611+62.2606"
summary_rows:
  - label: "ZTF DR24 range (zr)"
    value: "18.990 – 21.867 mag"
    dim: "Δr = 2.877 mag (154 clean nights, MJD 58210–60952)"
  - label: "ZTF DR24 range (zg)"
    value: "19.095 – 21.820 mag"
    dim: "Δg = 2.725 mag (110 clean nights, r = 0.8024)"
  - label: "Independent PS1 DR2 (2010–2014)"
    value: "Δr = 1.590, Δi = 1.834 mag"
    dim: "38 detections across g/r/i/z/y (MJD 55547–56973)"
  - label: "Cross-CCD & Neighbor Control"
    value: "Fields 812 & 811 | nb <= 0.0247 mag"
    dim: "CCD 12 Q3 (r = 0.7333) & CCD 9 Q3 (r = 0.8747); 8 flat neighbors"
  - label: "Catalog Novelty"
    value: "0 prior reports"
    dim: "Absent from VSX, SIMBAD, TNS, Gaia DR3, Gaia DR4 vari, ASAS-SN, ATLAS, CV & AGN catalogs"
viewer_data:
  export_pill: "ZTF19admgtkl · Uncatalogued 2.88-mag CV candidate · ZTF DR24 + PS1 DR2 (14 yr)"
  plot:
    mode: timeseries
    x_label: "Modified Julian Date (MJD)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF DR24 zr nightly median (N=154)"
        color: "#dc2626"
        style: "points"
        points:
          - [58217.149, 19.478]
          - [58218.205, 19.707]
          - [58338.488, 19.588]
          - [58345.49, 21.609]
          - [58354.431, 19.618]
          - [58354.508, 19.714]
          - [58372.496, 19.8]
          - [58375.495, 19.002]
          - [58378.425, 19.452]
          - [58382.511, 19.87]
          - [58385.508, 20.771]
          - [58441.356, 19.815]
          - [58472.285, 19.65]
          - [58509.26, 19.915]
          - [58522.2, 20.048]
          - [58540.279, 19.126]
          - [58547.166, 19.809]
          - [58722.489, 20.824]
          - [58745.429, 19.691]
          - [58747.467, 20.828]
          - [58748.435, 20.959]
          - [58759.489, 21.564]
          - [58772.496, 20.308]
          - [58773.335, 19.4]
          - [58775.368, 20.416]
          - [58777.457, 21.336]
          - [58812.27, 19.092]
          - [58819.288, 20.197]
          - [58833.238, 20.075]
          - [58851.428, 19.837]
          - [58852.191, 20.275]
          - [58853.165, 20.398]
          - [58871.239, 19.933]
          - [59045.47, 20.547]
          - [59055.484, 19.93]
          - [59057.488, 20.921]
          - [59081.454, 19.603]
          - [59094.457, 20.266]
          - [59095.441, 20.477]
          - [59112.499, 21.77]
          - [59114.494, 20.174]
          - [59115.405, 20.644]
          - [59116.425, 21.281]
          - [59134.452, 20.145]
          - [59135.409, 20.805]
          - [59143.347, 21.353]
          - [59145.387, 21.867]
          - [59157.472, 19.964]
          - [59181.283, 19.612]
          - [59205.182, 21.313]
          - [59215.239, 19.083]
          - [59216.289, 19.176]
          - [59218.293, 19.411]
          - [59219.309, 19.304]
          - [59220.29, 19.468]
          - [59221.239, 19.483]
          - [59222.228, 19.693]
          - [59223.256, 19.684]
          - [59224.228, 19.902]
          - [59225.266, 20.042]
          - [59233.219, 21.299]
          - [59276.294, 19.564]
          - [59280.159, 21.261]
          - [59325.182, 19.827]
          - [59422.478, 21.036]
          - [59426.484, 21.026]
          - [59461.485, 19.64]
          - [59463.411, 20.849]
          - [59464.49, 21.505]
          - [59498.363, 20.363]
          - [59517.433, 21.336]
          - [59521.371, 21.416]
          - [59525.368, 20.158]
          - [59527.35, 20.272]
          - [59600.307, 20.873]
          - [59688.162, 19.369]
          - [59778.469, 20.556]
          - [59779.471, 20.697]
          - [59847.445, 19.837]
          - [59849.49, 19.079]
          - [59851.449, 19.377]
          - [59854.459, 19.952]
          - [59856.473, 19.878]
          - [59858.434, 20.062]
          - [59871.408, 20.172]
          - [59880.452, 21.404]
          - [59906.323, 20.26]
          - [59910.365, 21.307]
          - [59922.374, 20.169]
          - [59935.278, 21.416]
          - [60036.198, 19.165]
          - [60043.175, 19.893]
          - [60045.225, 20.071]
          - [60141.469, 20.313]
          - [60142.472, 21.02]
          - [60144.478, 21.259]
          - [60153.482, 21.425]
          - [60179.403, 20.965]
          - [60194.477, 20.707]
          - [60196.45, 20.514]
          - [60205.426, 20.042]
          - [60206.479, 20.132]
          - [60207.466, 20.939]
          - [60208.501, 21.133]
          - [60217.428, 19.67]
          - [60221.422, 19.282]
          - [60223.462, 19.619]
          - [60225.457, 19.65]
          - [60227.344, 19.974]
          - [60232.367, 21.186]
          - [60233.454, 21.409]
          - [60252.418, 20.584]
          - [60263.439, 20.689]
          - [60388.211, 19.541]
          - [60390.158, 19.472]
          - [60397.247, 20.706]
          - [60510.474, 19.779]
          - [60547.423, 19.046]
          - [60549.406, 19.405]
          - [60554.441, 20.058]
          - [60557.431, 20.896]
          - [60562.427, 21.08]
          - [60568.412, 20.537]
          - [60579.472, 20.158]
          - [60593.43, 20.506]
          - [60594.403, 20.377]
          - [60595.375, 20.635]
          - [60608.406, 21.525]
          - [60609.334, 20.144]
          - [60615.454, 21.384]
          - [60623.424, 20.256]
          - [60636.355, 20.172]
          - [60650.449, 20.666]
          - [60651.187, 19.935]
          - [60652.179, 19.962]
          - [60663.33, 20.154]
          - [60675.2, 20.995]
          - [60693.292, 19.801]
          - [60694.298, 20.718]
          - [60706.27, 21.586]
          - [60727.216, 19.175]
          - [60729.173, 19.454]
          - [60731.201, 19.555]
          - [60733.263, 19.78]
          - [60744.277, 19.859]
          - [60761.197, 21.544]
          - [60870.49, 18.99]
          - [60873.49, 19.156]
          - [60908.428, 20.273]
          - [60919.383, 20.497]
          - [60935.412, 20.87]
          - [60939.393, 21.149]
          - [60950.417, 21.072]
          - [60952.408, 20.015]
      - label: "ZTF DR24 zg nightly median (N=110)"
        color: "#16a34a"
        style: "points"
        points:
          - [58210.227, 19.22]
          - [58227.181, 20.579]
          - [58338.449, 19.635]
          - [58372.452, 20.021]
          - [58375.462, 19.305]
          - [58378.47, 19.875]
          - [58382.454, 20.14]
          - [58384.386, 20.069]
          - [58472.219, 19.68]
          - [58509.223, 20.031]
          - [58522.162, 20.374]
          - [58608.179, 19.915]
          - [58722.443, 20.957]
          - [58746.499, 20.231]
          - [58746.5, 20.023]
          - [58763.447, 21.586]
          - [58811.284, 19.324]
          - [58851.157, 19.917]
          - [58852.471, 20.741]
          - [58871.2, 19.983]
          - [59081.474, 19.678]
          - [59084.435, 20.02]
          - [59087.471, 21.04]
          - [59114.348, 20.643]
          - [59134.386, 20.847]
          - [59135.431, 21.157]
          - [59141.431, 21.807]
          - [59177.408, 21.82]
          - [59181.236, 19.415]
          - [59215.158, 19.327]
          - [59216.178, 19.423]
          - [59217.227, 19.203]
          - [59218.237, 19.342]
          - [59219.438, 19.459]
          - [59220.266, 19.631]
          - [59221.18, 19.738]
          - [59222.288, 20.095]
          - [59224.323, 20.238]
          - [59225.203, 20.496]
          - [59226.308, 20.285]
          - [59227.221, 20.699]
          - [59228.209, 21.423]
          - [59260.202, 20.679]
          - [59276.205, 20.202]
          - [59461.437, 19.824]
          - [59496.371, 19.554]
          - [59517.45, 21.714]
          - [59525.353, 20.509]
          - [59688.181, 19.453]
          - [59823.459, 21.32]
          - [59847.486, 19.939]
          - [59849.466, 19.472]
          - [59851.486, 19.679]
          - [59851.505, 19.557]
          - [59854.432, 19.941]
          - [59856.44, 20.033]
          - [59858.451, 20.475]
          - [59871.431, 20.273]
          - [59872.352, 20.556]
          - [59905.303, 20.479]
          - [59956.286, 20.89]
          - [59985.201, 19.993]
          - [60036.159, 19.322]
          - [60043.164, 19.823]
          - [60185.466, 20.137]
          - [60196.491, 20.475]
          - [60205.453, 20.368]
          - [60206.496, 20.359]
          - [60207.429, 21.337]
          - [60221.436, 19.095]
          - [60223.412, 19.597]
          - [60225.407, 19.898]
          - [60228.403, 20.278]
          - [60230.416, 20.922]
          - [60251.335, 20.502]
          - [60252.336, 20.616]
          - [60295.181, 20.216]
          - [60296.291, 20.62]
          - [60527.49, 19.851]
          - [60547.467, 19.534]
          - [60549.448, 19.598]
          - [60551.488, 19.833]
          - [60554.491, 20.197]
          - [60557.406, 21.269]
          - [60562.468, 21.551]
          - [60568.47, 20.886]
          - [60593.469, 20.426]
          - [60594.451, 20.378]
          - [60609.364, 20.24]
          - [60622.454, 20.428]
          - [60623.285, 20.174]
          - [60636.332, 20.331]
          - [60650.371, 21.28]
          - [60651.24, 20.17]
          - [60663.425, 20.574]
          - [60675.383, 20.764]
          - [60677.329, 20.965]
          - [60693.206, 20.147]
          - [60694.22, 20.976]
          - [60723.161, 19.978]
          - [60725.196, 19.278]
          - [60727.157, 19.389]
          - [60729.237, 19.666]
          - [60731.138, 19.886]
          - [60733.286, 20.129]
          - [60744.208, 20.234]
          - [60754.283, 20.153]
          - [60908.471, 20.467]
          - [60939.374, 21.214]
          - [60952.471, 20.174]
reproduce:
  command: "python3 findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/reproduce.py"
      label: "Deterministic script recomputing every quoted statistic from local CSVs"
    - path: "findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/lightcurve.csv"
      label: "ZTF DR24 multi-field photometry (fields 811, 812, 1815, 1844; 394 rows)"
    - path: "findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/ps1_epochs.csv"
      label: "MAST Pan-STARRS1 DR2 individual detections (objID 182710792611533446; 38 rows)"
    - path: "findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/neighbors.csv"
      label: "Local ZTF field 812 CCD 12 Q3 brightness-matched reference stars (8 stars)"
  repo: null
  data_inputs: "ZTF DR24 light curves (OIDs 812112300006976, 812212300011383, 811109300019419, 811209300014034, 1815114200000024, 1815214200021488, 1844104400006725, 1844204400008937 via NASA/IPAC IRSA nph_light_curves and SNAD DR24); MAST Pan-STARRS1 DR2 mean & detection catalogs (objID 182710792611533446); Gaia DR3 & DR4 TAP; accessed 2026-12-11."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Oschin Schmidt), Pan-STARRS1, ESA Gaia"
  measured_by: "IPAC ZTF Science Data System (DR24), STScI MAST PS1 DR2, ESA DPAC, green-notes analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF DR24, Pan-STARRS1 DR2, Gaia DR4, DSS2, unWISE"
  release: "ZTF DR24, Pan-STARRS1 DR2, Gaia DR4, unWISE neo7"
  usage_rules: "All data retrieved from public open-access archives (NASA/IPAC IRSA, SNAD ZTF DR24, STScI MAST, ESA Gaia Archive, CDS Aladin, Legacy Survey viewer); no proprietary data."
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX (VizieR B/vsx/vsx via vizier.idia.ac.za, 20\" cone; positive control SS Cyg -> 1 hit): 0 matches"
    - "SIMBAD TAP (simbad.cfa.harvard.edu, 30\" cone; positive control SS Cyg -> 1 hit): 0 matches"
    - "NED TAP (NEDTAP.objdir, 15\" cone; positive control NGC 4151 -> 10 hits): 0 matches at source (unrelated WISEA J051701.88+621525.7 at 13.7\" SW)"
    - "Gaia DR3 TAP (15\" cone) & VizieR I/358/varisum (20\" cone; pos ctrl -> 1 hit): source undetected in Gaia DR3 (0 matches)"
    - "Gaia DR4 TAP (gaiadr4.gaia_source & vari_classifier_result, 15\" cone): single isolated detection Gaia DR4 285684014598276352 at 0.018\" (G = 20.282, BP-RP = 0.894) with phot_variable_flag = NOT_AVAILABLE and 0 rows in vari_classifier_result"
    - "Chen+2020 ZTF periodic (J/ApJS/249/18/table2, 20\", pos ctrl -> 1 hit), ASAS-SN Variables (II/366/catv2021, 20\", pos ctrl -> 1 hit), ATLAS Variables (J/AJ/156/241/table4, 20\", pos ctrl -> 1 hit), Ritter-Kolb CV (B/cb/cbdata, 20\", pos ctrl -> 1 hit), Downes CV (V/123A/cv, 20\"), Szkody SDSS CV (J/AJ/142/181/table1, 20\"): 0 matches"
    - "Milliquas v8 (VII/294/catalog, 15\"), Quaia (J/ApJ/964/69/quaia, 15\"), CatWISE2020 (II/365/catwise, 5\"), NVSS (VIII/65/nvss, 20\"), ROSAT 2RXS (J/A+A/588/A103/cat2rxs, 30\"), GALEX AIS (II/312/ais, 10\"): 0 matches"
    - "Lasair ZTF TNS crossmatch (pos ctrl ZTF25abpkzta -> AT 2025xdz) & CBAT TOCP: 0 transient reports"
    - "NASA/IPAC IRSA SPLICES (pos ctrl WISEA J063308.50+043003.3 -> hit): 0 matches"
    - "arXiv API, OpenAlex, web search on ZTF19admgtkl, ZTF19aakzitx, Gaia DR4 285684014598276352, and coordinates: 0 publications"
    - "Skydex repository + live open PRs + 29,128 batch CSV coordinates (github_preflight.py): CLEAR (exit 0)"
  result: "No prior variable-star, cataclysmic-variable, transient, or AGN classification exists in any queried catalog or publication as of 2026-12-11. The automated ZTF alert broker ALeRCE assigns two co-located raw stream identifiers at this position — ZTF19admgtkl (49 positive difference-image detections spanning MJD 60036.159–61022.234) and ZTF19aakzitx (0.09\" offset, 94 detections spanning MJD 58522.162–61020.269) — both with zero TNS/Lasair/OpenAlex/arXiv/web reports, and Gaia DR4 records only an unclassified static photometric entry (phot_variable_flag = NOT_AVAILABLE); the source is absent from Gaia DR3, AAVSO VSX, SIMBAD, TNS, and all surveyed variable/CV catalogs."
reported_to: "not yet"
---

## Evidence

- **Pre-registered selection & benchmark calibration:** Before examining any uncatalogued candidate light curves, the ZTF DR24 dual-band variability pipeline (`catflags == 0`, `0 < magerr < 0.25`, nightly medians, dual-band `zg`+`zr` excursion across multiple nights with cross-band correlation `r >= 0.70` within 3 days) was blindly benchmarked against 14 known ZTF-covered dwarf novae and deep dippers (recovering 13/14: 9/10 dwarf novae and 4/4 dippers) and 10 quiet Gaia DR3 field controls (0/10 false positives). An uncorrelated high-amplitude ZTF artifact control sample (`vonneumannratio > 1.85`, N = 40) also yielded 0/40 detections. Applying this exact pipeline to all-sky post-2021.5 ZTF alert streams (`firstmjd >= 59580`) and filtering out every SIMBAD, VSX, TNS, Gaia DR3/DR4 variable, ASAS-SN, ATLAS, Chen+2020, and CV-catalog match isolated `ZTF19admgtkl` (`Gaia DR4 285684014598276352`).
- **Dual-band synchronous variability & permutation null test:** Across all four overlapping ZTF DR24 fields (`811, 812, 1815, 1844`), `ZTF19admgtkl` spans `2.877` mag in `zr` (`18.990` to `21.867` mag across `154` clean nights) and `2.725` mag in `zg` (`19.095` to `21.820` mag across `110` clean nights) over MJD `58210.227`–`60952.471` (7.51 yr). Across `97` dual-band nightly pairs within 3 days, `zg` and `zr` track each other tightly (`Pearson r = 0.8024`, color slope `dg/dr = 1.016`). In a 1,000-trial time-shuffled permutation null test, `0/1000` shuffled realizations reached the observed correlation (`p = 0.001` combined; `0/1000`, `p = 0.001` on primary field 812 alone).
- **Cross-CCD & cross-field instrumental independence:** `ZTF19admgtkl` falls in the overlap of two completely independent primary ZTF survey fields imaged on different CCDs:
  - **Field 812 (CCD `12`, quadrant `3`, live IRSA DR24):** `91` `zr` and `71` `zg` nights, `Δr = 2.875` mag (`18.993`–`21.867`), `Δg = 2.725` mag (`19.095`–`21.820`), `r = 0.7333` (`61` pairs).
  - **Field 811 (CCD `9`, quadrant `3`):** `93` `zr` and `65` `zg` nights, `Δr = 2.575` mag (`19.011`–`21.586`), `Δg = 2.370` mag (`19.053`–`21.423`), `r = 0.8747` (`50` pairs).
- **Split-half, image-quality, and local neighbor controls:** Splitting the clean `zr` exposures into odd and even chronological halves recovers peak-to-peak ranges of `2.718` mag (odd) and `3.099` mag (even) across all fields (`2.875` and `2.710` mag in field 812). Field 812 PSF quality remains crisp and stellar in both bright (`r < 19.8`) and faint (`r > 20.8`) states: median `chi = 0.7990` vs `0.5865`, `sharp = -0.0230` vs `-0.1195`, `limitmag = 20.85` vs `21.22`, and `airmass = 1.231` vs `1.302`. All `8` brightness-matched local reference stars (`r = 19.494`–`20.989`) on the same field/CCD/quadrant (`812 / 12 / 3`) stayed flat to `max |Δmed| = 0.0247` mag (median `0.0077` mag).
- **14-year independent multi-survey corroboration (Pan-STARRS1 DR2, 2010–2014):** Independent archival detections of `PSO J079.2611+62.2606` (`objID 182710792611533446`, `38` epochs across MJD `55547.43`–`56972.65`) already show large multi-band optical variability a decade prior to ZTF DR24: `Δr = 1.590` mag (`19.710`–`21.300`), `Δi = 1.834` mag (`19.585`–`21.419`), `Δz = 1.382` mag (`19.536`–`20.918`), `Δy = 0.778` mag (`18.980`–`19.758`), and `Δg = 0.580` mag (`20.223`–`20.803`). Additionally, ZTF difference-imaging alerts (`ZTF19admgtkl`) register 49/49 positive difference detections between MJD 60036.159 and 61022.234.
- **Visual cutout & crowding inspection:** The `512×512` Pan-STARRS1 `i/r/g` cutout shows an isolated, compact blue-cyan point source centered on the Gaia DR4 astrometry with no diffraction spikes, bleeding columns, galaxies, or touching blends. Gaia DR4 lists zero other sources within `13.9"` (the nearest neighbor is `Gaia DR4 285683980237878912`, `G = 18.277`, `NON_VARIABLE`, at `13.91"` SW). Both DSS2 and unWISE `neo7` show clean dark sky at the source position, confirming the absence of bright mid-IR dust emission.

## Measured

- **ICRS Position (Gaia DR4 `285684014598276352`):** `RA = 79.261141°`, `Dec = +62.260609°` (`05h 17m 02.67s, +62° 15′ 38.2″`; Galactic `l = 148.6°, b = +13.7°`), separated by `0.018"` from the ZTF alert centroid and `0.03"` from `PSO J079.2611+62.2606`.
- **Gaia DR4 Photometry:** `G = 20.2819 mag`, `BP - RP = 0.8945 mag`, `phot_variable_flag = NOT_AVAILABLE`, `parallax = null`, `pm = null` (faint 2-parameter astrometric solution; absent from Gaia DR3).
- **ZTF DR24 Summary (`catflags == 0`, `0 < magerr < 0.25`; `373` clean of `394` raw rows across fields `811, 812, 1815, 1844`):**

| Subset | `zr` Nights (Exp) | `zg` Nights (Exp) | `zr` Min / Med / Max (mag) | `Δr` (mag) | `zg` Min / Med / Max (mag) | `Δg` (mag) | `r_gr` (<= 3 d) |
|---|---:|---:|---|---:|---|---:|---:|
| Combined 4 fields | `154` (`226`) | `110` (`147`) | `18.990` / `20.163` / `21.867` | `2.877` | `19.095` / `20.174` / `21.820` | `2.725` | `0.8024` (`N=97`) |
| Field 812 (CCD 12 Q3) | `91` (`94`) | `71` (`71`) | `18.993` / `20.070` / `21.867` | `2.875` | `19.095` / `20.162` / `21.820` | `2.725` | `0.7333` (`N=61`) |
| Field 811 (CCD 9 Q3) | `93` (`100`) | `65` (`65`) | `19.011` / `20.158` / `21.586` | `2.575` | `19.053` / `20.095` / `21.423` | `2.370` | `0.8747` (`N=50`) |

- **Color, Scatter & Aperiodicity:** Across `73` same-night (`<= 0.6` d) ZTF pairs, median `g - r = +0.221` mag (`+0.244` mag in the brightest quartile vs `+0.258` mag in the faintest quartile; `dg/dr = 1.016`). Robust scatter is `σ_MAD(zr) = 0.8066` mag and `σ_MAD(zg) = 0.5966` mag. Lomb-Scargle periodograms across `0.5`–`1000` d show no coherent periodic signal (max power `0.2135` at `0.931` d in `zr`; `0.2667` at `31.433` d in `zg`).
- **Pan-STARRS1 DR2 Individual Epoch Ranges (`objID 182710792611533446`, MJD `55547.43`–`56972.65`):**
  - `g` (`N=3`): `20.223`–`20.803` mag (median `20.564`, `Δ = 0.580`)
  - `r` (`N=10`): `19.710`–`21.300` mag (median `20.606`, `Δ = 1.590`)
  - `i` (`N=10`): `19.585`–`21.419` mag (median `20.599`, `Δ = 1.834`)
  - `z` (`N=11`): `19.536`–`20.918` mag (median `20.141`, `Δ = 1.382`)
  - `y` (`N=4`): `18.980`–`19.758` mag (median `19.465`, `Δ = 0.778`)
- **Distinct Bright Peaks (`r < 19.6`, separated by >= 30 d; N = `16`):**

| Peak MJD | Nightly Median `zr` (mag) |
|---:|---:|
| `58217.149` | `19.478` |
| `58338.488` | `19.588` |
| `58375.495` | `19.002` |
| `58540.279` | `19.126` |
| `58773.335` | `19.400` |
| `58812.270` | `19.092` |
| `59215.239` | `19.083` |
| `59276.294` | `19.564` |
| `59688.162` | `19.369` |
| `59849.490` | `19.079` |
| `60036.198` | `19.165` |
| `60221.422` | `19.282` |
| `60390.158` | `19.472` |
| `60547.423` | `19.046` |
| `60727.216` | `19.175` |
| `60870.490` | `18.990` |

## Inferred

- **Primary physical interpretation (Cataclysmic Variable / Dwarf Nova candidate):** The combination of (i) repeated, aperiodic `~2.7`–`2.9` mag dual-band optical excursions between `~21.85` mag and `~19.0` mag across 14 years (Pan-STARRS1 DR2 + ZTF DR24), (ii) compact blue-cyan optical appearance in PS1 (`gMeanPSFMag - rMeanPSFMag = -0.27` mag, median ZTF `g - r = +0.22` mag at moderate Galactic extinction along `l = 148.6°, b = +13.7°`), (iii) brighter near-IR `PS1 z/y` magnitudes (`median z = 20.14, y = 19.46` mag) compatible with a cool M-dwarf donor star alongside an accreting white dwarf/disk, and (iv) total absence of AllWISE/CatWISE2020 mid-IR dust excess (`W1/W2` undetected) and NVSS radio emission strongly favors an uncatalogued Galactic cataclysmic variable — specifically a frequently outbursting dwarf nova (SU UMa / SS Cyg / Z Cam subtype) or active high/low-state accretion-disk CV.
- **Alternative hypotheses considered:**
  - *Dusty YSO / UXor dipper:* Disfavored by the blue optical color (`g - r ~ 0.22`), zero mid-IR detection in AllWISE/CatWISE2020/unWISE, and location at `b = +13.7°` outside dense molecular clouds.
  - *Periodic pulsating variable (Mira / SR / RR Lyrae / Cepheid) or eclipsing binary:* Disfavored by the flat Lomb-Scargle periodogram (`max power = 0.2135` in `zr`) and blue optical SED.
  - *Background radio-quiet AGN / optical-variable quasar:* Cannot be ruled out with 100% certainty without a parallax, proper motion, or optical spectrum, because Gaia DR4 provides only a 2-parameter position solution at `G = 20.28`. However, a `2.88` mag achromatic optical range over weeks to months with zero CatWISE2020 mid-IR detection, zero NVSS radio emission, and zero Milliquas/Quaia match is much more characteristic of a faint Galactic dwarf nova than a typical optically selected QSO.

## Confidence

- **Astrophysical reality of the optical variability — High (computed + multi-instrument):** Supported quantitatively by `0.8024` `zg`–`zr` correlation across `97` pairs (`0/1000` shuffled permutations, `p = 0.001`), independent recovery on two separate ZTF fields/CCDs (`812` CCD 12 and `811` CCD 9), `0.0247` mag local neighbor stability, crisp stellar PSF quality, and independent 2010–2014 Pan-STARRS1 DR2 multi-band excursions (`1.59`–`1.83` mag).
- **Physical classification as a cataclysmic variable — Moderate (judgment call):** Strongly favored by the blue optical SED, repeated `~2.9` mag aperiodic excursions, and lack of mid-IR/radio counterparts, but spectroscopic confirmation (Balmer/He emission lines or zero redshift) or a future parallax/proper-motion measurement is required to rule out a rare radio-quiet, mid-IR-faint extragalactic AGN.
- **Novelty — High (computed catalog verification on 2026-12-11):** Verified `0` matches across AAVSO VSX, SIMBAD, NED (at source), Gaia DR3, Gaia DR4 `vari_classifier_result`, Chen+2020, ASAS-SN, ATLAS, Ritter-Kolb, Downes, Szkody, Milliquas, Quaia, IRSA SPLICES, Lasair TNS, CBAT TOCP, arXiv, and Skydex (with passing positive controls).

## Left out

- `14` ZTF DR24 epochs with `catflags != 0` and `7` additional epochs with `magerr >= 0.25` were excluded from all primary statistics (`lightcurve.csv` retains all `394` raw rows so the cut is fully auditable).
- Legacy Survey DR10 does not cover `Dec = +62.26°`, so Pan-STARRS1 `i/r/g`, DSS2 color, and unWISE `neo7` cutouts are attached instead.
- `gaiadr4.vari_summary` TAP timed out on ESA's server during one auxiliary probe, though `gaiadr4.gaia_source` explicitly reports `phot_variable_flag = NOT_AVAILABLE` and `gaiadr4.vari_classifier_result` returned `0` rows (`status = OK`).
- Five ZTF DR24 OIDs (`811209300014034`, `1815114200000024`, `1815214200021488`, `1844104400006725`, `1844204400008937`) were retrieved via the public SNAD ZTF DR24 mirror during a transient IRSA `nph_light_curves` timeout, while both primary field 812 OIDs (`812112300006976`, `812212300011383`) and field 811 `zg` (`811109300019419`) were fetched directly from NASA/IPAC IRSA. Note that SNAD DR24 reports heliocentric `HMJD` whereas IRSA reports geocentric `MJD` (a `<= 0.0046 d` / `~6.6 min` barycentric offset with zero effect on nightly medians or any quoted variability statistic).

## Open questions

1. **Optical classification spectroscopy:** A low-resolution optical spectrum (`R ~ 1000`, 3800–8500 Å) on a 4 m–class telescope (or 2 m class during a `~19.0` mag outburst peak) will immediately separate a Galactic cataclysmic variable (zero-redshift broad Balmer/He I emission or absorption lines) from an extragalactic AGN.
2. **High-cadence outburst monitoring:** Multi-night `g`/`r` cadence during a bright state (`r ~ 19.0` mag) can measure superhump or orbital modulations (1.3–6 hr) to pin down the exact CV subtype (SU UMa vs SS Cyg / Z Cam).
3. **SPHEREx DR1 spectral follow-up:** Live NASA/IPAC IRSA SPHEREx DR1 covers this position in spectral cube `hips5_cube-hips_20261026/507` (`0.746–5.01 µm`, `226` spectral images), offering a potential near-IR SED check of the donor star (`0.75–2.2 µm`) and post-2025 brightness state.

## Reproduce

Run the standalone deterministic reproduction script from the repository root (requires Python 3.10+, `numpy`, `pandas`, `astropy`; no network calls required):

```bash
python3 findings/code/ztf-cam-j051702-cataclysmic-variable-candidate/reproduce.py
```

The script reads `lightcurve.csv`, `ps1_epochs.csv`, and `neighbors.csv` from its own directory and deterministically prints every quoted statistic (multi-field ZTF DR24 ranges, field 812 vs field 811 cross-CCD check, 1,000-trial permutation test, Lomb-Scargle peak power, split-half consistency, bright-vs-faint image quality, neighbor stability, and 2010–2014 Pan-STARRS1 DR2 band ranges).

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
- 2026-12-11: Added co-located ZTF alert alias `ZTF19aakzitx` (`0.09"`, `ndet = 94`) to `identifiers` and `known_check`, fixed SNAD OID count wording (`Four` -> `Five`), and documented the `<= 0.0046 d` SNAD `HMJD` vs IRSA `MJD` timestamp convention.
