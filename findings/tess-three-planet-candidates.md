---
id: tess-three-planet-candidates
name: TOI-2215 c
batch_count: 3
short_description: "Three small transiting planet candidates in TESS data, one found by hand, two by AI agents"
subtitle: "TOI-2215 c (2.22 d, 1.7 R⊕) · TOI-2289 14.68 d (2.3 R⊕) · TOI-6871 17.47 d (2.1 R⊕)"
claim: "Three new transiting planet candidates in TESS data around stars that already host a TOI: TOI-2215 c (P = 2.216 d, 1.71 R⊕), a 14.68 d signal on TOI-2289 (2.26 R⊕) and a 17.47 d signal on TOI-6871 (2.06 R⊕); none is a TOI, CTOI or published planet as of 2026-11-04."
claim_type: new discovery
status: candidate
kind: exoplanet-candidates
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-04"
viewer: figure
images:
  figure: findings/assets/tess-three-planet-candidates/toi2215c_card.webp
  figure_caption: "TOI-2215 c, found by hand: the star (left) and 37 TESS transits stacked, a 0.047% dip every 2.216 d. Credit: TESS (NASA / MAST), DSS2 (STScI). Composition: H Company."
  survey: auto
coords:
  ra_deg: 286.07312
  dec_deg: -32.35428
  epoch_mjd: null
identifiers:
- TOI-2215
- TIC 425561347
- TOI-2289
- TIC 82452140
- Gaia DR3 1353631412319001600
- TOI-6871
- TIC 426471754
- Gaia DR3 59132048875310080
summary_rows:
- label: TOI-2215 c (by hand)
  value: "P 2.216142 d · 1.71 R⊕ · 467 ± 25 ppm"
  dim: "K dwarf, 71 pc · 37 transits · FPP 0.029–0.040 with SOAR speckle"
- label: TOI-2289, 14.68 d (agents)
  value: "P 14.67822 d · 2.26 ± 0.17 R⊕ · 471 ± 39 ppm"
  dim: "G dwarf, 140 pc · 10 transits · FPP 0.012 with WIYN/NESSI"
- label: TOI-6871, 17.47 d (agents)
  value: "P 17.4730 d · 2.06 ± 0.12 R⊕ · 537 ± 42 ppm"
  dim: "G dwarf, 74 pc · only 3 transits · FPP 0.0083 with WIYN/NESSI"
- label: agent run
  value: "10,409 TESS planetary systems searched in one night"
  dim: "~1,300 known planets and candidates recovered first"
- label: known check
  value: "ExoFOP, NASA Exoplanet Archive, SPOC TCEs, ExoMiner++ 2.0, PHT, arXiv"
  dim: "2026-11-04"
viewer_data: {}
reproduce:
  command: null
  files:
  - path: findings/code/tess-three-planet-candidates/candidates.csv
    label: "Ephemerides, depths, radii, transit counts and TRICERATOPS results for the three candidates"
  - path: findings/code/tess-three-planet-candidates/README.md
    label: "Column notes and where the full fits live"
  repo: null
  data_inputs: "Light curves, fits, posterior summaries, vetting tests, contrast curves and code: Zenodo doi:10.5281/zenodo.24033274. Inputs are public MAST products (SPOC 2-min PDCSAP, TESS-SPOC and QLP FFI light curves)."
credit:
  observed_by: "NASA TESS (SPOC, TESS-SPOC and QLP light curves via MAST); archival speckle imaging by SOAR and WIYN/NESSI teams (ExoFOP)"
  measured_by: "Paul Barbaste (H Company)"
  found_by: "TOI-2215 c: Paul Barbaste (H Company), by hand. TOI-2289 14.68 d and TOI-6871 17.47 d: Holo 4 agents run by Paul Barbaste (H Company), vetted by hand."
data:
  survey: "TESS"
  release: "SPOC 2-min PDCSAP (TOI-2215: S27, 67, 92, 94; TOI-2289: S24, 26, 51, 52, 78, 79; TOI-6871: S70, 71)"
  usage_rules: "Public MAST data. Speckle contrast curves are archival ExoFOP products credited to their observers."
known_check:
  date: "2026-11-04"
  sources:
  - "ExoFOP target pages, TOI and CTOI lists, uploaded SG1 notes and files"
  - "NASA Exoplanet Archive (ps table)"
  - "SPOC multi-sector TCE lists and DV reports (MAST)"
  - "ExoMiner++ 2.0 2-min and FFI catalogues, Valizadegan et al. 2025, T16, RAVEN (Lafarga et al. 2026)"
  - "Planet Hunters TESS Talk, SIMBAD bibliography, VizieR within 10″, arXiv and OpenAlex full-text search"
  result: "None of the three signals is a TOI, CTOI or published planet. TOI-2215 c appears only as a SPOC threshold-crossing event (TCE-2, 2.21614 d, MES 9.41) that was never made a TOI. On TOI-2289, a SPOC TCE at a different period (TCE-2, 37.08 d, MES 7.70) contains three of our ten transits; it is not a TOI and not an alias of 14.68 d. No 17.48 d TCE exists for TOI-6871. Papers on these stars (e.g. Eisner et al. 2021, Planet Hunters TESS II, for TIC 82452140) concern the existing TOI-x.01 signals only."
reported_to: "not yet (ExoFOP requires a published note first; RNAAS research note pending)"
---

## Evidence
These are candidates. None is statistically validated or confirmed by radial velocities.

**TOI-2215 c, found by hand.** A second transit signal in the TOI-2215 system, inside the orbit of TOI-2215.01. Modelled sector by sector with a Gaussian process for the stellar variability plus both transits (TOI-2215.01 ephemeris fixed). The depth does not depend on the kernel (465–472 ppm). Tests on the detrended light curve with TOI-2215.01 masked: no signal at phase 0.5 (4 ± 25 ppm); odd and even depths agree (0.5σ); all 37 individual transits are positive (χ² 31.8 for 36 dof) and the strongest event carries 7% of the total S/N²; per-sector depths agree (χ² 2.7 for 3 dof). Transit fit with a free impact parameter in three independent emcee chains: b = 0.56 (+0.13/−0.16), never grazing in the posterior. TRICERATOPS 1.1.0 with the archival SOAR speckle sensitivity curve, 10 runs: FPP 0.029–0.040, NFPP 0.023–0.030; the remaining false-positive probability comes almost entirely from nearby stars, chiefly a bound companion 62.6″ away.

**TOI-2289 (14.68 d) and TOI-6871 (17.47 d), found by agents.** 1,000 Holo 4 agents searched 10,409 TESS planetary systems (every TOI host and every confirmed-planet host) in one night. They first recovered about 1,300 known planets and candidates, then flagged 334 signals matching nothing on record. Eleven passed every automated test; eight had never been reported; a person checked those eight against the literature and kept these two. Each was then fitted with three independent MCMC chains (5,000 steps, TIC density prior), and the chains agree.
- TOI-2289: odd 474 ± 43 / even 444 ± 54 ppm; fitted stellar density 1.00 vs TIC 0.98. TRICERATOPS with the WIYN/NESSI 832 nm speckle curve: FPP 0.012 (0.0105–0.0158), NFPP 2×10⁻⁶. Gaia DR3: RUWE 1.10, ipd_frac_multi_peak 0.
- TOI-6871: odd 495 ± 43 / even 610 ± 72 ppm (1.4σ); fitted stellar density 1.12 vs TIC 1.46. TRICERATOPS with the WIYN/NESSI 832 nm speckle curve: FPP 0.0083 (0.0057–0.014), NFPP ~10⁻¹⁹. Gaia DR3: RUWE 0.92, ipd_frac_multi_peak 0.

## Measured
| Candidate | P (d) | T0 (BTJD) | Depth (ppm) | T14 (h) | Transits | Sectors |
|---|---|---|---|---|---|---|
| TOI-2215 c | 2.216142 ± 0.000004 | 3803.2097 ± 0.0015 | 467 ± 25 | 1.58 ± 0.07 | 37 | 27, 67, 92, 94 |
| TOI-2289, 14.68 d | 14.67822 ± 0.00018 | 2719.1143 ± 0.0100 | 471 ± 39 | 4.06 | 10 | 24, 26, 51, 52, 78, 79 |
| TOI-6871, 17.47 d | 17.4730 ± 0.0055 | 3227.4043 ± 0.0102 | 537 ± 42 | 4.38 | 3 | 70, 71 |

BTJD = BJD_TDB − 2457000.

## Inferred
- Radii use the TIC 8.2 stellar parameters: TOI-2215 c 1.71 (+0.15/−0.14) R⊕ (K dwarf, R* = 0.730 ± 0.052 R☉, 71 pc); TOI-2289 2.26 ± 0.17 R⊕ (G dwarf, 140 pc); TOI-6871 2.06 ± 0.12 R⊕ (G dwarf, 74 pc).
- TOI-2215 c: equilibrium temperature about 1100 K (zero albedo).
- Host variability: the TOI-2215 host is a catalogued rotational variable (P = 4.6775 d, J/ApJS/276/57), modelled here with a Gaussian process; the TOI-6871 host is NSV 1086, with a listed 8.476 d period (J/ApJS/281/52).

## Confidence
FPP values are computed (TRICERATOPS) and depend on the imaging used; they are not validations. TOI-2215 c is a strong candidate; TOI-6871 rests on only three transits in two consecutive sectors, so its period needs confirming.

## Left out
- From the agent run: the six of eight never-reported signals that did not survive the literature and vetting checks.
- TOI-6871: QLP sector 43 has no usable flux (star at the CCD edge).
- TOI-2215 c: an earlier biweight-detrended fold (577 ppm, FPP 0.05–0.07) is superseded by the Gaussian-process light curve.

## Open questions
- TOI-2215 c: one seeing-limited ground-based transit would test the nearby-star scenarios.
- TOI-6871: a fourth transit to pin the period; the NEID radial-velocity programme on TOI-6871.01 may hold a second periodicity.
- TOI-2289: unpublished radial velocities (CARMENES programme) could hold a 14.7 d signal.

## Reproduce
`findings/code/tess-three-planet-candidates/candidates.csv` summarises the results. Fits, posterior summaries, vetting tests, contrast curves and code are on Zenodo: doi:10.5281/zenodo.24033274. Write-up: https://hcompany.ai/blog/a-thousand-pairs-of-eyes

## Corrections
