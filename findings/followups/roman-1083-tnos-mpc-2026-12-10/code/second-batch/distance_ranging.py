"""Distance ranging for the PBR objects: does the 13.8 h arc from L2 separate the Centaur branch (~8 au)
from the Kuiper-belt branch (~35-68 au)?

Two complementary approaches:
1. Circular-ecliptic-prograde rate model (as in the rpinho dataset card): predicted apparent ecliptic-longitude
   rate vs heliocentric distance, giving r_inner and r_outer for the observed rate.
2. Full ranging fit (Bernstein & Khushalani style, short arc): for each trial topocentric distance D0 the object
   moves on a straight line plus solar gravity (5 free parameters: alpha0, delta0, 3D velocity), positions are
   computed from the exact observer positions (Earth barycentre from astropy + Roman geocentric vector from the
   ADES rows) with light-time. chi2(D0) shows whether the curvature imprinted by the observer's motion
   (~1/D0) picks one branch.
Usage: python3 distance_ranging.py [extra_dir ...]
Reads every *_ades.psv in this folder and in the extra folders (e.g. the parent entry's code folder, which holds
the first ADES file of PBR281/PBR352/PBR500), merges files by trkSub and prints chi2 at the inner (~8 au) and outer
(~35-45 au) circular-orbit solutions. Needs numpy, scipy, astropy (builtin ephemeris, no network)."""
import glob, os, numpy as np, pandas as pd
from scipy.optimize import least_squares
from astropy.time import Time
from astropy.coordinates import get_body_barycentric_posvel, solar_system_ephemeris
import astropy.units as u

import sys
HERE = os.path.dirname(os.path.abspath(__file__))
DIRS = [HERE] + sys.argv[1:]
AU = 1.495978707e8          # km
C_AU_D = 173.144632674      # au/day
GM_SUN = 2.9591220828559115e-4  # au^3/day^2
OBJS = ['PBR166', 'PBR281', 'PBR352', 'PBR500', 'PBR603', 'PBR327', 'PBR312']
solar_system_ephemeris.set('builtin')


def read_ades(trk):
    rows = []
    files = []
    for dd in DIRS:
        files += glob.glob(os.path.join(dd, f'{trk}_ades.psv')) + glob.glob(os.path.join(dd, f'{trk}_additional_ades.psv'))
    for f in sorted(set(files)):
        lines = [l for l in open(f) if not l.startswith(('#', '!'))]
        hdr = [h.strip() for h in lines[0].split('|')]
        for l in lines[1:]:
            v = [x.strip() for x in l.split('|')]
            if len(v) == len(hdr):
                rows.append(dict(zip(hdr, v)))
    d = pd.DataFrame(rows)
    for c in ['pos1', 'pos2', 'pos3', 'ra', 'dec', 'rmsRA', 'rmsDec']:
        d[c] = d[c].astype(float)
    d['remarks'] = d.get('remarks', '')
    return d.sort_values('obsTime').reset_index(drop=True)


def observer_and_sun(d):
    t = Time(list(d.obsTime.str.rstrip('Z')), format='isot', scale='utc')
    tdb = t.tdb.jd
    e, _ = get_body_barycentric_posvel('earth', t)
    s, _ = get_body_barycentric_posvel('sun', t)
    E = e.xyz.to(u.au).value.T
    S = s.xyz.to(u.au).value.T
    G = d[['pos1', 'pos2', 'pos3']].values / AU      # geocentric ICRF, km -> au
    return tdb, E + G, S


def unit(a, b):
    a, b = np.radians(a), np.radians(b)
    return np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])


def model_radec(p, D0, tdb, R, S, t0):
    a0, d0, vx, vy, vz = p
    X0 = R[0] + D0 * unit(a0, d0)                    # barycentric position at t0 (emission ~ t0 - D0/c)
    V = np.array([vx, vy, vz])
    r0 = X0 - S[0]
    acc = -GM_SUN * r0 / np.linalg.norm(r0) ** 3      # solar gravity, constant over the arc
    out = []
    for k in range(len(tdb)):
        tau = tdb[k] - t0
        lt = D0 / C_AU_D
        for _ in range(3):                          # light time iteration
            dtk = tau - (lt - D0 / C_AU_D)
            X = X0 + V * dtk + 0.5 * acc * dtk ** 2
            rho = X - R[k]
            lt = np.linalg.norm(rho) / C_AU_D
        x, y, z = rho / np.linalg.norm(rho)
        out.append((np.degrees(np.arctan2(y, x)) % 360, np.degrees(np.arcsin(z))))
    return np.array(out)


def fit_at(D0, d, tdb, R, S):
    """chi2 at trial distance D0, minimised over the transverse velocity (free) and over the line-of-sight
    velocity on a grid restricted to bound heliocentric orbits (the short arc does not constrain it)."""
    t0 = tdb[0]
    ra, de = d.ra.values, d.dec.values
    sig = np.c_[d.rmsRA.values, d.rmsDec.values]
    dt = (tdb[-1] - tdb[0])
    w_ra = np.radians((ra[-1] - ra[0]) * np.cos(np.radians(de[0])) / dt)
    w_de = np.radians((de[-1] - de[0]) / dt)
    u0 = unit(ra[0], de[0])
    ea = np.array([-np.sin(np.radians(ra[0])), np.cos(np.radians(ra[0])), 0.0])
    ed = np.cross(u0, ea)
    Rv = (R[-1] - R[0]) / dt
    Rv_perp = Rv - np.dot(Rv, u0) * u0
    Vt0 = Rv_perp + D0 * (w_ra * ea + w_de * ed)
    X0 = R[0] + D0 * u0
    r = np.linalg.norm(X0 - S[0]); vesc = np.sqrt(2 * GM_SUN / r)
    best = (np.inf, r, np.nan, np.nan)
    for frac in np.linspace(-0.95, 0.95, 13):
        c = frac * vesc
        def resid(p):
            a0, d0_, va, vb = p
            V = va * ea + vb * ed + c * u0
            m = model_radec([a0, d0_, *V], D0, tdb, R, S, t0)
            dra = ((ra - m[:, 0] + 180) % 360 - 180) * np.cos(np.radians(de)) * 3600 / sig[:, 0]
            dde = (de - m[:, 1]) * 3600 / sig[:, 1]
            return np.r_[dra, dde]
        p0 = [ra[0], de[0], np.dot(Vt0, ea), np.dot(Vt0, ed)]
        sol = least_squares(resid, p0, x_scale=[1e-5, 1e-5, 1e-4, 1e-4], method='lm', max_nfev=3000)
        va, vb = sol.x[2], sol.x[3]
        vtot = np.sqrt(va ** 2 + vb ** 2 + c ** 2)
        if vtot >= vesc:
            continue
        c2 = np.sum(sol.fun ** 2)
        if c2 < best[0]:
            best = (c2, r, vtot / vesc, c)
    return best


def circular_rate(D_grid_r, u_obj, R0, Rv, S0):
    """apparent rate (arcsec/h) of a circular, prograde, ecliptic orbit at heliocentric distance r along u_obj."""
    # solve for the object's position along the line of sight with |X - S| = r
    out = []
    for r in D_grid_r:
        # |R0 + D u - S0| = r  -> quadratic in D
        b = 2 * np.dot(u_obj, R0 - S0); c = np.dot(R0 - S0, R0 - S0) - r ** 2
        disc = b * b - 4 * c
        if disc < 0:
            out.append(np.nan); continue
        D = (-b + np.sqrt(disc)) / 2
        X = R0 + D * u_obj
        rv = X - S0
        # circular velocity in the ecliptic plane (prograde): ecliptic pole in ICRF
        k = np.array([0, -0.39777715593, 0.91748206207])
        vdir = np.cross(k, rv); vdir /= np.linalg.norm(vdir)
        V = np.sqrt(GM_SUN / np.linalg.norm(rv)) * vdir
        rel = V - Rv
        perp = rel - np.dot(rel, u_obj) * u_obj
        out.append(np.degrees(np.linalg.norm(perp) / D) * 3600 / 24)   # arcsec/h
    return np.array(out)


rows = []
D_grid = np.r_[np.arange(3, 20, 0.5), np.arange(20, 160, 2.0)]
for trk in OBJS:
    d = read_ades(trk) if any(glob.glob(os.path.join(dd, f'{trk}_*ades.psv')) for dd in DIRS) else None
    if d is None or len(d) == 0:
        continue
    tdb, R, S = observer_and_sun(d)
    u_obj = unit(d.ra.iloc[0], d.dec.iloc[0]); Rv = (R[-1] - R[0]) / (tdb[-1] - tdb[0])
    dt_h = (tdb[-1] - tdb[0]) * 24
    rate = np.hypot((d.ra.iloc[-1] - d.ra.iloc[0]) * np.cos(np.radians(d.dec.iloc[0])), d.dec.iloc[-1] - d.dec.iloc[0]) * 3600 / dt_h
    r_grid = np.arange(1.5, 200, 0.05); cr = circular_rate(r_grid, u_obj, R[0], Rv, S[0])
    sols = [float(r_grid[i]) for i in np.where(np.diff(np.sign(cr - rate)) != 0)[0]]
    chi = np.array([(D, *fit_at(D, d, tdb, R, S)[:2]) for D in D_grid])
    def D_of(r):
        b = 2 * np.dot(u_obj, R[0] - S[0]); c = np.dot(R[0] - S[0], R[0] - S[0]) - r * r
        return (-b + np.sqrt(b * b - 4 * c)) / 2
    at = lambda D: chi[np.argmin(abs(chi[:, 0] - D)), 1]
    ok = chi[chi[:, 1] < np.nanmin(chi[:, 1]) + 4][:, 0]
    r_in, r_out = sols[1], sols[2]
    rows.append(dict(trkSub=trk, n_pos=len(d), arc_h=round(dt_h, 2), rate_arcsec_h=round(rate, 3),
                     r_inner_au=round(r_in, 1), r_outer_au=round(r_out, 1),
                     chi2_inner=round(at(D_of(r_in)), 1), chi2_outer=round(at(D_of(r_out)), 1),
                     dof=2 * len(d) - 5, D_allowed_au=f"{ok.min():.0f}-{ok.max():.0f}"))
print(pd.DataFrame(rows).to_string(index=False))
