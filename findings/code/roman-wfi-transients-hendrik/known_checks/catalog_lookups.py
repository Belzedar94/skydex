import urllib.request, urllib.parse, json, csv, io, math, sys, time, datetime
UA={"User-Agent":"Mozilla/5.0 (catalogue cross-match)"}
def get(url,t=40):
    r=urllib.request.Request(url,headers=UA)
    with urllib.request.urlopen(r,timeout=t) as f: return f.read().decode('utf-8','replace')
def sep(a,b,c,d):
    a,b,c,d=map(math.radians,(a,b,c,d)); return math.degrees(math.acos(min(1,math.sin(b)*math.sin(d)+math.cos(b)*math.cos(d)*math.cos(a-c))))*3600
def tap(base,adql,extra={}):
    q=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=adql); q.update(extra)
    txt=get(base+urllib.parse.urlencode(q))
    rows=list(csv.reader(io.StringIO(txt.strip())))
    if not rows or rows[0][0].lstrip().startswith('<'): raise RuntimeError('non-CSV: '+txt[:120])
    return rows
def simbad(ra,de,r):
    return tap('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?',f"SELECT main_id,otype,ra,dec FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r/3600}))=1")
def ned(ra,de,r):
    return tap('https://ned.ipac.caltech.edu/tap/sync?',f"SELECT prefname,prefphytype,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{ra},{de},{r/3600}))=1")
def gaia(ra,de,r):
    return tap('https://gea.esac.esa.int/tap-server/tap/sync?',f"SELECT source_id,ra,dec,phot_g_mean_mag,pmra,pmra_error,pmdec,pmdec_error,parallax,parallax_error,classprob_dsc_combmod_star FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r/3600}))")
def alerce(ra,de,r):
    return json.loads(get('https://api.alerce.online/ztf/v1/objects/?'+urllib.parse.urlencode(dict(ra=ra,dec=de,radius=r,page_size=10))))
def vsx(ra,de,r):
    return get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'B/vsx/vsx','-c':f'{ra} {de:+}','-c.rs':r,'-out.max':5}))
out={}
pos=[l.split() for l in open(sys.argv[1])]+[['CANARY_SN2011fe',210.77421,54.27371],['CANARY_SN2023ixf',210.910674,54.311700]]
for n,ra,de in pos:
    ra,de=float(ra),float(de); res={}
    for name,fn,r in [('SIMBAD',simbad,30),('NED',ned,15),('GaiaDR3',gaia,10),('ALeRCE_ZTF',alerce,15),('VSX',vsx,20)]:
        try:
            x=fn(ra,de,r)
            if name=='ALeRCE_ZTF':
                items=x.get('items'); res[name]=dict(status='ok',radius_arcsec=r,n=len(items),hits=[dict(oid=i['oid'],sep=round(sep(ra,de,i['meanra'],i['meandec']),1),ndet=i.get('ndet')) for i in items])
            elif name=='VSX':
                lines=[l for l in x.splitlines() if l and not l.startswith('#')]
                ok=('VizieR' in x or '#' in x) and '<html' not in x.lower()
                data=[l for l in lines if l.split('\t')[0].strip().isdigit()] if ok else []
                res[name]=dict(status='ok' if ok else 'failed',radius_arcsec=r,n=len(data),hits=data[:5])
            else:
                hdr=x[0]; hits=[]
                for row in x[1:]:
                    d=dict(zip(hdr,row)); d['sep_arcsec']=round(sep(ra,de,float(d['ra']),float(d['dec'])),2); hits.append(d)
                hits.sort(key=lambda h:h['sep_arcsec'])
                res[name]=dict(status='ok',radius_arcsec=r,n=len(hits),hits=hits[:6])
        except Exception as e:
            res[name]=dict(status='lookup failed',error=repr(e)[:200])
        time.sleep(1)
    out[n]=res
    print(n,{k:(v['status'],v.get('n')) for k,v in res.items()},flush=True)
out['_utc']=datetime.datetime.utcnow().isoformat()+'Z'
json.dump(out,open(sys.argv[2],'w'),indent=1)
