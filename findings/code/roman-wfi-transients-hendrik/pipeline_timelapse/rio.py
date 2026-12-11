"""Range-request access to Roman L2 cal.asdf: tree (header+WCS) and data/dq blocks only."""
import os, re, struct, subprocess, hashlib, numpy as np, asdf, warnings, lz4.block, time
warnings.filterwarnings('ignore')
URL = 'https://stpubdata.s3.amazonaws.com/'
CACHE = os.environ.get('HDRCACHE', 'hdrcache'); os.makedirs(CACHE, exist_ok=True)

def rget(key, a, b=None):
    rng = f'{a}-{"" if b is None else b}' if a >= 0 else str(a)
    for i in range(6):
        p = subprocess.run(['curl', '-sf', '--retry', '3', '-r', rng, URL + key], capture_output=True)
        if p.returncode == 0: return p.stdout
        if p.returncode == 22: return None  # 404 etc
        time.sleep(2 * (i + 1))
    raise IOError(f'download failed {key} {rng}')

def tree_file(key):
    fn = os.path.join(CACHE, key.split('/')[-1].replace('.asdf', '.tree.asdf'))
    if os.path.exists(fn): return fn
    n = 120000
    while True:
        d = rget(key, 0, n - 1)
        if d is None: return None
        i = d.find(b'\n...\n')
        if i >= 0: break
        n *= 2
    tmp = fn + '.tmp'; open(tmp, 'wb').write(d[:i + 5]); os.replace(tmp, fn)
    return fn

def header(key):
    fn = tree_file(key)
    if fn is None: return None
    af = asdf.open(fn, lazy_load=True, memmap=False)
    m = af['roman']['meta']
    txt = open(fn, 'rb').read().decode('latin1')
    src = {k: int(v) for k, v in re.findall(r'\n  (data|dq): !core/ndarray-[\d.]+\n    source: (\d+)', txt)}
    return dict(key=key, start=str(m['exposure']['start_time']), filt=str(m['instrument']['optical_element']).lower(),
                det=str(m['instrument']['detector']), wcs=m['wcs'], pointing=dict(m['pointing']), src=src,
                exptime=float(m['exposure'].get('exposure_time', 0) or 0))

def block_index(key):
    t = rget(key, -6000).decode('latin1')
    i = t.find('#ASDF BLOCK INDEX')
    return [int(x) for x in re.findall(r'- (\d+)', t[i:])]

def read_block(key, off, nxt):
    b = rget(key, off, nxt - 1)
    assert b[:4] == b'\xd3BLK'
    hs = struct.unpack('>H', b[4:6])[0]
    flags, comp, alloc, used, dsize = struct.unpack('>I4sQQQ', b[6:38])
    p = 6 + hs
    raw = b[p:p + used]
    if comp == b'\0\0\0\0': return raw
    assert comp == b'lz4\0', comp
    out = []; q = 0
    while q < used:
        n = struct.unpack('>I', raw[q:q + 4])[0]; q += 4
        out.append(lz4.block.decompress(raw[q:q + n])); q += n
    return b''.join(out)

def data_dq(key, h=None):
    h = h or header(key)
    idx = block_index(key)
    s = h['src']
    d = np.frombuffer(read_block(key, idx[s['data']], idx[s['data'] + 1]), '<f4').reshape(4088, 4088)
    dqb = read_block(key, idx[s['dq']], idx[s['dq'] + 1])
    q = np.frombuffer(dqb, '<u4').reshape(4088, 4088)
    return d, q
