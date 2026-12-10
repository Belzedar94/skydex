# Gaia DR4 Wide-Triple Orbital Coherence (`gaia-dr4-wide-triple-coherence`)

Companion analysis code, public-archive fetch pipeline, verified machine-readable results, flagship catalog, and standalone LaTeX manuscript for the Skydex finding:
**Primordial Orbital Coherence Across 12,758 Gaia DR4 Wide Triples and 461 2+2 Quadruples**.

## Committed Files

- `paper.pdf` — Compiled 5-page ApJ-Letters-style research paper (185 KB).
- `paper.tex` — Standalone 5-page ApJ-Letters-style LaTeX manuscript (builds `paper.pdf` cleanly with `pdflatex`).
- `make_figures.py` — Generates the publication two-panel vector figure (`fig_coherence.pdf`) directly from `results.json`.
- `fetch_catalogs.py` — End-to-end public-archive fetcher pulling ESA Gaia DR4 TAP (`gaiadr4.nss_resolved_pair`, `nss_two_body_orbit`, `gaia_source`, `ap_rvs`, `optical_pair`) and VizieR CfA (`J/MNRAS/506/2269/catalog`) to regenerate the full local CSV catalogs.
- `analyze.py` — Single-source-of-truth verification script recomputing all binned curves, unbinned MLE fits (300-iteration bootstrap CIs), 2D physical-vs-angular logistic regressions, disjoint splits, `optical_pair` physical null, `2+2` quadruple spin-spin & triple-lock statistics, 20–241 yr WDS ground-based cross-instrument checks, and 150,000-draw MC 3D deprojection.
- `results.json` — Exact machine-readable outputs computed by `analyze.py`.
- `flagship_systems.csv` — Exact Gaia DR4 IDs, coordinates, orbital elements, and WDS baselines for the flagship triple-locked `2+2` quadruples and 240-yr WDS-verified triples.

## Reproducing All Results, Figures, and `paper.pdf`

```bash
# 1. Inspect verified results offline (or run --verify-calibration to check the 343/343
#    gaiadr4.resolved_pair_orbit sign calibration live against ESA Gaia DR4 TAP)
python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py --verify-calibration

# 2. (Full end-to-end rebuild from public ESA Gaia DR4 TAP + VizieR archives)
python3 findings/code/gaia-dr4-wide-triple-coherence/fetch_catalogs.py
python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py

# 3. Generate the publication vector figure (fig_coherence.pdf) and compile paper.pdf
python3 findings/code/gaia-dr4-wide-triple-coherence/make_figures.py
cd findings/code/gaia-dr4-wide-triple-coherence
pdflatex paper.tex && pdflatex paper.tex
```
