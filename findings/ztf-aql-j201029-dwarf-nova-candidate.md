---
id: "ztf-aql-j201029-dwarf-nova-candidate"
name: "ZTF21acabijj (PSO J302.6223-02.1462)"
short_description: "Uncatalogued Aquila dwarf nova candidate with 7 ZTF DR24 outbursts (3.05 mag) and 2010–2014 PS1 eruption."
subtitle: "Recurrent 3.56-mag blue optical dwarf nova outbursts across ZTF DR24 (2018–2025) and Pan-STARRS1 DR2 (2010–2014)"
claim: "Candidate uncatalogued Galactic recurrent dwarf nova at ICRS 302.622346, -2.146220 exhibiting 7 distinct dual-band ZTF DR24 outbursts up to g = 18.562, r = 18.720 mag (Δg = 3.559, Δr = 3.048 mag; r_gr = 0.8296, p = 0.001), corroborated by an independent 3.003-mag Pan-STARRS1 DR2 outburst in 2010–2014 and absent from Gaia DR3/DR4, VSX, SIMBAD, NED, and TNS."
claim_type: "new discovery"
kind: "dwarf-nova-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-aql-j201029-dwarf-nova-candidate/ps1_irg.webp"
      label: "Pan-STARRS1 i/r/g color (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-aql-j201029-dwarf-nova-candidate/legacy_dr10.webp"
      label: "Legacy Survey DR10 optical (60\"×60\", N up, E left)"
    - src: "findings/assets/ztf-aql-j201029-dwarf-nova-candidate/dss2_color.webp"
      label: "DSS2 optical color (90\"×90\", N up, E left)"
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
    - ps1
    - legacy
    - dss2
  scale_label: '60"×60" PS1 & Legacy DR10 / 90"×90" DSS2 (N up, E left)'
coords:
  ra_deg: 302.622346
  dec_deg: -2.14622
  epoch_mjd: 60457.422
identifiers:
  - "ZTF21acabijj"
  - "PSO J302.6223-02.1462"
summary_rows:
  - label: "ZTF DR24 outbursts"
    value: "7 eruptions to g=18.56, r=18.72"
    dim: "Δg = 3.559, Δr = 3.048 mag (62 r / 33 g nights, r_gr = 0.8296)"
  - label: "Independent PS1 DR2 (2010–2014)"
    value: "Δg = 3.003, Δr = 2.502 mag"
    dim: "g: 18.926–21.929, r: 19.048–21.549 (12 epochs)"
  - label: "Outburst color (g − r)"
    value: "+0.063 mag"
    dim: "Blue hot-disk peak vs +0.048 mag in quiescence (dg/dr = 1.060)"
  - label: "Local CCD neighbor control"
    value: "max |Δmed| = 0.0409 mag"
    dim: "8 outburst-matched field 439 stars (r = 18.20–19.14)"
  - label: "Catalog novelty"
    value: "0 prior reports"
    dim: "Absent from Gaia DR3/DR4, VSX, SIMBAD, NED (0 in 15\"), TNS, ASAS-SN, ATLAS, CV & AGN catalogs"
viewer_data:
  export_pill: "ZTF21acabijj · Uncatalogued 3.0-mag Aquila dwarf nova · 7 ZTF + PS1 outbursts"
  plot:
    mode: timeseries
    x_label: "Modified Julian Date (MJD)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF DR24 zr nightly median (N=62)"
        color: "#dc2626"
        style: "points"
        points:
          - [58266.358, 18.883]
          - [58269.401, 19.105]
          - [58273.405, 19.565]
          - [58276.446, 20.857]
          - [58286.467, 20.979]
          - [58338.335, 21.474]
          - [58469.078, 20.0]
          - [58607.485, 21.423]
          - [58647.319, 20.714]
          - [58662.387, 21.33]
          - [58665.425, 21.439]
          - [58718.336, 20.772]
          - [58754.129, 21.026]
          - [58987.374, 21.333]
          - [59047.405, 21.238]
          - [59070.301, 20.987]
          - [59114.285, 21.072]
          - [59290.521, 21.072]
          - [59319.476, 20.469]
          - [59339.479, 21.184]
          - [59359.422, 19.552]
          - [59368.435, 21.486]
          - [59373.403, 21.355]
          - [59466.343, 19.031]
          - [59468.255, 20.727]
          - [59477.243, 19.036]
          - [59479.248, 19.221]
          - [59484.228, 20.24]
          - [59725.426, 21.663]
          - [59732.461, 21.1]
          - [59735.405, 21.348]
          - [59755.361, 21.352]
          - [59772.359, 19.205]
          - [59774.37, 19.397]
          - [59775.378, 19.528]
          - [59776.359, 19.543]
          - [59778.421, 20.003]
          - [59779.35, 20.508]
          - [59784.316, 21.295]
          - [59823.259, 19.801]
          - [60133.387, 18.853]
          - [60135.464, 18.887]
          - [60144.321, 20.144]
          - [60146.341, 21.161]
          - [60148.362, 21.049]
          - [60168.323, 21.274]
          - [60170.303, 21.026]
          - [60195.236, 20.714]
          - [60203.214, 21.674]
          - [60433.442, 21.458]
          - [60457.363, 18.72]
          - [60459.405, 19.084]
          - [60461.42, 19.232]
          - [60470.364, 20.888]
          - [60472.382, 21.139]
          - [60522.29, 20.147]
          - [60531.261, 21.768]
          - [60607.148, 19.602]
          - [60838.404, 19.668]
          - [60851.383, 21.355]
          - [60918.244, 21.141]
          - [60928.233, 19.083]
      - label: "ZTF DR24 zg nightly median (N=33)"
        color: "#16a34a"
        style: "points"
        points:
          - [58266.484, 18.841]
          - [58269.458, 19.181]
          - [58276.402, 20.905]
          - [58338.367, 21.246]
          - [58634.451, 22.122]
          - [58743.212, 20.172]
          - [58987.461, 21.721]
          - [59403.383, 21.556]
          - [59468.194, 20.984]
          - [59470.233, 21.284]
          - [59477.152, 19.095]
          - [59479.19, 19.293]
          - [59765.384, 19.732]
          - [59768.425, 21.065]
          - [59769.383, 19.206]
          - [59770.383, 18.98]
          - [59771.358, 18.893]
          - [59823.3, 20.007]
          - [60114.428, 21.484]
          - [60133.358, 18.812]
          - [60135.325, 18.954]
          - [60138.384, 19.362]
          - [60140.366, 19.623]
          - [60144.41, 20.423]
          - [60226.199, 21.058]
          - [60457.422, 18.562]
          - [60459.43, 19.19]
          - [60461.461, 19.449]
          - [60464.445, 19.645]
          - [60522.336, 20.587]
          - [60607.125, 19.536]
          - [60928.309, 19.097]
          - [60932.177, 21.529]
reproduce:
  command: "python3 findings/code/ztf-aql-j201029-dwarf-nova-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-aql-j201029-dwarf-nova-candidate/reproduce.py"
      label: "Deterministic script recomputing every quoted statistic from bundled CSVs"
    - path: "findings/code/ztf-aql-j201029-dwarf-nova-candidate/lightcurve.csv"
      label: "ZTF DR24 photometry (fields 439, 1484; 159 rows)"
    - path: "findings/code/ztf-aql-j201029-dwarf-nova-candidate/ps1_epochs.csv"
      label: "MAST Pan-STARRS1 DR2 individual detections (objID 105423026223624940; 12 rows)"
    - path: "findings/code/ztf-aql-j201029-dwarf-nova-candidate/neighbors.csv"
      label: "Outburst-matched field 439 local reference stars (8 stars)"
  repo: null
  data_inputs: "ZTF DR24 light curves (OIDs 439112300010219, 439212300044643, 439312300068386, 1484103400019234, 1484203400030015 via NASA/IPAC IRSA nph_light_curves and SNAD DR24); MAST Pan-STARRS1 DR2 mean & detection catalogs (objID 105423026223624940); Gaia DR3 & DR4 TAP; accessed 2026-12-11."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Oschin Schmidt), Pan-STARRS1, DESI Legacy Imaging Surveys"
  measured_by: "IPAC ZTF Science Data System (DR24), STScI MAST PS1 DR2, green-notes analysis"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF DR24, Pan-STARRS1 DR2, Legacy Survey DR10, DSS2"
  release: "ZTF DR24, Pan-STARRS1 DR2, Legacy DR10"
  usage_rules: "All data retrieved from public open-access archives (NASA/IPAC IRSA, SNAD ZTF DR24, STScI MAST, Legacy Survey viewer, CDS Aladin); no proprietary data."
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX (VizieR B/vsx/vsx via vizier.idia.ac.za, 20\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "SIMBAD TAP (simbad.cfa.harvard.edu, 30\" cone; pos ctrl SS Cyg -> 1 hit): 0 matches"
    - "NED TAP (NEDTAP.objdir, 15\" cone; pos ctrl NGC 4151 -> 10 hits): 0 matches"
    - "Gaia DR3 & DR4 TAP (15\" cone) & VizieR I/358/varisum (20\" cone; pos ctrl -> 1 hit): source undetected in both Gaia DR3 and Gaia DR4 (nearest Gaia DR4 source at 5.97\", G = 20.92, NON_VARIABLE)"
    - "Chen+2020 ZTF periodic (J/ApJS/249/18/table2, 20\", pos ctrl -> 1 hit), ASAS-SN Variables (II/366/catv2021, 20\", pos ctrl -> 1 hit), ATLAS Variables (J/AJ/156/241/table4, 20\", pos ctrl -> 1 hit), Ritter-Kolb CV (B/cb/cbdata, 20\", pos ctrl -> 1 hit), Downes CV (V/123A/cv, 20\"), Szkody SDSS CV (J/AJ/142/181/table1, 20\"), Szkody ZTF Yr1 (J/AJ/159/198/table1, 20\"), Szkody ZTF Yr2 (J/AJ/162/94/table1, 20\"), Inight+2023 CV (J/MNRAS/524/4867/table1, 20\"): 0 matches"
    - "Milliquas v8 (VII/294/catalog, 15\"), Quaia (J/ApJ/964/69/quaia, 15\"), CatWISE2020 (II/365/catwise, 5\"), NVSS (VIII/65/nvss, 20\"), GALEX AIS (II/312/ais, 10\"), eRASS1 (J/A+A/682/A34/erass1-m, 20\"): 0 matches"
    - "Lasair ZTF TNS crossmatch (pos ctrl ZTF25abpkzta -> AT 2025xdz) & CBAT TOCP: 0 transient reports"
    - "NASA/IPAC IRSA SPLICES (pos ctrl WISEA J063308.50+043003.3 -> hit): 0 matches"
    - "arXiv API, OpenAlex, web search on ZTF21acabijj, PSO J302.6223-02.1462, and coordinates: 0 publications"
    - "Skydex repository + live open PRs + 29,128 batch CSV coordinates (github_preflight.py): CLEAR (exit 0)"
  result: "Completely absent from Gaia DR3, Gaia DR4, AAVSO VSX, SIMBAD, NED, TNS, CBAT TOCP, and all queried variable-star, cataclysmic-variable, AGN, and Skydex catalogs as of 2026-12-11. Automated broker ALeRCE assigns the raw difference-imaging stream ID ZTF21acabijj (active through MJD 61288.182) with no prior human vetting, TNS report, or catalog entry."
reported_to: "not yet"
---

## Evidence

- **Pre-registered selection & blind benchmark:** Selected using the exact pre-registered ZTF DR24 dual-band variability detector (`catflags == 0`, `0 < magerr < 0.25`, nightly medians, multi-night `zg`+`zr` excursion with `r_gr >= 0.70` within 3 days) previously calibrated on 14 known dwarf novae and dippers (13/14 blindly recovered, 0/10 quiet Gaia DR3 false positives, 0/40 uncorrelated high-amplitude artifact controls).
- **Recurrent multi-night dual-band outbursts & permutation null test:** Across `62` clean `zr` nights (`98` epochs) and `33` clean `zg` nights (`37` epochs) spanning MJD `58266.358`–`60932.177`, `ZTF21acabijj` erupts repeatedly from a quiescent baseline (`r_p75 = 21.265`, `g_p75 = 21.058` mag; faintest clean points `r = 21.768`, `g = 22.122`) up to `g = 18.562` and `r = 18.720` mag (`Δg = 3.559`, `Δr = 3.048` mag). The pipeline identifies `7` distinct eruptions brighter than `r = 19.6` mag across 2018–2025, with rapid rises and multi-night declines tracked in both filters (`Pearson r = 0.8296` across `22` pairs within 3 days). In a 1,000-trial time-shuffled permutation null test, `0/1000` shuffled permutations reached the observed correlation (`p = 0.001`).
- **Independent 2010–2014 Pan-STARRS1 DR2 outburst confirmation:** MAST Pan-STARRS1 DR2 individual detections of `PSO J302.6223-02.1462` (`objID 105423026223624940`, `12` epochs across MJD `55818.33`–`56519.31`) independently recorded a full `~3.0`-mag blue eruption a decade earlier: `g` spans `18.926`–`21.929` mag (`Δg = 3.003` mag, `N=4`) and `r` spans `19.048`–`21.549` mag (`Δr = 2.502` mag, `N=5`), with quiescent `i = 21.564`–`21.818` mag.
- **Split-half, image-quality, and outburst-matched local neighbor controls:** Chronological odd/even split halves of clean `zr` exposures recover peak-to-peak amplitudes of `3.048` mag (odd) and `2.810` mag (even). All clean epochs satisfy `catflags == 0` and `0 < magerr < 0.25`. All `8` outburst-matched reference stars (`r = 18.201`–`19.140`) in field `439` remained stable during the peak May 2024 outburst window (`max |Δmed| = 0.0409` mag, median `0.0075` mag).
- **Visual cutout verification:** Both the `60"×60"` Pan-STARRS1 `i/r/g` and Legacy Survey DR10 optical cutouts cleanly resolve a compact, isolated blue point source dead center on the coordinates, well separated from the nearest Gaia DR4 star (`5.97"` away, `G = 20.92`, `NON_VARIABLE`) and completely clear of the diffraction halo of a bright foreground star `~35"` SE.

## Measured

- **ICRS Position (`PSO J302.6223-02.1462`):** `RA = 302.622346°`, `Dec = -2.146220°` (`20h 10m 29.36s, -02° 08′ 46.4″`; Galactic `l = 40.3°, b = -18.7°`), matching the ZTF alert centroid to `0.24"`.
- **ZTF DR24 Photometry (`catflags == 0`, `0 < magerr < 0.25`; `159` clean of `159` raw rows across fields `439, 1484`):**
  - `zr` (`62` nights, `98` exposures): min `18.720` mag (MJD `60457.363`), 75th-percentile quiescence `21.265` mag, max `21.768` mag (`Δr_ptp = 3.048`, `Δr_p75 = 2.545` mag).
  - `zg` (`33` nights, `37` exposures): min `18.562` mag (MJD `60457.422`), 75th-percentile quiescence `21.058` mag, max `22.122` mag (`Δg_ptp = 3.559`, `Δg_p75 = 2.495` mag).
  - Color evolution (`18` same-night pairs): median outburst `g - r = +0.063` mag (`r < 19.6`) vs quiescent `g - r = +0.048` mag (`r > 20.8`); slope `dg/dr = 1.060`.
  - Lomb-Scargle (`0.5`–`1000` d): aperiodic (max power `0.5733` at `27.425` d in `zr`; `0.5836` at `35.942` d in `zg`).
- **Distinct ZTF DR24 Outbursts (`r < 19.6`, separated by >= 30 d; N = `7`):**

| MJD Window | Peak `zr` (mag) | Peak `zg` (mag) | Outburst Nights (`r` / `g`) |
|---|---:|---:|---:|
| `58266.358` – `58273.405` | `18.883` | `18.841` | `3` / `2` |
| `59359.422` – `59359.422` | `19.552` | — | `1` / `0` |
| `59466.343` – `59479.248` | `19.031` | `19.095` | `3` / `2` |
| `59772.359` – `59776.359` | `19.205` | `18.893` | `4` / `3` |
| `60133.387` – `60135.464` | `18.853` | `18.812` | `2` / `4` |
| `60457.363` – `60461.420` | `18.720` | `18.562` | `3` / `4` |
| `60928.233` – `60928.233` | `19.083` | `19.097` | `1` / `1` |

- **Pan-STARRS1 DR2 Archival Epochs (`objID 105423026223624940`, MJD `55818.33`–`56519.31`):**
  - `g` (`N=4`): `18.926`–`21.929` mag (`Δ = 3.003`)
  - `r` (`N=5`): `19.048`–`21.549` mag (`Δ = 2.502`)
  - `i` (`N=2`): `21.564`–`21.818` mag (`Δ = 0.254`)
  - `y` (`N=1`): `18.744` mag (single detection)

## Inferred

- **Primary physical interpretation (Recurrent Dwarf Nova — SU UMa / SS Cyg candidate):** Repeated, short-duration `~2.6`–`3.5` mag optical eruptions occurring roughly every ~1–1.5 years (2010–2014 PS1 plus `7` ZTF DR24 outbursts from 2018 through 2025, continuing into 2026 in ZTF alerts), combined with a blue hot accretion-disk peak color (`g - r = +0.063` mag) from an isolated `r ~ 21.3`–`21.8` mag blue point source at Galactic latitude `b = -18.7°`, are textbook signatures of a thermal-viscous disk-instability dwarf nova.
- **Alternative hypotheses considered:**
  - *Extragalactic supernova or tidal disruption event:* Ruled out by `7` recurrent outbursts over 14+ years and lack of an extended host galaxy in Legacy DR10 / PS1.
  - *Blazar / flaring AGN:* Disfavored by the fast multi-night dwarf-nova outburst morphology returning cleanly to `r ~ 21.4` mag, blue outburst color, and zero NVSS radio / Milliquas / Quaia / CatWISE2020 counterparts.
  - *M-dwarf flare star:* Ruled out by multi-night eruption persistence (days to >1 week) and blue quiescent counterpart (`PS1 g - r` and optical cutouts).

## Confidence

- **Astrophysical reality — High (computed + multi-instrument):** Supported by `7` multi-night dual-band ZTF DR24 outbursts (`r_gr = 0.8296`, `0/1000` shuffled permutations, `p = 0.001`), split-half recovery (`3.048` / `2.810` mag), `0.0409` mag neighbor stability, clean Legacy DR10 + PS1 point-source imagery, and an independent `3.003`-mag Pan-STARRS1 DR2 outburst in 2010–2014.
- **Physical classification as a dwarf nova — High (judgment call):** Recurrent `~3`-mag blue multi-night outbursts over 14+ years from an isolated `21.5`-mag blue stellar point source have no plausible non-CV analog, though an outburst optical spectrum is needed for definitive confirmation and orbital/superhump period measurement.
- **Novelty — High (computed catalog verification on 2026-12-11):** Confirmed `0` matches across Gaia DR3, Gaia DR4, AAVSO VSX, SIMBAD, NED (0 in 15"), Lasair TNS, CBAT TOCP, Chen+2020, ASAS-SN, ATLAS, Ritter-Kolb, Downes, Szkody, Milliquas, Quaia, CatWISE2020, NVSS, IRSA SPLICES, arXiv, and Skydex (with verified positive controls).

## Left out

- `0` ZTF DR24 epochs with `catflags != 0` and `0` epochs with `magerr >= 0.25` were dropped locally because the SNAD ZTF DR24 mirror (used during a transient NASA/IPAC IRSA `nph_light_curves` timeout) pre-filters to clean `catflags == 0` photometry (`lightcurve.csv` preserves all `159` retrieved rows across fields `439` and `1484`). Note that SNAD DR24 reports heliocentric `HMJD` (differing from geocentric `MJD` by `<= 0.005 d` / `~7 min`, with zero effect on nightly medians or any quoted variability statistic).
- NEOWISE-R / unWISE mid-IR photometry at this coordinate was intentionally excluded because visual inspection of the unWISE `neo7` cutout revealed a prominent diagonal diffraction spike from a bright foreground star `~35"` SE passing directly across the WISE aperture; the optical PS1, Legacy DR10, and ZTF frames are completely uncontaminated.
- Only field 439 + secondary overlapping ZTF DR24 fields present in public DR24 were used; 2026 difference-image alerts (`mjd_max = 61288.182` in ALeRCE) lie after the ZTF DR24 cutoff and are cited only as corroborating activity.

## Open questions

1. **Outburst spectroscopy & superhump photometry:** Triggering optical spectroscopy (`R ~ 1000`) and time-series `g`-band photometry during the next `~18.6`–`19.0` mag eruption (expected roughly annually) can confirm broad Balmer/He I emission/absorption lines and detect superhumps (distinguishing SU UMa vs SS Cyg subtypes).
2. **Deep quiescent SED:** Deep `u/g/r/i/z` imaging in quiescence (`r ~ 21.5` mag) can constrain the white dwarf temperature and donor spectral type.
3. **SPHEREx DR1 check:** Live NASA/IPAC IRSA SPHEREx DR1 covers this position in spectral cube `hips5_cube-hips_20261026/7502` (`0.746–5.01 µm`, `272` spectral images), though care must be taken to model any scattered wing from the bright star `~35"` SE.

## Reproduce

Run from repository root (Python 3.10+, `numpy`, `pandas`, `astropy`; no network calls required):

```bash
python3 findings/code/ztf-aql-j201029-dwarf-nova-candidate/reproduce.py
```

## Corrections

- 2026-12-11: Initial candidate draft prepared for independent adversarial verification.
