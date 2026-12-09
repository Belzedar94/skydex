---
id: example-finding-001
name: Example Object Name
subtitle: Short class or one-line summary shown in the viewer header
claim: One-sentence statement of the finding
claim_type: new discovery  # e.g. new discovery, link, recovery, precovery, confirmation, null-result
status: candidate          # e.g. candidate, reported, confirmed, withdrawn
kind: unknown              # completely open-ended: anything in astronomy
moving: false              # set true for Solar System bodies so dedup uses a wider cone + SkyBoT at epoch_mjd

# Shown prominently at the top of the skydex.org/<id> viewer card
discoverer: "Your Name (@github-handle)"
discovered_date: "YYYY-MM-DD"

# Optional — pick a viewer archetype for skydex.org/<id> (or omit for default sky-point card)
# Options: solar-orbit | exoplanet-transit | variable-binary | transient-lightcurve |
#          gravitational-lens | galactic-kinematics | stream-cluster | spectrum |
#          pulsar-frb | sky-localization | null-limit | astrometric-wobble |
#          multi-star-hierarchy | sed-ir-excess | microlensing | epoch-blink
viewer: null

# Optional — omit or leave null if the finding is not a single sky point (e.g. region null, GW event, catalog study)
coords:
  ra_deg: null             # ICRS Right Ascension in degrees (0..360)
  dec_deg: null            # ICRS Declination in degrees (-90..+90)
  epoch_mjd: null          # Observation MJD (used for moving-object lookup at epoch)

# Optional — any catalog IDs, designations, or aliases (list of strings OR any key: value map)
identifiers: []            # e.g. ["Gaia DR3 123...", "TIC 456...", "PSR J...", "AT 2026...", "NGC ..."]

# Optional — compact key/value rows displayed directly in the skydex.org/<id> ledger card
summary_rows: []
#  - label: period
#    value: "3.5247 d"
#    dim: "±0.0001 d"

# Optional — structured viewer payload (see report-astro-discovery.md for fields per viewer)
viewer_data: {}

credit:
  observed_by: ""
  measured_by: ""
  found_by: ""

data:
  survey: ""
  release: ""
  usage_rules: ""

known_check:
  date: "YYYY-MM-DD"
  sources: []
  result: ""

reported_to: "not yet"     # authority, date, submission ID, or "not yet"
---

## Evidence
What shows the signal is real (control result, split-half/local-background check, independent data, blind known-object recovery).

## Measured
Raw quantities with uncertainties (timestamps, positions, fluxes/magnitudes, bands, source IDs).

## Inferred
Derived quantities (distance, radius, mass, orbit, velocity, redshift, etc.) with the explicit assumptions behind them.

## Confidence
How sure you are, and whether that is computed or a judgment call.

## Left out
Any detections, epochs, or data dropped, and why.

## Open questions
What independent observation or check would confirm or refute this.

## Reproduce
Code location and version, pinned input list, and exact command to rebuild the result.

## Corrections
Dated log of anything changed after first posting.
