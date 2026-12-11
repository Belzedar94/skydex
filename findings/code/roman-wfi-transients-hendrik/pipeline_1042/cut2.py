# cut2.py prog filt name ra dec [units|all] [nexp] : per unit (epoch,PA) cut 80x80 from cal files of covering frames
import sys,json,os,subprocess,numpy as np,pandas as pd,asdf,warnings
warnings.filterwarnings('ignore')
prog,filt,name=sys.argv[1:4]; ra,dec=float(sys.argv[4]),float(sys.argv[5])
sel=sys.argv[6] if len(sys.argv)>6 else 'all'; nexp=int(sys.argv[7]) if len(sys.argv)>7 else 1
W='review/T2/'; mt=json.load(open(f'{W}meta_{prog}_{filt}.json')); RA0,DE0=mt['RA0'],mt['DE0']; cd=np.cos(np.radians(DE0))
X=((ra-RA0+180)%360-180)*cd*3600; Y=(dec-DE0)*3600
FR=pd.read_parquet(f'{W}frames_{prog}_{filt}.parquet')
FR['x']=FR.cx0*X+FR.cx1*Y+FR.cx2; FR['y']=FR.cy0*X+FR.cy1*Y+FR.cy2
FR=FR[(FR.x>45)&(FR.x<4043)&(FR.y>45)&(FR.y<4043)].sort_values(['mjd','exp'])
if sel!='all':
    keep=[tuple(map(int,u.split(':'))) for u in sel.split(',')]   # ep:pa
    FR=FR[[ (e,p) in keep for e,p in zip(FR.ep,FR.pa)]]
FR=FR.groupby(['ep','pa']).head(nexp)
D=f'{W}cut_{name}'; os.makedirs(D,exist_ok=True); out=[]
for r in FR.itertuples():
    key=f'roman/public/{prog}/L2/r{r.visit}_{r.exp:04d}_wfi{r.det:02d}_{filt}_cal.asdf'
    fn=D+'/tmp.asdf'
    subprocess.run(['curl','-sf','--retry','3','-r','0-90000000','-o',fn,'https://stpubdata.s3.amazonaws.com/'+key])
    try:
        af=asdf.open(fn,lazy_load=True); rr=af['roman']; w=rr['meta']['wcs']
        x,y=[float(q) for q in w.invert(ra,dec)]; X0,Y0=int(round(x)),int(round(y)); hw=40
        dd=np.asarray(rr['data'][Y0-hw:Y0+hw,X0-hw:X0+hw],dtype=np.float32)
        dq=np.asarray(rr['dq'][Y0-hw:Y0+hw,X0-hw:X0+hw])
        st=str(rr['meta']['exposure']['start_time'])
        tag=f'{r.ep}_{r.pa}_{r.visit}_{r.exp}_{r.det}'
        np.save(f'{D}/{tag}.npy',dd); np.save(f'{D}/{tag}_dq.npy',dq)
        out.append(dict(tag=tag,ep=int(r.ep),pa=int(r.pa),visit=r.visit,exp=int(r.exp),det=int(r.det),start=st,x=round(x,1),y=round(y,1),
                        dq_center=int(np.bitwise_or.reduce(dq[hw-2:hw+3,hw-2:hw+3].ravel())),
                        peak=float(np.nanmax(dd[hw-3:hw+4,hw-3:hw+4])-np.nanmedian(dd))))
        af.close()
    except Exception as ex: out.append(dict(visit=r.visit,exp=int(r.exp),err=repr(ex)))
    if os.path.exists(fn): os.remove(fn)
json.dump(out,open(f'{D}/meta.json','w'),indent=1)
for o in out: print({k:o.get(k) for k in ('ep','pa','det','start','x','y','dq_center','peak','err')})
