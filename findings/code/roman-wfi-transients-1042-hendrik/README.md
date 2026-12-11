# roman-wfi-transients-1042-hendrik: reproduction notes

Public NASA Roman WFI data (s3://stpubdata/roman/public/, HTTPS https://stpubdata.s3.amazonaws.com/), programme 1042, 2026-10-24 to 2026-12-06.

## Offline (seconds, stdlib only)
```bash
python3 findings/code/roman-wfi-transients-1042-hendrik/build_tables.py
```
Rebuilds from `raw_results/`:
- `catalog.csv`: S03 (lead), S02, T05
- `lightcurves_1042_f062.csv`: F062 difference flux per visit day (mean over exposures/pointings, error = sqrt(sum sigma^2)/n)
- `plot_points_1042.json`: the points shown in the viewer (x = days since 2026-10-24 00:00 UTC)

## Files
| Path | Content |
|---|---|
| `raw_results/new_fields_result.json`, `new_fields_stats.json`, `new_fields_limits.json`, `new_fields_vet_all.txt` | Difference-imaging search: candidates, rejected clusters, injection completeness, 14 h null test, limiting magnitudes (German notes) |
| `raw_results/S02/S03/T05_lichtkurve.csv` | Per-exposure difference photometry (µJy) of the candidates, all filters |
| `tools_new_fields/` | Pipeline: `diffpipe.py` (per slot = pointing x filter x detector: background, WCS + centroid alignment, flux scaling, median reference of epochs with |dt| > 3 d, 1/f row/channel offsets, matched-filter S/N, fake injection), `nf_group.py` (clustering, null test, completeness), `nf_lc.py` (light curves), `nf_vet.py`/`nf_summ.py` (vetting), `nf_limits.py`, `nf_png.py`/`nf_fundseite.py` (stamps), `tns_check.py`, `skydex_match.py`, `make_result.py` |
| `known_checks/tns_new_fields.json` | TNS 1' cone results incl. the SN 2011fe canary |

## Order (full rerun; hours, needs network)
`footprints.py` -> `diffpipe.py` (all 648 slots, plus injection run) -> `nf_group.py` -> `nf_lc.py` -> `nf_summ.py` / `nf_vet.py` -> `nf_limits.py` -> `tns_check.py`, `skydex_match.py` -> `nf_png.py`, `nf_fundseite.py` -> `make_result.py`.
Cal files are read by HTTP range request (first ~76 MB of each `*_cal.asdf`, kept in RAM only).

## Not included
- Raw images and cutout arrays (size).
- Cutouts on the page are crops of our stamp PNGs (F062, North up, East left; before | after | difference).
- S01 of this search is candidate F of Skydex `roman-wfi-transients-hendrik` and is not claimed here.
