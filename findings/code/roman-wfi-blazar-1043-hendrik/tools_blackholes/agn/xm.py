"""xm.py ps_file out: Gaia DR3 (ESA TAP, r=1") + AllWISE (IRSA, r=2") per candidate"""
import pandas as pd, numpy as np, sys, subprocess, io, json
from concurrent.futures import ThreadPoolExecutor
O=pd.read_parquet(sys.argv[1])
def q(url,query):
    r=subprocess.run(['curl','-s','-m','60',url,'--data-urlencode','REQUEST=doQuery','--data-urlencode','LANG=ADQL','--data-urlencode','FORMAT=csv','--data-urlencode','QUERY='+query],capture_output=True,text=True).stdout
    try: return pd.read_csv(io.StringIO(r))
    except Exception: return None
def one(r):
    g=q('https://gea.esac.esa.int/tap-server/tap/sync',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp,phot_variable_flag,classprob_dsc_combmod_quasar,classprob_dsc_combmod_star FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r.ra},{r.dec},{1/3600}))")
    w=q('https://irsa.ipac.caltech.edu/TAP/sync',f"SELECT designation,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w3sigmpro FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r.ra},{r.dec},{2/3600}))=1")
    d={'g':r.g}
    if g is None: d['gaia']='FAIL'
    elif len(g)==0: d['gaia']='none'
    else:
        x=g.iloc[0]; d.update(gaia='match',G=x.phot_g_mean_mag,plx=x.parallax,eplx=x.parallax_error,pmra=x.pmra,pmdec=x.pmdec,epm=np.hypot(x.pmra_error,x.pmdec_error),gvar=x.phot_variable_flag,pq=x.classprob_dsc_combmod_quasar,pstar=x.classprob_dsc_combmod_star)
    if w is None: d['wise']='FAIL'
    elif len(w)==0: d['wise']='none'
    else:
        x=w.iloc[0]; d.update(wise=x.designation,W1=x.w1mpro,W2=x.w2mpro,W3=x.w3mpro,W12=x.w1mpro-x.w2mpro)
    return d
with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,[r for _,r in O.iterrows()]))
X=O.merge(pd.DataFrame(R),on='g'); X.to_parquet(sys.argv[2])
X['pmsig']=np.hypot(X.get('pmra',np.nan),X.get('pmdec',np.nan))/X.get('epm',np.nan)
X['plxsig']=X.get('plx',np.nan)/X.get('eplx',np.nan)
print(X.gaia.value_counts().to_dict(), X.wise.apply(lambda s:'match' if s not in('none','FAIL') else s).value_counts().to_dict())
star=(X.gaia=='match')&((X.plxsig>3)|(X.pmsig>3))
print('Gaia-Stern (plx oder pm >3 sigma):',int(star.sum()))
cols=[c for c in ['g','ra','dec','amp','nep','pt','gaia','G','plxsig','pmsig','gvar','pq','W1','W12'] if c in X]
print(X[~star][cols].round(3).to_string())
