/*
 * hybrid_symplectic.c
 *
 * High-speed, publication-grade Outer Solar System Hybrid Symplectic Integrator (Sun+inner + J, S, U, N)
 *
 * Method:
 *   - Macro-step: Democratic Heliocentric 2nd-order symplectic (Duncan, Levison & Lee 1998;
 *     Chambers 1999 MERCURY) with exact universal-variable Kepler drift (Stumpff Horner
 *     evaluation + single-division Halley refinement, strict IEEE-754 double precision).
 *   - Close-encounter / inner-perihelion handover: whenever any test particle passes within
 *     R_crit of any giant planet (max(4.5 R_Hill, 3.0 AU)) or within 4.5 AU of the Sun,
 *     that particle + the 5 massive bodies are re-integrated across [t, t+h] in exact
 *     barycentric Cartesian coordinates using adaptive 5th-order Dormand-Prince RK45
 *     (DOPRI5, rtol = 1e-12, atol = 1e-13).
 *
 * Units: AU, day, M_sun (exact JPL DE440/DE441 GM constants in AU^3/day^2).
 *
 * Ephemeris requirement (2026-12-11 fix after Wolk & Shapley audits):
 *   Initial planetary barycentric states in <input.bin> MUST come from JPL DE440/DE441
 *   (e.g., live JPL Horizons DE441), NEVER from Astropy's builtin ERFA plan94 ephemeris
 *   (which shifts Neptune's semi-major axis by -0.1075 AU / 11.75 m/s and creates spurious
 *   present-day 1:-1 co-orbital libration). Startup prints initial barycentric a_U and a_N
 *   and flags non-DE441 Neptune semi-major axes (< 30.02 AU or > 30.12 AU).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define NP 5

/* Exact JPL DE440/DE441 GMs (AU^3/day^2): Sun+inner (Merc+Ven+EMB+Mars), J, S, U, N */
static const double GMS[NP] = {
    2.9591220828411951e-4 + 4.9125001948893182e-11 + 7.2434523326441187e-10
        + (8.8876924467071022e-10 + 1.0931894624024351e-11) + 9.5495488297258119e-11,
    2.8253458252257917e-7,
    8.4597059933762903e-8,
    1.2920265649682399e-8,
    1.5243573478851939e-8
};

/* Close-encounter trigger radii (AU): max(4.5 * R_Hill, 3.0 AU) for giant planets */
static const double R_CRIT[NP]   = { 4.5, 3.0, 3.0, 3.0, 4.0 };
/* Broad-phase screening radius (R_CRIT + max 1-step relative motion for dt <= 200 d) */
static const double R_SCREEN[NP] = { 9.5, 9.0, 8.0, 7.5, 8.5 };
/* Physical collision radii (AU) */
static const double R_COLL[NP]   = { 0.05, 0.00048, 0.00040, 0.00017, 0.00017 };
static const double R_EJECT      = 10000.0; /* AU */

/* Stumpff functions C2(z) and C3(z): machine-precision Horner for |z| < 0.25 */
static inline void stumpff(double z, double *c2, double *c3) {
    if (fabs(z) < 0.25) {
        *c2 = 0.5 + z * (-1.0/24.0 + z * (1.0/720.0 + z * (-1.0/40320.0
              + z * (1.0/3628800.0 + z * (-1.0/479001600.0 + z * (1.0/87178291200.0))))));
        *c3 = 1.0/6.0 + z * (-1.0/120.0 + z * (1.0/5040.0 + z * (-1.0/362880.0
              + z * (1.0/39916800.0 + z * (-1.0/6227020800.0 + z * (1.0/1307674368000.0))))));
    } else if (z > 0.0) {
        double sq = sqrt(z);
        *c2 = (1.0 - cos(sq)) / z;
        *c3 = (sq - sin(sq)) / (z * sq);
    } else {
        double sq = sqrt(-z);
        *c2 = (cosh(sq) - 1.0) / (-z);
        *c3 = (sinh(sq) - sq) / ((-z) * sq);
    }
}

/* Exact universal-variable Kepler drift with single-division Halley refinement */
static inline int kepler_drift(double *rxp, double *ryp, double *rzp,
                               double *vxp, double *vyp, double *vzp,
                               double dt, double inv_mu, double sqrt_mu, double inv_sqrt_mu) {
    double rx = *rxp, ry = *ryp, rz = *rzp;
    double vx = *vxp, vy = *vyp, vz = *vzp;
    double r0_2 = rx*rx + ry*ry + rz*rz;
    if (r0_2 < 1e-24) return -1;
    double inv_r0 = 1.0 / sqrt(r0_2);
    double r0 = r0_2 * inv_r0;
    double v2 = vx*vx + vy*vy + vz*vz;
    double u = rx*vx + ry*vy + rz*vz;
    double u_smu = u * inv_sqrt_mu;
    double alpha = 2.0 * inv_r0 - v2 * inv_mu;
    double one_m_r0a = 1.0 - r0 * alpha;
    double smu_dt = sqrt_mu * dt;

    double s;
    double s0 = smu_dt * inv_r0;
    if (fabs(s0) < 0.5) {
        s = s0 * (1.0 - 0.5 * u * dt * inv_r0 * inv_r0);
    } else if (alpha > 1e-12) {
        s = smu_dt * alpha;
    } else if (alpha < -1e-12) {
        double a = 1.0 / alpha;
        double sgn = (dt >= 0.0) ? 1.0 : -1.0;
        double arg = (-2.0 * alpha * dt / inv_mu) / (u + sgn * sqrt(-a / inv_mu) * one_m_r0a);
        s = (arg > 1.0) ? (sgn * sqrt(-a) * log(arg)) : s0;
    } else {
        s = s0;
    }

    double c2 = 0.5, c3 = 1.0/6.0, z = 0.0, r_new = r0;
    int ok = 0;
    for (int it = 0; it < 14; it++) {
        double s2 = s * s;
        z = alpha * s2;
        stumpff(z, &c2, &c3);
        double omzc2 = 1.0 - z * c2;
        double omzc3 = 1.0 - z * c3;
        double s3 = s2 * s;
        r_new = r0 * omzc2 + u_smu * s * omzc3 + s2 * c2;
        double f = r0 * s * omzc3 + u_smu * s2 * c2 + s3 * c3 - smu_dt;
        if (fabs(f) <= 1e-14 * (fabs(smu_dt) + r0 * fabs(s))) { ok = 1; break; }
        double fp = r_new;
        double fpp = one_m_r0a * s * omzc3 + u_smu * omzc2;
        /* Single-division Halley step */
        double denom = fp * fp - 0.5 * f * fpp;
        double ds = (fabs(denom) > 1e-30) ? (-f * fp / denom) : (-f / fp);
        s += ds;
        if (fabs(ds) <= 1e-14 * (1.0 + fabs(s))) {
            s2 = s * s;
            z = alpha * s2;
            stumpff(z, &c2, &c3);
            r_new = r0 * (1.0 - z * c2) + u_smu * s * (1.0 - z * c3) + s2 * c2;
            ok = 1;
            break;
        }
    }
    if (!ok || r_new < 1e-12) return -1;

    double s2 = s * s;
    double s3 = s2 * s;
    double inv_rnew = 1.0 / r_new;
    double f_g = 1.0 - s2 * c2 * inv_r0;
    double g_g = dt - s3 * c3 * inv_sqrt_mu;
    double fdot = (sqrt_mu * inv_rnew * inv_r0) * s * (z * c3 - 1.0);
    double gdot = 1.0 - s2 * c2 * inv_rnew;

    *rxp = f_g * rx + g_g * vx;
    *ryp = f_g * ry + g_g * vy;
    *rzp = f_g * rz + g_g * vz;
    *vxp = fdot * rx + gdot * vx;
    *vyp = fdot * ry + gdot * vy;
    *vzp = fdot * rz + gdot * vz;
    return 0;
}

static void compute_EL(const double pb[NP][3], const double vb[NP][3], double *E_out, double L_out[3]) {
    double T = 0.0, U = 0.0;
    L_out[0] = L_out[1] = L_out[2] = 0.0;
    for (int i = 0; i < NP; i++) {
        double v2 = vb[i][0]*vb[i][0] + vb[i][1]*vb[i][1] + vb[i][2]*vb[i][2];
        T += 0.5 * GMS[i] * v2;
        L_out[0] += GMS[i] * (pb[i][1]*vb[i][2] - pb[i][2]*vb[i][1]);
        L_out[1] += GMS[i] * (pb[i][2]*vb[i][0] - pb[i][0]*vb[i][2]);
        L_out[2] += GMS[i] * (pb[i][0]*vb[i][1] - pb[i][1]*vb[i][0]);
        for (int j = i + 1; j < NP; j++) {
            double dx = pb[j][0] - pb[i][0], dy = pb[j][1] - pb[i][1], dz = pb[j][2] - pb[i][2];
            U -= GMS[i] * GMS[j] / sqrt(dx*dx + dy*dy + dz*dz);
        }
    }
    *E_out = T + U;
}

static inline void deriv_5p1(const double y[36], double dy[36]) {
    for (int i = 0; i < 15; i++) dy[i] = y[15 + i];
    for (int i = 0; i < 3; i++) dy[30 + i] = y[33 + i];
    for (int i = 0; i < NP; i++) {
        double ax = 0.0, ay = 0.0, az = 0.0;
        double xi = y[3*i], yi = y[3*i+1], zi = y[3*i+2];
        for (int j = 0; j < NP; j++) {
            if (i == j) continue;
            double dx = y[3*j] - xi, dy_ = y[3*j+1] - yi, dz = y[3*j+2] - zi;
            double r2 = dx*dx + dy_*dy_ + dz*dz;
            double inv3 = GMS[j] / (r2 * sqrt(r2));
            ax += inv3 * dx; ay += inv3 * dy_; az += inv3 * dz;
        }
        dy[15 + 3*i] = ax; dy[15 + 3*i + 1] = ay; dy[15 + 3*i + 2] = az;
    }
    double tx = y[30], ty = y[31], tz = y[32];
    double ax = 0.0, ay = 0.0, az = 0.0;
    for (int j = 0; j < NP; j++) {
        double dx = y[3*j] - tx, dy_ = y[3*j+1] - ty, dz = y[3*j+2] - tz;
        double r2 = dx*dx + dy_*dy_ + dz*dz;
        double inv3 = GMS[j] / (r2 * sqrt(r2));
        ax += inv3 * dx; ay += inv3 * dy_; az += inv3 * dz;
    }
    dy[33] = ax; dy[34] = ay; dy[35] = az;
}

static int dopri5_encounter(
    const double pb0[NP][3], const double vb0[NP][3],
    double r_tp[3], double v_tp[3], double dt_total,
    double dmin2_out[NP], int *coll_body
) {
    double y[36];
    for (int i = 0; i < NP; i++) {
        for (int d = 0; d < 3; d++) { y[3*i + d] = pb0[i][d]; y[15 + 3*i + d] = vb0[i][d]; }
    }
    for (int d = 0; d < 3; d++) { y[30 + d] = r_tp[d]; y[33 + d] = v_tp[d]; }

    static const double a21 = 1.0/5.0;
    static const double a31 = 3.0/40.0, a32 = 9.0/40.0;
    static const double a41 = 44.0/45.0, a42 = -56.0/15.0, a43 = 32.0/9.0;
    static const double a51 = 19372.0/6561.0, a52 = -25360.0/2187.0, a53 = 64448.0/6561.0, a54 = -212.0/729.0;
    static const double a61 = 9017.0/3168.0, a62 = -355.0/33.0, a63 = 46732.0/5247.0, a64 = 49.0/176.0, a65 = -5103.0/18656.0;
    static const double b1 = 35.0/384.0, b3 = 500.0/1113.0, b4 = 125.0/192.0, b5 = -2187.0/6784.0, b6 = 11.0/84.0;
    static const double e1 = 71.0/57600.0, e3 = -71.0/16695.0, e4 = 71.0/1920.0, e5 = -17253.0/339200.0, e6 = 22.0/525.0, e7 = -1.0/40.0;

    double k1[36], k2[36], k3[36], k4[36], k5[36], k6[36], k7[36], yt[36], yn[36];
    double sgn = (dt_total >= 0.0) ? 1.0 : -1.0;
    double t_rem = fabs(dt_total);
    double h_abs = fmin(t_rem, 5.0);
    double rtol = 1e-12, atol = 1e-13;

    deriv_5p1(y, k1);
    int steps = 0;
    while (t_rem > 1e-12 && steps < 500000) {
        if (h_abs > t_rem) h_abs = t_rem;
        double h = sgn * h_abs;
        for (int i = 0; i < 36; i++) yt[i] = y[i] + h * a21 * k1[i];
        deriv_5p1(yt, k2);
        for (int i = 0; i < 36; i++) yt[i] = y[i] + h * (a31*k1[i] + a32*k2[i]);
        deriv_5p1(yt, k3);
        for (int i = 0; i < 36; i++) yt[i] = y[i] + h * (a41*k1[i] + a42*k2[i] + a43*k3[i]);
        deriv_5p1(yt, k4);
        for (int i = 0; i < 36; i++) yt[i] = y[i] + h * (a51*k1[i] + a52*k2[i] + a53*k3[i] + a54*k4[i]);
        deriv_5p1(yt, k5);
        for (int i = 0; i < 36; i++) yt[i] = y[i] + h * (a61*k1[i] + a62*k2[i] + a63*k3[i] + a64*k4[i] + a65*k5[i]);
        deriv_5p1(yt, k6);
        for (int i = 0; i < 36; i++) yn[i] = y[i] + h * (b1*k1[i] + b3*k3[i] + b4*k4[i] + b5*k5[i] + b6*k6[i]);
        deriv_5p1(yn, k7);

        double err2 = 0.0;
        for (int i = 0; i < 36; i++) {
            double er = h * (e1*k1[i] + e3*k3[i] + e4*k4[i] + e5*k5[i] + e6*k6[i] + e7*k7[i]);
            double sc = atol + rtol * fmax(fabs(y[i]), fabs(yn[i]));
            double ratio = er / sc;
            err2 += ratio * ratio;
        }
        double err = sqrt(err2 / 36.0);
        if (err <= 1.0 || h_abs <= 1e-6) {
            memcpy(y, yn, sizeof(y));
            memcpy(k1, k7, sizeof(k1));
            t_rem -= h_abs;
            steps++;
            for (int j = 0; j < NP; j++) {
                double dx = y[30] - y[3*j], dy_ = y[31] - y[3*j+1], dz = y[32] - y[3*j+2];
                double d2 = dx*dx + dy_*dy_ + dz*dz;
                if (d2 < dmin2_out[j]) dmin2_out[j] = d2;
                if (d2 < R_COLL[j]*R_COLL[j]) {
                    *coll_body = j;
                    for (int dd = 0; dd < 3; dd++) { r_tp[dd] = y[30+dd]; v_tp[dd] = y[33+dd]; }
                    return 1;
                }
            }
            double fac = (err > 1e-16) ? 0.9 * pow(err, -0.2) : 5.0;
            if (fac > 5.0) fac = 5.0;
            if (fac < 0.2) fac = 0.2;
            h_abs *= fac;
        } else {
            double fac = 0.9 * pow(err, -0.25);
            if (fac < 0.1) fac = 0.1;
            if (fac > 0.5) fac = 0.5;
            h_abs *= fac;
        }
    }
    for (int d = 0; d < 3; d++) { r_tp[d] = y[30 + d]; v_tp[d] = y[33 + d]; }
    return 0;
}

static inline double seg_min_dist2(double ax0, double ay0, double az0,
                                   double ax1, double ay1, double az1,
                                   const double b0[3], const double b1[3]) {
    double r0x = ax0 - b0[0], r0y = ay0 - b0[1], r0z = az0 - b0[2];
    double drx = (ax1 - b1[0]) - r0x;
    double dry = (ay1 - b1[1]) - r0y;
    double drz = (az1 - b1[2]) - r0z;
    double dr2 = drx*drx + dry*dry + drz*drz;
    double tau = 0.0;
    if (dr2 > 1e-24) {
        tau = -(r0x*drx + r0y*dry + r0z*drz) / dr2;
        if (tau < 0.0) tau = 0.0;
        else if (tau > 1.0) tau = 1.0;
    }
    double px = r0x + tau * drx, py = r0y + tau * dry, pz = r0z + tau * drz;
    return px*px + py*py + pz*pz;
}

static inline void bary_to_dh_planets(const double pb[NP][3], const double vb[NP][3], double Q[NP][3], double V[NP][3]) {
    for (int d = 0; d < 3; d++) { Q[0][d] = 0.0; V[0][d] = vb[0][d]; }
    for (int i = 1; i < NP; i++) {
        for (int d = 0; d < 3; d++) { Q[i][d] = pb[i][d] - pb[0][d]; V[i][d] = vb[i][d]; }
    }
}

static inline void dh_to_bary_planets(const double Q[NP][3], const double V[NP][3],
                                      double inv_mutot, double inv_gm0,
                                      double pb[NP][3], double vb[NP][3]) {
    double sum_mQ[3] = {0.0, 0.0, 0.0}, sum_mV[3] = {0.0, 0.0, 0.0};
    for (int i = 1; i < NP; i++) {
        for (int d = 0; d < 3; d++) { sum_mQ[d] += GMS[i] * Q[i][d]; sum_mV[d] += GMS[i] * V[i][d]; }
    }
    for (int d = 0; d < 3; d++) { pb[0][d] = -sum_mQ[d] * inv_mutot; vb[0][d] = -sum_mV[d] * inv_gm0; }
    for (int i = 1; i < NP; i++) {
        for (int d = 0; d < 3; d++) { pb[i][d] = pb[0][d] + Q[i][d]; vb[i][d] = V[i][d]; }
    }
}

static inline void dh_interaction_acc_soa(
    const double Q[NP][3], double ap[NP][3],
    const double * restrict Qtx, const double * restrict Qty, const double * restrict Qtz,
    double * restrict atx, double * restrict aty, double * restrict atz,
    const int * restrict alive, int ntp
) {
    for (int i = 1; i < NP; i++) ap[i][0] = ap[i][1] = ap[i][2] = 0.0;
    for (int i = 1; i < NP; i++) {
        for (int j = i + 1; j < NP; j++) {
            double dx = Q[j][0] - Q[i][0], dy = Q[j][1] - Q[i][1], dz = Q[j][2] - Q[i][2];
            double r2 = dx*dx + dy*dy + dz*dz;
            double inv3 = 1.0 / (r2 * sqrt(r2));
            double fi = GMS[j] * inv3, fj = GMS[i] * inv3;
            ap[i][0] += fi * dx; ap[i][1] += fi * dy; ap[i][2] += fi * dz;
            ap[j][0] -= fj * dx; ap[j][1] -= fj * dy; ap[j][2] -= fj * dz;
        }
    }
    const double q1x = Q[1][0], q1y = Q[1][1], q1z = Q[1][2], gm1 = GMS[1];
    const double q2x = Q[2][0], q2y = Q[2][1], q2z = Q[2][2], gm2 = GMS[2];
    const double q3x = Q[3][0], q3y = Q[3][1], q3z = Q[3][2], gm3 = GMS[3];
    const double q4x = Q[4][0], q4y = Q[4][1], q4z = Q[4][2], gm4 = GMS[4];

    for (int k = 0; k < ntp; k++) {
        if (!alive[k]) { atx[k]=aty[k]=atz[k]=0.0; continue; }
        double tx = Qtx[k], ty = Qty[k], tz = Qtz[k];
        double dx1 = q1x - tx, dy1 = q1y - ty, dz1 = q1z - tz;
        double r2_1 = dx1*dx1 + dy1*dy1 + dz1*dz1;
        double f1 = gm1 / (r2_1 * sqrt(r2_1));

        double dx2 = q2x - tx, dy2 = q2y - ty, dz2 = q2z - tz;
        double r2_2 = dx2*dx2 + dy2*dy2 + dz2*dz2;
        double f2 = gm2 / (r2_2 * sqrt(r2_2));

        double dx3 = q3x - tx, dy3 = q3y - ty, dz3 = q3z - tz;
        double r2_3 = dx3*dx3 + dy3*dy3 + dz3*dz3;
        double f3 = gm3 / (r2_3 * sqrt(r2_3));

        double dx4 = q4x - tx, dy4 = q4y - ty, dz4 = q4z - tz;
        double r2_4 = dx4*dx4 + dy4*dy4 + dz4*dz4;
        double f4 = gm4 / (r2_4 * sqrt(r2_4));

        double m = (double)alive[k];
        atx[k] = m * (f1*dx1 + f2*dx2 + f3*dx3 + f4*dx4);
        aty[k] = m * (f1*dy1 + f2*dy2 + f3*dy3 + f4*dy4);
        atz[k] = m * (f1*dz1 + f2*dz2 + f3*dz3 + f4*dz4);
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Usage: %s <input.bin> <output.bin>\n", argv[0]); return 1; }
    FILE *fi = fopen(argv[1], "rb"); if (!fi) { perror("fopen input"); return 1; }
    FILE *fo = fopen(argv[2], "wb"); if (!fo) { perror("fopen output"); return 1; }

    int32_t ntp, nsteps, rec_every;
    double dt;
    if (fread(&ntp, 4, 1, fi) != 1 || fread(&nsteps, 4, 1, fi) != 1 ||
        fread(&rec_every, 4, 1, fi) != 1 || fread(&dt, 8, 1, fi) != 1) {
        fprintf(stderr, "Error reading header\n"); return 1;
    }
    double pb[NP][3], vb[NP][3];
    if (fread(pb, 8, NP*3, fi) != NP*3 || fread(vb, 8, NP*3, fi) != NP*3) {
        fprintf(stderr, "Error reading planets\n"); return 1;
    }
    double *tp = calloc((size_t)3 * ntp, 8);
    double *vt = calloc((size_t)3 * ntp, 8);
    if (fread(tp, 8, (size_t)3*ntp, fi) != (size_t)3*ntp ||
        fread(vt, 8, (size_t)3*ntp, fi) != (size_t)3*ntp) {
        fprintf(stderr, "Error reading test particles\n"); return 1;
    }
    fclose(fi);

    double mu_tot = 0.0;
    for (int i = 0; i < NP; i++) mu_tot += GMS[i];
    double inv_mutot = 1.0 / mu_tot;
    double inv_gm0 = 1.0 / GMS[0];
    double sqrt_gm0 = sqrt(GMS[0]);
    double inv_sqrt_gm0 = 1.0 / sqrt_gm0;
    double gms_over_gm0[NP];
    for (int i = 0; i < NP; i++) gms_over_gm0[i] = GMS[i] * inv_gm0;

    /* Enforce exact zero barycenter */
    double rcm[3] = {0,0,0}, vcm[3] = {0,0,0};
    for (int i = 0; i < NP; i++) {
        for (int d = 0; d < 3; d++) { rcm[d] += GMS[i]*pb[i][d]*inv_mutot; vcm[d] += GMS[i]*vb[i][d]*inv_mutot; }
    }
    for (int i = 0; i < NP; i++) for (int d = 0; d < 3; d++) { pb[i][d] -= rcm[d]; vb[i][d] -= vcm[d]; }
    for (int k = 0; k < ntp; k++) for (int d = 0; d < 3; d++) { tp[3*k+d] -= rcm[d]; vt[3*k+d] -= vcm[d]; }

    /* Verify initial barycentric semi-major axes of Uranus & Neptune (DE441 guard) */
    double rU = sqrt(pb[3][0]*pb[3][0] + pb[3][1]*pb[3][1] + pb[3][2]*pb[3][2]);
    double vU2 = vb[3][0]*vb[3][0] + vb[3][1]*vb[3][1] + vb[3][2]*vb[3][2];
    double aU_init = 1.0 / (2.0 / rU - vU2 / mu_tot);
    double rN = sqrt(pb[4][0]*pb[4][0] + pb[4][1]*pb[4][1] + pb[4][2]*pb[4][2]);
    double vN2 = vb[4][0]*vb[4][0] + vb[4][1]*vb[4][1] + vb[4][2]*vb[4][2];
    double aN_init = 1.0 / (2.0 / rN - vN2 / mu_tot);
    if (aN_init < 30.02 || aN_init > 30.12) {
        fprintf(stderr, "WARNING: Initial Neptune a_bary=%.5f AU (a_U=%.5f AU) outside DE441 range [30.02, 30.12] AU! Check for plan94 ephemeris error.\n",
                aN_init, aU_init);
    } else {
        fprintf(stderr, "INIT_DE441_OK: a_U=%.5f AU a_N=%.5f AU\n", aU_init, aN_init);
    }

    double E0, L0[3];
    compute_EL(pb, vb, &E0, L0);
    double L0_mag = sqrt(L0[0]*L0[0] + L0[1]*L0[1] + L0[2]*L0[2]);
    double max_dE_rel = 0.0, max_dL_rel = 0.0;

    double Q[NP][3], V[NP][3], Q_prev[NP][3], V_prev[NP][3], ap[NP][3];
    bary_to_dh_planets(pb, vb, Q, V);

    double *Qtx = malloc(8 * (size_t)ntp), *Qty = malloc(8 * (size_t)ntp), *Qtz = malloc(8 * (size_t)ntp);
    double *Vtx = malloc(8 * (size_t)ntp), *Vty = malloc(8 * (size_t)ntp), *Vtz = malloc(8 * (size_t)ntp);
    double *atx = malloc(8 * (size_t)ntp), *aty = malloc(8 * (size_t)ntp), *atz = malloc(8 * (size_t)ntp);
    double *Qtx_p = malloc(8 * (size_t)ntp), *Qty_p = malloc(8 * (size_t)ntp), *Qtz_p = malloc(8 * (size_t)ntp);
    double *Vtx_p = malloc(8 * (size_t)ntp), *Vty_p = malloc(8 * (size_t)ntp), *Vtz_p = malloc(8 * (size_t)ntp);
    int *alive = malloc(sizeof(int) * (size_t)ntp);
    int *need_dopri = malloc(sizeof(int) * (size_t)ntp);
    int *status = calloc((size_t)ntp, sizeof(int));
    double *t_end = calloc((size_t)ntp, 8);
    double *dmin2_all = malloc(8 * (size_t)ntp * NP);
    uint64_t enc_count = 0;

    for (int k = 0; k < ntp; k++) {
        alive[k] = 1;
        Qtx[k] = tp[3*k]   - pb[0][0]; Qty[k] = tp[3*k+1] - pb[0][1]; Qtz[k] = tp[3*k+2] - pb[0][2];
        Vtx[k] = vt[3*k];              Vty[k] = vt[3*k+1];            Vtz[k] = vt[3*k+2];
        for (int j = 0; j < NP; j++) dmin2_all[k*NP + j] = 1e18;
    }

    double R_CRIT2[NP], R_SCREEN2[NP];
    for (int j = 0; j < NP; j++) { R_CRIT2[j] = R_CRIT[j]*R_CRIT[j]; R_SCREEN2[j] = R_SCREEN[j]*R_SCREEN[j]; }
    double R_EJECT2 = R_EJECT * R_EJECT;
    double half_dt = 0.5 * dt;

    int32_t n_rec = (nsteps / rec_every) + 1;
    fwrite(&ntp, 4, 1, fo);
    fwrite(&n_rec, 4, 1, fo);

    dh_interaction_acc_soa(Q, ap, Qtx, Qty, Qtz, atx, aty, atz, alive, ntp);

    for (int st = 0; st <= nsteps; st++) {
        if (st % rec_every == 0) {
            dh_to_bary_planets(Q, V, inv_mutot, inv_gm0, pb, vb);
            for (int k = 0; k < ntp; k++) {
                if (alive[k]) {
                    tp[3*k]   = pb[0][0] + Qtx[k]; tp[3*k+1] = pb[0][1] + Qty[k]; tp[3*k+2] = pb[0][2] + Qtz[k];
                    vt[3*k]   = Vtx[k];            vt[3*k+1] = Vty[k];            vt[3*k+2] = Vtz[k];
                    for (int j = 0; j < NP; j++) {
                        double dx = Qtx[k] - Q[j][0], dy = Qty[k] - Q[j][1], dz = Qtz[k] - Q[j][2];
                        double d2 = dx*dx + dy*dy + dz*dz;
                        if (d2 < dmin2_all[k*NP + j]) dmin2_all[k*NP + j] = d2;
                    }
                }
            }
            double E_cur, L_cur[3];
            compute_EL(pb, vb, &E_cur, L_cur);
            double dE_rel = fabs((E_cur - E0) / E0);
            double dLx = L_cur[0] - L0[0], dLy = L_cur[1] - L0[1], dLz = L_cur[2] - L0[2];
            double dL_rel = sqrt(dLx*dLx + dLy*dLy + dLz*dLz) / L0_mag;
            if (dE_rel > max_dE_rel) max_dE_rel = dE_rel;
            if (dL_rel > max_dL_rel) max_dL_rel = dL_rel;

            double tmyr = (double)st * dt / 365.25e6;
            fwrite(&tmyr, 8, 1, fo);
            fwrite(pb, 8, NP*3, fo);
            fwrite(vb, 8, NP*3, fo);
            fwrite(tp, 8, (size_t)3*ntp, fo);
            fwrite(vt, 8, (size_t)3*ntp, fo);
            fwrite(alive, sizeof(int), (size_t)ntp, fo);
        }
        if (st == nsteps) break;

        memcpy(Q_prev, Q, sizeof(Q));
        memcpy(V_prev, V, sizeof(V));
        memcpy(Qtx_p, Qtx, 8*(size_t)ntp); memcpy(Qty_p, Qty, 8*(size_t)ntp); memcpy(Qtz_p, Qtz, 8*(size_t)ntp);
        memcpy(Vtx_p, Vtx, 8*(size_t)ntp); memcpy(Vty_p, Vty, 8*(size_t)ntp); memcpy(Vtz_p, Vtz, 8*(size_t)ntp);

        /* 1. Half Kick H_int */
        for (int i = 1; i < NP; i++) {
            V[i][0] += half_dt * ap[i][0]; V[i][1] += half_dt * ap[i][1]; V[i][2] += half_dt * ap[i][2];
        }
        for (int k = 0; k < ntp; k++) {
            Vtx[k] += half_dt * atx[k]; Vty[k] += half_dt * aty[k]; Vtz[k] += half_dt * atz[k];
        }

        /* 2. Half Sun Drift H_Sun */
        double vsx = 0.0, vsy = 0.0, vsz = 0.0;
        for (int i = 1; i < NP; i++) {
            vsx += gms_over_gm0[i] * V[i][0]; vsy += gms_over_gm0[i] * V[i][1]; vsz += gms_over_gm0[i] * V[i][2];
        }
        double dsx = half_dt * vsx, dsy = half_dt * vsy, dsz = half_dt * vsz;
        for (int i = 1; i < NP; i++) { Q[i][0] += dsx; Q[i][1] += dsy; Q[i][2] += dsz; }
        for (int k = 0; k < ntp; k++) {
            if (!alive[k]) continue;
            Qtx[k] += dsx; Qty[k] += dsy; Qtz[k] += dsz;
        }

        /* 3. Full Exact Kepler Drift H_Kepler */
        for (int i = 1; i < NP; i++) {
            kepler_drift(&Q[i][0], &Q[i][1], &Q[i][2], &V[i][0], &V[i][1], &V[i][2], dt, inv_gm0, sqrt_gm0, inv_sqrt_gm0);
        }
        int any_handover = 0;
        for (int k = 0; k < ntp; k++) {
            need_dopri[k] = 0;
            if (!alive[k]) continue;
            if (kepler_drift(&Qtx[k], &Qty[k], &Qtz[k], &Vtx[k], &Vty[k], &Vtz[k], dt, inv_gm0, sqrt_gm0, inv_sqrt_gm0) != 0) {
                need_dopri[k] = 1;
                any_handover = 1;
            }
        }

        /* 4. Half Sun Drift H_Sun */
        vsx = vsy = vsz = 0.0;
        for (int i = 1; i < NP; i++) {
            vsx += gms_over_gm0[i] * V[i][0]; vsy += gms_over_gm0[i] * V[i][1]; vsz += gms_over_gm0[i] * V[i][2];
        }
        dsx = half_dt * vsx; dsy = half_dt * vsy; dsz = half_dt * vsz;
        for (int i = 1; i < NP; i++) { Q[i][0] += dsx; Q[i][1] += dsy; Q[i][2] += dsz; }
        for (int k = 0; k < ntp; k++) {
            if (!alive[k]) continue;
            Qtx[k] += dsx; Qty[k] += dsy; Qtz[k] += dsz;
        }

        /* 5. Recompute H_int and apply second Half Kick */
        dh_interaction_acc_soa(Q, ap, Qtx, Qty, Qtz, atx, aty, atz, alive, ntp);
        for (int i = 1; i < NP; i++) {
            V[i][0] += half_dt * ap[i][0]; V[i][1] += half_dt * ap[i][1]; V[i][2] += half_dt * ap[i][2];
        }
        for (int k = 0; k < ntp; k++) {
            Vtx[k] += half_dt * atx[k]; Vty[k] += half_dt * aty[k]; Vtz[k] += half_dt * atz[k];
        }

        /* Broad-phase + exact segment close-encounter screening + ejection check */
        for (int k = 0; k < ntp; k++) {
            if (!alive[k]) continue;
            double qx = Qtx[k], qy = Qty[k], qz = Qtz[k];
            double r2 = qx*qx + qy*qy + qz*qz;
            if (r2 < 1521.0) { /* r < 39 AU -> can possibly come near Neptune/Uranus/Saturn/Jupiter/Sun */
                for (int j = 0; j < NP; j++) {
                    double dx = qx - Q[j][0], dy = qy - Q[j][1], dz = qz - Q[j][2];
                    double d2_end = dx*dx + dy*dy + dz*dz;
                    if (d2_end < R_SCREEN2[j]) {
                        double d2min = seg_min_dist2(Qtx_p[k], Qty_p[k], Qtz_p[k], qx, qy, qz, Q_prev[j], Q[j]);
                        if (d2min < dmin2_all[k*NP + j]) dmin2_all[k*NP + j] = d2min;
                        if (d2min < R_CRIT2[j]) {
                            need_dopri[k] = 1;
                            any_handover = 1;
                        }
                    }
                }
            } else if (r2 > R_EJECT2) {
                dh_to_bary_planets(Q, V, inv_mutot, inv_gm0, pb, vb);
                alive[k] = 0;
                status[k] = 1;
                t_end[k] = (double)(st + 1) * dt / 365.25e6;
                tp[3*k] = pb[0][0] + qx; tp[3*k+1] = pb[0][1] + qy; tp[3*k+2] = pb[0][2] + qz;
                vt[3*k] = Vtx[k];        vt[3*k+1] = Vty[k];        vt[3*k+2] = Vtz[k];
                atx[k] = aty[k] = atz[k] = 0.0;
            }
        }

        if (any_handover) {
            double pb_prev[NP][3], vb_prev[NP][3];
            dh_to_bary_planets(Q_prev, V_prev, inv_mutot, inv_gm0, pb_prev, vb_prev);
            dh_to_bary_planets(Q, V, inv_mutot, inv_gm0, pb, vb);
            for (int k = 0; k < ntp; k++) {
                if (!need_dopri[k] || !alive[k]) continue;
                enc_count++;
                double r_tmp[3] = { pb_prev[0][0] + Qtx_p[k], pb_prev[0][1] + Qty_p[k], pb_prev[0][2] + Qtz_p[k] };
                double v_tmp[3] = { Vtx_p[k], Vty_p[k], Vtz_p[k] };
                int coll = -1;
                int hit = dopri5_encounter(pb_prev, vb_prev, r_tmp, v_tmp, dt, &dmin2_all[k*NP], &coll);
                tp[3*k] = r_tmp[0]; tp[3*k+1] = r_tmp[1]; tp[3*k+2] = r_tmp[2];
                vt[3*k] = v_tmp[0]; vt[3*k+1] = v_tmp[1]; vt[3*k+2] = v_tmp[2];
                Qtx[k] = r_tmp[0] - pb[0][0]; Qty[k] = r_tmp[1] - pb[0][1]; Qtz[k] = r_tmp[2] - pb[0][2];
                Vtx[k] = v_tmp[0];            Vty[k] = v_tmp[1];            Vtz[k] = v_tmp[2];
                if (hit) {
                    alive[k] = 0;
                    status[k] = 2 + coll;
                    t_end[k] = (double)(st + 1) * dt / 365.25e6;
                    atx[k] = aty[k] = atz[k] = 0.0;
                } else {
                    if (!alive[k]) { atx[k]=aty[k]=atz[k]=0.0; continue; }
        double tx = Qtx[k], ty = Qty[k], tz = Qtz[k];
                    double ax = 0.0, ay = 0.0, az = 0.0;
                    for (int i = 1; i < NP; i++) {
                        double dx = Q[i][0] - tx, dy = Q[i][1] - ty, dz = Q[i][2] - tz;
                        double r2_ = dx*dx + dy*dy + dz*dz;
                        double f = GMS[i] / (r2_ * sqrt(r2_));
                        ax += f * dx; ay += f * dy; az += f * dz;
                    }
                    atx[k] = ax; aty[k] = ay; atz[k] = az;
                }
            }
        }
    }

    double *dmin_all = malloc(8 * (size_t)ntp * NP);
    for (int i = 0; i < ntp * NP; i++) dmin_all[i] = sqrt(dmin2_all[i]);

    fwrite(status, sizeof(int), (size_t)ntp, fo);
    fwrite(t_end, 8, (size_t)ntp, fo);
    fwrite(dmin_all, 8, (size_t)ntp * NP, fo);
    fwrite(&max_dE_rel, 8, 1, fo);
    fwrite(&max_dL_rel, 8, 1, fo);
    fwrite(&enc_count, sizeof(uint64_t), 1, fo);
    fclose(fo);

    fprintf(stderr, "DONE: nsteps=%d dt=%.1f d ntp=%d | max|dE/E|=%.3e max|dL/L|=%.3e | DOPRI5_handovers=%llu\n",
            nsteps, dt, ntp, max_dE_rel, max_dL_rel, (unsigned long long)enc_count);

    free(tp); free(vt); free(Qtx); free(Qty); free(Qtz); free(Vtx); free(Vty); free(Vtz);
    free(atx); free(aty); free(atz); free(Qtx_p); free(Qty_p); free(Qtz_p);
    free(Vtx_p); free(Vty_p); free(Vtz_p);
    free(alive); free(need_dopri); free(status); free(t_end); free(dmin2_all); free(dmin_all);
    return 0;
}
