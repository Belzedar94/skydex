import pandas as pd,sys
fn=sys.argv[1]; s=float(sys.argv[2]); D=pd.read_parquet(fn); D=D[D.det_significance>s].drop(columns=[c for c in ['psf_flux','sharpness'] if c in D]); D.to_parquet(fn); print(fn,len(D))
