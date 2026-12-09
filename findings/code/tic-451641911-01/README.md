# Supporting files for `tic-451641911-01`

Two TESS planet candidates around nearby M dwarfs: TIC 451641911.01 and TIC 26432942.01.
Write-up with all figures: https://doi.org/10.5281/zenodo.23283844 (2026-10-10).

## Check the numbers without downloading anything

```bash
python3 findings/code/tic-451641911-01/verify.py
```

Standard library only. It (1) verifies the SHA-256 of the pre-registration document, (2) re-applies the
pre-registered rule to the never-used 2026 light curve of TIC 451641911, (3) recomputes the in-transit
depths from the folded search photometry, and (4) rebuilds the binned points plotted on the Skydex page.

## Files

| File | Content |
|---|---|
| `catalog.csv` | Both candidates, full-precision fit values and host-star data |
| `TIC451641911_folded_near_transit.csv`, `TIC26432942_folded_near_transit.csv` | Search photometry within 5 h of mid-transit (cleaned, detrended, unbinned beyond the survey's 10-min grid) |
| `TIC451641911_2026_blind_test_lightcurve.csv` | Complete 2026 QLP light curve (sectors 99-100) that played no part in finding the signal |
| `preregistration_2026.md` / `.sha256` / `.json` | Predictions, fixed analysis and pass/fail rules, hashed before the 2026 data were downloaded |
| `preregistration_2026_result.json` | Outcome for the three stars tested (one of them FAILED and was rejected) |
| `survey_ranking.csv` | All 13 signals that reached second-stage vetting, with the reason each was kept or rejected |
| `false_alarm_calibration_batch*.csv` | Inverted-light-curve calibration: noise peaks above each SDE threshold and how many pass every automated check |
| `TIC*_vetting_notes.md` | Dated lab notes per candidate, including a retracted test and corrected wording |
| `TIC*_transit_fit.json` | MCMC posterior summaries and predicted transit times |
| `TIC*_pixel_source_test.json` | Per-sector pixel-level source localisation |
| `TIC*_triceratops.json`, `leo_vetter.json` | TRICERATOPS 1.1.0 runs and LEO-Vetter 1.2.0 results |
| `TIC*_transits_to_mid2027.csv` | Predicted transits for follow-up (geocentric UTC) |
| `pipeline/` | The search and vetting code as run (`ph/` package and `scripts/`) |

## Re-running the pipeline

Python 3.12 with `numpy scipy astropy astroquery matplotlib pandas` (LEO-Vetter and TRICERATOPS in a
separate environment). Light curves are downloaded from MAST / STScI's public AWS mirror into
`$PLANET_HUNT_ROOT/cache`.

```bash
export PLANET_HUNT_ROOT=/path/to/data
cd findings/code/tic-451641911-01/pipeline
python scripts/select_batch.py $PLANET_HUNT_ROOT/work/targets_batch1.csv
python scripts/run_batch.py $PLANET_HUNT_ROOT/work/targets_batch1.csv --workers 14
python scripts/null_test.py
python scripts/deep_vet.py 451641911 1
python scripts/fit_transit.py 451641911 1
python scripts/prereg_test.py
```

The code is the state that produced the Zenodo write-up. The only edits made for publication replace
machine-specific directories with the `PLANET_HUNT_ROOT` / `PLANET_HUNT_PROJECT` environment variables.
The scripts expect result files in a `results/` folder next to `ph/`; they are provided here as a record
of the method and will need the survey's intermediate products to run end to end.

## How this was made

The search, vetting and write-up were carried out with AI coding assistants (Claude Code, with
cross-checks by OpenAI Codex) directed by the discoverer. Re-analyses by separate AI agents use the
same TESS pixels and are not counted as independent confirmation. Both objects are candidates only.
