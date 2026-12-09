# 465 galaxy candidates behind the Milky Way

`catalog.csv` lists the 465 candidates with `hl_status = PASS` from the Zenodo record doi:10.5281/zenodo.24031885 (version 2, file `fashi_zoa_counterparts.csv`), restricted to the columns below. Values are copied unchanged.

| Column | Meaning |
|---|---|
| `FASHI_DR2` | FASHI DR2 H I source name |
| `RA_HI`, `Dec_HI` | FASHI H I position (deg, J2000) |
| `cz_kms`, `W50_kms`, `SN` | FASHI cz, line width and signal-to-noise |
| `R_B` | Reliability of the H I source calibrated in this work on ALFALFA by S/N bin (not a FASHI quantity) |
| `EBV` | SFD E(B-V) at the H I position |
| `RA_gal`, `Dec_gal`, `l_gal`, `b_gal` | Candidate galaxy position (deg) |
| `offset_HI_arcsec` | Galaxy to H I centroid distance |
| `size_arcsec` | Approximate visible size |
| `class` | A (all looks and both classifiers agree) or B (both classifiers agree on the position) |
| `RA_refined`, `Dec_refined` | Nearest WISE-PS1-STRM galaxy within 20 arcsec, when it is the same galaxy |
| `wave` | Selection wave (1 or 2) |
| `hl_status` | Object-level verification status (all PASS here) |
| `catalogs_not_checked` | Relevant catalogs not queried for this object |

A PASS is a candidate: only an optical redshift or H I interferometry can confirm that the galaxy is the H I source.
