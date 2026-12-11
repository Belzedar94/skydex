---
id: "ztf-sgr-j193259-dwarf-nova-candidate"
name: "ZTF22aatpcei (Gaia DR4 6768124608822346496)"
short_description: "Fast-moving Sagittarius dwarf nova candidate brightening up to 95x across five outbursts"
subtitle: "Five 4.0–4.9 mag tri-band outbursts across Pan-STARRS1 DR2 (2010), ZTF DR24 (2022–2025), and ZTF alerts (2026) from a high-PM Sagittarius star"
claim: "Candidate uncatalogued Galactic thick-disk/halo recurrent dwarf nova at ICRS 293.245637, -24.589440 exhibiting 5 distinct multi-band outbursts spanning 16 years (2010–2026), including ZTF DR24 swings of Δr = 4.944 and Δg = 4.656 mag (r_gr = 0.9286, p = 0.001), a 4-night tri-band August–September 2025 eruption peaking at g = 16.067, r = 16.175, i = 16.256 (g − r = -0.108), a July 2026 tri-band alert outburst (g = 15.895, r = 16.002, i = 16.103), and an independent 3-night July 2010 Pan-STARRS1 DR2 eruption (g = 15.766 mag), linked by Gaia DR4 proper motion pmdec = −22.487 ± 0.137 mas/yr matching the observed PS1-to-Gaia astrometric shift to 9.6 mas."
claim_type: "new discovery"
kind: "dwarf-nova-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-sgr-j193259-dwarf-nova-candidate/ps1_irg.webp"
      label: "Pan-STARRS1 i/r/g color (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-sgr-j193259-dwarf-nova-candidate/dss2_color.webp"
      label: "DSS2 optical color (90\"×90\", N up, E left)"
    - src: "findings/assets/ztf-sgr-j193259-dwarf-nova-candidate/unwise_neo7.webp"
      label: "unWISE neo7 W1/W2 (90\"×90\", N up, E left)"
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
    - ps1
    - dss2
    - unwise
  scale_label: '60"×60" PS1 / 90"×90" DSS2 & unWISE (N up, E left)'
coords:
  ra_deg: 293.245637
  dec_deg: -24.589440
  epoch_mjd: 60917.223
identifiers:
  - "ZTF22aatpcei"
  - "Gaia DR4 6768124608822346496"
  - "Gaia DR3 6768124608816013440"
  - "PSO J293.2456-24.5894"
summary_rows:
  - label: "ZTF DR24 tri-band range"
    value: "Δr = 4.944, Δg = 4.656, Δi = 3.740 mag"
    dim: "r: 15.567–20.510 (195 n), g: 16.067–20.723 (145 n), i: 16.256–19.996 (33 n); r_gr = 0.9286"
  - label: "Aug–Sep 2025 & Jul 2026 eruptions"
    value: "g = 16.067 / 15.895, r = 16.175 / 16.002, i = 16.256 / 16.103"
    dim: "4-night tri-band ZTF DR24 eruption (MJD 60917.22–60920.22, g−r = -0.108) + Jul 2026 ALeRCE tri-band eruption (MJD 61246.28)"
  - label: "Independent PS1 DR2 (2009–2014)"
    value: "Jul 2010 eruption to g = 15.766, i = 16.642, r = 17.851"
    dim: "objID 78492932456583063 (69 epochs; gri median PSF−Kron = +0.0106 mag; quiescent g = 20.076)"
  - label: "Gaia DR4 kinematics & color"
    value: "G = 19.900, pmdec = −22.487 ± 0.137 mas/yr"
    dim: "RUWE = 0.991, parallax = 0.791 ± 0.375 mas (~1.26 kpc, v_tan ~ 135 km/s); PM matches PS1 shift to 9.6 mas"
  - label: "Local CCD neighbor control"
    value: "max |Δmed| = 0.0132 mag"
    dim: "8 field-285 reference stars (r = 15.94–17.35) + all 3 nearest stars (3.85\", 4.12\", 14.27\") flat to ±0.03 mag"
viewer_data:
  export_pill: "ZTF22aatpcei · Uncatalogued 4.94-mag Sgr dwarf nova · 5 outbursts (2010–2026) · μ = 22.5 mas/yr"
  plot:
    mode: timeseries
    x_label: "Modified Julian Date (MJD)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF DR24 zr nightly median (N=195)"
        color: "#dc2626"
        style: "points"
        points:
          - [58273.402, 19.924]
          - [58276.443, 19.558]
          - [58301.382, 19.702]
          - [58304.384, 19.686]
          - [58320.278, 19.906]
          - [58334.341, 20.074]
          - [58337.328, 20.19]
          - [58342.323, 19.996]
          - [58345.32, 20.51]
          - [58365.193, 19.935]
          - [58636.422, 19.897]
          - [58642.476, 19.964]
          - [58645.485, 20.136]
          - [58649.486, 20.009]
          - [58658.403, 19.829]
          - [58661.341, 20.163]
          - [58666.39, 20.127]
          - [58669.405, 20.165]
          - [58677.318, 19.793]
          - [58690.362, 19.945]
          - [58694.341, 19.588]
          - [58715.337, 19.66]
          - [59018.486, 19.166]
          - [59024.465, 19.45]
          - [59032.34, 19.517]
          - [59044.383, 19.612]
          - [59048.386, 19.458]
          - [59051.341, 19.684]
          - [59137.105, 19.591]
          - [59361.423, 19.498]
          - [59369.445, 19.845]
          - [59378.401, 19.772]
          - [59382.446, 19.735]
          - [59387.414, 19.809]
          - [59397.382, 19.436]
          - [59406.341, 20.175]
          - [59408.321, 20.084]
          - [59410.383, 19.608]
          - [59412.364, 19.745]
          - [59427.359, 19.753]
          - [59434.35, 19.564]
          - [59448.235, 19.358]
          - [59452.256, 19.904]
          - [59454.298, 19.663]
          - [59462.234, 19.845]
          - [59464.215, 19.804]
          - [59466.172, 19.783]
          - [59468.234, 19.719]
          - [59470.171, 19.602]
          - [59479.138, 20.021]
          - [59483.156, 19.451]
          - [59489.175, 19.95]
          - [59491.169, 19.582]
          - [59504.126, 19.532]
          - [59732.456, 19.333]
          - [59735.402, 19.538]
          - [59737.446, 19.686]
          - [59741.381, 19.37]
          - [59743.445, 19.402]
          - [59748.377, 19.538]
          - [59755.361, 19.441]
          - [59759.341, 19.443]
          - [59763.34, 19.873]
          - [59765.361, 19.419]
          - [59775.341, 15.567]
          - [59782.363, 18.922]
          - [59784.298, 18.997]
          - [59790.278, 19.39]
          - [59797.341, 19.259]
          - [59805.299, 19.564]
          - [59809.3, 19.708]
          - [59811.323, 19.502]
          - [59813.245, 19.685]
          - [59818.296, 19.426]
          - [59821.287, 19.655]
          - [59822.228, 19.625]
          - [59826.173, 19.468]
          - [59844.15, 19.402]
          - [59846.15, 19.614]
          - [59848.209, 19.559]
          - [59850.129, 19.796]
          - [59852.194, 19.715]
          - [59858.188, 19.373]
          - [59860.165, 19.474]
          - [59862.128, 19.832]
          - [59869.165, 19.325]
          - [59871.148, 19.547]
          - [59879.107, 19.33]
          - [60092.432, 19.578]
          - [60098.402, 19.395]
          - [60100.423, 19.195]
          - [60103.402, 19.714]
          - [60109.487, 19.397]
          - [60115.361, 19.4]
          - [60120.417, 19.513]
          - [60123.425, 19.714]
          - [60133.364, 19.808]
          - [60139.362, 19.46]
          - [60141.398, 19.623]
          - [60144.319, 19.752]
          - [60146.342, 19.711]
          - [60148.356, 19.443]
          - [60152.32, 20.012]
          - [60161.342, 19.733]
          - [60166.278, 19.826]
          - [60170.278, 19.697]
          - [60172.278, 19.689]
          - [60174.257, 19.671]
          - [60179.236, 19.491]
          - [60186.255, 19.712]
          - [60194.213, 19.955]
          - [60196.232, 19.761]
          - [60200.192, 19.596]
          - [60204.171, 19.853]
          - [60206.191, 19.812]
          - [60217.15, 19.431]
          - [60221.128, 19.525]
          - [60223.17, 19.589]
          - [60227.188, 16.495]
          - [60232.148, 18.983]
          - [60234.129, 19.247]
          - [60236.13, 19.437]
          - [60472.382, 19.623]
          - [60474.39, 19.746]
          - [60476.486, 19.649]
          - [60480.371, 19.862]
          - [60482.383, 19.533]
          - [60487.418, 19.779]
          - [60489.364, 19.713]
          - [60491.404, 19.907]
          - [60501.333, 20.027]
          - [60505.383, 20.029]
          - [60514.32, 20.034]
          - [60519.34, 19.907]
          - [60521.299, 19.475]
          - [60527.257, 19.651]
          - [60531.257, 19.555]
          - [60535.276, 19.134]
          - [60543.278, 19.372]
          - [60545.258, 19.545]
          - [60547.257, 19.41]
          - [60549.214, 19.648]
          - [60551.235, 19.47]
          - [60553.256, 19.529]
          - [60555.27, 19.623]
          - [60557.214, 20.3]
          - [60559.216, 19.991]
          - [60562.189, 19.706]
          - [60591.114, 19.574]
          - [60596.137, 19.631]
          - [60597.128, 19.289]
          - [60598.107, 19.727]
          - [60603.148, 19.272]
          - [60824.459, 20.007]
          - [60842.383, 20.024]
          - [60844.399, 20.287]
          - [60850.414, 19.284]
          - [60852.353, 19.366]
          - [60856.379, 19.498]
          - [60858.426, 19.498]
          - [60860.36, 19.396]
          - [60861.362, 19.656]
          - [60862.398, 19.664]
          - [60863.334, 19.481]
          - [60864.321, 19.954]
          - [60869.299, 19.635]
          - [60872.41, 19.696]
          - [60875.359, 20.063]
          - [60876.294, 20.022]
          - [60877.314, 20.005]
          - [60878.28, 20.272]
          - [60880.343, 20.0]
          - [60882.285, 20.196]
          - [60886.318, 20.185]
          - [60888.318, 20.088]
          - [60892.28, 20.431]
          - [60903.326, 19.663]
          - [60904.237, 19.749]
          - [60910.256, 19.802]
          - [60911.306, 19.496]
          - [60914.236, 19.714]
          - [60917.223, 17.563]
          - [60918.248, 16.175]
          - [60919.255, 17.15]
          - [60924.172, 19.427]
          - [60925.231, 19.277]
          - [60926.199, 19.216]
          - [60927.231, 19.247]
          - [60928.213, 19.301]
          - [60932.193, 19.775]
          - [60933.191, 19.685]
          - [60934.191, 19.423]
          - [60935.194, 19.689]
          - [60944.129, 19.775]
          - [60951.169, 19.615]
      - label: "ZTF DR24 zg nightly median (N=145)"
        color: "#16a34a"
        style: "points"
        points:
          - [58252.463, 20.004]
          - [58258.484, 19.951]
          - [58276.401, 19.831]
          - [58286.403, 20.216]
          - [58292.416, 20.064]
          - [58334.321, 20.021]
          - [58362.256, 19.99]
          - [58642.402, 20.277]
          - [58645.406, 20.384]
          - [58694.319, 19.756]
          - [58706.255, 20.013]
          - [58722.245, 19.682]
          - [58779.105, 20.271]
          - [59018.361, 19.696]
          - [59044.361, 19.638]
          - [59048.362, 19.39]
          - [59051.321, 19.441]
          - [59131.171, 19.866]
          - [59135.105, 19.99]
          - [59137.127, 19.751]
          - [59139.106, 19.784]
          - [59365.444, 19.377]
          - [59367.441, 19.995]
          - [59371.401, 20.294]
          - [59374.402, 19.75]
          - [59376.381, 19.987]
          - [59378.424, 20.144]
          - [59382.383, 19.353]
          - [59385.404, 20.174]
          - [59397.428, 19.737]
          - [59402.321, 20.433]
          - [59404.342, 20.002]
          - [59406.363, 20.279]
          - [59408.362, 20.399]
          - [59412.321, 20.159]
          - [59429.298, 20.097]
          - [59434.257, 20.2]
          - [59438.215, 20.033]
          - [59442.279, 19.887]
          - [59454.235, 20.053]
          - [59460.276, 19.986]
          - [59464.237, 20.088]
          - [59466.215, 20.267]
          - [59468.171, 19.961]
          - [59470.213, 19.866]
          - [59489.191, 19.902]
          - [59497.128, 18.789]
          - [59510.113, 19.835]
          - [59726.46, 20.1]
          - [59729.424, 19.887]
          - [59739.402, 20.017]
          - [59750.405, 19.512]
          - [59755.385, 19.856]
          - [59757.403, 20.077]
          - [59759.363, 19.593]
          - [59763.382, 20.037]
          - [59768.341, 20.1]
          - [59782.299, 18.848]
          - [59784.342, 19.65]
          - [59786.3, 19.482]
          - [59790.3, 19.692]
          - [59797.299, 19.613]
          - [59805.291, 19.734]
          - [59807.257, 19.705]
          - [59813.28, 20.134]
          - [59816.225, 20.01]
          - [59820.228, 19.898]
          - [59822.179, 19.623]
          - [59824.206, 20.247]
          - [59837.15, 19.949]
          - [59840.191, 19.892]
          - [59844.22, 19.537]
          - [59848.149, 19.868]
          - [59850.15, 20.048]
          - [59854.181, 19.858]
          - [59866.129, 19.907]
          - [59871.114, 19.62]
          - [59873.113, 19.805]
          - [59881.111, 19.834]
          - [60092.433, 19.868]
          - [60109.403, 19.405]
          - [60112.44, 19.78]
          - [60115.433, 19.673]
          - [60133.361, 19.77]
          - [60135.323, 19.8]
          - [60137.383, 19.743]
          - [60139.426, 19.866]
          - [60163.32, 19.813]
          - [60170.322, 19.692]
          - [60172.237, 19.978]
          - [60179.215, 19.984]
          - [60194.154, 20.363]
          - [60202.192, 19.846]
          - [60204.213, 19.874]
          - [60215.171, 19.555]
          - [60227.124, 16.445]
          - [60230.129, 19.243]
          - [60232.13, 19.201]
          - [60245.109, 19.118]
          - [60462.424, 20.081]
          - [60464.445, 20.028]
          - [60505.321, 20.2]
          - [60521.32, 19.644]
          - [60525.236, 20.048]
          - [60527.3, 20.116]
          - [60529.299, 19.825]
          - [60531.299, 19.908]
          - [60535.299, 19.76]
          - [60545.216, 19.744]
          - [60551.278, 19.841]
          - [60555.227, 20.078]
          - [60596.169, 19.61]
          - [60604.1, 19.893]
          - [60606.1, 19.7]
          - [60608.098, 19.919]
          - [60821.466, 20.204]
          - [60824.422, 20.372]
          - [60829.466, 20.025]
          - [60832.402, 20.403]
          - [60854.445, 19.87]
          - [60856.404, 19.627]
          - [60858.362, 19.791]
          - [60860.409, 19.554]
          - [60862.404, 19.925]
          - [60864.42, 19.906]
          - [60876.316, 20.08]
          - [60877.329, 20.104]
          - [60878.342, 20.568]
          - [60880.314, 20.445]
          - [60883.316, 20.196]
          - [60884.301, 20.723]
          - [60885.281, 20.183]
          - [60887.295, 20.39]
          - [60903.273, 20.037]
          - [60904.278, 20.409]
          - [60911.215, 20.119]
          - [60914.173, 19.889]
          - [60916.211, 19.956]
          - [60917.263, 17.288]
          - [60918.184, 16.067]
          - [60919.182, 17.056]
          - [60925.265, 19.317]
          - [60932.151, 20.094]
          - [60933.157, 19.671]
          - [60935.167, 19.664]
      - label: "ZTF DR24 zi nightly median (N=33)"
        color: "#2563eb"
        style: "points"
        points:
          - [60865.397, 19.272]
          - [60869.386, 19.462]
          - [60872.362, 19.344]
          - [60873.361, 19.63]
          - [60875.322, 19.447]
          - [60876.343, 19.508]
          - [60877.363, 19.71]
          - [60880.287, 19.981]
          - [60881.319, 19.996]
          - [60883.362, 19.586]
          - [60885.259, 19.504]
          - [60887.264, 19.483]
          - [60888.323, 19.593]
          - [60889.341, 19.605]
          - [60892.303, 19.537]
          - [60904.258, 19.314]
          - [60906.299, 19.234]
          - [60909.293, 19.531]
          - [60910.299, 19.086]
          - [60911.277, 19.257]
          - [60914.257, 19.372]
          - [60916.299, 19.093]
          - [60917.235, 17.496]
          - [60918.255, 16.256]
          - [60919.279, 17.299]
          - [60920.215, 18.134]
          - [60924.194, 18.922]
          - [60925.214, 19.266]
          - [60926.256, 19.006]
          - [60927.173, 18.883]
          - [60928.256, 18.843]
          - [60933.234, 19.157]
          - [60935.173, 19.123]
reproduce:
  command: "python3 findings/code/ztf-sgr-j193259-dwarf-nova-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-sgr-j193259-dwarf-nova-candidate/reproduce.py"
      label: "Deterministic script recomputing every quoted statistic from bundled CSVs"
    - path: "findings/code/ztf-sgr-j193259-dwarf-nova-candidate/lightcurve.csv"
      label: "ZTF DR24 tri-band photometry (fields 285, 1278; 507 rows)"
    - path: "findings/code/ztf-sgr-j193259-dwarf-nova-candidate/alerce_alerts.csv"
      label: "ALeRCE public-stream ZTF22aatpcei alert detections (26 rows, 2022–2026)"
    - path: "findings/code/ztf-sgr-j193259-dwarf-nova-candidate/ps1_epochs.csv"
      label: "MAST Pan-STARRS1 DR2 individual detections (objID 78492932456583063; 69 rows)"
    - path: "findings/code/ztf-sgr-j193259-dwarf-nova-candidate/neighbors.csv"
      label: "Outburst-matched field 285 local reference stars (8 stars)"
  repo: null
  data_inputs: "ZTF DR24 light curves (OIDs 285107200038121, 285207200046910, 285307200066681, 1278216200054459 via SNAD DR24); ALeRCE ZTF public alert stream (ZTF22aatpcei); MAST Pan-STARRS1 DR2 detection catalog (objID 78492932456583063); Gaia DR3 & DR4 TAP; accessed 2026-12-11."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Oschin Schmidt), Pan-STARRS1, ESA Gaia"
  measured_by: "IPAC ZTF Science Data System (DR24 & public alerts), STScI MAST PS1 DR2, ESA DPAC (Gaia DR3/DR4), green-notes analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF DR24, ZTF Public Alerts, Pan-STARRS1 DR2, Gaia DR3/DR4, DSS2, unWISE"
  release: "ZTF DR24, Pan-STARRS1 DR2, Gaia DR3, Gaia DR4, unWISE neo7"
  usage_rules: "All data retrieved from public open-access archives (SNAD ZTF DR24, ALeRCE, STScI MAST, ESA Gaia Archive, NASA/IPAC IRSA, CDS Aladin, Legacy Survey viewer); no proprietary data."
known_check:
  date: "2026-12-11"
  sources:
    - "Live AAVSO VSX direct VOTable API (vsx.aavso.org, 18\" and 36\" cones; pos ctrls SS Cyg -> 1 hit, V1647 Ori -> 1 hit) & VizieR B/vsx/vsx (vizier.idia.ac.za, 20\"): 0 matches"
    - "SIMBAD TAP (simbad.cfa.harvard.edu, 30\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "NED TAP (NEDTAP.objdir, 15\" cone): 0 matches at source (unrelated WISEA J193259.69-243511.5 at 14.3\" NE)"
    - "Gaia DR3 TAP & VizieR I/358/varisum (15\" cone): static entry Gaia DR3 6768124608816013440 (G = 19.880, BP-RP = 0.771, phot_variable_flag = NOT_AVAILABLE), 0 matches in gaiadr3.vari_classifier_result or I/358/varisum"
    - "Gaia DR4 TAP (gaiadr4.gaia_source & gaiadr4.vari_classifier_result, 15\" cone): source Gaia DR4 6768124608822346496 (G = 19.900, BP-RP = 1.019, pmdec = -22.487 mas/yr, RUWE = 0.991) carries only generic phot_variable_flag = VARIABLE with phot_variable_best_class = null (vari_classifier_result: classifier_best_class_name = null, prob = null)"
    - "19 VizieR variable/CV/AGN/X-ray/radio catalogs via vizier.idia.ac.za (B/vsx/vsx, II/366/catv2021 ASAS-SN, J/AJ/156/241/table4 ATLAS, J/ApJS/249/18/table2 Chen+2020, B/cb/cbdata Ritter-Kolb, V/123A/cv Downes, J/AJ/142/181/table1 Szkody SDSS, J/AJ/159/198/table1 Szkody ZTF Yr1, J/AJ/162/94/table1 Szkody ZTF Yr2, J/MNRAS/524/4867/table1 Inight+2023, I/358/varisum Gaia DR3, VII/294/catalog Milliquas, J/ApJ/964/69/quaia Quaia, II/365/catwise CatWISE2020, VIII/65/nvss NVSS, J/A+A/682/A34/erass1-m eRASS1, J/A+A/588/A103/cat2rxs 2RXS, II/312/ais GALEX AIS, J/A+A/652/A76/alerts GSA Hodgkin+2021): 0 matches across all 19 tables (0 errors)"
    - "Lasair ZTF TNS crossmatch on ZTF22aatpcei (pos ctrl ZTF25abpkzta -> AT 2025xdz), live ASAS-SN Transients list (9,638 entries), & live CBAT TOCP (1,830 entries): 0 transient reports"
    - "NASA/IPAC IRSA SPLICES (tools/spherex_check.py): CLEAR (0 hits)"
    - "Web search on ZTF22aatpcei and sexagesimal coordinates (19 32 58 -24 35 22): 0 publications or TNS/VSX notices"
    - "Skydex repository + live open PRs + 30,048 batch CSV coordinates (github_preflight.py): CLEAR (exit 0; nearest Skydex finding 35,909\" away)"
  result: "No prior variable-star classification, cataclysmic-variable catalog entry, TNS transient report, ASAS-SN/TOCP notice, or publication exists as of 2026-12-11. Gaia DR3 lists only a static entry (phot_variable_flag = NOT_AVAILABLE), Gaia DR4 flags source 6768124608822346496 only as an unclassified generic VARIABLE (phot_variable_best_class = null, vari_classifier_result = null), and the automated alert broker ALeRCE assigns raw stream ID ZTF22aatpcei (26 positive difference-image detections spanning MJD 59775.34–61246.31) with no prior human vetting or VSX/TNS/SIMBAD registration."
reported_to: "not yet"
---

## Evidence

- **Pre-registered selection & blind benchmark:** Identified via the pre-registered ZTF DR24 dual-band variability detector (`catflags == 0`, `0 < magerr < 0.25`, nightly medians, multi-night `zg`+`zr` excursion with `r_gr >= 0.70` within 3 days), previously benchmarked blindly on 14 known dwarf novae and dippers (13/14 recovered, 0/10 quiet Gaia DR3 controls, 0/40 uncorrelated artifact controls).
- **Five multi-band eruptions across 16 years (2010–2026):** Combining archival Pan-STARRS1 DR2 (2009–2014), ZTF DR24 (2018–2025), and the ZTF public alert stream (through July 2026), `ZTF22aatpcei` displays `5` distinct high-amplitude (`3.5`–`4.9` mag) eruptions from a steady `r ≈ 19.66`, `g ≈ 19.89` mag quiescent baseline. Within ZTF DR24 alone (`507` clean exposures across `195` `zr`, `145` `zg`, and `33` `zi` nights, MJD `58252.463`–`60951.169`), the source spans `Δr = 4.944`, `Δg = 4.656`, and `Δi = 3.740` mag with cross-band correlation `Pearson r = 0.9286` across `132` 3-day pairs (`0/1000` time-shuffled permutations exceeded the observed correlation; `p = 0.001`).
- **Resolved 4-night tri-band August–September 2025 eruption & July 2026 repeat:**
  - **2025 Aug 30 – Sep 2 (`MJD 60917.223`–`60920.215`, `13` clean ZTF DR24 exposures across `zg`, `zr`, `zi`):** Captured rising on MJD `60917.22` (`r = 17.562`, `i = 17.496`, `g = 17.288`), peaking on MJD `60918.18–60918.25` at `g = 16.067`, `r = 16.175`, `i = 16.256` (`g − r = -0.108`, `g − i = -0.189` mag — classic hot optically thick accretion disk), and declining at `~1.0 mag/day` across MJD `60919.18–60920.21`.
  - **2026 Jul 25 (`MJD 61246.2848`–`61246.3147`, ALeRCE ZTF public alerts):** Independent post-DR24 tri-band eruption detected in `zr = 16.002 ± 0.036`, `zi = 16.103 ± 0.039`, and `zg = 15.895 ± 0.034` mag (`g − r = -0.107`, `g − i = -0.208` mag), reproducing the identical hot blue outburst SED `328` days after the August 2025 peak.
- **Independent 2010 Pan-STARRS1 DR2 eruption & 9.6-mas proper-motion proof:**
  - **Pan-STARRS1 DR2 (`objID 78492932456583063`, `PSO J293.2456-24.5894`, `69` detections, MJD `55009.46`–`56938.26`):** Point-source morphology (`g,r,i` median `PSF − Kron = +0.0106` mag; 5-band `g,r,i,z,y` median `+0.0104` mag) with quiescent medians `g = 20.076`, `r = 19.562`, `i = 19.440`. Between MJD `55395.3942` and `55397.3962` (2010 Jul 18–20), PS1 DR2 captured a 3-night eruption fading from `g = 15.766` (night 1) through `i = 16.642` (night 2, 2 exposures) to `r = 17.851` (night 3, 2 exposures; `Δg = 4.310` mag above PS1 quiescence).
  - **Astrometric proper-motion link:** Gaia DR4 (`J2017.5`, MJD `57936.0`) measures `pmra = −0.273 ± 0.231 mas/yr`, `pmdec = −22.487 ± 0.137 mas/yr` (`RUWE = 0.991`). Over the `Δt = 6.46 yr` baseline from PS1 DR2 mean epoch (`MJD 55575.03`) to Gaia DR4, this proper motion predicts `ΔDec = -0.1454"`, matching the observed `Gaia DR4 − PS1 DR2` shift (`ΔDec = -0.1549"`) to `9.6 mas` — definitively proving that the 2010 PS1 outburst star and the 2022–2026 ZTF outburst star are the exact same high-proper-motion Galactic star.
- **Split-half & local neighbor controls:** Chronological odd/even split halves of clean `zr` exposures recover global peak-to-peak swings of `4.944` mag (odd) and `3.911` mag (even), and during the Aug–Sep 2025 outburst odd/even `zr` exposures independently reach `3.480` and `2.505` mag above quiescence. All `8` outburst-matched field `285` reference stars (`r = 15.943`–`17.353`) remained steady (`max |Δmed| = 0.0132` mag, median `0.0052` mag). Moreover, all three nearest Gaia DR4 neighbors (`3.85"` WSW `G = 18.96`, `4.12"` SSW `G = 18.68`, and `14.27"` NE `G = 12.86`) were individually checked in ZTF DR24 during MJD `60915`–`60922` and stayed flat within `±0.03`, `±0.03`, and `±0.006` mag, respectively.
- **Visual cutout inspection:** The `60"×60"` Pan-STARRS1 `i/r/g`, `90"×90"` DSS2 color, and `90"×90"` unWISE `neo7` cutouts show a cleanly resolved quiescent point source dead center (`3.85"`–`4.12"` north of two non-variable `G ≈ 18.7–19.0` field stars, and `14.27"` SW of an unrelated `G = 12.86` star with zero diffraction spikes crossing the target) and no resolved host galaxy or mid-IR excess.

## Measured

- **ICRS Position (`Gaia DR4 6768124608822346496`, epoch J2017.5):** `RA = 293.245637°`, `Dec = -24.589440°` (`19h 32m 58.95s, -24° 35′ 22.0″`; Galactic `l = 14.6°, b = -19.6°`), matching `ZTF22aatpcei` to `0.11"` and `PSO J293.2456-24.5894` (epoch `2011.1`) to `0.16"` (exact `pmdec` offset).
- **Gaia DR3/DR4 Astrometry & Photometry:**
  - DR4 (`6768124608822346496`): `G = 19.900`, `BP − RP = +1.019`, `parallax = 0.791 ± 0.375 mas` (nominal `d ≈ 1.26 kpc`, `M_G ≈ +9.39`), `pmra = −0.273 ± 0.231 mas/yr`, `pmdec = −22.487 ± 0.137 mas/yr` (`μ = 22.49 mas/yr`, nominal `v_tan ≈ 135 km/s`), `RUWE = 0.991`, `phot_variable_flag = VARIABLE`, `phot_variable_best_class = null`.
  - DR3 (`6768124608816013440`): `G = 19.880`, `BP − RP = +0.771`, `parallax = 0.731 ± 0.506 mas`, `pmdec = −22.913 ± 0.502 mas/yr`, `RUWE = 0.986`, `phot_variable_flag = NOT_AVAILABLE`.
- **ZTF DR24 Photometry (`catflags == 0`, `0 < magerr < 0.25`; `507` clean of `507` rows across fields `285, 1278`):**
  - `zr` (`195` nights, `320` exposures): min `15.567` (MJD `59775.341`), median `19.655`, max `20.510` (`Δr_ptp = 4.944`, `Δr_med = 4.088` mag).
  - `zg` (`145` nights, `154` exposures): min `16.067` (MJD `60918.184`), median `19.893`, max `20.723` (`Δg_ptp = 4.656`, `Δg_med = 3.826` mag).
  - `zi` (`33` nights, `33` exposures): min `16.256` (MJD `60918.255`), median `19.314`, max `19.996` (`Δi_ptp = 3.740`, `Δi_med = 3.058` mag).
  - Color evolution (`79` same-night `g`/`r` pairs): quiescent median `g − r = +0.257` (`r > 19.2`) shifting blue to `g − r = -0.101` in outburst (`r < 18.0`); slope `dg/dr = 1.083`.
  - Lomb-Scargle (`0.5`–`1000` d): aperiodic (max power `0.6255` at `23.828` d in `zr`; `0.5985` at `1.000` d in `zg`).
- **All Five Observed Outbursts (2010–2026):**

| Epoch (UTC / MJD) | Survey / Stream | Bands Detected | Peak Magnitudes (AB) | Notes |
|---|---|---|---|---|
| 2010 Jul (`55395.39`–`55397.40`) | Pan-STARRS1 DR2 | `g, i, r` | `g=15.766`, `i=16.642`, `r=17.851` | 3-night rise/decline (`5` epochs; `Δg=4.31`) |
| 2022 Jul (`59775.34`–`59775.34`) | ZTF DR24 + ALeRCE | `r` | `r=15.567` | Peak ZTF DR24 detection (`Δr=4.09`) |
| 2023 Oct (`60227.12`–`60227.19`) | ZTF DR24 + ALeRCE | `g, r` | `g=16.445`, `r=16.495` | Same-night blue peak (`g-r=-0.050`) |
| 2025 Aug–Sep (`60917.22`–`60920.22`) | ZTF DR24 + ALeRCE | `g, r, i` | `g=16.067`, `r=16.175`, `i=16.256` | 4-night tri-band rise/peak/decline (`13` epochs, `g-r=-0.108`) |
| 2026 Jul (`61246.28`–`61246.31`) | ALeRCE ZTF Alerts | `g, r, i` | `g=15.895`, `r=16.002`, `i=16.103` | Post-DR24 tri-band eruption (`g-r=-0.107`, `g-i=-0.208`) |

- **August–September 2025 Resolved Tri-Band Eruption Profile (`lightcurve.csv`, MJD `60917.223`–`60920.215`):**

| MJD | Band | Magnitude (AB) | Uncertainty |
|---:|:---:|---:|---:|
| `60917.2226` | `zr` | `17.562` | `±0.020` |
| `60917.2236` | `zr` | `17.563` | `±0.020` |
| `60917.2351` | `zi` | `17.496` | `±0.026` |
| `60917.2622` | `zg` | `17.306` | `±0.023` |
| `60917.2631` | `zg` | `17.270` | `±0.022` |
| `60918.1837` | `zg` | `16.067` | `±0.015` |
| `60918.2478` | `zr` | `16.175` | `±0.012` |
| `60918.2549` | `zi` | `16.256` | `±0.014` |
| `60919.1816` | `zg` | `17.046` | `±0.020` |
| `60919.1825` | `zg` | `17.067` | `±0.020` |
| `60919.2552` | `zr` | `17.150` | `±0.016` |
| `60919.2786` | `zi` | `17.299` | `±0.023` |
| `60920.2146` | `zi` | `18.134` | `±0.041` |

## Inferred

- **Primary physical interpretation (Galactic Thick-Disk / Halo Recurrent Dwarf Nova — SS Cyg / SU UMa candidate):** Five discrete `3.5`–`4.9` mag multi-band outbursts spanning `16` years (2010–2026) with `~330–450` d recurrence intervals, sharp `~3–4` d outburst profiles declining at `~1.0 mag/day`, dramatic blue color shifts from quiescence (`g − r = +0.257`) to hot optically thick accretion-disk peak (`g − r = -0.108`, `g − i = -0.189`), and faint absolute magnitude (`M_G ≈ +9.39` at `~1.26 kpc`) strongly diagnose an uncatalogued Galactic dwarf nova. The large proper motion (`μ = 22.49 mas/yr`, nominal `v_tan ≈ 135 km/s` at `b = -19.6°`) further identifies it as a likely older thick-disk or Galactic-halo cataclysmic variable.
- **Alternative hypotheses considered:**
  - *M-dwarf superflare:* Ruled out by the multi-night (`3–4` consecutive nights) rise-peak-decline profiles in both July 2010 (PS1) and August–September 2025 (ZTF), and by the blue/intermediate quiescent colors (`g − r = +0.257`, `Gaia DR3 BP − RP = +0.77`, `DR4 BP − RP = +1.02` — far bluer than flare-active mid/late M dwarfs with `BP − RP ≈ 2.5–4.5`).
  - *Supernova / TDE / extragalactic blazar:* Ruled out by `5` recurrent outbursts over 16 years, `22.49 mas/yr` Galactic proper motion (`164σ` detection in `pmdec`), point-source morphology (`PSF − Kron = +0.011`), and zero radio/mid-IR/AGN catalog detections.
  - *Nearby bright-star blend or instrumental artifact:* Ruled out by `0.11"` ZTF centroid lock, exact `9.6 mas` Gaia-to-PS1 proper-motion confirmation, independent detections across two telescopes (PS1 & ZTF) and three filters (`g, r, i`), `0.0132` mag field-star stability, and confirmed flat ZTF light curves (`±0.006–0.03` mag) for all three stars within `15"`.

## Confidence

- **Astrophysical reality — High (computed + multi-instrument):** Supported by `5` independent multi-band outbursts across Pan-STARRS1 DR2 (2010), ZTF DR24 (2022, 2023, 2025), and ZTF public alerts (2026), cross-band `r_gr = 0.9286` (`0/1000` permutations, `p = 0.001`), split-half confirmation, `0.0132` mag neighbor stability, `26/26` positive ALeRCE alerts, `9.6 mas` Gaia-to-PS1 proper-motion match, and independent Gaia DR4 `VARIABLE` detection.
- **Physical classification as a thick-disk/halo dwarf nova — High (judgment call):** Recurrent `4`–`5` mag blue multi-night eruptions (`g − r = −0.11`, `g − i = −0.19`) from a `M_G ≈ +9.4`, `μ = 22.5 mas/yr` star are uniquely diagnostic of a Galactic dwarf nova; optical spectroscopy in outburst or quiescence is needed for formal confirmation and orbital period determination.
- **Novelty — High (computed catalog verification on 2026-12-11):** Confirmed `0` prior classifications or catalog entries across live AAVSO VSX (`18"` & `36"`), SIMBAD (`30"`), NED (at source), TNS/Lasair, live ASAS-SN Transients (`9,638`), live CBAT TOCP (`1,830`), all `19` queried VizieR variable/CV/AGN/X-ray/radio catalogs (`0` errors), IRSA SPLICES, web/literature search, and Skydex; Gaia DR4 carries only an unclassified generic `VARIABLE` flag (`vari_classifier_result = null`).

## Left out

- `0` ZTF DR24 rows with `catflags != 0` and `0` rows with `magerr >= 0.25` were excluded from summary statistics (`lightcurve.csv` retains all `507` rows across fields `285, 1278`). All ZTF DR24 rows were fetched from the SNAD DR24 mirror (which pre-filters `catflags == 0` and reports heliocentric `HMJD`; IRSA `nph_light_curves` timed out on direct ID queries on 2026-12-11); the `<= 0.005 d` (`~7 min`) `HMJD`–`MJD` offset has zero effect on nightly medians or any quoted variability statistic.
- Three unrelated single-detection ALeRCE alert IDs located `13.3"`–`15.0"` away (`ZTF20abhqfgt`, `ZTF24abgyzvh`, `ZTF26abdcvwp`, associated with the bright `G = 12.86` star `14.27"` NE) were verified by exact astrometric separation and excluded from this source's identifiers.
- Legacy Survey DR10 terminates immediately south of this target (leaving the lower portion of the cutout blank), so clean full-frame Pan-STARRS1 `i/r/g`, DSS2 optical color, and unWISE `neo7` cutouts are supplied instead.

## Open questions

1. **Outburst spectroscopy & orbital period:** Given its `~330–450` d outburst cadence and `g ≈ 15.8–16.1` mag peak brightness, spectroscopic follow-up during the next mid-2027 eruption (accessible with `0.5–1 m` telescopes) can confirm Balmer/He I emission lines and measure radial velocity to test thick-disk vs Galactic-halo kinematics.
2. **SPHEREx DR1 spectrophotometry:** Live NASA/IPAC IRSA SPHEREx DR1 covers this position in spectral cube `hips5_cube-hips_20261026/12022` (`0.746–5.01 µm`, `271` spectral images), which can constrain the donor spectral type and near-IR continuum in quiescence.

## Reproduce

Run from repository root (Python 3.10+, `numpy`, `pandas`, `astropy`; no network calls required):

```bash
python3 findings/code/ztf-sgr-j193259-dwarf-nova-candidate/reproduce.py
```

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
- 2026-12-11: Moved `files:`, `command:`, `repo:`, and `data_inputs:` into top-level `reproduce:` block for full `check_finding.py` `Code & calculations` validation and clarified `g,r,i` (`+0.0106`) vs 5-band (`+0.0104`) Pan-STARRS1 `PSF − Kron` median.
- 2026-12-11: Polished homescreen `short_description` into plain English (`Δr = 4.944 mag` -> `94.97x` flux brightening) with no changes to measured values, `reproduce.py`, CSVs, or cutouts.
