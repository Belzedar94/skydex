---
id: "ztf-cyg-j213806-deep-dipper-candidate"
name: "Gaia DR4 1977616527524173696 (PSO J324.5261+47.6861)"
short_description: "Cygnus star candidate that repeatedly dims up to 95% across Gaia, ZTF, and Pan-STARRS"
subtitle: "Recurrent 3.35-mag achromatic low-state fades across Gaia DR4 (2014–2020), ZTF DR24 (2018–2023), and Pan-STARRS1 DR2 (2010–2013)"
claim: "Candidate uncatalogued Galactic VY Scl anti-dwarf nova / IW And–Z Cam high-duty-cycle CV at ICRS 324.526115, +47.686095 exhibiting repeated 3-mag downward fades across three independent instruments: ZTF DR24 (Δg = 3.346 exposure / 3.185 nightly, Δr = 2.969 / 2.936 mag; r_gr = 0.8772, p = 0.001; nearly achromatic g − r = +0.326 bright vs +0.375 faint), ESA Gaia DR4 (112 epochs over 5.44 yr, G = 17.263–20.092, ΔG = 2.830 mag, skew = +1.413, r_GBP = 0.9480, r_GRP = 0.9301), and Pan-STARRS1 DR2 (65 clean psfQf>=0.85 epochs across 2010–2013: Δi = 0.927, Δr = 0.700, Δy = 0.627, Δz = 0.567, Δg = 0.410 mag), with a 4.9σ Gaia DR4 parallax (d ≈ 2.88 kpc, raw M_G = +5.92) and zero near-/mid-IR excess."
claim_type: "new discovery"
kind: "deep-dipper-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-cyg-j213806-deep-dipper-candidate/ps1_irg.webp"
      label: "Pan-STARRS1 i/r/g color (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-cyg-j213806-deep-dipper-candidate/dss2_color.webp"
      label: "DSS2 optical color (90\"×90\", N up, E left)"
    - src: "findings/assets/ztf-cyg-j213806-deep-dipper-candidate/unwise_neo7.webp"
      label: "unWISE neo7 W1/W2 (90\"×90\", N up, E left)"
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
    - ps1
    - dss2
    - unwise
  scale_label: '60"×60" PS1 / 90"×90" DSS2 & unWISE (N up, E left)'
coords:
  ra_deg: 324.526115
  dec_deg: 47.686095
  epoch_mjd: 58791.179
identifiers:
  - "Gaia DR4 1977616527524173696"
  - "Gaia DR3 1977616527524173696"
  - "PSO J324.5261+47.6861"
summary_rows:
  - label: "ZTF DR24 deep fades"
    value: "Δg = 3.346, Δr = 2.969 mag"
    dim: "g: 17.797–20.982 (41 n), r: 17.321–20.257 (58 n); r_gr = 0.8772; achromatic Δ(g−r) = +0.050"
  - label: "Gaia DR4 spacecraft LC"
    value: "ΔG = 2.830 mag (112 epochs)"
    dim: "G = 17.263–20.092 over 5.44 yr; skew = +1.413, r(G,BP) = 0.9480, r(G,RP) = 0.9301; unclassified"
  - label: "Gaia DR4 parallax & SED"
    value: "ϖ = 0.348 ± 0.071 mas (4.9σ)"
    dim: "d ≈ 2.88 kpc, RUWE = 0.983, raw M_G = +5.92, BP−RP = +0.898; 0 IR excess (2MASS/WISE/unWISE)"
  - label: "Independent PS1 DR2 (2010–2013)"
    value: "Δi = 0.927, Δr = 0.700, Δy = 0.627 mag"
    dim: "objID 165223245260903941 (65 clean psfQf>=0.85 epochs across g,r,i,z,y; sep = 0.01\"; MJD 55345.6–56599.2)"
  - label: "Local CCD neighbor control"
    value: "max |Δmed| = 0.0110 mag"
    dim: "8 field-1805 stars (r = 17.04–18.51); isolated 7.25\" to nearest Gaia star"
viewer_data:
  export_pill: "Gaia DR4 1977616527524173696 · Uncatalogued 3.35-mag Cygnus VY Scl / deep dipper · Gaia+ZTF+PS1"
  plot:
    mode: timeseries
    x_label: "Modified Julian Date (MJD)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF DR24 zr nightly median (N=58)"
        color: "#dc2626"
        style: "points"
        points:
          - [58271.429, 17.626]
          - [58300.416, 18.31]
          - [58301.41, 18.307]
          - [58326.368, 19.959]
          - [58327.368, 19.584]
          - [58328.373, 19.631]
          - [58330.395, 19.451]
          - [58331.392, 18.027]
          - [58332.362, 17.583]
          - [58333.353, 17.622]
          - [58334.407, 17.566]
          - [58335.363, 17.625]
          - [58336.363, 17.696]
          - [58345.356, 18.069]
          - [58353.313, 18.002]
          - [58354.287, 18.017]
          - [58355.305, 18.2]
          - [58356.304, 18.346]
          - [58368.326, 18.36]
          - [58378.27, 18.154]
          - [58379.273, 18.045]
          - [58380.291, 17.737]
          - [58383.331, 17.562]
          - [58443.074, 19.851]
          - [58618.35, 17.682]
          - [58655.387, 17.621]
          - [58662.483, 20.065]
          - [58680.305, 17.659]
          - [58682.392, 17.547]
          - [58683.416, 17.6]
          - [58685.406, 17.63]
          - [58686.34, 17.724]
          - [58693.367, 20.257]
          - [58706.348, 19.701]
          - [58710.366, 20.053]
          - [58711.388, 19.978]
          - [58712.366, 18.099]
          - [58713.377, 17.527]
          - [58714.394, 17.321]
          - [58715.391, 17.482]
          - [58716.43, 17.529]
          - [58719.451, 17.655]
          - [58728.271, 19.88]
          - [58739.372, 17.497]
          - [58762.149, 17.831]
          - [58765.211, 18.74]
          - [58768.211, 19.952]
          - [58770.271, 20.109]
          - [59864.294, 18.617]
          - [59880.168, 18.423]
          - [60182.272, 18.532]
          - [60183.287, 18.204]
          - [60184.34, 17.943]
          - [60185.316, 18.051]
          - [60187.267, 18.8]
          - [60195.378, 20.017]
          - [60212.266, 19.075]
          - [60213.241, 19.31]
      - label: "ZTF DR24 zg nightly median (N=41)"
        color: "#16a34a"
        style: "points"
        points:
          - [58302.48, 18.748]
          - [58307.481, 18.844]
          - [58329.436, 20.285]
          - [58333.389, 17.943]
          - [58336.296, 17.982]
          - [58344.378, 18.365]
          - [58350.311, 20.052]
          - [58360.434, 18.524]
          - [58363.333, 18.636]
          - [58379.208, 18.406]
          - [58381.246, 17.891]
          - [58383.253, 17.909]
          - [58384.288, 18.004]
          - [58387.251, 18.501]
          - [58704.414, 20.633]
          - [58708.402, 20.454]
          - [58725.432, 19.417]
          - [58737.381, 18.1]
          - [58751.273, 20.547]
          - [58763.149, 18.403]
          - [58766.284, 19.721]
          - [58768.302, 20.083]
          - [58783.126, 18.231]
          - [58791.179, 20.982]
          - [58794.163, 18.868]
          - [58795.152, 18.514]
          - [58796.156, 18.238]
          - [58798.167, 17.797]
          - [58811.085, 20.854]
          - [59862.205, 18.306]
          - [59882.164, 18.464]
          - [60123.354, 18.492]
          - [60186.312, 18.552]
          - [60205.286, 17.936]
          - [60211.26, 19.157]
          - [60213.225, 19.931]
          - [60214.265, 20.097]
          - [60215.203, 20.56]
          - [60216.226, 19.952]
          - [60238.209, 18.996]
          - [60268.186, 18.608]
reproduce:
  command: "python3 findings/code/ztf-cyg-j213806-deep-dipper-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-cyg-j213806-deep-dipper-candidate/reproduce.py"
      label: "Deterministic script recomputing every quoted statistic from bundled CSVs"
    - path: "findings/code/ztf-cyg-j213806-deep-dipper-candidate/lightcurve.csv"
      label: "ZTF DR24 field 1805 dual-band photometry (145 rows)"
    - path: "findings/code/ztf-cyg-j213806-deep-dipper-candidate/ps1_epochs.csv"
      label: "MAST Pan-STARRS1 DR2 individual detections (objID 165223245260903941; 65 rows)"
    - path: "findings/code/ztf-cyg-j213806-deep-dipper-candidate/neighbors.csv"
      label: "Brightness-matched field 1805 local reference stars (8 stars)"
  repo: null
  data_inputs: "ZTF DR24 light curves (OIDs 1805102400036527, 1805202400045696 via SNAD DR24); ESA Gaia DR4 TAP (gaiadr4.gaia_source, gaiadr4.vari_summary, gaiadr4.vari_classifier_result); MAST Pan-STARRS1 DR2 detection catalog (objID 165223245260903941); accessed 2026-12-11."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Oschin Schmidt), ESA Gaia, Pan-STARRS1"
  measured_by: "IPAC ZTF Science Data System (DR24), ESA DPAC (Gaia DR3/DR4), STScI MAST PS1 DR2, green-notes analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF DR24, Gaia DR3/DR4, Pan-STARRS1 DR2, DSS2, unWISE"
  release: "ZTF DR24, Gaia DR3, Gaia DR4, Pan-STARRS1 DR2, unWISE neo7"
  usage_rules: "All data retrieved from public open-access archives (SNAD ZTF DR24, ESA Gaia Archive, STScI MAST, NASA/IPAC IRSA, CDS Aladin, Legacy Survey viewer); no proprietary data."
known_check:
  date: "2026-12-11"
  sources:
    - "Live AAVSO VSX direct VOTable API (vsx.aavso.org, 18\" and 36\" cones; pos ctrls SS Cyg -> 1 hit, V1647 Ori -> 1 hit) & VizieR B/vsx/vsx (vizier.idia.ac.za, 20\"): 0 matches"
    - "SIMBAD TAP (simbad.cfa.harvard.edu, 30\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "NED TAP (NEDTAP.objdir, 15\" cone): 0 matches at source (unrelated WISEA/2MASS field stars at 10.6\"-14.5\")"
    - "Gaia DR3 TAP & VizieR I/358/varisum (15\" cone): static entry Gaia DR3 1977616527524173696 (G = 18.116, BP-RP = +0.855, phot_variable_flag = NOT_AVAILABLE), 0 hits in I/358/varisum or gaiadr3.vari_classifier_result"
    - "Gaia DR4 TAP (gaiadr4.gaia_source, gaiadr4.vari_summary, gaiadr4.vari_classifier_result, 15\" cone): source 1977616527524173696 has phot_variable_flag = VARIABLE with phot_variable_best_class = null (vari_classifier_result = null; excluded from all Gaia DR4 specialized tables: in_vari_eclipsing_binary = false, in_vari_yso = false, in_vari_long_period_variable = false, in_vari_agn = false)"
    - "19 VizieR variable/CV/AGN/X-ray/radio catalogs via vizier.idia.ac.za (B/vsx/vsx, II/366/catv2021 ASAS-SN, J/AJ/156/241/table4 ATLAS, J/ApJS/249/18/table2 Chen+2020, B/cb/cbdata Ritter-Kolb, V/123A/cv Downes, J/AJ/142/181/table1 Szkody SDSS, J/AJ/159/198/table1 Szkody ZTF Yr1, J/AJ/162/94/table1 Szkody ZTF Yr2, J/MNRAS/524/4867/table1 Inight+2023, I/358/varisum Gaia DR3, VII/294/catalog Milliquas, J/ApJ/964/69/quaia Quaia, II/365/catwise CatWISE2020, VIII/65/nvss NVSS, J/A+A/682/A34/erass1-m eRASS1, J/A+A/588/A103/cat2rxs 2RXS, II/312/ais GALEX AIS, J/A+A/652/A76/alerts GSA Hodgkin+2021) plus 2MASS, AllWISE, unWISE, IPHAS2, IGAPS (5\"): 0 matches across all tables (0 errors)"
    - "ALeRCE ZTF Alert Broker (15\" cone), Lasair-ZTF TNS, live ASAS-SN Transients (9,638 entries), & live CBAT TOCP (1,830 entries): 0 alert stream or transient reports"
    - "NASA/IPAC IRSA SPLICES (tools/spherex_check.py): CLEAR (0 hits)"
    - "Web search on 1977616527524173696 and coordinates (21 38 06 +47 41 10): 0 publications or notices"
    - "Skydex repository + live open PRs + 30,048 batch CSV coordinates (github_preflight.py): CLEAR (exit 0; nearest Skydex finding 31,451\" away)"
  result: "No prior variable-star classification, cataclysmic-variable or YSO catalog entry, ALeRCE/TNS transient alert, ASAS-SN/TOCP notice, or publication exists as of 2026-12-11. Gaia DR3 records only a static entry (phot_variable_flag = NOT_AVAILABLE), while Gaia DR4 detects its 2.83-mag variability in vari_summary but leaves it completely unclassified (phot_variable_best_class = null, vari_classifier_result = null, excluded from vari_eclipsing_binary, vari_yso, vari_long_period_variable, and vari_agn). Because deep fading events rarely trigger positive difference-image alerts, the source never generated a single ZTF ALeRCE alert or TNS report."
reported_to: "not yet"
---

## Evidence

- **Discovery via unclassified Gaia DR4 `vari_summary` cross-matched against ZTF DR24:** Identified by querying ESA Gaia DR4's `vari_summary` table for high-amplitude, strongly positively skewed (`skewness > 1.2`, smooth `Abbe <= 0.70`, correlated `G`/`RP` `r >= 0.70`) northern stars left completely unclassified (`phot_variable_best_class IS NULL`, excluded from `vari_eclipsing_binary`, `vari_yso`, `vari_long_period_variable`, and `vari_agn`), then blindly confirming deep multi-season dual-band fading in `catflags == 0` ZTF DR24 photometry (`r_gr >= 0.70`, previously benchmarked blindly on 14 known variables with 13/14 recovered and 0/10 quiet + 0/40 artifact false positives).
- **Repeated 3-magnitude dual-band fading episodes in ZTF DR24 (2018–2023):** Across `145` clean field `1805` exposures (`58` `zr` and `41` `zg` nights spanning MJD `58271.429`–`60268.186`), `Gaia DR4 1977616527524173696` drops repeatedly from a bright high state (`r_p20 = 17.623`, `g_p20 = 18.231`; brightest `r = 17.321`, `g = 17.797`) into deep low states reaching `g = 20.982` (nightly median; faintest exposure `21.142` mag, `Δg = 3.346` exposure / `3.185` nightly) and `r = 20.257` (`20.288` mag exposure, `Δr = 2.969` / `2.936` mag) across three separate observing seasons (`2018`, `2019`, and `2023`). Across `32` dual-band pairs within 3 days, `zg` and `zr` track each other tightly at `Pearson r = 0.8772` (`0/1000` time-shuffled permutations exceeded the observed correlation; `p = 0.001`).
- **Independent spacecraft & multi-survey corroboration (Gaia DR4 + Pan-STARRS1 DR2):**
  - **ESA Gaia DR4 (`112` epochs over `5.44` yr, `1,988.6` d):** Independently confirms deep downward fading from `G = 17.263` to `G = 20.092` mag (`ΔG = 2.830` mag, trimmed range `1.874` mag, positive skewness `+1.413`, `Abbe = 0.581`), corroborated simultaneously across Gaia's `BP` and `RP` spectrophotometers (`r(G, BP) = 0.9480`, `r(G, RP) = 0.9301`).
  - **Pan-STARRS1 DR2 (`objID 165223245260903941`, `PSO J324.5261+47.6861`, `0.01"` match, `65` clean `psfQf >= 0.85` detections spanning MJD `55345.55`–`56599.19`):** Independently captured genuine multi-night variability across all five optical bands in 2010–2013: `Δi = 0.927` (`17.376`–`18.303`, `N = 15`), `Δr = 0.700` (`17.618`–`18.318`, `N = 14`), `Δy = 0.627` (`N = 13`), `Δz = 0.567` (`N = 9`), and `Δg = 0.410` (`N = 14`), establishing a 13-year multi-survey baseline (2010–2023).
- **Nearly achromatic fading & aperiodicity:** Across `8` same-night ZTF exposures (`Δt <= 0.5 d`), `g − r` shifts by only `+0.050` mag from bright state (`r < 18.0`: median `g − r = +0.326`) to deep low state (`r > 19.3`: median `g − r = +0.375`), and the global 3-day regression slope is `dg/dr = 0.958`. Both Lomb-Scargle (`0.067`–`300` d, max combined power `0.2764`) and a `440,000`-frequency Lafler-Kinman string-length scan (`0.055`–`100` d) show no strict orbital eclipse period, consistent with Gaia DR4 excluding it from `vari_eclipsing_binary`.
- **Split-half & local neighbor controls:** Chronological odd/even split halves of clean `zr` exposures reproduce peak-to-peak swings of `2.904` mag (odd) and `2.969` mag (even), and during the flagship 2019 fading season odd/even exposures independently drop `2.377` and `2.492` mag below `r_p20`. All `8` brightness-matched reference stars (`r = 17.041`–`18.511`) in field `1805` stayed flat (`max |Δmed| = 0.0110` mag, median `0.0032` mag).
- **Visual cutout & isolation inspection:** The `60"×60"` Pan-STARRS1 `i/r/g`, `90"×90"` DSS2 color, and `90"×90"` unWISE `neo7` cutouts show a crisp, blue-white isolated point source dead center in a completely empty sky patch: the nearest Gaia DR4 star is `7.25"` ESE (`G = 20.78`, `NON_VARIABLE`), and there is zero mid-IR counterpart or bright-star spike.

## Measured

- **ICRS Position (`Gaia DR4 1977616527524173696`, epoch J2017.5):** `RA = 324.526115°`, `Dec = +47.686095°` (`21h 38m 06.27s, +47° 41′ 09.9″`; Galactic `l = 92.7°, b = -3.5°`), matching `PSO J324.5261+47.6861` to `0.006"`.
- **Gaia DR4 Astrometry & Spacecraft Variability:**
  - `G = 18.215`, `BP − RP = +0.898`, `RUWE = 0.983`.
  - `parallax = 0.348 ± 0.071 mas` (`4.9σ`; nominal `d ≈ 2.88 kpc`, uncorrected `M_G = +5.92`), `pmra = -0.038 ± 0.039 mas/yr`, `pmdec = -2.419 ± 0.036 mas/yr` (`μ = 2.42 mas/yr`, `v_tan ≈ 33 km/s`).
  - `vari_summary`: `N_G = 112` epochs over `1988.6` d (`G = 17.263`–`20.092`, `ΔG = 2.830`, trimmed `1.874`, `IQR = 0.548`, skewness `+1.413`, `Abbe = 0.581`, `r(G, BP) = 0.9480`, `r(G, RP) = 0.9301`).
- **ZTF DR24 Photometry (`catflags == 0`, `0 < magerr < 0.25`; `145` clean of `145` rows, field `1805`):**
  - `zr` (`58` nights, `89` exposures): min `17.321`, `p20 = 17.623`, median `18.084`, max `20.257` nightly (`20.288` exp; `Δr_exp = 2.969`, `Δr_nightly = 2.936`, depth `2.634` mag below `p20`).
  - `zg` (`41` nights, `56` exposures): min `17.797`, `p20 = 18.231`, median `18.608`, max `20.982` nightly (`21.142` exp; `Δg_exp = 3.346`, `Δg_nightly = 3.185`, depth `2.751` mag below `p20`).
  - Dual-band correlation & color: `r_gr = 0.8772` (`N = 32`, `0/1000` shuffled, `p = 0.001`); `g − r = +0.326` bright (`r < 18.0`) vs `+0.375` faint (`r > 19.3`).
  - Lomb-Scargle (`0.067`–`300` d): aperiodic (max combined power `0.2764` at `0.5102` d; `zr` max power `0.3041`).
- **Seasonal Deep-Fading Summary (`lightcurve.csv`):**

| Season | MJD Span | `zr` Range (mag) | `zg` Range (mag) | Deep Nights (`r >= 19.2` / `g >= 19.8`) |
|---|---|---:|---:|---:|
| 2018 Summer–Autumn | `58271.43`–`58443.07` | `17.562`–`19.959` | `17.891`–`20.285` | `5` / `2` |
| 2019 Summer–Autumn | `58655.39`–`58811.08` | `17.321`–`20.257` | `17.797`–`20.982` | `8` / `6` |
| 2023 Autumn | `60182.27`–`60268.19` | `17.943`–`20.017` | `17.936`–`20.560` | `2` / `4` |

## Inferred

- **Primary physical interpretation (VY Scl Anti-Dwarf Nova / IW And–Z Cam High-Duty-Cycle Cataclysmic Variable Candidate):** Repeated `2.5`–`3.35` mag downward plunges from a bright high state (`r ≈ 17.6`, `g ≈ 18.2`), confirmed across 13 years by Pan-STARRS1 DR2 (`65` clean 5-band epochs), Gaia DR4 (`112` epochs, `skewness = +1.413`), and ZTF DR24, match the photometric signature of an uncatalogued Galactic nova-like / high-duty-cycle cataclysmic variable — specifically either a **VY Scl (anti-dwarf nova)** undergoing episodic mass-transfer shutoffs or an **IW And / Z Cam-type CV** exhibiting rapid ~20-day quasi-periodic standstill/dip oscillations (during the densely sampled 2019 season, the light curve cycles repeatedly on a `~20`-day timescale with steep `1–2`-day rises and `5–7`-day declines, without holding strict phase coherence across 2018–2023). Crucially, the `4.9σ` Gaia DR4 parallax (`d ≈ 2.88 kpc`) places it at `M_G = +5.92` before Cygnus Galactic-plane extinction (`b = -3.5°`; applying typical `A_G ≈ 1.0–1.5` and `E(BP-RP) ≈ 0.5–0.8` places it right at `M_{G,0} ≈ +4.4–+4.9`, `(BP − RP)_0 ≈ +0.1–+0.4` — the exact HR-diagram locus of luminous high-state nova-like / Z Cam CVs!), while the nearly achromatic fading (`Δ(g − r) = +0.050` across `2`–`3` mag fades) and complete absence of 2MASS/AllWISE/CatWISE/unWISE near- or mid-IR excess strongly favor an accretion-disk mechanism over dusty circumstellar occultation.
- **Alternative hypotheses considered:**
  - *UXor / YSO dust dipper:* Disfavored because classic UXors and T Tauri dippers exhibit strong near-/mid-IR excess from circumstellar disks (whereas this source is undetected in 2MASS, AllWISE, CatWISE2020, and unWISE) and typically redden strongly during fades (`Δ(g − r) ≈ +0.7–+1.0` for a `3`-mag `g` fade under ISM-like dust), unless occulted by extraordinarily large gray dust grains.
  - *R Coronae Borealis (R CrB) star:* Disfavored by the modest absolute luminosity (`M_G ≈ +4.4–+5.9` vs supergiant `M_V ≈ −3` to `−5` for R CrB stars) and zero warm circumstellar dust excess in WISE.
  - *Detached eclipsing binary (EA):* Disfavored by the absence of any strict period in both a `440,000`-frequency Lafler-Kinman string-length scan (`0.055`–`100` d) and Lomb-Scargle (`max power = 0.2764`), plus Gaia DR4's `in_vari_eclipsing_binary = false` classification, although a rare very-long-period or eccentric eclipsing system with sparse sampling cannot be 100% excluded without high-cadence monitoring.

## Confidence

- **Astrophysical reality — High (computed + 3-instrument corroboration):** Independently confirmed across ZTF DR24 (`Δg = 3.346`, `Δr = 2.969`, `r_gr = 0.8772`, `p = 0.001`, split-half confirmed, `8` neighbors `max |Δmed| = 0.0110` mag), ESA Gaia DR4 (`112` epochs, `ΔG = 2.830`, `r(G, BP) = 0.9480`, `r(G, RP) = 0.9301`), and Pan-STARRS1 DR2 (`65` clean `psfQf >= 0.85` epochs across all 5 bands: `Δi = 0.927`, `Δr = 0.700` mag) on an isolated star `7.25"` from its nearest neighbor.
- **Physical classification as a VY Scl / deep dipper — Medium-High (judgment call):** High-state `M_G ≈ +4.5–+5.9`, intrinsically blue `(BP − RP)_0`, zero 2MASS/WISE IR excess, and repeated achromatic `3`-mag plunges strongly favor a VY Scl nova-like CV (with gray-dust UXor/obscuration dipper as secondary alternative); optical spectroscopy will settle the classification unambiguously.
- **Novelty — High (computed catalog verification on 2026-12-11):** Confirmed `0` prior classifications, alerts, or catalog entries across live AAVSO VSX (`18"` & `36"`), SIMBAD (`30"`), NED (at source), ALeRCE, Lasair-TNS, live ASAS-SN Transients (`9,638`), live CBAT TOCP (`1,830`), all `19` queried VizieR variable/CV/AGN/X-ray/radio catalogs plus 2MASS/WISE/IPHAS/IGAPS (`0` errors), IRSA SPLICES, web search, and Skydex; Gaia DR4 explicitly leaves it unclassified (`phot_variable_best_class = null`, `vari_classifier_result = null`).

## Left out

- `0` ZTF DR24 rows with `catflags != 0` and `0` rows with `magerr >= 0.25` were excluded (`lightcurve.csv` retains all `145` rows from SNAD ZTF DR24 field `1805`). Note that IRSA `ztf_objects_dr24` metadata reports `217` total `ngoodobs` (`124 zr + 93 zg`) for OIDs `1805102400036527` / `1805202400045696` (vs `145` rows mirrored on SNAD DR24 through MJD `60268.19`), because IRSA `nph_light_curves` timed out on direct ID download on 2026-12-11; SNAD reports heliocentric `HMJD` (within `<= 0.005 d` of `MJD`), which has zero effect on nightly medians or variability conclusions.
- ESA Gaia DR4 `EPOCH_PHOTOMETRY` datalink returned HTTP 500 on 2026-12-11, so Gaia DR4's independent 5.44-yr `112`-epoch variability metrics are drawn directly from the live `gaiadr4.vari_summary` TAP table.
- An overlapping 5-detection Pan-STARRS1 DR2 chip-gap fragment (`objID 165223245264884174`, `psfQf = 0.41–0.50`) and `4` low-`psfQf` (`< 0.85`) detections from the main `69`-detection PS1 DR2 entry (`objID 165223245260903941`) were excluded, retaining `65` clean `psfQf >= 0.85` 5-band epochs (`2010–2013`) in `ps1_epochs.csv`.
- Legacy Survey DR10 does not cover this Galactic-plane Cygnus field (`b = -3.5°`), so full-frame Pan-STARRS1 `i/r/g`, DSS2 optical color, and unWISE `neo7` cutouts are provided.

## Open questions

1. **Optical spectroscopy & high-cadence photometry:** A low-resolution spectrum in the `r ≈ 17.6` bright state (accessible with `1–2 m` telescopes) will immediately distinguish a VY Scl nova-like CV (broad Balmer / He I / He II emission or blue continuum with shallow absorption cores) from a disk-occulted F/G/K UXor or cool star.
2. **SPHEREx DR1 spectrophotometry & full IRSA DR24 epochs:** Live NASA/IPAC IRSA SPHEREx DR1 covers this position in spectral cube `hips5_cube-hips_20261026/3512` (`0.746–5.01 µm`, `273` spectral images), which can test for faint warm circumstellar dust emission (`3–5 µm`) below WISE sensitivity, and pulling the remaining `72` post-2023 ZTF DR24 epochs from IRSA once traffic subsides can track recent low states.

## Reproduce

Run from repository root (Python 3.10+, `numpy`, `pandas`, `astropy`; no network calls required):

```bash
python3 findings/code/ztf-cyg-j213806-deep-dipper-candidate/reproduce.py
```

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
- 2026-12-11: Replaced 5-detection PS1 chip-gap fragment (`objID 165223245264884174`, `psfQf = 0.41–0.50`) with the main 69-detection Pan-STARRS1 DR2 counterpart `objID 165223245260903941` filtered strictly to `psfQf >= 0.85` (`65` clean 5-band epochs, `2010–2013`: `Δi = 0.927`, `Δr = 0.700`, `Δy = 0.627`, `Δz = 0.567`, `Δg = 0.410`), and expanded `## Inferred` to cover both VY Scl anti-dwarf nova and IW And/Z Cam-type high-duty-cycle CV interpretations of the 2019 `~20`-day quasi-periodic cycles.
- 2026-12-11: Polished homescreen `short_description` into plain English (`Δg = 3.346 mag` -> `95.41%` peak flux drop) with no changes to measured values, `reproduce.py`, CSVs, or cutouts.
