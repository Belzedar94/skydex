# roman-wfi-transients-hendrik — reproduction notes

All inputs are public Roman WFI files under `https://stpubdata.s3.amazonaws.com/roman/public/<prog>/` (L4 `*_cat.parquet`, L2 `*_cal.asdf`).

* `build_tables.py` — offline, stdlib only. Rebuilds `lightcurve_F.csv`, `lightcurve_G.csv` and `plot_points_F.json` from `raw_results/`.
* `raw_results/` — the original result files of each search (keys and notes partly in German): 1042 (`prog1042_*`), 1084, 1020 (`prog1020_1009_1089_fast_result.json`), 1062, and per-day time-lapse photometry.
* `pipeline_1042/` — `dl.py` (catalogues) → `search.py` → `evalc.py`, `refine.py`, `compl.py`, `short.py`, `var2/var3.py`, `final.py` (see `pipe.sh`), then `cut2.py` + `stack.py` for image checks and photometry. It needs a visit table (visit, mjd, PA, epoch) built from cal headers (see `pipeline_1062/exptimes.py`, `hdr_meas.py`).
* `pipeline_1084/` — `times.py`, `footprints.py`, `mtrans.py <filter>`, `post.py`, `rank.py`, `score.py`, `lc*.py`, `cut.py`.
* `pipeline_1062/` — `get_cats.py`, `transients.py`, `variability.py`, `group.py`, `epoch_cutouts.py`.
* `pipeline_timelapse/` — per-day North-up medians and difference S/N (`coverage.py`, `build.py <ID>`); directories are set by env vars `WORK`, `OUT`, `META`, `HDRCACHE`.
* `cutouts/` — the page cutouts (`stack_northup.py`, `render_webp.py`).
* `known_checks/` — TNS log, catalogue lookup script and results (2026-12-10).

Units: pipeline_1042 aperture sums use 1 MJy/sr·px(0.11″) = 0.2844 µJy; the time-lapse pipeline uses 0.055″ pixels, so 1 unit = 0.07110 µJy. AB = 23.9 − 2.5 log10(µJy). No aperture correction is applied (systematic about ±0.4 mag).
