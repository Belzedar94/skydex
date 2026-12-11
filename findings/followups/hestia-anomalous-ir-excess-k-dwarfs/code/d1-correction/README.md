# D1 correction: how each fix was checked

- `corrections.csv`: the two stars whose D1 verdict changes, with the Skydex entry that already covers each one.
- Skydex dates come from the merged pull requests (#102 for elg-4-j141635, originally added as elghamry-4-j141635; #83 for gaia-dr4-6308812594204740352).
- R CrB census: Karambelkar et al. 2024, PASP 136, 084201 (arXiv:2407.08653). Their public data (Zenodo 10.5281/zenodo.12683154, `data_for_zenodo.zip`):
  - `classifications_table.csv` (453 spectroscopically classified sources): no source within 10 arcsec of Gaia DR3 6308812594204740352.
  - `tisserand2020_catalog_pgir_priorities.csv` (2,194 WISE colour-selected candidates of Tisserand et al. 2020): Toi_id 2237 at RA 225.7279936, Dec -14.2140104 (0.1 arcsec), lc-pri C, col-pri 2-b. The paper (Sec. 5) observed all light-curve priority A candidates but only colour priorities 1-a, 2-a and 3-a in priorities B, C and D, so this source was not classified.
