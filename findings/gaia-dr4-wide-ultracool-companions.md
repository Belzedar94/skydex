---
id: gaia-dr4-wide-ultracool-companions
name: Gaia DR4 3758803305552601088
batch_count: 9
short_description: Nine faint ultracool companion candidates sharing distance and motion with nearby stars
subtitle: Gaia DR4 common-parallax, common-motion pairs · 9 unlisted candidates · lead ~L4 at 25 pc beside LP 671-61
claim: 'Candidate list: 9 faint Gaia DR4 sources with ultracool-dwarf colours and absolute magnitudes whose parallaxes and
  proper motions match a nearby star (25-95 pc, 3.5-16.2 arcsec, 121-1,507 au), found by a preregistered whole-sky search
  and not listed as companions or ultracool dwarfs in SIMBAD, UltracoolSheet, MOCAdb, 178 VizieR catalogues (incl. Kervella+2022,
  El-Badry+2021), GCNS multiples, Baig+2024, Rothermich+2024, Schneider+2026 or Honaker+2026. None is confirmed.'
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
moving: false
discoverer: Richard Atkinson (@RichardAtCT)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 40
  survey: legacy
  blink_surveys:
  - legacy
  - ps1
  - unwise
  scale_label: 4.8" = 121 au at 25 pc
  figure: null
  figure_caption: null
coords:
  ra_deg: 165.8571488
  dec_deg: -9.8527214
  epoch_mjd: 57936.375
identifiers:
- Gaia DR4 3758803305552601088
- Gaia DR3 3758803305552601344
- companion candidate to LP 671-61 (Gaia DR4 3758803507415614080)
summary_rows:
- label: candidates
  value: 9 Gaia DR4 pairs not listed as companions
  dim: 25-95 pc · 3.5-16.2" · 121-1,507 au
- label: lead
  value: Gaia DR4 3758803305552601088
  dim: 4.8" from LP 671-61 · plx 41.2 ± 1.2 mas vs host 39.87
- label: lead photometry
  value: G = 20.76 · BP−RP = 4.92 · LS r−z = 3.16
  dim: M_G = 18.8 at 25.1 pc (≈ L4 if single)
- label: chance pairs
  value: 0 in shifted-host control below 30"
  dim: vs 202 real Gaia pairs below 30"
- label: method check
  value: 55 of 74 known companions recovered blind
  dim: frozen cuts, held-out half of 259 known pairs
- label: types
  value: 2 L-like, 7 near the M/L boundary
  dim: photometric estimates; no spectra
viewer_data:
  export_pill: 9 wide ultracool companion candidates · Gaia DR4 · lead 25 pc
  plot:
    mode: scatter
    x_label: Host parallax (mas, Gaia DR4)
    y_label: Candidate parallax (mas, Gaia DR4, ±1σ)
    legend_pos: top-left
    series:
    - label: Candidates, 47-95 pc hosts (8)
      color: '#1d4ed8'
      style: points
      points:
      - - 21.331
        - 21.001
        - 0.972
      - - 14.134
        - 13.966
        - 0.282
      - - 13.439
        - 14.027
        - 1.317
      - - 11.765
        - 14.358
        - 1.127
      - - 11.446
        - 10.601
        - 0.712
      - - 10.866
        - 11.113
        - 0.524
      - - 10.74
        - 9.324
        - 0.844
      - - 10.499
        - 9.799
        - 0.473
    - label: 'Lead: Gaia DR4 3758803305552601088 (LP 671-61)'
      color: '#dc2626'
      style: points
      points:
      - - 39.867
        - 41.157
        - 1.153
reproduce:
  command: python3 findings/code/gaia-dr4-wide-ultracool-companions/known_check.py findings/code/gaia-dr4-wide-ultracool-companions/catalog.csv
  files:
  - path: findings/code/gaia-dr4-wide-ultracool-companions/catalog.csv
    label: '9 candidates and hosts: Gaia DR4 astrometry and photometry (epoch 2017.5), separations, motion and parallax differences,
      Legacy Surveys DR10 r and z'
  - path: findings/code/gaia-dr4-wide-ultracool-companions/left_out.csv
    label: 6 shortlisted CatWISE candidates not claimed, with reasons
  - path: findings/code/gaia-dr4-wide-ultracool-companions/known_check.py
    label: SIMBAD re-check with a known L dwarf as positive control
  repo: https://github.com/RichardAtCT/bm-search/tree/42022dc2505d51085f16f56a8ac1064f4144b7c5
  data_inputs: 'Gaia DR4 (ESA archive TAP, gaiadr4.gaia_source), CatWISE2020 (IRSA), Legacy Surveys DR10 Tractor catalogue.
    Search code, frozen preregistration (prereg/companions.md, commit cd76e3a) and CHANGELOG: https://github.com/RichardAtCT/bm-search
    (MIT).'
credit:
  observed_by: ESA Gaia (DR4), NASA WISE/NEOWISE (CatWISE2020), DESI Legacy Imaging Surveys DR10
  measured_by: Gaia DR4 and Legacy Surveys DR10 catalogue values; search and checks run by Richard Atkinson (independent researcher)
    with an AI coding assistant (Claude, Anthropic)
  found_by: Richard Atkinson (@RichardAtCT)
data:
  survey: Gaia DR4 + CatWISE2020 + Legacy Surveys DR10
  release: Gaia DR4 / CatWISE2020 / LS DR10
  usage_rules: Public archive catalogues (ESA Gaia archive, IRSA, NOIRLab). No pixels redistributed.
known_check:
  date: '2026-12-11'
  sources:
  - SIMBAD (CfA TAP mirror, 5" cone on each candidate, positive control 2MASS J0036+1821 recovered; 2026-12-11)
  - UltracoolSheet v2.1.0 companions and Rothermich et al. 2024 (Backyard Worlds companions); 2026-12-11
  - MOCAdb (2" on candidate); 2026-12-11
  - 178 VizieR catalogues incl. Kervella+2022 (J/A+A/657/A7) and El-Badry+2021 wide binaries; rows kept only if within 2"
    of the candidate and closer to it than to the host (CfA mirror; 2026-12-11)
  - Gaia Catalogue of Nearby Stars resolved multiples (J/A+A/649/A6/table3), by source_id, positive control recovered; 2026-12-11
  - Ultracool Dwarf Companion catalogue, Baig et al. 2024 (Zenodo 13312178); 2026-12-11
  - arXiv source tables of 16 recent papers incl. Honaker et al. 2026 (arXiv:2612.08216), Schneider et al. 2026, RMSTAR (2609.17729),
    RKSTAR (2612.02390), by position, name and Gaia id; 2026-12-11
  - Web search on host names; 2026-12-11
  result: None of the 9 is listed as a companion or an ultracool dwarf in any source above. Three candidates (Gaia DR3 6541642840039252608,
    4753443514271470080, 1144720762773183744) appear in SIMBAD only as Gaia Catalogue of Nearby Stars entries (otype PM*,
    reference 2021A&A...649A...6G), not as companions. The other SIMBAD hits within 5" are the hosts themselves. For the lead,
    the Skydex checker found only its own Gaia DR3 2-parameter entry (0.4") and the host LP 671-61 (Gaia, SIMBAD, and NED's
    generic WISE/2MASS entries at 4.4-5.1"). ADS full-text search was not run. "Not found" means not found in these sources
    on this date.
reported_to: not yet
---

## Evidence
- **Same distance and same motion, measured by Gaia alone.** Each candidate's Gaia DR4 parallax agrees with its host's within 2.3σ (S/N ≥ 10, RUWE < 1.4). Both proper-motion components agree within 10 mas/yr plus 10% of the host's motion. Converted to velocity, the tangential velocity differences are 0.07–0.82 km/s for seven pairs, at or below the escape speed. The two exceptions are discussed under Confidence.
- **Chance pairs measured, not assumed.** The whole search was re-run with every host moved 1° in declination, keeping its motion and parallax. Below 30″, where all nine sit, the Gaia channel found 202 real pairs and 0 control pairs.
- **Method recovers known companions blind.** The cuts were tuned on half of 259 known ultracool companions (UltracoolSheet v2.1.0 plus Rothermich et al. 2024), split by host HEALPix index. They were then frozen with code hashes (commit cd76e3a) and scored once on the other half. The search recovered 55 of 74 in scope (74%; 68% interval 68–80%): 9 of 11 M8–M9, 39 of 49 L and 7 of 14 T/Y. Each miss is logged with its cause in `out/companions/misses.csv` in the repo.
- **Independent optical detection.** All nine are point sources in the Legacy Surveys DR10 Tractor catalogue, with r − z = 2.8–4.4 mag. That is very red, as expected for late-M and L dwarfs, and it rules out a background galaxy.
- **Not yet done:** spectra, adaptive-optics imaging, and a check against RV or astrometric orbits of the hosts.

## Measured
All values are catalogue values as published (Gaia DR4 positions at epoch J2017.5, ICRS); see `catalog.csv`.
- **Lead, Gaia DR4 3758803305552601088:** RA 165.8571488°, Dec −9.8527214°, 4.82″ from LP 671-61. G = 20.763, BP − RP = 4.92, ϖ = 41.16 ± 1.15 mas (host 39.87 mas), μ = (145.5, −190.5) mas/yr (host 128.6, −187.1). RUWE 1.08. Legacy Surveys DR10: r = 23.04, z = 19.87. In Gaia DR3 this source (3758803305552601344) had a 2-parameter solution with no parallax.
- **Others:** G = 20.1–21.0, BP − RP = 3.3–4.9, parallaxes 9.3–21.0 mas with S/N 11–50. Separations are 3.5–16.2″.
- **Hosts:** G = 11.1–17.1. Gaia DR3 828682333108901760 (G = 17.07, M_G = 13.7) is itself a late-M dwarf, so that pair is an ultracool binary candidate.

## Inferred
- **Distances** are 1/parallax of the host (25.1–95.2 pc). Projected separations are 121–1,507 au.
- **Spectral class** is a judgment from M_G, and from M_J and J − K where VHS or 2MASS has them, assuming single field dwarfs at the host's distance:
  - the lead is ≈ L4 (M_G 18.8);
  - Gaia DR4 828682333108939008 is ≈ L2 (M_G 17.5);
  - the other seven are M8–L1, near the star/brown-dwarf boundary.

  Many objects at this boundary are very-low-mass stars rather than brown dwarfs.
- **Bound or not:** for a host-plus-companion mass of about 0.3 M☉, the escape speed at the projected separation is 0.6–2.1 km/s.

## Confidence
- **Co-distance and co-motion:** computed, from Gaia DR4 values and the chance-pair control above.
- **Bound companionship for each pair:** a judgment call.
- **The lead's velocity difference (2.0 km/s)** is about equal to the escape speed for a 0.3 M☉ system at 121 au. It is bound only if the true separation is close to the projected one, or if the host is more massive than assumed. The host's RUWE is 1.27, which hints at an unresolved inner companion that could shift its measured motion.
- **LSPM J1007+5617's candidate** differs by 3.3 km/s, above the escape speed for a K-dwarf host. It could be unbound, or the host could have an unseen inner companion.
- **Ultracool nature:** moderate for the two L-like objects and lower for the M8–L1 objects.
- **Novelty:** bounded by the sources and date in `known_check`. ADS full text was not searched.

## Left out
- **Two CatWISE2020-channel candidates with L-dwarf colours (`left_out.csv`):** CWISE J233017.69−083849.0 near SCR J2330−0838A (J − K 1.91) and CWISE J195727.62−763903.2 (J − K 1.41). Their CatWISE motions differ from their hosts' by 35–49 mas/yr, about 11–12 km/s, and agree only within CatWISE per-tile systematics. They need an independent proper motion before being claimed.
- **Four other CatWISE shortlist objects** with missing photometry, an atypical colour or a likely host-glare origin.
- **277 other vetted pairs:**
  - 112 are already in Kervella et al. (2022);
  - most CatWISE candidates within 30″ of bright hosts turned out to be glare from the host. They inherit its motion, and the shifted-host control cannot see them;
  - the rest failed the optical check or lack data.

## Open questions
- Near-infrared spectra (e.g. IRTF/SpeX or Keck/NIRES) of the lead and of Gaia DR4 828682333108939008, to confirm L types.
- Adaptive-optics or HST imaging to test the 3.5–5″ pairs for further components.
- Radial velocities of the hosts with RUWE > 1.2, to test for inner companions.
- An independent proper motion (VHS, Legacy Surveys, Euclid) for the two CatWISE L-dwarf candidates.

## Reproduce
`catalog.csv` lists every candidate with the values used. `known_check.py` re-runs the SIMBAD part of the novelty check. The full pipeline is public at https://github.com/RichardAtCT/bm-search/tree/42022dc2505d51085f16f56a8ac1064f4144b7c5 under `src/companions/` (MIT licence). It covers:
- Gaia DR4 host and pool pulls per HEALPix pixel;
- the IRSA CatWISE upload join;
- the truth list and split;
- the frozen cuts;
- the shifted-host control, scoring, vetting, novelty and optical checks.

The frozen preregistration is `prereg/companions.md`. Analysis code was written and run with an AI coding assistant (Claude, Anthropic) under the discoverer's direction.

## Corrections
- 2026-12-11: first posting.
