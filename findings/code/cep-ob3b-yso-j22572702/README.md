# 2MASS J22572702+6241074: inputs

All inputs are public archive extracts taken on 2026-12-09.

| File | Source | Query |
|---|---|---|
| `ztf_dr24_lightcurve.csv` | IRSA ZTF light-curve service, DR24 | `nph_light_curves?POS=CIRCLE 344.36258 62.68539 0.0004&BAD_CATFLAGS_MASK=32768`, plus r-band object 1861201300002565 from the 60 arcsec cone |
| `ztf_neighbours_yearly.csv` | same service | `POS=CIRCLE 344.36258 62.68539 0.0167&BANDNAME=r`, objects with at least 300 epochs, yearly medians |
| `neowise_single_exposure.csv` | IRSA TAP `neowiser_p1bs_psd` | cone 0.0008 deg on the same position, columns mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, qual_frame |
| `gaia_dr4_epoch_*.csv` | ESA Gaia archive DataLink | `data?ID=Gaia DR4 <source_id>&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY`. Times are TCB days since 2010-01-01 |
| `sweep_isolated_candidates.csv` | IRSA TAP `ztf_objects_dr24` | 50 cones of 1 deg on star-forming regions: `fid=2 and ngoodobs>150 and lineartrend<-0.0003 and (percentiles_05-percentiles_95)>1.0 and percentiles_95<18.5`, duplicates merged at 2 arcsec, candidates with another candidate within 90 arcsec dropped, then SIMBAD (5 arcsec) and VSX (10 arcsec) |

Note: in `ztf_objects_dr24` the percentile columns run faint to bright, so `percentiles_05` is the faint end.

Year convention in `analyze.py`: year = 2018 + (MJD - 58119) / 365.25.
