"""Recompute the field and group tests in this directory.
Python 3.11+ with NumPy, pandas and SciPy. No downloads or database connection.
Inputs are the archived group components, target data, and stars surviving the
non-motion cuts. The 16th system is a comparison only. IDs are strings.
Probabilities in the outputs are fractions. Runtime depends on BLAS threading.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[key]="1"
from pathlib import Path
from functools import lru_cache
import numpy as np
import pandas as pd
from scipy.special import expit,ndtri
from scipy.stats import qmc
BASE=Path(__file__).resolve().parent
VMAS=0.00474047
GAL=np.array([[-.054875560416,-.873437090235,-.483835015549],
              [ .494109427876,-.444829629960, .746982244497],
              [-.867666149019,-.198076373431, .455983776175]])
RHO=.0799
MODEL=[(.94,35,20,16,15,2600,300),(.06,67,38,35,46,3600,900)]
SOLAR=np.array([11.1,12.24,7.25])
R0,VC=8200.,232.8
DISK=MODEL
D2R=1/206264.806247

def basis(ra, dec):
    a, d = np.deg2rad(ra), np.deg2rad(dec)
    ca, sa, cd, sd = np.cos(a), np.sin(a), np.cos(d), np.sin(d)
    return (np.column_stack((ca*cd,sa*cd,sd)),
            np.column_stack((-sa,ca,np.zeros_like(a))),
            np.column_stack((-ca*sd,-sa*sd,cd)))

def separation(ra, dec, other_ra, other_dec):
    origin = basis(ra,dec)[0]
    other = basis(other_ra,other_dec)[0]
    return np.rad2deg(2*np.arcsin(np.clip(np.linalg.norm(origin-other,axis=1)/2,0,1)))*3600

def tangent_residual(g, distance, scale):
    tr,te,tn = basis(g.x,g.y)
    gr,ge,gn = basis(g.ra,g.dec)
    dot = lambda a,b: np.einsum("ij,ij->i",a,b)
    aa, ab, ba, bb = dot(te,ge),dot(te,gn),dot(tn,ge),dot(tn,gn)
    rv = g.radial_velocity.fillna(g.rv).fillna(0)
    err_rv = g.radial_velocity_error.where(g.radial_velocity.notna(),g.erv).fillna(50)
    ea,eb = dot(te,gr),dot(tn,gr)
    x = (aa*g.pmra + ab*g.pmdec + scale*rv*ea - g.pmra_target).to_numpy(float)
    y = (ba*g.pmra + bb*g.pmdec + scale*rv*eb - g.pmdec_target).to_numpy(float)
    a,b = g.pmra_error,g.pmdec_error
    cross = a*b*g.pmra_pmdec_corr.fillna(0).clip(-.99,.99)
    ta = g.epmra.where(g.epmra>0,25)
    tb = g.epmdec.where(g.epmdec>0,25)
    target_cross = ta*tb*g.pm_corr.fillna(0).clip(-.99,.99)
    var_rv = (scale*err_rv)**2
    any_gaia_pm = g.basis_pm.eq("Gaia DR4") | g.pm_origin.str.contains(r"(?<!no)Gaia",case=False,na=False)
    systematic = np.where(any_gaia_pm, .15, .7)**2
    ex = (aa*a)**2+(ab*b)**2+2*aa*ab*cross+ta**2+systematic+ea**2*var_rv
    ey = (ba*a)**2+(bb*b)**2+2*ba*bb*cross+tb**2+systematic+eb**2*var_rv
    cov = aa*ba*a**2 + ab*bb*b**2 + (aa*bb+ab*ba)*cross + target_cross + ea*eb*var_rv
    pm = np.hypot(x,y)
    unit_x = np.divide(x,pm,out=np.zeros_like(x),where=pm>0)
    unit_y = np.divide(y,pm,out=np.zeros_like(y),where=pm>0)
    sigma = np.sqrt(np.maximum(.01,unit_x**2*ex+unit_y**2*ey+2*unit_x*unit_y*cov))
    return pm,sigma

def search_radius(targets):
    near_plx = targets.plx + 2 * targets.eplx.fillna(0)
    near_plx = near_plx.where((targets.eplx > 0) & (targets.plx >= 5 * targets.eplx))
    angle = np.rad2deg(np.arctan(100000 * near_plx / 206264806.247)) * 3600
    return angle.fillna(300).clip(300,10800).to_numpy()

@lru_cache(None)
def nodes(n):
    x,w=np.polynomial.legendre.leggauss(n)
    return .5+.5*x,w/2

def projected(ra,dec):
    los,east,north=basis(np.asarray(ra),np.asarray(dec))
    return np.stack((east,north,los),axis=1)@GAL.T

def population(B,d,model,rotation=True,disp=1.):
    """Local velocity ellipsoid with solar reflex and optional differential rotation."""
    frac,su,sv,sw,lag,length,height=model
    x,y,z=(B[:,2,:]*d[:,None]).T
    r=np.hypot(R0-x,y)
    density=frac*np.exp((R0-r)/length-np.abs(z)/height)
    c=(R0-x)/r if rotation else np.ones_like(r)
    s=y/r if rotation else np.zeros_like(r)
    # Local U is inward and V follows rotation.
    radial=B[:,:,0]*c[:,None]-B[:,:,1]*s[:,None]
    az=B[:,:,0]*s[:,None]+B[:,:,1]*c[:,None]
    mean=(VC-lag)*az-B@(SOLAR+[0,VC,0])
    M=np.stack((radial*su,az*sv,B[:,:,2]*sw),axis=2)*disp
    return density,mean,M@M.swapaxes(1,2)

def polar_prob(mx,my,a,b,c,err,escape,cap,limit,nt=24,nr=4):
    """Residual (x,y) ~ N((mx,my),[[a,c],[c,b]]). Integrate selection and score."""
    out=np.zeros((len(a),2))
    det=a*b-c*c
    assert (det>0).all()
    r,w=nodes(nr)
    for t in (np.arange(nt)+.5)*(2*np.pi/nt):
        u,v=np.cos(t),np.sin(t)
        sig=np.sqrt(np.maximum(err[3],u*u*err[0]+2*u*v*err[2]+v*v*err[1]))
        full=escape+np.minimum(cap,.3+3.5*sig)
        radii=np.column_stack((full,np.minimum(full,limit)))
        q=(b*u*u+a*v*v-2*c*u*v)/det
        m=(u*(b*mx-c*my)+v*(a*my-c*mx))/det
        k=(b*mx**2+a*my**2-2*c*mx*my)/det
        for z,wt in zip(r,w):
            rad=radii*z
            out+=wt*z*radii**2*np.exp(np.minimum(0.,-.5*(rad**2*q[:,None]-2*rad*m[:,None]+k[:,None])))
    return out/(np.sqrt(det)[:,None]*nt)

def target_cov(t):
    ta=t.epmra.where(t.epmra>0,25).to_numpy(float)
    tb=t.epmdec.where(t.epmdec>0,25).to_numpy(float)
    tc=ta*tb*t.pm_corr.fillna(0).clip(-.99,.99).to_numpy(float)
    systematic=np.where(t.basis_pm.eq('Gaia DR4')|t.pm_origin.str.contains(r'(?<!no)Gaia',case=False,na=False),.15,.7)**2
    return ta**2+systematic,tb**2+systematic,tc

def continuous(w,n=36,ns=28,nt=16,rotation=True):
    """A complete idealized field in the original cone, using winner-like Gaia precision."""
    # Integrate d (pc) and projected separation s (au), in log s for close rank thresholds.
    # Exact element dV = 2 pi s ds dd / 206265^2.
    results=[]
    for start in range(0,len(w),16):
        v=w.iloc[start:start+16]
        t=(v.eplx>0)&(v.plx>=5*v.eplx)
        pe=v.parallax_error.to_numpy()
        half=3.5*np.sqrt(v.eplx.fillna(0).to_numpy()**2+pe**2+.05**2)
        p=v.plx.fillna(0).to_numpy()
        dt=v.dist.fillna(1).to_numpy()
        ed=np.maximum(.2*dt,v.edist.fillna(.25*v.dist).fillna(.2).to_numpy())
        # Bound the parallax window including at most 1 pc physical depth.
        lo=np.where(t,1000/np.maximum(.001,p+half)-1,dt/2).clip(.5)
        hi=np.where(t,1000/np.maximum(.001,p-half)+1,dt*2)
        hi=np.minimum(hi,1000/(5*pe))
        assert np.all(hi>lo)
        z,wz=nodes(n)
        # Integrate logarithmic distance to retain resolution for broad distance windows.
        span=np.log(hi/lo)
        D=lo[:,None]*np.exp(span[:,None]*z)
        wd=span[:,None]*D*wz
        rmax=np.maximum(search_radius(v),v.sep_arcsec.to_numpy())
        rmax=np.where(v.dataset.eq('GBMS follow-up'),np.maximum(rmax,330),rmax)
        smin=2*D/D2R*np.sin(D2R)
        smax=np.minimum(100000,2*D/D2R*np.sin(D2R*rmax[:,None]/2))
        a,wa=nodes(ns)
        ln=np.log(smax/smin)
        S=smin[:,:,None]*np.exp(ln[:,:,None]*a)
        volume=2*np.pi*D2R**2*wd[:,:,None]*ln[:,:,None]*wa*S**2
        d=np.broadcast_to(D[:,:,None],S.shape).ravel()
        s=S.ravel()
        depth=(3*s*D2R).clip(.05,1)
        idx=np.repeat(np.arange(len(v)),n*ns)
        trunc=np.abs(1000/d-p[idx])<=half[idx]+1000/d*depth/np.maximum(.5,d-depth)
        phot=np.abs(np.log(dt[idx]/d))<=2.2*np.hypot(ed[idx]/dt[idx],pe[idx]*d/1000)
        ok=np.where(t.to_numpy()[idx],trunc,phot)
        q=volume.ravel()*ok
        sc=d*VMAS
        theta=2*np.arcsin(s*D2R/(2*d))/D2R
        lim=v.score.to_numpy()[idx]/theta*sc
        U=projected(v.x,v.y)[idx]
        goal=v[['pmra_target','pmdec_target']].to_numpy()[idx]*sc[:,None]
        ta,tb,tc=target_cov(v)
        va=(v.pmra_error.to_numpy()[idx]*sc)**2
        vb=(v.pmdec_error.to_numpy()[idx]*sc)**2
        vc=np.sqrt(va*vb)*v.pmra_pmdec_corr.fillna(0).clip(-.99,.99).to_numpy()[idx]
        err=(ta[idx]*sc**2+va,tb[idx]*sc**2+vb,tc[idx]*sc**2+vc,.01*sc**2)
        lam=np.zeros((len(v),4))
        for model in MODEL:
            density,mean,c=population(U,d,model,rotation)
            prob=polar_prob(*(mean[:,:2]-goal).T,c[:,0,0]+va,c[:,1,1]+vb,c[:,0,1]+vc,
                            err,np.sqrt(4435.63/s.clip(15)),6.,lim,nt=nt,nr=3)
            vals=np.column_stack((prob*density[:,None],prob*model[0]))
            lam+=(RHO*q[:,None]*vals).reshape(len(v),n*ns,4).sum(axis=1)
        results.append(lam)
    return np.concatenate(results)

def kernel(n,mean,cov):
    # Factor 6D model into rho(XYZ) and a conditional Gaussian in UVW.
    x,v=mean[:3],mean[3:]
    S=cov[:3,:3]
    inv=np.linalg.inv(S)
    norm=n/np.sqrt((2*np.pi)**3*np.linalg.det(S))
    gain=cov[3:,:3]@inv
    V=cov[3:,3:]-gain@cov[:3,3:]
    np.linalg.cholesky(V)
    return x,v,inv,norm,gain,V

def gaia_err(h):
    a,b=h.pmra_error,h.pmdec_error
    corr=lambda v: float(v) if np.isfinite(v) else 0.
    c=a*b*corr(h.pmra_pmdec_corr)
    M=np.array([[a*a,c],[c,b*b]])
    k=np.array([a*corr(h.parallax_pmra_corr),b*corr(h.parallax_pmdec_corr)])
    return M,k

def conditional(r,h,T,group,errors,nt,nr):
    # Integrate over the true distance at fixed *measured* parallax. Change
    # variable to the standard normal parallax residual, including d^2 dd.
    B=projected([h.ra],[h.dec])[0]
    z,w=nodes(96)
    z=(z-.5)*14
    ok=(h.parallax-z*h.parallax_error)>1.0
    z,w=z[ok],w[ok]
    d=1000/(h.parallax-z*h.parallax_error)
    weights=w*np.exp(-.5*z*z)*d**4
    obs_d=1000/h.parallax
    scale=VMAS*obs_d
    s=2*obs_d*np.sin(D2R*h.theta/2)/D2R
    esc=np.sqrt(4435.63/max(15,s))
    limit=scale*r.score/h.theta
    P=T[:2]@B.T
    has=np.isfinite(h.radial_velocity)
    rv=h.radial_velocity if has else r.rv if np.isfinite(r.rv) else 0.
    err=h.radial_velocity_error if has else r.erv if np.isfinite(r.erv) else 50.
    M,k=gaia_err(h)
    PM=P[:,:2]
    E=PM@M@PM.T*scale**2+np.outer(P[:,2],P[:,2])*err**2
    errgate=(errors[0]*scale**2+E[0,0],errors[1]*scale**2+E[1,1],errors[2]*scale**2+E[0,1],.01*scale**2)
    field=0.
    for disk in DISK:
        density,m,C=population(np.broadcast_to(B,(len(d),3,3)),d,disk)
        if has:
            var=C[:,2,2]+err**2
            density*=np.exp(-.5*(rv-m[:,2])**2/var)/np.sqrt(2*np.pi*var)
        field+=RHO*(weights@density)
    total=match=0.
    for x,v,inv,norm,gain,V in group:
        dx=d[:,None]*B[2]-x
        prob=weights*norm*np.exp(-.5*np.sum(dx*(dx@inv),axis=1))
        m=(v+dx@gain.T)@B.T
        c=B@V@B.T
        if has:
            var=c[2,2]+err**2
            prob*=np.exp(-.5*(rv-m[:,2])**2/var)/np.sqrt(2*np.pi*var)
            m=m+(rv-m[:,2,None])*c[:,2]/var
            c=c-np.outer(c[:,2],c[:,2])/var
        if prob.sum()<field*1.e-14: continue
        fac=obs_d/d
        offset=scale*np.array([r.pmra_target,r.pmdec_target])-P[:,2]*rv
        mu=(fac[:,None]*m[:,:2]+scale*z[:,None]*k)@PM.T-offset
        cov=(fac**2)[:,None,None]*(PM@c[:2,:2]@PM.T)+scale**2*PM@(M-np.outer(k,k))@PM.T
        passed=polar_prob(*mu.T,cov[:,0,0],cov[:,1,1],cov[:,0,1],errgate,esc,6.,limit,nt=nt,nr=nr)[:,1]
        assert np.all(passed>=0) and np.max(passed)<1.0001
        total+=prob.sum()
        match+=prob@passed
    return total/field,match/field

def volume(r,T,group,errors,points,rmax):
    """Importance draw on actual cone, integrating 6D group and Gaia errors."""
    # Sample log angular separation and angle, then the exact Gaussian along
    # that ray. Jacobian for physical volume is d^2 sin(theta) dd dtheta dphi.
    logrange=np.log(rmax/2)
    theta=2*D2R*np.exp(logrange*points[:,0])
    phi=points[:,1]*2*np.pi
    los=(np.cos(theta)[:,None]*T[2]+np.sin(theta)[:,None]*(
        np.cos(phi)[:,None]*T[0]+np.sin(phi)[:,None]*T[1]))

    icrs=los@GAL
    B=projected(np.degrees(np.arctan2(icrs[:,1],icrs[:,0])),np.degrees(np.arcsin(icrs[:,2])))
    P=T[:2]@B.transpose(0,2,1)
    coord=ndtri(points[:,2:])
    M,k=gaia_err(r)
    dmu=coord[:,5:7]@np.linalg.cholesky(M-np.outer(k,k)).T+coord[:,4,None]*k
    rv=r.rv if np.isfinite(r.rv) else 0.
    erv=r.erv if np.isfinite(r.erv) else 50.
    target=np.array([r.pmra_target,r.pmdec_target])
    weight=2*np.pi*logrange*theta*np.sin(theta)
    trig=r.eplx>0 and r.plx>=5*r.eplx
    result=np.zeros(2)
    for x,v,inv,norm,gain,V in group:
        losprec=los@inv
        var=1/np.sum(losprec*los,axis=1)
        mid=var*(losprec@x)
        delta=los*mid[:,None]-x
        dens=norm*np.sqrt(2*np.pi*var)*np.exp(-.5*np.sum(delta*(delta@inv),axis=1))
        d=mid+np.sqrt(var)*coord[:,0]
        plx=1000/np.maximum(d,.01)+coord[:,4]*r.parallax_error
        obs_d=1000/np.maximum(plx,.001)
        s=2*obs_d*np.sin(theta/2)/D2R
        ok=(d>0)&(plx>=5*r.parallax_error)&(s<=100000)
        if trig:
            depth=np.clip(3*s*D2R,.05,1.)
            ok&=np.abs(plx-r.plx)<=plx*depth/np.maximum(.5,obs_d-depth)+3.5*np.sqrt(r.eplx**2+r.parallax_error**2+.05**2)
        else:
            ok&=(r.dist/obs_d>=.5)&(r.dist/obs_d<=2)&(np.abs(np.log(r.dist/obs_d))<=
                2.2*np.hypot(max(.2,r.edist/r.dist),r.parallax_error/plx.clip(.001)))
        if not ok.any():continue
        uvw=v+(d[:,None]*los-x)@gain.T+coord[:,1:4]@np.linalg.cholesky(V).T
        local=np.einsum('nij,nj->ni',B,uvw)
        pm=local[:,:2]/(VMAS*d[:,None])+dmu
        diff=np.einsum('nij,nj->ni',P[:,:,:2],pm)+rv*P[:,:,2]/(VMAS*obs_d[:,None])-target
        residual=np.linalg.norm(diff,axis=1)
        unit=diff/np.maximum(residual,1.e-30)[:,None]
        rot=np.einsum('ni,nij->nj',unit,P)
        sigma=np.sqrt(np.maximum(.01,errors[0]*unit[:,0]**2+errors[1]*unit[:,1]**2+
            2*errors[2]*unit[:,0]*unit[:,1]+np.sum(rot[:,:2]*(rot[:,:2]@M),axis=1)+(rot[:,2]*erv/(VMAS*obs_d))**2))
        ok&=(residual*VMAS*obs_d<=np.sqrt(4435.63/np.maximum(s,15))+np.minimum(6.,.3+3.5*sigma*VMAS*obs_d))
        passed=weight*dens*d**2*ok
        result+=[passed.mean(),(passed*(residual*theta/D2R<=r.score)).mean()]
    return result

def actual(w,g,rotation=True,disp=1.,nt=32,check=None):
    d=1000/g.parallax
    s=2*d/D2R*np.sin(g.theta*D2R/2)
    esc=np.sqrt(4435.63/s.clip(15))
    depth=(3*s*D2R).clip(.05,1)
    trig=(g.eplx>0)&(g.plx>=5*g.eplx)
    valid=~trig|((g.plx-g.parallax).abs()<=g.parallax*depth/(d-depth).clip(.5)+3.5*np.sqrt(g.eplx**2+g.parallax_error**2+.05**2))
    rvlim=np.maximum(esc,1.2)+3*np.hypot(g.erv.fillna(2),g.radial_velocity_error.fillna(2))
    valid&=g.rv.isna()|g.radial_velocity.isna()|((g.rv-g.radial_velocity).abs()<=rvlim)
    g=g.loc[valid].copy().reset_index(drop=True)
    d=d[valid].to_numpy()
    esc=esc[valid].to_numpy()
    cap=np.where((~trig[valid])&~(g.dist.to_numpy()>0),2.5,6.)
    B=projected(g.ra,g.dec)
    T=projected(g.x,g.y)
    trans=T[:,:2]@B.swapaxes(1,2)
    proj=trans[:,:,:2]
    scale=d*VMAS
    rv=g.radial_velocity.fillna(g.rv).fillna(0).to_numpy()
    rve=g.radial_velocity_error.where(g.radial_velocity.notna(),g.erv).fillna(50).to_numpy()
    # The search holds the observed target fixed. Its error enters the acceptance boundary.
    goal=scale[:,None]*g[['pmra_target','pmdec_target']].to_numpy()-trans[:,:,2]*rv[:,None]
    pmerr=np.zeros((len(g),2,2))
    pmerr[:,0,0]=(g.pmra_error*scale)**2
    pmerr[:,1,1]=(g.pmdec_error*scale)**2
    pmerr[:,0,1]=pmerr[:,1,0]=scale**2*g.pmra_error*g.pmdec_error*g.pmra_pmdec_corr.fillna(0).clip(-.99,.99)
    ec=proj@pmerr@proj.swapaxes(1,2)
    ta,tb,tc=target_cov(g)
    re=trans[:,:,2]*rve[:,None]
    err=(ta*scale**2+ec[:,0,0]+re[:,0]**2,tb*scale**2+ec[:,1,1]+re[:,1]**2,
         tc*scale**2+ec[:,0,1]+re[:,0]*re[:,1],.01*scale**2)
    score=g.seq.map(w.set_index('seq').score).fillna(np.inf).to_numpy()
    limit=scale*score/g.theta.to_numpy()
    p=[]
    components=[]
    logw=[]
    for model in MODEL:
        density,m,C=population(B,d,model,rotation,disp)
        has=g.radial_velocity.notna().to_numpy()
        var=C[:,2,2]+rve**2
        weight=np.where(has,-.5*(np.log(var)+(rv-m[:,2])**2/var),0.)+np.log(density)
        gain=C[:,:2,2]*(has/var)[:,None]
        mu=m[:,:2]+gain*(rv-m[:,2])[:,None]
        cov=C[:,:2,:2]-gain[:,:,None]*C[:,None,2,:2]
        mu=(proj@mu[:,:,None]).squeeze(-1)-goal
        cov=proj@cov@proj.swapaxes(1,2)+ec
        components.append((mu,cov))
        p.append(polar_prob(*mu.T,cov[:,0,0],cov[:,1,1],cov[:,0,1],err,esc,cap,limit,nt=nt))
        logw.append(weight)
    mix=expit(logw[0]-logw[1])[:,None]
    p=mix*p[0]+(1-mix)*p[1]
    assert np.isfinite(p).all() and ((p>=0)&(p<1)).all() and (p[:,1]<=p[:,0]+1e-10).all()
    g['p_pass']=p[:,0]
    g['p_better']=p[:,1]
    if check is not None:
        check(g,components,mix[:,0],err,esc,cap,limit)
    return g

def get_components(components,model,name):
    block=components[(components.group==name)&(components.model==model)]
    assert len(block)>0
    count=round(np.exp(block.iloc[0].ln_nobj))
    coords="xyzuvw"
    weights=block.coeff_amplitude.fillna(1.).to_numpy()
    out=[]
    for (_,r),w in zip(block.iterrows(),weights/weights.sum()):
        mean=np.array([r[k+'_cen'] for k in coords])
        C=np.array([[r[coords[min(i,j)]+coords[max(i,j)]+'_covar'] for i in range(6)] for j in range(6)])
        out.append(kernel((count-1)*w,mean,C))
    return count,out

def motion_noise(g,components,mix,err,esc,cap,limit):
    """Zero true differential motion, with fixed distances and measurement errors.

    This uses the velocity-error covariance from the search, independently
    of the field distributions and score gates. For a standard bivariate
    normal, direction u is uniform and squared radius is chi-square(2).
    After applying the covariance C, squared speed is radius² times u' C u.
    Integrate the resulting radial tail over direction.
    """
    a,b,c,_=err
    phi=np.arange(32768)*(2*np.pi/32768)
    x,y=np.cos(phi),np.sin(phi)
    def tail(i,v):
        variance=a[i]*x*x+b[i]*y*y+2*c[i]*x*y
        assert variance.min()>0
        return np.exp(-.5*v*v/variance).mean()
    g['noise_above_escape']=[tail(i,v) for i,v in enumerate(esc)]
    g['noise_at_least_observed']=[tail(i,v) for i,v in enumerate(g.dv)]

def noise_count(screen):
    """Combine independent Bernoulli probabilities only for the 15 candidates."""
    selected=screen[screen.status=='candidate']
    assert len(selected)==15
    count=int((selected.delta_v_km_s>selected.reference_escape_km_s).sum())
    pmf=np.array([1.])
    for p in selected.noise_above_escape:
        pmf=np.convolve(pmf,[1-p,p])
    np.testing.assert_allclose(pmf.sum(),1.)
    lo,hi=np.searchsorted(pmf.cumsum(),[.025,.975])
    print(f'Zero relative motion, fixed sample of {len(selected)}. '
          f'Expected {selected.noise_above_escape.sum():.4f} above reference, '
          f'central 95% range {lo}–{hi}, P(N >= {count}) = {pmf[count:].sum():.4%}.')

def run():
    t=pd.read_csv(BASE/'targets.csv',dtype={'source_id':str})
    s=pd.read_csv(BASE/'gaia.csv',dtype={'source_id':str})
    gaussians=pd.read_csv(BASE/'gaussians.csv')
    tests=pd.read_csv(BASE/'tests.csv')
    g=s.merge(t.drop(columns='source_id'),on='seq',validate='m:1')
    g['theta']=separation(g.x,g.y,g.ra,g.dec)
    g['sep_arcsec']=g.theta
    g['dpm'],g['edpm']=tangent_residual(g,1000/g.parallax,g.parallax/(1000*VMAS))
    g['dv']=g.dpm*VMAS*1000/g.parallax
    g['edv']=g.edpm*VMAS*1000/g.parallax
    g['esc']=np.sqrt(4435.63/np.maximum(15,2*(1000/g.parallax)*np.sin(D2R*g.theta/2)/D2R))
    g['score']=g.dpm*g.theta
    w=g[g.source_id==g.seq.map(t.set_index('seq').source_id)].copy()
    assert len(w)==16 and len(g)==35
    # Only the chosen system defines the score threshold.
    trials=actual(w,g,check=motion_noise)
    assert len(trials)==len(g)
    volume_field=continuous(w,n=144,ns=64,nt=32)[:,1]
    summary=[]
    tests_out=[]
    for k,(_,one) in enumerate(w.groupby('seq',sort=False)):
        r=next(one.itertuples())
        h=trials[trials.seq==r.seq]
        chosen=h[h.source_id==r.source_id]
        assert len(chosen)==1
        p=h.p_better.to_numpy()
        field=-np.expm1(np.log1p(-p).sum())
        disk=-np.expm1(-volume_field[k])
        top_g,top_v=field,disk
        err=[e[0] for e in target_cov(one)]
        T=projected([r.x],[r.y])[0]
        rmax=max(search_radius(one)[0],r.theta)
        tests1=tests[tests.seq==r.seq]
        for test in tests1.itertuples():
            count,models=get_components(gaussians,test.model,test.group)
            o,m=np.array([conditional(r,z,T,models,err,48,10) for z in h.itertuples()]).T
            # 12 independent scrambles. Higher resolution for cases with
            # group membership evidence or archived sensitivity tests.
            power=16 if len(tests1)>1 or r.ucd=='UHS DR3 460113354624' else 14
            vals=np.array([volume(r,T,models,err,qmc.Sobol(9,scramble=True,seed=25+i).random_base2(power),rmax)[1] for i in range(12)])
            lam=vals.mean()
            def prob(scale):
                return -np.expm1(np.log1p(-(p+scale*m)/(1+scale*o)).sum()),-np.expm1(-volume_field[k]-scale*lam)
            gc,vc=prob(1.)
            if test.model==25:
                top_g=max(top_g,gc)
                top_v=max(top_v,vc)
            tests_out.append(dict(ucd=r.ucd,status=r.status,group=test.group,model=test.model,n=count,gaia_mix=gc,disk_plus=vc,
               group_lambda=lam,numerical_se=vals.std(ddof=1)/np.sqrt(len(vals)),half_population=max(prob(.5)),twice_population=max(prob(2))))
        peak=max(top_g,top_v)
        print(r.ucd,'%.5f%%'%(100*peak),r.status,flush=True)
        assert (peak>=.005)==(r.status=='demoted')
        summary.append(dict(ucd=r.ucd,status=r.status,gaia_dr4=r.source_id,sep_arcsec=r.theta,delta_pm_mas_yr=r.dpm,
            delta_v_km_s=r.dv,directional_error_km_s=r.edv,reference_escape_km_s=r.esc,velocity_excess_sigma=(r.dv-r.esc)/r.edv,
            gaia_trials=len(h),gaia_field=field,volume_field=disk,gaia_with_groups=top_g,volume_with_groups=top_v,screen=peak,
            noise_above_escape=chosen.noise_above_escape.item(),noise_at_least_observed=chosen.noise_at_least_observed.item()))
    noise_count(pd.DataFrame(summary))
    for name,rows in [('screen',summary),('scenarios',tests_out)]:
        df=pd.DataFrame(rows)
        ref=BASE/(name+'.csv')
        if ref.exists():
            compare=pd.read_csv(ref,dtype={'gaia_dr4':str})
            assert df.ucd.tolist()==compare.ucd.tolist()
            for col in df.select_dtypes(include='number'):
                np.testing.assert_allclose(df[col],compare[col],atol=2e-7,rtol=1e-5,err_msg=col)
        df.to_csv(BASE/(name+'-rerun.csv'),index=False)
if __name__=='__main__':run()
