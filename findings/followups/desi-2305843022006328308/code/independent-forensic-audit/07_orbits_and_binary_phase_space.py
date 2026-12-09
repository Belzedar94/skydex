#!/usr/bin/env python3
"""Step 7: Voigt vs SB2 Balmer check, 3D Galactocentric Monte Carlo orbit traceback, and full 2D binary phase-space exclusion."""
import json
import math
import pathlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import curve_fit
from scipy.special import wofz
import astropy.coordinates as coord
import astropy.units as u

OUT_DIR = pathlib.Path(__file__).resolve().parent
C_KMS = 299792.458

# =========================================================================
# PART 1: Voigt profile vs 2-Gaussian check on Halpha and Hbeta
# =========================================================================
raw = json.loads((OUT_DIR / "sparcl_spectrum.json").read_text())
spec = [x for x in raw if isinstance(x, dict) and "wavelength" in x][0]
wave = np.array(spec["wavelength"], dtype=float)
flux = np.array(spec["flux"], dtype=float)
ivar = np.array(spec["ivar"], dtype=float)
mask = np.array(spec["mask"], dtype=int)

print("=== PART 1: SYMMETRIC VOIGT (STARK WINGS) vs 2-GAUSSIAN ON Halpha & Hbeta ===")
voigt_results = {}
for name, w0, hw in [("Halpha", 6564.614, 55.0), ("Hbeta", 4862.683, 45.0), ("Hgamma", 4341.684, 40.0)]:
    w_exp = w0 * (1.0 + 503.5 / C_KMS)
    m = (wave >= w_exp - hw) & (wave <= w_exp + hw) & (ivar > 0) & (mask == 0)
    w, f, s = wave[m], flux[m], 1.0 / np.sqrt(ivar[m])

    def voigt_abs(x, c0, c1, amp, mu, sigma, gamma):
        z = ((x - mu) + 1j * gamma) / (sigma * np.sqrt(2.0))
        v = np.real(wofz(z)) / np.real(wofz(1j * gamma / (sigma * np.sqrt(2.0))))
        return (c0 + c1 * (x - w_exp)) * (1.0 - amp * v)

    def gauss_abs(x, c0, c1, amp, mu, sigma):
        return (c0 + c1 * (x - w_exp)) * (1.0 - amp * np.exp(-0.5 * ((x - mu) / sigma)**2))

    pg, _ = curve_fit(gauss_abs, w, f, p0=[np.median(f), 0.0, 0.4, w_exp, 3.0], sigma=s, absolute_sigma=True,
                      bounds=([0, -5, 0.05, w_exp-10, 0.5], [1e4, 5, 1.0, w_exp+10, 20.0]))
    chi2_g = float(np.sum(((f - gauss_abs(w, *pg)) / s)**2))

    pv, pcov_v = curve_fit(voigt_abs, w, f, p0=[np.median(f), 0.0, 0.45, w_exp, 2.0, 2.5], sigma=s, absolute_sigma=True,
                           bounds=([0, -5, 0.05, w_exp-10, 0.3, 0.05], [1e4, 5, 1.0, w_exp+10, 15.0, 25.0]), maxfev=20000)
    perr_v = np.sqrt(np.diag(pcov_v))
    chi2_v = float(np.sum(((f - voigt_abs(w, *pv)) / s)**2))
    rv_v = (pv[3] / w0 - 1.0) * C_KMS
    rve_v = (perr_v[3] / w0) * C_KMS
    dof_v = len(w) - 6
    voigt_results[name] = {
        "rv_voigt": float(rv_v), "rv_err_voigt": float(rve_v),
        "chi2_gauss": chi2_g, "chi2_voigt": chi2_v, "dof_voigt": dof_v,
        "red_chi2_voigt": chi2_v / dof_v, "dchi2_voigt_over_gauss": chi2_g - chi2_v,
        "sigma_A": float(pv[4]), "gamma_A": float(pv[5]),
    }
    print(f"  {name:7s}: Voigt RV = {rv_v:+6.1f} +/- {rve_v:4.1f} km/s | chi2_1G = {chi2_g:6.1f} -> chi2_Voigt = {chi2_v:6.1f} (dChi2 = {chi2_g - chi2_v:+5.1f}, red_chi2 = {chi2_v/dof_v:.3f}, sig={pv[4]:.2f} A, gam={pv[5]:.2f} A)")

# =========================================================================
# PART 2: Independent 3D Galactocentric Kinematics & Orbit Integration
# =========================================================================
print("\n=== PART 2: 3D GALACTOCENTRIC KINEMATICS & ORBIT TRACEBACK ===")
RA = 180.19616921157305
DEC = 78.7947139278077
PMRA = -4.183890778735989
PMRA_ERR = 0.024055948480963707
PMDEC = 4.022276301311594
PMDEC_ERR = 0.02524200826883316
RV_OBS = 503.4933687824736
RV_ERR = 4.198509345538202

# Standard Galactocentric frame (GRAVITY 2018 / Eilers+2019 / Drimmel & Poggio 2018)
# R0 = 8.122 kpc, z_sun = 20.8 pc, v_sun = (12.9, 245.6, 7.78) km/s (Astropy v4.0 default!)
GC_FRAME = coord.Galactocentric()
print(f"  Astropy Galactocentric frame: R0={GC_FRAME.galcen_distance}, z_sun={GC_FRAME.z_sun}, v_sun={GC_FRAME.galcen_v_sun}")

# 3-component Milky Way potentials in (kpc, Myr, km/s)
# Conversion: 1 km/s = 0.001022712165 kpc/Myr; G = 4.30091e-6 kpc (km/s)^2 / M_sun
KMS_TO_KPC_MYR = 0.0010227121650537077
G_KPC = 4.30091727003628e-6  # kpc * (km/s)^2 / M_sun


class MWPotential:
    def __init__(self, name, M_d=6.5e10, a_d=3.0, b_d=0.28, M_b=1.0e10, c_b=0.6, M_200=1.0e12, c_h=12.0, H0=67.4):
        self.name = name
        self.M_d, self.a_d, self.b_d = M_d, a_d, b_d
        self.M_b, self.c_b = M_b, c_b
        self.M_200, self.c_h = M_200, c_h
        # rho_crit = 3 H0^2 / (8 pi G) in M_sun/kpc^3
        H_kpc = H0 / 1000.0  # km/s/kpc
        rho_crit = 3.0 * H_kpc**2 / (8.0 * np.pi * G_KPC)
        self.R_200 = (3.0 * M_200 / (4.0 * np.pi * 200.0 * rho_crit)) ** (1.0 / 3.0)
        self.R_s = self.R_200 / c_h
        self.M_s = M_200 / (np.log(1.0 + c_h) - c_h / (1.0 + c_h))

    def phi(self, x, y, z):
        """Gravitational potential in (km/s)^2 (phi -> 0 as r -> inf)."""
        R2 = x*x + y*y
        r = np.sqrt(R2 + z*z + 1e-12)
        # Miyamoto-Nagai disk
        phi_d = -G_KPC * self.M_d / np.sqrt(R2 + (self.a_d + np.sqrt(z*z + self.b_d**2))**2)
        # Hernquist bulge
        phi_b = -G_KPC * self.M_b / (r + self.c_b)
        # NFW halo
        phi_h = -G_KPC * self.M_s * np.log(1.0 + r / self.R_s) / r
        return phi_d + phi_b + phi_h

    def acc(self, x, y, z):
        """Acceleration in (km/s)^2 / kpc."""
        R2 = x*x + y*y
        r = np.sqrt(R2 + z*z + 1e-12)
        # Disk
        zb = np.sqrt(z*z + self.b_d**2)
        azb = self.a_d + zb
        denom_d = (R2 + azb**2) ** 1.5
        ad_xy = -G_KPC * self.M_d / denom_d
        ad_z = -G_KPC * self.M_d * azb / (denom_d * zb)
        # Bulge
        ab_r = -G_KPC * self.M_b / (r * (r + self.c_b)**2)
        # NFW halo
        u_r = r / self.R_s
        ah_r = -G_KPC * self.M_s * (np.log(1.0 + u_r) - u_r / (1.0 + u_r)) / (r**3)
        ax = (ad_xy + ab_r + ah_r) * x
        ay = (ad_xy + ab_r + ah_r) * y
        az = (ad_z + ab_r + ah_r) * z
        return ax, ay, az

    def v_esc(self, x, y, z):
        return float(np.sqrt(-2.0 * self.phi(x, y, z)))

    def v_circ(self, R):
        ax, _, _ = self.acc(R, 0.0, 0.0)
        return float(np.sqrt(-R * ax))


pot_fid = MWPotential("Fiducial (M200=1.0e12)", M_200=1.0e12, c_h=12.0)
pot_hvy = MWPotential("Heavy (M200=1.6e12)", M_200=1.6e12, c_h=11.0)
for p in (pot_fid, pot_hvy):
    print(f"  Potential {p.name}: R_200={p.R_200:.1f} kpc, R_s={p.R_s:.1f} kpc, V_circ(R0)={p.v_circ(8.122):.1f} km/s, v_esc(R0)={p.v_esc(8.122,0,0):.1f} km/s")


def sky_to_gc(d_kpc, rv_kms, pmra=PMRA, pmdec=PMDEC):
    sc = coord.SkyCoord(
        ra=RA * u.deg, dec=DEC * u.deg, distance=d_kpc * u.kpc,
        pm_ra_cosdec=pmra * u.mas / u.yr, pm_dec=pmdec * u.mas / u.yr,
        radial_velocity=rv_kms * u.km / u.s,
    )
    gc = sc.transform_to(GC_FRAME)
    pos = np.array([gc.x.to_value(u.kpc), gc.y.to_value(u.kpc), gc.z.to_value(u.kpc)])
    vel = np.array([gc.v_x.to_value(u.km / u.s), gc.v_y.to_value(u.km / u.s), gc.v_z.to_value(u.km / u.s)])
    return pos, vel


def integrate_back(pos0, vel0, pot, t_max_myr=200.0):
    """Integrate backward from t=0 to t=-t_max_myr; return trajectory & plane crossing."""
    # State y = [x, y, z (kpc), vx, vy, vz (km/s)]
    # dx/dt = v * KMS_TO_KPC_MYR; dv/dt = acc * KMS_TO_KPC_MYR (since acc is (km/s)^2/kpc -> km/s/Myr)
    def rhs(t, y):
        ax, ay, az = pot.acc(y[0], y[1], y[2])
        return [
            y[3] * KMS_TO_KPC_MYR, y[4] * KMS_TO_KPC_MYR, y[5] * KMS_TO_KPC_MYR,
            ax * KMS_TO_KPC_MYR, ay * KMS_TO_KPC_MYR, az * KMS_TO_KPC_MYR,
        ]

    sol = solve_ivp(rhs, (0.0, -t_max_myr), np.concatenate([pos0, vel0]),
                    method="DOP853", rtol=1e-10, atol=1e-10, dense_output=True)
    ts = np.linspace(0.0, -t_max_myr, 4001)
    ys = sol.sol(ts)
    xs, ys_c, zs = ys[0], ys[1], ys[2]
    vxs, vys, vzs = ys[3], ys[4], ys[5]
    rs = np.sqrt(xs**2 + ys_c**2 + zs**2)
    r_peri = float(np.min(rs))
    t_peri = float(ts[int(np.argmin(rs))])

    # Find first z=0 crossing
    z_cross = None
    for i in range(len(ts) - 1):
        if zs[i] * zs[i + 1] <= 0.0 and zs[i] != zs[i + 1]:
            frac = abs(zs[i]) / (abs(zs[i]) + abs(zs[i + 1]))
            t_c = ts[i] + frac * (ts[i + 1] - ts[i])
            st = sol.sol(t_c)
            R_c = float(np.hypot(st[0], st[1]))
            # Circular velocity of Milky Way disk at (x_c, y_c):
            # In Astropy Galactocentric (right-handed: Sun at x=-8.122, Galactic rotation is clockwise when viewed from +z, i.e., v_y > 0 at Sun x<0!)
            # Let's verify: at (x=-8.122, y=0), disk rotates toward +y -> e_rot = (-y/R, +x/R) has (-0, -1) wait:
            # At x=-8.122, y=0, +y is (0, +1) = (+y/R, -x/R)! Let's check: for (x=-8.122, y=0), (+y/R, -x/R) = (0, +1)! YES!
            vc = pot.v_circ(R_c)
            v_disk = np.array([st[1] / R_c, -st[0] / R_c, 0.0]) * vc
            v_star = st[3:6]
            v_ej = float(np.linalg.norm(v_star - v_disk))
            # Star azimuthal velocity in direction of Galactic rotation:
            v_phi_rot = float(v_star[0] * (st[1] / R_c) + v_star[1] * (-st[0] / R_c))
            z_cross = {
                "t_myr": float(-t_c), "x_kpc": float(st[0]), "y_kpc": float(st[1]),
                "R_kpc": R_c, "v_star_kms": float(np.linalg.norm(v_star)),
                "v_disk_kms": vc, "v_phi_rot_kms": v_phi_rot, "v_ej_rel_disk_kms": v_ej,
                "v_z_cross_kms": float(st[5]),
            }
            break

    # Past radiant (at t = -200 Myr, unit vector of -v_inf or position at -200 Myr)
    p_end = ys[0:3, -1]
    sc_end = coord.SkyCoord(x=p_end[0]*u.kpc, y=p_end[1]*u.kpc, z=p_end[2]*u.kpc, frame=GC_FRAME).galactic
    return {
        "r_now_kpc": float(np.linalg.norm(pos0)),
        "v_now_kms": float(np.linalg.norm(vel0)),
        "v_esc_fid": pot_fid.v_esc(*pos0),
        "v_esc_hvy": pot_hvy.v_esc(*pos0),
        "r_peri_kpc": r_peri,
        "t_peri_myr": float(-t_peri),
        "plane_crossing": z_cross,
        "past_l_deg": float(sc_end.l.deg),
        "past_b_deg": float(sc_end.b.deg),
    }


print("\n  Orbit grid across distance d = 4.4 to 11.1 kpc (at RV = +503.5 km/s):")
print(f"  {'d(kpc)':>6s} {'r_GC':>5s} {'v_GC':>6s} {'v_rad':>6s} {'v_phi':>6s} {'v_z':>6s} {'vescF':>6s} {'vescH':>6s} {'R_z0':>5s} {'t_z0':>5s} {'v_ej':>6s} {'r_per':>5s}")
orbit_grid = []
for d_kpc in [4.39, 5.5, 6.22, 6.34, 7.5, 9.0, 10.67, 11.11]:
    pos, vel = sky_to_gc(d_kpc, RV_OBS)
    tr = integrate_back(pos, vel, pot_fid)
    R_now = math.hypot(pos[0], pos[1])
    v_phi_now = float(vel[0] * (pos[1] / R_now) + vel[1] * (-pos[0] / R_now))
    v_rad_now = float(np.dot(pos, vel) / np.linalg.norm(pos))
    zc = tr["plane_crossing"]
    row = {
        "d_kpc": d_kpc, "r_now_kpc": tr["r_now_kpc"], "v_gc_kms": tr["v_now_kms"],
        "v_rad_kms": v_rad_now, "v_phi_rot_kms": v_phi_now, "v_z_kms": float(vel[2]),
        "v_esc_fid": tr["v_esc_fid"], "v_esc_hvy": tr["v_esc_hvy"],
        "R_z0_kpc": zc["R_kpc"] if zc else None, "t_z0_myr": zc["t_myr"] if zc else None,
        "v_ej_disk_kms": zc["v_ej_rel_disk_kms"] if zc else None,
        "r_peri_kpc": tr["r_peri_kpc"],
        "past_l_deg": tr["past_l_deg"], "past_b_deg": tr["past_b_deg"],
    }
    orbit_grid.append(row)
    print(f"  {d_kpc:6.2f} {tr['r_now_kpc']:5.2f} {tr['v_now_kms']:6.1f} {v_rad_now:+6.1f} {v_phi_now:+6.1f} {vel[2]:+6.1f} "
          f"{tr['v_esc_fid']:6.1f} {tr['v_esc_hvy']:6.1f} {zc['R_kpc']:5.2f} {zc['t_myr']:5.1f} {zc['v_ej_rel_disk_kms']:6.1f} {tr['r_peri_kpc']:5.2f}")

# Check LMC & M31 current positions vs trajectory!
# LMC: d=49.6 kpc, l=280.5, b=-32.9; M31: l=121.2, b=-21.6!
print(f"\n  Incoming trajectory direction at t=-200 Myr (d=6.34 kpc): l={orbit_grid[3]['past_l_deg']:.1f} deg, b={orbit_grid[3]['past_b_deg']:.1f} deg")
print(f"  (Compare: LMC is at l~280, b~-33; M31 is at l=121.2, b=-21.6 — wait: coming FROM south Galactic hemisphere b < 0!)")

# CRITICAL PROPER MOTION & v_sys KINEMATIC DIAGNOSTIC!
print("\n=== PART 2B: WHAT DOES GAIA DR4 PROPER MOTION ALONE SAY? (v_sys SCAN!) ===")
print("  If this star were a BOUND binary, what is its 3D Galactocentric velocity (v_R, v_phi, v_z, v_GC) as a function of v_sys?")
vsys_scan = []
for d_kpc in [6.34, 10.67]:
    print(f"\n  --- At d = {d_kpc:.2f} kpc (v_esc_fid={pot_fid.v_esc(*sky_to_gc(d_kpc, 0)[0]):.1f}, v_esc_hvy={pot_hvy.v_esc(*sky_to_gc(d_kpc, 0)[0]):.1f} km/s) ---")
    for vsys in [-100, 0, +100, +200, +250, +300, +350, +400, +503.5]:
        pos, vel = sky_to_gc(d_kpc, vsys)
        R_now = math.hypot(pos[0], pos[1])
        v_R_cyl = float((pos[0]*vel[0] + pos[1]*vel[1]) / R_now)
        v_phi = float((pos[1]*vel[0] - pos[0]*vel[1]) / R_now)
        v_gc = float(np.linalg.norm(vel))
        v_esc_f = pot_fid.v_esc(*pos)
        v_esc_h = pot_hvy.v_esc(*pos)
        dv_req = RV_OBS - vsys
        vsys_scan.append({"d_kpc": d_kpc, "v_sys": vsys, "dv_req": dv_req, "v_R": v_R_cyl, "v_phi": v_phi, "v_z": float(vel[2]), "v_gc": v_gc})
        tag = "UNBOUND-BOTH" if v_gc > v_esc_h else ("UNBOUND-FID" if v_gc > v_esc_f else "BOUND")
        print(f"    v_sys={vsys:+6.1f} (needs |dv|={dv_req:5.1f}): v_R={v_R_cyl:+6.1f}, v_phi={v_phi:+6.1f}, v_z={vel[2]:+6.1f} -> v_GC={v_gc:5.1f} km/s [{tag}]")

# Compute exact v_sys where v_GC = v_esc (both fiducial and heavy) at d=6.34 and d=10.67 kpc
for d_kpc in [6.34, 10.67]:
    pos0, _ = sky_to_gc(d_kpc, 0.0)
    vef = pot_fid.v_esc(*pos0)
    veh = pot_hvy.v_esc(*pos0)
    vs_grid = np.linspace(-200, 550, 7501)
    vgcs = np.array([np.linalg.norm(sky_to_gc(d_kpc, v)[1]) for v in vs_grid])
    vcrit_f = float(vs_grid[np.argmin(np.abs(vgcs - vef))])
    vcrit_h = float(vs_grid[np.argmin(np.abs(vgcs - veh))])
    print(f"  Critical bound v_sys at d={d_kpc:.2f} kpc: fiducial <= {vcrit_f:+.1f} km/s (needs K >= {RV_OBS-vcrit_f:.1f}), heavy <= {vcrit_h:+.1f} km/s (needs K >= {RV_OBS-vcrit_h:.1f})")

# Monte Carlo over distance uncertainty (d ~ LogNormal centered on 6.34 kpc, 5.1-7.9 kpc) + PM + RV
rng = np.random.default_rng(12345)
N_MC = 2000
d_mc = np.exp(rng.normal(np.log(6.34), 0.22, N_MC))
d_mc = np.clip(d_mc, 3.0, 14.0)
pmra_mc = rng.normal(PMRA, PMRA_ERR, N_MC)
pmdec_mc = rng.normal(PMDEC, PMDEC_ERR, N_MC)
rv_mc = rng.normal(RV_OBS, RV_ERR, N_MC)
vgc_mc = np.zeros(N_MC)
vesc_f_mc = np.zeros(N_MC)
vesc_h_mc = np.zeros(N_MC)
for i in range(N_MC):
    p, v = sky_to_gc(d_mc[i], rv_mc[i], pmra_mc[i], pmdec_mc[i])
    vgc_mc[i] = np.linalg.norm(v)
    vesc_f_mc[i] = pot_fid.v_esc(*p)
    vesc_h_mc[i] = pot_hvy.v_esc(*p)
print(f"\n  Monte Carlo (N={N_MC}, d=6.34 +25/-20% kpc, assuming v_sys=RV_obs):")
print(f"    v_GC = {np.median(vgc_mc):.1f} [{np.percentile(vgc_mc,16):.1f}, {np.percentile(vgc_mc,84):.1f}] km/s")
print(f"    P(unbound, fiducial 1.0e12 Msun) = {np.mean(vgc_mc > vesc_f_mc)*100:.2f}%")
print(f"    P(unbound, heavy 1.6e12 Msun)    = {np.mean(vgc_mc > vesc_h_mc)*100:.2f}%")

# =========================================================================
# PART 3: FULL 2D BINARY IMPOSTOR PHASE-SPACE MAP (P vs M_2)
# =========================================================================
print("\n=== PART 3: FULL 2D COMPACT-BINARY IMPOSTOR PHASE-SPACE ANALYSIS ===")
# Physics constants
G_SI = 6.67430e-11
MSUN = 1.98847e30
RSUN = 6.957e8
AU_M = 1.495978707e11
DAY_S = 86400.0


def eggleton_rl(q):
    """R_L1 / a where q = M_1 / M_2 (Eggleton 1983)."""
    q13 = q ** (1.0 / 3.0)
    q23 = q13 * q13
    return 0.49 * q23 / (0.6 * q23 + np.log(1.0 + q13))


def analyze_binary_grid(M1_msun, R1_rsun, d_kpc, dv_req_kms, ecc=0.0, ellip_limit_mag=0.0055):
    """
    Scan (P, M2) grid to find EVERY allowed dark-companion binary capable of producing |dv| >= dv_req_kms
    while surviving:
      1. Edge-on (or inclined) K_max >= dv_req_kms (with eccentricity boost 1/(1-e^2)^0.5 * (1+e) at periapsis!)
      2. Primary inside its Roche lobe at periapsis: R1 <= R_L1(a*(1-e), M1/M2)
      3. Ellipsoidal semi-amplitude <= ellip_limit_mag (Morris 1985: dM = 1.30 * (M2/M1) * (R1/a)^3 * sin^2 i)
      4. Gaia DR4 astrometric constraint: RUWE=1.0073 across 740 obs, 5.5 yr baseline (sigma_AL ~ 0.80 mas -> alpha_1 < 0.35 mas for P < 2000 d)
      5. In-exposure smearing: |dv/dt| * 511.6 s < 60 km/s (actually at RV extremum dv/dt = 0, so smearing doesn't rule out exact extremum!)
    """
    Ps = np.geomspace(0.08, 2000.0, 400)
    M2s = np.geomspace(0.5, 40.0, 200)
    # Note: maximum radial velocity offset from systemic velocity in an eccentric orbit (omega=0, nu=0, edge-on):
    # v_max = K * (1 + e) where K = (2 pi G / P)^(1/3) * M2 / (M1+M2)^(2/3) / sqrt(1 - e^2)
    # So v_max_edge = (2 pi G / P)^(1/3) * M2 / (M1+M2)^(2/3) * sqrt((1+e)/(1-e))
    # For circular (e=0): v_max_edge = K_edge.
    survivors = []
    for M2 in [1.4, 2.0, 3.0, 5.0, 10.0, 20.0]:
        P_min_rl = None
        P_min_ellip = None
        P_max_rv = None
        P_max_astro = None
        for P in Ps:
            P_s = P * DAY_S
            a_m = (G_SI * (M1_msun + M2) * MSUN * (P_s / (2.0 * np.pi))**2) ** (1.0 / 3.0)
            a_rsun = a_m / RSUN
            a_au = a_m / AU_M
            # Max RV offset at sin(i)=1
            K_edge_kms = ((2.0 * np.pi * G_SI / P_s) ** (1.0 / 3.0)
                          * (M2 * MSUN) / (((M1_msun + M2) * MSUN) ** (2.0 / 3.0))
                          / np.sqrt(1.0 - ecc**2)) / 1000.0
            vmax_edge = K_edge_kms * (1.0 + ecc)
            if vmax_edge < dv_req_kms:
                continue
            sin_i_min = dv_req_kms / vmax_edge  # minimum sin(i) needed to achieve dv_req!
            # Roche lobe at periapsis a*(1-e)
            rl_rsun = a_rsun * (1.0 - ecc) * eggleton_rl(M1_msun / M2)
            rl_ok = (R1_rsun <= rl_rsun)
            # Ellipsoidal semi-amplitude (Morris 1985, F5 star u=0.55, g=0.32 -> coeff=1.30)
            # At minimum required sin(i) (most favorable inclination to hide ellipsoidal variability!):
            ellip_mag = 1.30 * (M2 / M1_msun) * ((R1_rsun / a_rsun) ** 3) * (sin_i_min ** 2)
            ellip_ok = (ellip_mag <= ellip_limit_mag)
            # Gaia DR4 astrometric semimajor axis of visible F star (dark companion):
            a1_au = a_au * (M2 / (M1_msun + M2))
            alpha1_mas = a1_au / d_kpc
            # For P <= 2000 d (Gaia DR4 baseline = 2010 d), 3-sigma excess in chi2_AL (N=740, sig_AL~0.8 mas) -> alpha1 > ~0.35 mas
            astro_ok = (alpha1_mas < 0.35)
            if rl_ok and P_min_rl is None:
                P_min_rl = P
            if rl_ok and ellip_ok and P_min_ellip is None:
                P_min_ellip = P
            if vmax_edge >= dv_req_kms:
                P_max_rv = P
            if rl_ok and ellip_ok and astro_ok:
                P_max_astro = P
        survivors.append({
            "M2_Msun": float(M2),
            "P_min_RL_d": round(float(P_min_rl), 3) if P_min_rl else None,
            "P_min_ellip_d": round(float(P_min_ellip), 3) if P_min_ellip else None,
            "P_max_RV_d": round(float(P_max_rv), 3) if P_max_rv else None,
            "P_max_surviving_d": round(float(P_max_astro), 3) if P_max_astro else None,
            "window_open": bool(P_min_ellip is not None and P_max_astro is not None and P_min_ellip <= P_max_astro),
        })
    return survivors


binary_cases = {}
for case_name, M1, R1, d_kpc, dv_req, ecc in [
    ("Typical halo star (v_sys=0 -> dv>=503 km/s), d=6.34 kpc, e=0", 1.25, 1.51, 6.34, 503.5, 0.0),
    ("Fast prograde halo (v_sys=+150 -> dv>=353 km/s), d=6.34 kpc, e=0", 1.25, 1.51, 6.34, 353.5, 0.0),
    ("Max bound fiducial (v_sys=+293 -> dv>=210 km/s), d=6.34 kpc, e=0", 1.25, 1.51, 6.34, 210.4, 0.0),
    ("Max bound heavy halo (v_sys=+380 -> dv>=123 km/s), d=6.34 kpc, e=0", 1.25, 1.51, 6.34, 123.3, 0.0),
    ("Subgiant Gaia d=10.67 kpc max bound fiducial (v_sys=+188 -> dv>=316), e=0", 1.45, 2.66, 10.67, 315.8, 0.0),
    ("Subgiant Gaia d=10.67 kpc max bound heavy (v_sys=+293 -> dv>=211), e=0", 1.45, 2.66, 10.67, 210.7, 0.0),
    ("Eccentric e=0.5, max bound fiducial (dv>=210 km/s), d=6.34 kpc", 1.25, 1.51, 6.34, 210.4, 0.5),
    ("Eccentric e=0.5, typical halo (v_sys=0 -> dv>=503 km/s), d=6.34 kpc", 1.25, 1.51, 6.34, 503.5, 0.5),
]:
    res = analyze_binary_grid(M1, R1, d_kpc, dv_req, ecc=ecc)
    binary_cases[case_name] = res
    print(f"\n  Case: {case_name}")
    for r in res:
        if r["window_open"]:
            print(f"    M2={r['M2_Msun']:4.1f} Msun: SURVIVING WINDOW P = [{r['P_min_ellip_d']:6.2f}, {r['P_max_surviving_d']:6.2f}] d (RL_min={r['P_min_RL_d']}, RV_max={r['P_max_RV_d']})")
        else:
            print(f"    M2={r['M2_Msun']:4.1f} Msun: RULED OUT (RL_min={r['P_min_RL_d']}, ellip_min={r['P_min_ellip_d']}, RV_max={r['P_max_RV_d']})")

out = {
    "voigt_balmer": voigt_results,
    "orbit_grid": orbit_grid,
    "vsys_scan": vsys_scan,
    "mc_unbound_fid_pct": float(np.mean(vgc_mc > vesc_f_mc) * 100),
    "mc_unbound_hvy_pct": float(np.mean(vgc_mc > vesc_h_mc) * 100),
    "mc_vgc_quantiles": [float(np.percentile(vgc_mc, q)) for q in (16, 50, 84)],
    "binary_phase_space": binary_cases,
}
(OUT_DIR / "07_orbits_binary_audit.json").write_text(json.dumps(out, indent=2))
print("\nSaved 07_orbits_binary_audit.json")
