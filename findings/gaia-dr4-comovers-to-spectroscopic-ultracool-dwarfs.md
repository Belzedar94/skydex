---
id: gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs
name: 15 candidate wide companions to ultracool dwarf systems
batch_count: 15
short_description: A Gaia DR4 search for wide neighbours of spectroscopically classified L and T dwarfs
claim: We identify 15 candidate wide associations in Gaia DR4, one per ultracool dwarf or host system. All pass
  field and moving-group chance-alignment tests. Their physical association remains unconfirmed.
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
moving: false
discoverer: Jonathan Gagné (@jgagneastro)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-01.webp
    label: PSO J346.5281-15.9406 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-02.webp
    label: 2MASS J10592523+5659596 · unWISE W1/W2 · 178.75″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-03.webp
    label: 2MASS J12534053-0303164 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-04.webp
    label: 2MASS J15132579+1159115 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-05.webp
    label: HD 13724 B · unWISE W1/W2 · 596.75″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-06.webp
    label: SDSS J091215.18+453447.7 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-07.webp
    label: UHS DR3 459580578987 · unWISE W1/W2 · 167.75″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-08.webp
    label: UHS DR3 459626492574 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-09.webp
    label: UHS DR3 459674108561 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-10.webp
    label: UHS DR3 459773196341 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-11.webp
    label: UHS DR3 459794889835 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-12.webp
    label: UHS DR3 459815323912 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-13.webp
    label: UHS DR3 459842044499 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-14.webp
    label: UHS DR3 460113354624 · unWISE W1/W2 · 140.25″
    crosshair: false
  - src: findings/assets/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/pair-15.webp
    label: ULAS J081051.64+200439.0 · unWISE W1/W2 · 140.25″
    crosshair: false
  crosshair: false
  scale_label: Field width in each caption
coords:
  ra_deg: 346.51306451
  dec_deg: -15.93747842
  epoch_mjd: 57936.375
identifiers:
- Gaia DR4 2409591693755080704
- PSO J346.5281-15.9406
summary_rows:
- label: sample
  value: 15 Gaia DR4 neighbours
  dim: 11.6″–755.2″ · one proposal per system
- label: distances
  value: 2 from parallaxes and 13 from photometry
  dim: Target uncertainties shown at 1σ
- label: chance alignment
  value: 0.003%–0.354% per search
  dim: Largest field or moving-group estimate · cutoff 0.5%
viewer_data:
  plot:
    mode: scatter
    x_label: Gaia neighbour distance (pc)
    y_label: Ultracool dwarf system distance (pc)
    legend_pos: top-left
    series:
    - label: Parallax (2)
      color: '#fc7370'
      style: points
      points:
      - - 44.281
        - 43.97
        - 8.14
      - - 43.466
        - 44.23
        - 1.27
    - label: Photometric (13)
      color: '#65aaf9'
      style: points
      points:
      - - 81.903
        - 48.31
        - 16.28
      - - 99.3
        - 51.74
        - 15.55
      - - 127.173
        - 68.6
        - 21.22
      - - 89.497
        - 102.7
        - 20.28
      - - 99.163
        - 117.53
        - 29.27
      - - 133.438
        - 115.0
        - 24.0
      - - 94.408
        - 78.2
        - 20.43
      - - 134.635
        - 134.0
        - 27.0
      - - 51.178
        - 40.9
        - 9.6
      - - 146.645
        - 175.57
        - 43.73
      - - 106.794
        - 107.0
        - 20.0
      - - 94.747
        - 103.0
        - 20.0
      - - 46.658
        - 62.41
        - 11.71
reproduce:
  command: python3 findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/calculate.py
  files:
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/catalog.csv
    label: 15 candidate associations with public data and chance estimates
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/screen.csv
    label: Field and moving-group tests, velocity errors and probabilities under exact comovement
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/scenarios.csv
    label: 27 population tests with numerical and abundance sensitivities
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/calculate.py
    label: Recalculate the chance of an unrelated match
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/targets.csv
    label: Public astrometry of the 15 targets and one comparison
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/gaia.csv
    label: 35 Gaia DR4 trials after non-motion cuts
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/tests.csv
    label: Group hypotheses per target
  - path: findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/gaussians.csv
    label: BANYAN Σ components for the selected groups
  data_inputs: Public MOCAdb measurements and BANYAN Σ model parameters, UHS DR3, Gaia DR4 gaia_source and nss_acceleration_astro
    (JerkColour), unWISE W1/W2 NEO1, NEO5 and NEO11.
credit:
  observed_by: ESA Gaia and the surveys and authors contributing public measurements to MOCAdb
  measured_by: ESA Gaia, UHS, SPHEREx, WISE/NEOWISE, unWISE and the surveys and publications cited in the catalogue
  found_by: Jonathan Gagné
data:
  survey: Gaia and MOCAdb
  release: Gaia DR4 and MOCAdb 2026-12-11 audit
  usage_rules: Public measurements and derived comparisons. See the catalogue for references, and credit each survey
    and the original publications when reusing the data.
known_check:
  date: '2026-12-11'
  sources:
  - MOCAdb public companion links and known-system checks in the original survey
  - SIMBAD identifiers, positions, hierarchies and bibliography via IDIA South Africa
  - UltracoolSheet v2.1 main and binary tables
  - VizieR via IDIA South Africa, including Gaia DR3, GCNS Table 3, Kervella et al. 2022 Tables A.2 and A.3, Tokovinin
    2022, Kiwy et al. 2022 and Rothermich et al. 2024
  - El-Badry et al. 2021 complete eDR3 wide binary catalogue, Zenodo 4435257, with no chance-alignment cut
  - Baig et al. 2024 UCDC through GAVO and the accompanying paper
  - Schneider et al. 2026 Tables 3 and 4 (arXiv 2604.01323) and Honaker et al. 2026 HONA26_BYW source release
  - SkyDex public repository 35f11dcbb53b37a5ec1ea8f3664a35cc0fc7b803, 365 findings plus relevant linked catalogues
  - MOCAdb Backyard Worlds discovery and Schneider claim registers, and the Kirkpatrick/Yadu 2026 claim list
  - SkyDex follow-up check at bca878b78d5194a9198518700d307292c73e7ef8 across 445 findings, using identifiers and
    sky positions for this sample
  result: We found no earlier report of these 15 wide associations in the resources checked. Individual components
    and inner systems can be known. Coverage is incomplete.
reported_to: not yet
---

## Evidence

We examined the Gaia DR4 neighbourhood of every publicly known ultracool dwarf in our MOCAdb sample with an adopted non-photometric spectral type of L0 or later. We propose one wide Gaia DR4 neighbour for each of 15 systems. The closest match on the sky is 11.6″ from SDSS J091215.18+453447.7. The widest is 755.2″ from the HD 13724 system. None is confirmed as gravitationally bound.

The lead example is the L7 dwarf PSO J346.5281−15.9406. Gaia DR4 2409591693755080704 lies 54.31″ away at 44.28 pc, consistent with the dwarf's parallax distance of 43.97 ± 8.14 pc. Their projected separation is about 2,405 au. After projecting the neighbour's motion onto the dwarf's tangent plane, the residual is 3.24 mas yr⁻¹, or 0.68 km s⁻¹. A second Gaia source lies only 0.76″ from the proposed neighbour, which has RUWE 2.60. Allowing for Carina-Near increases the Gaia-conditioned chance of a match this good from 0.0491% to 0.0511%.

## Measured

The catalogue gives the Gaia DR4 source ID, position, G magnitude, parallax, proper motion and measurement errors for each proposed neighbour. Three neighbours have a close second Gaia source. We list that source as context for possible multiplicity and blending. For ULAS J081051.64+200439.0 we use the JerkColour acceleration solution for Gaia DR4 669813279528105600.

Two targets have parallax distances and 13 have photometric estimates. The latter use W1−W2 and absolute Kₛ (four), z−W2 and absolute z (one), spectral type and absolute J (three), or the [Dupuy & Liu 2012](https://ui.adsabs.harvard.edu/abs/2012ApJS..201...19D/abstract) spectral type–absolute MKO K relation (five). The plot compares these distances to inverse Gaia parallaxes. Error bars show target uncertainties. The distance agreement is partly imposed by selection.

Eleven classifications come from the visually vetted [SPIFF SPHEREx sample](https://doi.org/10.5281/zenodo.19051216). Ten passed its higher quality tier. We retain **UHS DR3 459794889835 as a provisional T4**. For [HD 13724 B](https://doi.org/10.1051/0004-6361/202037524), the known primary supplies the proper motion. We propose a new wide neighbour of the system. The known T dwarf is unresolved from its primary in WISE.

The [unWISE](https://unwise.me/) W1/W2 blinks compare 2010–2014 with 2018–2024. For each band we used the NEO1 coadd and recovered the later increment from the NEO11 and NEO5 coadds as (w₁₁ I₁₁ − w₅ I₅)/(w₁₁ − w₅), with inverse-variance weights. Both frames use the same sky grid, north up and east left. Amber marks the target system and cyan the Gaia neighbour at their predicted positions near the middle of each stack. The rings follow catalogue motions. Some shifts are smaller than a 2.75″ pixel. These images help identify blends and contaminants, and cannot independently establish common motion.

## Inferred

The Gaia neighbours lie at 43.5–146.6 pc. Projected separations range from 1,042 to 32,824 au. The two systems with parallax distances, PSO J346.5281−15.9406 and HD 13724, nearly overlap at 44 pc in the plot.

**Proper-motion errors can explain much of the apparent velocity excess.** In 11 of 15 systems the measured tangential velocity difference exceeds the reference escape speed for 2.5 solar masses at the projected separation. Even if the two components of every pair moved together exactly, measurement noise alone would put **8.8 of 15 above the reference speed on average**. The central 95% range is 6–11 systems. The probability of measuring 11 or more excesses under that assumption is 8.2%.

The reason is that errors in either proper-motion component contribute to the length of the residual vector, even when its true length is zero. UHS DR3 459674108561 has the largest excess relative to its directional uncertainty. We measure 4.94 ± 2.20 km s⁻¹ against a reference speed of 0.96 km s⁻¹, a difference of 1.81 times that uncertainty. With zero true relative motion, a measured speed at least as large as 4.94 km s⁻¹ occurs 8.1% of the time for this pair.

For this check we held the 15 pairs and Gaia distances fixed. We integrated a two-dimensional Gaussian error distribution for each pair using both stars' proper-motion uncertainties, available component correlations, systematic floors and the radial-velocity projection uncertainty. We combined the individual probabilities assuming independent errors across systems. We did not repeat candidate selection.

The count alone gives weak evidence for a physical excess. The 8.2% describes how often measurements would yield at least this many excesses under exact comovement. It cannot tell us the probability that a given system is bound. Lower masses or larger true separations reduce the escape speed, and relative radial motion can increase the true speed.

The four systems below the reference curve are PSO J346.5281−15.9406, HD 13724, ULAS J081051.64+200439.0 and SDSS J091215.18+453447.7.

### Selection

Our MOCAdb snapshot contained **10,242 public objects** meeting the adopted L0-or-later, non-photometric classification criterion. We searched Gaia DR4 within 5′ of all **10,102 with usable proper motions** and extended the search around 2,194 of them. For the remaining 140, Gaia position and identity checks yielded no usable motion for a comovement test. Public status in this parent sample refers to the object record. We separately verified public spectral classifications and astrometry for all 15 systems reported here.

We used **GPT-6.3 Astra** in Codex to write and run the Python analysis that measured the pair separations and relative motions from catalogue astrometry, evaluated the field and moving-group models, and carried out the simulations. The survey teams supplied the underlying observations and catalogue measurements.

We propagated positions to J2017.5, removed self-matches and searched Gaia DR4 between 2″ and the cone boundary, with an outer projected limit of 100,000 au. The nominal radius is 300″. For a significant parallax we expanded the cone to cover 100,000 au at the near two-sigma distance, up to 3°. We required Gaia parallax signal-to-noise of at least five.

For a target parallax significant at five sigma, we allowed 3.5 combined standard errors including a 0.05 mas floor, plus a line-of-sight depth of three projected separations limited to 0.05–1 pc. Otherwise we required a distance ratio of 0.5–2, an absolute log ratio within 2.2 combined fractional errors with a 20% target floor, and proper-motion signal-to-noise of at least five. All 15 have distance information.

We projected velocities using the neighbour's radial velocity where available, otherwise the target's, otherwise zero with a 50 km s⁻¹ uncertainty. We used d = 1,000/ϖ pc for Gaia parallax ϖ in mas, projected separation s ≈ θd au for θ in arcsec and tangential residual Δv = 0.00474047 d |Δμ| km s⁻¹ for Δμ in mas yr⁻¹. We applied the permissive orbital allowance v₀ = √(4435.63/max(s,15)) km s⁻¹ for a fiducial total mass of 2.5 solar masses. We required Δv ≤ v₀ + min(6, 0.3 + 3.5σᵥ), with velocities in km s⁻¹. We included directional motion errors and a 0.15 mas yr⁻¹ target floor for Gaia or 0.7 mas yr⁻¹ otherwise. Where both radial velocities were measured, their difference could be at most max(v₀, 1.2 km s⁻¹) plus three combined errors.

We minimized **θ × |Δμ|** for each target, breaking ties by motion residual, separation and Gaia ID. After initial exclusions, 613 pairings around 182 public targets yielded 182 choices. Further literature checks removed 25 without replacing them. Both field tests retained 38 of 157. We reviewed 16 for spectral provenance, multiplicity and shared population motion, then demoted one. Our claim concerns only the proposed wide associations.

### Chance alignments

We estimated how often at least one unrelated neighbour would pass the cuts and equal or improve upon the observed score. We required **less than 0.5% per search** under both field tests and each model-25 population tested. This cutoff retained the same original 38 field selections when we varied disk dispersions by ±20% or density by ±25% separately. These probabilities describe repeated searches under specified null models. They cannot establish the false discovery fraction of the selected sample or the binding probability of any pair.

**Observed Gaia neighbours.** We fixed the target measurements and the sky positions, parallaxes, errors and available radial velocities of Gaia sources surviving the non-motion cuts. We integrated the projected field velocity distribution over the allowed motion residuals, conditioning on measured neighbour radial velocity where possible. For individual pass probabilities pᵢ, the chance of at least one match is 1 − ∏ᵢ(1 − pᵢ). The proposed companion itself contributes one trial. Close Gaia components may violate the independence assumption.

**Space density.** We integrated the same score criterion over distance and projected separation with a local [CNS5](https://www.aanda.org/articles/aa/pdf/2023/02/aa44250-22.pdf) density of 0.0799 stars pc⁻³. For expected count λ the Poisson probability is 1 − exp(−λ). We assumed full completeness, the selected neighbour's astrometric precision and no radial-velocity rejection in the volume integral. This omits extinction and magnitude selection.

Both calculations use thin and thick disks in a 94∶6 ratio. We used [velocity dispersions](https://lup.lub.lu.se/search/files/4392404/624151.pdf) in Galactic U, V, W of (35, 20, 16) and (67, 38, 35) km s⁻¹, lags of 15 and 46 km s⁻¹, exponential radial scales of 2.6 and 3.6 kpc and vertical scales of 300 and 900 pc. We adopted [solar motion](https://arxiv.org/abs/0912.3693) (11.1, 12.24, 7.25) km s⁻¹ and a flat rotation curve at 232.8 km s⁻¹ with solar radius 8.2 kpc.

Before the score cutoff, the original Gaia-conditioned field model predicted 69.54 targets with at least one chance match in 10,077 eligible searches. In 4,096 velocity realizations the mean was 69.55 and the central 95% ranged from 55 to 84. The expected rate was 7.84% below 10 mas yr⁻¹ and 0.43% at higher motions. This benchmark applies to the parent search before selection.

### Moving groups

Unrelated members of a young association can share both distance and motion. We used [BANYAN Σ](https://arxiv.org/abs/1801.09051) with MOCAdb model 25 (23 November 2026) to identify plausible populations. We tested each target's leading association, reported memberships and groups with at least 1% support for a target or neighbour. Each scenario adds a single unbound population to the field. Overlapping groups are tested separately to avoid counting the same members twice. OCTN and CRIUS203 appear only as model-23 sensitivity checks.

For each six-dimensional Gaussian we evaluated the spatial density in XYZ and the conditional velocity distribution in UVW at that position, preserving cross-covariances. We normalized component weights within a group and scaled them by round(exp(ln_nobj)) − 1. Training counts are uncertain proxies for observable populations. We repeated the calculation at half and twice that abundance.

For each Gaia trial we estimated group-to-field odds oᵢ using position, a volume-weighted parallax likelihood and available radial velocity, excluding the measured neighbour motion. If qᵢ is the group pass probability, we replaced pᵢ by (pᵢ + oᵢqᵢ)/(1 + oᵢ), including correlated parallax and proper-motion errors. For the volume test we added the expected group count to λ. We used 12 scrambled Sobol integrations with 16,384 or 65,536 samples per component. The reported standard error describes numerical scatter alone.

## Left out

**HIP 65426 was demoted.** The possible additional neighbour, Gaia DR4 6070033333337454976, is 248.72″ from the system and differs in motion by only 0.62 mas yr⁻¹. We used the primary's motion. The field-only estimates are 0.0113% for the observed Gaia trials and 0.0291% for the volume test. Including the broad Lower Centaurus Crux population raises these to **0.615% and 0.678%**, both above the 0.5% cutoff.

The largest estimate drops to 0.363% at half the adopted LCC population and rises to 1.32% at twice the population. The narrower GRSCOS25 and GRSCOS26 scenarios peak at 0.0342% and 0.245%. The result depends on the population model. We exclude this wide match from the 15 candidates and keep it as a comparison in the calculation files. This decision has no bearing on the known planet HIP 65426 b.

## Confidence

The highest estimate among the 15 is 0.354% for UHS DR3 459842044499. A low chance of a field coincidence can still accompany a poor physical fit. For example, 2MASS J10592523+5659596 has a photometric distance of 48 ± 16 pc while the Gaia neighbour is at 82 pc. The neighbour of SDSS J091215.18+453447.7 has RUWE 2.71. Unresolved companions can perturb measured motions and brightnesses.

## Open questions

Parallaxes for the photometric targets, radial velocities for both components and resolved imaging of the candidate multiples would test whether these systems are physically associated. Independent spectroscopy would help validate the provisional T4 classification.

## Reproduce

With NumPy, pandas and SciPy installed, run `python3 findings/code/gaia-dr4-comovers-to-spectroscopic-ultracool-dwarfs/calculate.py` from the repository root. It recalculates the two field tests and the specified population scenarios from 16 target records, 35 Gaia trials and 39 Gaussian components. It compares the results against the supplied reference tables. The input cones have already passed the non-motion cuts. Recreating the original all-target survey or choosing the group hypotheses afresh requires the parent catalogues.

Read all Gaia IDs as strings. In targets.csv, x and y are J2017.5 ICRS coordinates in degrees. Motions are μα* and μδ in mas yr⁻¹, parallaxes in mas, distances in pc and velocities in km s⁻¹. The sequence number links targets, trials and group tests. In screen.csv, gaia_field and volume_field are the field probabilities. The two with_groups columns include the largest field or individual model-25 estimate for each test. In scenarios.csv, gaia_mix and disk_plus include one group. All probabilities in the files are fractions. Only catalog.csv defines the candidate list.

In screen.csv, `noise_above_escape` and `noise_at_least_observed` give the probabilities under exact comovement of measuring a speed above the reference and at least as large as observed, respectively. The script combines the 15 candidate values of `noise_above_escape` by convolution and prints the expected count, central interval and upper tail. The demoted comparison is excluded from that count.

## Corrections

11 December 2026. Initial candidate list.
