"""Match candidate positions against coordinates found in Skydex findings/*.md (decimal 'ra dec' pairs and sexagesimal).
usage: skydex_match.py skydex_dir cands.json radius_arcmin"""
import sys, re, glob, json, math
D, C, R = sys.argv[1], json.load(open(sys.argv[2])), float(sys.argv[3])
dec_pat = re.compile(r'(?<![\d.])(\d{1,3}\.\d{3,})[°\s,/;]+\s*([+\-−]?\d{1,2}\.\d{3,})')
sex_pat = re.compile(r'(\d{1,2})[:h ](\d{2})[:m ](\d{2}(?:\.\d+)?)s?\s*,?\s*([+\-−])(\d{1,2})[:d° ](\d{2})[:\'′ ](\d{2}(?:\.\d+)?)')
pts = []
for f in glob.glob(f'{D}/findings/*.md'):
    t = open(f, errors='ignore').read()
    for a, b in dec_pat.findall(t):
        pts.append((float(a), float(b.replace('−', '-')), f))
    for h, m, s, sg, d, dm, ds in sex_pat.findall(t):
        ra = 15 * (int(h) + int(m) / 60 + float(s) / 3600); de = int(d) + int(dm) / 60 + float(ds) / 3600
        pts.append((ra, -de if sg in '-−' else de, f))
print('coordinate pairs parsed:', len(pts), 'from', len(glob.glob(f'{D}/findings/*.md')), 'files')
for c in C:
    hits = [(p[2].split('/')[-1], round(60 * math.hypot((p[0] - c['ra']) * math.cos(math.radians(c['dec'])), p[1] - c['dec']), 2))
            for p in pts if abs(p[1] - c['dec']) < 1 and 60 * math.hypot((p[0] - c['ra']) * math.cos(math.radians(c['dec'])), p[1] - c['dec']) < R]
    print(c['name'], c['ra'], c['dec'], 'matches:', hits if hits else 'none')
