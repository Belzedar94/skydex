---
id: gaia-rvs-hot-star-calcium-analogues
name: Apparent calcium absorption in four Gaia hot-star spectra depends on velocity alignment
short_description: Four selected hot-star spectra show a calcium triplet that largely vanishes at independent velocities
claim: The published calcium triplets in four selected Gaia DR4 hot-star spectra recur when their spectra are aligned at Gaia's
  assigned velocities and largely vanish when aligned at independent ground velocities. BD+48 1777 shows the effect even among
  Gaia-valid transits. Independent LAMOST red pixels of TYC 3281−978−1 lack the Gaia-strength pattern at the tested epoch
  and velocities.
claim_type: data-product interpretation
status: candidate
kind: stellar-spectroscopy
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: data-plot
coords: null
identifiers:
- BD+48 1777
- Gaia DR4 825628714431805056
- TYC 3281−978−1
- Gaia DR4 352951036474046848
- NGC 1360
- Gaia DR4 5084896688945791232
- PG 0342+026
- Gaia DR4 3271319569656540672
summary_rows:
- label: Sources with alignment dependence
  value: '4'
- label: Independent LAMOST red-spectrum checks
  value: '1'
reproduce:
  files:
  - path: findings/code/gaia-rvs-hot-star-calcium-analogues/analogue-calcium.json
    label: Analogue calcium
  - path: findings/code/gaia-rvs-hot-star-calcium-analogues/tyc-red.json
    label: Tyc red
  data_inputs: Retrieve Gaia DR4 RVS epoch spectra and velocities for the four listed Gaia source IDs and the LAMOST red exposure
    OBSID 306908165 for TYC 3281−978−1. For each Gaia source compare stacks at assigned transit shifts and at the cited ground
    velocity. Test the Gaia-strength profile in the independent LAMOST red spectrum across continuum and resolution options.
credit:
  observed_by: Gaia DR4, LAMOST low-resolution survey
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, LAMOST low-resolution survey
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 RVS archive and methods paper
  - Gaia DR3 hot-star radial-velocity limitations
  - Dawson hot-subdwarf catalogue and INT optical spectra
  - Luo LAMOST catalogue and independent red spectrum
  - SALT NGC 1360 orbital solution
  - PG 0342+026 published spectroscopy
  - SIMBAD aliases and exact-source searches by Gaia ID and alternate names
  result: Template mismatch and hot-star velocity systematics are known. Prior searches did not locate source-specific triplet
    alignment replays for these four objects or the test of the TYC 3281−978−1 triplet in independent red pixels. Prior BD+48
    1777 infrared and wide-companion suggestions are separate claims.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    title: BD+48 1777 calcium-line depths before and after ground alignment
    x_label: Ca II wavelength (Å)
    y_label: Mean-stack central depth (%)
    series:
    - label: Gaia transit alignments
      style: points
      points:
      - - 8498
        - 4.8781130616426935
      - - 8542
        - 7.366491521409486
      - - 8662
        - 8.25464216720323
    - label: Independent stellar velocity
      style: points
      points:
      - - 8498
        - -3.5454436933868188
      - - 8542
        - -1.2377435251089741
      - - 8662
        - 1.2697545804687493
---

## Evidence

**BD+48 1777 · TYC 3281−978−1 · NGC 1360 · PG 0342+026**
Evidence Rank 1 for the comparison of the Gaia line pattern with independent ground observations. The targets were selected for strong apparent features, so the four cases cannot establish a prevalence.

## The triplets depend on matching spectra to assigned velocities

For each hot star, the same Gaia Radial Velocity Spectrometer transits were combined in two ways. Aligning each spectrum with its assigned Gaia velocity reproduced the apparent calcium triplet. Aligning the spectra at velocities independently measured from the ground left no triplet of comparable strength. The independent reanalysis uses an unweighted mean and a quadratic continuum with broad Paschen wings. Depths below average the central 1.3 Å of each line. Negative values indicate a rise relative to the adopted continuum. None of 499 velocity reassignments per target produced a calcium index as large as the real pairing. This comparison checks the pairing of the spectra and velocities in the selected sample. [Gaia RVS product paper](https://arxiv.org/html/2612.05093)

| Source | Gaia DR4 ID | Clean transits | Gaia-aligned depths | Ground-aligned depths |
| --- | --- | ---: | --- | --- |
| BD+48 1777 | `825628714431805056` | 33 | 4.9%, 7.4%, 8.3% | −3.5%, −1.2%, 1.3% |
| TYC 3281−978−1 | `352951036474046848` | 72 | 5.6%, 8.4%, 10.8% | −1.0%, 2.2%, 0.2% |
| NGC 1360 | `5084896688945791232` | 69 | 5.2%, 12.4%, 8.9% | 0.4%, −1.4%, 0.5% |
| PG 0342+026 | `3271319569656540672` | 35 | 4.1%, 6.8%, 7.8% | −0.1%, −0.4%, −1.3% |

## Independent spectroscopy sets the scale

The high-signal LAMOST red spectrum of **TYC 3281−978−1**, OBSID `306908165` on 2015 January 28, was taken within 0.52″ of the propagated Gaia position. A fit preserving the Gaia equivalent widths gives an amplitude of **−0.340 ± 0.192** relative to an expected value of 1 for the same feature. The nominal one-sided formal 95% upper limit is 0.316. A separate set of 162 resolution, line-shift and continuum cases gives a worst upper limit of 0.669, or 0.946 when errors are inflated by √2. This observation constrains a triplet near the star's independently measured velocity in that ground epoch. [Independent LAMOST classification catalogue](https://vizier.cds.unistra.fr/viz-bin/cat/J/ApJS/256/28)

For **BD+48 1777**, Gaia accepts the source velocity of +19.63 ± 5.46 km/s and lists a 7,000 K RVS template. INT blue spectroscopy gives −43 km/s and a helium-rich hot subdwarf temperature near 45,900 K. The 20 transits marked individually valid have a median of −44.64 km/s and scatter of 142.11 km/s. Applying only their assigned velocities still yields central depths of 3.5%, 7.4% and 8.0%. The same fluxes aligned at −43 km/s give −3.6%, −1.6% and 1.2%. The single ground velocity and Gaia scatter leave the systemic velocity and orbital status open. The earlier tentative infrared excess and possible 127″ companion remain separate questions. [Dawson et al. optical spectroscopy](https://vizier.idia.ac.za/vizier/cat.html?id=J%2FA%2BA%2F707%2FA6) · [Earlier infrared study](https://aas.aanda.org/articles/aas/pdf/1998/16/ds6013.pdf#page=9) · [Proposed wide companion](https://arxiv.org/abs/1003.0911)

The published SALT orbit of **NGC 1360** has a systemic velocity of +67.09 km/s and a semiamplitude of 11.80 km/s. Testing that scale at the Gaia epochs leaves the same qualitative stack result. The optical spectroscopy of **PG 0342+026** gives +14.07 km/s. Ground-based temperatures, velocities and the known binary in NGC 1360 were established by earlier work. [SALT/HRS orbit](https://arxiv.org/abs/1703.10891) · [PG 0342+026 spectroscopy](https://upcommons.upc.edu/server/api/core/bitstreams/beb3b970-dac6-44c0-8e80-8a91a08906ef/content#page=3)

## Prior work and scope

Gaia documented calcium and Paschen template mismatch in hot-star velocities in DR3 and spurious velocities in the DR4 RVS products. This follow-up reproduces the resulting alignment dependence in these four selected spectra and tests one Gaia-like line pattern directly in independent red pixels. The exact-object searches through 10 December 2026 did not locate the same checks. The experiment leaves open the detailed origin of each flux fluctuation, weaker absorption and additional companions. [Gaia DR3 hot-star velocity study](https://doi.org/10.1051/0004-6361/202243685) · [Gaia DR4 RVS documentation](https://arxiv.org/html/2612.05093)

## Confidence and open questions

The four Gaia spectra were selected for diagnosis. The sample does not estimate prevalence. The LAMOST result applies at its observed epoch and the tested line widths and velocities.

## Reproduce

Retrieve Gaia DR4 RVS epoch spectra and velocities for the four listed Gaia source IDs and the LAMOST red exposure OBSID 306908165 for TYC 3281−978−1. For each Gaia source compare stacks at assigned transit shifts and at the cited ground velocity. Test the Gaia-strength profile in the independent LAMOST red spectrum across continuum and resolution options.

The attached tables record the derived measurements and comparisons.
