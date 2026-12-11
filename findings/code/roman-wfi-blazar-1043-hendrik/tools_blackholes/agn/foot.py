import pyarrow.parquet as pq, fsspec, gzip, re, sys, json, time
from concurrent.futures import ThreadPoolExecutor
prog=sys.argv[1]
keys=[l.strip() for l in gzip.open('./roman-scan/time/meta/catkeys.txt.gz','rt') if l.startswith(f'roman/public/{prog}/L4/r0') and l.strip().endswith('_cat.parquet') and '_wfi' in l]
fs=fsspec.filesystem('https', client_kwargs={'trust_env':True})
def one(k):
    for i in range(3):
        try:
            with fs.open('https://stpubdata.s3.amazonaws.com/'+k,'rb',block_size=2**16,cache_type='bytes') as f:
                md=pq.ParquetFile(f).metadata
            rg=md.row_group(0); names=[rg.column(j).path_in_schema for j in range(rg.num_columns)]
            r={'key':k,'n':md.num_rows}
            for c in ('ra','dec'):
                st=rg.column(names.index(c)).statistics; r[c+'min']=st.min; r[c+'max']=st.max
            return r
        except Exception as e: err=repr(e); time.sleep(1)
    return {'key':k,'err':err}
with ThreadPoolExecutor(24) as ex: R=list(ex.map(one,keys))
json.dump(R,open(f'foot_{prog}.json','w')); print(prog,len(R),sum('err' in r for r in R))
