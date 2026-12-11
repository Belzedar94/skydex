"""TNS cone search (no key, public search page, CSV), radius in arcmin. Records date, status and rows.
A query whose answer has no CSV header counts as FAILED, not as 'no match'.  usage: tns_check.py cands.json out.json"""
import sys, json, subprocess, time, datetime, csv, io
C = json.load(open(sys.argv[1])); res = []
for c in [dict(name='TEST_SN2011fe', ra=210.77421, dec=54.27371)] + C:
    url = f"https://www.wis-tns.org/search?ra={c['ra']}&decl={c['dec']}&radius=1&coords_unit=arcmin&format=csv"
    for attempt in range(4):
        t = subprocess.run(['curl', '-s', '-m', '60', '-A', 'Mozilla/5.0', url], capture_output=True, text=True).stdout
        ok = t.startswith('"ID","Name"')
        if ok: break
        time.sleep(15)
    rows = [dict(name=r['Name'], ra=r['RA'], dec=r['DEC'], typ=r['Obj. Type'], disc=r['Discovery Date (UT)']) for r in csv.DictReader(io.StringIO(t))] if ok else []
    res.append(dict(name=c['name'], ra=c['ra'], dec=c['dec'], radius_arcmin=1, status='ok' if ok else 'FAILED', n=len(rows), rows=rows,
                    utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')))
    print(res[-1]['name'], res[-1]['status'], len(rows), [r['name'] for r in rows]); time.sleep(3)
json.dump(res, open(sys.argv[2], 'w'), indent=1)
