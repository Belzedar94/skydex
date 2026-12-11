# roman-wfi-blazar-1043-hendrik: reproduction notes

Public NASA Roman WFI data (s3://stpubdata/roman/public/, HTTPS https://stpubdata.s3.amazonaws.com/), programme 1043, 2026-10-18 to 2026-12-06.

## Offline (seconds, stdlib only)
```bash
python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py
```
Rebuilds:
- `lightcurve_blazar_1043_42467.csv`: nuclear light curve in all 8 filters (delta mag vs. the object's median, r = 0.4" nuclear aperture on L4 exposure catalogues), from `raw_results/blackholes_result.json`
- `plot_points_blazar.json`: the points shown in the viewer, [x, dmag, sigma] from `lc_1043_42467.csv` (x = days since 2026-10-18 00:00 UTC)
- `known_checks/blazar_catalog_lookups.json`: SIMBAD / NED / Milliquas / TNS / Gaia DR3 / Skydex results

## Files
| Path | Content |
|---|---|
| `raw_results/blackholes_result.json` | Original result file of the nuclear-variability search (German notes). The object is the entry at RA 294.79814; funnel counts, swapped-epoch control and fake injection are under `hinweise.teil2_agn`. The file also contains the separate bulge microlensing search (not claimed here). |
| `lc_1043_42467.csv` | All 89 points in 8 filters, nuclear-aperture flux in µJy ± σ and Δmag ± σ |
| `tools_blackholes/` | Search code, see below |

The programme-1042 transients and their pipeline are in `findings/code/roman-wfi-transients-1042-hendrik/`.

## 1043 nuclear-variability search (`tools_blackholes/`)
See `tools_blackholes/README.md` for order and inputs: `agn/` (fetch, var, stats/comb incl. shuffled-epoch control, post/npt, inj, stamp, two_ep/nbcorr, ps/ps2, xm, final/final2, lc42467, lc42467_csv), `fundseite/` (stamps), `ergebnis/build_result.py`. Paths inside the scripts are relative: `./work` stands for the original scratch directory, `./roman-scan/...` for the layout of the original search repository.
`lc_1043_42467.csv`: all 89 points in 8 filters, nuclear-aperture (r = 0.4″) flux in µJy ± σ and Δmag ± σ (σ = max(scatter/√n, catalogue error), typically 0.006–0.016 mag; ~1 % zero-point systematic not included).

## Not included
- Raw images, catalogue caches and cutout arrays (size).
- Cutouts on the page are crops of our stamp PNGs (North up, East left; before | after | difference).
