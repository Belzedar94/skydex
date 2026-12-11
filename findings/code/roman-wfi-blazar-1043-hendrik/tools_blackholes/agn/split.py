import pandas as pd, sys, os
prog,filt,cut=sys.argv[1],sys.argv[2],float(sys.argv[3])
D=pd.read_parquet(f'cats_{prog}_{filt}.parquet')
D=D[D.det_significance>8].drop(columns=[c for c in ['psf_flux','sharpness'] if c in D])
pad=10/3600/0.3
for t,m in (('a',D.ra<cut+pad),('b',D.ra>cut-pad)):
    D[m].to_parquet(f'cats_{prog}{t}_{filt}.parquet'); print(t,m.sum())
    if not os.path.exists(f'hdr_{prog}{t}.json'): os.symlink(f'hdr_{prog}.json',f'hdr_{prog}{t}.json')
os.remove(f'cats_{prog}_{filt}.parquet')
