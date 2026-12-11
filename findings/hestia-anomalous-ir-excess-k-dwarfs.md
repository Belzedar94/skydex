---
id: hestia-anomalous-ir-excess-k-dwarfs
name: "Project Hestia: 2 anomalous infrared-excess K dwarfs"
batch_count: 2
short_description: "Two K dwarfs with warm infrared excess from a Dyson-sphere search — most likely natural dust"
subtitle: "Hestia-1 (new, K7 dipper with IR excess) · Hestia-2 (previously reported extreme-dust K5; new SPHEREx spectrum)"
claim: "A three-way technosignature screen of Gaia stars (mid-IR excess, grey dimming + excess, SPHEREx featureless excess) leaves two K dwarfs whose warm infrared excess survives deblending, radio and neighbour vetoes; natural dust is the favoured explanation for both, and Hestia-2 was already reported as an extreme-dust star (Bulutoglulari 2026)."
claim_type: candidate anomaly from technosignature screening
status: candidate
kind: infrared-excess-anomaly
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-12-10"
viewer: figure
images:
  cutouts:
  - src: findings/assets/hestia-anomalous-ir-excess-k-dwarfs/hestia1_legacy.webp
    label: "Hestia-1 · Legacy Surveys DR10 grz · 67″ (co-moving companion 5.5″ to the east)"
  - src: findings/assets/hestia-anomalous-ir-excess-k-dwarfs/hestia1_unwise.webp
    label: "Hestia-1 · unWISE W1/W2 (neo7) · 132″"
  - src: findings/assets/hestia-anomalous-ir-excess-k-dwarfs/hestia2_legacy.webp
    label: "Hestia-2 · Legacy Surveys DR10 grz · 67″"
  - src: findings/assets/hestia-anomalous-ir-excess-k-dwarfs/hestia2_unwise.webp
    label: "Hestia-2 · unWISE W1/W2 (neo7) · 132″"
  cutout_label: "Legacy Surveys DR10 (67″) and unWISE neo7 (132″) cutouts, north up, east left"
  fov_arcsec: 67
  scale_label: "Legacy 67″ (≈10,000 au at 151 pc); unWISE 132″"
  figure: findings/assets/hestia-anomalous-ir-excess-k-dwarfs/figure.webp
  figure_caption: "Left: ZTF g/r light curve of Hestia-1 (catflags = 0), irregular dips up to ~1 mag. Right: SPHEREx DR1+QR3 spectrum of Hestia-2 divided by a colour-matched photospheric template, a smooth excess rising from ~2 µm (shaded: 4.65 µm Pfβ/CO window). Both panels are measured data."
coords:
  ra_deg: 68.153667
  dec_deg: -9.568772
  epoch_mjd: null
identifiers:
- "Gaia DR3 3185534744745265536"
- "2MASS J04323691-0934070"
- "WISEA J043236.88-093407.5"
- "Gaia DR3 5628404318169472"
- "2MASS J02541155+0552593"
- "WISEA J025411.56+055258.2"
summary_rows:
- label: Hestia-1
  value: "K7 dwarf, 151 pc, W3 excess on the star (Tractor S/N 82), ZTF dips to ~1 mag"
  dim: "new; L_IR/L★ ≈ 0.05; co-moving G = 11.4 companion at 5.5″"
- label: Hestia-2
  value: "K5 dwarf, 232 pc, smooth ~940 K excess rising from 2 µm (SPHEREx, ΔBIC 886)"
  dim: "previously reported extreme-dust star (Bulutoglulari 2026); SPHEREx spectrum new"
- label: screen
  value: "D1 SED excess · D2 grey dimming + excess · D3 SPHEREx featureless excess"
  dim: "Gaia DR3/DR4 + 2MASS + AllWISE + Legacy DR10 + SPHEREx DR1/QR3 + ZTF"
- label: technosignature?
  value: "no — natural dust favoured for both"
  dim: "940 K is far hotter than the ~300 K waste heat usually searched for"
viewer_data: {}
reproduce:
  command: python3 findings/code/hestia-anomalous-ir-excess-k-dwarfs/reproduce.py
  files:
  - path: findings/code/hestia-anomalous-ir-excess-k-dwarfs/reproduce.py
    label: "Recomputes the quoted dip depths and SPHEREx excess levels from the attached tables (offline)"
  - path: findings/code/hestia-anomalous-ir-excess-k-dwarfs/hestia1_ztf_clean.csv
    label: "Hestia-1 ZTF light curve (catflags = 0)"
  - path: findings/code/hestia-anomalous-ir-excess-k-dwarfs/hestia2_spherex_ratio.csv
    label: "Hestia-2 SPHEREx flux ratio to a colour-matched photosphere"
  repo: null
  data_inputs: "Gaia DR3/DR4 (ESA TAP), 2MASS and AllWISE (IRSA), Legacy Surveys DR10 Tractor catalogues and cutouts (NOIRLab), SPHEREx DR1+QR3 level-2 images (IRSA bucket nasa-irsa-spherex, forced photometry), ZTF DR light curves (IRSA), NVSS/FIRST (HEASARC), RACS."
credit:
  observed_by: "Gaia, 2MASS, WISE/NEOWISE, Legacy Surveys, SPHEREx, ZTF"
  measured_by: "Paul Barbaste (H Company), with automated agents"
  found_by: "Hestia-1: Paul Barbaste (H Company). Hestia-2: first reported as an extreme-dust K5 dwarf by M. Bulutoglulari (ULKER22 Technical Note #1, Zenodo 10.5281/zenodo.24761297, 2026-12-02); SPHEREx spectrum here."
data:
  survey: "Gaia DR3/DR4; 2MASS; AllWISE; Legacy Surveys DR10; SPHEREx DR1+QR3; ZTF"
  release: "Gaia DR3 & DR4; AllWISE; LS DR10; SPHEREx DR1/QR3; ZTF public DR"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-10"
  sources:
  - "SIMBAD (CfA mirror; CDS unreachable) within 30″: Hestia-1 only its companion TYC 5314-1934-1 at 6″; Hestia-2 nothing"
  - "OpenAlex and Zenodo full-text search on the Gaia IDs, 2MASS, AllWISE and Tycho names"
  - "Skydex findings and follow-ups (IDs, names, positions), incl. the 212-host table of hz-hosts-300k-hephaistos-f"
  - "AAVSO VSX via the Skydex checker; Gaia DR3 variability classification (SOLAR_LIKE for Hestia-2)"
  - "Not done: VizieR all-catalogue cone and NED (CDS/NED services unavailable on 2026-12-10)"
  result: "Hestia-1: no prior report found. Hestia-2: already reported as a variable extreme-dust K5 dwarf (ULKER22 Technical Note #1, 2026-12-02, NEOWISE dust T = 857 K, Gaia DR4 dips, thick-disk kinematics); our SPHEREx spectrum is an independent addition."
reported_to: "not yet"
---

## Evidence
These are anomalies from a technosignature screen, not technosignature candidates in any strong sense. Natural dust is the favoured explanation for both stars.

**The screen.** Three independent searches looked for Dyson-sphere-like signatures among nearby Gaia stars:
- **D1 (SED excess, Project Hephaistos style):** Gaia + 2MASS + AllWISE main-sequence stars within 300 pc, a W3/W4 excess consistent with 100–700 K, then vetoes. Still running at the time of writing (see Left out).
- **D2 (grey dimming + excess):** 54,421 stars within 500 pc with dips in Gaia DR4 epoch photometry → 16,451 grey dips → 7,321 with clean AllWISE W3 → 62 with a Ks−W3 excess (z > 5) → 3 after vetoes (hot dust, Gaia blends, over-luminous young stars) → **1 survivor: Hestia-1**.
- **D3 (SPHEREx featureless excess):** 471 main-sequence stars within 250 pc with a WISE excess (≈ 66 % of the sky selected), each with a SPHEREx 0.75–5 µm spectrum from forced photometry on ~300 level-2 images, divided by a colour-matched photospheric template from 112 control stars run through the same chain; nested-model selection (ΔBIC) for a smooth blackbody excess and for natural features (3.05 µm ice, 3.29 µm PAH, 2.3 µm CO, 4.05 µm Brα, 4.65 µm Pfβ/CO), with thresholds set empirically on the controls → 17 excesses: 9 known or probable young stars and disks, 7 rejected blends/inconsistencies, 1 probable T Tauri star → **Hestia-2** is the only smooth excess without a catalogue explanation.

**Vetoes applied to both.** Legacy Surveys DR10 Tractor deblending of W1–W4 (mandatory since it refuted Hephaistos F, see hz-hosts-300k-hephaistos-f), Gaia neighbours within 15–20″, galaxies in Legacy DR10 within 12″, NVSS/FIRST radio (and RACS for the Hephaistos controls), image inspection.

**Controls.**
- D1's veto chain rejects all 7 Project Hephaistos candidates (Suazo et al. 2024; Ren et al. 2024; Hyatt et al. 2024 showed background radio-loud hot dust-obscured galaxies behind some of them).
- D3 recovers the 3–5 µm excess of TW Hya, V4046 Sgr, BD+20 307 and HD 23514 (≈ 770 K), finds no 3–5 µm excess on Hephaistos A, C, D, E, F, G, and explains Hephaistos B by a RACS radio source at 0.4″ and a Tractor W3 share of 46 % on the star.
- D2 flags the dipper YSOs AA Tau, RY Lup and RW Aur, which the YSO veto then removes.
- **Limitation:** Boyajian's star is not detected by D2 (Gaia DR4 saw only ~2 % dips), so rare shallow dips are missed.

**Hestia-1 (Gaia DR3 3185534744745265536).** The W3 excess is on the star in Tractor (S/N 82, about 4× the photospheric W3/W1), W4 detected at S/N 4.9. ZTF shows irregular, aperiodic dips of ~1 mag in g and r between 2018 and 2025 (largest in 2021). During dips Δg/Δr ≈ 1.17, between grey (1.0) and interstellar-like reddening (~1.4). Gaia GSP-Phot gives A_G ≈ 0.72 for the K7 star but 0.08 for its co-moving companion, i.e. extinction local to the K7 star.

**Hestia-2 (Gaia DR3 5628404318169472).** SPHEREx shows a smooth excess rising from ~2 µm to about 3.7× the photosphere at 5 µm (ΔBIC 886 against the photosphere), best fit by a ≈ 940 K blackbody, consistent with WISE (W1−W2 = 0.39, W1−W3 = 1.96). No PAH, ice, Brα or 2.3 µm CO signal above the control level; a weak excess in the 4.65 µm Pfβ/CO window (ΔBIC 23) is above the control threshold and is reported, not over-interpreted. 100 % of the W1–W4 flux is on the star in Tractor; no Gaia neighbour within 15″; no NVSS/FIRST source.

## Measured
- **Hestia-1:** RA 68.153667°, Dec −9.568772° (Gaia DR3, J2016); parallax 6.62 ± 0.02 mas (151 pc); G = 13.92, BP−RP = 1.89; pm (−27.4, −28.8) mas/yr; RV −10.8 km/s; RUWE 1.08. 2MASS Ks = 10.49; AllWISE W1 = 10.33, W3 = 8.83, W4 = 7.65 (cc_flags dd00: W1/W2 diffraction from the companion; W3/W4 clean). Ks−W3 = 1.66 (z = 8.9 against the main-sequence locus). Companion Gaia DR3 3185534744745143040 at 5.50″: G = 11.36, BP−RP = 1.04, parallax 6.64 mas, pm (−28.9, −27.9) mas/yr, RV −15.1 km/s (≈ 830 au projected). ZTF (catflags = 0): g median 15.19 (14.80–16.20, n = 470), r median 13.71 (13.40–14.78, n = 551).
- **Hestia-2:** RA 43.548273°, Dec +5.882712°; parallax 4.31 ± 0.02 mas (232 pc); G = 13.43, BP−RP = 1.35; Teff ≈ 4,510 K, log g 4.55 (GSP-Phot); pm (37.9, −97.2) mas/yr; RV 3.8 km/s; RUWE 1.08; Gaia DR3 variability class SOLAR_LIKE. AllWISE W1 = 10.67, W2 = 10.28, W3 = 8.70, W4 = 7.29. SPHEREx ratio medians: 1.01 (0.9–1.6 µm), 2.09 (3.3–3.7 µm), 3.22 (4.3–4.7 µm), 3.68 (4.8–5.05 µm).

## Inferred
- **Hestia-1:** L_IR/L★ ≈ 0.05 from the W3/W4 excess (blackbody model) — far above ordinary debris disks; the dips and local extinction point to circumstellar dust crossing the line of sight.
- **Hestia-2:** warm dust at ≈ 940 K (Bulutoglulari 2026 finds 857 K from NEOWISE), i.e. near the sublimation zone, within ~0.05 au. Tangential velocity ≈ 115 km/s (thick-disk-like kinematics, as noted by ULKER22), which argues against a young star.
- **Technosignature reading:** a Dyson-sphere waste-heat search usually targets ~300 K emission; 940 K is far hotter, and both stars show the variability and colours expected from dust. Nothing here requires or favours an artificial origin.

## Confidence
Judgment call, not a computed probability. Ranked explanations:
- **Hestia-1:** (1) a dusty "dipper" with a circumstellar disk of large grains (possibly young — membership not checked); (2) an extreme debris disk after a collision; (3) a disk around an unseen close companion. Technosignature: negligible.
- **Hestia-2:** (1) an extreme debris disk / hot dust from recent collisions around an old star (kinematics); (2) inner disk of a young star (disfavoured by kinematics); (3) a background AGN within < 1″ (not excluded by archival imaging). Technosignature: negligible.

## Left out
- D1 (Hephaistos-style SED search) was still applying its vetoes to 649 targets when this entry was written; its results will be added as a follow-up.
- D3 covered ≈ 66 % of the sky in RA (ESA archive timeouts) and analysed only stars with W1−W3 > 0.5; D2 covers < 500 pc and only stars Gaia sampled during dips.
- 16 other D3 excesses (young stars/known disks, blends) and 2 other D2 finalists (W3 from a neighbour or nebula) are not included.
- VizieR all-catalogue and NED checks could not be run (services down); YSO/debris-disk catalogue membership is therefore not fully excluded.

## Open questions
- Sub-arcsecond mid-infrared imaging (JWST/MIRI or VLT/VISIR) to confirm the excess is on each star and not on a background galaxy.
- Optical spectroscopy: Li 6708 Å and Hα (youth, accretion), and the 4.65 µm feature of Hestia-2 at higher resolution.
- Hestia-1: kinematic membership in a young association; RV monitoring of the pair; ZTF/ATLAS dips vs companion contamination at 5.5″.
- Sub-mm (ALMA/JCMT) to measure cold dust mass.
- Related Skydex work: hz-hosts-300k-hephaistos-f (Hephaistos F refutation, 212 HZ hosts) and spherex-ghat-k3-galaxies (SPHEREx PAH screen of G-HAT galaxies).

## Reproduce
`python3 findings/code/hestia-anomalous-ir-excess-k-dwarfs/reproduce.py` recomputes the dip depths of Hestia-1 and the SPHEREx excess levels of Hestia-2 from the attached tables, offline. The full pipelines (Gaia/AllWISE selection, SPHEREx forced photometry from the public IRSA bucket, ΔBIC model selection with control-based thresholds, Tractor/radio vetoes) are described above and use public archives only.

## Corrections
