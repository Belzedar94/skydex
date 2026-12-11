"""s_region footprint of every 1042 imaging cal file (range request of the ASDF tree only)."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
V = json.load(open(sys.argv[1])); out = sys.argv[2]
keys = [(v, d, f"roman/public/1042/L2/r{v['visit']}_0001_wfi{d:02d}_{v['filt']}_cal.asdf") for v in V for d in range(1, 19)]
def one(a):
    v, d, k = a
    t = subprocess.run(['curl', '-sf', '--retry', '3', '-r', '0-250000', 'https://stpubdata.s3.amazonaws.com/' + k], capture_output=True).stdout.decode('latin1')
    m = re.search(r's_region:\s*(POLYGON ICRS[\s0-9.+\-]*)', t)
    nums = [float(x) for x in re.findall(r'[-+]?\d+\.\d+', m.group(1))] if m else []
    st = re.search(r"start_time: !time/time-1.\d.\d \{?.*?value: ([0-9T:.\-]+)", t, re.S)
    return dict(key=k, visit=v['visit'], ep=v['ep'], filt=v['filt'], ptg=v['ptg'], det=d, poly=nums[:8], start=v['start'])
with ThreadPoolExecutor(16) as ex: R = list(ex.map(one, keys))
json.dump(R, open(out, 'w')); print(len(R), sum(len(r['poly']) == 8 for r in R))
