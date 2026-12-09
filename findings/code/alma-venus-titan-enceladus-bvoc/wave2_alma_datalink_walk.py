import sys, json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
def fetch(id_):
    url="https://almascience.eso.org/datalink/sync?ID="+urllib.parse.quote(id_,safe='')
    x=urllib.request.urlopen(url,timeout=180).read()
    root=ET.fromstring(x); tag=root.tag.split('}')[0]+'}'
    fields=[f.get('name') for f in root.iter(tag+'FIELD')]
    return [dict(zip(fields,[(td.text or '') for td in tr.findall(tag+'TD')])) for tr in root.iter(tag+'TR')]
out=[]; seen=set()
def walk(id_,depth=0):
    if id_ in seen or depth>4: return
    seen.add(id_)
    for r in fetch(id_):
        if 'datalink' in r.get('content_type','') and r.get('access_url','')=='' :
            # nested via service_def; the ID to follow is in description? try ID field
            sd=r.get('service_def','')
            if sd.startswith('DataLink.'): walk(sd[len('DataLink.'):],depth+1)
        elif 'datalink' in r.get('content_type',''):
            q=urllib.parse.parse_qs(urllib.parse.urlparse(r['access_url']).query).get('ID',[None])[0]
            if q: walk(q,depth+1)
        else:
            r['parent']=id_; out.append(r)
for u in sys.argv[2:]: walk(u)
json.dump(out,open(sys.argv[1],'w'),indent=0)
print(len(out))
